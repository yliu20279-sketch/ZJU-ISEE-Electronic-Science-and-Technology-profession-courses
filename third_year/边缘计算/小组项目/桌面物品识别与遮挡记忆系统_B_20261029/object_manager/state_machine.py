"""State transitions that do not yet require occlusion evidence."""

from __future__ import annotations

from dataclasses import dataclass

from occlusion.geometry import position_region

from .models import (
    Detection,
    ObjectState,
    ObjectStatus,
    StateReason,
    TrackObservation,
)


@dataclass(frozen=True, slots=True)
class StateMachineConfig:
    temporary_missing_frames: int = 2
    lost_after_missing_frames: int = 10
    missing_confidence_decay: float = 0.10

    def __post_init__(self) -> None:
        if self.temporary_missing_frames < 1:
            raise ValueError("temporary_missing_frames must be positive")
        if self.lost_after_missing_frames <= self.temporary_missing_frames:
            raise ValueError("lost_after_missing_frames must exceed temporary_missing_frames")
        if not 0 <= self.missing_confidence_decay <= 1:
            raise ValueError("missing_confidence_decay must be in [0, 1]")


class ObjectStateMachine:
    def __init__(self, config: StateMachineConfig | None = None) -> None:
        self.config = config or StateMachineConfig()

    def on_detection(
        self,
        state: ObjectState,
        detection: Detection,
        *,
        timestamp: float,
        image_width: int,
        image_height: int,
        history_limit: int,
    ) -> None:
        was_occluded = state.state is ObjectStatus.OCCLUDED
        state.last_bbox = state.bbox or state.last_bbox
        state.last_position = state.position or state.last_position
        state.bbox = detection.bbox
        state.position = position_region(detection.bbox, image_width, image_height)
        state.last_seen = timestamp
        state.missing_frames = 0
        state.visible_frames += 1
        state.occlusion_break_frames = 0
        state.state = ObjectStatus.VISIBLE
        state.occluded_by = None
        state.confidence = detection.confidence
        state.state_reason = (
            StateReason.REAPPEARED_AFTER_OCCLUSION
            if was_occluded
            else StateReason.VISIBLE_DETECTION_MATCHED
        )
        state.add_observation(
            TrackObservation(
                timestamp=timestamp,
                bbox=detection.bbox,
                position=state.position,
                visible=True,
                confidence=detection.confidence,
            ),
            history_limit,
        )

    def on_missing(
        self,
        state: ObjectState,
        *,
        timestamp: float,
        history_limit: int,
    ) -> None:
        state.missing_frames += 1
        state.visible_frames = 0
        state.confidence = max(
            0.0,
            state.confidence - self.config.missing_confidence_decay,
        )

        if state.state is ObjectStatus.OCCLUDED:
            # OcclusionDetector decides whether the cover still supports the
            # inference or whether the target must transition to LOST.
            pass
        elif state.missing_frames >= self.config.lost_after_missing_frames:
            state.state = ObjectStatus.LOST
            state.position = None
            state.bbox = None
            state.occluded_by = None
            state.state_reason = StateReason.MISSING_TIMEOUT_WITHOUT_COVER
        elif state.state is ObjectStatus.VISIBLE:
            # TEMP_MISSING is deliberately internal in v1.0. The previous
            # public state is retained during the grace interval.
            state.state_reason = (
                StateReason.TEMPORARY_DETECTION_MISSING
                if state.missing_frames <= self.config.temporary_missing_frames
                else StateReason.MISSING_AWAITING_OCCLUSION_EVIDENCE
            )

        state.add_observation(
            TrackObservation(
                timestamp=timestamp,
                bbox=None,
                position=None,
                visible=False,
                confidence=None,
            ),
            history_limit,
        )
