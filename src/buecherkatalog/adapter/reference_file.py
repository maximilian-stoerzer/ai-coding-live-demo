"""The reference recorded by hand, a CSV file as a spreadsheet saves it (BUCH-17)."""

import csv
import io
from collections.abc import Callable, Collection, Mapping, Sequence
from functools import cache
from pathlib import Path

from buecherkatalog.kern.book_input import parse_isbn
from buecherkatalog.kern.evaluation import ReferenceBook
from buecherkatalog.kern.model import NO_AUTHOR, NO_ISBN

COLUMNS = ("Foto", "Nummer", "Autor", "Titel", "ISBN", "Rücken beschriftet")
_LABELLED = {"ja": True, "nein": False}


class InvalidReferenceError(Exception):
    """The reference cannot be used; the message names the column or line."""


def read_reference(
    path: Path, photo_ids: Mapping[str, int], numbers: Callable[[int], Collection[int]]
) -> Sequence[ReferenceBook]:
    """``photo_ids``: the known photos by file, as the photo list shows them.

    ``numbers``: the numbers of the spines on a photo.
    """
    known = cache(numbers)
    text = _text(path)
    header = text.partition("\n")[0]
    rows = csv.DictReader(io.StringIO(text), delimiter=";" if ";" in header else ",", strict=True)
    try:
        missing = [name for name in COLUMNS if name not in (rows.fieldnames or [])]
        if missing:
            raise InvalidReferenceError(f"In der Referenz fehlt: {', '.join(missing)}.")
        books: list[ReferenceBook] = []
        used: set[tuple[int, int]] = set()
        for row in rows:
            values = {name: (row[name] or "").strip() for name in COLUMNS}
            if not any(values.values()):
                continue
            try:
                book = _book(values, photo_ids)
                if book.number is not None:
                    if book.number not in known(book.photo_id):
                        raise ValueError(f"Nummer {book.number} gibt es auf diesem Foto nicht")
                    if (book.photo_id, book.number) in used:
                        raise ValueError(f"Nummer {book.number} kommt auf diesem Foto doppelt vor")
                    used.add((book.photo_id, book.number))
            except ValueError as error:
                raise InvalidReferenceError(f"Referenz, Zeile {rows.line_num}: {error}.") from None
            books.append(book)
    except csv.Error as error:
        raise InvalidReferenceError(f"Referenz, Zeile {rows.line_num}: nicht lesbar.") from error
    if not books:
        raise InvalidReferenceError("Die Referenz enthält kein Buch.")
    return books


def _text(path: Path) -> str:
    try:
        content = path.read_bytes()
    except OSError as error:
        raise InvalidReferenceError(f"Die Referenz ist nicht lesbar: {path}") from error
    try:
        return content.decode("utf-8-sig")
    except UnicodeDecodeError:
        # Excel on a German Windows, if not told otherwise.
        return content.decode("cp1252", errors="replace")


def _book(values: Mapping[str, str], photo_ids: Mapping[str, int]) -> ReferenceBook:
    file = values["Foto"].replace("\\", "/")
    if file not in photo_ids:
        raise ValueError(f"Foto „{file}“ ist unbekannt")
    number = values["Nummer"]
    if number and not (number.isdecimal() and int(number)):
        raise ValueError(f"Nummer „{number}“ ist keine Nummer eines Buchrückens")
    if not values["Titel"]:
        raise ValueError("Titel fehlt")
    isbn = NO_ISBN if values["ISBN"].casefold() == NO_ISBN.casefold() else parse_isbn(values["ISBN"])
    if not isbn:
        raise ValueError(f"ISBN „{values['ISBN']}“ ist weder gültig noch „{NO_ISBN}“")
    labelled = _LABELLED.get(values["Rücken beschriftet"].casefold())
    if labelled is None:
        raise ValueError("Rücken beschriftet muss „ja“ oder „nein“ sein")
    return ReferenceBook(
        photo_id=photo_ids[file],
        number=int(number) if number else None,
        title=values["Titel"],
        author=values["Autor"] or NO_AUTHOR,
        isbn=isbn,
        labelled=labelled,
    )
