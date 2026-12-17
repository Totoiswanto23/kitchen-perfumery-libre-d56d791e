"""Write an original Libre-inspired DIY perfume recipe to entry.txt.

Gate: UTF-8 text, 1-800 characters. The recipe gives every
ingredient in grams for one small bottle, grouped by top, heart
and base notes, with simple mixing, maceration and patch-test
steps a beginner can follow at a kitchen table.
"""

import os
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume (one small 30ml bottle, 25g batch)
Original inspired-by blend, not the proprietary formula. Use a 0.1g scale and fragrance oils/accords.
Top: lavender 0.3g, mandarin 0.4g, blackcurrant 0.2g, petitgrain 0.2g.
Heart: lavender 0.5g, orange blossom 0.8g, jasmine 0.4g.
Base: musk 0.4g, vanilla 0.4g, cedar 0.2g, ambergris accord 0.2g.
Carrier: perfumer's alcohol 21.0g.
1) Tare a small glass on the scale; add base, then heart, then top, checking the running total after each. Swirl 30 seconds.
2) Add the alcohol, swirl until clear, funnel into the bottle and cap it.
3) Macerate 14 days in a dark cupboard, shaking gently once daily in week 1.
Safety: patch-test one dab inside the elbow, wait 24 hours, and do not use if it itches or reddens."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
