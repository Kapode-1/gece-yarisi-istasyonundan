#!/usr/bin/env python3
"""
Build all Chapter 03 (00:19 / Peron 3'ün Ötesi — Season 1 Finale) assets:
- 1 batched 2x2 AI sheet -> rasim.png (transparent RGBA) + 3 HD 1920x1080 WebP BGs
- 0-quota procedural dawn scene (bg_c3_dawn_station.webp) + fx_dawn_glow.png
- 7 high-res 0-quota code-rendered Chapter 03 mystery props (game/images/props/prop_c3_*.png)
- Contact sheet preview for visual QA (ch03_preview_props_code.jpg)
"""

import math
from collections import deque
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
ART = Path(os.environ.get("MS_ARTIFACTS_DIR", str(Path(__file__).resolve().parent.parent / "artifacts")))
SHEET = ART / "ms_ch03_option1_2x2_1798341239343.jpg"

F_SERIF = str(GAME / "fonts" / "DisplaySerif.ttf")
F_ITALIC = str(GAME / "fonts" / "DisplaySerif-Italic.ttf")
F_SANS = str(GAME / "fonts" / "BodySans.ttf")
F_MONO = str(GAME / "fonts" / "LabelMono.ttf")


def slice_and_build_rasim_and_bgs():
    im = Image.open(SHEET).convert("RGB")
    w, h = im.size
    mx, my = w // 2, h // 2
    pad = max(8, int(w * 0.007))

    # 4 clean quadrants avoiding center divider lines
    q_tl = im.crop((0, 0, mx - pad, my - pad))
    q_tr = im.crop((mx + pad, 0, w, my - pad))
    q_bl = im.crop((0, my + pad, mx - pad, h))
    q_br = im.crop((mx + pad, my + pad, w, h))

    # --- 1. Rasim Usta transparent RGBA sprite ---
    rgba = q_tl.convert("RGBA")
    rw, rh = rgba.size
    px = rgba.load()

    def is_bg_pixel(r, g, b):
        return r > 228 and g > 228 and b > 228 and (max(r, g, b) - min(r, g, b)) < 24

    def is_protected(x, y):
        # Rasim's cap, face, ears, white beard, and navy sweater are fully enclosed by dark ink lines
        return False

    visited = [[False] * rw for _ in range(rh)]
    bg_mask = [[False] * rw for _ in range(rh)]
    q = deque()

    for x in range(rw):
        for y in (0, rh - 1):
            r, g, b, _ = px[x, y]
            if is_bg_pixel(r, g, b):
                visited[y][x] = True
                bg_mask[y][x] = True
                q.append((x, y))
    for y in range(rh):
        for x in (0, rw - 1):
            r, g, b, _ = px[x, y]
            if not visited[y][x] and is_bg_pixel(r, g, b):
                visited[y][x] = True
                bg_mask[y][x] = True
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < rw and 0 <= ny < rh and not visited[ny][nx]:
                if is_protected(nx, ny):
                    visited[ny][nx] = True
                    continue
                r, g, b, _ = px[nx, ny]
                if is_bg_pixel(r, g, b):
                    visited[ny][nx] = True
                    bg_mask[ny][nx] = True
                    q.append((nx, ny))

    # Apply mask + 1px soft edge anti-fringe
    for y in range(rh):
        for x in range(rw):
            if bg_mask[y][x]:
                px[x, y] = (0, 0, 0, 0)
            else:
                r, g, b, a = px[x, y]
                near_bg = False
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rw and 0 <= ny < rh and bg_mask[ny][nx]:
                        near_bg = True
                        break
                if near_bg and r > 205 and g > 205 and b > 205:
                    lum = (r + g + b) / 3.0
                    new_a = max(0, min(255, int((242 - lum) * 5.2)))
                    px[x, y] = (int(r * 0.72), int(g * 0.72), int(b * 0.76), new_a)

    # Trim transparent bounding box with small breathing pad
    bbox = rgba.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        x0 = max(0, x0 - 12)
        y0 = max(0, y0 - 12)
        x1 = min(rw, x1 + 12)
        y1 = min(rh, y1 + 2)
        rgba = rgba.crop((x0, y0, x1, y1))

    # Normalize sprite height to ~900px matching cast scale
    target_h = 900
    scale = target_h / rgba.height
    rgba = rgba.resize((int(rgba.width * scale), target_h), Image.LANCZOS)
    out_rasim = GAME / "images" / "characters" / "rasim.png"
    rgba.save(out_rasim, optimize=True)
    print(f"Saved {out_rasim} ({rgba.size})")

    # --- 2. Three HD 1920x1080 WebP backgrounds ---
    bg_dir = GAME / "images" / "bg"
    for crop_im, fname in [
        (q_tr, "bg_c3_clock_tower.webp"),
        (q_bl, "bg_c3_signal_box.webp"),
        (q_br, "bg_c3_coastal_pier.webp"),
    ]:
        # Cleanly upscale to exact 1920x1080 with slight unsharp crispness
        hd = crop_im.resize((1920, 1080), Image.LANCZOS)
        hd = hd.filter(ImageFilter.UnsharpMask(radius=1.1, percent=65, threshold=3))
        out_p = bg_dir / fname
        hd.save(out_p, "WEBP", quality=92, method=6)
        print(f"Saved {out_p} ({hd.size})")


def build_dawn_station_and_fx():
    """0-quota golden-rose dawn version of the station gate + volumetric dawn light overlay."""
    src = Image.open(GAME / "images" / "bg" / "bg_station_gate.webp").convert("RGB")
    r, g, b = src.split()

    # Warm golden-rose sunrise grading: lift reds & mids warmly, soften midnight indigo
    r2 = r.point(lambda p: min(255, int(p * 1.24 + 34)))
    g2 = g.point(lambda p: min(255, int(p * 1.13 + 22)))
    b2 = b.point(lambda p: min(255, int(p * 0.96 + 18)))
    graded = Image.merge("RGB", (r2, g2, b2))
    graded = ImageEnhance.Brightness(graded).enhance(1.16)
    graded = ImageEnhance.Contrast(graded).enhance(1.04)

    # Layer warm peach-gold sunrise haze & diagonal sunbeams streaming through the gothic arches
    base = graded.convert("RGBA")
    dawn_overlay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    od = ImageDraw.Draw(dawn_overlay)

    # Soft upper-left to center golden sunrise gradient band
    for y in range(0, 720, 4):
        t = 1.0 - (y / 720.0)
        a = int(68 * (t ** 1.7))
        od.rectangle((0, y, 1920, y + 4), fill=(255, 194, 132, a))

    # Diagonal warm dawn shafts
    beams = [
        [(180, 0), (540, 0), (1120, 1080), (660, 1080), (255, 214, 152, 46)],
        [(640, 0), (960, 0), (1540, 1080), (1120, 1080), (255, 196, 146, 38)],
        [(1180, 0), (1440, 0), (1920, 960), (1600, 1080), (248, 178, 142, 34)],
    ]
    for pts in beams:
        od.polygon(pts[:4], fill=pts[4])

    dawn_overlay = dawn_overlay.filter(ImageFilter.GaussianBlur(radius=38))
    final_dawn = Image.alpha_composite(base, dawn_overlay).convert("RGB")
    out_dawn = GAME / "images" / "bg" / "bg_c3_dawn_station.webp"
    final_dawn.save(out_dawn, "WEBP", quality=92, method=6)
    print(f"Saved {out_dawn} ({final_dawn.size})")

    # fx_dawn_glow.png — reusable translucent dawn bloom overlay
    fx = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fx)
    for rad in range(720, 60, -24):
        t = 1.0 - (rad / 720.0)
        alpha = int(30 * (t ** 1.35))
        fd.ellipse((960 - rad * 1.4, -220 - rad * 0.6, 960 + rad * 1.4, -220 + rad * 1.25), fill=(255, 206, 146, alpha))
    for pts in [
        [(260, 0), (580, 0), (1180, 1080), (760, 1080), (255, 224, 168, 28)],
        [(840, 0), (1160, 0), (1760, 1080), (1320, 1080), (255, 194, 148, 24)],
    ]:
        fd.polygon(pts[:4], fill=pts[4])
    fx = fx.filter(ImageFilter.GaussianBlur(radius=42))
    out_fx = GAME / "images" / "fx" / "fx_dawn_glow.png"
    fx.save(out_fx, optimize=True)
    print(f"Saved {out_fx}")


def _prop_base(w=780, h=480):
    img = Image.new("RGBA", (w, h), (11, 7, 18, 255))
    d = ImageDraw.Draw(img)
    # Subtle gothic brass outer frame
    d.rectangle((10, 10, w - 11, h - 11), outline=(146, 114, 66, 255), width=2)
    d.rectangle((16, 16, w - 17, h - 17), outline=(58, 42, 82, 255), width=1)
    return img, d


def build_ch03_props():
    pdir = GAME / "images" / "props"
    pdir.mkdir(parents=True, exist_ok=True)

    f_serif_lg = ImageFont.truetype(F_SERIF, 34)
    f_serif_md = ImageFont.truetype(F_SERIF, 26)
    f_serif_sm = ImageFont.truetype(F_SERIF, 21)
    f_ital_md = ImageFont.truetype(F_ITALIC, 23)
    f_ital_sm = ImageFont.truetype(F_ITALIC, 19)
    f_mono_lg = ImageFont.truetype(F_MONO, 24)
    f_mono_md = ImageFont.truetype(F_MONO, 18)
    f_mono_sm = ImageFont.truetype(F_MONO, 15)
    f_sans_sm = ImageFont.truetype(F_SANS, 18)

    # 1. prop_c3_founding_plaque.png — 1966 · 00:17 Cast Brass Founding Plaque
    im, d = _prop_base()
    # Aged bronze/brass plate
    d.rounded_rectangle((68, 56, 712, 424), radius=18, fill=(56, 42, 24, 255), outline=(214, 174, 98, 255), width=4)
    d.rounded_rectangle((84, 72, 696, 408), radius=12, fill=(44, 32, 19, 255), outline=(154, 118, 62, 255), width=2)
    # Four corner brass rivets
    for rx, ry in [(104, 92), (676, 92), (104, 388), (676, 388)]:
        d.ellipse((rx - 10, ry - 10, rx + 10, ry + 10), fill=(184, 144, 78, 255), outline=(244, 212, 138, 255), width=2)
        d.ellipse((rx - 4, ry - 4, rx + 4, ry + 4), fill=(92, 68, 36, 255))
    d.text((228, 102), "DEVLET DEMİRYOLLARI · AÇILIŞ", font=f_mono_md, fill=(214, 180, 112, 255))
    d.line((150, 136, 630, 136), fill=(168, 132, 72, 255), width=2)
    d.text((212, 154), "1966  ·  00:17", font=ImageFont.truetype(F_SERIF, 54), fill=(246, 214, 142, 255))
    d.text((178, 232), "MİMAR HALİT BEY — SAAT KULESİ", font=f_mono_md, fill=(228, 198, 134, 255))
    d.text((134, 274), "“Kıyı vapurundan yürüyen son yolcu yetişsin diye", font=f_ital_md, fill=(232, 216, 182, 255))
    d.text((180, 308), "ilk gece seferi 00:17'ye kuruldu.”", font=f_ital_md, fill=(232, 216, 182, 255))
    d.line((190, 356, 590, 356), fill=(142, 108, 58, 255), width=1)
    d.text((216, 368), "SAAT USTASI: RIFAT A.  ·  DÖKÜM NO: 01", font=f_mono_sm, fill=(192, 162, 104, 255))
    im.save(pdir / "prop_c3_founding_plaque.png", optimize=True)

    # 2. prop_c3_two_tickets.png — Two Blank 00:17 / PERON 03 Tickets side-by-side
    im, d = _prop_base()
    for idx, (tx, ty, tag) in enumerate([(56, 76, "BİLET NO: 0017-A"), (404, 96, "BİLET NO: 0017-B")]):
        tw, th = 318, 308
        # Vintage cream cardboard ticket (opaque alpha=255)
        d.rounded_rectangle((tx, ty, tx + tw, ty + th), radius=10, fill=(236, 224, 198, 255), outline=(176, 144, 94, 255), width=3)
        # Ticket side notches
        d.ellipse((tx - 10, ty + 140, tx + 10, ty + 160), fill=(11, 7, 18, 255))
        d.ellipse((tx + tw - 10, ty + 140, tx + tw + 10, ty + 160), fill=(11, 7, 18, 255))
        # Header band
        d.rectangle((tx + 12, ty + 14, tx + tw - 12, ty + 54), fill=(36, 26, 48, 255))
        d.text((tx + 28, ty + 24), "GECE YARISI GARI", font=f_mono_md, fill=(244, 208, 138, 255))
        d.text((tx + 24, ty + 68), tag, font=f_mono_sm, fill=(118, 86, 54, 255))
        d.text((tx + 24, ty + 96), "SAAT: 00:17", font=f_serif_md, fill=(32, 24, 34, 255))
        d.text((tx + 24, ty + 132), "PERON 03", font=f_mono_lg, fill=(138, 46, 42, 255))
        d.line((tx + 20, ty + 170, tx + tw - 20, ty + 170), fill=(166, 138, 98, 255), width=2)
        d.text((tx + 24, ty + 184), "VARIŞ YERİ:", font=f_mono_sm, fill=(104, 84, 62, 255))
        d.rectangle((tx + 24, ty + 208, tx + tw - 24, ty + 242), fill=(224, 210, 182, 255), outline=(156, 126, 86, 255), width=1)
        d.text((tx + 40, ty + 216), "« GİTMEDİĞİN YER »", font=f_mono_sm, fill=(46, 74, 88, 255))
        d.text((tx + 24, ty + 258), "İki kişilik geçiş onaylı", font=f_ital_sm, fill=(78, 58, 44, 255))
    d.text((104, 422), "ARKA YÜZ: “Emanet sahibine ulaştığında kapı iki kişiye açılır.”", font=f_ital_sm, fill=(166, 203, 224, 255))
    im.save(pdir / "prop_c3_two_tickets.png", optimize=True)

    # 3. prop_c3_spur_map.png — Cancelled 1967 Coastal Spur Map (ties flush perpendicular along curved track)
    im, d = _prop_base()
    # Aged parchment chart
    d.rectangle((48, 42, 732, 438), fill=(228, 214, 184, 255), outline=(156, 124, 78, 255), width=3)
    # Sea zone on right side (pre-blended muted slate-blue)
    d.polygon([(505, 45), (729, 45), (729, 435), (460, 435), (485, 290), (520, 175)], fill=(182, 204, 212, 255))
    # Subtle grid lines
    for gx in range(90, 720, 64):
        d.line((gx, 46, gx, 434), fill=(208, 194, 166, 255), width=1)
    for gy in range(86, 430, 64):
        d.line((52, gy, 728, gy), fill=(208, 194, 166, 255), width=1)
    d.text((74, 58), "1966 KIYI UZATMA HATTI — RESMÎ GÜZERGÂH", font=f_mono_md, fill=(44, 34, 28, 255))
    d.line((74, 86, 560, 86), fill=(138, 108, 68, 255), width=2)
    # Main line (Peron 1 & 2) going up-left to right-top
    d.line((96, 168, 430, 146), fill=(72, 62, 54, 255), width=4)
    d.text((104, 128), "PERON 1 & 2 (ANA HAT)", font=f_mono_sm, fill=(78, 64, 52, 255))
    # Platform 3 spur curving down to pier in sea — draw exact perpendicular cross-ties along every segment
    spur_pts = [(130, 166), (220, 218), (336, 268), (470, 304), (586, 304)]
    for (x0, y0), (x1, y1) in zip(spur_pts[:-1], spur_pts[1:]):
        seg_len = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / seg_len, (y1 - y0) / seg_len
        nx, ny = -uy, ux  # perpendicular normal
        steps = max(2, int(seg_len // 22))
        for s_idx in range(1, steps):
            t = s_idx / float(steps)
            px = x0 + (x1 - x0) * t
            py = y0 + (y1 - y0) * t
            d.line((px - nx * 8, py - ny * 8, px + nx * 8, py + ny * 8), fill=(116, 46, 40, 255), width=2)
    d.line(spur_pts, fill=(146, 44, 42, 255), width=5)
    # Nodes
    nodes = [
        (130, 166, "ANA GAR", (42, 32, 28, 255), 84, 186),
        (336, 268, "ESKİ MAKAS KULÜBESİ", (42, 32, 28, 255), 220, 294),
        (586, 304, "KIYI FENERİ İSKELESİ", (138, 38, 36, 255), 488, 326),
    ]
    for nx, ny, nlbl, ncol, lx, ly in nodes:
        d.ellipse((nx - 10, ny - 10, nx + 10, ny + 10), fill=(244, 232, 206, 255), outline=ncol, width=4)
        d.text((lx, ly), nlbl, font=f_mono_sm, fill=ncol)
    # Red cancellation stamp
    d.rounded_rectangle((464, 96, 706, 168), radius=6, fill=(224, 198, 186, 255), outline=(156, 42, 38, 255), width=3)
    d.text((484, 108), "İPTAL EDİLDİ · 1967", font=f_mono_md, fill=(156, 42, 38, 255))
    d.text((494, 136), "“GİTMEDİĞİN YER”", font=f_mono_sm, fill=(122, 36, 34, 255))
    d.text((74, 388), "Not: Raylar iskele taşında biter; deniz feneri 400m ileridedir.", font=f_ital_sm, fill=(76, 58, 44, 255))
    im.save(pdir / "prop_c3_spur_map.png", optimize=True)

    # 4. prop_c3_escapement_pin.png — Straightened 17th Tooth on 60-Tooth Gear & Escapement Diagram
    im, d = _prop_base()
    d.rectangle((48, 42, 732, 438), fill=(26, 20, 34, 255), outline=(188, 150, 86, 255), width=2)
    cx, cy = 232, 246
    # True 60-tooth brass gear wheel (tooth #17 highlighted in silver-cyan!)
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        r_in, r_out = 104, 126
        x1 = cx + math.cos(ang) * r_in
        y1 = cy + math.sin(ang) * r_in
        x2 = cx + math.cos(ang) * r_out
        y2 = cy + math.sin(ang) * r_out
        is_17 = (i == 17)
        col = (146, 224, 236, 255) if is_17 else (214, 174, 96, 255)
        d.line((x1, y1, x2, y2), fill=col, width=5 if is_17 else 3)
    # Callout ring on straightened 17th tooth
    ang17 = math.radians(17 * 6 - 90)
    t17x, t17y = cx + math.cos(ang17) * 124, cy + math.sin(ang17) * 124
    d.ellipse((t17x - 13, t17y - 13, t17x + 13, t17y + 13), outline=(146, 224, 236, 255), width=2)
    d.ellipse((cx - 105, cy - 105, cx + 105, cy + 105), fill=(48, 36, 24, 255), outline=(224, 186, 108, 255), width=4)
    # 5 interior gothic gear spokes
    for sp in range(5):
        a = math.radians(sp * 72 - 90)
        d.line((cx, cy, cx + math.cos(a) * 102, cy + math.sin(a) * 102), fill=(186, 148, 82, 255), width=6)
    d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill=(26, 20, 34, 255), outline=(186, 148, 82, 255), width=3)
    d.text((cx, cy), "60 DİŞ", font=f_mono_sm, fill=(244, 208, 138, 255), anchor="mm")
    # Escapement anchor arm above gear
    d.line((cx - 64, cy - 134, cx, cy - 160), fill=(238, 204, 132, 255), width=6)
    d.line((cx + 64, cy - 134, cx, cy - 160), fill=(238, 204, 132, 255), width=6)
    d.ellipse((cx - 10, cy - 170, cx + 10, cy - 150), fill=(244, 212, 138, 255))
    # Technical notes on right
    d.text((402, 72), "SAAT KULESİ · EŞAPMAN", font=f_mono_md, fill=(244, 208, 138, 255))
    d.line((402, 102, 706, 102), fill=(138, 108, 62, 255), width=2)
    d.text((402, 122), "17. DİŞ DURUMU:", font=f_mono_sm, fill=(166, 203, 224, 255))
    d.text((402, 146), "Eğiklik giderildi · Serbest", font=f_sans_sm, fill=(238, 232, 246, 255))
    d.text((402, 194), "İÇ KASA KAZIMASI:", font=f_mono_sm, fill=(166, 203, 224, 255))
    d.rounded_rectangle((402, 220, 706, 274), radius=6, fill=(44, 32, 24, 255), outline=(204, 166, 94, 255), width=2)
    d.text((430, 236), "1966 · 00:17 · R.U.", font=ImageFont.truetype(F_MONO, 21), fill=(246, 214, 142, 255))
    d.text((402, 304), "“On yedi yıl sonra ilk kez", font=f_ital_sm, fill=(224, 218, 234, 255))
    d.text((402, 330), " zorlamadan 00:18'e geçiyor.”", font=f_ital_sm, fill=(224, 218, 234, 255))
    d.text((402, 382), "NEVİN A. · KUMPAS: 142.0 mm", font=f_mono_sm, fill=(198, 174, 122, 255))
    im.save(pdir / "prop_c3_escapement_pin.png", optimize=True)

    # 5. prop_c3_halit_blueprint.png — Mimar Halit Bey's 1966 Prussian-Blue Blueprint
    im, d = _prop_base()
    d.rectangle((46, 40, 734, 440), fill=(22, 46, 78, 255), outline=(182, 214, 236, 255), width=3)
    d.rectangle((56, 50, 724, 430), outline=(112, 158, 196, 255), width=1)
    # Fine cyan blueprint grid
    for gx in range(88, 720, 44):
        d.line((gx, 52, gx, 428), fill=(32, 64, 102, 255), width=1)
    for gy in range(84, 428, 44):
        d.line((58, gy, 722, gy), fill=(32, 64, 102, 255), width=1)
    d.text((76, 66), "MİMAR HALİT BEY · 1966 KURULUŞ PLANI (OZALİT)", font=f_mono_md, fill=(228, 242, 252, 255))
    d.line((76, 94, 704, 94), fill=(154, 198, 228, 255), width=2)
    # Architectural elevation sketch of gothic arch & ferry timeline
    d.arc((88, 120, 268, 290), 180, 360, fill=(214, 236, 250, 255), width=3)
    d.line((88, 205, 88, 326), fill=(214, 236, 250, 255), width=3)
    d.line((268, 205, 268, 326), fill=(214, 236, 250, 255), width=3)
    d.line((72, 326, 284, 326), fill=(214, 236, 250, 255), width=3)
    d.ellipse((148, 148, 208, 208), outline=(244, 214, 146, 255), width=3)
    d.text((146, 224), "00:17", font=f_mono_md, fill=(244, 214, 146, 255))
    # Right side calculation block
    d.text((318, 120), "GECE SEFERİ SAAT HESABI:", font=f_mono_md, fill=(244, 214, 146, 255))
    d.text((318, 156), "• Son Kıyı Vapuru İnişi :  00:05", font=f_mono_md, fill=(226, 240, 252, 255))
    d.text((318, 190), "• Rıhtım Yokuşu Yürüyüş : +12 dk", font=f_mono_md, fill=(226, 240, 252, 255))
    d.line((318, 224, 686, 224), fill=(154, 198, 228, 255), width=2)
    d.text((318, 238), "= SON TREN KALKIŞI     :  00:17", font=f_mono_md, fill=(246, 216, 146, 255))
    d.text((318, 292), "HAT 03: Kıyı Feneri İskelesi uzatması.", font=f_sans_sm, fill=(204, 228, 244, 255))
    d.text((318, 322), "“Hiçbir yolcu vapurdan inip kapıda kalmasın.”", font=f_ital_sm, fill=(232, 242, 252, 255))
    d.text((318, 384), "ONAY: H. KAYA · SAKLAYAN: RASİM USTA (1967)", font=f_mono_sm, fill=(166, 206, 232, 255))
    im.save(pdir / "prop_c3_halit_blueprint.png", optimize=True)

    # 6. prop_c3_conductor_log.png — Open Platform 3 Conductor Logbook
    im, d = _prop_base()
    # Leather cover border
    d.rounded_rectangle((46, 42, 734, 438), radius=10, fill=(58, 32, 28, 255), outline=(146, 108, 68, 255), width=3)
    # Left & right open pages
    d.rectangle((62, 56, 386, 424), fill=(234, 222, 198, 255), outline=(172, 148, 114, 255), width=2)
    d.rectangle((394, 56, 718, 424), fill=(238, 226, 204, 255), outline=(172, 148, 114, 255), width=2)
    d.rectangle((384, 56, 396, 424), fill=(116, 86, 62, 255))
    # Horizontal ruling lines
    for ly in range(118, 400, 36):
        d.line((78, ly, 372, ly), fill=(208, 194, 168, 255), width=1)
        d.line((410, ly, 704, ly), fill=(208, 194, 168, 255), width=1)
    # Left page
    d.text((80, 74), "PERON 03 · SEYİR DEFTERİ", font=f_mono_md, fill=(54, 38, 30, 255))
    d.text((80, 126), "1966 · 00:17 — Açılış Hattı", font=f_mono_sm, fill=(72, 54, 42, 255))
    d.text((80, 158), "  Yarım kalan kıyı iskelesi.", font=f_ital_sm, fill=(68, 52, 42, 255))
    d.text((80, 202), "17 Yıl Önce · 00:17 — N. A.", font=f_mono_sm, fill=(72, 54, 42, 255))
    d.text((80, 234), "  Açılmamış beyaz zarf kaldı.", font=f_ital_sm, fill=(68, 52, 42, 255))
    d.text((80, 278), "7 Yıl Önce · 00:17 — D. & E.", font=f_mono_sm, fill=(72, 54, 42, 255))
    d.text((80, 310), "  Güney geçidi ikiye böldü.", font=f_ital_sm, fill=(68, 52, 42, 255))
    # Right page
    d.text((412, 74), "BU GECE · 00:17 → 00:18", font=f_mono_md, fill=(138, 44, 40, 255))
    d.text((412, 128), "İki bilet okutuldu.", font=f_ital_md, fill=(38, 30, 34, 255))
    d.text((412, 166), "Varış: Kıyı Feneri İskelesi.", font=f_ital_md, fill=(38, 30, 34, 255))
    d.text((412, 236), "“Bu tren geçmişe dönmez;", font=f_ital_sm, fill=(78, 58, 44, 255))
    d.text((412, 268), " yalnızca rayların bittiği", font=f_ital_sm, fill=(78, 58, 44, 255))
    d.text((412, 300), " yere kadar eşlik eder.”", font=f_ital_sm, fill=(78, 58, 44, 255))
    d.text((412, 368), "SONRA: YOLCU KARARI", font=f_mono_sm, fill=(44, 82, 96, 255))
    im.save(pdir / "prop_c3_conductor_log.png", optimize=True)

    # 7. prop_c3_brass_token.png — 1966 Embossed Brass Founding Token
    im, d = _prop_base()
    cx, cy = 264, 240
    # Octagonal brass token
    pts = []
    for k in range(8):
        ang = math.radians(k * 45 + 22.5)
        pts.append((cx + math.cos(ang) * 148, cy + math.sin(ang) * 148))
    d.polygon(pts, fill=(182, 142, 72, 255), outline=(246, 218, 148, 255))
    pts_in = [(cx + math.cos(math.radians(k * 45 + 22.5)) * 128, cy + math.sin(math.radians(k * 45 + 22.5)) * 128) for k in range(8)]
    d.polygon(pts_in, fill=(138, 104, 52, 255), outline=(228, 192, 118, 255))
    d.ellipse((cx - 88, cy - 88, cx + 88, cy + 88), fill=(112, 82, 38, 255), outline=(244, 212, 138, 255), width=3)
    d.text((cx - 46, cy - 52), "1966", font=f_mono_lg, fill=(248, 224, 162, 255))
    d.text((cx - 56, cy - 12), "00:17", font=f_serif_lg, fill=(252, 232, 178, 255))
    d.text((cx - 48, cy + 36), "PERON 03", font=f_mono_sm, fill=(232, 202, 138, 255))
    # Right side description card
    d.text((442, 98), "KURULUŞ JETONU", font=f_serif_md, fill=(244, 208, 138, 255))
    d.line((442, 136, 712, 136), fill=(154, 118, 66, 255), width=2)
    d.text((442, 158), "Rasim Usta'nın 60 yıl sakladığı", font=f_sans_sm, fill=(232, 226, 242, 255))
    d.text((442, 186), "açılış gecesi hatıra jetonu.", font=f_sans_sm, fill=(232, 226, 242, 255))
    d.text((442, 242), "“Raylar biter ama yol bitmez.”", font=f_ital_sm, fill=(166, 203, 224, 255))
    d.text((442, 304), "SAHİBİ: YOLUNA DEVAM EDEN", font=f_mono_sm, fill=(208, 182, 128, 255))
    d.text((442, 332), "SAAT: 00:17 → 00:18 → 00:19", font=f_mono_sm, fill=(244, 208, 138, 255))
    im.save(pdir / "prop_c3_brass_token.png", optimize=True)

    # 8. prop_clock_dial_0018.png — clean 00:18 golden readout variant for clock_release_modal
    dial_src = Image.open(pdir / "prop_clock_dial.png").convert("RGBA")
    dd = ImageDraw.Draw(dial_src)
    dw, dh = dial_src.size
    # Cleanly cover the inner "00:17" text box with dial interior color and draw glowing gold "00:18"
    bg_sample = dial_src.getpixel((dw // 2, int(dh * 0.68)))
    dd.rectangle((int(dw * 0.36), int(dh * 0.62), int(dw * 0.64), int(dh * 0.72)), fill=bg_sample)
    f_dial = ImageFont.truetype(F_MONO, 24)
    tw_18 = dd.textlength("00:18", font=f_dial)
    dd.text(((dw - tw_18) / 2, int(dh * 0.635)), "00:18", font=f_dial, fill=(244, 208, 138, 255))
    dial_src.save(pdir / "prop_clock_dial_0018.png", optimize=True)

    print("Saved all 7 Chapter 03 props + prop_clock_dial_0018.png cleanly.")

    # Contact sheet preview of all 7 Chapter 03 props for QA & showcase
    sheet = Image.new("RGBA", (1920, 1080), (11, 7, 18, 255))
    sd = ImageDraw.Draw(sheet)
    sd.text((54, 26), "BÖLÜM 03 — 7 ADET %100 KODLA ÇİZİLEN YENİ GİZEM PROP'U (0 GÖRSEL KOTASI)", font=f_serif_lg, fill=(244, 208, 138, 255))
    prop_files = [
        ("prop_c3_founding_plaque.png", "1. 1966 Kuruluş Plaketi"),
        ("prop_c3_two_tickets.png", "2. İki Boş Peron 3 Bileti"),
        ("prop_c3_spur_map.png", "3. İptal Edilen Kıyı Haritası"),
        ("prop_c3_escapement_pin.png", "4. Onarılan 17. Diş & Eşapman"),
        ("prop_c3_halit_blueprint.png", "5. Mimar Halit 1966 Ozaliti"),
        ("prop_c3_conductor_log.png", "6. Peron 3 Seyir Defteri"),
        ("prop_c3_brass_token.png", "7. 1966 Pirinç Kuruluş Jetonu"),
    ]
    # Top row: 4 props (440x270), Bottom row: 3 props centered (540x332)
    for idx in range(4):
        fn, lbl = prop_files[idx]
        pim = Image.open(pdir / fn).convert("RGBA").resize((436, 268), Image.LANCZOS)
        px = 54 + idx * 462
        py = 104
        sheet.alpha_composite(pim, (px, py))
        sd.text((px + 6, py + 278), lbl, font=f_mono_md, fill=(214, 210, 228, 255))
    for idx in range(3):
        fn, lbl = prop_files[4 + idx]
        pim = Image.open(pdir / fn).convert("RGBA").resize((546, 336), Image.LANCZOS)
        px = 112 + idx * 576
        py = 456
        sheet.alpha_composite(pim, (px, py))
        sd.text((px + 6, py + 348), lbl, font=f_mono_md, fill=(214, 210, 228, 255))
    sd.text((54, 960), "Tüm metinler gömülü Türkçe TTF fontlarıyla, sıfır harici görsel kotasıyla üretilmiştir.", font=f_ital_md, fill=(166, 203, 224, 255))
    ART.mkdir(parents=True, exist_ok=True)
    out_sheet = ART / "ch03_preview_props_code.jpg"
    sheet.convert("RGB").save(out_sheet, quality=92)
    print(f"Saved {out_sheet}")


if __name__ == "__main__":
    slice_and_build_rasim_and_bgs()
    build_dawn_station_and_fx()
    build_ch03_props()
