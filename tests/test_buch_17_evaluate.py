"""BUCH-17: evaluate the records against a reference."""

import os
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import replace
from fractions import Fraction
from pathlib import Path as FilePath

import pytest
from bench import NOW, Bench, edition, isbn

from buecherkatalog.adapter.reference_file import InvalidReferenceError, read_reference
from buecherkatalog.anwendung.change_record import add_book, correct_record, strike_record
from buecherkatalog.anwendung.evaluate_reference import evaluate_reference
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.evaluation import Evaluation, PhotoRecords, ReferenceBook, Share, evaluate
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import NO_ISBN, Book, Path, Queue, Record, RecordStatus
from buecherkatalog.ui.cli import main
from buecherkatalog.ui.texts import share_text

RULES = MatchRules()
HEADER = "Foto;Nummer;Autor;Titel;ISBN;Rücken beschriftet"


def book(number: int, *, labelled: bool = True, **changes: object) -> ReferenceBook:
    result = ReferenceBook(1, number, f"Titel {number}", "Eva Beet", isbn(number), labelled)
    return replace(result, **changes)  # type: ignore[arg-type]


def record(number: int, path: Path = Path.AUTOMATIC, *, text: bool = False, wrong: bool = False) -> Record:
    recorded = Book(f"Titel {number}", "Eva Beet", isbn(number + 5000 if wrong else number))
    return Record(number, 1, number, RecordStatus.DONE, Queue.RECORD, path, recorded, text, NOW)


def result_of(reference: Sequence[ReferenceBook], records: Sequence[Record]) -> Evaluation:
    photo = PhotoRecords(len(records), [(record.id, record) for record in records])
    return evaluate(reference, {1: photo}, RULES)


def test_ak1_share_without_text_entry() -> None:
    reference = [book(n, labelled=n <= 90) for n in range(1, 101)]
    records = [record(n) for n in range(1, 21)]
    records += [record(n, Path.CONFIRMED) for n in range(21, 51)]
    records += [record(n, Path.RECORDED) for n in range(51, 64)]
    records += [record(n, Path.RECORDED, text=True) for n in range(64, 101)]
    result = result_of(reference, records)
    assert (result.without_text.count, result.without_text.total) == (63, 90)
    assert result.without_text.reached
    assert share_text(result.without_text) == "63 von 90, 70,00 %, Ziel 70 % erreicht"
    assert result.by_path == {Path.AUTOMATIC: 20, Path.CONFIRMED: 30, Path.RECORDED: 13}


def test_unlabelled_book_does_not_count_even_if_recorded_without_text_entry() -> None:
    result = result_of([book(1), book(2, labelled=False)], [record(1), record(2)])
    assert (result.without_text.count, result.without_text.total) == (1, 1)


def test_ak2_wrong_takeovers_are_named() -> None:
    records = [record(n, wrong=n <= 2) for n in range(1, 66)]
    records += [record(n, Path.RECORDED, text=True) for n in range(66, 91)]
    result = result_of([book(n) for n in range(1, 91)], records)
    assert (result.without_text.count, result.without_text.total) == (63, 90)
    named = [(w.book.photo_id, w.book.number, w.recorded_isbn, w.book.isbn) for w in result.wrong_takeovers]
    assert named == [(1, 1, isbn(5001), isbn(1)), (1, 2, isbn(5002), isbn(2))]


def test_ak3_accuracy() -> None:
    reference = [book(n) for n in range(1, 101)]
    reference[0] = book(1, title="Anders")
    reference[1] = book(2, author="Jemand")
    result = result_of(reference, [record(n, wrong=n in (3, 4, 5)) for n in range(1, 101)])
    assert share_text(result.accuracy) == "95 von 100, 95,00 %, Ziel 95 % erreicht"


def test_ak3_writing_does_not_matter_for_author_and_title() -> None:
    result = result_of([book(1, author="BEET, Eva", title="Der Titel: 1")], [record(1)])
    assert result.accuracy.count == 1


def test_ak4_deviation_and_share_without_isbn() -> None:
    reference = [book(n, isbn=NO_ISBN if n <= 3 else isbn(n)) for n in range(1, 37)]
    result = result_of(reference, [record(n) for n in range(1, 35)])
    assert result.deviations == {1: -2}
    assert (result.without_isbn.count, result.without_isbn.total) == (3, 36)


def test_ak5_just_below_the_goal() -> None:
    records = [record(n, text=n > 149) for n in range(1, 214)]
    result = result_of([book(n) for n in range(1, 214)], records)
    assert share_text(result.without_text) == "149 von 213, 69,95 %, Ziel 70 % nicht erreicht"


def test_goal_is_checked_with_the_exact_ratio() -> None:
    share = Share(69999, 100000, Fraction(70, 100))
    assert share_text(share) == "69999 von 100000, 70,00 %, Ziel 70 % nicht erreicht"


def test_ak6_corrected_takeover(bench: Bench) -> None:
    (taken_over,) = bench.add_records([edition(1)])
    assert taken_over.book is not None
    right = BookInput(taken_over.book.title, taken_over.book.author, isbn(2))
    correct_record(bench.repo, taken_over, right, NOW)
    reference = [ReferenceBook(1, 1, right.title, right.author, isbn(2), True)]
    result = evaluate_reference(bench.repo, reference, RULES)
    assert (result.without_text.count, result.without_text.total) == (0, 1)
    assert [wrong.recorded_isbn for wrong in result.wrong_takeovers] == [isbn(1)]
    assert (result.accuracy.count, result.accuracy.total) == (1, 1)


@pytest.mark.parametrize("number", [isbn(7), NO_ISBN])
def test_ak7_missed_added_and_additional_books(bench: Bench, number: str) -> None:
    bench.add_records([edition(1)], [edition(2)])
    add_book(bench.repo, 1, BookInput("Der Garten", "Eva Beet", number), NOW)
    reference = [
        ReferenceBook(1, None, "Der Garten", "Eva Beet", number, True),
        ReferenceBook(1, None, "Der Wald", "Eva Beet", number if number == NO_ISBN else isbn(8), True),
        ReferenceBook(1, 1, "Digitale Fotografie", "Anna Müller", isbn(1), True),
    ]
    result = evaluate_reference(bench.repo, reference, RULES)
    assert (result.without_text.count, result.without_text.total) == (1, 3)
    assert [missing.title for missing in result.missing] == ["Der Wald"]
    assert [(n, extra.book and extra.book.isbn) for n, extra in result.additional] == [(2, isbn(2))]
    assert (result.accuracy.count, result.accuracy.total) == (2, 2)


def test_open_and_struck_records_are_no_result(bench: Bench) -> None:
    struck, _ = bench.add_records([edition(1)], [])
    strike_record(bench.repo, struck)
    reference = [ReferenceBook(1, n, "Digitale Fotografie", "Anna Müller", isbn(1), True) for n in (1, 2)]
    result = evaluate_reference(bench.repo, reference, RULES)
    assert (result.without_text.count, result.without_text.total, result.accuracy.total) == (0, 2, 0)
    assert [missing.number for missing in result.missing] == [1]
    assert share_text(result.accuracy) == "keine Bücher"


def write(tmp_path: FilePath, *rows: str, header: str = HEADER, encoding: str = "utf-8") -> FilePath:
    path = tmp_path / "referenz.csv"
    path.write_text("\n".join([header, *rows]), encoding=encoding)
    return path


GOOD = f"R001/00.jpg;1;Anna Müller;Digitale Fotografie;{isbn(1)};ja"


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig", "cp1252"])
def test_reference_is_read(tmp_path: FilePath, encoding: str) -> None:
    rows = (GOOD, ";;;;;", "R001\\00.jpg;;;Der Garten;Ohne ISBN;Nein")
    books = read_reference(write(tmp_path, *rows, encoding=encoding), {"R001/00.jpg": 1}, lambda _: {1})
    assert books == [
        ReferenceBook(1, 1, "Digitale Fotografie", "Anna Müller", isbn(1), True),
        ReferenceBook(1, None, "Der Garten", "ohne Autor", NO_ISBN, False),
    ]


@pytest.mark.parametrize(
    ("row", "problem"),
    [
        (GOOD.replace("R001", "R999"), "Zeile 3: Foto „R999/00.jpg“ ist unbekannt"),
        (GOOD.replace(";1;", ";x;"), "Zeile 3: Nummer „x“"),
        (GOOD, "Zeile 3: Nummer 1 kommt auf diesem Foto doppelt vor"),
        (GOOD.replace("Digitale Fotografie", ""), "Zeile 3: Titel fehlt"),
        (GOOD.replace(isbn(1), "123"), "Zeile 3: ISBN „123“"),
        (GOOD.replace(";ja", ";"), "Zeile 3: Rücken beschriftet"),
    ],
)
def test_ak8_faulty_line_is_named(tmp_path: FilePath, row: str, problem: str) -> None:
    with pytest.raises(InvalidReferenceError, match=problem):
        read_reference(write(tmp_path, GOOD, row), {"R001/00.jpg": 1}, lambda _: {1})


def test_ak8_missing_column_is_named(tmp_path: FilePath) -> None:
    header = HEADER.replace("ISBN;", "")
    with pytest.raises(InvalidReferenceError, match="fehlt: ISBN"):
        read_reference(write(tmp_path, header=header), {}, lambda _: {1})


def test_reference_without_books_or_file(tmp_path: FilePath) -> None:
    with pytest.raises(InvalidReferenceError, match="kein Buch"):
        read_reference(write(tmp_path), {}, lambda _: {1})
    with pytest.raises(InvalidReferenceError, match="nicht lesbar"):
        read_reference(tmp_path / "fehlt.csv", {}, lambda _: {1})


def test_command_line(bench: Bench, tmp_path: FilePath, capsys: pytest.CaptureFixture[str]) -> None:
    bench.add_records([edition(1)], [edition(2)], [])
    env = {"BUCH_DATA_DIR": str(bench.root)}
    rows = (GOOD, f"R001/00.jpg;2;A;B;{isbn(3)};ja", f"R001/00.jpg;;A;Übersehen;{isbn(4)};ja")
    assert main(["auswerten", str(write(tmp_path, *rows))], env) == 0
    lines = capsys.readouterr().out.splitlines()
    assert "Ohne Texteingabe mit richtiger ISBN: 1 von 3, 33,33 %, Ziel 70 % nicht erreicht" in lines
    assert f"  R001/00.jpg, Nummer 2: erfasst {isbn(2)}, richtig {isbn(3)}" in lines
    assert "  R001/00.jpg, Nummer –: Übersehen" in lines
    assert "  R001/00.jpg, Nummer 3: offen" in lines
    assert "  R001/00.jpg: 0" in lines


def test_ak8_no_evaluation_on_the_command_line(
    bench: Bench, tmp_path: FilePath, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(["auswerten", str(write(tmp_path, GOOD))], {"BUCH_DATA_DIR": str(bench.root)}) == 1
    assert capsys.readouterr().out == "Referenz, Zeile 2: Foto „R001/00.jpg“ ist unbekannt.\n"


def test_ak2_wrongly_confirmed_edition_is_no_wrong_takeover() -> None:
    records = [record(1, wrong=True), record(2, Path.CONFIRMED, wrong=True), record(3)]
    result = result_of([book(n) for n in range(1, 4)], records)
    assert [wrong.book.number for wrong in result.wrong_takeovers] == [1]
    assert (result.without_text.count, result.accuracy.count) == (1, 1)


def test_ak7_number_goes_before_isbn(bench: Bench) -> None:
    bench.add_records([edition(1)], [edition(1)])
    reference = [
        ReferenceBook(1, None, "Digitale Fotografie", "Anna Müller", isbn(1), True),
        ReferenceBook(1, 1, "Der Wald", "Eva Beet", isbn(8), True),
    ]
    result = evaluate_reference(bench.repo, reference, RULES)
    assert [wrong.book.title for wrong in result.wrong_takeovers] == ["Der Wald"]
    assert (result.missing, result.additional) == ([], [])


def test_ak7_struck_records_are_not_additional(bench: Bench) -> None:
    _, second = bench.add_records([edition(1)], [edition(2)])
    strike_record(bench.repo, second)
    reference = [ReferenceBook(1, 1, "Digitale Fotografie", "Anna Müller", isbn(1), True)]
    assert evaluate_reference(bench.repo, reference, RULES).additional == []


def test_ak7_book_struck_and_added_anew(bench: Bench) -> None:
    (wrong,) = bench.add_records([edition(1)])
    strike_record(bench.repo, wrong)
    add_book(bench.repo, 1, BookInput("Der Garten", "Eva Beet", isbn(7)), NOW)
    reference = [ReferenceBook(1, 1, "Der Garten", "Eva Beet", isbn(7), True)]
    result = evaluate_reference(bench.repo, reference, RULES)
    assert (result.missing, result.additional) == ([], [])
    assert (result.accuracy.count, result.without_text.count) == (1, 0)


def test_ak8_number_that_is_not_on_the_photo(tmp_path: FilePath) -> None:
    row = GOOD.replace(";1;", ";2;")
    with pytest.raises(InvalidReferenceError, match="Zeile 3: Nummer 2 gibt es auf diesem Foto nicht"):
        read_reference(write(tmp_path, GOOD, row), {"R001/00.jpg": 1}, lambda _: {1})


def test_output_can_be_redirected_into_a_file(bench: Bench, tmp_path: FilePath) -> None:
    bench.add_records([edition(1)])
    path = write(tmp_path, GOOD, f"R001/00.jpg;;A;Übersehen;{isbn(4)};ja")
    env = {**os.environ, "BUCH_DATA_DIR": str(bench.root), "PYTHONIOENCODING": "cp1252"}
    command = [sys.executable, "-c", "import sys; from buecherkatalog.ui.cli import main; sys.exit(main())"]
    result = subprocess.run([*command, "auswerten", str(path)], env=env, capture_output=True, check=False)
    assert result.returncode == 0, result.stderr
    assert "R001/00.jpg: −1" in result.stdout.decode("utf-8")
