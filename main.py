from collections.abc import Iterable
import sys

from errors import CommandError, EmptyQueueError, EmptyStackError
from queue_system import PrintQueueManager
from stack_system import BrowserBackSimulator
from utils.parsing import BackCommand, OpenCommand, PrintCommand, ProcessCommand, parse_command


WELCOME = (
    "Queue & Stack Simulation\n"
    "Commands:\n"
    '  PRINT "filename with spaces.pdf" <pages>\n'
    "  PROCESS\n"
    '  OPEN <url> ["title with spaces"]\n'
    "  BACK\n"
    "Type Ctrl-D (Unix) or Ctrl-Z then Enter (Windows) to exit.\n"
)


def handle_line(line: str, pqm: PrintQueueManager, browser: BrowserBackSimulator) -> str:
    command = parse_command(line)

    match command:
        case PrintCommand(filename=filename, pages=pages):
            return pqm.submit_print(filename, pages)
        case ProcessCommand():
            return pqm.process_next()
        case OpenCommand(url=url, title=title):
            return browser.open(url, title)
        case BackCommand():
            return browser.back()
        case _:
            raise CommandError("Unsupported command.")


def run(stdin: Iterable[str] | None = None) -> None:
    lines = sys.stdin if stdin is None else stdin
    if stdin is None:
        print(WELCOME)

    pqm = PrintQueueManager()
    browser = BrowserBackSimulator()

    for line in lines:
        if not line.strip():
            continue
        try:
            print(handle_line(line, pqm, browser))
        except (CommandError, EmptyQueueError, EmptyStackError, ValueError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    run()
