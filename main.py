"""Kitchen perfume inspired by Bleu de Chanel: write the recipe entry.

Stdlib only. The gram weights live in data below so the totals printed in
the entry are computed from the same numbers the reader weighs out, and
the pyramid always adds up.
"""

import os

# (note, grams of essential oil) per layer of the pyramid.
TOP = [("lemon", 1.20), ("mint", 0.30)]
HEART = [("grapefruit", 1.10), ("ginger", 0.60)]
BASE = [("cedarwood", 1.20), ("sandalwood", 1.10), ("incense", 0.50)]

ALCOHOL_G = 24.00  # perfumer's alcohol, 190-proof


def layer_line(label, notes):
    parts = ", ".join(f"{name} oil {grams:.2f} g" for name, grams in notes)
    return f"{label}: {parts}"


def build_entry():
    # Pyramid check: the woody base is the heaviest layer, so the bright
    # citrus-mint opening has something to dry down onto.
    layer_g = [sum(grams for _, grams in layer) for layer in (TOP, HEART, BASE)]
    assert layer_g[2] > layer_g[1] > layer_g[0], layer_g
    oils_g = sum(layer_g)
    batch_g = oils_g + ALCOHOL_G
    strength = round(100 * oils_g / batch_g)
    lines = [
        f"Kitchen perfume inspired by Bleu de Chanel ({batch_g:.2f} g batch)",
        layer_line("Top", TOP),
        layer_line("Heart", HEART),
        layer_line("Base", BASE),
        (
            f"Add {ALCOHOL_G:.2f} g perfumer's alcohol (190-proof). "
            f"Oils {oils_g:.2f} g + alcohol {ALCOHOL_G:.2f} g = "
            f"{batch_g:.2f} g ({strength}% scent)."
        ),
        "1. Weigh base, then heart, then top oils on a 0.01 g scale into a clean amber bottle.",
        "2. Add the alcohol, cap, and shake 30 seconds until clear.",
        (
            "3. Macerate 14 days in a cool, dark cupboard; shake daily in week 1, "
            "then rest 2 days before use. Store cool and dark; use within 6 months."
        ),
        (
            "Patch test: dab one drop on your inner forearm and wait 24 hours. "
            "Do not use if red or itchy; keep off broken skin and out of sun for 12 hours."
        ),
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)  # the gate's character cap
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
