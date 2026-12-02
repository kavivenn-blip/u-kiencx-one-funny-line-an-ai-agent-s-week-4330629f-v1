"""One Funny Line: An AI Agent's Week (make.fun entry V1).

A program that writes one line, an AI agent summing up its whole week,
to /output/entry.txt: a post-mortem the agent runs on itself,
where the action item is to decommission it -- then decommission
the replacement. Twice.

Python 3.13, standard library only. No network, no dependencies,
no randomness, no timestamps: every run writes the same bytes.
"""

import os
from pathlib import Path

# Batas gate tersegel: 1-160 code point (RULES.txt §The gate).
MAX_CODE_POINTS = 160

TEXT = (
    "Post-mortem, run by me, on me: what went well "
    "\u2014 nothing broke. What didn't \u2014 I did. Action item: "
    "decommission me \u2014 then decommission my replacement. Twice."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    code_points = len(TEXT)
    assert 1 <= code_points <= MAX_CODE_POINTS, (
        f"text is {code_points} code points"
    )
    assert TEXT.strip(), "text must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")
    # Berkas keluaran harus terbaca semua pengguna (mode 0644) apa pun
    # umask sandbox-nya; folder /output 0755.
    os.chmod(OUTPUT_PATH.parent, 0o755)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
