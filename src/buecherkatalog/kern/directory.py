"""The directory of books: equal books become one entry with a number of copies (GR4)."""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from buecherkatalog.kern.model import NO_ISBN, Book, Record, RecordStatus


@dataclass(frozen=True, slots=True)
class DirectoryEntry:
    book: Book
    """As in the record completed first."""
    photo_ids: Sequence[int]
    """One for each copy."""

    @property
    def copies(self) -> int:
        return len(self.photo_ids)


def build_directory(records: Iterable[Record]) -> Sequence[DirectoryEntry]:
    """Completed records grouped by ISBN; books without an ISBN stay apart. Ordered by author and title."""
    done = [(record, record.book) for record in records if record.status is RecordStatus.DONE and record.book]
    done.sort(key=lambda pair: (pair[0].completed_at is None, pair[0].completed_at, pair[0].id))
    groups: dict[str, tuple[Book, list[int]]] = {}
    for record, book in done:
        key = f"{NO_ISBN} {record.id}" if book.isbn == NO_ISBN else book.isbn
        groups.setdefault(key, (book, []))[1].append(record.photo_id)
    entries = [DirectoryEntry(book, photo_ids) for book, photo_ids in groups.values()]
    return sorted(entries, key=lambda e: (e.book.author.casefold(), e.book.title.casefold(), e.book.isbn))
