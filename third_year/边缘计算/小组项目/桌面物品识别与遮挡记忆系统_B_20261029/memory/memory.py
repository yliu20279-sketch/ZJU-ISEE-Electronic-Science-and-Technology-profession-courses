"""Bounded in-memory ObjectState repository."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
import re

from object_manager.models import ObjectState, ObjectStatus


class ObjectMemory:
    """Owns tracked objects and stable per-class ID counters."""

    def __init__(self, *, history_limit: int = 20) -> None:
        if history_limit < 1:
            raise ValueError("history_limit must be positive")
        self.history_limit = history_limit
        self._objects: dict[str, ObjectState] = {}
        self._next_ids: defaultdict[str, int] = defaultdict(lambda: 1)

    def allocate_id(self, class_name: str) -> str:
        while True:
            number = self._next_ids[class_name]
            self._next_ids[class_name] += 1
            candidate = f"{class_name}_{number:02d}"
            if candidate not in self._objects:
                return candidate

    def add(self, state: ObjectState) -> None:
        if state.object_id in self._objects:
            raise ValueError(f"duplicate object_id: {state.object_id}")
        self._objects[state.object_id] = state
        match = re.fullmatch(rf"{re.escape(state.class_name)}_([0-9]+)", state.object_id)
        if match:
            self._next_ids[state.class_name] = max(
                self._next_ids[state.class_name],
                int(match.group(1)) + 1,
            )

    def get(self, object_id: str) -> ObjectState | None:
        return self._objects.get(object_id)

    def require(self, object_id: str) -> ObjectState:
        state = self.get(object_id)
        if state is None:
            raise KeyError(f"unknown object_id: {object_id}")
        return state

    def all(self) -> tuple[ObjectState, ...]:
        return tuple(self._objects.values())

    def by_class(self, class_name: str) -> tuple[ObjectState, ...]:
        return tuple(item for item in self._objects.values() if item.class_name == class_name)

    def find_object(self, class_name: str) -> ObjectState | None:
        """Return the most recently seen primary instance for a class."""

        candidates = self.by_class(class_name)
        if not candidates:
            return None
        return max(candidates, key=lambda item: (item.last_seen, item.object_id))

    def list_objects(self, *, include_non_visible: bool = False) -> tuple[ObjectState, ...]:
        objects: Iterable[ObjectState] = self._objects.values()
        if not include_non_visible:
            objects = (
                item
                for item in objects
                if item.state is ObjectStatus.VISIBLE and item.missing_frames == 0
            )
        return tuple(sorted(objects, key=lambda item: item.object_id))
