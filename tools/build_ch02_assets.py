#!/usr/bin/env python3
"""
Gece Yarısı İstasyonundan — Bölüm 02 (00:18 / Yırtık Sayfa)
Option 1 Hybrid Asset Builder + Zero-Quota Procedural Prop & FX Generator.

1. Slices the SINGLE Option 1 2x2 master sheet into:
   - game/images/characters/nevin.png (halo-free RGBA sprite, collar & glasses protected)
   - game/images/bg/bg_c2_clockmaker_shop.webp (1920x1080)
   - game/images/bg/bg_c2_relay_vault.webp (1920x1080)
   - game/images/bg/bg_c2_carriage_interior.webp (1920x1080)
2. Procedurally renders (0 extra image quota):
   - 7 Chapter 02 Mystery Props + Opened Farewell Letter (game/images/props/)
   - Live Rotating 60-Tooth Brass Gear & Jammed 17th-Tooth Overlay (for Ren'Py ATL)
   - Morning Sunbeams, Dusk Amber Bleed & Clockwork Overlay FX (game/images/fx/)
   - Code-graded Morning Pier City & Daylight Station Gate backgrounds (game/images/bg/)
"""

import math
import os
import random
from collections import deque
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

BRAIN = Path(os.environ.get("MS_ARTIFACTS_DIR", str(Path(__file__).resolve().parent.parent / "artifacts")))
ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
BG_DIR = GAME / "images" / "bg"
CHAR_DIR = GAME / "images" / "characters"
PROPS_DIR = GAME / "images" / "props"
FX_DIR = GAME / "images" / "fx"
FONTS_DIR = GAME / "fonts"

for d in (BG_DIR, CHAR_DIR, PROPS_DIR, FX_DIR):
    d.mkdir(parents=True, exist_ok=True)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def make_vertical_gradient(w: int, h: int, top_rgba, bot_rgba) -> Image.Image:
    im = Image.new("RGBA", (w, h))
    px = im.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top_rgba[i] * (1 - t) + bot_rgba[i] * t) for i in range(4))
        for x in range(w):
            px[x, y] = c
    return im


def add_grain(im: Image.Image, strength=10, seed=42) -> Image.Image:
    rng = random.Random(seed)
    w, h = im.size
    noise = Image.new("L", (max(1, w // 2), max(1, h // 2)))
    px = [128 + rng.randint(-strength, strength) for _ in range(noise.width * noise.height)]
    noise.putdata(px)
    noise = noise.resize((w, h), Image.BILINEAR)
    if im.mode == "RGBA":
        r, g, b, a = im.split()
        rgb = Image.merge("RGB", (r, g, b))
        n_rgb = Image.merge("RGB", (noise, noise, noise))
        out = Image.blend(rgb, ImageChops.overlay(rgb, n_rgb), 0.26)
        r2, g2, b2 = out.split()
        return Image.merge("RGBA", (r2, g2, b2, a))
    n_rgb = Image.merge("RGB", (noise, noise, noise))
    return Image.blend(im, ImageChops.overlay(im, n_rgb), 0.24)


# ============================================================================
# 1. SLICE OPTION 1 2x2 SHEET (NEVIN + 3 NEW CHAPTER 02 INTERIORS)
# ============================================================================
def extract_nevin_sprite(quad_img: Image.Image, dst_path: Path, target_h: int = 885) -> None:
    """Clean RGBA extraction for Nevin — protects spectacles/eyes and cream shirt collar."""
    img = quad_img.convert("RGBA")
    w, h = img.size
    px = img.load()

    def is_white_bg(r: int, g: int, b: int) -> bool:
        return min(r, g, b) >= 232 and (max(r, g, b) - min(r, g, b)) <= 20

    # Exterior border flood-fill only (cream collar & eyeglasses are enclosed inside dark lineart!)
    bg = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if is_white_bg(*px[x, y][:3]) and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if is_white_bg(*px[x, y][:3]) and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h and not bg[ny][nx]:
                if is_white_bg(*px[nx, ny][:3]):
                    bg[ny][nx] = True
                    q.append((nx, ny))

    # Clean pure-white gaps trapped between loose hair loops & ears/shoulders while protecting inner eyes/glasses & cream collar
    visited = [[False] * w for _ in range(h)]

    def is_protected(px_x: int, px_y: int) -> bool:
        # Eyes & spectacles center
        if int(w * 0.43) <= px_x <= int(w * 0.57) and int(h * 0.24) <= px_y <= int(h * 0.44):
            return True
        # Cream blouse collar
        if int(w * 0.40) <= px_x <= int(w * 0.60) and int(h * 0.56) <= px_y <= int(h * 0.90):
            return True
        return False

    for y in range(h):
        for x in range(w):
            if bg[y][x] or visited[y][x] or is_protected(x, y):
                continue
            r, g, b, _ = px[x, y]
            if min(r, g, b) >= 225 and (max(r, g, b) - min(r, g, b)) <= 22:
                comp = []
                pq = deque([(x, y)])
                visited[y][x] = True
                touches_prot = False
                while pq:
                    cx, cy = pq.popleft()
                    comp.append((cx, cy))
                    if is_protected(cx, cy):
                        touches_prot = True
                    for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                        if 0 <= nx < w and 0 <= ny < h and not bg[ny][nx] and not visited[ny][nx]:
                            nr, ng, nb, _ = px[nx, ny]
                            if min(nr, ng, nb) >= 215 and (max(nr, ng, nb) - min(nr, ng, nb)) <= 26:
                                visited[ny][nx] = True
                                pq.append((nx, ny))
                if not touches_prot and len(comp) < (w * h * 0.03):
                    for cx, cy in comp:
                        bg[cy][cx] = True

    # Soft 2px edge anti-aliasing & strong white-fringe decontamination
    dist = [[99] * w for _ in range(h)]
    dq = deque()
    for y in range(h):
        for x in range(w):
            if bg[y][x]:
                dist[y][x] = 0
                dq.append((x, y))
    while dq:
        cx, cy = dq.popleft()
        cd = dist[cy][cx]
        if cd >= 3:
            continue
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h and dist[ny][nx] > cd + 1:
                dist[ny][nx] = cd + 1
                dq.append((nx, ny))

    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            d = dist[y][x]
            if d == 0:
                px[x, y] = (0, 0, 0, 0)
            elif d == 1:
                lum = 0.299 * r + 0.587 * g + 0.114 * b
                if lum > 145:
                    px[x, y] = (0, 0, 0, 0)
                else:
                    px[x, y] = (int(r * 0.86), int(g * 0.86), int(b * 0.86), 210)
            elif d == 2:
                lum = 0.299 * r + 0.587 * g + 0.114 * b
                sat = max(r, g, b) - min(r, g, b)
                if lum > 195 and sat < 28:
                    af = max(0.0, min(1.0, (238.0 - lum) / 85.0))
                    if af < 0.15:
                        px[x, y] = (0, 0, 0, 0)
                    else:
                        px[x, y] = (int(r * 0.88), int(g * 0.88), int(b * 0.88), int(af * 255))

    bbox = img.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        img = img.crop((max(0, x0 - 24), max(0, y0 - 18), min(w, x1 + 24), y1))

    cw, ch = img.size
    nw = int(round(cw * (target_h / float(ch))))
    img = img.resize((nw, target_h), Image.Resampling.LANCZOS)

    # Gentle bottom 4% fade
    px2 = img.load()
    fade_h = int(target_h * 0.04)
    for y in range(target_h - fade_h, target_h):
        t = (target_h - 1 - y) / float(max(1, fade_h))
        for x in range(nw):
            r, g, b, a = px2[x, y]
            if a > 0:
                px2[x, y] = (r, g, b, int(a * t))

    img.save(dst_path, "PNG", optimize=True)
    print(f"Sprite nevin.png: {img.size}, {dst_path.stat().st_size // 1024} KB")


def save_hd_scene(crop_img: Image.Image, dst_name: str, enhance_contrast: float = 1.04) -> Image.Image:
    hd = crop_img.convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    hd = hd.filter(ImageFilter.UnsharpMask(radius=1.1, percent=62, threshold=3))
    if enhance_contrast != 1.0:
        hd = ImageEnhance.Contrast(hd).enhance(enhance_contrast)
    dst = BG_DIR / dst_name
    hd.save(dst, "WEBP", quality=89, method=6)
    print(f"Scene {dst_name}: {hd.size}, {dst.stat().st_size // 1024} KB")
    return hd


def slice_option1_sheet():
    sheet_path = BRAIN / "ms_ch02_option1_2x2_1798336846196.jpg"
    sheet = Image.open(sheet_path).convert("RGB")
    w, h = sheet.size
    hx, hy = w // 2, h // 2
    seam = 4
    extract_nevin_sprite(sheet.crop((0, 0, hx - seam, hy - seam)), CHAR_DIR / "nevin.png", target_h=885)
    save_hd_scene(sheet.crop((hx + seam, 0, w, hy - seam)), "bg_c2_clockmaker_shop.webp")
    save_hd_scene(sheet.crop((0, hy + seam, hx - seam, h)), "bg_c2_relay_vault.webp")
    save_hd_scene(sheet.crop((hx + seam, hy + seam, w, h)), "bg_c2_carriage_interior.webp")


# ============================================================================
# 2. CODE-GRADED MORNING & DUSK BACKGROUNDS (0 EXTRA IMAGE QUOTA!)
# ============================================================================
def build_daylight_variants():
    """Transform Rainy City and Station Gate into crisp misty-morning 10:00 AM variants via color math."""
    # A. Morning Pier City (cool overcast dawn-morning silver-blue + gentle warm bakery glow)
    city = Image.open(BG_DIR / "bg_rainy_city.webp").convert("RGB")
    r, g, b = city.split()
    r = r.point(lambda p: min(255, int(p * 1.18 + 26)))
    g = g.point(lambda p: min(255, int(p * 1.24 + 30)))
    b = b.point(lambda p: min(255, int(p * 1.30 + 34)))
    morning_city = Image.merge("RGB", (r, g, b))
    morning_city = ImageEnhance.Contrast(morning_city).enhance(0.94)
    morning_city = ImageEnhance.Color(morning_city).enhance(0.86)
    # Soft morning sun haze from upper-left sky
    haze = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    hd = ImageDraw.Draw(haze)
    hd.ellipse([-140, -140, 580, 340], fill=(224, 232, 244, 92))
    hd.ellipse([260, -80, 920, 260], fill=(246, 224, 184, 52))
    haze = haze.filter(ImageFilter.GaussianBlur(48)).resize((1920, 1080), Image.BILINEAR)
    morning_city = Image.alpha_composite(morning_city.convert("RGBA"), haze).convert("RGB")
    morning_city.save(BG_DIR / "bg_c2_morning_city.webp", "WEBP", quality=89, method=6)

    # B. Daylight Station Gate (bright cool overcast daylight pouring through arched windows)
    gate = Image.open(BG_DIR / "bg_station_gate.webp").convert("RGB")
    r, g, b = gate.split()
    r = r.point(lambda p: min(255, int(p * 1.16 + 22)))
    g = g.point(lambda p: min(255, int(p * 1.21 + 26)))
    b = b.point(lambda p: min(255, int(p * 1.26 + 32)))
    day_gate = Image.merge("RGB", (r, g, b))
    day_gate = ImageEnhance.Contrast(day_gate).enhance(0.96)
    shafts = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shafts)
    sd.polygon([(0, 0), (190, 0), (490, 540), (240, 540)], fill=(226, 236, 248, 66))
    sd.polygon([(740, 0), (960, 0), (740, 540), (540, 540)], fill=(238, 226, 206, 54))
    shafts = shafts.filter(ImageFilter.GaussianBlur(34)).resize((1920, 1080), Image.BILINEAR)
    day_gate = Image.alpha_composite(day_gate.convert("RGBA"), shafts).convert("RGB")
    day_gate.save(BG_DIR / "bg_c2_daylight_gate.webp", "WEBP", quality=89, method=6)
    print("Built code-graded bg_c2_morning_city.webp and bg_c2_daylight_gate.webp")


# ============================================================================
# 3. 7 NEW CODE-RENDERED CHAPTER 02 MYSTERY PROPS + OPENED LETTER + LIVE GEAR
# ============================================================================
def draw_brass_gear_wheel(size: int, teeth=60, bent_tooth=17, with_callouts=False) -> Image.Image:
    """Mathematically draws a precision 60-tooth antique brass clockwork escapement wheel."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = size // 2, size // 2
    r_outer = size * 0.42
    r_root = size * 0.365
    r_inner = size * 0.285
    r_hub = size * 0.11

    brass_fill = (212, 168, 92, 255)
    brass_dark = (118, 84, 38, 255)
    brass_hi = (250, 224, 158, 255)
    crimson = (214, 72, 92, 255)

    # Build continuous gear tooth polygon
    pts = []
    step = 2.0 * math.pi / teeth
    for k in range(teeth):
        a0 = k * step - math.pi / 2.0
        a1 = a0 + step * 0.22
        a2 = a0 + step * 0.48
        a3 = a0 + step * 0.70
        # Tooth #17 is visibly bent & indented!
        if k == bent_tooth:
            pts.append((cx + math.cos(a0) * r_root, cy + math.sin(a0) * r_root))
            pts.append((cx + math.cos(a1 + 0.045) * (r_outer * 0.94), cy + math.sin(a1 + 0.045) * (r_outer * 0.94)))
            pts.append((cx + math.cos(a2 + 0.065) * (r_outer * 0.91), cy + math.sin(a2 + 0.065) * (r_outer * 0.91)))
            pts.append((cx + math.cos(a3) * r_root, cy + math.sin(a3) * r_root))
        else:
            pts.append((cx + math.cos(a0) * r_root, cy + math.sin(a0) * r_root))
            pts.append((cx + math.cos(a1) * r_outer, cy + math.sin(a1) * r_outer))
            pts.append((cx + math.cos(a2) * r_outer, cy + math.sin(a2) * r_outer))
            pts.append((cx + math.cos(a3) * r_root, cy + math.sin(a3) * r_root))

    d.polygon(pts, fill=brass_fill, outline=brass_dark)
    # Inner rim ring
    d.ellipse([cx - r_root * 0.94, cy - r_root * 0.94, cx + r_root * 0.94, cy + r_root * 0.94], outline=brass_hi, width=3)
    # Cut out 5 gothic spoke sectors using dark mask
    mask = Image.new("L", (size, size), 255)
    md = ImageDraw.Draw(mask)
    for s in range(5):
        ang = s * (2 * math.pi / 5.0) - math.pi / 2.0
        # Cut sector between spokes
        a_start = ang + 0.14
        a_end = ang + (2 * math.pi / 5.0) - 0.14
        sec_pts = []
        for i in range(10):
            aa = a_start + (a_end - a_start) * (i / 9.0)
            sec_pts.append((cx + math.cos(aa) * r_inner, cy + math.sin(aa) * r_inner))
        for i in range(9, -1, -1):
            aa = a_start + (a_end - a_start) * (i / 9.0)
            sec_pts.append((cx + math.cos(aa) * (r_hub * 1.28), cy + math.sin(aa) * (r_hub * 1.28)))
        md.polygon(sec_pts, fill=0)
    # Center axle hole
    md.ellipse([cx - r_hub * 0.42, cy - r_hub * 0.42, cx + r_hub * 0.42, cy + r_hub * 0.42], fill=0)
    # Combine alpha
    cur_a = im.getchannel("A")
    im.putalpha(ImageChops.darker(cur_a, mask))

    # Redraw hub ring & subtle engraving
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r_hub, cy - r_hub, cx + r_hub, cy + r_hub], outline=brass_hi, width=3)
    d.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], outline=brass_dark, width=3)

    if with_callouts:
        ang17 = bent_tooth * step - math.pi / 2.0 + step * 0.35
        bx = cx + math.cos(ang17) * r_outer
        by = cy + math.sin(ang17) * r_outer
        d.ellipse([bx - 22, by - 22, bx + 22, by + 22], outline=crimson, width=4)
    return im


def build_ch02_props():
    # 1. Rıhtım Fırını Peçete Notu & Saatçi Kartviziti
    W, H = 840, 420
    im = make_vertical_gradient(W, H, (22, 16, 32, 255), (12, 8, 20, 255))
    # Cream linen café napkin on left
    nap = make_vertical_gradient(390, 330, (242, 236, 224, 255), (224, 214, 198, 255))
    nd = ImageDraw.Draw(nap)
    nd.rectangle([14, 14, 375, 315], outline=(206, 194, 174, 255), width=2)
    # Subtle coffee cup ring stain
    ring = Image.new("RGBA", nap.size, (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse([215, 165, 355, 305], outline=(126, 86, 56, 78), width=7)
    rd.ellipse([222, 172, 348, 298], outline=(146, 106, 72, 42), width=3)
    ring = ring.filter(ImageFilter.GaussianBlur(2.5))
    nap = Image.alpha_composite(nap, ring)
    nd = ImageDraw.Draw(nap)
    nd.text((34, 36), "ESKİ RIHTIM FIRINI · SABAH 10:00", fill=(124, 100, 74, 255), font=font("LabelMono.ttf", 14))
    nd.line([(34, 62), (350, 62)], fill=(192, 176, 152, 255), width=1)
    nd.text((34, 86), "“İki şekersiz kahve.", fill=(52, 42, 38, 255), font=font("DisplaySerif-Italic.ttf", 27))
    nd.text((34, 126), "Bu kez istasyon değil,", fill=(52, 42, 38, 255), font=font("DisplaySerif-Italic.ttf", 27))
    nd.text((34, 166), "sabahın gerçek saati.”", fill=(52, 42, 38, 255), font=font("DisplaySerif-Italic.ttf", 27))
    nd.text((34, 240), "NOT: Fırının iki kapı altı,", fill=(138, 56, 62, 255), font=font("BodySans-Bold.ttf", 17))
    nd.text((34, 268), "eski saatçi dükkânı hâlâ açık.", fill=(138, 56, 62, 255), font=font("BodySans-Bold.ttf", 17))
    nap = add_grain(nap, strength=10, seed=101)

    # Vintage business card on right ("RIFAT USTA SAAT & CİLT — Yeni İşletmeci: N.")
    card = make_vertical_gradient(370, 236, (236, 224, 198, 255), (214, 198, 168, 255))
    cd = ImageDraw.Draw(card)
    cd.rectangle([12, 12, 357, 223], outline=(48, 36, 30, 255), width=3)
    cd.rectangle([20, 20, 349, 215], outline=(168, 128, 66, 255), width=1)
    cd.text((185, 50), "RIFAT USTA", fill=(42, 30, 26, 255), font=font("DisplaySerif-Bold.ttf", 30), anchor="mm")
    cd.text((185, 84), "SAAT TAMİRİ & CİLT ATÖLYESİ", fill=(116, 86, 48, 255), font=font("LabelMono.ttf", 13), anchor="mm")
    cd.line([(54, 108), (316, 108)], fill=(150, 120, 74, 255), width=1)
    cd.text((185, 138), "Rıhtım Sokak No: 17", fill=(48, 38, 34, 255), font=font("BodySans-Bold.ttf", 19), anchor="mm")
    cd.rectangle([48, 162, 322, 198], fill=(226, 202, 178, 255), outline=(152, 46, 58, 255), width=2)
    cd.text((185, 180), "Yeni İşletmeci: N. A.", fill=(148, 38, 52, 255), font=font("LabelMono.ttf", 16), anchor="mm")
    card = add_grain(card, strength=11, seed=102)

    im.alpha_composite(nap.rotate(1.8, expand=True, resample=Image.BICUBIC), (26, 38))
    im.alpha_composite(card.rotate(-2.4, expand=True, resample=Image.BICUBIC), (436, 88))
    im.save(PROPS_DIR / "prop_c2_bakery_note.png", "PNG")

    # 2. Kazımalı Pirinç Anahtar (R.U. 17)
    im = make_vertical_gradient(W, H, (20, 13, 30, 255), (10, 7, 18, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([16, 16, W - 17, H - 17], outline=(244, 208, 138, 140), width=2)
    # Soft golden spotlight behind key
    sp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sp)
    sd.ellipse([110, 60, 730, 360], fill=(244, 208, 138, 42))
    sp = sp.filter(ImageFilter.GaussianBlur(32))
    im = Image.alpha_composite(im, sp)
    d = ImageDraw.Draw(im)
    # Draw ornate antique skeleton brass key horizontally
    b_main = (224, 182, 102, 255)
    b_hi = (255, 234, 176, 255)
    b_sh = (122, 86, 38, 255)
    # Bow (ornate oval ring with gothic trefoil cutout)
    d.ellipse([110, 120, 310, 300], fill=b_main, outline=b_sh, width=5)
    d.ellipse([126, 136, 294, 284], outline=b_hi, width=2)
    d.ellipse([156, 162, 264, 258], fill=(16, 11, 26, 255), outline=b_sh, width=4)
    # Collar plate with R.U. 17 engraving!
    d.rounded_rectangle([296, 174, 434, 246], radius=10, fill=b_main, outline=b_sh, width=4)
    d.line([(304, 182), (426, 182)], fill=b_hi, width=2)
    d.text((365, 210), "R.U. 17", fill=(62, 40, 16, 255), font=font("LabelMono.ttf", 24), anchor="mm")
    # Shaft
    d.rectangle([430, 198, 695, 222], fill=b_main, outline=b_sh, width=3)
    d.line([(432, 202), (692, 202)], fill=b_hi, width=2)
    # Decorative rings on shaft
    for rx in (454, 578, 682):
        d.rounded_rectangle([rx, 188, rx + 14, 232], radius=4, fill=b_hi, outline=b_sh, width=2)
    # Key bit (teeth)
    d.rectangle([606, 222, 676, 294], fill=b_main, outline=b_sh, width=3)
    d.rectangle([626, 254, 654, 296], fill=(14, 10, 24, 255))
    d.rectangle([636, 228, 646, 248], fill=(14, 10, 24, 255))
    # Callout annotations (generous >= 36px horizontal margin)
    d.text((W // 2, 50), "KEMAL'İN VERDİĞİ ARŞİV ALT RAF ANAHTARI", fill=(244, 208, 138, 255), font=font("LabelMono.ttf", 18), anchor="mm")
    d.text((W // 2, 344), "KAZIMA İZİ: “R.U. 17” — Gar idaresinin mührü değil,", fill=(166, 203, 224, 255), font=font("BodySans.ttf", 19), anchor="mm")
    d.text((W // 2, 372), "Saat Ustası Rıfat Usta'nın özel dolap baş harfleri.", fill=(166, 203, 224, 255), font=font("BodySans.ttf", 19), anchor="mm")
    im = add_grain(im, strength=8, seed=103)
    im.save(PROPS_DIR / "prop_c2_archive_key.png", "PNG")

    # 3. Eski Gar Şefi Mühür İzi (Kopuk Sayfa Dikiş Payı)
    im = make_vertical_gradient(W, H, (24, 16, 30, 255), (14, 10, 22, 255))
    # Open ledger binding center with torn right-page stub
    left_p = make_vertical_gradient(380, 356, (226, 212, 180, 255), (206, 188, 152, 255))
    lpd = ImageDraw.Draw(left_p)
    for yy in range(60, 340, 28):
        lpd.line([(24, yy), (360, yy)], fill=(184, 168, 138, 255), width=1)
    lpd.text((28, 24), "17 YIL ÖNCE — SOL SAYFA", fill=(78, 58, 42, 255), font=font("LabelMono.ttf", 15))
    lpd.rectangle([22, 118, 358, 216], fill=(228, 198, 174, 255), outline=(156, 42, 56, 255), width=2)
    lpd.text((34, 132), "00:17 — Güney geçidi kilit arızası.", fill=(152, 36, 50, 255), font=font("BodySans-Bold.ttf", 17))
    lpd.text((34, 162), "Bir yolcu Peron 3 yönünde kayıp.", fill=(42, 30, 28, 255), font=font("BodySans-Bold.ttf", 17))
    lpd.text((34, 190), "(Devamı ertesi sabah sayfasında →)", fill=(104, 80, 62, 255), font=font("DisplaySerif-Italic.ttf", 16))
    left_p = add_grain(left_p, strength=11, seed=104)

    # Right torn stub (only 120px left with jagged torn right edge & half purple-crimson stamp!)
    right_area = Image.new("RGBA", (390, 356), (32, 24, 44, 255))
    rad = ImageDraw.Draw(right_area)
    # Jagged torn stub polygon
    rng = random.Random(17)
    stub_pts = [(0, 0), (114, 0)]
    for yy in range(14, 356, 16):
        stub_pts.append((98 + rng.randint(-10, 14), yy))
    stub_pts.extend([(106, 356), (0, 356)])
    rad.polygon(stub_pts, fill=(224, 210, 178, 255), outline=(146, 128, 98, 255))
    # Half-preserved oval crimson-violet stamp clipped across the torn edge!
    stamp_layer = Image.new("RGBA", (390, 356), (0, 0, 0, 0))
    std = ImageDraw.Draw(stamp_layer)
    sc = (128, 44, 96, 235)
    std.ellipse([32, 110, 212, 224], outline=sc, width=4)
    std.ellipse([40, 118, 204, 216], outline=sc, width=1)
    std.text((122, 148), "GİZLİ TASNİF", fill=sc, font=font("LabelMono.ttf", 15), anchor="mm")
    std.text((122, 176), "GAR ŞEFİ", fill=sc, font=font("DisplaySerif-Bold.ttf", 20), anchor="mm")
    # Clip stamp to stub polygon
    stub_mask = Image.new("L", (390, 356), 0)
    ImageDraw.Draw(stub_mask).polygon(stub_pts, fill=255)
    stamp_layer.putalpha(ImageChops.darker(stamp_layer.getchannel("A"), stub_mask))
    right_area = Image.alpha_composite(right_area, stamp_layer)
    rad = ImageDraw.Draw(right_area)
    rad.text((132, 82), "← SAYFA KÖKTEN", fill=(244, 208, 138, 255), font=font("LabelMono.ttf", 14))
    rad.text((150, 102), "YIRTILMIŞ", fill=(244, 208, 138, 255), font=font("LabelMono.ttf", 14))
    rad.text((132, 138), "Dikiş payında yalnızca", fill=(210, 204, 226, 255), font=font("BodySans.ttf", 16))
    rad.text((132, 164), "eski gar şefinin mor", fill=(210, 204, 226, 255), font=font("BodySans.ttf", 16))
    rad.text((132, 190), "“GİZLİ TASNİF”", fill=(224, 132, 164, 255), font=font("BodySans-Bold.ttf", 16))
    rad.text((132, 216), "mührünün sol yarısı", fill=(210, 204, 226, 255), font=font("BodySans.ttf", 16))
    rad.text((132, 242), "kalmış.", fill=(210, 204, 226, 255), font=font("BodySans.ttf", 16))

    im.alpha_composite(left_p, (34, 32))
    im.alpha_composite(right_area, (422, 32))
    # Dark leather spine shadow between pages
    idraw = ImageDraw.Draw(im)
    idraw.rectangle([410, 32, 426, 388], fill=(18, 12, 22, 255))
    im.save(PROPS_DIR / "prop_c2_station_seal.png", "PNG")

    # 4. 17. Dakika Yamulmuş Pirinç Dişli + Live ATL Gear Sprites
    gear_big = draw_brass_gear_wheel(520, teeth=60, bent_tooth=17, with_callouts=False)
    gear_big.save(PROPS_DIR / "prop_c2_gear_wheel.png", "PNG")
    gear_small = draw_brass_gear_wheel(340, teeth=36, bent_tooth=-1, with_callouts=False)
    gear_small.save(PROPS_DIR / "prop_c2_gear_small.png", "PNG")

    # Prop showcase card for Inspect & Bilet & Notlar
    im = make_vertical_gradient(W, H, (20, 14, 28, 255), (10, 7, 18, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([14, 14, W - 15, H - 15], outline=(244, 208, 138, 160), width=2)
    gear_card = draw_brass_gear_wheel(360, teeth=60, bent_tooth=17, with_callouts=True)
    im.alpha_composite(gear_card, (34, 30))
    d = ImageDraw.Draw(im)
    d.text((426, 56), "NEVİN'İN TEZGÂHINDAKİ YEDEK ÇARK", fill=(244, 208, 138, 255), font=font("LabelMono.ttf", 15))
    d.text((426, 88), "60 Dişli Gar Saati Çarkı", fill=(245, 239, 230, 255), font=font("DisplaySerif-Bold.ttf", 29))
    d.line([(426, 132), (800, 132)], fill=(154, 126, 80, 255), width=2)
    d.rectangle([426, 152, 800, 256], fill=(44, 18, 28, 255), outline=(214, 72, 92, 255), width=2)
    d.text((444, 168), "HASAR NOKTASI: DİŞ #17 (00:17)", fill=(242, 108, 126, 255), font=font("LabelMono.ttf", 15))
    d.text((444, 198), "Mekanizma elle tutulmaya çalışılırken", fill=(236, 228, 240, 255), font=font("BodySans.ttf", 16))
    d.text((444, 224), "17. dakika dişi zorlanıp içe bükülmüş.", fill=(236, 228, 240, 255), font=font("BodySans.ttf", 16))
    d.text((426, 284), "KUMPAS ÖLÇÜSÜ: 142.0 mm (Birebir Eşleşme)", fill=(166, 203, 224, 255), font=font("LabelMono.ttf", 14))
    d.text((426, 318), "Gar kapı üstündeki saat ile aynı kalıptan.", fill=(208, 202, 222, 255), font=font("DisplaySerif-Italic.ttf", 20))
    im.save(PROPS_DIR / "prop_c2_brass_gear.png", "PNG")

    # 5. Yırtık Sayfanın Karbon Kopyası (Mavi Karbon Kâğıdı)
    im = make_vertical_gradient(W, H, (14, 10, 24, 255), (8, 6, 16, 255))
    sheet = make_vertical_gradient(752, 358, (28, 42, 78, 255), (18, 28, 56, 255))
    sd = ImageDraw.Draw(sheet)
    for yy in range(66, 340, 30):
        sd.line([(28, yy), (724, yy)], fill=(46, 66, 114, 255), width=1)
    sd.rectangle([16, 16, 735, 341], outline=(136, 178, 232, 255), width=2)
    sd.text((34, 28), "KARBON KOPYA — KİLİTLİ ALT RAF (17 YIL ÖNCE, ERTESİ SABAH)", fill=(176, 214, 252, 255), font=font("LabelMono.ttf", 15))
    sd.text((34, 76), "06:40  Kayıp sanılan yolcu (Nevin A.) arka servis kapısından çıkmış.", fill=(232, 242, 255, 255), font=font("BodySans-Bold.ttf", 17))
    sd.text((34, 110), "07:05  Sahipsiz küçük bavulu gişe emanet deposuna kaldırıldı.", fill=(208, 224, 248, 255), font=font("BodySans.ttf", 17))
    sd.rectangle([28, 150, 724, 254], fill=(42, 62, 112, 255), outline=(244, 208, 138, 255), width=2)
    sd.text((44, 164), "08:15  SAAT USTASI RIFAT USTA İSTİFA DİLEKÇESİ VERDİ:", fill=(244, 208, 138, 255), font=font("LabelMono.ttf", 16))
    sd.text((44, 194), "“Güney geçidini kızım Nevin'e zarfı yetiştirmek için elimle tuttum.", fill=(246, 242, 230, 255), font=font("DisplaySerif-Italic.ttf", 21))
    sd.text((44, 222), "Kilit 00:17'de yamuldu. Sorumluluk tamamen benimdir.”", fill=(246, 242, 230, 255), font=font("DisplaySerif-Italic.ttf", 21))
    sd.text((34, 278), "GAR ŞEFİ NOTU: “Soruşturma açılmasın — asıl sayfayı defterden yırtın.”", fill=(248, 146, 162, 255), font=font("LabelMono.ttf", 15))
    sd.text((34, 308), "(Karbon yaprağı Kemal tarafından 17 yıl kilitli alt çekmecede saklandı.)", fill=(158, 190, 232, 255), font=font("DisplaySerif-Italic.ttf", 17))
    sheet = add_grain(sheet, strength=13, seed=105)
    im.alpha_composite(sheet.rotate(-0.8, expand=True, resample=Image.BICUBIC), (40, 26))
    im.save(PROPS_DIR / "prop_c2_torn_carbon.png", "PNG")

    # 6. Güney Geçidi Röle Devre Şeması & Tambur Ses Dökümü
    im = make_vertical_gradient(W, H, (10, 20, 28, 255), (6, 12, 18, 255))
    d = ImageDraw.Draw(im)
    cyan = (158, 224, 236, 255)
    cyan_dim = (96, 158, 174, 255)
    gold = (244, 208, 138, 255)
    crimson = (242, 108, 126, 255)
    d.rectangle([8, 8, W - 9, H - 9], outline=(56, 74, 86, 255), width=5)
    d.rectangle([20, 20, W - 21, H - 21], fill=(7, 15, 22, 255), outline=(112, 186, 202, 255), width=2)
    d.rectangle([22, 22, W - 23, 62], fill=(16, 36, 48, 255))
    d.text((36, 33), "GÜNEY GEÇİDİ RÖLE ODASI // ANONS TAMBURU & MANUEL KİLİT ANALİZİ", fill=cyan, font=font("LabelMono.ttf", 16))

    # Left schematic box: Mechanical relay link (CLOCK <-> GATE <-> DRUM)
    d.rectangle([36, 80, 424, 276], fill=(10, 22, 32, 255), outline=cyan_dim, width=1)
    for gx in range(56, 424, 28):
        d.line([(gx, 80), (gx, 276)], fill=(18, 38, 52, 255), width=1)
    for gy in range(100, 276, 28):
        d.line([(36, gy), (424, gy)], fill=(18, 38, 52, 255), width=1)
    d.rectangle([58, 104, 178, 156], fill=(24, 48, 62, 255), outline=gold, width=2)
    d.text((118, 130), "ANA SAAT\n(00:17)", fill=gold, font=font("LabelMono.ttf", 13), anchor="mm")
    d.rectangle([244, 104, 400, 156], fill=(48, 18, 28, 255), outline=crimson, width=2)
    d.text((322, 130), "GÜNEY GEÇİDİ\nMANUEL KİLİT", fill=crimson, font=font("LabelMono.ttf", 13), anchor="mm")
    d.line([(178, 130), (244, 130)], fill=crimson, width=3)
    d.rectangle([126, 198, 344, 254], fill=(16, 44, 54, 255), outline=cyan, width=2)
    d.text((235, 226), "BAKIR ANONS TAMBURU\n(ŞEBEKE BAĞLANTISI: YOK)", fill=cyan, font=font("LabelMono.ttf", 13), anchor="mm")
    d.line([(118, 156), (118, 226), (126, 226)], fill=gold, width=2)
    d.line([(322, 156), (322, 198)], fill=cyan, width=2)

    # Right log box
    d.text((446, 86), "TEKNİK BULGU (ARDA):", fill=gold, font=font("LabelMono.ttf", 16))
    d.text((446, 118), "• 00:15:10 — Kilit kolu içeriden", fill=cyan, font=font("LabelMono.ttf", 15))
    d.text((446, 142), "  ELLE DURDURULMUŞ (Arıza değil!)", fill=crimson, font=font("LabelMono.ttf", 15))
    d.text((446, 178), "• 00:17:00 — Ana saat 17. dişi", fill=cyan, font=font("LabelMono.ttf", 15))
    d.text((446, 202), "  kilitlendi; tambur ilk sesi aldı.", fill=cyan, font=font("LabelMono.ttf", 15))
    d.text((446, 238), "• Kayıt izi: “Nevin! Bekle, zarf...”", fill=gold, font=font("DisplaySerif-Italic.ttf", 21))

    # Bottom acoustic drum oscilloscope
    d.rectangle([36, 294, W - 36, 386], fill=(5, 12, 18, 255), outline=cyan_dim, width=1)
    pts = []
    for x in range(44, W - 44, 3):
        t = (x - 44) / float(W - 88)
        burst = 28 if (0.20 < t < 0.34 or 0.56 < t < 0.72) else 5
        yv = 342 + math.sin(t * 120.0) * burst * math.sin(t * math.pi)
        pts.append((x, yv))
    d.line(pts, fill=cyan, width=2)
    d.text((48, 302), "17 YIL ÖNCEKİ BAKIR TAMBUR AKUSTİK İZİ · 00:17:00", fill=gold, font=font("LabelMono.ttf", 13))
    scan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    scd = ImageDraw.Draw(scan)
    for yy in range(20, H - 20, 4):
        scd.line([(20, yy), (W - 20, yy)], fill=(0, 0, 0, 42))
    im = Image.alpha_composite(im, scan)
    im.save(PROPS_DIR / "prop_c2_relay_drum.png", "PNG")

    # 7A. Açılmamış Beyaz Zarf ("Nevin'e — 00:17")
    im = make_vertical_gradient(W, H, (18, 12, 28, 255), (10, 7, 18, 255))
    env = make_vertical_gradient(660, 332, (245, 240, 228, 255), (226, 218, 200, 255))
    ed = ImageDraw.Draw(env)
    ew, eh = env.size
    ed.rectangle([4, 4, ew - 5, eh - 5], outline=(188, 176, 154, 255), width=2)
    # Envelope flap folds
    ed.polygon([(4, 4), (ew // 2, 148), (ew - 5, 4)], fill=(236, 229, 214, 255), outline=(188, 176, 154, 255))
    ed.line([(4, eh - 5), (242, 118)], fill=(198, 186, 166, 255), width=2)
    ed.line([(ew - 5, eh - 5), (ew - 242, 118)], fill=(198, 186, 166, 255), width=2)
    # Small brass-gold wax dot seal (intact, unopened!)
    ed.ellipse([ew // 2 - 22, 126, ew // 2 + 22, 170], fill=(162, 54, 68, 255), outline=(112, 34, 44, 255), width=3)
    ed.text((ew // 2, 148), "17", fill=(246, 218, 160, 255), font=font("DisplaySerif-Bold.ttf", 18), anchor="mm")
    # Pencil handwriting
    ed.text((ew // 2, 224), "Nevin'e — 00:17", fill=(54, 46, 52, 255), font=font("DisplaySerif-Italic.ttf", 40), anchor="mm")
    ed.text((ew // 2, 276), "(Hiç açılmamış — 17 yıldır sahibini bekliyor.)", fill=(124, 110, 96, 255), font=font("LabelMono.ttf", 14), anchor="mm")
    env = add_grain(env, strength=10, seed=107)
    im.alpha_composite(env.rotate(-1.1, expand=True, resample=Image.BICUBIC), (84, 38))
    im.save(PROPS_DIR / "prop_c2_white_envelope.png", "PNG")

    # 7B. Açılmış Mektup (Final A / Rıfat Usta'nın Veda Mektubu — Kodla Çizilen Özel CG Kartı!)
    im = make_vertical_gradient(W, H, (16, 11, 24, 255), (10, 7, 18, 255))
    ltr = make_vertical_gradient(720, 364, (244, 236, 218, 255), (226, 212, 184, 255))
    ld = ImageDraw.Draw(ltr)
    ld.rectangle([16, 16, 703, 347], outline=(176, 152, 118, 255), width=2)
    for yy in range(74, 326, 36):
        ld.line([(42, yy), (678, yy)], fill=(214, 198, 172, 255), width=1)
    ld.text((46, 34), "00:17 — NEVİN'E", fill=(138, 48, 58, 255), font=font("LabelMono.ttf", 16))
    f_l = font("DisplaySerif-Italic.ttf", 25)
    ld.text((46, 82), "“Kızım, geçidi seni tutmak için değil, gözlerine bakıp", fill=(46, 38, 36, 255), font=f_l)
    ld.text((46, 118), "uğurlamak için durdurmaya çalıştım. Gideceğini biliyordum.", fill=(46, 38, 36, 255), font=f_l)
    ld.text((46, 154), "Bu dükkânın borcu da sessizliği de senin yükün değildi.", fill=(46, 38, 36, 255), font=f_l)
    ld.text((46, 190), "İstersen git, istersen bir gün dön — ama sakın beni", fill=(46, 38, 36, 255), font=f_l)
    ld.text((46, 226), "sana kırgın sanarak yürüme. Yolun açık olsun.”", fill=(46, 38, 36, 255), font=f_l)
    ld.text((666, 294), "— Baban, Rıfat", fill=(86, 64, 46, 255), font=font("DisplaySerif-Bold.ttf", 24), anchor="rm")
    ltr = add_grain(ltr, strength=11, seed=108)
    im.alpha_composite(ltr, (60, 28))
    im.save(PROPS_DIR / "prop_c2_letter_open.png", "PNG")

    print("Built all 7 Chapter 02 code-rendered mystery props + opened letter + live gear wheels!")


# ============================================================================
# 4. CHAPTER 02 ATMOSPHERIC FX OVERLAYS (MORNING SUNBEAMS & DUSK AMBER)
# ============================================================================
def build_ch02_fx():
    W, H = 960, 540
    # Morning cool-gold diagonal sunbeams
    sun = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sun)
    sd.polygon([(60, 0), (260, 0), (580, H), (320, H)], fill=(238, 232, 212, 34))
    sd.polygon([(380, 0), (520, 0), (840, H), (640, H)], fill=(198, 224, 240, 28))
    sun = sun.filter(ImageFilter.GaussianBlur(30)).resize((1920, 1080), Image.BILINEAR)
    sun.save(FX_DIR / "fx_morning_sunbeams.png", "PNG")

    # Warm twilight dusk bleed
    dusk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dusk)
    dd.ellipse([-120, -40, 620, 420], fill=(232, 152, 92, 36))
    dd.ellipse([480, 80, 1080, 540], fill=(116, 92, 168, 38))
    dusk = dusk.filter(ImageFilter.GaussianBlur(44)).resize((1920, 1080), Image.BILINEAR)
    dusk.save(FX_DIR / "fx_dusk_amber.png", "PNG")
    print("Built fx_morning_sunbeams.png and fx_dusk_amber.png")


def main():
    slice_option1_sheet()
    build_daylight_variants()
    build_ch02_props()
    build_ch02_fx()


if __name__ == "__main__":
    main()
