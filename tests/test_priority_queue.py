from __future__ import annotations

import unittest

from priority_queue import PriorityQueue

class TestPriorityQueue(unittest.TestCase):
    def test_ordering(self) -> None:
        queue = PriorityQueue()
        queue.push(5, "write docs")
        queue.push(1, "fix bug")
        queue.push(3, "review PR")
        self.assertEqual(queue.peek(), "fix bug")
        self.assertEqual([queue.pop(), queue.pop(), queue.pop()], ["fix bug", "review PR", "write docs"])
        with self.assertRaises(IndexError):
            queue.pop()

    def test_heapify_and_duplicates(self) -> None:
        queue = PriorityQueue([(2, "b"), (1, "a"), (2, "c")])
        self.assertEqual(queue.drain(), ["a", "b", "c"])
        self.assertEqual(len(queue), 3)

    def test_stable_equal_priorities(self) -> None:
        queue = PriorityQueue()
        queue.push(1, "first")
        queue.push(1, "second")
        self.assertEqual(queue.pop(), "first")
        self.assertEqual(queue.pop(), "second")

if __name__ == '__main__':
    unittest.main()
