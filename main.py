#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "My Wi-Fi has full bars, zero follow-through, and one favourite "
    "corner by the fridge — the most confident liar I pay every month."
)


def main() -> None:
    # Gate: 1-180 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
