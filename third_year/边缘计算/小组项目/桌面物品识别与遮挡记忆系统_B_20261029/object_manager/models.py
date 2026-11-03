"""Core data structures for the member B subsystem.

The public shapes in this module follow the frozen A-to-B and B-to-C v1.0
interfaces. Runtime thresholds and tracking rules do not belong here.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
import re
from typing import Any, Mapping, Sequence


SCHEMA_VERSION = "1.0"
CLASS_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")
OBJECT_ID_PATTERN = re.compile(r"^[a-z][a-z0-9_]*_[0-9]+$")


class ObjectStatus(str, Enum):
    """States exposed to member C."""

    VISIBLE = "VISIBLE"
    OCCLUDED = "OCCLUDED"
    LOST = "LOST"


class PositionRegion(str, Enum):
    TOP_LEFT = "TOP_LEFT"
    TOP_CENTER = "TOP_CENTER"
    TOP_RIGHT = "TOP_RIGHT"
    CENTER_LEFT = "CENTER_LEFT"
    CENTER = "CENTER"
    CENTER_RIGHT = "CENTER_RIGHT"
    BOTTOM_LEFT = "BOTTOM_LEFT"
    BOTTOM_CENTER = "BOTTOM_CENTER"
    BOTTOM_RIGHT = "BOTTOM_RIGHT"


class StateReason(str, Enum):
    """Initial explainable reasons; more may be added without changing state names."""

    VISIBLE_DETECTION_MATCHED = "VISIBLE_DETECTION_MATCHED"
    NEW_OBJECT_DETECTED = "NEW_OBJECT_DETECTED"
    TEMPORARY_DETECTION_MISSING = "TEMPORARY_DETECTION_MISSING"
    MISSING_AWAITING_OCCLUSION_EVIDENCE = "MISSING_AWAITING_OCCLUSION_EVIDENCE"
    COVER_MOVED_OVER_LAST_POSITION = "COVER_MOVED_OVER_LAST_POSITION"
    OCCLUSION_EVIDENCE_MAINTAINED = "OCCLUSION_EVIDENCE_MAINTAINED"
    MISSING_TIMEOUT_WITHOUT_COVER = "MISSING_TIMEOUT_WITHOUT_COVER"
    REAPPEARED_AFTER_OCCLUSION = "REAPPEARED_AFTER_OCCLUSION"
    COVER_REMOVED_TARGET_ABSENT = "COVER_REMOVED_TARGET_ABSENT"


def _require_number(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def _require_class_name(value: Any) -> str:
    if not isinstance(value, str) or not CLASS_NAME_PATTERN.fullmatch(value):
        raise ValueError(
            "class_name must be lower-case English snake_case, "
            "for example 'key' or 'usb_drive'"
        )
    return value


@dataclass(frozen=True, slots=True)
class BoundingBox:
    """Pixel bbox in [x1, y1, x2, y2] form."""

    x1: float
    y1: float
    x2: float
    y2: float

    def __post_init__(self) -> None:
        values = (
            _require_number(self.x1, "bbox.x1"),
            _require_number(self.y1, "bbox.y1"),
            _require_number(self.x2, "bbox.x2"),
            _require_number(self.y2, "bbox.y2"),
        )
        if any(value < 0 for value in values):
            raise ValueError("bbox coordinates must be non-negative")
        if values[0] >= values[2] or values[1] >= values[3]:
            raise ValueError("bbox must satisfy x1 < x2 and y1 < y2")

    @classmethod
    def from_sequence(cls, values: Sequence[Any]) -> "BoundingBox":
        if isinstance(values, (str, bytes)) or len(values) != 4:
            raise ValueError("bbox must contain exactly four numbers")
        return cls(*values)

    @property
    def center(self) -> tuple[float, float]:
        return ((self.x1 + self.x2) / 2, (self.y1 + self.y2) / 2)

    @property
    def area(self) -> float:
        return (self.x2 - self.x1) * (self.y2 - self.y1)

    def validate_within(self, width: int, height: int) -> None:
        if self.x2 > width or self.y2 > height:
            raise ValueError("bbox exceeds image boundaries")

    def to_list(self) -> list[float]:
        return [self.x1, self.y1, self.x2, self.y2]


@dataclass(frozen=True, slots=True)
class FrameImage:
    width: int
    height: int

    def __post_init__(self) -> None:
        if isinstance(self.width, bool) or not isinstance(self.width, int) or self.width < 1:
            raise ValueError("image.width must be a positive integer")
        if isinstance(self.height, bool) or not isinstance(self.height, int) or self.height < 1:
            raise ValueError("image.height must be a positive integer")


@dataclass(frozen=True, slots=True)
class Detection:
    class_name: str
    confidence: float
    bbox: BoundingBox

    def __post_init__(self) -> None:
        _require_class_name(self.class_name)
        confidence = _require_number(self.confidence, "confidence")
        if not 0 <= confidence <= 1:
            raise ValueError("confidence must be between 0 and 1")

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Detection":
        return cls(
            class_name=_require_class_name(data.get("class_name")),
            confidence=_require_number(data.get("confidence"), "confidence"),
            bbox=BoundingBox.from_sequence(data.get("bbox", [])),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "class_name": self.class_name,
            "confidence": self.confidence,
            "bbox": self.bbox.to_list(),
        }


@dataclass(frozen=True, slots=True)
class FrameResult:
    frame_id: int
    timestamp: float
    image: FrameImage
    detections: tuple[Detection, ...] = ()
    schema_version: str = SCHEMA_VERSION

    def __post_init__(self) -> None:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError(f"unsupported schema_version: {self.schema_version!r}")
        if isinstance(self.frame_id, bool) or not isinstance(self.frame_id, int) or self.frame_id < 0:
            raise ValueError("frame_id must be a non-negative integer")
        timestamp = _require_number(self.timestamp, "timestamp")
        if timestamp < 0:
            raise ValueError("timestamp must be non-negative")
        for detection in self.detections:
            detection.bbox.validate_within(self.image.width, self.image.height)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "FrameResult":
        image_data = data.get("image")
        if not isinstance(image_data, Mapping):
            raise ValueError("image must be an object")
        raw_detections = data.get("detections")
        if not isinstance(raw_detections, list):
            raise ValueError("detections must be an array; use [] when empty")
        return cls(
            schema_version=data.get("schema_version"),
            frame_id=data.get("frame_id"),
            timestamp=_require_number(data.get("timestamp"), "timestamp"),
            image=FrameImage(
                width=image_data.get("width"),
                height=image_data.get("height"),
            ),
            detections=tuple(Detection.from_dict(item) for item in raw_detections),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "frame_id": self.frame_id,
            "timestamp": self.timestamp,
            "image": {"width": self.image.width, "height": self.image.height},
            "detections": [item.to_dict() for item in self.detections],
        }


@dataclass(frozen=True, slots=True)
class OccluderRef:
    object_id: str
    class_name: str

    def __post_init__(self) -> None:
        if not OBJECT_ID_PATTERN.fullmatch(self.object_id):
            raise ValueError("occluder object_id has an invalid format")
        _require_class_name(self.class_name)

    def to_dict(self) -> dict[str, str]:
        return {"object_id": self.object_id, "class_name": self.class_name}


@dataclass(frozen=True, slots=True)
class TrackObservation:
    """One bounded history entry retained by Object Memory."""

    timestamp: float
    bbox: BoundingBox | None
    position: PositionRegion | None
    visible: bool
    confidence: float | None = None

    def __post_init__(self) -> None:
        if _require_number(self.timestamp, "observation.timestamp") < 0:
            raise ValueError("observation.timestamp must be non-negative")
        if self.confidence is not None:
            value = _require_number(self.confidence, "observation.confidence")
            if not 0 <= value <= 1:
                raise ValueError("observation.confidence must be between 0 and 1")


@dataclass(slots=True)
class ObjectState:
    """B-owned state. ``to_public_dict`` yields the B-to-C v1.0 shape."""

    object_id: str
    class_name: str
    state: ObjectStatus
    position: PositionRegion | None
    last_position: PositionRegion | None
    last_seen: float
    occluded_by: OccluderRef | None
    confidence: float
    state_reason: StateReason
    bbox: BoundingBox | None = None
    last_bbox: BoundingBox | None = None
    missing_frames: int = 0
    visible_frames: int = 0
    occlusion_break_frames: int = 0
    history: list[TrackObservation] = field(default_factory=list, repr=False)

    def __post_init__(self) -> None:
        if not OBJECT_ID_PATTERN.fullmatch(self.object_id):
            raise ValueError("object_id must look like 'key_01'")
        _require_class_name(self.class_name)
        if _require_number(self.last_seen, "last_seen") < 0:
            raise ValueError("last_seen must be non-negative")
        value = _require_number(self.confidence, "confidence")
        if not 0 <= value <= 1:
            raise ValueError("confidence must be between 0 and 1")
        if self.missing_frames < 0 or self.visible_frames < 0 or self.occlusion_break_frames < 0:
            raise ValueError("frame counters must be non-negative")
        if self.state in {ObjectStatus.OCCLUDED, ObjectStatus.LOST} and self.position is not None:
            raise ValueError("OCCLUDED and LOST objects must have position=None")
        if self.state is ObjectStatus.OCCLUDED and self.occluded_by is None:
            raise ValueError("OCCLUDED objects must identify an occluder")
        if self.state is ObjectStatus.LOST and self.occluded_by is not None:
            raise ValueError("LOST objects must not retain occluded_by")

    def add_observation(self, observation: TrackObservation, history_limit: int = 20) -> None:
        if history_limit < 1:
            raise ValueError("history_limit must be positive")
        self.history.append(observation)
        if len(self.history) > history_limit:
            del self.history[:-history_limit]

    def to_public_dict(self) -> dict[str, Any]:
        return {
            "object_id": self.object_id,
            "class_name": self.class_name,
            "state": self.state.value,
            "position": self.position.value if self.position else None,
            "last_position": self.last_position.value if self.last_position else None,
            "last_seen": self.last_seen,
            "occluded_by": self.occluded_by.to_dict() if self.occluded_by else None,
            "confidence": self.confidence,
            "state_reason": self.state_reason.value,
        }
