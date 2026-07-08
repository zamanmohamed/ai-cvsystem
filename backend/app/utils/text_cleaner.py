"""Helpers for cleaning and normalising extracted text."""

import re


def clean_text(text: str) -> str:
    """Collapse excessive whitespace while keeping paragraph breaks."""
    if not text:
        return ""
    # Normalise line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Collapse runs of spaces/tabs.
    text = re.sub(r"[ \t]+", " ", text)
    # Collapse 3+ newlines into a double newline.
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Strip trailing spaces on each line.
    text = "\n".join(line.strip() for line in text.split("\n"))
    return text.strip()


def truncate(text: str, max_chars: int = 12000) -> str:
    """Truncate text to keep prompt sizes manageable."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n\n[...truncated...]"
