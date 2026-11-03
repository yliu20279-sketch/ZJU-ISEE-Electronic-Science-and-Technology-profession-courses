"""Deterministic class-and-distance detection association."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from occlusion.geometry import iou, normalized_center_distance

from .models import Detection, ObjectState


@dataclass(frozen=True, slots=True)
class AssociationMatch:
    detection_index: int
    object_id: str
    normalized_distance: float
    iou: float


@dataclass(frozen=True, slots=True)
class AssociationResult:
    matches: tuple[AssociationMatch, ...]
    unmatched_detection_indices: tuple[int, ...]
    unmatched_object_ids: tuple[str, ...]


def associate_detections(
    detections: Sequence[Detection],
    tracked_objects: Sequence[ObjectState],
    *,
    image_width: int,
    image_height: int,
    maximum_normalized_center_distance: float,
    minimum_iou_for_match: float = 0.10,
) -> AssociationResult:
    """Greedily match the globally closest valid same-class pairs.

    Each detection and tracked object can be used at most once. Objects without
    a current bbox are compared with their last confirmed bbox.
    """

    if not 0 <= maximum_normalized_center_distance <= 1:
        raise ValueError("maximum_normalized_center_distance must be in [0, 1]")
    if not 0 <= minimum_iou_for_match <= 1:
        raise ValueError("minimum_iou_for_match must be in [0, 1]")

    candidates: list[tuple[float, float, int, str]] = []
    object_by_id = {item.object_id: item for item in tracked_objects}
    if len(object_by_id) != len(tracked_objects):
        raise ValueError("tracked_objects contains duplicate object_id values")

    for detection_index, detection in enumerate(detections):
        for tracked in tracked_objects:
            if tracked.class_name != detection.class_name:
                continue
            reference_bbox = tracked.bbox or tracked.last_bbox
            if reference_bbox is None:
                continue
            distance = normalized_center_distance(
                detection.bbox,
                reference_bbox,
                image_width,
                image_height,
            )
            overlap = iou(detection.bbox, reference_bbox)
            if distance <= maximum_normalized_center_distance or overlap >= minimum_iou_for_match:
                candidates.append((distance, -overlap, detection_index, tracked.object_id))

    candidates.sort()
    used_detections: set[int] = set()
    used_objects: set[str] = set()
    matches: list[AssociationMatch] = []

    for distance, negative_iou, detection_index, object_id in candidates:
        if detection_index in used_detections or object_id in used_objects:
            continue
        used_detections.add(detection_index)
        used_objects.add(object_id)
        matches.append(AssociationMatch(detection_index, object_id, distance, -negative_iou))

    return AssociationResult(
        matches=tuple(sorted(matches, key=lambda item: item.detection_index)),
        unmatched_detection_indices=tuple(
            index for index in range(len(detections)) if index not in used_detections
        ),
        unmatched_object_ids=tuple(
            item.object_id for item in tracked_objects if item.object_id not in used_objects
        ),
    )
