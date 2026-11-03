"""Read the B module's SQLite object snapshot without modifying its database."""

from contextlib import closing
import json
import math
import os
from pathlib import Path
import re
import sqlite3

from jsonschema import Draft202012Validator


PROJECT_ROOT = Path(__file__).resolve().parent
CONFIG_PATH = PROJECT_ROOT / "desk_config.json"
CONTRACT_PATH = PROJECT_ROOT / "b_to_c_interface.json"
FIELDS = (
    "object_id", "class_name", "state", "position", "last_position",
    "last_seen", "occluded_by", "confidence", "state_reason",
)
SELECT_FIELDS = ", ".join(FIELDS)


class DatabaseQueryError(Exception):
    """An unavailable or inconsistent database must not look like no history."""


def configured_database_and_aliases():
    """Resolve relative database paths against the project, never the shell cwd."""
    try:
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
        database_path = os.environ.get("DESK_DB_PATH") or config["database_path"]
        aliases = config.get("class_aliases", {})
        if not isinstance(database_path, str) or not database_path.strip():
            raise ValueError("database_path must be a nonempty string")
        if not isinstance(aliases, dict) or not all(
            isinstance(key, str) and isinstance(value, str)
            and re.fullmatch(r"[a-z][a-z0-9_]*", value)
            for key, value in aliases.items()
        ):
            raise ValueError("class_aliases must map names to canonical class names")
        path = Path(database_path).expanduser()
        if not path.is_absolute():
            path = PROJECT_ROOT / path
        return ObjectDatabase(path), aliases
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise DatabaseQueryError("寻物服务配置无法读取，请检查数据库路径及类别映射配置。") from exc


def normalize_class_name(class_name, aliases):
    if not isinstance(class_name, str):
        raise DatabaseQueryError("物品类别必须是字符串。")
    normalized = class_name.strip().lower()
    normalized = aliases.get(normalized, normalized)
    if len(normalized) > 128 or not re.fullmatch(r"[a-z][a-z0-9_]*", normalized):
        raise DatabaseQueryError("请使用英文规范类别名，例如 key 或 book；中文别名需要先配置。")
    return normalized


class ObjectDatabase:
    def __init__(self, path):
        self.path = Path(path).resolve()
        try:
            contract = json.loads(CONTRACT_PATH.read_text(encoding="utf-8-sig"))
            self.validator = Draft202012Validator({
                "$defs": contract["$defs"],
                "$ref": "#/$defs/object_state",
            })
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise DatabaseQueryError("物品状态接口定义无法读取，暂时不能查询。") from exc

    def _select(self, suffix, parameters=()):
        try:
            # mode=ro prevents sqlite3 from silently creating an empty database.
            # Close each connection to see B's latest committed snapshot next call.
            with closing(sqlite3.connect(
                self.path.as_uri() + "?mode=ro", uri=True, timeout=2.0,
            )) as connection:
                connection.row_factory = sqlite3.Row
                connection.execute("PRAGMA query_only = ON")
                rows = connection.execute(
                    f"SELECT {SELECT_FIELDS} FROM objects {suffix}", parameters,
                ).fetchall()
            return [self._decode(row) for row in rows]
        except sqlite3.Error as exc:
            raise DatabaseQueryError(
                "暂时无法读取物品数据库，请检查文件是否存在、表结构是否正确或数据库是否被占用。"
            ) from exc

    def _decode(self, row):
        obj = dict(row)
        try:
            if obj["occluded_by"] is not None:
                obj["occluded_by"] = json.loads(obj["occluded_by"])
        except (ValueError, TypeError) as exc:
            raise DatabaseQueryError("物品数据库的遮挡信息格式错误，暂时不能可靠回答。") from exc

        if not self.validator.is_valid(obj):
            raise DatabaseQueryError("物品数据库存在不符合 B/C 接口的状态记录，暂时不能可靠回答。")
        if not all(math.isfinite(obj[field]) for field in ("last_seen", "confidence")):
            raise DatabaseQueryError("物品数据库存在无效的时间或可信度数值。")
        if obj["state"] in ("OCCLUDED", "LOST") and obj["position"] is not None:
            raise DatabaseQueryError("不可见物品却包含已确认的当前位置，请检查 B 的状态数据。")
        if obj["state"] == "LOST" and obj["occluded_by"] is not None:
            raise DatabaseQueryError("丢失物品仍包含遮挡对象，请检查 B 的状态数据。")
        return obj

    def find_object(self, class_name):
        objects = self._select(
            "WHERE class_name = ? ORDER BY object_id LIMIT 2", (class_name,),
        )
        if len(objects) > 1:
            raise DatabaseQueryError("同类别出现多条物品记录，与每类只有一条记录的约定不符。")
        return {"object": objects[0] if objects else None}

    def list_objects(self, include_non_visible=True, include_lost=False):
        if not isinstance(include_non_visible, bool):
            raise DatabaseQueryError("include_non_visible 必须是 true 或 false。")
        if not isinstance(include_lost, bool):
            raise DatabaseQueryError("include_lost 必须是 true 或 false。")
        states = ["VISIBLE"]
        if include_non_visible:
            states.append("OCCLUDED")
        if include_lost:
            states.append("LOST")
        placeholders = ", ".join("?" for _ in states)
        objects = self._select(
            f"WHERE state IN ({placeholders}) ORDER BY object_id", tuple(states),
        )
        if len({obj["class_name"] for obj in objects}) != len(objects):
            raise DatabaseQueryError("同类别出现多条物品记录，与每类只有一条记录的约定不符。")
        return {"objects": objects}
