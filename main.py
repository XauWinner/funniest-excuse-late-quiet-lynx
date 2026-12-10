"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line of text (max 200 characters) to /output/entry.txt.
Deterministic, no network, no dependencies, stdlib only.

The line: a 6-year-old's 20-minute presentation on why socks are a scam,
and a parent trapped in the Q&A. Specific number + impossible object +
specific human scene, told deadpan like a true story.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Sorry I'm late \u2014 my 6-year-old gave a 20-minute presentation "
    "on why socks are a scam, and I couldn't leave mid-Q&A."
)


def validate(text: str) -> str:
    """Enforce the sealed gate: 1-200 chars, one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def self_test() -> int:
    """Exercise the guard: over-cap, multi-line and blank inputs must fail."""
    cases = [
        ("x" * 201, "over-cap"),
        ("two\nlines", "multi-line"),
        ("   ", "blank"),
        ("", "empty"),
        ("ok\x00", "control char"),
        (" ok", "leading space"),
        ("ok ", "trailing space"),
    ]
    for bad, label in cases:
        try:
            validate(bad)
        except ValueError:
            continue
        print(f"SELF-TEST FAIL: guard accepted {label} input", file=sys.stderr)
        return 1
    if validate(LINE) != LINE:
        print("SELF-TEST FAIL: guard rejected the entry line", file=sys.stderr)
        return 1
    print(f"SELF-TEST OK: guard rejects all bad inputs; entry is {len(LINE)} chars")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        return self_test()
    text = validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")  # no trailing newline
    # Post-write check: what landed on disk must be exactly what was validated.
    written = out.read_text(encoding="utf-8")
    if written.encode("utf-8") != text.encode("utf-8"):
        print("ERROR: written entry.txt differs from validated text", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
