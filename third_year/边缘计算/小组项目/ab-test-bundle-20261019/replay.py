"""Replay A's recorded detections through member B's code and check the results.

Standard library only; needs B's code (the folder containing ``object_manager``).

    python replay.py --b-root "<B 的代码目录>"            # run every scenario
    python replay.py --b-root "<B 的代码目录>" --compare  # also compare with A's results

For each scenario in scenarios.json this creates results/<name>.db (B's SQLite),
results/<name>.b_to_c.json (final find_object + list_objects, what C receives)
and results/<name>.timeline.jsonl (list_objects after every frame, for C).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
THRESHOLD_SECONDS = {  # B's AB_INTEGRATION_HANDOFF §9: frame thresholds from the frame rate
    "temporary_missing_frames": 0.4,
    "occlusion_check_from_missing_frames": 0.6,
    "lost_after_missing_frames": 2.0,
    "cover_removed_grace_frames": 0.4,
}


def evaluate(expect: dict, timeline: list[dict]) -> list[tuple[str, bool, str]]:
    key = [(e["t"], o) for e in timeline for o in e["objects"] if o["object_id"] == "key_01"]
    ids = list(dict.fromkeys(o["object_id"] for e in timeline for o in e["objects"]))
    results = []
    if expect.get("single_id_per_class"):
        extra = [i for i in ids if not i.endswith("_01")]
        results.append(("每类物品只有一个 ID", not extra, ", ".join(extra) or "ok"))
    if expect.get("single_key_id"):
        extra = [i for i in ids if i.startswith("key_") and i != "key_01"]
        results.append(("钥匙只有 key_01", not extra, ", ".join(extra) or "ok"))
    for state in expect.get("key_never", []):
        hit = next((t for t, o in key if o["state"] == state), None)
        results.append((f"钥匙从不 {state}", hit is None, "ok" if hit is None else f"{state} at {hit:.1f}s"))
    if "key_occluded_by" in expect:
        first = next(((t, o) for t, o in key if o["state"] == "OCCLUDED"), None)
        by = (first[1]["occluded_by"] or {}).get("class_name") if first else None
        results.append((f"钥匙被 {expect['key_occluded_by']} 遮挡", by == expect["key_occluded_by"],
                        f"OCCLUDED at {first[0]:.1f}s by {first[1]['occluded_by']['object_id']}" if first else "never OCCLUDED"))
    if expect.get("key_reappears"):
        states = [o["state"] for _t, o in key]
        ok = "OCCLUDED" in states and "VISIBLE" in states[states.index("OCCLUDED"):]
        results.append(("遮挡后恢复 VISIBLE", ok, "ok" if ok else "not seen"))
    if "key_final" in expect:
        final = key[-1][1]["state"] if key else None
        results.append((f"钥匙最终 {expect['key_final']}", final == expect["key_final"], str(final)))
    return results


def run(scenario: dict, service_cls, config_cls, fps: float, out: Path) -> dict:
    config = config_cls(**{k: max(1, round(fps * s)) for k, s in THRESHOLD_SECONDS.items()})
    database = out / f"{scenario['name']}.db"
    for suffix in ("", "-wal", "-shm"):
        Path(f"{database}{suffix}").unlink(missing_ok=True)
    service = service_cls(config, database_path=database)
    timeline, frame_id, start = [], 0, None
    with (out / f"{scenario['name']}.timeline.jsonl").open("w", encoding="utf-8") as stream:
        for name in scenario["files"]:
            for line in (HERE / "jsonl" / name).read_text(encoding="utf-8").splitlines():
                frame = json.loads(line)
                frame_id += 1
                frame["frame_id"] = frame_id  # each file starts at 1; B needs increasing IDs
                service.ingest_frame(frame)
                start = frame["timestamp"] if start is None else start
                listed = service.list_objects({"include_non_visible": True})["objects"]
                entry = {"t": round(frame["timestamp"] - start, 2), "frame_id": frame_id,
                         "timestamp": frame["timestamp"], "objects": listed}
                timeline.append(entry)
                stream.write(json.dumps(entry, ensure_ascii=False) + "\n")
    final = {"find_object_key": service.find_object({"class_name": "key"}),
             "list_objects": service.list_objects({"include_non_visible": True})}
    service.close()
    (out / f"{scenario['name']}.b_to_c.json").write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding="utf-8")
    transitions, previous = [], None
    for entry in timeline:
        for o in entry["objects"]:
            if o["object_id"] == "key_01" and o["state"] != previous:
                transitions.append(f"{entry['t']:.1f}s {o['state']}")
                previous = o["state"]
    return {"frames": len(timeline), "objects": sorted(o["object_id"] for o in final["list_objects"]["objects"]),
            "key_transitions": transitions, "checks": evaluate(scenario.get("expect", {}), timeline)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--b-root", type=Path, required=True, help="B 的代码目录（包含 object_manager 的那一层）")
    parser.add_argument("--out", type=Path, default=HERE / "results")
    parser.add_argument("--compare", action="store_true", help="与 A 的参考结果 expected/summary.json 对比")
    args = parser.parse_args()
    sys.path.insert(0, str(args.b_root.resolve()))
    from object_manager import BService, ObjectManagerConfig

    spec = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    args.out.mkdir(parents=True, exist_ok=True)
    summary, graded, passed = {}, 0, 0
    for scenario in spec["scenarios"]:
        result = run(scenario, BService, ObjectManagerConfig, spec["fps"], args.out)
        summary[scenario["name"]] = {k: v for k, v in result.items() if k != "checks"}
        ok = all(c[1] for c in result["checks"])
        if not scenario.get("informational"):
            graded += 1
            passed += ok
        mark = "INFO" if scenario.get("informational") else ("PASS" if ok else "FAIL")
        print(f"[{mark}] {scenario['name']:30} {' -> '.join(result['key_transitions'])}  objects={result['objects']}")
        for name, good, detail in result["checks"]:
            if not good:
                print(f"         x {name}: {detail}")
    print(f"\n{passed}/{graded} graded scenarios pass; outputs in {args.out}")
    (args.out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.compare:
        expected = json.loads((HERE / "expected" / "summary.json").read_text(encoding="utf-8"))
        diffs = [n for n in expected if expected[n] != summary.get(n)]
        print("与 A 的参考结果一致" if not diffs else f"与 A 的参考结果不同的场景: {diffs}")
        return 1 if diffs else 0
    return 0 if passed == graded else 1


if __name__ == "__main__":
    raise SystemExit(main())
