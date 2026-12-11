# py-priority-queue-4

A binary min-heap priority queue with O(log n) insertion and extraction, plus O(n) in-place heap construction.

A data structure written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- Heapify an existing iterable in O(n)
- Stable ordering for equal priorities via an insertion counter
- Drain in sorted order for easy verification

Domain: data-structure. Keywords: `heap`, `priority-queue`, `algorithms`.

## Layout

```text
.
├── priority_queue.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_priority_queue.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from priority_queue import PriorityQueue

queue = PriorityQueue([(2, "review"), (1, "fix bug")])
queue.push(0, "deploy")
print(queue.pop())     # deploy
print(queue.drain())   # ['fix bug', 'review']
```

## API

| Symbol | Description |
| --- | --- |
| `PriorityQueue(entries=None)` | Create a queue, optionally heapified from pairs. |
| `push(priority, item)` | Insert an item with its priority. |
| `pop() / peek()` | Extract or read the lowest priority item. |
| `drain()` | Return all items in ascending priority order. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

Lower values are served first. Use a negated priority for a max-heap. Arbitrary items are allowed as long as priorities are comparable.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
