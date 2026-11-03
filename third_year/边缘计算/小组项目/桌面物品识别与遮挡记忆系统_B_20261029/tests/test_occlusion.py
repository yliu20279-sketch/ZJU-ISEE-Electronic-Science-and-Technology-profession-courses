import json
from pathlib import Path
import unittest

from object_manager.manager import ObjectManager
from object_manager.manager import ObjectManagerConfig
from object_manager.models import FrameResult
from occlusion.detector import OcclusionConfig


FIXTURE_DIR = Path(__file__).parent / "fixtures"


def replay(name: str) -> ObjectManager:
    manager = ObjectManager()
    with (FIXTURE_DIR / name).open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                manager.update(FrameResult.from_dict(json.loads(line)))
    return manager


class OcclusionIntegrationTests(unittest.TestCase):
    def test_occlusion_requires_at_least_two_visible_observations(self) -> None:
        with self.assertRaises(ValueError):
            OcclusionConfig(minimum_visible_observations=1)

    def test_single_visible_observation_cannot_become_occluded(self) -> None:
        manager = ObjectManager(
            ObjectManagerConfig(
                new_object_confirmation_frames=1,
                temporary_missing_frames=1,
                occlusion_check_from_missing_frames=1,
                lost_after_missing_frames=4,
            )
        )
        manager.update(
            FrameResult.from_dict({
                "schema_version": "1.0",
                "frame_id": 1,
                "timestamp": 1.0,
                "image": {"width": 1280, "height": 720},
                "detections": [
                    {"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]},
                    {"class_name": "book", "confidence": 0.9, "bbox": [500, 180, 750, 500]},
                ],
            })
        )
        manager.update(
            FrameResult.from_dict({
                "schema_version": "1.0",
                "frame_id": 2,
                "timestamp": 1.2,
                "image": {"width": 1280, "height": 720},
                "detections": [
                    {"class_name": "book", "confidence": 0.9, "bbox": [820, 180, 1070, 500]},
                ],
            })
        )
        self.assertNotEqual(manager.memory.require("key_01").state.value, "OCCLUDED")

    def test_book_cover_transitions_key_to_occluded(self) -> None:
        manager = replay("key_covered_by_book.jsonl")
        key = manager.memory.require("key_01")
        self.assertEqual(key.state.value, "OCCLUDED")
        self.assertIsNone(key.position)
        self.assertEqual(key.last_position.value, "CENTER_RIGHT")
        self.assertEqual(key.occluded_by.object_id, "book_01")
        self.assertEqual(key.state_reason.value, "COVER_MOVED_OVER_LAST_POSITION")
        self.assertEqual(len(manager.memory.by_class("book")), 1)

    def test_nested_occlusion_preserves_direct_chain(self) -> None:
        manager = replay("nested_occlusion.jsonl")
        key = manager.memory.require("key_01")
        book = manager.memory.require("book_01")
        box = manager.memory.require("storage_box_01")

        self.assertEqual(key.state.value, "OCCLUDED")
        self.assertEqual(key.occluded_by.object_id, book.object_id)
        self.assertEqual(book.state.value, "OCCLUDED")
        self.assertEqual(book.occluded_by.object_id, box.object_id)
        self.assertEqual(box.state.value, "VISIBLE")
        self.assertEqual(key.occlusion_break_frames, 0)

    def test_reappearance_restores_visible_and_original_id(self) -> None:
        manager = replay("key_reappears.jsonl")
        key = manager.memory.require("key_01")
        self.assertEqual(key.state.value, "VISIBLE")
        self.assertEqual(key.state_reason.value, "REAPPEARED_AFTER_OCCLUSION")
        self.assertIsNone(key.occluded_by)
        self.assertEqual(len(manager.memory.by_class("key")), 1)

    def test_cover_removed_without_target_becomes_lost(self) -> None:
        manager = replay("cover_removed_target_absent.jsonl")
        key = manager.memory.require("key_01")
        self.assertEqual(key.state.value, "LOST")
        self.assertEqual(key.state_reason.value, "COVER_REMOVED_TARGET_ABSENT")
        self.assertIsNone(key.occluded_by)

    def test_book_passing_near_key_is_not_occlusion(self) -> None:
        manager = replay("book_passes_near_key.jsonl")
        key = manager.memory.require("key_01")
        self.assertEqual(key.state.value, "VISIBLE")
        self.assertIsNone(key.occluded_by)

    def test_removed_key_without_cover_is_not_occluded(self) -> None:
        manager = replay("key_removed.jsonl")
        key = manager.memory.require("key_01")
        self.assertNotEqual(key.state.value, "OCCLUDED")
        self.assertIsNone(key.occluded_by)


if __name__ == "__main__":
    unittest.main()
