"""The One-Sentence Office Joke-Off -- make.fun entry.

Writes one original office-life joke in a single sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt
when the variable is not set).

Deterministic: no network, no randomness, no wall clock, no model calls.
The output is byte-for-byte the same on every run.
Validated before writing: one sentence, 1-199 characters, plain ASCII.
v3 (2026-12-10): 194 characters — new premise from v2 (Friday 4:45pm
check-in, not the stand-up / calendar-invite joke): concrete details
(15-minute, 4:45pm Friday, 58 minutes, three new projects), twist in
the final clause ("due Monday").
"""

import os

JOKE = (
    "My manager scheduled a 15-minute check-in at 4:45pm on Friday "
    "to discuss my workload, then spent 58 minutes explaining why I "
    "should work smarter while assigning me three new projects due Monday."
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
    # byte-for-byte one sentence of 194 characters (1-199 required).
    # v3 uses nearly the full budget, like the winning entries do:
    # concrete details (15-minute, 4:45pm Friday, 58 minutes, three
    # new projects) and the punchline as the final clause (due Monday).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
