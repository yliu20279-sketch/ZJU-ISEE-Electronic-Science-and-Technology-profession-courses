"""Member B orchestration for association, memory and state transitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from memory.memory import ObjectMemory
from occlusion.detector import OcclusionConfig, OcclusionDetector
from occlusion.geometry import iou, normalized_center_distance, position_region

from .association import associate_detections
from .diagnostics import (
    AssociationDiagnostic,
    FrameDebugReport,
    StateTransitionDiagnostic,
)
from .models import (
    BoundingBox,
    Detection,
    FrameResult,
    ObjectState,
    ObjectStatus,
    StateReason,
    TrackObservation,
)
from .state_machine import ObjectStateMachine, StateMachineConfig


@dataclass(frozen=True, slots=True)
class ObjectManagerConfig:
    minimum_confidence: float = 0.30
    new_object_confirmation_frames: int = 2
    maximum_normalized_center_distance: float = 0.10
    minimum_iou_for_match: float = 0.10
    history_limit: int = 20
    temporary_missing_frames: int = 2
    lost_after_missing_frames: int = 10
    missing_confidence_decay: float = 0.10
    occlusion_check_from_missing_frames: int = 3
    occlusion_movement_threshold: float = 0.03
    occlusion_movement_lookback_observations: int = 4
    occlusion_minimum_visible_observations: int = 2
    occlusion_minimum_coverage_ratio: float = 0.50
    occlusion_minimum_evidence_score: int = 4
    cover_removed_grace_frames: int = 2

    def __post_init__(self) -> None:
        if not 0 <= self.minimum_confidence <= 1:
            raise ValueError("minimum_confidence must be in [0, 1]")
        if self.new_object_confirmation_frames < 1:
            raise ValueError("new_object_confirmation_frames must be positive")
        if not 0 <= self.maximum_normalized_center_distance <= 1:
            raise ValueError("maximum_normalized_center_distance must be in [0, 1]")
        if not 0 <= self.minimum_iou_for_match <= 1:
            raise ValueError("minimum_iou_for_match must be in [0, 1]")
        if self.history_limit < 1:
            raise ValueError("history_limit must be positive")


@dataclass(slots=True)
class _PendingTrack:
    """Unpublished detections waiting for consecutive-frame confirmation."""

    pending_id: int
    class_name: str
    bbox: BoundingBox
    observations: list[TrackObservation]


class ObjectManager:
    def __init__(self, config: ObjectManagerConfig | None = None) -> None:
        self.config = config or ObjectManagerConfig()
        self.memory = ObjectMemory(history_limit=self.config.history_limit)
        self.state_machine = ObjectStateMachine(
            StateMachineConfig(
                temporary_missing_frames=self.config.temporary_missing_frames,
                lost_after_missing_frames=self.config.lost_after_missing_frames,
                missing_confidence_decay=self.config.missing_confidence_decay,
            )
        )
        self.occlusion_detector = OcclusionDetector(
            OcclusionConfig(
                check_from_missing_frames=self.config.occlusion_check_from_missing_frames,
                movement_threshold=self.config.occlusion_movement_threshold,
                movement_lookback_observations=self.config.occlusion_movement_lookback_observations,
                minimum_visible_observations=self.config.occlusion_minimum_visible_observations,
                minimum_coverage_ratio=self.config.occlusion_minimum_coverage_ratio,
                minimum_evidence_score=self.config.occlusion_minimum_evidence_score,
                cover_removed_grace_frames=self.config.cover_removed_grace_frames,
            )
        )
        self._last_frame_id: int | None = None
        self._last_timestamp: float | None = None
        self._pending_tracks: dict[int, _PendingTrack] = {}
        self._next_pending_id = 1
        self.last_debug_report: FrameDebugReport | None = None

    def restore(
        self,
        states: tuple[ObjectState, ...],
        *,
        last_frame_id: int | None,
        last_timestamp: float | None,
    ) -> None:
        if self.memory.all():
            raise RuntimeError("cannot restore into a non-empty ObjectManager")
        for state in states:
            self.memory.add(state)
        self._last_frame_id = last_frame_id
        self._last_timestamp = last_timestamp

    def update(self, frame: FrameResult) -> tuple[ObjectState, ...]:
        self._validate_order(frame)
        before = {
            item.object_id: (
                item.state.value,
                item.state_reason.value,
                item.missing_frames,
            )
            for item in self.memory.all()
        }
        detections = tuple(
            item for item in frame.detections if item.confidence >= self.config.minimum_confidence
        )
        tracked = self.memory.all()
        result = associate_detections(
            detections,
            tracked,
            image_width=frame.image.width,
            image_height=frame.image.height,
            maximum_normalized_center_distance=self.config.maximum_normalized_center_distance,
            minimum_iou_for_match=self.config.minimum_iou_for_match,
        )

        for match in result.matches:
            state = self.memory.require(match.object_id)
            self.state_machine.on_detection(
                state,
                detections[match.detection_index],
                timestamp=frame.timestamp,
                image_width=frame.image.width,
                image_height=frame.image.height,
                history_limit=self.config.history_limit,
            )

        created_object_ids: list[str] = []
        created_object_ids.extend(
            self._advance_pending_tracks(
                detections,
                result.unmatched_detection_indices,
                timestamp=frame.timestamp,
                image_width=frame.image.width,
                image_height=frame.image.height,
            )
        )

        for object_id in result.unmatched_object_ids:
            self.state_machine.on_missing(
                self.memory.require(object_id),
                timestamp=frame.timestamp,
                history_limit=self.config.history_limit,
            )

        current_objects = self.memory.all()
        evidence_items: list[dict[str, Any]] = []
        for object_id in result.unmatched_object_ids:
            target = self.memory.require(object_id)
            evidence = self.occlusion_detector.update(
                target,
                current_objects,
                image_width=frame.image.width,
                image_height=frame.image.height,
            )
            if evidence is not None:
                evidence_items.append(evidence.to_dict())

        self._last_frame_id = frame.frame_id
        self._last_timestamp = frame.timestamp
        states = self.memory.all()
        transitions: list[StateTransitionDiagnostic] = []
        for state in states:
            previous = before.get(state.object_id)
            current = (
                state.state.value,
                state.state_reason.value,
                state.missing_frames,
            )
            if previous != current:
                transitions.append(
                    StateTransitionDiagnostic(
                        object_id=state.object_id,
                        previous_state=previous[0] if previous else None,
                        current_state=current[0],
                        previous_reason=previous[1] if previous else None,
                        current_reason=current[1],
                        previous_missing_frames=previous[2] if previous else None,
                        current_missing_frames=current[2],
                    )
                )

        self.last_debug_report = FrameDebugReport(
            frame_id=frame.frame_id,
            timestamp=frame.timestamp,
            input_frame=frame.to_dict(),
            accepted_detection_count=len(detections),
            filtered_detection_count=len(frame.detections) - len(detections),
            associations=tuple(
                AssociationDiagnostic(
                    detection_index=match.detection_index,
                    class_name=detections[match.detection_index].class_name,
                    object_id=match.object_id,
                    normalized_distance=match.normalized_distance,
                    iou=match.iou,
                )
                for match in result.matches
            ),
            created_object_ids=tuple(created_object_ids),
            unmatched_object_ids=result.unmatched_object_ids,
            transitions=tuple(transitions),
            occlusion_evidence=tuple(evidence_items),
            output_states=tuple(item.to_public_dict() for item in states),
        )
        return states

    def find_object(self, class_name: str) -> dict[str, Any] | None:
        state = self.memory.find_object(class_name)
        return state.to_public_dict() if state else None

    def list_objects(self, *, include_non_visible: bool = False) -> list[dict[str, Any]]:
        return [
            item.to_public_dict()
            for item in self.memory.list_objects(include_non_visible=include_non_visible)
        ]

    def _create_state(
        self,
        detection,
        *,
        timestamp: float,
        image_width: int,
        image_height: int,
    ) -> ObjectState:
        position = position_region(detection.bbox, image_width, image_height)
        state = ObjectState(
            object_id=self.memory.allocate_id(detection.class_name),
            class_name=detection.class_name,
            state=ObjectStatus.VISIBLE,
            position=position,
            last_position=position,
            last_seen=timestamp,
            occluded_by=None,
            confidence=detection.confidence,
            state_reason=StateReason.NEW_OBJECT_DETECTED,
            bbox=detection.bbox,
            last_bbox=detection.bbox,
            missing_frames=0,
            visible_frames=1,
            occlusion_break_frames=0,
        )
        state.add_observation(
            TrackObservation(timestamp, detection.bbox, position, True, detection.confidence),
            self.config.history_limit,
        )
        self.memory.add(state)
        return state

    def _advance_pending_tracks(
        self,
        detections: tuple[Detection, ...],
        detection_indices: tuple[int, ...],
        *,
        timestamp: float,
        image_width: int,
        image_height: int,
    ) -> list[str]:
        """Confirm new objects only after consecutive matching detections.

        Pending tracks are deliberately separate from ObjectMemory, so a
        one-frame false positive is neither queryable nor persisted as an
        object. Any pending track not matched in the next frame is discarded.
        """

        candidates: list[tuple[float, float, int, int]] = []
        for detection_index in detection_indices:
            detection = detections[detection_index]
            for pending in self._pending_tracks.values():
                if pending.class_name != detection.class_name:
                    continue
                distance = normalized_center_distance(
                    detection.bbox,
                    pending.bbox,
                    image_width,
                    image_height,
                )
                overlap = iou(detection.bbox, pending.bbox)
                if (
                    distance <= self.config.maximum_normalized_center_distance
                    or overlap >= self.config.minimum_iou_for_match
                ):
                    candidates.append(
                        (distance, -overlap, detection_index, pending.pending_id)
                    )

        candidates.sort()
        used_detections: set[int] = set()
        used_pending: set[int] = set()
        matches: list[tuple[int, int]] = []
        for _, _, detection_index, pending_id in candidates:
            if detection_index in used_detections or pending_id in used_pending:
                continue
            used_detections.add(detection_index)
            used_pending.add(pending_id)
            matches.append((detection_index, pending_id))

        next_pending: dict[int, _PendingTrack] = {}
        created_ids: list[str] = []
        for detection_index, pending_id in matches:
            detection = detections[detection_index]
            pending = self._pending_tracks[pending_id]
            position = position_region(detection.bbox, image_width, image_height)
            pending.bbox = detection.bbox
            pending.observations.append(
                TrackObservation(timestamp, detection.bbox, position, True, detection.confidence)
            )
            if len(pending.observations) >= self.config.new_object_confirmation_frames:
                state = self._create_state_from_pending(pending, detection)
                created_ids.append(state.object_id)
            else:
                next_pending[pending_id] = pending

        for detection_index in detection_indices:
            if detection_index in used_detections:
                continue
            detection = detections[detection_index]
            if self.config.new_object_confirmation_frames == 1:
                state = self._create_state(
                    detection,
                    timestamp=timestamp,
                    image_width=image_width,
                    image_height=image_height,
                )
                created_ids.append(state.object_id)
                continue
            position = position_region(detection.bbox, image_width, image_height)
            pending_id = self._next_pending_id
            self._next_pending_id += 1
            next_pending[pending_id] = _PendingTrack(
                pending_id=pending_id,
                class_name=detection.class_name,
                bbox=detection.bbox,
                observations=[
                    TrackObservation(
                        timestamp,
                        detection.bbox,
                        position,
                        True,
                        detection.confidence,
                    )
                ],
            )

        self._pending_tracks = next_pending
        return created_ids

    def _create_state_from_pending(
        self,
        pending: _PendingTrack,
        latest_detection: Detection,
    ) -> ObjectState:
        latest = pending.observations[-1]
        state = ObjectState(
            object_id=self.memory.allocate_id(pending.class_name),
            class_name=pending.class_name,
            state=ObjectStatus.VISIBLE,
            position=latest.position,
            last_position=latest.position,
            last_seen=latest.timestamp,
            occluded_by=None,
            confidence=latest_detection.confidence,
            state_reason=StateReason.NEW_OBJECT_DETECTED,
            bbox=latest_detection.bbox,
            last_bbox=latest_detection.bbox,
            missing_frames=0,
            visible_frames=len(pending.observations),
            occlusion_break_frames=0,
            history=pending.observations[-self.config.history_limit :],
        )
        self.memory.add(state)
        return state

    def _validate_order(self, frame: FrameResult) -> None:
        if self._last_frame_id is not None and frame.frame_id <= self._last_frame_id:
            raise ValueError("frame_id must increase between ObjectManager.update calls")
        if self._last_timestamp is not None and frame.timestamp < self._last_timestamp:
            raise ValueError("timestamp must not move backwards")
