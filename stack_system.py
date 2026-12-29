from errors import EmptyStackError
from models import Page


class Stack:
    """LIFO stack for browser history."""

    def __init__(self) -> None:
        self._items: list[Page] = []

    def push(self, item: Page) -> None:
        self._items.append(item)

    def pop(self) -> Page:
        if not self._items:
            raise EmptyStackError("No pages to go back to.")
        return self._items.pop()

    def peek(self) -> Page | None:
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        return len(self._items)

    def to_list(self) -> list[Page]:
        return list(self._items)


class BrowserBackSimulator:
    """Simulate browser back navigation with a LIFO stack."""

    def __init__(self) -> None:
        self.stack = Stack()

    @property
    def history_depth(self) -> int:
        return len(self.stack)

    @property
    def current_page(self) -> Page | None:
        return self.stack.peek()

    def open(self, url: str, title: str | None = None) -> str:
        page = Page(url=url, title=title)
        self.stack.push(page)
        return f"Opened {page.display_name()}"

    def back(self) -> str:
        if self.history_depth <= 1:
            raise EmptyStackError("Cannot go back: no previous page.")

        self.stack.pop()
        previous = self.stack.peek()
        if previous is None:
            raise EmptyStackError("Cannot go back: no previous page.")
        return f"Back to {previous.display_name()}"
