"""The One-Sentence Office Joke-Off -- make.fun entry.

Writes one original office-life joke in a single sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt
when the variable is not set).

Deterministic: no network, no randomness, no wall clock, no model calls.
The output is byte-for-byte the same on every run.
"""

import os

JOKE = (
    "Our manager calls every meeting 'a quick sync' because 'a slow, "
    "pointless gathering' would not fit on the calendar invite."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline, so entry.txt is
    # byte-for-byte one sentence of 122 characters (1-199 required).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
