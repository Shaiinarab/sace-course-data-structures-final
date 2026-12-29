from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class PrintRequest:
    filename: str
    pages: int
    submitted_at: datetime

    def __post_init__(self) -> None:
        if not isinstance(self.filename, str) or not self.filename.strip():
            raise ValueError("Filename must not be empty.")
        if type(self.pages) is not int or self.pages <= 0:
            raise ValueError("Pages must be a positive integer.")
        if not isinstance(self.submitted_at, datetime):
            raise TypeError("submitted_at must be a datetime.")
        if self.submitted_at.tzinfo is None or self.submitted_at.utcoffset() is None:
            raise ValueError("submitted_at must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class Page:
    url: str
    title: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.url, str) or not self.url.strip():
            raise ValueError("URL must not be empty.")
        if self.title is not None:
            if not isinstance(self.title, str) or not self.title.strip():
                raise ValueError("Title must be a non-empty string when provided.")

    def display_name(self) -> str:
        return self.title.strip() if self.title else self.url.strip()
