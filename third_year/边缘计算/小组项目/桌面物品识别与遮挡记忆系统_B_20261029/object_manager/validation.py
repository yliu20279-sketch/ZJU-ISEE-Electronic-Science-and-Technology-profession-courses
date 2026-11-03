"""Boundary validation for the frozen A-to-B v1.0 interface."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .models import FrameResult


class FrameValidationError(ValueError):
    """An invalid A-to-B frame with a stable field path."""

    def __init__(self, path: str, message: str) -> None:
        self.path = path
        self.message = message
        super().__init__(f"{path}: {message}")


def _check_keys(
    data: Mapping[str, Any],
    *,
    required: set[str],
    allowed: set[str],
    path: str,
) -> None:
    missing = sorted(required - set(data))
    if missing:
        raise FrameValidationError(path, f"missing required field(s): {', '.join(missing)}")
    extra = sorted(set(data) - allowed)
    if extra:
        raise FrameValidationError(path, f"unknown field(s): {', '.join(extra)}")


def parse_frame_result(payload: Mapping[str, Any]) -> FrameResult:
    """Parse one frame and enforce both JSON-shape and business constraints."""

    if not isinstance(payload, Mapping):
        raise FrameValidationError("$", "frame payload must be an object")

    _check_keys(
        payload,
        required={"schema_version", "frame_id", "timestamp", "image", "detections"},
        allowed={"schema_version", "frame_id", "timestamp", "image", "detections"},
        path="$",
    )

    image = payload["image"]
    if not isinstance(image, Mapping):
        raise FrameValidationError("$.image", "must be an object")
    _check_keys(
        image,
        required={"width", "height"},
        allowed={"width", "height"},
        path="$.image",
    )

    detections = payload["detections"]
    if not isinstance(detections, list):
        raise FrameValidationError("$.detections", "must be an array; use [] when empty")
    for index, detection in enumerate(detections):
        path = f"$.detections[{index}]"
        if not isinstance(detection, Mapping):
            raise FrameValidationError(path, "must be an object")
        _check_keys(
            detection,
            required={"class_name", "confidence", "bbox"},
            allowed={"class_name", "confidence", "bbox"},
            path=path,
        )

    try:
        return FrameResult.from_dict(payload)
    except (TypeError, ValueError, KeyError) as exc:
        raise FrameValidationError("$", str(exc)) from exc


@dataclass(slots=True)
class FrameSequenceValidator:
    """Checks ordering properties that cannot be validated frame-by-frame."""

    previous_frame_id: int | None = None
    previous_timestamp: float | None = None

    def validate(self, payload: Mapping[str, Any]) -> FrameResult:
        frame = parse_frame_result(payload)
        if self.previous_frame_id is not None and frame.frame_id <= self.previous_frame_id:
            raise FrameValidationError(
                "$.frame_id",
                f"must increase; previous value was {self.previous_frame_id}",
            )
        if self.previous_timestamp is not None and frame.timestamp < self.previous_timestamp:
            raise FrameValidationError(
                "$.timestamp",
                f"must not move backwards; previous value was {self.previous_timestamp}",
            )
        self.previous_frame_id = frame.frame_id
        self.previous_timestamp = frame.timestamp
        return frame
