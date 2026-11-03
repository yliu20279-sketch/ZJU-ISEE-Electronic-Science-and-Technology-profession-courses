import math
import unittest

from object_manager.models import BoundingBox, PositionRegion
from occlusion.geometry import (
    center_distance,
    center_inside_bbox,
    coverage_ratio,
    intersection_area,
    iou,
    normalized_center_distance,
    point_inside_bbox,
    position_region,
)


class GeometryTests(unittest.TestCase):
    def test_disjoint_boxes(self) -> None:
        first = BoundingBox(0, 0, 10, 10)
        second = BoundingBox(20, 20, 30, 30)
        self.assertEqual(intersection_area(first, second), 0)
        self.assertEqual(iou(first, second), 0)
        self.assertEqual(coverage_ratio(first, second), 0)

    def test_partial_overlap(self) -> None:
        first = BoundingBox(0, 0, 10, 10)
        second = BoundingBox(5, 5, 15, 15)
        self.assertEqual(intersection_area(first, second), 25)
        self.assertAlmostEqual(iou(first, second), 25 / 175)
        self.assertEqual(coverage_ratio(first, second), 0.25)

    def test_full_target_coverage(self) -> None:
        target = BoundingBox(5, 5, 10, 10)
        cover = BoundingBox(0, 0, 20, 20)
        self.assertEqual(coverage_ratio(target, cover), 1)
        self.assertTrue(center_inside_bbox(target, cover))

    def test_center_distances(self) -> None:
        first = BoundingBox(0, 0, 10, 10)
        second = BoundingBox(3, 4, 13, 14)
        self.assertEqual(center_distance(first, second), 5)
        self.assertAlmostEqual(normalized_center_distance(first, second, 3, 4), 1)

    def test_point_on_boundary_counts_as_inside(self) -> None:
        bbox = BoundingBox(10, 10, 20, 20)
        self.assertTrue(point_inside_bbox((10, 15), bbox))
        self.assertFalse(point_inside_bbox((9.9, 15), bbox))

    def test_reject_non_finite_point(self) -> None:
        with self.assertRaises(ValueError):
            point_inside_bbox((math.inf, 1), BoundingBox(0, 0, 10, 10))

    def test_nine_grid_regions(self) -> None:
        cases = {
            PositionRegion.TOP_LEFT: BoundingBox(5, 5, 15, 15),
            PositionRegion.TOP_CENTER: BoundingBox(45, 5, 55, 15),
            PositionRegion.TOP_RIGHT: BoundingBox(85, 5, 95, 15),
            PositionRegion.CENTER_LEFT: BoundingBox(5, 45, 15, 55),
            PositionRegion.CENTER: BoundingBox(45, 45, 55, 55),
            PositionRegion.CENTER_RIGHT: BoundingBox(85, 45, 95, 55),
            PositionRegion.BOTTOM_LEFT: BoundingBox(5, 85, 15, 95),
            PositionRegion.BOTTOM_CENTER: BoundingBox(45, 85, 55, 95),
            PositionRegion.BOTTOM_RIGHT: BoundingBox(85, 85, 95, 95),
        }
        for expected, bbox in cases.items():
            with self.subTest(expected=expected):
                self.assertEqual(position_region(bbox, 100, 100), expected)


if __name__ == "__main__":
    unittest.main()
