import unittest

from memory.memory import ObjectMemory
from object_manager.models import (
    ObjectState,
    ObjectStatus,
    PositionRegion,
    StateReason,
)


def make_state(object_id: str, class_name: str, last_seen: float) -> ObjectState:
    return ObjectState(
        object_id=object_id,
        class_name=class_name,
        state=ObjectStatus.VISIBLE,
        position=PositionRegion.CENTER,
        last_position=PositionRegion.CENTER,
        last_seen=last_seen,
        occluded_by=None,
        confidence=0.9,
        state_reason=StateReason.NEW_OBJECT_DETECTED,
    )


class ObjectMemoryTests(unittest.TestCase):
    def test_allocate_stable_incrementing_ids_per_class(self) -> None:
        memory = ObjectMemory()
        self.assertEqual(memory.allocate_id("key"), "key_01")
        self.assertEqual(memory.allocate_id("key"), "key_02")
        self.assertEqual(memory.allocate_id("book"), "book_01")

    def test_find_object_selects_most_recent_instance(self) -> None:
        memory = ObjectMemory()
        memory.add(make_state("key_01", "key", 1.0))
        memory.add(make_state("key_02", "key", 2.0))
        self.assertEqual(memory.find_object("key").object_id, "key_02")
        self.assertIsNone(memory.find_object("phone"))

    def test_reject_duplicate_id(self) -> None:
        memory = ObjectMemory()
        memory.add(make_state("key_01", "key", 1.0))
        with self.assertRaises(ValueError):
            memory.add(make_state("key_01", "key", 2.0))

    def test_loaded_id_advances_allocator(self) -> None:
        memory = ObjectMemory()
        memory.add(make_state("key_03", "key", 1.0))
        self.assertEqual(memory.allocate_id("key"), "key_04")


if __name__ == "__main__":
    unittest.main()
