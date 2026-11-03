import json
from pathlib import Path
import unittest

from object_manager.service import BService, QueryValidationError


FIXTURE_DIR = Path(__file__).parent / "fixtures"


def ingest_fixture(service: BService, name: str) -> None:
    with (FIXTURE_DIR / name).open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                service.ingest_frame(json.loads(line))


class BServiceTests(unittest.TestCase):
    def test_find_unknown_returns_wrapped_null(self) -> None:
        service = BService()
        self.assertEqual(service.find_object({"class_name": "key"}), {"object": None})

    def test_find_occluded_matches_frozen_contract(self) -> None:
        service = BService()
        ingest_fixture(service, "key_covered_by_book.jsonl")
        response = service.find_object({"class_name": "key"})
        self.assertEqual(set(response), {"object"})
        self.assertEqual(response["object"]["state"], "OCCLUDED")
        self.assertIsNone(response["object"]["position"])
        self.assertEqual(response["object"]["occluded_by"]["class_name"], "book")

    def test_list_default_only_contains_current_detections(self) -> None:
        service = BService()
        ingest_fixture(service, "temporary_miss.jsonl")
        response = service.list_objects({})
        self.assertEqual([item["object_id"] for item in response["objects"]], ["key_01"])

    def test_list_excludes_object_during_temporary_miss(self) -> None:
        service = BService()
        path = FIXTURE_DIR / "temporary_miss.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        for line in lines[:3]:
            service.ingest_frame(json.loads(line))
        self.assertEqual(service.list_objects({}), {"objects": []})
        self.assertEqual(len(service.list_objects({"include_non_visible": True})["objects"]), 1)

    def test_reject_invalid_find_requests(self) -> None:
        service = BService()
        invalid = [
            {},
            {"class_name": "钥匙"},
            {"class_name": "Key"},
            {"class_name": "key", "extra": True},
        ]
        for request in invalid:
            with self.subTest(request=request), self.assertRaises(QueryValidationError):
                service.find_object(request)

    def test_reject_invalid_list_requests(self) -> None:
        service = BService()
        with self.assertRaises(QueryValidationError):
            service.list_objects({"include_non_visible": "false"})
        with self.assertRaises(QueryValidationError):
            service.list_objects({"extra": True})

    def test_ingest_rejects_non_increasing_sequence(self) -> None:
        service = BService()
        payload = {
            "schema_version": "1.0",
            "frame_id": 1,
            "timestamp": 1.0,
            "image": {"width": 100, "height": 100},
            "detections": [],
        }
        service.ingest_frame(payload)
        with self.assertRaises(ValueError):
            service.ingest_frame(payload)


if __name__ == "__main__":
    unittest.main()
