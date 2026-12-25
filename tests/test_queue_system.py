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


def test_pending_count_and_peek(pqm: PrintQueueManager):
    assert pqm.pending_count == 0
    assert pqm.queue.peek() is None

    pqm.submit_print("report.pdf", 2)
    assert pqm.pending_count == 1
    assert pqm.queue.peek() is not None
    assert pqm.queue.peek().filename == "report.pdf"


def test_empty_filename_is_rejected(pqm: PrintQueueManager):
    with pytest.raises(ValueError, match="Filename"):
        pqm.submit_print("   ", 1)


def test_print_request_rejects_bool_pages_and_naive_time() -> None:
    from datetime import datetime

    from models import PrintRequest

    with pytest.raises(ValueError, match="positive integer"):
        PrintRequest(filename="report.pdf", pages=True, submitted_at=datetime.now().astimezone())
    with pytest.raises(ValueError, match="timezone-aware"):
        PrintRequest(filename="report.pdf", pages=1, submitted_at=datetime(2025, 1, 1))
