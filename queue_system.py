from collections import deque
from datetime import datetime

from errors import EmptyQueueError
from models import PrintRequest
from utils.time import now_utc


class Queue:
    """FIFO queue for print requests."""

    def __init__(self) -> None:
        self._items: deque[PrintRequest] = deque()

    def enqueue(self, item: PrintRequest) -> None:
        self._items.append(item)

    def dequeue(self) -> PrintRequest:
        if not self._items:
            raise EmptyQueueError("Print queue is empty.")
        return self._items.popleft()

    def peek(self) -> PrintRequest | None:
        return self._items[0] if self._items else None

    def __len__(self) -> int:
        return len(self._items)

    def to_list(self) -> list[PrintRequest]:
        return list(self._items)


class PrintQueueManager:
    """High-level simulation of a printer job queue."""

    def __init__(self) -> None:
        self.queue = Queue()

    @property
    def pending_count(self) -> int:
        return len(self.queue)

    def submit_print(self, filename: str, pages: int, submitted_at: datetime | None = None) -> str:
        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("Filename must not be empty.")

        request = PrintRequest(
            filename=filename.strip(),
            pages=pages,
            submitted_at=submitted_at or now_utc(),
        )
        self.queue.enqueue(request)
        return f"Added {request.filename} to print queue"

    def process_next(self) -> str:
        request = self.queue.dequeue()
        return f"Printing {request.filename}..."
