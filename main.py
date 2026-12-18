"""Entry for make.fun bounty: The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe (at most 180 characters)
with exact grams of coffee and water, to entry.txt in the output directory.
"""

import os
from pathlib import Path

RATIO = "Cold brew concentrate: 100 g coarse coffee + 800 g cool water, "
STEEP = "stir 30 seconds, cover 14 hours, filter twice; "
SERVE = "serve 1 part concentrate to 2 parts water or milk over ice."

PARTS = (RATIO, STEEP, SERVE)


def build_entry_text() -> str:
    """Assemble the cold brew formula from ratio, steep and serve steps."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
