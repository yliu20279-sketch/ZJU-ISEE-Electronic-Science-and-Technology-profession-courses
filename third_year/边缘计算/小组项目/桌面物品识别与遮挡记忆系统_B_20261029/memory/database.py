"""SQLite persistence for ObjectMemory snapshots."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import sqlite3
from threading import RLock
from typing import Iterable

from object_manager.models import (
    BoundingBox,
    ObjectState,
    ObjectStatus,
    OccluderRef,
    PositionRegion,
    StateReason,
    TrackObservation,
)


DATABASE_SCHEMA_VERSION = 1


@dataclass(frozen=True, slots=True)
class StoredSnapshot:
    states: tuple[ObjectState, ...]
    last_frame_id: int | None
    last_timestamp: float | None


class SQLiteObjectStore:
    """Stores one atomic snapshot of current objects and bounded histories."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()
        self._connection = sqlite3.connect(self.path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.execute("PRAGMA journal_mode = WAL")
        self._create_schema()

    def close(self) -> None:
        with self._lock:
            self._connection.close()

    def _create_schema(self) -> None:
        with self._lock, self._connection:
            self._connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS metadata (
                    key TEXT PRIMARY KEY,
                    value TEXT
                );

                CREATE TABLE IF NOT EXISTS objects (
                    object_id TEXT PRIMARY KEY,
                    class_name TEXT NOT NULL,
                    state TEXT NOT NULL,
                    position TEXT,
                    last_position TEXT,
                    last_seen REAL NOT NULL,
                    occluded_by TEXT,
                    confidence REAL NOT NULL,
                    state_reason TEXT NOT NULL,
                    bbox TEXT,
                    last_bbox TEXT,
                    missing_frames INTEGER NOT NULL,
                    visible_frames INTEGER NOT NULL,
                    occlusion_break_frames INTEGER NOT NULL
                );

                CREATE TABLE IF NOT EXISTS observations (
                    object_id TEXT NOT NULL,
                    sequence_index INTEGER NOT NULL,
                    timestamp REAL NOT NULL,
                    bbox TEXT,
                    position TEXT,
                    visible INTEGER NOT NULL,
                    confidence REAL,
                    PRIMARY KEY (object_id, sequence_index),
                    FOREIGN KEY (object_id) REFERENCES objects(object_id)
                        ON DELETE CASCADE
                );

                CREATE INDEX IF NOT EXISTS idx_objects_class_name
                    ON objects(class_name);
                CREATE INDEX IF NOT EXISTS idx_observations_timestamp
                    ON observations(timestamp);
                """
            )
            current = self._connection.execute("PRAGMA user_version").fetchone()[0]
            if current not in (0, DATABASE_SCHEMA_VERSION):
                raise RuntimeError(
                    f"unsupported SQLite schema version {current}; "
                    f"expected {DATABASE_SCHEMA_VERSION}"
                )
            self._connection.execute(f"PRAGMA user_version = {DATABASE_SCHEMA_VERSION}")

    def save_snapshot(
        self,
        states: Iterable[ObjectState],
        *,
        last_frame_id: int | None,
        last_timestamp: float | None,
    ) -> None:
        state_list = tuple(states)
        with self._lock, self._connection:
            self._connection.execute("DELETE FROM observations")
            self._connection.execute("DELETE FROM objects")
            for state in state_list:
                self._connection.execute(
                    """
                    INSERT INTO objects (
                        object_id, class_name, state, position, last_position,
                        last_seen, occluded_by, confidence, state_reason,
                        bbox, last_bbox,
                        missing_frames, visible_frames, occlusion_break_frames
                    ) VALUES (
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?
                    )
                    """,
                    (
                        state.object_id,
                        state.class_name,
                        state.state.value,
                        state.position.value if state.position else None,
                        state.last_position.value if state.last_position else None,
                        state.last_seen,
                        self._occluder_json(state.occluded_by),
                        state.confidence,
                        state.state_reason.value,
                        self._bbox_json(state.bbox),
                        self._bbox_json(state.last_bbox),
                        state.missing_frames,
                        state.visible_frames,
                        state.occlusion_break_frames,
                    ),
                )
                for index, observation in enumerate(state.history):
                    self._connection.execute(
                        """
                        INSERT INTO observations (
                            object_id, sequence_index, timestamp,
                            bbox, position, visible, confidence
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            state.object_id,
                            index,
                            observation.timestamp,
                            self._bbox_json(observation.bbox),
                            observation.position.value if observation.position else None,
                            int(observation.visible),
                            observation.confidence,
                        ),
                    )
            self._set_metadata("last_frame_id", last_frame_id)
            self._set_metadata("last_timestamp", last_timestamp)

    def load_snapshot(self) -> StoredSnapshot:
        with self._lock:
            rows = self._connection.execute(
                "SELECT * FROM objects ORDER BY object_id"
            ).fetchall()
            states: list[ObjectState] = []
            for row in rows:
                occluder = None
                if row["occluded_by"] is not None:
                    occluder_data = json.loads(row["occluded_by"])
                    occluder = OccluderRef(
                        occluder_data["object_id"],
                        occluder_data["class_name"],
                    )
                state = ObjectState(
                    object_id=row["object_id"],
                    class_name=row["class_name"],
                    state=ObjectStatus(row["state"]),
                    position=PositionRegion(row["position"]) if row["position"] else None,
                    last_position=(
                        PositionRegion(row["last_position"])
                        if row["last_position"]
                        else None
                    ),
                    last_seen=row["last_seen"],
                    occluded_by=occluder,
                    confidence=row["confidence"],
                    state_reason=StateReason(row["state_reason"]),
                    bbox=self._bbox_from_json(row["bbox"]),
                    last_bbox=self._bbox_from_json(row["last_bbox"]),
                    missing_frames=row["missing_frames"],
                    visible_frames=row["visible_frames"],
                    occlusion_break_frames=row["occlusion_break_frames"],
                )
                observation_rows = self._connection.execute(
                    """
                    SELECT * FROM observations
                    WHERE object_id = ?
                    ORDER BY sequence_index
                    """,
                    (state.object_id,),
                ).fetchall()
                state.history.extend(
                    TrackObservation(
                        timestamp=observation["timestamp"],
                        bbox=self._bbox_from_json(observation["bbox"]),
                        position=(
                            PositionRegion(observation["position"])
                            if observation["position"]
                            else None
                        ),
                        visible=bool(observation["visible"]),
                        confidence=observation["confidence"],
                    )
                    for observation in observation_rows
                )
                states.append(state)
            return StoredSnapshot(
                states=tuple(states),
                last_frame_id=self._get_int_metadata("last_frame_id"),
                last_timestamp=self._get_float_metadata("last_timestamp"),
            )

    def _set_metadata(self, key: str, value: int | float | None) -> None:
        self._connection.execute(
            """
            INSERT INTO metadata(key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """,
            (key, None if value is None else str(value)),
        )

    def _get_int_metadata(self, key: str) -> int | None:
        value = self._get_metadata(key)
        return int(value) if value is not None else None

    def _get_float_metadata(self, key: str) -> float | None:
        value = self._get_metadata(key)
        return float(value) if value is not None else None

    def _get_metadata(self, key: str) -> str | None:
        row = self._connection.execute(
            "SELECT value FROM metadata WHERE key = ?", (key,)
        ).fetchone()
        return row["value"] if row and row["value"] is not None else None

    @staticmethod
    def _bbox_json(bbox: BoundingBox | None) -> str | None:
        if bbox is None:
            return None
        return json.dumps(
            {"x1": bbox.x1, "y1": bbox.y1, "x2": bbox.x2, "y2": bbox.y2},
            separators=(",", ":"),
        )

    @staticmethod
    def _bbox_from_json(value: str | None) -> BoundingBox | None:
        if value is None:
            return None
        data = json.loads(value)
        return BoundingBox(data["x1"], data["y1"], data["x2"], data["y2"])

    @staticmethod
    def _occluder_json(occluder: OccluderRef | None) -> str | None:
        if occluder is None:
            return None
        return json.dumps(occluder.to_dict(), separators=(",", ":"))


class SQLiteObjectReader:
    """Read-only database view intended for member C's MCP process."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        if not self.path.is_file():
            raise FileNotFoundError(f"ObjectMemory database does not exist: {self.path}")
        uri = f"file:{self.path.resolve().as_posix()}?mode=ro"
        self._connection = sqlite3.connect(uri, uri=True, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA query_only = ON")
        self._lock = RLock()
        version = self._connection.execute("PRAGMA user_version").fetchone()[0]
        if version != DATABASE_SCHEMA_VERSION:
            self.close()
            raise RuntimeError(
                f"unsupported SQLite schema version {version}; "
                f"expected {DATABASE_SCHEMA_VERSION}"
            )

    def find_object(self, class_name: str) -> dict[str, object]:
        with self._lock:
            row = self._connection.execute(
                """
                SELECT * FROM objects
                WHERE class_name = ?
                ORDER BY last_seen DESC, object_id DESC
                LIMIT 1
                """,
                (class_name,),
            ).fetchone()
            return {"object": self._public_object(row) if row else None}

    def list_objects(self, *, include_non_visible: bool = False) -> dict[str, object]:
        with self._lock:
            if include_non_visible:
                rows = self._connection.execute(
                    "SELECT * FROM objects ORDER BY object_id"
                ).fetchall()
            else:
                rows = self._connection.execute(
                    """
                    SELECT * FROM objects
                    WHERE state = 'VISIBLE' AND missing_frames = 0
                    ORDER BY object_id
                    """
                ).fetchall()
            return {"objects": [self._public_object(row) for row in rows]}

    def metadata(self) -> dict[str, int | float | None]:
        with self._lock:
            values = {
                row["key"]: row["value"]
                for row in self._connection.execute(
                    "SELECT key, value FROM metadata"
                ).fetchall()
            }
            return {
                "last_frame_id": (
                    int(values["last_frame_id"])
                    if values.get("last_frame_id") is not None
                    else None
                ),
                "last_timestamp": (
                    float(values["last_timestamp"])
                    if values.get("last_timestamp") is not None
                    else None
                ),
            }

    def close(self) -> None:
        with self._lock:
            self._connection.close()

    def __enter__(self) -> "SQLiteObjectReader":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    @staticmethod
    def _public_object(row: sqlite3.Row) -> dict[str, object]:
        occluded_by = None
        if row["occluded_by"] is not None:
            occluded_by = json.loads(row["occluded_by"])
        return {
            "object_id": row["object_id"],
            "class_name": row["class_name"],
            "state": row["state"],
            "position": row["position"],
            "last_position": row["last_position"],
            "last_seen": row["last_seen"],
            "occluded_by": occluded_by,
            "confidence": row["confidence"],
            "state_reason": row["state_reason"],
        }
