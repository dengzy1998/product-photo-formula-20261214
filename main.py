#!/usr/bin/env python3
"""Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example.
Every photographic decision is locked as a named slot with a default:
product, framing, background, surface, angle, lighting, lens and style.
Swapping only the product phrase reuses the whole formula unchanged.
Output is deterministic and stays inside the 780-character gate.
"""
import os

SECTIONS = {
    "formula": (
        "FORMULA (swap only [PRODUCT]): Studio e-commerce photo of "
        "[PRODUCT+material+colour+size], centred, 85% 1:1 frame, on "
        "[BACKGROUND: warm-white sweep]/[SURFACE: pale stone], "
        "[ANGLE: eye-level, 15° 3/4], [LIGHTING: softbox upper-left, "
        "fill right, rim behind, soft shadow], [LENS: 85mm f/8, "
        "tack-sharp], [STYLE: premium/true colour, controlled "
        "highlights, no blowout], photorealistic; "
        "no props/hands/text/watermark/duplicates."
    ),
    "example": (
        "EXAMPLE: Studio e-commerce photo of amber glass serum bottle, "
        "30ml, black dropper, centred, 85% 1:1 frame, warm-white "
        "sweep/pale stone, eye-level, 15° 3/4, softbox upper-left, "
        "fill right, rim behind, soft shadow, 85mm f/8, tack-sharp, "
        "premium/true colour, controlled highlights, no blowout, "
        "photorealistic; no props/hands/text/watermark/duplicates."
    ),
}

ORDER = ["formula", "example"]


def entry_text():
    # Formula first, filled example second: the example resolves every
    # slot in the same order, so a seller can paste either line as-is.
    return "\n".join(SECTIONS[name] for name in ORDER) + "\n"


def main():
    text = entry_text()
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
