import pytest

from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator


@pytest.fixture
def pqm() -> PrintQueueManager:
    return PrintQueueManager()


@pytest.fixture
def browser() -> BrowserBackSimulator:
    return BrowserBackSimulator()
