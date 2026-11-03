import json
import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from demo.run_b_demo import run_demo


FIXTURE_DIR = Path(__file__).parent / "fixtures"


class StandaloneDemoTests(unittest.TestCase):
    def test_demo_writes_one_diagnostic_record_per_frame(self) -> None:
        source = FIXTURE_DIR / "key_covered_by_book.jsonl"
        expected_frames = len(source.read_text(encoding="utf-8").splitlines())
        with tempfile.TemporaryDirectory() as directory:
            log_path = Path(directory) / "debug.jsonl"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(run_demo(source, log_path), expected_frames)
            records = [
                json.loads(line)
                for line in log_path.read_text(encoding="utf-8").splitlines()
            ]

        self.assertEqual(len(records), expected_frames)
        final = records[-1]
        self.assertIn("input_frame", final)
        self.assertIn("associations", final)
        self.assertIn("transitions", final)
        self.assertIn("occlusion_evidence", final)
        self.assertTrue(
            any(item["current_state"] == "OCCLUDED" for item in final["transitions"])
        )
        self.assertTrue(any(item["score"] >= 4 for item in final["occlusion_evidence"]))


if __name__ == "__main__":
    unittest.main()
