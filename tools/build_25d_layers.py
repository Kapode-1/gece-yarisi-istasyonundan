#!/usr/bin/env python3
"""
Builds VRAM-optimized 2.5D depth cutout layers (1280x720 RGBA WebP) and
art-matched ATL live scene overlays for all 18 scenes of
Gece Yarisi Istasyonundan (Season 1 — 2.5D Cinematic Upgrade).

Pure Pillow implementation (zero numpy/video dependencies).
Strictly uses existing 1920x1080 painted WebP backgrounds + clean feathered
masks and compact 2D/ATL sprites. Zero .webm videos, zero synthetic 3D models.
"""

import math
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
BG_DIR = GAME / "images" / "bg"
OUT_DIR = GAME / "images" / "layers"
OUT_DIR.mkdir(parents=True, exist_ok=True)

LW, LH = 1280, 720  # 56% VRAM reduction vs 1920x1080; scaled zoom=1.5 in Ren'Py


def load_bg(name: str) -> Image.Image:
    return Image.open(BG_DIR / name).convert("RGBA").resize((LW, LH), Image.Resampling.LANCZOS)


def save_webp(im: Image.Image, name: str, quality: int = 86):
    im.save(OUT_DIR / name, format="WEBP", quality=quality, method=5)


def make_side_frame_mask(left_frac=0.22, right_frac=0.22, top_frac=0.0, bottom_frac=0.0, feather=40) -> Image.Image:
    """Creates a feathered architectural framing mask keeping foreground edges (pillars/facades/arches)."""
    mask = Image.new("L", (LW, LH), 0)
    d = ImageDraw.Draw(mask)
    if left_frac > 0:
        d.rectangle([0, 0, int(LW * left_frac), LH], fill=255)
    if right_frac > 0:
        d.rectangle([int(LW * (1.0 - right_frac)), 0, LW, LH], fill=255)
    if top_frac > 0:
        d.rectangle([0, 0, LW, int(LH * top_frac)], fill=255)
    if bottom_frac > 0:
        d.rectangle([0, int(LH * (1.0 - bottom_frac)), LW, LH], fill=255)
    return mask.filter(ImageFilter.GaussianBlur(radius=feather * 0.55))


def extract_fg_layer(bg_name: str, out_name: str, left=0.20, right=0.20, top=0.0, bottom=0.0, feather=44, darken=0.96):
    im = load_bg(bg_name)
    if darken != 1.0:
        rgb = ImageEnhance.Brightness(im.convert("RGB")).enhance(darken)
        im = rgb.convert("RGBA")
    mask = make_side_frame_mask(left, right, top, bottom, feather)
    im.putalpha(mask)
    save_webp(im, out_name, quality=86)


def build_carriage_window_mask():
    """
    Creates l_carriage_mask.webp: exact foreground interior of bg_c2_carriage_interior.webp
    with transparent alpha punched ONLY through the right-hand glass window panes,
    preserving the warm glowing brass table lamp, wooden mullions, and velvet seats!
    """
    im = load_bg("bg_c2_carriage_interior.webp")
    mask = Image.new("L", (LW, LH), 255)
    d = ImageDraw.Draw(mask)

    s = 2.0 / 3.0  # 1920x1080 -> 1280x720
    panes = [
        [(1360 * s, 218 * s), (1810 * s, 114 * s), (1810 * s, 748 * s), (1360 * s, 616 * s)],
        [(1012 * s, 306 * s), (1178 * s, 268 * s), (1178 * s, 578 * s), (1012 * s, 532 * s)],
        [(836 * s, 346 * s), (928 * s, 326 * s), (928 * s, 512 * s), (836 * s, 490 * s)],
    ]
    for poly in panes:
        d.polygon(poly, fill=0)

    mask = mask.filter(ImageFilter.GaussianBlur(3.5))

    # Preserve warm brass table lamp & wooden mullions inside the window cutout
    keep = Image.new("L", (LW, LH), 0)
    im_px = im.load()
    m_px = mask.load()
    k_px = keep.load()
    for y in range(LH):
        for x in range(LW):
            if m_px[x, y] < 235:
                r, g, b, _ = im_px[x, y]
                warm = r - b
                in_lamp = (915 <= x <= 1070) and (295 <= y <= 520)
                if (in_lamp and (warm > 18 or r > 175)) or (warm > 36):
                    k_px[x, y] = 255
    keep = keep.filter(ImageFilter.GaussianBlur(2.2))

    merged = ImageChops.lighter(mask, keep)
    # Subtle 14% translucent glass sheen so window looks like real glass
    merged = merged.point(lambda v: 36 if v < 36 else v)

    out = im.copy()
    out.putalpha(merged)
    save_webp(out, "l_carriage_mask.webp", quality=88)


def build_window_journey_strip():
    """
    Creates l_window_journey_strip.webp (2560x540):
    Art-matched night panorama built directly from our painted backgrounds:
    station platform arches -> misty signal poles -> ivy signal box -> coastal pier & lighthouse.
    """
    W, H = 2560, 540
    strip = Image.new("RGBA", (W, H), (12, 18, 30, 255))

    seg_specs = [
        ("bg_platform_3.webp", 0, 720),
        ("bg_c3_signal_box.webp", 640, 720),
        ("bg_c3_coastal_pier.webp", 1280, 720),
        ("bg_platform_3.webp", 1920, 720),
    ]
    for name, x0, sw in seg_specs:
        src = Image.open(BG_DIR / name).convert("RGBA").resize((sw, H), Image.Resampling.LANCZOS)
        src = ImageEnhance.Brightness(src).enhance(0.88)
        fade_row = Image.new("L", (sw, 1), 255)
        fr_px = fade_row.load()
        edge = int(sw * 0.14)
        for x in range(edge):
            v = int(255 * (x / max(1, edge)))
            fr_px[x, 0] = v
            fr_px[sw - 1 - x, 0] = v
        src.putalpha(fade_row.resize((sw, H), Image.Resampling.NEAREST))
        strip.alpha_composite(src, (x0, 0))

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for px in range(180, W, 320):
        d.rectangle([px, 0, px + 10, H], fill=(12, 10, 20, 165))
        d.ellipse([px - 10, 120, px + 20, 150], fill=(244, 208, 138, 120))
    ov = ov.filter(ImageFilter.GaussianBlur(1.5))
    strip.alpha_composite(ov)
    save_webp(strip.convert("RGB"), "l_window_journey_strip.webp", quality=86)


def build_platform3_train_and_door():
    """
    Extracts l_platform_3_train.webp (approaching locomotive/carriage on left-center)
    and l_platform_3_door.png (sliding brass-trimmed carriage door for s09_ending_untraveled).
    """
    im = load_bg("bg_platform_3.webp")
    mask = Image.new("L", (LW, LH), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([-20, int(LH * 0.20), int(LW * 0.56), int(LH * 0.84)], radius=48, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(28))
    train_im = im.copy()
    train_im.putalpha(mask)
    save_webp(train_im, "l_platform_3_train.webp", quality=86)

    dw, dh = 220, 420
    door = Image.new("RGBA", (dw, dh), (0, 0, 0, 0))
    dd = ImageDraw.Draw(door)
    dd.rounded_rectangle([8, 8, dw - 8, dh - 8], radius=10, fill=(32, 22, 26, 238), outline=(196, 158, 96, 235), width=4)
    dd.rounded_rectangle([20, 20, dw - 20, dh - 20], radius=6, fill=(44, 30, 34, 240), outline=(120, 92, 58, 190), width=2)
    dd.rounded_rectangle([38, 42, dw - 38, 210], radius=8, fill=(235, 192, 118, 190), outline=(196, 158, 96, 230), width=3)
    dd.rounded_rectangle([dw - 42, 240, dw - 28, 300], radius=4, fill=(238, 198, 122, 245))
    door.save(OUT_DIR / "l_platform_3_door.png")


def build_flashback_window_frame():
    """Creates moving train window frame for B1 S03 7-year-ago departure flashback."""
    im = Image.new("RGBA", (LW, LH), (12, 8, 18, 238))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([120, 88, LW - 120, LH - 150], radius=28, fill=(0, 0, 0, 0), outline=(188, 148, 92, 230), width=8)
    d.rounded_rectangle([112, 80, LW - 112, LH - 142], radius=32, outline=(72, 48, 38, 235), width=10)
    save_webp(im, "l_flashback_window_frame.webp", quality=86)


def make_radial_glow(w: int, h: int, rgb=(255, 200, 112), peak_alpha=0.58, power=2.1) -> Image.Image:
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = im.load()
    cx, cy = w * 0.5, h * 0.5
    for y in range(h):
        ny = (y - cy) / max(1.0, cy)
        for x in range(w):
            nx = (x - cx) / max(1.0, cx)
            d = math.hypot(nx, ny)
            if d < 1.0:
                a = int(255 * peak_alpha * ((1.0 - d) ** power))
                px[x, y] = (rgb[0], rgb[1], rgb[2], a)
    return im


def build_live_atl_overlays():
    """Builds compact, art-matched live ATL sprites (clocks, pendulums, CRT wave, ticket, lighthouse, lever)."""
    # 1. Brass clock hands (200x200 centered at 100,100)
    for fname, length, width, col in [
        ("l_clock_hand_min.png", 76, 6, (28, 20, 16, 245)),
        ("l_clock_hand_hr.png", 52, 8, (28, 20, 16, 245)),
    ]:
        c = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
        d = ImageDraw.Draw(c)
        d.polygon([(100 - width // 2, 108), (100 + width // 2, 108), (100 + 2, 100 - length), (100 - 2, 100 - length)], fill=col)
        d.ellipse([93, 93, 107, 107], fill=(212, 170, 96, 255), outline=(42, 28, 18, 255), width=2)
        c.save(OUT_DIR / fname)

    # 2. Brass swinging pendulum (120x380, pivot at top center 60,12)
    p = Image.new("RGBA", (120, 380), (0, 0, 0, 0))
    pd = ImageDraw.Draw(p)
    pd.rectangle([57, 10, 63, 310], fill=(198, 158, 92, 225))
    pd.ellipse([24, 290, 96, 362], fill=(224, 180, 104, 235), outline=(112, 82, 38, 245), width=4)
    pd.ellipse([38, 304, 82, 348], fill=(248, 218, 148, 210))
    p.save(OUT_DIR / "l_pendulum_brass.png")

    # 3. Dropping 00:17 Peron 03 cardboard ticket (280x140)
    t = Image.new("RGBA", (280, 140), (0, 0, 0, 0))
    td = ImageDraw.Draw(t)
    td.rounded_rectangle([6, 6, 274, 134], radius=10, fill=(238, 224, 194, 248), outline=(142, 108, 68, 255), width=3)
    td.rectangle([16, 16, 264, 124], outline=(176, 144, 102, 210), width=1)
    f_m = ImageFont.truetype(str(GAME / "fonts" / "LabelMono.ttf"), 18)
    f_b = ImageFont.truetype(str(GAME / "fonts" / "DisplaySerif.ttf"), 24)
    td.text((28, 24), "GECE YARISI GARI", font=f_m, fill=(68, 46, 34, 255))
    td.text((28, 52), "00:17 · PERON 03", font=f_b, fill=(32, 22, 18, 255))
    td.text((28, 92), "« GİTMEDİĞİN YER »", font=f_m, fill=(138, 62, 52, 255))
    t.save(OUT_DIR / "l_ticket_card_0017.png")

    # 4. Glowing cyan CRT oscilloscope waveform (320x96)
    cw, ch = 320, 96
    crt = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    cd = ImageDraw.Draw(crt)
    pts = []
    for x in range(cw):
        ang = (x / cw) * math.tau
        pulse = math.exp(-((x - cw * 0.5) / 14.0) ** 2) * math.sin(ang * 6) * 28
        y = ch * 0.5 + math.sin(ang * 2) * 10 + pulse
        pts.append((x, y))
    cd.line(pts, fill=(130, 245, 255, 220), width=3)
    glow = crt.filter(ImageFilter.GaussianBlur(4.0))
    Image.alpha_composite(glow, crt).save(OUT_DIR / "l_crt_wave.png")

    # 5. Volumetric warm lighthouse searchlight beam (640x220, origin at left-center 16,110)
    bw, bh = 640, 220
    beam = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    bpx = beam.load()
    for y in range(bh):
        dy = abs(y - bh * 0.5)
        for x in range(16, bw):
            dx = x - 16.0
            cone_half = 8.0 + dx * 0.15
            if dy < cone_half:
                radial = 1.0 - dy / cone_half
                dist_fade = max(0.0, 1.0 - dx / (bw - 16.0)) ** 1.3
                a = int(255 * 0.66 * (radial ** 1.7) * dist_fade)
                bpx[x, y] = (255, 216, 138, a)
    beam.filter(ImageFilter.GaussianBlur(5.0)).save(OUT_DIR / "l_lighthouse_beam.png")

    # 6. Warm flickering lamp halo & distant passing train glow
    make_radial_glow(280, 280, (255, 200, 112), peak_alpha=0.56, power=2.2).save(OUT_DIR / "l_lamp_halo_warm.png")
    make_radial_glow(480, 110, (255, 206, 122), peak_alpha=0.66, power=1.8).save(OUT_DIR / "l_distant_train_glow.png")

    # 7. Cast-iron 1966 Switch Lever #3 (140x360, pivot at bottom center 70,340)
    lv = Image.new("RGBA", (140, 360), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lv)
    ld.rectangle([62, 42, 78, 340], fill=(78, 72, 82, 245), outline=(30, 26, 36, 255), width=2)
    ld.rounded_rectangle([54, 18, 86, 120], radius=10, fill=(168, 46, 52, 250), outline=(232, 188, 120, 240), width=3)
    ld.ellipse([48, 316, 92, 356], fill=(96, 86, 78, 250), outline=(212, 174, 108, 235), width=3)
    lv.save(OUT_DIR / "l_switch_lever_3.png")


def main():
    # Kademe 1 (10 scenes)
    extract_fg_layer("bg_rainy_city.webp", "l_rainy_city_fg.webp", left=0.25, right=0.25, top=0.0, bottom=0.0, feather=48)
    extract_fg_layer("bg_station_gate.webp", "l_station_gate_fg.webp", left=0.24, right=0.22, top=0.14, bottom=0.0, feather=44)
    extract_fg_layer("bg_platform_1.webp", "l_platform_1_fg.webp", left=0.14, right=0.26, top=0.12, bottom=0.0, feather=44)
    extract_fg_layer("bg_platform_2.webp", "l_platform_2_fg.webp", left=0.22, right=0.22, top=0.10, bottom=0.18, feather=46)
    extract_fg_layer("bg_platform_3.webp", "l_platform_3_fg.webp", left=0.12, right=0.26, top=0.10, bottom=0.0, feather=44)
    extract_fg_layer("bg_last_train.webp", "l_last_train_fg.webp", left=0.26, right=0.22, top=0.12, bottom=0.0, feather=46)
    build_carriage_window_mask()
    build_window_journey_strip()
    build_platform3_train_and_door()
    extract_fg_layer("bg_c3_clock_tower.webp", "l_clock_tower_fg.webp", left=0.24, right=0.24, top=0.0, bottom=0.18, feather=48)
    extract_fg_layer("bg_c3_coastal_pier.webp", "l_coastal_pier_fg.webp", left=0.24, right=0.24, top=0.0, bottom=0.20, feather=48)
    extract_fg_layer("bg_c3_dawn_station.webp", "l_dawn_station_fg.webp", left=0.25, right=0.24, top=0.14, bottom=0.0, feather=46)

    # Kademe 2 (8 interior/ambient scenes)
    extract_fg_layer("bg_waiting_hall.webp", "l_waiting_hall_fg.webp", left=0.22, right=0.22, top=0.12, bottom=0.0, feather=46)
    extract_fg_layer("bg_archive_room.webp", "l_archive_room_fg.webp", left=0.22, right=0.20, top=0.08, bottom=0.14, feather=44)
    extract_fg_layer("bg_control_room.webp", "l_control_room_fg.webp", left=0.18, right=0.18, top=0.0, bottom=0.18, feather=44)
    extract_fg_layer("bg_c2_morning_city.webp", "l_morning_city_fg.webp", left=0.24, right=0.24, top=0.0, bottom=0.0, feather=48)
    extract_fg_layer("bg_c2_daylight_gate.webp", "l_daylight_gate_fg.webp", left=0.20, right=0.20, top=0.0, bottom=0.12, feather=46)
    extract_fg_layer("bg_c2_clockmaker_shop.webp", "l_clockmaker_shop_fg.webp", left=0.18, right=0.20, top=0.0, bottom=0.18, feather=44)
    extract_fg_layer("bg_c2_relay_vault.webp", "l_relay_vault_fg.webp", left=0.22, right=0.22, top=0.14, bottom=0.0, feather=46)
    extract_fg_layer("bg_c3_signal_box.webp", "l_signal_box_fg.webp", left=0.22, right=0.22, top=0.10, bottom=0.14, feather=44)

    build_flashback_window_frame()
    build_live_atl_overlays()

    files = sorted(OUT_DIR.iterdir())
    total_kb = sum(f.stat().st_size for f in files) / 1024.0
    print(f"Generated {len(files)} 2.5D layer & ATL overlay files in game/images/layers/ ({total_kb:.1f} KB total).")


if __name__ == "__main__":
    main()
