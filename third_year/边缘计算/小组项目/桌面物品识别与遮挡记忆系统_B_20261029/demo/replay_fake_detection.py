"""Validate and replay simulated member A JSONL frame data."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

from object_manager.validation import FrameSequenceValidator, FrameValidationError


def replay(path: Path, delay: float = 0.0) -> int:
    validator = FrameSequenceValidator()
    frame_count = 0
    detection_count = 0

    with path.open("r", encoding="utf-8") as stream:
        for line_number, raw_line in enumerate(stream, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                payload = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc.msg}") from exc
            try:
                frame = validator.validate(payload)
            except FrameValidationError as exc:
                raise ValueError(f"{path}:{line_number}: {exc}") from exc

            names = ", ".join(item.class_name for item in frame.detections) or "none"
            print(
                f"frame={frame.frame_id} time={frame.timestamp:.3f} "
                f"detections={len(frame.detections)} classes=[{names}]"
            )
            frame_count += 1
            detection_count += len(frame.detections)
            if delay:
                time.sleep(delay)

    print(f"validated_frames={frame_count} total_detections={detection_count}")
    return frame_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="path to a simulated A-output JSONL file")
    parser.add_argument("--delay", type=float, default=0.0, help="seconds between frames")
    args = parser.parse_args()
    if args.delay < 0:
        parser.error("--delay must not be negative")
    try:
        replay(args.jsonl, args.delay)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
