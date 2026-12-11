"""Binary min-heap priority queue."""
from __future__ import annotations

import heapq
from typing import Any, Iterable, List, Optional, Tuple


class PriorityQueue:
    """A min-heap of (priority, sequence, item) entries."""

    def __init__(self, entries: Optional[Iterable[Tuple[float, Any]]] = None) -> None:
        self._heap: List[Tuple[float, int, Any]] = []
        self._counter = 0
        if entries is not None:
            for priority, item in entries:
                self._heap.append((priority, self._counter, item))
                self._counter += 1
            heapq.heapify(self._heap)

    def push(self, priority: float, item: Any) -> None:
        heapq.heappush(self._heap, (priority, self._counter, item))
        self._counter += 1

    def pop(self) -> Any:
        if not self._heap:
            raise IndexError("pop from an empty priority queue")
        return heapq.heappop(self._heap)[2]

    def peek(self) -> Any:
        if not self._heap:
            raise IndexError("peek from an empty priority queue")
        return self._heap[0][2]

    def drain(self) -> List[Any]:
        """Return every item in ascending priority order."""
        return [item for _, _, item in sorted(self._heap)]

    @property
    def priorities(self) -> List[float]:
        return [priority for priority, _, _ in self._heap]

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:
        return bool(self._heap)

    def __repr__(self) -> str:
        return f"PriorityQueue(size={len(self)})"
