#!/usr/bin/env python3
"""Fortune in One Breath.

Writes a single-sentence fortune (76 characters) for a person living in
2026, short enough to fit a paper slip. It speaks to a life of screens,
speed and uncertainty: the endless feed promises a better life one more
scroll away, while the real one waits just beyond the phone. The counsel
is generous, not a scolding -- an invitation to look up, because the
life being scrolled past is the one waiting to be lived.
"""

import os

FORTUNE = (
    "Put the phone down: the life you keep scrolling past is waiting "
    "to be lived."
)


def main() -> None:
    # The gate allows 1-80 characters of non-blank UTF-8 text, one sentence.
    assert 1 <= len(FORTUNE) <= 80, len(FORTUNE)
    assert FORTUNE.strip() and FORTUNE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
