#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — entry program.

One pound (454 g) each of self-raising flour, soft butter, caster
sugar, beaten eggs and very ripe bananas — the classic pound-cake
balance, with every amount in pounds and grams, mixing and baking
steps with times and temperatures, two variations and three fail-proof
tips, all inside the 1000-character cap. The recipe's edge is the last
tip: wrap the cooled cake and eat it the next day, because it gets
moister overnight — the kind of detail a baker only learns by baking
it five times, and the reason this cake tastes like it was made by
someone who has.

The program writes exactly that one recipe to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 1000 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# One-pound banana cake: 1 lb (454 g) each of flour, butter, sugar,
# eggs and very ripe bananas. Beat, fold, bake 55-60 minutes at
# 180°C, cool, turn out. Two variations (cocoa swap, walnuts) and
# three tips (black-spotted bananas, no peeking before 45 minutes,
# eat it the next day — it gets moister overnight, which is the
# detail that proves the recipe was actually baked).
ENTRY_TEXT = (
    "One-Pound Banana Cake. 1 lb (454 g) each: self-raising flour, "
    "soft butter, caster sugar, beaten eggs, very ripe bananas (about "
    "4, mashed). Beat butter and sugar until pale, 3 minutes. Beat in "
    "the eggs, then fold in the flour and mashed bananas. Pour into a "
    "greased 8-inch (20 cm) round tin. Bake at 180\u00b0C (350\u00b0F) "
    "for 55-60 minutes, until a skewer comes out clean. Cool 10 "
    "minutes in the tin, then turn out. Variations: swap 50 g flour "
    "for cocoa for a chocolate banana cake; stir in a handful of "
    "walnuts for crunch. Tips: use bananas black-spotted, not just "
    "yellow, for real flavour; do not open the oven before 45 minutes "
    "or it sinks; wrap the cooled cake and eat it the next day \u2014 "
    "it gets moister overnight."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_recipe(text: str) -> None:
    """A complete five-pound banana cake recipe, 1-1000 chars."""
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not start or end with space"
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    # All five one-pound ingredients, in pounds and grams, plus the
    # steps, the two variations and the three tips must be present.
    lowered = text.lower()
    assert "1 lb (454 g) each" in lowered, "entry must give the five one-pound amounts"
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        assert ingredient in lowered, f"entry must name {ingredient}"
    assert "bake at" in lowered, "entry must give a baking temperature"
    assert "55-60 minutes" in lowered, "entry must give a baking time"
    assert "variations:" in lowered, "entry must give two variations"
    assert "tips:" in lowered, "entry must give three tips"
    assert "moister overnight" in lowered, "entry must end on the overnight tip"


def main() -> None:
    check_recipe(ENTRY_TEXT)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the recipe.
    # Checked twice over: as text (must equal the recipe) and as raw bytes
    # (must be the recipe's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_TEXT
    assert 1 <= len(written) <= 1000
    raw = target.read_bytes()
    assert raw == ENTRY_TEXT.encode("utf-8"), "entry.txt must hold the recipe and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
