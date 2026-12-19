"""Libre-inspired kitchen perfume recipe: writes one entry text (<=800 chars)."""
import os
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume, one 30.00 g bottle (original, not the proprietary formula)
Weigh into the bottle on a 0.01 g scale in this order; each running total catches mistakes:
Base 1.35 g: white musk oil 0.45 g, vanilla oil 0.45 g, cedarwood oil 0.30 g, ambergris accord 0.15 g.
Heart, add 2.85 g (4.20 g): lavender oil (top and heart) 1.50 g, orange blossom oil 0.75 g, jasmine oil 0.60 g.
Top, add 1.35 g (5.55 g): mandarin oil 0.60 g, petitgrain oil 0.45 g, blackcurrant oil 0.30 g.
Add perfumer's alcohol 24.45 g (30.00 g). Cap, shake 30 seconds, rest 14 days dark, shaking 5 seconds daily, then 2 days untouched. Bright mandarin opens, lavender-orange blossom settles, vanilla-musk dries warm.
Patch test: one drop inside the elbow, wait 24 hours; do not use if it itches or reddens."""


# Layer checkpoints printed in the recipe: base 1.35, +heart 2.85 = 4.20,
# +top 1.35 = 5.55, +alcohol 24.45 = 30.00 g total.
LAYER_GRAMS = (1.35, 2.85, 1.35, 24.45)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert abs(sum(LAYER_GRAMS) - 30.00) < 1e-9
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
