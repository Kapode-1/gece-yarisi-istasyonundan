#!/usr/bin/env python3
"""
Reusable character portrait normalizer for Gece Yarısı İstasyonundan (v1.3.0).
- Crops excessive top transparent padding (was 220-275px)
- Cleans any stray white fringe pixels at the bottom edge (e.g., eylul_hurt.png)
- Scales each character to consistent eye-line height inside an 880x940 RGBA canvas
  so head top sits at y=14..44px and 71-76% of the torso is visible above both PC & Mobile dialogue boxes.
- Applies a uniform, smooth 4% bottom edge alpha fade across every sprite.
"""

from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CHAR_DIR = ROOT / "game" / "images" / "characters"

CANVAS_W = 880
CANVAS_H = 940

# Natural subtle height profile (top y offset in 940px canvas -> visible height = CANVAS_H - top_y)
TOP_OFFSET_BY_CHAR = {
    "deniz": 16,
    "kemal": 14,
    "arda": 20,
    "rasim": 18,
    "eylul": 42,
    "nevin": 38,
}


def clean_bottom_white_fringe(im: Image.Image) -> Image.Image:
    """Remove stray bright white/near-white opaque fringe pixels along bottom 16px (e.g. cutout residue)."""
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(max(0, h - 18), h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 0 and r > 225 and g > 225 and b > 225:
                px[x, y] = (r, g, b, 0)
    return im


def apply_bottom_alpha_fade(im: Image.Image, frac: float = 0.04) -> Image.Image:
    """Apply a clean, uniform bottom alpha fade (default 4% of canvas height = ~38px)."""
    im = im.convert("RGBA")
    w, h = im.size
    fade_h = max(12, int(round(h * frac)))
    px = im.load()
    for i in range(fade_h):
        y = h - 1 - i
        # Smooth cubic ease from 0 at very bottom to 1 at top of fade band
        t = i / float(fade_h)
        mult = t * t * (3.0 - 2.0 * t)
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 0:
                px[x, y] = (r, g, b, int(round(a * mult)))
    return im


def normalize_sprite(path: Path) -> tuple[tuple[int, int], tuple[int, int, int, int]]:
    stem = path.stem.lower()
    base_char = stem.split("_")[0]
    top_y = TOP_OFFSET_BY_CHAR.get(base_char, 20)
    target_vis_h = CANVAS_H - top_y

    im = Image.open(path).convert("RGBA")
    im = clean_bottom_white_fringe(im)
    bbox = im.getbbox()
    if not bbox:
        return im.size, (0, 0, 0, 0)

    crop = im.crop(bbox)
    cw, ch = crop.size
    scale = target_vis_h / float(ch)
    new_w = int(round(cw * scale))
    new_h = target_vis_h

    # Prevent horizontal overflow on wide shoulders/coats (e.g., Rasim's cloak)
    if new_w > CANVAS_W - 12:
        scale = (CANVAS_W - 12) / float(cw)
        new_w = CANVAS_W - 12
        new_h = int(round(ch * scale))
        top_y = CANVAS_H - new_h

    resized = crop.resize((new_w, new_h), Image.LANCZOS)
    out = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    paste_x = (CANVAS_W - new_w) // 2
    out.alpha_composite(resized, (paste_x, top_y))
    out = apply_bottom_alpha_fade(out, frac=0.04)
    out.save(path, "PNG", optimize=True)
    return out.size, out.getbbox()


def main():
    files = sorted(CHAR_DIR.glob("*.png"))
    for p in files:
        sz, bb = normalize_sprite(p)
        print(f"{p.name:24s} -> size={sz[0]}x{sz[1]} bbox={bb} top_pad={bb[1]} vis_h={bb[3]-bb[1]}")


if __name__ == "__main__":
    main()
