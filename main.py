"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (142 characters) to /output/entry.txt.
Python 3.13 stdlib only, deterministic, no network.

Chosen line, from 6 drafted candidates: it combines the two
most recognisable Wi-Fi betrayals -- full bars that lie, and a
router that only works in one corner -- then lands the twist
that the flat's hotspot is the size of a doormat.
"""

from pathlib import Path

LINE = (
    "My Wi-Fi lies with full bars, then dies in every room except "
    "one corner, so I pay rent for a flat and live in a hotspot "
    "the size of a doormat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
