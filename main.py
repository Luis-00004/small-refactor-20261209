#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - entry writer.

Writes a single one-line commit message (1-140 chars) to /output/entry.txt.
Python stdlib only, deterministic - no network, no randomness, no time input.
"""

from pathlib import Path

ENTRY = "small refactor: 214 files now blame me, and honestly, fair"


def validate_entry_parts(entry: str) -> tuple[str, str, str]:
    """Per-part validation BEFORE writing: subject / claim / verdict.

    Each part is checked separately - non-empty, no stray whitespace,
    plain ASCII, single-line - and the parts must reassemble into the
    original line exactly.
    """
    subject, _, rest = entry.partition(": ")
    claim, sep, verdict = rest.partition(", and ")
    assert sep, "entry must carry a verdict clause"
    parts = {"subject": subject, "claim": claim, "verdict": "and " + verdict}
    for name, part in parts.items():
        assert part.strip(), f"entry {name} must be non-empty"
        assert part == part.strip(), f"entry {name} must not have stray whitespace"
        assert part.isascii(), f"entry {name} must be plain ASCII"
        assert "\n" not in part and "\r" not in part, f"entry {name} must be one line"
    # Reassembly: the validated parts must rebuild the entry verbatim.
    assert (
        parts["subject"] + ": " + parts["claim"] + ", " + parts["verdict"] == entry
    ), "entry parts must reassemble into the entry exactly"
    return parts["subject"], parts["claim"], parts["verdict"]


def main() -> None:
    # Step 1 - per-part validation (subject / claim / verdict), before writing.
    validate_entry_parts(ENTRY)
    # Whole-line checks: 1-140 chars, exactly one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Self-check 1: what landed on disk must be exactly the validated entry.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt must equal ENTRY exactly"
    # Self-check 2 (independent confirmation): the on-disk bytes must be
    # exactly the entry's bytes - same content, same byte length, no
    # trailing newline or extra bytes smuggled in by the write.
    on_disk = out.read_bytes()
    assert on_disk == ENTRY.encode("utf-8"), "entry.txt bytes must equal ENTRY bytes"
    assert len(on_disk) == len(ENTRY), "entry.txt byte length must equal len(ENTRY)"


if __name__ == "__main__":
    main()
