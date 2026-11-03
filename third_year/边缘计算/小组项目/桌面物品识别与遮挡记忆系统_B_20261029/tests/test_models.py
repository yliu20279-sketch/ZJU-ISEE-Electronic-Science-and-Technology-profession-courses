import unittest

from object_manager.models import (
    BoundingBox,
    FrameResult,
    ObjectState,
    ObjectStatus,
    OccluderRef,
    PositionRegion,
    StateReason,
)


class FrameResultTests(unittest.TestCase):
    def test_parse_valid_frame(self) -> None:
        frame = FrameResult.from_dict(
            {
                "schema_version": "1.0",
                "frame_id": 1,
                "timestamp": 1000.2,
                "image": {"width": 1280, "height": 720},
                "detections": [
                    {
                        "class_name": "key",
                        "confidence": 0.89,
                        "bbox": [900, 280, 980, 340],
                    }
                ],
            }
        )
        self.assertEqual(frame.detections[0].class_name, "key")
        self.assertEqual(frame.detections[0].bbox.center, (940.0, 310.0))

    def test_reject_bbox_outside_image(self) -> None:
        with self.assertRaises(ValueError):
            FrameResult.from_dict(
                {
                    "schema_version": "1.0",
                    "frame_id": 1,
                    "timestamp": 1000.2,
                    "image": {"width": 100, "height": 100},
                    "detections": [
                        {
                            "class_name": "key",
                            "confidence": 0.89,
                            "bbox": [90, 20, 110, 40],
                        }
                    ],
                }
            )


class ObjectStateTests(unittest.TestCase):
    def test_occluded_public_shape(self) -> None:
        state = ObjectState(
            object_id="key_01",
            class_name="key",
            state=ObjectStatus.OCCLUDED,
            position=None,
            last_position=PositionRegion.CENTER_RIGHT,
            last_seen=1000.2,
            occluded_by=OccluderRef("book_01", "book"),
            confidence=0.82,
            state_reason=StateReason.COVER_MOVED_OVER_LAST_POSITION,
            last_bbox=BoundingBox(900, 280, 980, 340),
        )
        result = state.to_public_dict()
        self.assertIsNone(result["position"])
        self.assertEqual(result["occluded_by"]["object_id"], "book_01")

    def test_lost_object_cannot_retain_occluder(self) -> None:
        with self.assertRaises(ValueError):
            ObjectState(
                object_id="key_01",
                class_name="key",
                state=ObjectStatus.LOST,
                position=None,
                last_position=PositionRegion.CENTER_RIGHT,
                last_seen=1000.2,
                occluded_by=OccluderRef("book_01", "book"),
                confidence=0.35,
                state_reason=StateReason.MISSING_TIMEOUT_WITHOUT_COVER,
            )


if __name__ == "__main__":
    unittest.main()
