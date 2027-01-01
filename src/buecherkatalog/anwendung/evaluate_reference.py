"""Evaluate the recorded books against a reference (BUCH-17)."""

from collections.abc import Collection, Sequence

from buecherkatalog.kern.evaluation import Evaluation, PhotoRecords, ReferenceBook, evaluate
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.ports import Repository


def spine_numbers(repo: Repository, photo_id: int) -> Collection[int]:
    return {spine.number for spine in repo.spines(photo_id)}


def evaluate_reference(repo: Repository, reference: Sequence[ReferenceBook], rules: MatchRules) -> Evaluation:
    """Only the photos of the reference count."""
    photos = {}
    for photo_id in {book.photo_id for book in reference}:
        numbers = {spine.id: spine.number for spine in repo.spines(photo_id)}
        records = [(numbers.get(record.spine_id or 0), record) for record in repo.records(photo_id)]
        photos[photo_id] = PhotoRecords(len(numbers), records)
    return evaluate(reference, photos, rules)
