"""Check what a person enters about a book (GR5)."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, replace

from buecherkatalog.kern.isbn import find_isbn
from buecherkatalog.kern.model import NO_ISBN, Book


class InvalidBookError(Exception):
    """The input cannot be saved; ``problems`` has a message for each field concerned."""

    def __init__(self, problems: Mapping[str, str]) -> None:
        super().__init__(" ".join(problems.values()))
        self.problems = problems


@dataclass(frozen=True, slots=True)
class BookInput:
    """As entered. NO_AUTHOR and NO_ISBN stand for the deliberate choice that there is none."""

    title: str = ""
    author: str = ""
    isbn: str = ""
    publisher: str = ""
    year: str = ""
    edition: str = ""

    def check(self) -> Book:
        """The book, its ISBN as ISBN-13; raises InvalidBookError."""
        book = Book(
            *(
                text.strip()
                for text in (self.title, self.author, self.isbn, self.publisher, self.year, self.edition)
            )
        )
        problems = {}
        if not book.title:
            problems["title"] = "Der Titel fehlt."
        if not book.author:
            problems["author"] = "Der Autor fehlt. Nennt das Buch keinen, wählen Sie „ohne Autor“."
        if not book.isbn:
            problems["isbn"] = "Die ISBN fehlt. Hat das Buch keine, wählen Sie „ohne ISBN“."
        elif book.isbn != NO_ISBN:
            isbn = parse_isbn(book.isbn)
            if isbn:
                book = replace(book, isbn=isbn)
            else:
                problems["isbn"] = f"Die ISBN „{book.isbn}“ ist falsch, bitte prüfen Sie die Ziffern."
        if problems:
            raise InvalidBookError(problems)
        return book


def parse_isbn(text: str) -> str | None:
    """ISBN-13 if the text is one valid ISBN and nothing else."""
    digits = re.sub(r"[\s\-–]", "", text)
    return find_isbn(digits) if re.fullmatch(r"\d{13}|\d{9}[\dXx]", digits) else None
