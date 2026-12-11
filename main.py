"""Entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop Said Before Dying".

Prize pool: $2 across 3 paid places ($0.91 / $0.64 / $0.45).

Gate: this program must write ``/output/entry.txt`` as UTF-8 containing
1-120 characters, not only white space. Anything over 120 characters
or empty fails the gate; this entry is also exactly one line.

Pairwise judging criteria, in order:
    1. Is a one-line joke from a laptop dying at 1% battery with a
       flickering screen, and loses to any one-line joke from a laptop
       dying at 1% battery with a flickering screen.
    2. Lands a laugh on the first read, with a real twist or blunt
       absurdity rather than a pun that needs explaining
    3. Speaks in a clear laptop voice, panicked or dramatic or resigned
       or sarcastic, and not in a generic human voice
    4. Is short and sharp, setting up nothing the punchline does not
       pay off

Selection: five candidates were run through the local judge filter
(``judge_text.py``) with the criteria verbatim and in order and
``--max-chars 120``. Ollama was unavailable, so the filter used its
heuristic fallback; this line was the recommended winner at 82/100
(index 0, tied top score, shortest of the tied lines). The runners-up
bequeathed 47 Chrome tabs to a charger-finder, declared the flickering
laptop a haunted house, blamed dramatic buffering, and asked the
charger for commitment.

Why the winner works: it is unmistakably a dying laptop speaking -
charger, Chrome tabs, 1% - in a resigned, dramatic last-words voice.
The twist lands in one read: the tabs are not lost work, they are
fallen heroes, and the charger gets a deathbed confession of love.
At 76 characters it is short and sharp, with no setup the punchline
does not pay off.

Revision note: after the first local gate review, ``check()`` was
tightened twice - first to require the charger and the tabs by name,
then documented here - so the shipped line can never drift into a
generic dying-battery joke that loses the laptop voice.
"""

import os
from pathlib import Path

ENTRY = "Tell my charger I loved it, and tell Chrome those 47 tabs died heroes at 1%."


def check(text: str) -> str:
    """Validate *text* against the bounty gate and return it unchanged.

    Raises ValueError with a plain reason if any rule is broken.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text or "\t" in text:
        raise ValueError("entry must not contain doubled spaces or tabs")
    if "..." in text or "\u2026" in text:
        raise ValueError("entry must not contain an ellipsis")
    if not text.isascii():
        raise ValueError("entry must use plain ASCII punctuation only")
    if "1%" not in text:
        raise ValueError("entry must name the dying 1% battery")
    # Revision after local gate review: the laptop voice must stay
    # concrete, so require both the charger it addresses and the
    # browser tabs it mourns, not just the battery level.
    if "charger" not in text.lower() or "tabs" not in text.lower():
        raise ValueError("entry must name the charger and the tabs")
    if any(f" {mark}" in text for mark in ".,!?;:"):
        raise ValueError("entry must not have a space before punctuation")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def main() -> None:
    """Write the checked entry, then read it back and re-check it."""
    line = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    check(written)
    if written != line:
        raise ValueError("read-back does not match the entry that was written")

    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
