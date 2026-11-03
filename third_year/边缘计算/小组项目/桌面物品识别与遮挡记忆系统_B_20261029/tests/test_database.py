import json
from pathlib import Path
import tempfile
import unittest

from memory.database import SQLiteObjectReader
from object_manager import BService
from object_manager.validation import FrameValidationError


FIXTURE_DIR = Path(__file__).parent / "fixtures"


def ingest_fixture(service: BService, name: str) -> None:
    with (FIXTURE_DIR / name).open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                service.ingest_frame(json.loads(line))


class SQLitePersistenceTests(unittest.TestCase):
    def test_nested_occlusion_chain_is_visible_to_c_reader(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "object_memory.db"
            service = BService(database_path=database)
            ingest_fixture(service, "nested_occlusion.jsonl")

            with SQLiteObjectReader(database) as reader:
                key = reader.find_object("key")["object"]
                book = reader.find_object("book")["object"]
                self.assertEqual(key["state"], "OCCLUDED")
                self.assertEqual(key["occluded_by"]["object_id"], "book_01")
                self.assertEqual(book["state"], "OCCLUDED")
                self.assertEqual(
                    book["occluded_by"]["object_id"],
                    "storage_box_01",
                )
            service.close()

    def test_one_frame_false_positive_is_not_persisted_as_object(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "object_memory.db"
            service = BService(database_path=database)
            service.ingest_frame({
                "schema_version": "1.0",
                "frame_id": 1,
                "timestamp": 1.0,
                "image": {"width": 1280, "height": 720},
                "detections": [
                    {"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}
                ],
            })
            with SQLiteObjectReader(database) as reader:
                self.assertEqual(reader.find_object("key"), {"object": None})
                self.assertEqual(reader.list_objects(include_non_visible=True), {"objects": []})
            service.close()

    def test_c_reader_observes_committed_occluded_state(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "object_memory.db"
            service = BService(database_path=database)
            ingest_fixture(service, "key_covered_by_book.jsonl")

            with SQLiteObjectReader(database) as reader:
                key = reader.find_object("key")["object"]
                self.assertEqual(key["state"], "OCCLUDED")
                self.assertEqual(key["occluded_by"]["object_id"], "book_01")
                self.assertEqual(reader.metadata()["last_frame_id"], 6)
            service.close()

    def test_restart_restores_objects_history_and_sequence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "object_memory.db"
            first = BService(database_path=database)
            ingest_fixture(first, "key_covered_by_book.jsonl")
            original_key = first.get_state("key_01")
            original_history_length = len(original_key.history)
            first.close()

            restored = BService(database_path=database)
            key = restored.get_state("key_01")
            self.assertIsNotNone(key)
            self.assertEqual(key.state.value, "OCCLUDED")
            self.assertEqual(len(key.history), original_history_length)
            self.assertEqual(key, original_key)
            self.assertEqual(restored.manager.memory.allocate_id("key"), "key_02")

            old_frame = {
                "schema_version": "1.0",
                "frame_id": 6,
                "timestamp": 1301.0,
                "image": {"width": 1280, "height": 720},
                "detections": [],
            }
            with self.assertRaises(FrameValidationError):
                restored.ingest_frame(old_frame)
            restored.close()

    def test_open_reader_sees_later_atomic_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "object_memory.db"
            service = BService(database_path=database)
            lines = (FIXTURE_DIR / "key_reappears.jsonl").read_text(
                encoding="utf-8"
            ).splitlines()
            for line in lines[:5]:
                service.ingest_frame(json.loads(line))

            with SQLiteObjectReader(database) as reader:
                self.assertEqual(reader.find_object("key")["object"]["state"], "OCCLUDED")
                for line in lines[5:]:
                    service.ingest_frame(json.loads(line))
                self.assertEqual(reader.find_object("key")["object"]["state"], "VISIBLE")
            service.close()


if __name__ == "__main__":
    unittest.main()
