import pytest
from datetime import datetime, timezone

from queue_system import PrintQueueManager
from errors import EmptyQueueError


def test_submit_and_process(pqm: PrintQueueManager):
    msg1 = pqm.submit_print("file1.pdf", 4, submitted_at=datetime(2025, 1, 1, tzinfo=timezone.utc))
    assert "Added file1.pdf" in msg1

    msg2 = pqm.submit_print("file2.pdf", 7)
    assert "Added file2.pdf" in msg2

    out = pqm.process_next()
    assert out == "Printing file1.pdf..."

    out2 = pqm.process_next()
    assert out2 == "Printing file2.pdf..."

    with pytest.raises(EmptyQueueError):
        pqm.process_next()


def test_invalid_pages(pqm: PrintQueueManager):
    with pytest.raises(ValueError):
        pqm.submit_print("bad.pdf", 0)
