import json
from pathlib import Path
import unittest

from object_manager.validation import FrameSequenceValidator


FIXTURE_DIR = Path(__file__).parent / "fixtures"


class FixtureTests(unittest.TestCase):
    def test_all_jsonl_fixtures_are_valid_sequences(self) -> None:
        fixture_paths = sorted(FIXTURE_DIR.glob("*.jsonl"))
        self.assertGreaterEqual(len(fixture_paths), 7)
        for path in fixture_paths:
            with self.subTest(path=path.name):
                validator = FrameSequenceValidator()
                frame_count = 0
                with path.open("r", encoding="utf-8") as stream:
                    for line in stream:
                        if line.strip():
                            validator.validate(json.loads(line))
                            frame_count += 1
                self.assertGreater(frame_count, 0)


if __name__ == "__main__":
    unittest.main()
