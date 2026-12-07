#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse to /output/entry.txt.

The line: a lift stalls between floors 3 and 4 at 08:47, and the security
guard inside charges one finished crossword as the toll to get out.
One concrete scene, one time anchor, no traffic, no alarm, no flat tyre.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the lift stopped between floors 3 and 4 "
    "at 08:47, and the guard charged me one crossword to get out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
