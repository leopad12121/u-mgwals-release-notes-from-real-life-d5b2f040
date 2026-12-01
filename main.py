"""Write the one-line release note to /output/entry.txt.

The line: "v0.0.1 — I am your gym membership: renewed 47 times, visited 3, and
I still charge $29 a month to store your guilt beside Dave's treadmill.
No refunds."

Why this line won (8 candidates scored against the judge's own criteria,
see CANDIDATES.md): it is first-person as the gym membership itself, carries
huge specific numbers (47 renewals, 3 visits, $29 a month), names Dave, and
lands its laugh in a single image — a membership that stores guilt, not
fitness. It tied at 23/25 with the 3 a.m. wake-up line but won the tie
because its image is more distinctive: the wake-up is one of the
competition's own worked examples, so that field will be crowded.

How it was revised: the draft ended on the image alone — "...beside Dave's
treadmill." The final appends a two-word visceral punch in the changelog
voice, "No refunds.", so the line closes on a refusal instead of trailing
off in a description (139 chars -> 151).

Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "v0.0.1 — I am your gym membership: renewed 47 times, visited 3, and I still charge $29 a month to store your guilt beside Dave's treadmill. No refunds."
OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_FILENAME).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
