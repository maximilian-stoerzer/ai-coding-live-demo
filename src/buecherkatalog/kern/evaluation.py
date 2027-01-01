"""Compare the records with books recorded by hand, the reference (BUCH-17)."""

from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction

from buecherkatalog.kern.matching import MatchRules, all_words
from buecherkatalog.kern.model import NO_ISBN, Book, Path, Record, RecordStatus

# Business goals (NFR-01, NFR-02); they are compared with the exact ratio (AN-17).
WITHOUT_TEXT_GOAL = Fraction(70, 100)
ACCURACY_GOAL = Fraction(95, 100)


@dataclass(frozen=True, slots=True)
class ReferenceBook:
    photo_id: int
    number: int | None
    """Of the spine; None if the tool has missed the book."""
    title: str
    author: str
    isbn: str
    labelled: bool
    """Whether the spine bears any text."""


@dataclass(frozen=True, slots=True)
class PhotoRecords:
    spines: int
    records: Sequence[tuple[int | None, Record]]
    """Each with the number of its spine."""


@dataclass(frozen=True, slots=True)
class Share:
    count: int
    total: int
    goal: Fraction | None = None

    @property
    def reached(self) -> bool:
        return self.total > 0 and self.goal is not None and Fraction(self.count, self.total) >= self.goal


@dataclass(frozen=True, slots=True)
class WrongTakeover:
    book: ReferenceBook
    recorded_isbn: str


@dataclass(frozen=True, slots=True)
class Evaluation:
    without_text: Share
    """Labelled books recorded without text entry and with the right ISBN (Z4)."""
    by_path: Mapping[Path, int]
    """The same books by path."""
    accuracy: Share
    wrong_takeovers: Sequence[WrongTakeover]
    without_isbn: Share
    deviations: Mapping[int, int]
    """For each photo the spines recognised minus the books in the reference."""
    missing: Sequence[ReferenceBook]
    """Books without a record."""
    additional: Sequence[tuple[int | None, Record]]
    """Records without a book in the reference."""


def evaluate(
    reference: Sequence[ReferenceBook], photos: Mapping[int, PhotoRecords], rules: MatchRules
) -> Evaluation:
    pairs, additional = _assign(reference, photos, rules)
    done = [(book, r, r.book) for book, r in pairs if r and r.status is RecordStatus.DONE and r.book]
    hits = [
        record
        for book, record, recorded in done
        if book.labelled and record.without_text_entry and recorded.isbn == book.isbn
    ]
    books = Counter(book.photo_id for book in reference)
    return Evaluation(
        without_text=Share(len(hits), sum(book.labelled for book in reference), WITHOUT_TEXT_GOAL),
        by_path=Counter(record.path for record in hits if record.path),
        accuracy=Share(sum(_equal(book, b, rules) for book, _, b in done), len(done), ACCURACY_GOAL),
        wrong_takeovers=_wrong_takeovers(pairs),
        without_isbn=Share(sum(book.isbn == NO_ISBN for book in reference), len(reference)),
        deviations={photo_id: photos[photo_id].spines - count for photo_id, count in books.items()},
        missing=[book for book, record in pairs if not record or record.status is RecordStatus.STRUCK],
        additional=additional,
    )


def _assign(
    reference: Sequence[ReferenceBook], photos: Mapping[int, PhotoRecords], rules: MatchRules
) -> tuple[Sequence[tuple[ReferenceBook, Record | None]], Sequence[tuple[int | None, Record]]]:
    """By photo and number.

    By photo and ISBN, or title without an ISBN: books the tool has missed, and books whose record
    was struck and that may have been added anew (AN-16).
    """
    rest = {(photo_id, r.id): (n, r) for photo_id, p in photos.items() for n, r in p.records}
    numbers = {(photo_id, n): r.id for (photo_id, _), (n, r) in rest.items() if n is not None}
    pairs: list[tuple[ReferenceBook, Record | None]] = []
    searched: list[tuple[ReferenceBook, Record | None]] = []
    for book in reference:
        found = numbers.get((book.photo_id, book.number)) if book.number is not None else None
        record = rest.pop((book.photo_id, found))[1] if found is not None else None
        if record and record.status is not RecordStatus.STRUCK:
            pairs.append((book, record))
        else:
            searched.append((book, record))
    for book, struck in searched:
        same = (key for key, (_, r) in rest.items() if key[0] == book.photo_id and _same_book(book, r, rules))
        key = next(same, None)
        pairs.append((book, rest.pop(key)[1] if key else struck))
    return pairs, [(n, r) for n, r in rest.values() if r.status is not RecordStatus.STRUCK]


def _same_book(book: ReferenceBook, record: Record, rules: MatchRules) -> bool:
    if record.status is not RecordStatus.DONE or not record.book or record.book.isbn != book.isbn:
        return False
    return book.isbn != NO_ISBN or _same_words(book.title, record.book.title, rules)


def _wrong_takeovers(pairs: Sequence[tuple[ReferenceBook, Record | None]]) -> Sequence[WrongTakeover]:
    """Measured by what the tool has taken over, whatever a person has changed later."""
    wrong = []
    for book, record in pairs:
        if record and record.path is Path.AUTOMATIC:
            taken_over = record.original_book or record.book
            if taken_over and taken_over.isbn != book.isbn:
                wrong.append(WrongTakeover(book, taken_over.isbn))
    return wrong


def _equal(book: ReferenceBook, recorded: Book, rules: MatchRules) -> bool:
    return (
        book.isbn == recorded.isbn
        and _same_words(book.title, recorded.title, rules)
        and _same_words(book.author, recorded.author, rules)
    )


def _same_words(one: str, other: str, rules: MatchRules) -> bool:
    """Whatever their order, as catalogues write 'Ang, Tom' as well as 'Tom Ang' (AN-16)."""

    def words(text: str) -> set[str]:
        return set(rules.words(text) or all_words(text))

    return words(one) == words(other)
