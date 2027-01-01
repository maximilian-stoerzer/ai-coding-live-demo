"""Text from outside: photos and catalogues."""

import unicodedata


def clean(text: str) -> str:
    """One line without control characters and without halves of characters, which cannot be stored."""
    kept = "".join(" " if char in "\t\r\n" else char for char in text)
    kept = "".join(char for char in kept if unicodedata.category(char) not in ("Cc", "Cs"))
    return unicodedata.normalize("NFC", kept).strip()
