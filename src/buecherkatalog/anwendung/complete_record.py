"""Complete an open record by hand (BUCH-8)."""

from datetime import datetime

from buecherkatalog.kern.matching import MatchRules, tied_editions
from buecherkatalog.kern.model import Book, Path, Queue, Record
from buecherkatalog.kern.ports import Repository


def confirm_edition(repo: Repository, record: Record, rank: int, rules: MatchRules, now: datetime) -> None:
    """Take over the edition with this rank; raises RecordChangedError or StorageError."""
    (entry,) = [c.entry for c in tied_editions(repo.record_candidates(record), rules) if c.rank == rank]
    repo.complete(record.id, Path.CONFIRMED, Book.from_entry(entry), text_entered=False, now=now)


def no_edition_fits(repo: Repository, record: Record) -> None:
    repo.move_to_queue(record.id, Queue.RECORD)
