import unittest

from object_manager.association import associate_detections
from object_manager.models import (
    BoundingBox,
    Detection,
    ObjectState,
    ObjectStatus,
    PositionRegion,
    StateReason,
)


def tracked(object_id: str, class_name: str, bbox: BoundingBox) -> ObjectState:
    return ObjectState(
        object_id=object_id,
        class_name=class_name,
        state=ObjectStatus.VISIBLE,
        position=PositionRegion.CENTER,
        last_position=PositionRegion.CENTER,
        last_seen=1.0,
        occluded_by=None,
        confidence=0.9,
        state_reason=StateReason.VISIBLE_DETECTION_MATCHED,
        bbox=bbox,
        last_bbox=bbox,
    )


class AssociationTests(unittest.TestCase):
    def test_match_same_class_nearby(self) -> None:
        result = associate_detections(
            [Detection("key", 0.9, BoundingBox(102, 101, 182, 151))],
            [tracked("key_01", "key", BoundingBox(100, 100, 180, 150))],
            image_width=1280,
            image_height=720,
            maximum_normalized_center_distance=0.1,
        )
        self.assertEqual(result.matches[0].object_id, "key_01")
        self.assertEqual(result.unmatched_detection_indices, ())

    def test_never_match_different_class(self) -> None:
        result = associate_detections(
            [Detection("book", 0.9, BoundingBox(100, 100, 180, 150))],
            [tracked("key_01", "key", BoundingBox(100, 100, 180, 150))],
            image_width=1280,
            image_height=720,
            maximum_normalized_center_distance=0.1,
        )
        self.assertEqual(result.matches, ())
        self.assertEqual(result.unmatched_detection_indices, (0,))
        self.assertEqual(result.unmatched_object_ids, ("key_01",))

    def test_one_object_cannot_match_twice(self) -> None:
        result = associate_detections(
            [
                Detection("key", 0.9, BoundingBox(102, 100, 182, 150)),
                Detection("key", 0.8, BoundingBox(105, 100, 185, 150)),
            ],
            [tracked("key_01", "key", BoundingBox(100, 100, 180, 150))],
            image_width=1280,
            image_height=720,
            maximum_normalized_center_distance=0.1,
        )
        self.assertEqual(len(result.matches), 1)
        self.assertEqual(len(result.unmatched_detection_indices), 1)

    def test_large_moving_box_can_match_by_iou(self) -> None:
        result = associate_detections(
            [Detection("book", 0.9, BoundingBox(250, 100, 500, 420))],
            [tracked("book_01", "book", BoundingBox(100, 100, 350, 420))],
            image_width=1280,
            image_height=720,
            maximum_normalized_center_distance=0.05,
            minimum_iou_for_match=0.10,
        )
        self.assertEqual(result.matches[0].object_id, "book_01")
        self.assertGreater(result.matches[0].iou, 0.10)


if __name__ == "__main__":
    unittest.main()
