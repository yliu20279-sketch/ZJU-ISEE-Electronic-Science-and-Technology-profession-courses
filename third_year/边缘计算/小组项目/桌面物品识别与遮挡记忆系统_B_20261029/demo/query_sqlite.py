"""Simulate member C querying B's live SQLite ObjectMemory database."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sqlite3
import sys

from memory.database import SQLiteObjectReader


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    subparsers = parser.add_subparsers(dest="command", required=True)

    find_parser = subparsers.add_parser("find")
    find_parser.add_argument("class_name")

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--include-non-visible", action="store_true")

    args = parser.parse_args()
    try:
        with SQLiteObjectReader(args.database) as reader:
            if args.command == "find":
                result = reader.find_object(args.class_name)
            else:
                result = reader.list_objects(
                    include_non_visible=args.include_non_visible
                )
            print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, RuntimeError, sqlite3.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
