"""Standalone member-B demo with human-readable output and JSONL diagnostics."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from object_manager import BService


def run_demo(
    input_path: Path,
    log_path: Path,
    database_path: Path | None = None,
) -> int:
    service = BService(database_path=database_path)
    frame_count = 0
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as source, log_path.open(
        "w", encoding="utf-8"
    ) as log:
        for line_number, raw_line in enumerate(source, start=1):
            if not raw_line.strip():
                continue
            try:
                payload = json.loads(raw_line)
                service.ingest_frame(payload)
            except (json.JSONDecodeError, ValueError) as exc:
                raise ValueError(f"{input_path}:{line_number}: {exc}") from exc

            report = service.get_last_debug_report()
            if report is None:
                raise RuntimeError("ObjectManager did not produce a debug report")
            report_dict = report.to_dict()
            log.write(json.dumps(report_dict, ensure_ascii=False) + "\n")
            frame_count += 1

            transition_text = ", ".join(
                f"{item.object_id}:{item.previous_state or 'NEW'}->{item.current_state}"
                f"({item.current_reason})"
                for item in report.transitions
            ) or "none"
            evidence_text = ", ".join(
                f"{item['target_id']}<-{item['candidate_id']} score={item['score']}"
                for item in report.occlusion_evidence
            ) or "none"
            print(
                f"frame={report.frame_id} accepted={report.accepted_detection_count} "
                f"filtered={report.filtered_detection_count} "
                f"transitions=[{transition_text}] evidence=[{evidence_text}]"
            )

    print(f"frames={frame_count} debug_log={log_path.resolve()}")
    if service.database_path is not None:
        print(f"database={service.database_path.resolve()}")
    print(json.dumps(service.list_objects({"include_non_visible": True}), indent=2))
    service.close()
    return frame_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="A-to-B JSONL frame sequence")
    parser.add_argument(
        "--log",
        type=Path,
        default=Path("logs/b_demo_debug.jsonl"),
        help="output JSONL diagnostic log",
    )
    parser.add_argument(
        "--database",
        type=Path,
        default=None,
        help="optional live SQLite ObjectMemory database",
    )
    args = parser.parse_args()
    try:
        run_demo(args.jsonl, args.log, args.database)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
