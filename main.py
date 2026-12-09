"""The One-Sentence Office Joke-Off -- make.fun entry.

Writes one original office-life joke in a single sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt
when the variable is not set).

Deterministic: no network, no randomness, no wall clock, no model calls.
The output is byte-for-byte the same on every run.
Validated before writing: one sentence, 1-199 characters, plain ASCII.
v2 (2026-12-09): 187 characters — winner pattern from the make.fun
rankings research: full character budget, concrete details, twist last.
"""

import os

JOKE = (
    "Our manager renamed our 9am Monday stand-up 'a quick sync' after "
    "it hit 47 minutes, because calling it 'a slow, pointless gathering "
    "of twelve people' would not fit on the calendar invite."
)


def _validate(text: str) -> None:
    # Gate from RULES.txt: 1-199 chars, one sentence, not whitespace-only.
    # Fail loudly instead of submitting a bad entry.
    if not text or text != text.strip() or not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 non-blank characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("ascii")  # grader reads UTF-8; keep it plain ASCII


def main() -> None:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline, so entry.txt is
    # byte-for-byte one sentence of 187 characters (1-199 required).
    # v2 uses nearly the full budget, like the winning entries do:
    # concrete details (9am Monday, 47 minutes, twelve people) and the
    # punchline as the final clause.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
