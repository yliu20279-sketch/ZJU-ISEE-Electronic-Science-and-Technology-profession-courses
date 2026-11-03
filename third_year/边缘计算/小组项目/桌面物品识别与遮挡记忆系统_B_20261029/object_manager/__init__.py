"""Member B object-management package."""

from typing import Any

from .models import (
    BoundingBox,
    Detection,
    FrameImage,
    FrameResult,
    ObjectState,
    ObjectStatus,
    OccluderRef,
    PositionRegion,
    StateReason,
    TrackObservation,
)

__all__ = [
    "BoundingBox",
    "Detection",
    "FrameImage",
    "FrameResult",
    "ObjectState",
    "ObjectStatus",
    "OccluderRef",
    "PositionRegion",
    "StateReason",
    "TrackObservation",
    "ObjectManager",
    "ObjectManagerConfig",
    "BService",
    "QueryValidationError",
    "FrameDebugReport",
]


def __getattr__(name: str) -> Any:
    """Lazy public imports avoid cycles with the independent SQLite reader."""

    if name in {"ObjectManager", "ObjectManagerConfig"}:
        from .manager import ObjectManager, ObjectManagerConfig

        return {
            "ObjectManager": ObjectManager,
            "ObjectManagerConfig": ObjectManagerConfig,
        }[name]
    if name in {"BService", "QueryValidationError"}:
        from .service import BService, QueryValidationError

        return {
            "BService": BService,
            "QueryValidationError": QueryValidationError,
        }[name]
    if name == "FrameDebugReport":
        from .diagnostics import FrameDebugReport

        return FrameDebugReport
    raise AttributeError(name)
