from __future__ import annotations

from priority_queue import PriorityQueue

def main() -> None:
    tasks = PriorityQueue([(2, "review PR"), (1, "fix crash"), (3, "write docs")])
    while tasks:
        print(f"next: {tasks.pop()}")


if __name__ == "__main__":
    main()
