"""What the recognition service reads on a photo (GR1, A1, A13)."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Box:
    """Position on the upright photo as fractions of width and height."""

    left: float
    top: float
    right: float
    bottom: float


@dataclass(frozen=True, slots=True)
class Reading:
    """The text read on one book spine; what could not be read is empty."""

    title: str
    author: str
    publisher: str
    confidence: float
    box: Box

    @property
    def legible(self) -> bool:
        return bool(self.title or self.author)


@dataclass(frozen=True, slots=True)
class Usage:
    input_tokens: int
    output_tokens: int


@dataclass(frozen=True, slots=True)
class Answer:
    """An interpreted answer. It was paid for, whether it can be used or not."""

    id: str
    usage: Usage
    readings: tuple[Reading, ...] = ()
    unusable: str | None = None
    """The photo cannot be evaluated and has to be taken again."""
    failure: str | None = None
    """The answer itself is useless; the photo may be sent again."""


class UnusablePhotoError(Exception):
    """The photo cannot be evaluated and is not sent; the message is the reason."""


class RecognitionError(Exception):
    """There is no answer; the message is a reason fit for display. The photo may be tried again."""


class PhotoAccessError(RecognitionError):
    """The photo file is missing or cannot be read at the moment."""


class ServiceError(RecognitionError):
    """The service gave no answer; the next photo may fare the same."""


class KeyRejectedError(ServiceError):
    """No photo will be evaluated with this key."""


class AnswerNotStoredError(Exception):
    """The answer was paid for but cannot be stored; it must not be lost, and no other be asked for."""

    def __init__(self, answer: Answer) -> None:
        super().__init__("answer not stored")
        self.answer = answer


def confidence_or_zero(value: object) -> float:
    """Reading confidence between 0 and 1; missing or invalid values count as 0 (ADR 0006)."""
    if isinstance(value, bool) or not isinstance(value, int | float) or not 0 <= value <= 1:
        return 0.0
    return float(value)
