"""ISBN: validation and conversion to ISBN-13 (GR11)."""

import re

_CANDIDATE = re.compile(
    r"(?<!\d)97[89](?:[ -]?\d){10}(?![ -]?\d)|(?<!\d)\d(?:[ -]?\d){8}[ -]?[\dXx](?![ -]?\d)"
)


def find_isbn(text: str) -> str | None:
    """The first valid ISBN in the text as ISBN-13 without hyphens."""
    for match in _CANDIDATE.finditer(text):
        digits = re.sub(r"[ -]", "", match.group()).upper()
        if len(digits) == 13 and digits[-1] == _check_digit(digits[:12]):
            return digits
        if len(digits) == 10 and _valid_isbn10(digits):
            return f"978{digits[:9]}{_check_digit('978' + digits[:9])}"
    return None


def _check_digit(first_twelve: str) -> str:
    total = sum(int(digit) * (3 if index % 2 else 1) for index, digit in enumerate(first_twelve))
    return str(-total % 10)


def _valid_isbn10(digits: str) -> bool:
    values = [10 if digit == "X" else int(digit) for digit in digits]
    return sum(value * (10 - index) for index, value in enumerate(values)) % 11 == 0
