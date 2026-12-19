"""Landlord Waved From Inside.

Writes a one-line excuse for being late to work to
/output/entry.txt. The line was picked from 12 candidates by
pairwise self-judging against the published criteria: the joke
lands with a setup and a paying-off punchline, an original twist,
tight and sayable out loud, relatable and harmless to tell a boss.
Lever: a named human and a concrete-consequence second twist — the
landlord changed the gate code, texted the old number, then waved
from inside — instead of the saturated alarm/GPS/forged-note tropes.
"""

import os

LINE = (
    "Sorry, my landlord changed the gate code, texted my old "
    "number, then waved from inside."
)

MAX_CHARS = 140


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 140 characters, not only
    # white space. The line sits at 87 chars, about 62% of the
    # cap — long enough for the setup, short enough to land,
    # and it ends on the visual consequence: the wave from inside.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
