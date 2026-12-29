import shlex
from dataclasses import dataclass

from errors import CommandError


@dataclass(frozen=True, slots=True)
class PrintCommand:
    filename: str
    pages: int


@dataclass(frozen=True, slots=True)
class ProcessCommand:
    pass


@dataclass(frozen=True, slots=True)
class OpenCommand:
    url: str
    title: str | None = None


@dataclass(frozen=True, slots=True)
class BackCommand:
    pass


Command = PrintCommand | ProcessCommand | OpenCommand | BackCommand


def parse_command(line: str) -> Command:
    if not isinstance(line, str):
        raise CommandError("Command must be text.")

    try:
        tokens = shlex.split(line)
    except ValueError as exc:
        raise CommandError("Invalid quoting. Wrap values containing spaces in quotes.") from exc

    if not tokens:
        raise CommandError("Empty command.")

    command, *args = tokens
    command = command.upper()

    if command == "PRINT":
        if len(args) != 2:
            raise CommandError('Usage: PRINT "filename" <pages>')
        filename, raw_pages = args
        try:
            pages = int(raw_pages)
        except ValueError as exc:
            raise CommandError("Pages must be an integer.") from exc
        if pages <= 0:
            raise CommandError("Pages must be a positive integer.")
        return PrintCommand(filename=filename, pages=pages)

    if command == "PROCESS":
        if args:
            raise CommandError("Usage: PROCESS")
        return ProcessCommand()

    if command == "OPEN":
        if not args:
            raise CommandError('Usage: OPEN <url> ["title"]')
        url, *title_parts = args
        title = " ".join(title_parts) or None
        return OpenCommand(url=url, title=title)

    if command == "BACK":
        if args:
            raise CommandError("Usage: BACK")
        return BackCommand()

    raise CommandError(f"Unknown command: {command}")
