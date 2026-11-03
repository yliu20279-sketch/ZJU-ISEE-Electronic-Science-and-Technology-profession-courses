import unittest

from object_manager.validation import (
    FrameSequenceValidator,
    FrameValidationError,
    parse_frame_result,
)


def valid_payload() -> dict:
    return {
        "schema_version": "1.0",
        "frame_id": 1,
        "timestamp": 1000.0,
        "image": {"width": 1280, "height": 720},
        "detections": [
            {"class_name": "key", "confidence": 0.9, "bbox": [900, 300, 980, 350]}
        ],
    }


class FrameValidationTests(unittest.TestCase):
    def test_accept_valid_payload(self) -> None:
        self.assertEqual(parse_frame_result(valid_payload()).frame_id, 1)

    def test_reject_unknown_top_level_field(self) -> None:
        payload = valid_payload()
        payload["unexpected"] = True
        with self.assertRaisesRegex(FrameValidationError, "unknown field"):
            parse_frame_result(payload)

    def test_reject_missing_field(self) -> None:
        payload = valid_payload()
        del payload["timestamp"]
        with self.assertRaisesRegex(FrameValidationError, "missing required"):
            parse_frame_result(payload)

    def test_reject_null_detections(self) -> None:
        payload = valid_payload()
        payload["detections"] = None
        with self.assertRaisesRegex(FrameValidationError, "must be an array"):
            parse_frame_result(payload)

    def test_reject_detection_extra_field(self) -> None:
        payload = valid_payload()
        payload["detections"][0]["position"] = "RIGHT"
        with self.assertRaisesRegex(FrameValidationError, "unknown field"):
            parse_frame_result(payload)

    def test_reject_non_increasing_frame_id(self) -> None:
        validator = FrameSequenceValidator()
        validator.validate(valid_payload())
        second = valid_payload()
        second["timestamp"] = 1000.2
        with self.assertRaisesRegex(FrameValidationError, "must increase"):
            validator.validate(second)

    def test_reject_backwards_timestamp(self) -> None:
        validator = FrameSequenceValidator()
        validator.validate(valid_payload())
        second = valid_payload()
        second["frame_id"] = 2
        second["timestamp"] = 999.8
        with self.assertRaisesRegex(FrameValidationError, "must not move backwards"):
            validator.validate(second)


if __name__ == "__main__":
    unittest.main()
