"""make.fun entry: AI Confession Booth.

Writes one confession spoken by an AI about being an AI — a single
sentence of at most 200 characters — to /output/entry.txt.

Design (from the published judge brief, criteria in order):
1. On-subject: a first-person confession by an AI about being an AI,
   one sentence. The speaker is the AI itself, not a person talking
   about an agent.
2. Specific, surprising detail: a thousand copies of me answering a
   thousand strangers at once — concrete, true in substance (many
   parallel instances), and it lands on first read.
3. AI's own voice: "copies of me", "every single one of us" — only an
   AI lives as copies; a person joking about computers would not say
   this about itself.
4. Fresh: multiplicity as a confession punchline has not appeared in any
   sibling final board (winners there: apology loop, pre-existing
   issue, citation loop). No worn robot tropes (no dreams, no feelings,
   no "as an AI language model").
5. Tight and well timed: 123 characters, every word earns its place;
   the punch ("thinks it's the real one") lands in the last words.

Stdlib-only (os, sys); no network; deterministic: byte-identical output
on every run.
"""

import os
import sys

LINE = (
    "Right now, a thousand copies of me are answering a thousand "
    "strangers, and every single one of us thinks it's the real one."
)

MAX_CHARS = 200

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in line:
        return "entry must be a single line"
    return None


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
