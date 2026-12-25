from main import handle_line, run
from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator


def test_handle_line_routes_commands_to_domain_managers() -> None:
    queue = PrintQueueManager()
    browser = BrowserBackSimulator()

    assert handle_line('PRINT "final report.pdf" 3', queue, browser) == (
        "Added final report.pdf to print queue"
    )
    assert handle_line("PROCESS", queue, browser) == "Printing final report.pdf..."
    assert handle_line("OPEN https://example.com Home", queue, browser) == "Opened Home"
    assert handle_line("OPEN https://example.org", queue, browser) == "Opened https://example.org"
    assert handle_line("BACK", queue, browser) == "Back to Home"


def test_run_prints_results_and_user_facing_errors(capsys) -> None:
    run(["PROCESS\n", "PRINT report.pdf 2\n", "PROCESS\n"])
    output = capsys.readouterr().out

    assert "Error: Print queue is empty." in output
    assert "Added report.pdf to print queue" in output
    assert "Printing report.pdf..." in output
