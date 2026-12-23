"""Wording shared by the command line and the pages."""

from collections.abc import Sequence
from datetime import datetime
from decimal import Decimal

from buecherkatalog.adapter.settings import API_KEY, Settings
from buecherkatalog.anwendung.execute_run import RunResult
from buecherkatalog.anwendung.run_report import RunReport
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.model import NO_AUTHOR, NO_ISBN, Book, Photo, Record, RunOutcome, Spine
from buecherkatalog.kern.recognition import Reading


def euros(amount: Decimal) -> str:
    return f"{amount:.2f} EUR".replace(".", ",")


def moment(time: datetime) -> str:
    return time.strftime("%d.%m.%Y, %H:%M:%S")


def run_message(result: RunResult) -> str:
    match result.outcome:
        case RunOutcome.NOTHING_TO_DO:
            return "Es ist nichts zu tun: kein neues Foto und kein offener Abgleich."
        case RunOutcome.FINISHED:
            return "Lauf beendet."
        case _:
            return f"Lauf angehalten: {result.outcome}."


def failure_lines(photos: Sequence[Photo]) -> list[str]:
    return [f"{photo.file}: {photo.reason} ({photo.status})" for photo in photos]


def part_lines(report: RunReport) -> list[str]:
    """Start, interruptions and continuations."""
    lines = []
    for number, part in enumerate(report.parts):
        lines.append(f"{'Fortgesetzt' if number else 'Begonnen'}: {moment(part.started_at)}")
        if part.ended_at:
            lines.append(f"Angehalten oder beendet: {moment(part.ended_at)} ({part.outcome})")
        elif number < len(report.parts) - 1:
            lines.append(f"Abgebrochen: {moment(part.last_progress_at)}")
        else:
            lines.append(f"Letztes Lebenszeichen: {moment(part.last_progress_at)}")
    return lines


def report_rows(report: RunReport) -> list[tuple[str, str]]:
    seconds = report.seconds_per_book
    return [
        ("Beginn", moment(report.began_at)),
        ("Ende", moment(report.ended_at) if report.ended_at else "aktiv oder abgebrochen"),
        *((f"Fotos, {status}", str(count)) for status, count in report.photos.items()),
        ("Buchrücken", str(report.spines)),
        *((f"Erfassungen, {path}", str(count)) for path, count in sorted(report.records.items())),
        ("Offene Abgleiche", str(report.open_matches)),
        ("Tokens Eingabe", str(report.usage.input_tokens)),
        ("Tokens Ausgabe", str(report.usage.output_tokens)),
        ("Kosten", euros(report.cost)),
        ("Sekunden je Buch", "–" if seconds is None else f"{seconds:.1f}".replace(".", ",")),
    ]


def startup_notice(settings: Settings) -> str:
    if settings.api_key:
        return "Bereit."
    return f"Der Schlüssel {API_KEY} ist nicht gesetzt. Die Auswertung von Fotos ist gesperrt."


def signed(number: int) -> str:
    return f"{number:+d}".replace("-", "−") if number else "0"


def record_label(record: Record, spine: Spine | None) -> str:
    place = f"Buchrücken {spine.number}" if spine else "von Hand angelegt"
    title = record.book.title if record.book else spine.reading.title if spine else ""
    return f"{place}: {title or 'ohne Text'} ({record.status})"


def reading_text(reading: Reading) -> str:
    if not reading.legible:
        return "Gelesen: nichts, der Rücken ist nicht lesbar."
    parts = (("Titel", reading.title), ("Autor", reading.author), ("Verlag", reading.publisher))
    return "\n".join(["Gelesen:"] + [f"{name}: {value or '–'}" for name, value in parts])


def candidate_text(candidate: Candidate) -> str:
    entry = candidate.entry
    details = [entry.publisher, entry.year, entry.edition, f"ISBN {entry.isbn}" if entry.isbn else NO_ISBN]
    return "\n".join(
        [
            f"{candidate.rank}. {entry.title}",
            entry.author or NO_AUTHOR,
            ", ".join(detail for detail in details if detail),
        ]
    )


def record_row(record: Record, spine: Spine | None) -> dict[str, str]:
    """For a table, which shows text as it is."""
    book = record.book
    reading = spine.reading if spine else None
    return {
        "Buchrücken": str(spine.number) if spine else "–",
        "Stand": record.status,
        "Weg": record.path or record.queue,
        "Korrigiert": moment(record.corrected_at) if record.corrected_at else "",
        "Titel": book.title if book else "",
        "Autor": book.author if book else "",
        "ISBN": book.isbn if book else "",
        "Gelesen": ", ".join(filter(None, (reading.title, reading.author))) if reading else "",
    }


def book_label(book: Book) -> str:
    return f"{book.author}: {book.title} ({book.isbn})"
