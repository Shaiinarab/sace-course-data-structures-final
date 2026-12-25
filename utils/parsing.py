import shlex
from dataclasses import dataclass


class CommandParseError(ValueError):
    """Raised when a command line cannot be parsed."""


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
        raise CommandParseError("Command must be text.")

    try:
        tokens = shlex.split(line)
    except ValueError as exc:
        raise CommandParseError("Invalid quoting. Wrap values containing spaces in quotes.") from exc

    if not tokens:
        raise CommandParseError("Empty command.")

    command, *args = tokens
    command = command.upper()

    if command == "PRINT":
        if len(args) != 2:
            raise CommandParseError('Usage: PRINT "filename" <pages>')
        filename, raw_pages = args
        try:
            pages = int(raw_pages)
        except ValueError as exc:
            raise CommandParseError("Pages must be an integer.") from exc
        if pages <= 0:
            raise CommandParseError("Pages must be a positive integer.")
        return PrintCommand(filename=filename, pages=pages)

    if command == "PROCESS":
        if args:
            raise CommandParseError("Usage: PROCESS")
        return ProcessCommand()

    if command == "OPEN":
        if not args:
            raise CommandParseError('Usage: OPEN <url> ["title"]')
        url, *title_parts = args
        title = " ".join(title_parts) or None
        return OpenCommand(url=url, title=title)

    if command == "BACK":
        if args:
            raise CommandParseError("Usage: BACK")
        return BackCommand()

    raise CommandParseError(f"Unknown command: {command}")
