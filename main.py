#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - entry writer.

Writes a single one-line commit message (1-140 chars) to /output/entry.txt.
Python stdlib only, deterministic - no network, no randomness, no time input.
"""

from pathlib import Path

ENTRY = "small refactor: 214 files now blame me, and honestly, fair"


def main() -> None:
    # Validation: entry = subject + scale claim + deadpan verdict, plain ASCII, 1-140 chars.
    subject, _, rest = ENTRY.partition(": ")
    claim, sep, verdict = rest.partition(", and ")
    assert sep, "entry must carry a verdict clause"
    parts = (subject, claim, "and " + verdict)
    for part in parts:
        assert part.strip(), "each entry part must be non-empty"
        assert part.isascii(), "entry must be plain ASCII"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Self-check: what landed on disk must be exactly the validated entry.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt must equal ENTRY exactly"


if __name__ == "__main__":
    main()
