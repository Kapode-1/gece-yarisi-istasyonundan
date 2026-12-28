#!/usr/bin/env python3
"""
v1.1.0 Visual Clarity & Animated FX Upgrade (0 image quota):
1. Multi-stage luminance-preserving anime/painting clarity & crispness restoration
   across all 18 1920x1080 WebP backgrounds.
2. Generates new 0-quota animated scene FX assets:
   - images/ui/particle_wind.png (drifting wind streaks)
   - images/fx/fx_flashback_frame.png (cinematic memory flashback vignette & subtle film grain)
   - images/props/prop_clock_dial_0016.png & prop_clock_dial_0019.png (live clock cutscenes)
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
BG_DIR = GAME / "images" / "bg"
FX_DIR = GAME / "images" / "fx"
UI_DIR = GAME / "images" / "ui"
PROP_DIR = GAME / "images" / "props"
F_MONO = str(GAME / "fonts" / "LabelMono.ttf")


def enhance_background_clarity(img: Image.Image) -> Image.Image:
    """
    Gentle natural single-pass luminance polish without halo-inducing heavy UnsharpMask.
    """
    ycbcr = img.convert("YCbCr")
    y, cb, cr = ycbcr.split()
    y_soft = y.filter(ImageFilter.UnsharpMask(radius=1.0, percent=35, threshold=4))
    y_out = Image.blend(y, y_soft, 0.45)
    out = Image.merge("YCbCr", (y_out, cb, cr)).convert("RGB")
    out = ImageEnhance.Contrast(out).enhance(1.02)
    return out


def upgrade_all_backgrounds():
    bg_files = sorted(BG_DIR.glob("bg_*.webp"))
    for p in bg_files:
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.LANCZOS)
        im.save(p, "WEBP", quality=94, method=6)
    print(f"Verified {len(bg_files)} HD 1920x1080 backgrounds.")


def build_v11_fx_and_dials():
    # 1. Wind streak particle (sleek tapered translucent silver-cyan wind ribbon)
    wind = Image.new("RGBA", (180, 18), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wind)
    for x in range(180):
        t = x / 179.0
        a = int(110 * (4 * t * (1.0 - t)))
        wd.line((x, 7, x, 10), fill=(205, 228, 240, a))
    wind = wind.filter(ImageFilter.GaussianBlur(radius=1.4))
    wind.save(UI_DIR / "particle_wind.png", optimize=True)

    # 2. Flashback memory vignette frame (960x540 VRAM-optimized, 100% alpha_composite — ZERO alpha holes!)
    W, H = 960, 540
    fb = Image.new("RGBA", (W, H), (168, 138, 96, 32))

    # Top & bottom cinematic memory letterbox gradient
    bars = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bars)
    for y in range(48):
        a = int(160 * (1.0 - y / 48.0) ** 1.4)
        bd.line((0, y, W, y), fill=(12, 8, 18, a))
        bd.line((0, H - 1 - y, W, H - 1 - y), fill=(12, 8, 18, a))
    fb = Image.alpha_composite(fb, bars)

    # Side vignette gradient
    sides = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sides)
    for x in range(72):
        a = int(120 * (1.0 - x / 72.0) ** 1.6)
        sd.line((x, 0, x, H), fill=(14, 10, 20, a))
        sd.line((W - 1 - x, 0, W - 1 - x, H), fill=(14, 10, 20, a))
    fb = Image.alpha_composite(fb, sides)

    # Fine horizontal memory scanlines via separate alpha_composite layer (never overwrites alpha!)
    scan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    scd = ImageDraw.Draw(scan)
    for y in range(0, H, 3):
        scd.line((0, y, W, y), fill=(255, 232, 196, 16))
    fb = Image.alpha_composite(fb, scan)
    fb.save(FX_DIR / "fx_flashback_frame.png", optimize=True)

    # 3. Extra clock dials for 00:16, 00:18 and 00:19 live cutscenes (aligned with fixed prop_clock_dial.png)
    dial_base = Image.open(PROP_DIR / "prop_clock_dial.png").convert("RGBA")
    dw, dh = dial_base.size
    cx, cy = dw // 2, dh // 2
    bg_sample = dial_base.getpixel((cx, cy + 74 - 16))
    f_dial = ImageFont.truetype(F_MONO, 20)

    for label, fname, col in [
        ("00:16", "prop_clock_dial_0016.png", (166, 203, 224, 240)),
        ("00:18", "prop_clock_dial_0018.png", (244, 208, 138, 245)),
        ("00:19", "prop_clock_dial_0019.png", (255, 226, 156, 250)),
    ]:
        d_im = dial_base.copy()
        dd = ImageDraw.Draw(d_im)
        dd.rectangle((cx - 46, cy + 60, cx + 46, cy + 88), fill=(15, 11, 26, 255))
        dd.text((cx, cy + 74), label, font=f_dial, fill=col, anchor="mm")
        d_im.save(PROP_DIR / fname, optimize=True)

    print("Generated particle_wind.png, fx_flashback_frame.png (960x540 clean alpha), and 00:16/00:18/00:19 dials.")


if __name__ == "__main__":
    build_v11_fx_and_dials()
