"""Santa explains himself, in one line.

The excuse has to do three things fast: sound like Santa, admit the
gift is wrong, and land the laugh before the line ends. The misread
wish list does the admitting, the hour does the excusing, and Blitzen
reading over his shoulder takes the blame Santa would never take
himself.
"""

import os
from pathlib import Path

EXCUSE = (
    "Ho ho ho — in my defense, 'pony' and 'phonograph' look identical "
    "at 3 a.m. after nine hundred million wish lists, and Blitzen "
    "wouldn't stop asking if we were there yet."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, gate is 1-200")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
