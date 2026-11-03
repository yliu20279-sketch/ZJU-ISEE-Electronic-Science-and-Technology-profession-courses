import json
from pathlib import Path
import unittest

from object_manager.service import BService


FIXTURE_DIR = Path(__file__).parent / "fixtures"


class ScenarioRegressionTests(unittest.TestCase):
    def replay(self, name: str) -> BService:
        service = BService()
        with (FIXTURE_DIR / name).open("r", encoding="utf-8") as stream:
            for line in stream:
                if line.strip():
                    service.ingest_frame(json.loads(line))
        return service

    def test_fixture_outcomes(self) -> None:
        cases = {
            "static_visible.jsonl": ("VISIBLE", "key_01"),
            "moving_key.jsonl": ("VISIBLE", "key_01"),
            "temporary_miss.jsonl": ("VISIBLE", "key_01"),
            "key_covered_by_book.jsonl": ("OCCLUDED", "key_01"),
            "key_reappears.jsonl": ("VISIBLE", "key_01"),
            "key_removed.jsonl": ("LOST", "key_01"),
            "book_passes_near_key.jsonl": ("VISIBLE", "key_01"),
            "cover_removed_target_absent.jsonl": ("LOST", "key_01"),
            "nested_occlusion.jsonl": ("OCCLUDED", "key_01"),
        }
        for fixture, (expected_state, expected_id) in cases.items():
            with self.subTest(fixture=fixture):
                response = self.replay(fixture).find_object({"class_name": "key"})
                self.assertIsNotNone(response["object"])
                self.assertEqual(response["object"]["object_id"], expected_id)
                self.assertEqual(response["object"]["state"], expected_state)


if __name__ == "__main__":
    unittest.main()
