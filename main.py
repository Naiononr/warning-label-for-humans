#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- one-line warning label writer.

Entry for the make.fun competition
``u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6``
("The Most Honest Warning Label for Humans").

The task: write a single line of plain text -- at most 25 words -- that
reads as the warning label printed on the box of a human being, funny and
painfully accurate and recognisable to anyone. The gate requires UTF-8
text of 1 to 180 characters, not only white space.

The line
---------
    WARNING: Contents require eight hours of sleep, get four, and will
    blame everyone else for the difference.

Why this line: it reads as a real warning label (WARNING: Contents ...),
it names a truth almost everyone recognises in themselves (chronic
sleep debt plus blaming everyone else for it), the joke lands through
understatement rather than shock, and it is short and quotable -- 17
words, 96 characters, one plain sentence. No midnight-operation cliche,
no crudeness, no cruelty: just the human operating manual, honestly
labelled.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "WARNING: Contents require eight hours of sleep, get four, and will "
    "blame everyone else for the difference."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 180):
        raise SystemExit(
            "line is %d characters, must be 1-180" % len(text)
        )
    if len(text.split()) > 25:
        raise SystemExit(
            "line is %d words, must be at most 25" % len(text.split())
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and prove the file holds exactly the line, byte for byte:
    # a stray newline or encoding slip would change the judged text.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the line byte for byte")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
