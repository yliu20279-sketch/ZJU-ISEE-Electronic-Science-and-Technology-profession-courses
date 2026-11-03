"""Run ObjectManager over one simulated A-output JSONL sequence."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from object_manager.manager import ObjectManager
from object_manager.validation import FrameSequenceValidator, FrameValidationError


def run(path: Path) -> int:
    validator = FrameSequenceValidator()
    manager = ObjectManager()
    with path.open("r", encoding="utf-8") as stream:
        for line_number, raw_line in enumerate(stream, start=1):
            if not raw_line.strip():
                continue
            try:
                frame = validator.validate(json.loads(raw_line))
            except (json.JSONDecodeError, FrameValidationError) as exc:
                raise ValueError(f"{path}:{line_number}: {exc}") from exc
            states = manager.update(frame)
            summary = ", ".join(
                f"{item.object_id}:{item.state.value}:missing={item.missing_frames}"
                for item in states
            ) or "none"
            print(f"frame={frame.frame_id} objects=[{summary}]")

    print(json.dumps({"objects": manager.list_objects(include_non_visible=True)}, indent=2))
    return len(manager.memory.all())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path)
    args = parser.parse_args()
    try:
        run(args.jsonl)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
