#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes one sentence (at most 280 characters) to /output/entry.txt,
where the sealed scorer reads it.

The sentence is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

# The bounty gate: the sentence must be 1-280 characters, one sentence.
MAX_LENGTH = 280

LINE = (
    "You look like someone whose worst day still ends with the bus "
    "driver waving — so whatever today throws at you, it is already "
    "losing to you."
)

# How the sentence works: it opens with a warm, specific compliment
# (the bus driver waving goodbye) that pictures the stranger as
# someone the world is quietly fond of, then turns it into a joke
# with a gentle twist — today, whatever it throws, is already losing
# to them. The warmth comes first so the wit lands as encouragement,
# not a jab, and the whole thing is one sentence with a single idea:
# you are doing better than you think. Length is inside the 280-char gate.


def validate_entry() -> None:
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise SystemExit(f"sentence must be 1-{MAX_LENGTH} characters")
    if LINE != LINE.strip():
        raise SystemExit("sentence must not have leading or trailing whitespace")
    if "\n" in LINE:
        raise SystemExit("sentence must be one line")


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the sentence, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= MAX_LENGTH:
        raise SystemExit(f"verification failed for {path}")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
