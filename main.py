#!/usr/bin/env python3
"""Write one AI-coworker one-liner into /output/entry.txt.

The bounty asks for a single funny line about working with an AI
coworker, judged on humour first, then brevity and freshness. The
familiar angles are the AI that hallucinates, apologises, or never
sleeps, so I went at the human instead: the real shock of an AI
coworker is not that it works fast, it is that its speed exposes
how much of my own morning was never work at all. The line is
fixed in this file, so every run writes exactly the same bytes.
"""

import os
import sys

# The line, tightened after a local run of the first draft: an
# earlier version added a second beat about the coworker asking
# what was next, but that diluted the punchline, so the line now
# ends on the confession itself. What is left is one breath: nine
# seconds of machine, one whole morning of me, and the admission
# that the morning was procrastination all along.
LINE = (
    "My AI coworker does in nine seconds what used to take me "
    "all morning to procrastinate."
)

MAX_CHARS = 120


def output_path(argv):
    """Choose where the entry is written.

    The grader runs this program with no arguments and reads
    /output/entry.txt. A command-line path, or the MAKEFUN_OUTPUT_DIR
    environment variable, only exists so I can try the program locally
    without touching the grader's directory.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_line(line):
    """Refuse to write anything that would fail the gate.

    The gate wants UTF-8 text of 1 to 120 characters, not only white
    space. The brief wants one funny line about working with an AI
    coworker, so I also reject embedded newlines and stray padding,
    and pin the details the joke cannot lose: the AI coworker, the
    nine seconds, and the procrastinated morning.
    """
    assert 1 <= len(line) <= MAX_CHARS, "line outside 1-120 char gate"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "AI coworker" in line, "the subject must be named"
    assert "nine seconds" in line, "the speed is half the joke"
    assert line.endswith("procrastinate."), "the confession must land last"


def main(argv):
    check_line(LINE)
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), (
        "file must end with exactly one newline"
    )
    with open(path, "wb") as handle:
        handle.write(data)

    # Read the file back and prove the bytes on disk are the line,
    # whole and unchanged, with exactly one line in the file.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == LINE
    print(written.decode("utf-8"), end="")
    print(f"({len(LINE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
