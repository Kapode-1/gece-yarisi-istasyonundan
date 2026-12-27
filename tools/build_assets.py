#!/usr/bin/env python3
"""
Gece Yarısı İstasyonundan — Quota-Saving Asset Builder (Ren'Py PC & Mobile)

Slices the 3 master gothic-anime contact sheets into:
  - 4 transparent RGBA anime character sprites (game/images/characters/*.png)
  - 9 crisp 1920x1080 gothic-cathedral station backgrounds (game/images/bg/*.webp)
  - Procedural particle sprites (golden motes, crimson petals, rain streaks)
  - Inspect reticle icons & application icon (PC/Android)
  - Bundled Turkish-complete TTF fonts (game/fonts/)
"""
import math
import os
import shutil
from collections import deque
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

BRAIN = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/6bedb761-dbc3-4fb0-ae2c-50d00a03cfb1"
ROOT = "/home/antigravity/gece-yarisi-istasyonundan"
OUT_BG = os.path.join(ROOT, "game", "images", "bg")
OUT_CHAR = os.path.join(ROOT, "game", "images", "characters")
OUT_UI = os.path.join(ROOT, "game", "images", "ui")
OUT_GUI = os.path.join(ROOT, "game", "gui")
OUT_FONTS = os.path.join(ROOT, "game", "fonts")

for d in (OUT_BG, OUT_CHAR, OUT_UI, OUT_GUI, OUT_FONTS):
    os.makedirs(d, exist_ok=True)


def extract_clean_anime_sprite(quad_img: Image.Image, dst_path: str, target_h: int = 920) -> None:
    """Extracts a halo-free transparent RGBA anime sprite from a pure-white quadrant."""
    img = quad_img.convert("RGBA")
    w, h = img.size
    px = img.load()

    def is_white_bg(r: int, g: int, b: int) -> bool:
        return min(r, g, b) >= 230 and (max(r, g, b) - min(r, g, b)) <= 22

    # 1. Exterior border flood-fill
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

    # 2. Clean enclosed white background gaps between hair/collar while strictly protecting ONLY the eye region
    visited = [[False] * w for _ in range(h)]
    face_x0, face_x1 = int(w * 0.39), int(w * 0.61)
    face_y0, face_y1 = int(h * 0.22), int(h * 0.38)

    for y in range(h):
        for x in range(w):
            if bg[y][x] or visited[y][x]:
                continue
            if face_x0 <= x <= face_x1 and face_y0 <= y <= face_y1:
                continue
            r, g, b, _ = px[x, y]
            if min(r, g, b) >= 242 and (max(r, g, b) - min(r, g, b)) <= 16:
                comp = []
                pq = deque([(x, y)])
                visited[y][x] = True
                touches_face = False
                while pq:
                    cx, cy = pq.popleft()
                    comp.append((cx, cy))
                    if face_x0 <= cx <= face_x1 and face_y0 <= cy <= face_y1:
                        touches_face = True
                    for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                        if 0 <= nx < w and 0 <= ny < h and not bg[ny][nx] and not visited[ny][nx]:
                            nr, ng, nb, _ = px[nx, ny]
                            if min(nr, ng, nb) >= 225 and (max(nr, ng, nb) - min(nr, ng, nb)) <= 22:
                                visited[ny][nx] = True
                                pq.append((nx, ny))
                if not touches_face and len(comp) < (w * h * 0.04):
                    for cx, cy in comp:
                        bg[cy][cx] = True

    # 3. Distance transform for soft 2px anti-aliased edge + white-bleed decontamination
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
        if cd >= 4:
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
                if lum > 170:
                    alpha_f = max(0.0, min(0.8, (238.0 - lum) / 135.0))
                    if alpha_f < 0.08:
                        px[x, y] = (0, 0, 0, 0)
                    else:
                        nr = int(max(0, min(255, (r - (1.0 - alpha_f) * 255.0) / alpha_f * 0.82)))
                        ng = int(max(0, min(255, (g - (1.0 - alpha_f) * 255.0) / alpha_f * 0.82)))
                        nb = int(max(0, min(255, (b - (1.0 - alpha_f) * 255.0) / alpha_f * 0.82)))
                        px[x, y] = (nr, ng, nb, int(alpha_f * 255))
                else:
                    px[x, y] = (int(r * 0.9), int(g * 0.9), int(b * 0.9), 228)
            elif d == 2:
                lum = 0.299 * r + 0.587 * g + 0.114 * b
                sat = max(r, g, b) - min(r, g, b)
                if lum > 205 and sat < 24:
                    alpha_f = max(0.0, min(1.0, (244.0 - lum) / 100.0))
                    if alpha_f < 0.08:
                        px[x, y] = (0, 0, 0, 0)
                    else:
                        nr = int(max(0, min(255, (r - (1.0 - alpha_f) * 255.0) / alpha_f * 0.9)))
                        ng = int(max(0, min(255, (g - (1.0 - alpha_f) * 255.0) / alpha_f * 0.9)))
                        nb = int(max(0, min(255, (b - (1.0 - alpha_f) * 255.0) / alpha_f * 0.9)))
                        px[x, y] = (nr, ng, nb, int(alpha_f * 255))

    # 4. Tight bounding box crop with comfortable horizontal padding
    bbox = img.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        pad_x = 24
        pad_top = 18
        x0 = max(0, x0 - pad_x)
        x1 = min(w, x1 + pad_x)
        y0 = max(0, y0 - pad_top)
        img = img.crop((x0, y0, x1, y1))

    # 5. Upscale cleanly to target Ren'Py sprite height (Lanczos + very gentle crispness)
    cw, ch = img.size
    scale = target_h / float(ch)
    nw = int(round(cw * scale))
    img = img.resize((nw, target_h), Image.Resampling.LANCZOS)

    # Gentle bottom 4% alpha fade so sprites rest smoothly behind Ren'Py dialogue box
    px2 = img.load()
    fade_h = int(target_h * 0.04)
    for y in range(target_h - fade_h, target_h):
        t = (target_h - 1 - y) / float(max(1, fade_h))
        for x in range(nw):
            r, g, b, a = px2[x, y]
            if a > 0:
                px2[x, y] = (r, g, b, int(a * t))

    img.save(dst_path, "PNG", optimize=True)
    print(f"Sprite {os.path.basename(dst_path)}: {img.size}, {os.path.getsize(dst_path)//1024} KB")


# ---------------------------------------------------------------------------
# 1. Slice 4 Gothic-Anime Character Sprites from Sheet 1
# ---------------------------------------------------------------------------
char_sheet = Image.open(os.path.join(BRAIN, "ms_gothic_chars_2x2_1798332285284.jpg")).convert("RGB")
cw, ch = char_sheet.size
mx, my = cw // 2, ch // 2

char_quads = [
    ("deniz.png", char_sheet.crop((0, 0, mx, my)), 920),
    ("eylul.png", char_sheet.crop((mx, 0, cw, my)), 870),
    ("kemal.png", char_sheet.crop((0, my, mx, ch)), 910),
    ("arda.png", char_sheet.crop((mx, my, cw, ch)), 890),
]

for fname, qimg, th in char_quads:
    extract_clean_anime_sprite(qimg, os.path.join(OUT_CHAR, fname), target_h=th)


# ---------------------------------------------------------------------------
# 2. Slice 8 Gothic-Anime Backgrounds + Derive 9th (Son Tren) at 1920x1080 WebP
# ---------------------------------------------------------------------------
def save_hd_scene(crop_img: Image.Image, dst_name: str, enhance_contrast: float = 1.04) -> Image.Image:
    # Subtle Lanczos upscale + unsharp mask for sharp 1920x1080 Ren'Py presentation
    hd = crop_img.convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    hd = hd.filter(ImageFilter.UnsharpMask(radius=1.1, percent=65, threshold=3))
    if enhance_contrast != 1.0:
        hd = ImageEnhance.Contrast(hd).enhance(enhance_contrast)
    dst = os.path.join(OUT_BG, dst_name)
    hd.save(dst, "WEBP", quality=88, method=6)
    print(f"Scene {dst_name}: {hd.size}, {os.path.getsize(dst)//1024} KB")
    return hd


def slice_2x2_sheet(path: str, names: tuple[str, str, str, str]) -> dict[str, Image.Image]:
    sheet = Image.open(path).convert("RGB")
    w, h = sheet.size
    hx, hy = w // 2, h // 2
    seam = 4  # Trim center seam to prevent neighbor bleed
    crops = [
        sheet.crop((0, 0, hx - seam, hy - seam)),
        sheet.crop((hx + seam, 0, w, hy - seam)),
        sheet.crop((0, hy + seam, hx - seam, h)),
        sheet.crop((hx + seam, hy + seam, w, h)),
    ]
    out = {}
    for name, c in zip(names, crops):
        out[name] = save_hd_scene(c, name)
    return out


slice_2x2_sheet(
    os.path.join(BRAIN, "ms_gothic_scenes_a_2x2_1798332284986.jpg"),
    ("bg_rainy_city.webp", "bg_station_gate.webp", "bg_archive_room.webp", "bg_control_room.webp"),
)

scenes_b = slice_2x2_sheet(
    os.path.join(BRAIN, "ms_gothic_scenes_b_2x2_1798332351101.jpg"),
    ("bg_waiting_hall.webp", "bg_platform_1.webp", "bg_platform_2.webp", "bg_platform_3.webp"),
)

# Derive 9th scene (bg_last_train.webp) as a dramatic close-focal arrival composition of the midnight train
p3 = scenes_b["bg_platform_3.webp"]
# Focus tighter on the glowing golden-cyan train emerging under the gothic arch
last_train_crop = p3.crop((280, 120, 1920, 1042))
last_train_hd = last_train_crop.resize((1920, 1080), Image.Resampling.LANCZOS)
last_train_hd = ImageEnhance.Color(last_train_hd).enhance(1.08)
last_train_hd.save(os.path.join(OUT_BG, "bg_last_train.webp"), "WEBP", quality=88, method=6)
print(f"Scene bg_last_train.webp: {last_train_hd.size}, {os.path.getsize(os.path.join(OUT_BG, 'bg_last_train.webp'))//1024} KB")


# ---------------------------------------------------------------------------
# 3. Procedural Particle Sprites, Inspect Reticles & App Icon (Zero Quota)
# ---------------------------------------------------------------------------
# Golden luminous light mote
mote = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
mpx = mote.load()
for y in range(32):
    for x in range(32):
        d = math.hypot(x - 15.5, y - 15.5) / 15.5
        if d < 1.0:
            glow = (1.0 - d) ** 2.2
            core = max(0.0, 1.0 - d * 2.8) ** 2
            r = int(min(255, 244 * glow + 255 * core))
            g = int(min(255, 208 * glow + 245 * core))
            b = int(min(255, 138 * glow + 210 * core))
            a = int(min(255, (glow * 0.85 + core * 0.6) * 255))
            mpx[x, y] = (r, g, b, a)
mote.save(os.path.join(OUT_UI, "particle_mote.png"))

# Delicate crimson rose petal (matching user's gothic-station screenshot!)
petal = Image.new("RGBA", (36, 28), (0, 0, 0, 0))
pd = ImageDraw.Draw(petal)
pd.polygon([(4, 15), (12, 4), (26, 6), (33, 14), (24, 24), (10, 22)], fill=(176, 36, 62, 215))
pd.ellipse([10, 8, 26, 20], fill=(214, 58, 86, 170))
petal = petal.filter(ImageFilter.GaussianBlur(0.8))
petal.save(os.path.join(OUT_UI, "particle_petal.png"))

# Fine diagonal silver-cyan rain streak
rain = Image.new("RGBA", (18, 96), (0, 0, 0, 0))
rd = ImageDraw.Draw(rain)
rd.line([(14, 4), (4, 92)], fill=(190, 214, 240, 110), width=2)
rain = rain.filter(ImageFilter.GaussianBlur(0.6))
rain.save(os.path.join(OUT_UI, "particle_rain.png"))

# Gothic Inspect Reticle Icons (64x64 touch-friendly rings)
def make_reticle(rgb: tuple[int, int, int], filled_alpha: int, dashed: bool, fname: str) -> None:
    ic = Image.new("RGBA", (72, 72), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ic)
    r, g, b = rgb
    dr.ellipse([6, 6, 66, 66], fill=(16, 10, 24, filled_alpha), outline=(r, g, b, 230), width=3)
    dr.ellipse([15, 15, 57, 57], outline=(r, g, b, 130), width=1)
    if dashed:
        # Clean checkmark inside
        dr.line([(24, 37), (33, 46), (48, 27)], fill=(r, g, b, 240), width=4)
    else:
        dr.ellipse([28, 28, 44, 44], fill=(r, g, b, 245))
    ic.save(os.path.join(OUT_UI, fname))

make_reticle((244, 208, 138), 165, False, "hotspot_amber.png")
make_reticle((255, 226, 154), 215, False, "hotspot_amber_hover.png")
make_reticle((154, 202, 222), 165, False, "hotspot_cyan.png")
make_reticle((194, 232, 248), 215, False, "hotspot_cyan_hover.png")
make_reticle((198, 178, 138), 150, True, "hotspot_done.png")

# App Window & Android Icon (256x256 gothic twilight plum + golden clock frame)
icon = Image.new("RGBA", (256, 256), (16, 10, 24, 255))
idr = ImageDraw.Draw(icon)
for rad in range(120, 0, -2):
    t = 1.0 - (rad / 120.0)
    col = (int(16 + 34 * t), int(10 + 24 * t), int(24 + 54 * t), 255)
    idr.ellipse([128 - rad, 128 - rad, 128 + rad, 128 + rad], fill=col)
idr.ellipse([28, 28, 228, 228], outline=(244, 208, 138, 240), width=6)
idr.ellipse([42, 42, 214, 214], outline=(154, 202, 222, 160), width=2)
# Clock hands pointing to 00:17!
idr.line([(128, 128), (128, 66)], fill=(244, 208, 138, 255), width=7)
angle_17 = math.radians(17 * 6 - 90)
idr.line(
    [(128, 128), (int(128 + 72 * math.cos(angle_17)), int(128 + 72 * math.sin(angle_17)))],
    fill=(255, 240, 218, 255),
    width=5,
)
idr.ellipse([118, 118, 138, 138], fill=(244, 208, 138, 255))
icon.save(os.path.join(OUT_GUI, "window_icon.png"))


# ---------------------------------------------------------------------------
# 4. Bundle Turkish-Complete System Fonts into game/fonts/
# ---------------------------------------------------------------------------
font_copies = [
    ("/usr/share/fonts/truetype/freefont/FreeSerif.ttf", "DisplaySerif.ttf"),
    ("/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf", "DisplaySerif-Bold.ttf"),
    ("/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf", "DisplaySerif-Italic.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "BodySans.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "BodySans-Bold.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "LabelMono.ttf"),
]
for src, dst in font_copies:
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(OUT_FONTS, dst))
print("Bundled Turkish-complete fonts into game/fonts/")


# ---------------------------------------------------------------------------
# 5. Composite Visual Preview for QA (Waiting Hall + Deniz + Eylül + Gothic UI)
# ---------------------------------------------------------------------------
bg_prev = Image.open(os.path.join(OUT_BG, "bg_waiting_hall.webp")).convert("RGBA")
sp_deniz = Image.open(os.path.join(OUT_CHAR, "deniz.png")).convert("RGBA")
sp_eylul = Image.open(os.path.join(OUT_CHAR, "eylul.png")).convert("RGBA")
# Mirror Eylül gently on the right so they face each other
sp_eylul = sp_eylul.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
# Subtle dim on passive Deniz (brightness 0.72) while Eylül is active speaker
sp_deniz_dim = ImageEnhance.Brightness(sp_deniz).enhance(0.72)

bg_prev.alpha_composite(sp_deniz_dim, (220, 1080 - sp_deniz_dim.height))
bg_prev.alpha_composite(sp_eylul, (1920 - sp_eylul.width - 220, 1080 - sp_eylul.height))

# Overlay subtle gothic dialogue box mockup at bottom to verify framing
overlay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([140, 770, 1780, 1040], radius=14, fill=(16, 10, 26, 222), outline=(244, 208, 138, 140), width=2)
od.rounded_rectangle([176, 742, 390, 792], radius=8, fill=(28, 19, 44, 245), outline=(154, 202, 222, 180), width=2)
bg_prev = Image.alpha_composite(bg_prev, overlay)
bg_prev.convert("RGB").save(os.path.join(BRAIN, "renpy_gothic_preview_scene03.jpg"), quality=88)

# Also create a 4-character lineup QA sheet over Platform 2 so we inspect ALL 4 cutouts
p2_prev = Image.open(os.path.join(OUT_BG, "bg_platform_2.webp")).convert("RGBA")
for idx, name in enumerate(["deniz.png", "eylul.png", "kemal.png", "arda.png"]):
    sp = Image.open(os.path.join(OUT_CHAR, name)).convert("RGBA")
    sp.thumbnail((460, 720), Image.Resampling.LANCZOS)
    px_x = 80 + idx * 450
    p2_prev.alpha_composite(sp, (px_x, 1080 - sp.height))
p2_prev.convert("RGB").save(os.path.join(BRAIN, "renpy_gothic_preview_cast.jpg"), quality=88)

print("ALL GOTHIC-ANIME REN'PY ASSETS BUILT SUCCESSFULLY!")
