import pytest

from errors import CommandError
from utils.parsing import (
    BackCommand,
    OpenCommand,
    PrintCommand,
    ProcessCommand,
    parse_command,
)


def test_print_command_supports_quoted_filename() -> None:
    assert parse_command('PRINT "final project.pdf" 5') == PrintCommand(
        filename="final project.pdf",
        pages=5,
    )


def test_open_command_supports_multiword_title() -> None:
    assert parse_command('OPEN https://example.com "Course notes"') == OpenCommand(
        url="https://example.com",
        title="Course notes",
    )


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("PROCESS", ProcessCommand()),
        ("process", ProcessCommand()),
        ("BACK", BackCommand()),
        ("back", BackCommand()),
    ],
)
def test_simple_commands_are_case_insensitive(line: str, expected: object) -> None:
    assert parse_command(line) == expected


@pytest.mark.parametrize(
    "line",
    [
        "",
        "   ",
        "PRINT file.pdf",
        "PRINT file.pdf 0",
        "PRINT file.pdf -2",
        "PRINT file.pdf many",
        "PROCESS now",
        "OPEN",
        "BACK now",
        'OPEN "unterminated',
        "DELETE file.pdf",
    ],
)
def test_invalid_commands_are_rejected(line: str) -> None:
    with pytest.raises(CommandParseError):
        parse_command(line)
