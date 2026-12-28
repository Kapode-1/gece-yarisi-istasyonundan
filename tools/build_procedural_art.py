#!/usr/bin/env python3
"""
Zero-Quota Procedural Art & Atmospheric VFX Generator for
Gece Yarısı İstasyonundan (Ren'Py 8.3+ PC & Mobile).

Generates:
  1. Ornate Gothic-Anime 9-slice UI frames, buttons, dividers & vignette (game/images/ui/)
  2. 7 Detailed Code-Rendered Mystery Props & Animated 00:17 Clock parts (game/images/props/)
  3. Procedural Volumetric Lighting & Mist Overlays for Ren'Py ATL (game/images/fx/)
  4. Distinct Scene 08 'Son Bilet' Crossroads composite (game/images/bg/bg_last_train.webp)

Uses pure math + Pillow vector/pixel rendering — ZERO external image-gen API quota!
"""

import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
UI_DIR = GAME / "images" / "ui"
PROPS_DIR = GAME / "images" / "props"
FX_DIR = GAME / "images" / "fx"
BG_DIR = GAME / "images" / "bg"
FONTS_DIR = GAME / "fonts"

for d in (UI_DIR, PROPS_DIR, FX_DIR):
    d.mkdir(parents=True, exist_ok=True)


def font(name, size):
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def add_grain(im: Image.Image, strength=10, seed=42) -> Image.Image:
    rng = random.Random(seed)
    w, h = im.size
    noise = Image.new("L", (w // 2, h // 2))
    px = [128 + rng.randint(-strength, strength) for _ in range((w // 2) * (h // 2))]
    noise.putdata(px)
    noise = noise.resize((w, h), Image.BILINEAR)
    if im.mode == "RGBA":
        r, g, b, a = im.split()
        rgb = Image.merge("RGB", (r, g, b))
        n_rgb = Image.merge("RGB", (noise, noise, noise))
        blended = ImageChops.overlay(rgb, n_rgb)
        out = Image.blend(rgb, blended, 0.28)
        r2, g2, b2 = out.split()
        return Image.merge("RGBA", (r2, g2, b2, a))
    n_rgb = Image.merge("RGB", (noise, noise, noise))
    return Image.blend(im, ImageChops.overlay(im, n_rgb), 0.25)


def draw_diamond(d: ImageDraw.ImageDraw, cx, cy, rx, ry, fill, outline=None, width=1):
    pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    d.polygon(pts, fill=fill, outline=outline)
    if outline and width > 1:
        d.line(pts + [pts[0]], fill=outline, width=width)


def draw_four_star(d: ImageDraw.ImageDraw, cx, cy, r_outer, r_inner, fill):
    pts = []
    for i in range(8):
        ang = i * math.pi / 4.0
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    d.polygon(pts, fill=fill)


def draw_gothic_corner(d: ImageDraw.ImageDraw, x, y, dx, dy, color, accent):
    """Draw delicate gothic pointed-arch filigree ornament in any corner."""
    # Main double L bracket
    d.line([(x, y + dy * 38), (x, y), (x + dx * 38, y)], fill=color, width=2)
    d.line([(x + dx * 7, y + dy * 28), (x + dx * 7, y + dy * 7), (x + dx * 28, y + dy * 7)], fill=accent, width=1)
    # Diagonal gothic cusp
    d.line([(x, y + dy * 18), (x + dx * 18, y)], fill=accent, width=1)
    d.line([(x + dx * 7, y + dy * 24), (x + dx * 24, y + dy * 7)], fill=color, width=1)
    # Corner diamond jewel
    draw_diamond(d, x + dx * 7, y + dy * 7, 4, 4, fill=color)
    draw_diamond(d, x + dx * 38, y, 3, 3, fill=accent)
    draw_diamond(d, x, y + dy * 38, 3, 3, fill=accent)


def make_vertical_gradient(w, h, top_rgba, bot_rgba):
    im = Image.new("RGBA", (w, h))
    px = im.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top_rgba[i] * (1 - t) + bot_rgba[i] * t) for i in range(4))
        for x in range(w):
            px[x, y] = c
    return im


# ============================================================================
# 1. ORNATE GOTHIC-ANIME 9-SLICE UI FRAMES & ORNAMENTS
# ============================================================================
def build_ui_frames():
    gold = (244, 208, 138, 220)
    gold_soft = (244, 208, 138, 105)
    gold_bright = (255, 232, 178, 245)
    cyan_soft = (166, 203, 224, 115)

    # A. 9-slice Dialogue Panel (240x240, borders=52) — refined glass opacity + clean alpha_composite halo
    w, h = 240, 240
    im = make_vertical_gradient(w, h, (18, 12, 32, 214), (10, 6, 19, 232))
    halo_ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo_ov)
    for yy in range(2, 26):
        alpha = int(46 * (1 - (yy - 2) / 24.0))
        hd.line([(8, yy), (w - 9, yy)], fill=(198, 183, 232, alpha))
    im = Image.alpha_composite(im, halo_ov)
    orn = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(orn)
    # Outer & inner borders
    d.rectangle([2, 2, w - 3, h - 3], outline=gold, width=2)
    d.rectangle([9, 9, w - 10, h - 10], outline=gold_soft, width=1)
    # Four gothic corners
    draw_gothic_corner(d, 4, 4, 1, 1, gold, gold_soft)
    draw_gothic_corner(d, w - 5, 4, -1, 1, gold, gold_soft)
    draw_gothic_corner(d, 4, h - 5, 1, -1, gold, gold_soft)
    draw_gothic_corner(d, w - 5, h - 5, -1, -1, gold, gold_soft)
    im = Image.alpha_composite(im, orn)
    im.save(UI_DIR / "panel_dialogue.png", "PNG")

    # B. 9-slice Card / Overlay Panel (240x240, borders=52)
    card = make_vertical_gradient(w, h, (26, 18, 45, 242), (13, 8, 23, 248))
    card_orn = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card_orn)
    cd.rectangle([2, 2, w - 3, h - 3], outline=gold, width=2)
    cd.rectangle([10, 10, w - 11, h - 11], outline=cyan_soft, width=1)
    draw_gothic_corner(cd, 4, 4, 1, 1, gold_bright, cyan_soft)
    draw_gothic_corner(cd, w - 5, 4, -1, 1, gold_bright, cyan_soft)
    draw_gothic_corner(cd, 4, h - 5, 1, -1, gold_bright, cyan_soft)
    draw_gothic_corner(cd, w - 5, h - 5, -1, -1, gold_bright, cyan_soft)
    card = Image.alpha_composite(card, card_orn)
    card.save(UI_DIR / "panel_card.png", "PNG")

    # C. Choice Button Idle & Hover (240x96, 9-slice borders=36) — clean alpha_composite glow
    for fname, top_c, bot_c, brd, glow in [
        ("btn_choice_idle.png", (25, 17, 42, 234), (15, 10, 27, 242), (244, 208, 138, 155), False),
        ("btn_choice_hover.png", (48, 33, 79, 244), (28, 19, 49, 248), (255, 232, 176, 248), True),
    ]:
        bw, bh = 240, 96
        bi = make_vertical_gradient(bw, bh, top_c, bot_c)
        if glow:
            glow_ov = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
            gd = ImageDraw.Draw(glow_ov)
            for yy in range(3, 22):
                a = int(68 * (1 - (yy - 3) / 19.0))
                gd.line([(6, yy), (bw - 7, yy)], fill=(244, 208, 138, a))
            bi = Image.alpha_composite(bi, glow_ov)
        b_orn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(b_orn)
        bd.rectangle([2, 2, bw - 3, bh - 3], outline=brd, width=2)
        bd.rectangle([8, 8, bw - 9, bh - 9], outline=(brd[0], brd[1], brd[2], 90), width=1)
        # Pointed gothic left & right diamond accents
        draw_diamond(bd, 18, bh // 2, 6, 10, fill=brd)
        draw_diamond(bd, bw - 18, bh // 2, 4, 7, fill=(brd[0], brd[1], brd[2], 160))
        bi = Image.alpha_composite(bi, b_orn)
        bi.save(UI_DIR / fname, "PNG")

    # D. Primary Gold Button Idle & Hover (200x72, 9-slice borders=24)
    for fname, top_c, bot_c, brd in [
        ("btn_primary_idle.png", (248, 217, 152, 255), (214, 168, 96, 255), (255, 242, 205, 255)),
        ("btn_primary_hover.png", (255, 235, 186, 255), (235, 192, 120, 255), (255, 250, 230, 255)),
    ]:
        bw, bh = 200, 72
        bi = make_vertical_gradient(bw, bh, top_c, bot_c)
        b_orn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(b_orn)
        bd.rectangle([1, 1, bw - 2, bh - 2], outline=brd, width=2)
        bd.rectangle([6, 6, bw - 7, bh - 7], outline=(90, 62, 24, 120), width=1)
        draw_diamond(bd, 13, bh // 2, 3, 5, fill=(45, 30, 12, 180))
        draw_diamond(bd, bw - 13, bh // 2, 3, 5, fill=(45, 30, 12, 180))
        bi = Image.alpha_composite(bi, b_orn)
        bi.save(UI_DIR / fname, "PNG")

    # E. HUD / Secondary Button Idle, Hover, Selected (160x56, 9-slice borders=18)
    for fname, top_c, bot_c, brd in [
        ("btn_hud_idle.png", (30, 21, 50, 224), (19, 13, 34, 232), (244, 208, 138, 105)),
        ("btn_hud_hover.png", (52, 36, 86, 242), (32, 22, 56, 246), (244, 208, 138, 225)),
        ("btn_hud_selected.png", (62, 42, 102, 246), (38, 26, 66, 248), (244, 208, 138, 248)),
    ]:
        bw, bh = 160, 56
        bi = make_vertical_gradient(bw, bh, top_c, bot_c)
        b_orn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(b_orn)
        bd.rectangle([1, 1, bw - 2, bh - 2], outline=brd, width=1)
        bd.line([(4, 4), (12, 4)], fill=brd, width=1)
        bd.line([(bw - 13, 4), (bw - 5, 4)], fill=brd, width=1)
        bi = Image.alpha_composite(bi, b_orn)
        bi.save(UI_DIR / fname, "PNG")

    # F. Ornate Gothic Horizontal Divider (960x28)
    dw, dh = 960, 28
    div = Image.new("RGBA", (dw, dh), (0, 0, 0, 0))
    dd = ImageDraw.Draw(div)
    cy = dh // 2
    for x in range(20, dw - 20):
        dist = abs(x - dw / 2.0) / (dw / 2.0 - 20)
        alpha = int(200 * (1.0 - dist * dist))
        dd.point((x, cy), fill=(244, 208, 138, alpha))
        dd.point((x, cy + 1), fill=(244, 208, 138, alpha // 2))
    draw_four_star(dd, dw // 2, cy, 11, 4, fill=(244, 208, 138, 235))
    draw_diamond(dd, dw // 2 - 36, cy, 6, 4, fill=(166, 203, 224, 190))
    draw_diamond(dd, dw // 2 + 36, cy, 6, 4, fill=(166, 203, 224, 190))
    draw_diamond(dd, dw // 2 - 72, cy, 3, 2, fill=(244, 208, 138, 150))
    draw_diamond(dd, dw // 2 + 72, cy, 3, 2, fill=(244, 208, 138, 150))
    div.save(UI_DIR / "divider_gothic.png", "PNG")

    # G. Subtle Cinema Vignette (960x540 VRAM-optimized — displayed at zoom=2.0 in Ren'Py)
    vw, vh = 480, 270
    vig = Image.new("RGBA", (vw, vh), (0, 0, 0, 0))
    vpx = vig.load()
    for y in range(vh):
        ny = (y / (vh - 1) - 0.5) * 2.0
        for x in range(vw):
            nx = (x / (vw - 1) - 0.5) * 2.0
            r = math.sqrt(nx * nx * 0.85 + ny * ny * 1.15)
            a = int(max(0.0, min(1.0, (r - 0.62) / 0.68)) ** 1.8 * 140)
            vpx[x, y] = (8, 5, 14, a)
    vig = vig.resize((960, 540), Image.BILINEAR)
    vig.save(UI_DIR / "vignette_gothic.png", "PNG")


# ============================================================================
# 2. 7 CODE-RENDERED GOTHIC MYSTERY PROPS + LIVE ANIMATED 00:17 CLOCK PARTS
# ============================================================================
def build_prop_clock():
    """Ornate gothic brass station clockface + separate animated hands for Ren'Py ATL."""
    S = 520
    cx, cy = S // 2, S // 2
    dial = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(dial)

    # Outer moonlight halo
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([24, 24, S - 24, S - 24], fill=(166, 203, 224, 45))
    halo = halo.filter(ImageFilter.GaussianBlur(18))
    dial = Image.alpha_composite(dial, halo)
    d = ImageDraw.Draw(dial)

    # Layered ornate brass bezel
    d.ellipse([36, 36, S - 36, S - 36], fill=(58, 42, 26, 255), outline=(244, 208, 138, 255), width=5)
    d.ellipse([50, 50, S - 50, S - 50], fill=(20, 15, 31, 255), outline=(185, 142, 78, 240), width=4)
    d.ellipse([64, 64, S - 64, S - 64], fill=(15, 11, 26, 255), outline=(244, 208, 138, 120), width=2)

    # Gothic rose-window inner tracery ring (cleanly inside the Roman numeral track)
    d.ellipse([142, 142, S - 142, S - 142], outline=(244, 208, 138, 55), width=2)
    d.ellipse([90, 90, S - 90, S - 90], outline=(244, 208, 138, 42), width=1)
    # 12 outer hour indices (strictly outside Roman numerals, r=174..194)
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        r0 = 172 if k % 3 == 0 else 177
        x1, y1 = cx + math.cos(ang) * r0, cy + math.sin(ang) * r0
        x2, y2 = cx + math.cos(ang) * 195, cy + math.sin(ang) * 195
        d.line([(x1, y1), (x2, y2)], fill=(244, 208, 138, 215), width=4 if k % 3 == 0 else 2)
    # 60 minute ticks (outer track r=184..195)
    for m in range(60):
        ang = math.radians(m * 6 - 90)
        r0 = 180 if m % 5 == 0 else 186
        r1 = 195
        col = (255, 225, 160, 245) if m == 17 else ((244, 208, 138, 185) if m % 5 == 0 else (166, 203, 224, 105))
        d.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0),
                (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)], fill=col, width=4 if m == 17 else 2)

    # Highlight 17th minute glow!
    ang17 = math.radians(17 * 6 - 90)
    gx, gy = cx + math.cos(ang17) * 188, cy + math.sin(ang17) * 188
    d.ellipse([gx - 7, gy - 7, gx + 7, gy + 7], fill=(244, 208, 138, 235))

    # Roman numerals centered cleanly at r=146 (completely clear of inner ring r=118 and outer ticks r=172)
    romans = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    f_rom = font("DisplaySerif-Bold.ttf", 25)
    for k, rom in enumerate(romans):
        ang = math.radians(k * 30 - 90)
        tx = cx + math.cos(ang) * 146
        ty = cy + math.sin(ang) * 146
        d.text((tx, ty), rom, fill=(242, 232, 208, 242), font=f_rom, anchor="mm")

    # Subtle dial inscription (placed cleanly inside inner ring, clear of hands)
    d.text((cx, cy + 48), "GAR SAATİ", fill=(244, 208, 138, 165), font=font("LabelMono.ttf", 13), anchor="mm")
    d.text((cx, cy + 74), "00:17", fill=(166, 203, 224, 235), font=font("LabelMono.ttf", 20), anchor="mm")

    # Center brass rosette
    draw_four_star(d, cx, cy, 24, 10, fill=(244, 208, 138, 70))
    dial = add_grain(dial, strength=7, seed=17)
    dial.save(PROPS_DIR / "prop_clock_dial.png", "PNG")

    # Hour hand (pointing cleanly to 12:08.5° -> baked upright so ATL rotates easily)
    hh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hh, "RGBA")
    pts_h = [(cx, cy - 110), (cx + 9, cy - 26), (cx + 6, cy + 26), (cx - 6, cy + 26), (cx - 9, cy - 26)]
    hd.polygon(pts_h, fill=(244, 208, 138, 255), outline=(92, 62, 24, 255))
    hd.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(244, 208, 138, 255), outline=(60, 40, 18, 255), width=2)
    hh.save(PROPS_DIR / "prop_clock_hour.png", "PNG")

    # Minute hand (pointed gothic lance — rotated to 102° by Ren'Py ATL so it trembles at 00:17!)
    mh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    md = ImageDraw.Draw(mh, "RGBA")
    pts_m = [(cx, cy - 168), (cx + 6, cy - 36), (cx + 4, cy + 34), (cx - 4, cy + 34), (cx - 6, cy - 36)]
    md.polygon(pts_m, fill=(255, 234, 184, 255), outline=(105, 72, 28, 255))
    draw_diamond(md, cx, cy - 124, 8, 16, fill=(166, 203, 224, 235), outline=(244, 208, 138, 255))
    md.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 238, 198, 255), outline=(72, 48, 20, 255), width=2)
    mh.save(PROPS_DIR / "prop_clock_minute.png", "PNG")

    # Also save a static composite preview of 00:17 for the Bilet & Notlar notebook card
    comp = dial.copy()
    comp.alpha_composite(hh.rotate(-8.5, resample=Image.BICUBIC))
    comp.alpha_composite(mh.rotate(-102.0, resample=Image.BICUBIC))
    comp.save(PROPS_DIR / "prop_clock_0017.png", "PNG")


def build_prop_old_ticket():
    """Aged cream-sepia vintage paper train ticket with notches, crease, rain stain & PERON 02."""
    W, H = 820, 400
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    card = make_vertical_gradient(W - 40, H - 40, (235, 222, 196, 255), (210, 190, 156, 255))
    cw, ch = card.size

    # Subtle water/rain ring stain
    stain = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stain, "RGBA")
    sd.ellipse([480, 175, 740, 355], fill=(138, 114, 86, 42))
    sd.ellipse([515, 200, 710, 330], fill=(170, 146, 114, 22))
    stain = stain.filter(ImageFilter.GaussianBlur(14))
    card = Image.alpha_composite(card, stain)
    cd = ImageDraw.Draw(card, "RGBA")

    # Ornate dark sepia & muted crimson ticket borders
    ink = (42, 30, 26, 245)
    crimson = (148, 42, 54, 240)
    sepia = (108, 84, 58, 205)
    cd.rectangle([16, 16, cw - 17, ch - 17], outline=ink, width=3)
    cd.rectangle([24, 24, cw - 25, ch - 25], outline=crimson, width=2)
    for yy in range(28, ch - 28, 14):
        cd.line([(540, yy), (540, yy + 7)], fill=sepia, width=2)

    # Typography
    cd.text((46, 40), "ŞEHİRLERARASI GECE HATTI · TEK YÖN", fill=sepia, font=font("LabelMono.ttf", 17))
    cd.text((46, 70), "GECE YARISI SEFERİ", fill=ink, font=font("DisplaySerif-Bold.ttf", 40))
    cd.line([(46, 126), (512, 126)], fill=sepia, width=2)

    cd.text((46, 142), "TARİH", fill=sepia, font=font("LabelMono.ttf", 15))
    cd.text((46, 164), "YEDİ YIL ÖNCE", fill=ink, font=font("DisplaySerif-Bold.ttf", 28))

    cd.text((314, 142), "KALKIŞ SAATİ", fill=sepia, font=font("LabelMono.ttf", 15))
    cd.text((314, 160), "00:17", fill=crimson, font=font("DisplaySerif-Bold.ttf", 44))

    # Warm rose-tinted parchment box for contradiction: PERON 02 (opaque alpha=255)
    cd.rectangle([46, 232, 348, 310], fill=(224, 198, 176, 255), outline=crimson, width=3)
    cd.text((64, 242), "BASILI PERON BİLGİSİ", fill=sepia, font=font("LabelMono.ttf", 13))
    cd.text((64, 262), "PERON 02", fill=crimson, font=font("DisplaySerif-Bold.ttf", 35))

    cd.text((370, 246), "SERİ NO", fill=sepia, font=font("LabelMono.ttf", 14))
    cd.text((370, 268), "0017-K2", fill=ink, font=font("LabelMono.ttf", 24))

    # Right stub
    cd.text((568, 50), "KONTROL", fill=sepia, font=font("LabelMono.ttf", 16))
    cd.text((568, 76), "KUPONU", fill=sepia, font=font("LabelMono.ttf", 16))
    cd.text((568, 126), "00:17", fill=ink, font=font("DisplaySerif-Bold.ttf", 42))
    cd.text((568, 184), "PERON 02", fill=crimson, font=font("LabelMono.ttf", 24))
    cd.ellipse([578, 224, 718, 326], outline=(118, 48, 68, 255), width=3)
    cd.text((648, 262), "GİŞE 01", fill=(118, 48, 68, 255), font=font("LabelMono.ttf", 16), anchor="mm")
    cd.text((648, 286), "ONAYLI", fill=(118, 48, 68, 255), font=font("LabelMono.ttf", 14), anchor="mm")

    # Gentle horizontal paper fold crease (opaque subtle shade & highlight)
    cd.line([(0, 214), (cw, 214)], fill=(184, 166, 136, 255), width=2)
    cd.line([(0, 216), (cw, 216)], fill=(238, 226, 202, 255), width=2)

    # Side circular punch notches
    mask = Image.new("L", (cw, ch), 255)
    md = ImageDraw.Draw(mask)
    md.ellipse([-18, ch // 2 - 24, 18, ch // 2 + 24], fill=0)
    md.ellipse([cw - 18, ch // 2 - 24, cw + 18, ch // 2 + 24], fill=0)
    card.putalpha(mask)
    card = add_grain(card, strength=14, seed=21)

    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.paste((8, 5, 14, 180), (24, 26), mask)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im = Image.alpha_composite(im, sh)
    im.alpha_composite(card, (20, 18))
    im.save(PROPS_DIR / "prop_old_ticket.png", "PNG")


def build_prop_timetable():
    """Carved wooden gothic timetable board with 23:55 final departure & missing 00:17 gap."""
    W, H = 840, 440
    im = make_vertical_gradient(W, H, (38, 26, 22, 255), (20, 14, 14, 255))
    d = ImageDraw.Draw(im)
    gold = (244, 208, 138, 255)
    d.rectangle([6, 6, W - 7, H - 7], outline=(110, 82, 52, 255), width=6)
    d.rectangle([18, 18, W - 19, H - 19], outline=gold, width=2)
    draw_gothic_corner(d, 22, 22, 1, 1, gold, (112, 138, 154, 255))
    draw_gothic_corner(d, W - 23, 22, -1, 1, gold, (112, 138, 154, 255))
    draw_gothic_corner(d, 22, H - 23, 1, -1, gold, (112, 138, 154, 255))
    draw_gothic_corner(d, W - 23, H - 23, -1, -1, gold, (112, 138, 154, 255))

    d.rectangle([34, 34, W - 35, H - 35], fill=(13, 10, 22, 255), outline=(128, 108, 76, 255), width=1)
    d.text((W // 2, 64), "RESMÎ SEFER ÇİZELGESİ — GECE HATLARI", fill=gold, font=font("LabelMono.ttf", 21), anchor="mm")
    d.line([(60, 88), (W - 60, 88)], fill=(158, 134, 92, 255), width=2)

    f_hdr = font("LabelMono.ttf", 16)
    d.text((76, 104), "SAAT", fill=(166, 203, 224, 255), font=f_hdr)
    d.text((208, 104), "VARIŞ YÖNÜ", fill=(166, 203, 224, 255), font=f_hdr)
    d.text((496, 104), "PERON", fill=(166, 203, 224, 255), font=f_hdr)
    d.text((654, 104), "DURUM", fill=(166, 203, 224, 255), font=f_hdr)

    rows = [
        ("21:40", "KUZEY LİMANI", "PERON 01", "KALKTI", (195, 190, 210, 255)),
        ("22:30", "BATI KAVŞAĞI", "PERON 02", "KALKTI", (195, 190, 210, 255)),
        ("23:15", "ESKİ RIHTIM", "PERON 01", "KALKTI", (195, 190, 210, 255)),
        ("23:55", "SON RESMÎ SEFER", "PERON 01", "KAPANDI", (244, 208, 138, 255)),
    ]
    f_row = font("LabelMono.ttf", 21)
    y = 140
    for tm, dst, plt, st, col in rows:
        d.rectangle([58, y - 6, W - 58, y + 34], fill=(24, 18, 40, 255), outline=(65, 52, 92, 255), width=1)
        d.text((76, y), tm, fill=col, font=f_row)
        d.text((208, y), dst, fill=col, font=f_row)
        d.text((496, y), plt, fill=col, font=f_row)
        d.text((654, y), st, fill=col, font=f_row)
        y += 50

    d.rectangle([58, y - 4, W - 58, y + 40], fill=(12, 19, 30, 255), outline=(146, 184, 206, 255), width=2)
    d.text((76, y + 4), "00:17 ?", fill=(166, 203, 224, 255), font=f_row)
    d.text((208, y + 4), "— KAYIT BULUNAMADI —", fill=(166, 203, 224, 255), font=f_row)
    d.text((654, y + 4), "YOK", fill=(224, 92, 118, 255), font=f_row)

    im = add_grain(im, strength=9, seed=33)
    im.save(PROPS_DIR / "prop_timetable.png", "PNG")


def build_prop_waiting_photo():
    """Faded seaside photo front (layered poetic harbor quay) + backside pencil note & 00:14 stamp."""
    W, H = 860, 420
    im = Image.new("RGBA", (W, H), (14, 10, 24, 255))

    # Left: Front faded sepia-twilight photograph
    front = Image.new("RGBA", (380, 340), (235, 228, 212, 255))
    fd = ImageDraw.Draw(front)
    photo = make_vertical_gradient(340, 250, (34, 42, 68, 255), (176, 146, 128, 255))
    # Soft blurred twilight clouds layer
    clouds = Image.new("RGBA", (340, 250), (0, 0, 0, 0))
    cld = ImageDraw.Draw(clouds)
    cld.ellipse([-40, 18, 210, 100], fill=(136, 128, 152, 72))
    cld.ellipse([120, 36, 380, 118], fill=(176, 148, 144, 65))
    clouds = clouds.filter(ImageFilter.GaussianBlur(18))
    photo = Image.alpha_composite(photo, clouds)
    pd = ImageDraw.Draw(photo)
    skyline = [(0, 152), (24, 152), (28, 126), (44, 118), (58, 126), (62, 148),
               (92, 148), (98, 130), (112, 130), (116, 150), (168, 150), (174, 138),
               (196, 138), (202, 152), (340, 152), (340, 160), (0, 160)]
    pd.polygon(skyline, fill=(44, 42, 60, 255))
    for yy in range(156, 250):
        t = (yy - 156) / 94.0
        c = (int(42 * (1 - t) + 18 * t), int(48 * (1 - t) + 22 * t), int(68 * (1 - t) + 34 * t), 255)
        pd.line([(0, yy), (340, yy)], fill=c)
    pd.line([(278, 72), (278, 216)], fill=(26, 22, 32, 255), width=4)
    pd.line([(266, 86), (278, 86)], fill=(26, 22, 32, 255), width=3)
    glow = Image.new("RGBA", (340, 250), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([226, 52, 310, 136], fill=(246, 206, 134, 125))
    gd.ellipse([248, 76, 286, 114], fill=(255, 240, 198, 215))
    for i, ry in enumerate(range(164, 214, 6)):
        rw = 26 - i * 2
        gd.line([(268 - rw, ry), (268 + rw, ry)], fill=(244, 204, 136, 95 - i * 8), width=3)
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    photo = Image.alpha_composite(photo, glow)
    pd = ImageDraw.Draw(photo)
    pd.rectangle([0, 210, 340, 250], fill=(24, 20, 30, 255))
    pd.line([(0, 188), (340, 188)], fill=(34, 30, 42, 255), width=3)
    for px_post in range(18, 340, 42):
        pd.line([(px_post, 188), (px_post, 212)], fill=(34, 30, 42, 255), width=3)
    photo = photo.filter(ImageFilter.GaussianBlur(0.8))
    photo = Image.blend(photo, Image.new("RGBA", (340, 250), (218, 196, 168, 255)), 0.16)
    photo = add_grain(photo, strength=16, seed=44)
    front.alpha_composite(photo, (20, 20))
    fd.rectangle([20, 20, 360, 270], outline=(165, 148, 128, 255), width=1)
    fd.text((190, 304), "ESKİ RIHTIM · YEDİ YIL ÖNCE", fill=(92, 78, 66, 255), font=font("LabelMono.ttf", 14), anchor="mm")
    front = add_grain(front, strength=10, seed=45)

    # Right: Back of photograph with pencil note & 00:14 violet turnstile stamp
    back = make_vertical_gradient(400, 340, (234, 224, 204, 255), (214, 200, 174, 255))
    bd = ImageDraw.Draw(back)
    bd.rectangle([10, 10, 389, 329], outline=(172, 156, 134, 255), width=1)
    bd.text((34, 36), "ARKA YÜZ — KURŞUN KALEM NOTU", fill=(120, 102, 84, 255), font=font("LabelMono.ttf", 13))
    bd.line([(34, 62), (366, 62)], fill=(172, 156, 134, 255), width=1)

    f_hand = font("DisplaySerif-Italic.ttf", 28)
    bd.text((38, 86), "“Güney geçidi kapalı.", fill=(52, 46, 56, 255), font=f_hand)
    bd.text((38, 126), "Üst yoldan dolaşıyorum.", fill=(52, 46, 56, 255), font=f_hand)
    bd.text((38, 166), "Bekle, geliyorum.”", fill=(52, 46, 56, 255), font=f_hand)

    bd.rectangle([196, 214, 368, 310], fill=(224, 212, 188, 255), outline=(146, 128, 104, 255), width=2)
    stamp_c = (118, 68, 142, 255)
    bd.ellipse([212, 224, 352, 300], outline=stamp_c, width=3)
    bd.ellipse([218, 230, 346, 294], outline=stamp_c, width=1)
    bd.text((282, 248), "TURNİKE GİRİŞ", fill=stamp_c, font=font("LabelMono.ttf", 12), anchor="mm")
    bd.text((282, 274), "00:14", fill=stamp_c, font=font("DisplaySerif-Bold.ttf", 28), anchor="mm")
    back = add_grain(back, strength=12, seed=46)

    im.alpha_composite(front.rotate(2.2, expand=True, resample=Image.BICUBIC), (22, 32))
    im.alpha_composite(back.rotate(-1.8, expand=True, resample=Image.BICUBIC), (434, 34))
    im.save(PROPS_DIR / "prop_waiting_photo.png", "PNG")


def build_prop_archive_ledger():
    """Side-by-side comparison: Night Train Ledger (00:17) vs Signed Maintenance Report (00:45)."""
    W, H = 860, 430
    im = make_vertical_gradient(W, H, (24, 16, 30, 255), (14, 9, 20, 255))

    # Left page: Hand-ruled Night Ledger (00:17)
    left = make_vertical_gradient(392, 374, (234, 220, 188, 255), (212, 194, 158, 255))
    ld = ImageDraw.Draw(left)
    for yy in range(74, 360, 28):
        ld.line([(20, yy), (372, yy)], fill=(192, 176, 146, 255), width=1)
    ld.line([(92, 54), (92, 360)], fill=(198, 138, 128, 255), width=2)
    ld.text((24, 24), "GECE SEFER DEFTERİ (HAM KAYIT)", fill=(68, 48, 34, 255), font=font("LabelMono.ttf", 15))
    ld.text((24, 82), "00:05", fill=(54, 44, 38, 255), font=font("LabelMono.ttf", 16))
    ld.text((104, 80), "Peron 1 hat kontrolü normal.", fill=(48, 40, 36, 255), font=font("BodySans.ttf", 16))
    # Opaque warm rose-parchment highlight box
    ld.rectangle([16, 134, 376, 238], fill=(230, 200, 176, 255), outline=(162, 46, 60, 255), width=2)
    ld.text((24, 146), "00:17", fill=(156, 34, 48, 255), font=font("LabelMono.ttf", 20))
    ld.text((104, 144), "Güney geçidi sürgü kilidi", fill=(38, 26, 24, 255), font=font("BodySans-Bold.ttf", 17))
    ld.text((104, 172), "arızası — GEÇİŞ KAPALI.", fill=(156, 34, 48, 255), font=font("BodySans-Bold.ttf", 17))
    ld.text((104, 204), "(Kurşun kalem nöbet notu)", fill=(104, 78, 62, 255), font=font("DisplaySerif-Italic.ttf", 17))
    ld.text((24, 260), "00:22", fill=(54, 44, 38, 255), font=font("LabelMono.ttf", 16))
    ld.text((104, 258), "00:17 treni hareket etti.", fill=(48, 40, 36, 255), font=font("BodySans.ttf", 16))
    left = add_grain(left, strength=12, seed=51)

    # Right page: Official Morning Report (altered to 00:45 + Kemal's signature)
    right = make_vertical_gradient(392, 374, (240, 236, 224, 255), (222, 216, 202, 255))
    rd = ImageDraw.Draw(right)
    rd.rectangle([16, 16, 376, 358], outline=(68, 82, 114, 255), width=2)
    rd.text((30, 28), "RESMÎ SABAH BAKIM RAPORU", fill=(36, 52, 92, 255), font=font("LabelMono.ttf", 16))
    rd.line([(30, 56), (362, 56)], fill=(120, 130, 152, 255), width=2)
    rd.text((30, 74), "KONU: Güney Geçidi Kilit Arızası", fill=(38, 40, 46, 255), font=font("BodySans-Bold.ttf", 16))
    rd.text((30, 116), "ARIZA SAATİ:", fill=(74, 78, 86, 255), font=font("LabelMono.ttf", 15))
    # Opaque soft pale-blue highlight box for altered 00:45
    rd.rectangle([176, 98, 348, 156], fill=(214, 224, 238, 255), outline=(34, 72, 148, 255), width=3)
    rd.text((262, 127), "00:45", fill=(24, 56, 142, 255), font=font("DisplaySerif-Bold.ttf", 36), anchor="mm")
    rd.text((30, 178), "ETKİLENEN SEFER: Yok (Son tren", fill=(42, 44, 50, 255), font=font("BodySans.ttf", 16))
    rd.text((30, 202), "kalkışından sonra oluşmuştur.)", fill=(42, 44, 50, 255), font=font("BodySans.ttf", 16))
    rd.text((30, 244), "ÇELİŞKİ: +28 dk ileri çekilmiş!", fill=(156, 38, 52, 255), font=font("LabelMono.ttf", 15))
    rd.line([(204, 320), (354, 320)], fill=(90, 92, 100, 255), width=1)
    rd.text((222, 286), "Kemal A.", fill=(24, 58, 138, 255), font=font("DisplaySerif-Italic.ttf", 28))
    rd.text((220, 326), "Nöbetçi Görevli", fill=(86, 88, 98, 255), font=font("LabelMono.ttf", 13))
    right = add_grain(right, strength=10, seed=52)

    im.alpha_composite(left, (26, 28))
    im.alpha_composite(right, (442, 28))
    idraw = ImageDraw.Draw(im)
    idraw.ellipse([396, 180, 464, 248], fill=(26, 18, 42, 255), outline=(244, 208, 138, 255), width=3)
    idraw.text((430, 214), "≠", fill=(244, 208, 138, 255), font=font("DisplaySerif-Bold.ttf", 40), anchor="mm")
    im.save(PROPS_DIR / "prop_archive_ledger.png", "PNG")


def build_prop_control_panel():
    """Glowing cyan CRT terminal readout showing 00:14 gate denial & unlisted 00:17 Platform 3 signal."""
    W, H = 860, 430
    im = make_vertical_gradient(W, H, (12, 22, 30, 255), (6, 12, 18, 255))
    d = ImageDraw.Draw(im)
    cyan = (155, 222, 232, 255)
    cyan_dim = (110, 174, 188, 255)
    crimson = (242, 106, 126, 255)
    gold = (244, 208, 138, 255)

    d.rectangle([6, 6, W - 7, H - 7], outline=(58, 72, 82, 255), width=6)
    d.rectangle([20, 20, W - 21, H - 21], fill=(7, 16, 23, 255), outline=(120, 194, 208, 255), width=2)

    d.rectangle([22, 22, W - 23, 64], fill=(16, 38, 50, 255))
    d.text((38, 34), "GAR KONTROL KONSOLU v2.4  //  HAM SENSÖR & ANONS DÖKÜMÜ", fill=cyan, font=font("LabelMono.ttf", 17))
    d.text((W - 140, 34), "ŞEBEKE: YOK", fill=crimson, font=font("LabelMono.ttf", 15))

    f_log = font("LabelMono.ttf", 18)
    lines = [
        ("00:12:04", "GÜNEY_GEÇİT  SÜRGÜ_KİLİT_HATASI  [MEKANİK]", cyan_dim),
        ("00:14:22", "GÜNEY_GEÇİT  KART_OKUYUCU: ERİŞİM REDDİ (1 YOLCU)", crimson),
        ("00:16:58", "PERON_01     SON_SEFER_KALKIŞ_ONAYI", cyan_dim),
        ("00:17:00", "ANONS_HATTI  KAYITSIZ YAYIN → PERON 03 / GİTMEDİĞİN YER", gold),
        ("--------", "---------------------------------------------------------", (70, 118, 130, 255)),
        ("BU GECE ", "00:17:00  AYNI PERON 03 SİNYALİ YENİDEN TETİKLENDİ [CANLI]", cyan),
    ]
    y = 88
    for ts, msg, col in lines:
        if col == crimson:
            d.rectangle([32, y - 6, W - 32, y + 28], fill=(48, 16, 26, 255))
        elif col == gold:
            d.rectangle([32, y - 6, W - 32, y + 28], fill=(42, 34, 18, 255))
        d.text((42, y), ts, fill=col, font=f_log)
        d.text((156, y), msg, fill=col, font=f_log)
        y += 44

    d.rectangle([34, 354, W - 34, 398], fill=(5, 12, 18, 255), outline=(82, 148, 162, 255), width=1)
    pts = []
    for x in range(40, W - 40, 4):
        t = (x - 40) / float(W - 80)
        amp = 15 if 0.36 < t < 0.56 else 4
        yv = 376 + math.sin(t * 95.0) * amp * math.sin(t * math.pi)
        pts.append((x, yv))
    d.line(pts, fill=cyan, width=2)
    d.text((48, 360), "TAMPON SES İZİ · 00:14", fill=cyan_dim, font=font("LabelMono.ttf", 12))

    scan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scan)
    for yy in range(20, H - 20, 4):
        sd.line([(20, yy), (W - 20, yy)], fill=(0, 0, 0, 44))
    im = Image.alpha_composite(im, scan)
    im.save(PROPS_DIR / "prop_control_panel.png", "PNG")


def build_prop_unposted_notice():
    """Quarter-folded aged yellow warning poster with realistic soft fold creases & zero tape marks."""
    W, H = 780, 420
    im = Image.new("RGBA", (W, H), (14, 10, 24, 255))
    paper = make_vertical_gradient(700, 356, (238, 218, 148, 255), (214, 188, 118, 255))
    pd = ImageDraw.Draw(paper)
    pw, ph = paper.size

    # Realistic soft paper quarter-fold creases drawn UNDER text using opaque subtle tones
    pd.line([(pw // 2, 0), (pw // 2, ph)], fill=(196, 172, 108, 255), width=3)
    pd.line([(pw // 2 + 2, 0), (pw // 2 + 2, ph)], fill=(244, 228, 174, 255), width=2)
    pd.line([(0, 206), (pw, 206)], fill=(196, 172, 108, 255), width=3)
    pd.line([(0, 208), (pw, 208)], fill=(244, 228, 174, 255), width=2)

    ink = (36, 28, 22, 255)
    crimson = (154, 38, 46, 255)
    pd.rectangle([22, 22, pw - 23, ph - 23], outline=ink, width=5)
    pd.rectangle([32, 32, pw - 33, ph - 33], outline=crimson, width=2)

    pd.text((pw // 2, 68), "DİKKAT — YOLCU DUYURUSU", fill=crimson, font=font("LabelMono.ttf", 22), anchor="mm")
    pd.line([(68, 92), (pw - 68, 92)], fill=ink, width=2)
    pd.text((pw // 2, 134), "GÜNEY GEÇİDİ ARIZA NEDENİYLE", fill=ink, font=font("DisplaySerif-Bold.ttf", 33), anchor="mm")
    pd.text((pw // 2, 174), "KAPALIDIR", fill=crimson, font=font("DisplaySerif-Bold.ttf", 38), anchor="mm")
    pd.text((pw // 2, 238), "00:17 yolcularının Peron 1'e ulaşmak için", fill=ink, font=font("BodySans-Bold.ttf", 22), anchor="mm")
    pd.text((pw // 2, 268), "ÜST KÖPRÜYÜ kullanmaları rica olunur.", fill=ink, font=font("BodySans-Bold.ttf", 22), anchor="mm")
    pd.text((pw // 2, 312), "(Köşelerde bant izi yok — hiç duvara asılmamış.)", fill=(104, 82, 48, 255), font=font("DisplaySerif-Italic.ttf", 18), anchor="mm")
    paper = add_grain(paper, strength=13, seed=66)

    im.alpha_composite(paper.rotate(-1.2, expand=True, resample=Image.BICUBIC), (34, 24))
    im.save(PROPS_DIR / "prop_unposted_notice.png", "PNG")


# ============================================================================
# 3. CODE-DRIVEN VOLUMETRIC LIGHTING & MIST FX OVERLAYS (FOR REN'PY ATL)
# ============================================================================
def build_fx_overlays():
    # A. Diagonal Gothic Cathedral Moonlight Shafts (1920x1080 RGBA)
    W, H = 960, 540
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rays)
    beam_specs = [
        ([(80, 0), (240, 0), (540, H), (310, H)], (178, 216, 242, 38)),
        ([(310, 0), (430, 0), (760, H), (590, H)], (166, 203, 224, 30)),
        ([(610, 0), (720, 0), (960, 420), (880, H)], (195, 220, 245, 24)),
    ]
    for poly, col in beam_specs:
        rd.polygon(poly, fill=col)
    rays = rays.filter(ImageFilter.GaussianBlur(28)).resize((1920, 1080), Image.BILINEAR)
    rays.save(FX_DIR / "fx_moonlight_beams.png", "PNG")

    # B. Drifting Platform 2 Silver-Cyan Mist Band (1920x1080 RGBA)
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    rng = random.Random(77)
    for _ in range(36):
        cx = rng.randint(-80, W + 80)
        cy = rng.randint(int(H * 0.45), H + 40)
        rx = rng.randint(140, 320)
        ry = rng.randint(45, 115)
        a = rng.randint(14, 32)
        md.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(158, 204, 220, a))
    mist = mist.filter(ImageFilter.GaussianBlur(34)).resize((1920, 1080), Image.BILINEAR)
    mist.save(FX_DIR / "fx_cyan_mist.png", "PNG")

    # C. Warm Amber Lantern Breathing Aura (1920x1080 RGBA)
    amb = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(amb)
    for cx, cy, rx, ry, a in [
        (180, 180, 210, 160, 32),
        (780, 190, 210, 160, 32),
        (480, 390, 340, 170, 26),
    ]:
        ad.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(244, 198, 120, a))
    amb = amb.filter(ImageFilter.GaussianBlur(42)).resize((1920, 1080), Image.BILINEAR)
    amb.save(FX_DIR / "fx_amber_aura.png", "PNG")

    # D. Platform 3 Dual Volumetric Train Headlight Glow (1920x1080 RGBA)
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    # Center-right train headlight convergence + volumetric cones
    hd.polygon([(520, 312), (575, 312), (760, H), (220, H)], fill=(155, 214, 224, 34))
    hd.ellipse([485, 278, 595, 368], fill=(248, 216, 152, 62))
    hd.ellipse([515, 298, 565, 342], fill=(255, 246, 215, 95))
    hl = hl.filter(ImageFilter.GaussianBlur(24)).resize((1920, 1080), Image.BILINEAR)
    hl.save(FX_DIR / "fx_train_headlights.png", "PNG")


# ============================================================================
# 4. DISTINCT SCENE 08 'SON BİLET' COMPOSITE (ZERO EXTRA IMAGE QUOTA!)
# ============================================================================
def build_distinct_scene08():
    """
    Re-compose bg_last_train.webp as an unmistakable 'Triple-Platform Crossroads &
    Ticket Threshold' blending Station Gate's golden ticket-booth left side,
    Platform 3's approaching train center, and Platform 2's silver-cyan mist right side.
    """
    gate = Image.open(BG_DIR / "bg_station_gate.webp").convert("RGBA")
    p3 = Image.open(BG_DIR / "bg_platform_3.webp").convert("RGBA")
    p2 = Image.open(BG_DIR / "bg_platform_2.webp").convert("RGBA")

    # Base: Dramatic deeper-contrast Platform 3 centered slightly higher
    base = p3.copy()
    # Softly blend golden ticket-booth arch from Station Gate onto far-left edge
    mask_left = Image.new("L", (1920, 1080), 0)
    mpx = mask_left.load()
    for x in range(1920):
        val = int(max(0.0, min(1.0, (660 - x) / 480.0)) ** 1.4 * 200)
        for y in range(1080):
            mpx[x, y] = val
    base = Image.composite(gate, base, mask_left)

    # Softly blend Platform 2 silver-cyan arches & lilies onto far-right edge
    mask_right = Image.new("L", (1920, 1080), 0)
    rpx = mask_right.load()
    for x in range(1920):
        val = int(max(0.0, min(1.0, (x - 1260) / 500.0)) ** 1.4 * 190)
        for y in range(1080):
            rpx[x, y] = val
    base = Image.composite(p2, base, mask_right)

    # Add warm amber left / silver-cyan right split atmospheric lighting + wet-floor glow
    ov = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([-120, 80, 420, 520], fill=(244, 190, 110, 48))
    od.ellipse([540, 60, 1080, 520], fill=(138, 200, 222, 48))
    # Bright central train headlight reflection on wet stone floor
    od.polygon([(465, 315), (535, 315), (660, 540), (340, 540)], fill=(246, 218, 160, 44))
    ov = ov.filter(ImageFilter.GaussianBlur(36)).resize((1920, 1080), Image.BILINEAR)
    base = Image.alpha_composite(base, ov)

    # Slight cinematic contrast & deep midnight-indigo color grading
    rgb = base.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.08)
    rgb = ImageEnhance.Color(rgb).enhance(1.06)
    rgb.save(BG_DIR / "bg_last_train.webp", "WEBP", quality=92)


def main():
    build_ui_frames()
    build_prop_clock()
    build_prop_old_ticket()
    build_prop_timetable()
    build_prop_waiting_photo()
    build_prop_archive_ledger()
    build_prop_control_panel()
    build_prop_unposted_notice()
    build_fx_overlays()
    build_distinct_scene08()
    print("Built ornate gothic UI, 7 mystery props + live clock parts, 4 lighting FX overlays, and distinct Scene 08!")


if __name__ == "__main__":
    main()
