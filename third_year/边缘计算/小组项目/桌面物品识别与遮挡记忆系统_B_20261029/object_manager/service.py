"""Stable boundary used by member A input and member C MCP handlers."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from threading import RLock
from typing import Any

from memory.database import SQLiteObjectStore
from .manager import ObjectManager, ObjectManagerConfig
from .diagnostics import FrameDebugReport
from .models import CLASS_NAME_PATTERN, ObjectState
from .validation import FrameSequenceValidator


class QueryValidationError(ValueError):
    """Invalid B-to-C query arguments."""


class BService:
    """Single public entry point for the member B subsystem.

    Member A calls ``ingest_frame`` with the frozen A-to-B payload. Member C's
    MCP handlers call ``find_object`` and ``list_objects`` with request objects
    matching the frozen B-to-C interface.
    """

    def __init__(
        self,
        config: ObjectManagerConfig | None = None,
        *,
        database_path: str | Path | None = None,
    ) -> None:
        self._lock = RLock()
        self.manager = ObjectManager(config)
        self.sequence_validator = FrameSequenceValidator()
        self._store = SQLiteObjectStore(database_path) if database_path is not None else None
        if self._store is not None:
            snapshot = self._store.load_snapshot()
            self.manager.restore(
                snapshot.states,
                last_frame_id=snapshot.last_frame_id,
                last_timestamp=snapshot.last_timestamp,
            )
            self.sequence_validator.previous_frame_id = snapshot.last_frame_id
            self.sequence_validator.previous_timestamp = snapshot.last_timestamp

    def ingest_frame(self, payload: Mapping[str, Any]) -> list[dict[str, Any]]:
        with self._lock:
            frame = self.sequence_validator.validate(payload)
            states = self.manager.update(frame)
            if self._store is not None:
                self._store.save_snapshot(
                    states,
                    last_frame_id=frame.frame_id,
                    last_timestamp=frame.timestamp,
                )
            return [state.to_public_dict() for state in states]

    def find_object(self, request: Mapping[str, Any]) -> dict[str, Any]:
        with self._lock:
            self._validate_request_keys(
                request,
                allowed={"class_name"},
                required={"class_name"},
                tool_name="find_object",
            )
            class_name = request["class_name"]
            if not isinstance(class_name, str) or not CLASS_NAME_PATTERN.fullmatch(class_name):
                raise QueryValidationError(
                    "find_object.class_name must be lower-case English snake_case"
                )
            return {"object": self.manager.find_object(class_name)}

    def list_objects(self, request: Mapping[str, Any] | None = None) -> dict[str, Any]:
        with self._lock:
            request = {} if request is None else request
            self._validate_request_keys(
                request,
                allowed={"include_non_visible"},
                required=set(),
                tool_name="list_objects",
            )
            include_non_visible = request.get("include_non_visible", False)
            if not isinstance(include_non_visible, bool):
                raise QueryValidationError("list_objects.include_non_visible must be a boolean")
            return {
                "objects": self.manager.list_objects(
                    include_non_visible=include_non_visible
                )
            }

    def get_state(self, object_id: str) -> ObjectState | None:
        """Internal diagnostic access; not part of the MCP response contract."""

        with self._lock:
            return self.manager.memory.get(object_id)

    def get_last_debug_report(self) -> FrameDebugReport | None:
        """Internal diagnostics; not part of the frozen B-to-C MCP contract."""

        with self._lock:
            return self.manager.last_debug_report

    @property
    def database_path(self) -> Path | None:
        return self._store.path if self._store is not None else None

    def close(self) -> None:
        with self._lock:
            if self._store is not None:
                self._store.close()
                self._store = None

    def __enter__(self) -> "BService":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    @staticmethod
    def _validate_request_keys(
        request: Mapping[str, Any],
        *,
        allowed: set[str],
        required: set[str],
        tool_name: str,
    ) -> None:
        if not isinstance(request, Mapping):
            raise QueryValidationError(f"{tool_name} request must be an object")
        missing = sorted(required - set(request))
        if missing:
            raise QueryValidationError(
                f"{tool_name} missing required field(s): {', '.join(missing)}"
            )
        extra = sorted(set(request) - allowed)
        if extra:
            raise QueryValidationError(
                f"{tool_name} contains unknown field(s): {', '.join(extra)}"
            )
