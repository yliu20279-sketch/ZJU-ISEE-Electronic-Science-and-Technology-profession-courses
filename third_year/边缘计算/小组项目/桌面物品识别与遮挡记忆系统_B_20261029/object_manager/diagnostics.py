"""Internal per-frame diagnostics for demos and A+B integration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class AssociationDiagnostic:
    detection_index: int
    class_name: str
    object_id: str
    normalized_distance: float
    iou: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "detection_index": self.detection_index,
            "class_name": self.class_name,
            "object_id": self.object_id,
            "normalized_distance": self.normalized_distance,
            "iou": self.iou,
        }


@dataclass(frozen=True, slots=True)
class StateTransitionDiagnostic:
    object_id: str
    previous_state: str | None
    current_state: str
    previous_reason: str | None
    current_reason: str
    previous_missing_frames: int | None
    current_missing_frames: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "object_id": self.object_id,
            "previous_state": self.previous_state,
            "current_state": self.current_state,
            "previous_reason": self.previous_reason,
            "current_reason": self.current_reason,
            "previous_missing_frames": self.previous_missing_frames,
            "current_missing_frames": self.current_missing_frames,
        }


@dataclass(frozen=True, slots=True)
class FrameDebugReport:
    frame_id: int
    timestamp: float
    input_frame: dict[str, Any]
    accepted_detection_count: int
    filtered_detection_count: int
    associations: tuple[AssociationDiagnostic, ...]
    created_object_ids: tuple[str, ...]
    unmatched_object_ids: tuple[str, ...]
    transitions: tuple[StateTransitionDiagnostic, ...]
    occlusion_evidence: tuple[dict[str, Any], ...]
    output_states: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "frame_id": self.frame_id,
            "timestamp": self.timestamp,
            "input_frame": self.input_frame,
            "accepted_detection_count": self.accepted_detection_count,
            "filtered_detection_count": self.filtered_detection_count,
            "associations": [item.to_dict() for item in self.associations],
            "created_object_ids": list(self.created_object_ids),
            "unmatched_object_ids": list(self.unmatched_object_ids),
            "transitions": [item.to_dict() for item in self.transitions],
            "occlusion_evidence": list(self.occlusion_evidence),
            "output_states": list(self.output_states),
        }
