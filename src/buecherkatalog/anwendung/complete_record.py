"""Complete an open record by hand (BUCH-8, BUCH-9)."""

from datetime import datetime

from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.model import Book, Path, Queue, Record
from buecherkatalog.kern.ports import Repository


def confirm_edition(repo: Repository, record: Record, edition: Candidate, now: datetime) -> None:
    """Take over the edition a person has seen and chosen; raises RecordChangedError or StorageError."""
    book = Book.from_entry(edition.entry)
    repo.complete(record.id, Path.CONFIRMED, book, text_entered=False, now=now)


def no_edition_fits(repo: Repository, record: Record) -> None:
    repo.move_to_queue(record.id, Queue.RECORD)


def record_book(
    repo: Repository, record: Record, entered: BookInput, template: Candidate | None, now: datetime
) -> None:
    """Complete the record with the data entered.

    An unchanged template counts as recorded without text entry. Raises InvalidBookError,
    RecordChangedError or StorageError.
    """
    book = entered.check()
    text_entered = template is None or book != Book.from_entry(template.entry)
    repo.complete(record.id, Path.RECORDED, book, text_entered=text_entered, now=now)
