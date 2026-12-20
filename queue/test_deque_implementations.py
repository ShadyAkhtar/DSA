import random
import unittest
from collections import deque

from deque_circular_array import DeQueue as CircularDeQueue
from deque_linked_list import DeQueue as LinkedDeQueue


class DeQueueTests(unittest.TestCase):
    def test_empty_and_single_item_transitions(self):
        for queue_type in (LinkedDeQueue, CircularDeQueue):
            with self.subTest(queue_type=queue_type):
                queue = queue_type()
                for operation in (
                    queue.deleteAtFront,
                    queue.deleteAtEnd,
                    queue.peekStart,
                    queue.peekEnd,
                ):
                    with self.assertRaisesRegex(IndexError, "Queue is Empty"):
                        operation()

                queue.insertAtFront(None)
                self.assertEqual(queue.length(), 1)
                self.assertIsNone(queue.peekStart())
                self.assertIsNone(queue.peekEnd())
                self.assertIsNone(queue.deleteAtEnd())
                self.assertTrue(queue.is_empty())

                queue.insertAtEnd(7)
                self.assertEqual(queue.deleteAtFront(), 7)
                self.assertTrue(queue.is_empty())

    def test_wrap_growth_and_snapshot(self):
        for queue_type in (LinkedDeQueue, CircularDeQueue):
            with self.subTest(queue_type=queue_type):
                queue = queue_type()
                for item in range(4):
                    queue.insertAtEnd(item)
                self.assertEqual(queue.deleteAtFront(), 0)
                self.assertEqual(queue.deleteAtFront(), 1)
                queue.insertAtEnd(4)
                queue.insertAtEnd(5)
                queue.insertAtFront(1)
                queue.insertAtEnd(6)
                self.assertEqual(queue.all(), [1, 2, 3, 4, 5, 6])
                snapshot = queue.all()
                snapshot.clear()
                self.assertEqual(queue.all(), [1, 2, 3, 4, 5, 6])

    def test_mixed_operations_against_reference(self):
        for queue_type in (LinkedDeQueue, CircularDeQueue):
            with self.subTest(queue_type=queue_type):
                queue = queue_type()
                reference = deque()
                rng = random.Random(42)
                for _ in range(2000):
                    operation = rng.randrange(4)
                    if operation == 0:
                        item = rng.randrange(100)
                        queue.insertAtFront(item)
                        reference.appendleft(item)
                    elif operation == 1:
                        item = rng.randrange(100)
                        queue.insertAtEnd(item)
                        reference.append(item)
                    elif operation == 2 and reference:
                        self.assertEqual(queue.deleteAtFront(), reference.popleft())
                    elif operation == 3 and reference:
                        self.assertEqual(queue.deleteAtEnd(), reference.pop())

                    self.assertEqual(queue.all(), list(reference))
                    self.assertEqual(queue.length(), len(reference))
                    self.assertEqual(queue.is_empty(), not reference)
                    if reference:
                        self.assertEqual(queue.peekStart(), reference[0])
                        self.assertEqual(queue.peekEnd(), reference[-1])


if __name__ == "__main__":
    unittest.main()
