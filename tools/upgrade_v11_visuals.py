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

ROOT = Path("/home/antigravity/gece-yarisi-istasyonundan")
GAME = ROOT / "game"
BG_DIR = GAME / "images" / "bg"
FX_DIR = GAME / "images" / "fx"
UI_DIR = GAME / "images" / "ui"
PROP_DIR = GAME / "images" / "props"
F_MONO = str(GAME / "fonts" / "LabelMono.ttf")


def enhance_background_clarity(img: Image.Image) -> Image.Image:
    """
    Multi-pass edge-preserving anime background restoration:
    - Separates YCbCr so sharpening only touches luminance (no rainbow color halos)
    - Pass 1: Wide-radius local clarity (micro-contrast lift on architecture & lighting)
    - Pass 2: Crisp fine-detail unsharp mask on linework
    - Pass 3: Subtle contrast & color depth polish
    """
    ycbcr = img.convert("YCbCr")
    y, cb, cr = ycbcr.split()

    # Pass 1: Local clarity (wide radius, gentle amount)
    y_clarity = y.filter(ImageFilter.UnsharpMask(radius=6.0, percent=38, threshold=4))
    # Pass 2: Medium structural edge crispness
    y_struct = y_clarity.filter(ImageFilter.UnsharpMask(radius=1.8, percent=115, threshold=2))
    # Pass 3: Fine ink/line definition
    y_fine = y_struct.filter(ImageFilter.UnsharpMask(radius=0.8, percent=75, threshold=2))

    # Blend 85% sharpened luminance + 15% original to avoid over-cooked artifacts
    y_out = Image.blend(y, y_fine, 0.85)

    out = Image.merge("YCbCr", (y_out, cb, cr)).convert("RGB")
    out = ImageEnhance.Contrast(out).enhance(1.06)
    out = ImageEnhance.Color(out).enhance(1.04)
    return out


def upgrade_all_backgrounds():
    bg_files = sorted(BG_DIR.glob("bg_*.webp"))
    for p in bg_files:
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.LANCZOS)
        enhanced = enhance_background_clarity(im)
        enhanced.save(p, "WEBP", quality=95, method=6)
    print(f"Enhanced clarity & sharpness on {len(bg_files)} HD 1920x1080 backgrounds.")


def build_v11_fx_and_dials():
    # 1. Wind streak particle (sleek tapered translucent silver-cyan wind ribbon)
    wind = Image.new("RGBA", (180, 18), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wind)
    for x in range(180):
        t = x / 179.0
        # Smooth bell curve alpha along length
        a = int(110 * (4 * t * (1.0 - t)))
        wd.line((x, 7, x, 10), fill=(205, 228, 240, a))
    wind = wind.filter(ImageFilter.GaussianBlur(radius=1.4))
    wind.save(UI_DIR / "particle_wind.png", optimize=True)

    # 2. Flashback memory vignette frame (warm sepia/silver edge frame + subtle cinematic bars)
    fb = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fb)
    # Soft warm-amber memory tint wash across frame
    fd.rectangle((0, 0, 1920, 1080), fill=(168, 138, 96, 36))
    # Subtle cinematic top & bottom memory letterbox tint
    for y in range(96):
        a = int(165 * (1.0 - y / 96.0) ** 1.4)
        fd.line((0, y, 1920, y), fill=(12, 8, 18, a))
        fd.line((0, 1079 - y, 1920, 1079 - y), fill=(12, 8, 18, a))
    # Subtle side vignette
    for x in range(140):
        a = int(125 * (1.0 - x / 140.0) ** 1.6)
        fd.line((x, 0, x, 1080), fill=(14, 10, 20, a))
        fd.line((1919 - x, 0, 1919 - x, 1080), fill=(14, 10, 20, a))
    # Fine horizontal memory scanlines
    for y in range(0, 1080, 6):
        fd.line((0, y, 1920, y), fill=(255, 232, 196, 10))
    fb.save(FX_DIR / "fx_flashback_frame.png", optimize=True)

    # 3. Extra clock dials for 00:16 and 00:19 live cutscenes
    dial_base = Image.open(PROP_DIR / "prop_clock_dial.png").convert("RGBA")
    dw, dh = dial_base.size
    bg_sample = dial_base.getpixel((dw // 2, int(dh * 0.68)))
    f_dial = ImageFont.truetype(F_MONO, 24)

    for label, fname, col in [
        ("00:16", "prop_clock_dial_0016.png", (166, 203, 224, 255)),
        ("00:19", "prop_clock_dial_0019.png", (255, 224, 152, 255)),
    ]:
        d_im = dial_base.copy()
        dd = ImageDraw.Draw(d_im)
        dd.rectangle((int(dw * 0.36), int(dh * 0.62), int(dw * 0.64), int(dh * 0.72)), fill=bg_sample)
        tw = dd.textlength(label, font=f_dial)
        dd.text(((dw - tw) / 2, int(dh * 0.635)), label, font=f_dial, fill=col)
        d_im.save(PROP_DIR / fname, optimize=True)

    print("Generated particle_wind.png, fx_flashback_frame.png, prop_clock_dial_0016.png & prop_clock_dial_0019.png.")


if __name__ == "__main__":
    upgrade_all_backgrounds()
    build_v11_fx_and_dials()
