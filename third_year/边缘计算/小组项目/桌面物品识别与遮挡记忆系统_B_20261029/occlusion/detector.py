"""Explainable bbox-and-history occlusion inference."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

from object_manager.models import (
    BoundingBox,
    ObjectState,
    ObjectStatus,
    OccluderRef,
    StateReason,
)

from .geometry import (
    center_inside_bbox,
    coverage_ratio,
    normalized_center_distance,
)


@dataclass(frozen=True, slots=True)
class OcclusionConfig:
    check_from_missing_frames: int = 3
    movement_threshold: float = 0.03
    movement_lookback_observations: int = 4
    minimum_visible_observations: int = 2
    minimum_coverage_ratio: float = 0.50
    minimum_evidence_score: int = 4
    cover_removed_grace_frames: int = 2

    def __post_init__(self) -> None:
        if self.check_from_missing_frames < 1:
            raise ValueError("check_from_missing_frames must be positive")
        if not 0 <= self.movement_threshold <= 1:
            raise ValueError("movement_threshold must be in [0, 1]")
        if self.movement_lookback_observations < 2:
            raise ValueError("movement_lookback_observations must be at least 2")
        if self.minimum_visible_observations < 2:
            raise ValueError("minimum_visible_observations must be at least 2")
        if not 0 <= self.minimum_coverage_ratio <= 1:
            raise ValueError("minimum_coverage_ratio must be in [0, 1]")
        if not 1 <= self.minimum_evidence_score <= 7:
            raise ValueError("minimum_evidence_score must be in [1, 7]")
        if self.cover_removed_grace_frames < 1:
            raise ValueError("cover_removed_grace_frames must be positive")


@dataclass(frozen=True, slots=True)
class OcclusionEvidence:
    target_id: str
    candidate_id: str
    score: int
    confidence: float
    reasons: tuple[str, ...]
    coverage: float
    maximum_recent_movement: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "target_id": self.target_id,
            "candidate_id": self.candidate_id,
            "score": self.score,
            "confidence": self.confidence,
            "reasons": list(self.reasons),
            "coverage": self.coverage,
            "maximum_recent_movement": self.maximum_recent_movement,
        }


class OcclusionDetector:
    MAXIMUM_SCORE = 7

    def __init__(self, config: OcclusionConfig | None = None) -> None:
        self.config = config or OcclusionConfig()

    def update(
        self,
        target: ObjectState,
        candidates: Sequence[ObjectState],
        *,
        image_width: int,
        image_height: int,
    ) -> OcclusionEvidence | None:
        if target.state is ObjectStatus.OCCLUDED:
            return self._maintain_or_break(
                target,
                candidates,
                image_width=image_width,
                image_height=image_height,
            )
        if target.state is not ObjectStatus.VISIBLE:
            return None
        if target.missing_frames < self.config.check_from_missing_frames:
            return None

        evidence = self.best_evidence(
            target,
            candidates,
            image_width=image_width,
            image_height=image_height,
        )
        if evidence is None or evidence.score < self.config.minimum_evidence_score:
            return evidence

        if target.bbox is not None:
            target.last_bbox = target.bbox
        target.state = ObjectStatus.OCCLUDED
        target.position = None
        target.bbox = None
        target.occluded_by = OccluderRef(evidence.candidate_id, self._class_of(evidence.candidate_id, candidates))
        target.confidence = evidence.confidence
        target.state_reason = StateReason.COVER_MOVED_OVER_LAST_POSITION
        target.occlusion_break_frames = 0
        return evidence

    def best_evidence(
        self,
        target: ObjectState,
        candidates: Sequence[ObjectState],
        *,
        image_width: int,
        image_height: int,
    ) -> OcclusionEvidence | None:
        evidence = [
            item
            for candidate in candidates
            if (item := self.evaluate_candidate(
                target,
                candidate,
                image_width=image_width,
                image_height=image_height,
                all_candidates=candidates,
            )) is not None
        ]
        if not evidence:
            return None
        candidate_by_id = {item.object_id: item for item in candidates}

        qualified = [
            item for item in evidence if item.score >= self.config.minimum_evidence_score
        ]
        immediate_layer = [
            item
            for item in qualified
            if not self._contains_qualified_inner_cover(
                item,
                qualified,
                candidate_by_id,
            )
        ]
        selectable = immediate_layer or qualified or evidence

        def ranking(item: OcclusionEvidence) -> tuple[float, float, float, str]:
            candidate = candidate_by_id[item.candidate_id]
            candidate_bbox = candidate.bbox or candidate.last_bbox
            candidate_area = candidate_bbox.area if candidate_bbox is not None else float("inf")
            # With equal evidence and target coverage, the smaller sufficient
            # cover is the more plausible immediate layer in a nested stack.
            return (item.score, item.coverage, -candidate_area, item.candidate_id)

        return max(selectable, key=ranking)

    def _contains_qualified_inner_cover(
        self,
        outer: OcclusionEvidence,
        qualified: Sequence[OcclusionEvidence],
        candidate_by_id: dict[str, ObjectState],
    ) -> bool:
        outer_state = candidate_by_id[outer.candidate_id]
        outer_bbox = outer_state.bbox or outer_state.last_bbox
        if outer_bbox is None:
            return False
        for inner in qualified:
            if inner.candidate_id == outer.candidate_id:
                continue
            inner_state = candidate_by_id[inner.candidate_id]
            inner_bbox = inner_state.bbox or inner_state.last_bbox
            if inner_bbox is None or inner_bbox.area >= outer_bbox.area:
                continue
            if coverage_ratio(inner_bbox, outer_bbox) >= self.config.minimum_coverage_ratio:
                return True
        return False

    def evaluate_candidate(
        self,
        target: ObjectState,
        candidate: ObjectState,
        *,
        image_width: int,
        image_height: int,
        all_candidates: Sequence[ObjectState] | None = None,
    ) -> OcclusionEvidence | None:
        target_bbox = target.bbox or target.last_bbox
        candidate_bbox = self._candidate_bbox_for_new_occlusion(
            target,
            candidate,
            candidates=all_candidates or (target, candidate),
        )
        if (
            target_bbox is None
            or candidate_bbox is None
            or candidate.object_id == target.object_id
        ):
            return None

        reasons: list[str] = []
        score = 0
        visible_count = sum(1 for item in target.history if item.visible)
        if visible_count < self.config.minimum_visible_observations:
            return None
        score += 1
        reasons.append("TARGET_PREVIOUSLY_STABLE")
        if target.missing_frames >= self.config.check_from_missing_frames:
            score += 1
            reasons.append("TARGET_RECENTLY_DISAPPEARED")
        if center_inside_bbox(target_bbox, candidate_bbox):
            score += 2
            reasons.append("LAST_CENTER_INSIDE_COVER")
        coverage = coverage_ratio(target_bbox, candidate_bbox)
        if coverage >= self.config.minimum_coverage_ratio:
            score += 1
            reasons.append("SUFFICIENT_BBOX_COVERAGE")
        movement = self._maximum_recent_movement(
            candidate,
            image_width=image_width,
            image_height=image_height,
        )
        if movement >= self.config.movement_threshold:
            score += 1
            reasons.append("COVER_RECENTLY_MOVED")
        if candidate_bbox.area >= target_bbox.area:
            score += 1
            reasons.append("COVER_LARGE_ENOUGH")
        if candidate.state is ObjectStatus.OCCLUDED:
            reasons.append("NESTED_OCCLUDER_LAST_POSITION")

        return OcclusionEvidence(
            target_id=target.object_id,
            candidate_id=candidate.object_id,
            score=score,
            confidence=score / self.MAXIMUM_SCORE,
            reasons=tuple(reasons),
            coverage=coverage,
            maximum_recent_movement=movement,
        )

    def _maintain_or_break(
        self,
        target: ObjectState,
        candidates: Sequence[ObjectState],
        *,
        image_width: int,
        image_height: int,
    ) -> OcclusionEvidence | None:
        del image_width, image_height
        cover = next(
            (
                item
                for item in candidates
                if target.occluded_by is not None
                and item.object_id == target.occluded_by.object_id
            ),
            None,
        )
        last_bbox = target.last_bbox
        cover_bbox = self._candidate_bbox_for_maintenance(target, cover, candidates)
        cover_still_supports = (
            cover is not None
            and cover_bbox is not None
            and last_bbox is not None
            and center_inside_bbox(last_bbox, cover_bbox)
            and coverage_ratio(last_bbox, cover_bbox) >= self.config.minimum_coverage_ratio
        )
        if cover_still_supports:
            target.occlusion_break_frames = 0
            target.state_reason = StateReason.OCCLUSION_EVIDENCE_MAINTAINED
            return None

        target.occlusion_break_frames += 1
        if target.occlusion_break_frames >= self.config.cover_removed_grace_frames:
            target.state = ObjectStatus.LOST
            target.position = None
            target.bbox = None
            target.occluded_by = None
            target.state_reason = StateReason.COVER_REMOVED_TARGET_ABSENT
            target.confidence = max(0.0, target.confidence - 0.25)
        return None

    def _candidate_bbox_for_new_occlusion(
        self,
        target: ObjectState,
        candidate: ObjectState,
        candidates: Sequence[ObjectState],
    ) -> BoundingBox | None:
        if candidate.state is ObjectStatus.VISIBLE and candidate.missing_frames == 0:
            return candidate.bbox
        if (
            candidate.state is ObjectStatus.OCCLUDED
            and candidate.last_bbox is not None
            and self._occlusion_chain_is_usable(target.object_id, candidate, candidates)
        ):
            return candidate.last_bbox
        return None

    def _candidate_bbox_for_maintenance(
        self,
        target: ObjectState,
        candidate: ObjectState | None,
        candidates: Sequence[ObjectState],
    ) -> BoundingBox | None:
        if candidate is None or candidate.state is ObjectStatus.LOST:
            return None
        if candidate.state is ObjectStatus.VISIBLE:
            # A direct cover may temporarily disappear while it is itself being
            # covered. Retain its last confirmed geometry until its own state
            # resolves to OCCLUDED or LOST.
            return candidate.bbox or candidate.last_bbox
        if (
            candidate.state is ObjectStatus.OCCLUDED
            and self._occlusion_chain_is_usable(target.object_id, candidate, candidates)
        ):
            return candidate.last_bbox
        return None

    @staticmethod
    def _occlusion_chain_is_usable(
        target_id: str,
        candidate: ObjectState,
        candidates: Sequence[ObjectState],
    ) -> bool:
        """Validate a nested chain and reject missing links or cycles."""

        by_id = {item.object_id: item for item in candidates}
        seen = {target_id}
        current = candidate
        while True:
            if current.object_id in seen or current.state is ObjectStatus.LOST:
                return False
            seen.add(current.object_id)
            if current.state is not ObjectStatus.OCCLUDED:
                return current.state is ObjectStatus.VISIBLE
            if current.occluded_by is None:
                return False
            current = by_id.get(current.occluded_by.object_id)
            if current is None:
                return False

    def _maximum_recent_movement(
        self,
        candidate: ObjectState,
        *,
        image_width: int,
        image_height: int,
    ) -> float:
        boxes: list[BoundingBox] = [
            item.bbox
            for item in candidate.history
            if item.visible and item.bbox is not None
        ][-self.config.movement_lookback_observations :]
        if len(boxes) < 2:
            return 0.0
        return max(
            normalized_center_distance(first, second, image_width, image_height)
            for first, second in zip(boxes, boxes[1:])
        )

    @staticmethod
    def _class_of(object_id: str, candidates: Sequence[ObjectState]) -> str:
        for item in candidates:
            if item.object_id == object_id:
                return item.class_name
        raise KeyError(f"occlusion candidate disappeared: {object_id}")
