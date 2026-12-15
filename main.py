#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by recipe — make.fun entry.

Writes one short DIY perfume recipe (at most 800 characters) to
/output/entry.txt. It is an original inspired-by blend built only
from the publicly listed notes (blackcurrant and pear; iris, jasmine
and orange blossom; praline, vanilla, patchouli and tonka bean) —
not the proprietary formula. Every ingredient is given in grams,
the amounts sum to a mixable 10.0 g, and the text closes with one
patch-test safety note at the end.
"""

import os

ENTRY = (
    "Kitchen Iris Praline — an original inspired-by blend (10.0 g total)\n"
    "Top: blackcurrant accord 0.6 g, pear accord 0.8 g. "
    "Heart: iris accord 1.2 g, jasmine accord 0.9 g, orange blossom accord 0.7 g. "
    "Base: praline accord 1.0 g, vanilla accord 0.8 g, patchouli oil 0.4 g, "
    "tonka bean accord 0.6 g. Perfumer's alcohol 3.0 g.\n"
    "1) Weigh base, then heart, then top into a clean glass vial; add the alcohol. "
    "2) Cap and swirl 30 seconds; rest 24 hours and swirl again. "
    "3) Macerate 14 days in a dark cupboard, swirling every other day. "
    "4) Chill 2 hours, paper-filter into a spray bottle, rest 48 hours before wearing.\n"
    "Patch test: dab one drop inside your elbow, wait 24 hours, and skip it if irritation appears."
)

MAX_CHARS = 800


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-800 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\r" in text:
        raise ValueError("entry must be trimmed, LF only")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the gate cap in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
