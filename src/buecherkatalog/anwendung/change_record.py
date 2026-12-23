"""Add, correct, strike and restore records (BUCH-12).

Every change cancels the note that the photo was checked. All functions may raise
StorageError; those with input raise InvalidBookError.
"""

from datetime import datetime

from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.model import Record
from buecherkatalog.kern.ports import RefusedError, Repository


def add_book(repo: Repository, photo_id: int, entered: BookInput, now: datetime) -> None:
    """A book on the photo that the tool has missed."""
    repo.add_record(photo_id, entered.check(), now)


def correct_record(repo: Repository, record: Record, entered: BookInput, now: datetime) -> None:
    """Change a completed record; a new title, author or ISBN counts as text entry (E2)."""
    book = entered.check()
    if book == record.book:
        raise RefusedError("Die Angaben sind unverändert.")
    repo.correct(record.id, book, now)


def strike_record(repo: Repository, record: Record) -> None:
    repo.strike(record.id)


def restore_record(repo: Repository, record: Record) -> None:
    """Take back the striking; the record has its former status and values again."""
    repo.restore(record.id)
