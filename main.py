#!/usr/bin/env python3
"""Deterministic entry for The Office One-Liner Open (make.fun program/v1)."""

from pathlib import Path
import sys

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280

# Locked Gen-2 blind-tournament champion (134 pure ASCII bytes).
ENTRY_TEXT = (
    "Greg volunteered for the coffee run before our budget meeting "
    "and walked in halfway through with four cold lattes and a fresh haircut."
)


def validate_entry(text: str) -> bytes:
    """Enforce make.fun gate invariants (UTF-8, 1..280 chars, non-blank, single-line)."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Entry text must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line without line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry text exceeds {MAX_CHARS} characters ({len(text)}).")
    return text.encode("utf-8")


def resolve_output_path(argv: list[str]) -> Path:
    """Return /output/entry.txt by default, or an explicit --output target for local testing."""
    if len(argv) == 3 and argv[1] == "--output":
        return Path(argv[2])
    return DEFAULT_OUTPUT_PATH


def write_entry(output_path: Path, text: str) -> bytes:
    """Validate and deterministically write UTF-8 text to output_path."""
    payload = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    return payload


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    output_path = resolve_output_path(args)
    write_entry(output_path, ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
