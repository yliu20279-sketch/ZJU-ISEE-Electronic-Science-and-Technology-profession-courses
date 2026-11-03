import json
from pathlib import Path
import unittest

from object_manager.manager import ObjectManager, ObjectManagerConfig
from object_manager.models import FrameResult


FIXTURE_DIR = Path(__file__).parent / "fixtures"


def frame(frame_id: int, timestamp: float, detections: list[dict]) -> FrameResult:
    return FrameResult.from_dict(
        {
            "schema_version": "1.0",
            "frame_id": frame_id,
            "timestamp": timestamp,
            "image": {"width": 1280, "height": 720},
            "detections": detections,
        }
    )


class ObjectManagerTests(unittest.TestCase):
    def test_one_frame_false_positive_is_not_registered(self) -> None:
        manager = ObjectManager()
        detection = [{"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}]
        self.assertEqual(manager.update(frame(1, 1.0, detection)), ())
        self.assertEqual(manager.update(frame(2, 1.2, [])), ())
        self.assertIsNone(manager.find_object("key"))

    def test_new_object_is_registered_after_two_consecutive_detections(self) -> None:
        manager = ObjectManager()
        detection = [{"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}]
        manager.update(frame(1, 1.0, detection))
        states = manager.update(frame(2, 1.2, detection))
        self.assertEqual(len(states), 1)
        self.assertEqual(states[0].object_id, "key_01")
        self.assertEqual(states[0].visible_frames, 2)
        self.assertEqual(len(states[0].history), 2)

    def test_moving_fixture_keeps_one_id(self) -> None:
        manager = ObjectManager()
        with (FIXTURE_DIR / "moving_key.jsonl").open("r", encoding="utf-8") as stream:
            for line in stream:
                states = manager.update(FrameResult.from_dict(json.loads(line)))
        self.assertEqual(len(states), 1)
        self.assertEqual(states[0].object_id, "key_01")
        self.assertEqual(states[0].position.value, "CENTER_RIGHT")

    def test_short_miss_does_not_become_lost(self) -> None:
        manager = ObjectManager()
        with (FIXTURE_DIR / "temporary_miss.jsonl").open("r", encoding="utf-8") as stream:
            for line in stream:
                manager.update(FrameResult.from_dict(json.loads(line)))
        state = manager.memory.require("key_01")
        self.assertEqual(state.state.value, "VISIBLE")
        self.assertEqual(state.missing_frames, 0)

    def test_missing_reason_changes_after_temporary_window(self) -> None:
        manager = ObjectManager(
            ObjectManagerConfig(temporary_missing_frames=1, lost_after_missing_frames=4)
        )
        detection = [{"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}]
        manager.update(frame(1, 1.0, detection))
        manager.update(frame(2, 1.2, detection))
        manager.update(frame(3, 1.4, []))
        self.assertEqual(
            manager.memory.require("key_01").state_reason.value,
            "TEMPORARY_DETECTION_MISSING",
        )
        manager.update(frame(4, 1.6, []))
        self.assertEqual(
            manager.memory.require("key_01").state_reason.value,
            "MISSING_AWAITING_OCCLUSION_EVIDENCE",
        )

    def test_missing_timeout_then_reappearance_reuses_id(self) -> None:
        manager = ObjectManager(
            ObjectManagerConfig(
                temporary_missing_frames=1,
                lost_after_missing_frames=3,
            )
        )
        detection = [{"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}]
        manager.update(frame(1, 1.0, detection))
        manager.update(frame(2, 1.2, detection))
        manager.update(frame(3, 1.4, []))
        manager.update(frame(4, 1.6, []))
        manager.update(frame(5, 1.8, []))
        self.assertEqual(manager.memory.require("key_01").state.value, "LOST")
        self.assertEqual(manager.list_objects(), [])

        manager.update(frame(6, 2.0, detection))
        state = manager.memory.require("key_01")
        self.assertEqual(state.state.value, "VISIBLE")
        self.assertEqual(len(manager.memory.all()), 1)

    def test_low_confidence_detection_is_filtered(self) -> None:
        manager = ObjectManager(ObjectManagerConfig(minimum_confidence=0.5))
        manager.update(
            frame(
                1,
                1.0,
                [{"class_name": "key", "confidence": 0.2, "bbox": [900, 300, 980, 350]}],
            )
        )
        self.assertEqual(manager.memory.all(), ())

    def test_find_object_uses_frozen_null_semantics(self) -> None:
        manager = ObjectManager()
        self.assertIsNone(manager.find_object("key"))


if __name__ == "__main__":
    unittest.main()
