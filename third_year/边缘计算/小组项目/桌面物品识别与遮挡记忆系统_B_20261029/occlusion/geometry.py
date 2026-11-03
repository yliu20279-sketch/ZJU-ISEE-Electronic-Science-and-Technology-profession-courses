"""Pure bbox geometry for association and occlusion reasoning."""

from __future__ import annotations

import math

from object_manager.models import BoundingBox, PositionRegion


def intersection_area(first: BoundingBox, second: BoundingBox) -> float:
    left = max(first.x1, second.x1)
    top = max(first.y1, second.y1)
    right = min(first.x2, second.x2)
    bottom = min(first.y2, second.y2)
    if right <= left or bottom <= top:
        return 0.0
    return (right - left) * (bottom - top)


def iou(first: BoundingBox, second: BoundingBox) -> float:
    """Intersection over union in the closed range [0, 1]."""

    intersection = intersection_area(first, second)
    if intersection == 0:
        return 0.0
    union = first.area + second.area - intersection
    return intersection / union


def coverage_ratio(target: BoundingBox, cover: BoundingBox) -> float:
    """Fraction of the target bbox overlapped by the candidate cover bbox."""

    return intersection_area(target, cover) / target.area


def center_distance(first: BoundingBox, second: BoundingBox) -> float:
    first_x, first_y = first.center
    second_x, second_y = second.center
    return math.hypot(second_x - first_x, second_y - first_y)


def normalized_center_distance(
    first: BoundingBox,
    second: BoundingBox,
    image_width: int,
    image_height: int,
) -> float:
    """Center distance divided by the image diagonal."""

    if isinstance(image_width, bool) or not isinstance(image_width, int) or image_width < 1:
        raise ValueError("image_width must be a positive integer")
    if isinstance(image_height, bool) or not isinstance(image_height, int) or image_height < 1:
        raise ValueError("image_height must be a positive integer")
    return center_distance(first, second) / math.hypot(image_width, image_height)


def point_inside_bbox(point: tuple[float, float], bbox: BoundingBox) -> bool:
    """Return True for points on the bbox boundary as well as inside it."""

    x, y = point
    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("point coordinates must be finite")
    return bbox.x1 <= x <= bbox.x2 and bbox.y1 <= y <= bbox.y2


def center_inside_bbox(target: BoundingBox, candidate_cover: BoundingBox) -> bool:
    return point_inside_bbox(target.center, candidate_cover)


def position_region(
    bbox: BoundingBox,
    image_width: int,
    image_height: int,
) -> PositionRegion:
    """Map a bbox center to one of nine equal image regions."""

    if isinstance(image_width, bool) or not isinstance(image_width, int) or image_width < 1:
        raise ValueError("image_width must be a positive integer")
    if isinstance(image_height, bool) or not isinstance(image_height, int) or image_height < 1:
        raise ValueError("image_height must be a positive integer")
    bbox.validate_within(image_width, image_height)
    center_x, center_y = bbox.center
    column = min(int(center_x * 3 / image_width), 2)
    row = min(int(center_y * 3 / image_height), 2)
    regions = (
        (PositionRegion.TOP_LEFT, PositionRegion.TOP_CENTER, PositionRegion.TOP_RIGHT),
        (PositionRegion.CENTER_LEFT, PositionRegion.CENTER, PositionRegion.CENTER_RIGHT),
        (PositionRegion.BOTTOM_LEFT, PositionRegion.BOTTOM_CENTER, PositionRegion.BOTTOM_RIGHT),
    )
    return regions[row][column]
