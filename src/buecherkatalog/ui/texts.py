"""Wording shared by the command line and the pages."""

from collections.abc import Mapping, Sequence
from dataclasses import astuple
from datetime import datetime
from decimal import Decimal

from buecherkatalog.adapter.settings import API_KEY, Settings
from buecherkatalog.anwendung.execute_run import Progress, RunResult
from buecherkatalog.anwendung.run_report import RunReport
from buecherkatalog.kern.book_input import BookInput
from buecherkatalog.kern.catalog import Candidate
from buecherkatalog.kern.evaluation import Evaluation, Share
from buecherkatalog.kern.model import NO_AUTHOR, NO_ISBN, Book, Path, Photo, Record, RunOutcome, Spine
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
            text = "Lauf beendet."
        case _:
            text = f"Lauf angehalten: {result.outcome}."
    if result.open_matches:
        text += (
            f" Bei {result.open_matches} Büchern hat ein Katalog nicht geantwortet;"
            " der nächste Start holt den Abgleich nach."
        )
    return text


def progress_text(progress: Progress) -> str:
    text = f"{progress.finished} von {progress.total} Fotos fertig, bisher {euros(progress.cost)}"
    return f"{text}, {progress.unmatched} Bücher im Abgleich" if progress.unmatched else text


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
        ("Sekunden je Buch", seconds_text(seconds)),
    ]


def startup_notice(settings: Settings) -> str:
    if settings.api_key:
        return "Bereit."
    return f"Der Schlüssel {API_KEY} ist nicht gesetzt. Die Auswertung von Fotos ist gesperrt."


def open_notice(settings: Settings, until: datetime) -> str:
    return f"Zugriff aus dem Netz: https://{settings.host}, Zertifikat gültig bis {moment(until)}."


def closed_notice(settings: Settings, reason: object) -> str:
    login = "mit Anmeldung" if settings.passwords else "ohne Anmeldung"
    return f"Kein Zugriff aus dem Netz, nur auf diesem Rechner und {login}: {reason}."


def seconds_text(seconds: float | None) -> str:
    return "–" if seconds is None else f"{seconds:.1f}".replace(".", ",")


def signed(number: int) -> str:
    return f"{number:+d}".replace("-", "−") if number else "0"


def record_label(record: Record, spine: Spine | None) -> str:
    """Different for every record of a photo, as a choice is identified by its label."""
    place = f"Buchrücken {spine.number}" if spine else f"von Hand angelegt, Nr. {record.id}"
    title = record.book.title if record.book else spine.reading.title if spine else ""
    return f"{place}: {title or 'ohne Text'}" + (f" ({record.book.isbn})" if record.book else "")


def reading_text(reading: Reading) -> str:
    if not reading.legible:
        return "Gelesen: nichts, der Rücken ist nicht lesbar."
    parts = (("Titel", reading.title), ("Autor", reading.author), ("Verlag", reading.publisher))
    return "\n".join(["Gelesen:"] + [f"{name}: {value or '–'}" for name, value in parts])


def input_text(entered: BookInput) -> str:
    names = ("Titel", "Autor", "ISBN", "Verlag", "Jahr", "Auflage")
    values = zip(names, astuple(entered), strict=True)
    return "\n".join(["Nicht gespeichert:"] + [f"{name}: {value}" for name, value in values if value])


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
        "Buchrücken": str(spine.number) if spine else f"– (Nr. {record.id})",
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


def share_text(share: Share) -> str:
    if not share.total:
        return "keine Bücher"
    # Rounded only for display; the goal is checked with the exact ratio (AN-17).
    percent = f"{Decimal(100 * share.count) / share.total:.2f} %".replace(".", ",")
    text = f"{share.count} von {share.total}, {percent}"
    if share.goal is None:
        return text
    return f"{text}, Ziel {float(100 * share.goal):.0f} % {'erreicht' if share.reached else 'nicht erreicht'}"


def evaluation_lines(result: Evaluation, photos: Mapping[int, Photo]) -> list[str]:
    def place(photo_id: int, number: int | None) -> str:
        return f"{photos[photo_id].file}, Nummer {number or '–'}"

    lines = [f"Ohne Texteingabe mit richtiger ISBN: {share_text(result.without_text)}"]
    names = {Path.RECORDED: "nacherfasst per Kandidat"}
    for path in dict.fromkeys((Path.AUTOMATIC, Path.CONFIRMED, Path.RECORDED, *result.by_path)):
        lines.append(f"  {names.get(path, path)}: {result.by_path.get(path, 0)}")
    lines.append(f"Richtige Angaben: {share_text(result.accuracy)}")
    lines.append(f"Bücher ohne ISBN: {share_text(result.without_isbn)}")
    lines.append(f"Falsche automatische Übernahmen: {len(result.wrong_takeovers)}")
    for wrong in result.wrong_takeovers:
        where = place(wrong.book.photo_id, wrong.book.number)
        lines.append(f"  {where}: erfasst {wrong.recorded_isbn}, richtig {wrong.book.isbn}")
    lines.append("Abweichung je Foto (erkannte Buchrücken minus Bücher der Referenz):")
    lines += [
        f"  {photos[photo_id].file}: {signed(number)}" for photo_id, number in result.deviations.items()
    ]
    lines.append(f"Bücher der Referenz ohne Erfassung: {len(result.missing)}")
    lines += [f"  {place(book.photo_id, book.number)}: {book.title}" for book in result.missing]
    lines.append(f"Erfassungen ohne Buch in der Referenz: {len(result.additional)}")
    for number, record in result.additional:
        title = record.book.title if record.book else record.status
        lines.append(f"  {place(record.photo_id, number)}: {title}")
    return lines
