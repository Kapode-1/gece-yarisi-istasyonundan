#!/usr/bin/env python3
"""
Visual QA preview renderer for Gece Yarisi Istasyonundan v1.3.0.
Renders:
  1. qa_01_pc_vs_mobile_framing.jpg — Exact PC (1920x1080, textbox=225) & Mobile small (textbox=258)
     character framing, dialogue readability, and alpha-clean panel_dialogue compositing.
  2. qa_02_backgrounds_18_grid.jpg — All 18 HD 1920x1080 WebP backgrounds in a clean 6x3 QA board.
  3. qa_03_expressions_props_ui.jpg — All 15 character sprites, 6 fixed props, UI alpha check,
     and regenerated Android presplash / adaptive icon.

Usage:
  python3 tools/render_qa_previews.py [output_dir]
"""

import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"


def load_font(name: str, size: int):
    p = GAME / "fonts" / name
    return ImageFont.truetype(str(p), size)


def draw_nine_slice(dst: Image.Image, src_path: Path, x: int, y: int, w: int, h: int):
    panel = Image.open(src_path).convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
    dst.alpha_composite(panel, (x, y))


def render_dialogue_frame(bg_name: str, left_sprite: str, right_sprite: str, mobile: bool, speaker: str, line: str, badge: str) -> Image.Image:
    W, H = 1920, 1080
    bg = Image.open(GAME / "images" / "bg" / bg_name).convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)

    # Place characters using exact Ren'Py ms_left / ms_right anchor(0.5, 1.0) & pos(0.25/0.75, 0.995)
    sp_l = Image.open(GAME / "images" / "characters" / left_sprite).convert("RGBA")
    sp_r = Image.open(GAME / "images" / "characters" / right_sprite).convert("RGBA").transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    lx = int(W * 0.25 - sp_l.width / 2)
    ly = int(H * 0.995 - sp_l.height)
    rx = int(W * 0.75 - sp_r.width / 2)
    ry = int(H * 0.995 - sp_r.height)

    bg.alpha_composite(sp_l, (lx, ly))
    bg.alpha_composite(sp_r, (rx, ry))

    # Measure visible sprite torso percentage above dialogue box
    tb_h = 258 if mobile else 225
    tb_w = 1860 if mobile else 1780
    tb_x = (W - tb_w) // 2
    tb_y = int((H - tb_h) * 0.985)

    alpha_r = sp_r.getchannel("A")
    bbox_r = alpha_r.point(lambda v: 255 if v > 15 else 0).getbbox()
    char_top = ry + bbox_r[1]
    char_bot = ry + bbox_r[3]
    vis_pct = max(0.0, min(100.0, (tb_y - char_top) / max(1, (char_bot - char_top)) * 100.0))

    # Dialogue panel
    draw_nine_slice(bg, GAME / "images" / "ui" / "panel_dialogue.png", tb_x, tb_y, tb_w, tb_h)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Compact namebox matching game/screens.rpy
    nb_pad_x, nb_pad_y = (22, 6) if mobile else (26, 8)
    f_name = load_font("DisplaySerif.ttf", 36 if mobile else 32)
    f_body = load_font("BodySans.ttf", 35 if mobile else 30)
    f_mono = load_font("LabelMono.ttf", 22)

    nb_bbox = f_name.getbbox(speaker)
    nb_w = (nb_bbox[2] - nb_bbox[0]) + nb_pad_x * 2
    nb_h = (nb_bbox[3] - nb_bbox[1]) + nb_pad_y * 2 + 8
    nb_x = tb_x + (38 if mobile else 44)
    nb_y = tb_y - (20 if mobile else 24)
    d.rounded_rectangle([nb_x, nb_y, nb_x + nb_w, nb_y + nb_h], radius=10, fill=(24, 15, 42, 240), outline=(244, 208, 138, 220), width=2)
    d.text((nb_x + nb_pad_x, nb_y + nb_pad_y), speaker, font=f_name, fill=(166, 203, 224, 255))

    # Dialogue body text (wrapped)
    tx = tb_x + (48 if mobile else 52)
    ty = tb_y + (36 if mobile else 32)
    max_tw = tb_w - 116
    words = line.split()
    lines_out, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if f_body.getlength(cand) <= max_tw:
            cur = cand
        else:
            lines_out.append(cur)
            cur = w
    if cur:
        lines_out.append(cur)

    for idx_l, ln_txt in enumerate(lines_out):
        d.text((tx, ty + idx_l * (44 if mobile else 38)), ln_txt, font=f_body, fill=(242, 238, 248, 255))

    # Top-left QA badge
    badge_txt = f"{badge}  |  Textbox: {tb_h}px  |  Gorunur Govde: %{vis_pct:.1f}"
    bw = int(f_mono.getlength(badge_txt)) + 36
    d.rounded_rectangle([24, 20, 24 + bw, 64], radius=8, fill=(11, 7, 18, 225), outline=(244, 208, 138, 220), width=2)
    d.text((42, 30), badge_txt, font=f_mono, fill=(244, 208, 138, 255))

    bg.alpha_composite(overlay)
    return bg.convert("RGB")


def render_qa_01(out_dir: Path):
    pc = render_dialogue_frame(
        "bg_station_gate.webp",
        "deniz_soft.png",
        "eylul_warm.png",
        mobile=False,
        speaker="Eylül",
        line="İlk gece şu eski bankta oturup göz göze bile bakamıyorduk. Şimdi beş kişi aynı masada çay içiyoruz, Deniz.",
        badge="PC (1920x1080 · Default Variant)",
    )
    mob = render_dialogue_frame(
        "bg_c2_daylight_gate.webp",
        "deniz_tense.png",
        "kemal_guilty.png",
        mobile=True,
        speaker="Kemal",
        line="Eski şef soruşturmadan korkardı. 'Dosya kapanırsa kimse başımızı ağrıtmaz' derdi. 2009 yılıydı; daha otuzlarımdaydım... sustum.",
        badge="ANDROID / MOBİL (Small Variant)",
    )
    canvas = Image.new("RGB", (1920, 2176), (12, 8, 20))
    canvas.paste(pc, (0, 0))
    canvas.paste(mob, (0, 1096))
    canvas.save(out_dir / "qa_01_pc_vs_mobile_framing.jpg", quality=92)


def render_qa_02(out_dir: Path):
    bgs = [
        "bg_rainy_city.webp", "bg_station_gate.webp", "bg_waiting_hall.webp",
        "bg_archive_room.webp", "bg_control_room.webp", "bg_platform_1.webp",
        "bg_platform_2.webp", "bg_platform_3.webp", "bg_last_train.webp",
        "bg_c2_morning_city.webp", "bg_c2_daylight_gate.webp", "bg_c2_clockmaker_shop.webp",
        "bg_c2_relay_vault.webp", "bg_c2_carriage_interior.webp", "bg_c3_clock_tower.webp",
        "bg_c3_signal_box.webp", "bg_c3_coastal_pier.webp", "bg_c3_dawn_station.webp",
    ]
    tw, th = 480, 270
    cols, rows = 3, 6
    pad = 16
    hdr = 64
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * pad, hdr + rows * (th + 28) + pad), (10, 7, 17))
    d = ImageDraw.Draw(canvas)
    f_hdr = load_font("DisplaySerif.ttf", 34)
    f_lbl = load_font("LabelMono.ttf", 17)
    d.text((pad, 14), "GECE YARISI İSTASYONUNDAN v1.3.0 — 18 HD ARKA PLAN QA PANOSU", font=f_hdr, fill=(244, 208, 138))

    for idx, name in enumerate(bgs):
        r, c = divmod(idx, cols)
        x = pad + c * (tw + pad)
        y = hdr + r * (th + 28)
        im = Image.open(GAME / "images" / "bg" / name).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline=(90, 75, 115), width=1)
        d.text((x + 6, y + th + 4), f"{idx+1:02d}. {name}", font=f_lbl, fill=(215, 210, 232))

    canvas.save(out_dir / "qa_02_backgrounds_18_grid.jpg", quality=92)


def render_qa_03(out_dir: Path):
    # Top band: 15 character sprites (5x3)
    # Bottom band: 6 fixed props + UI textures + Android icon & presplash
    W = 1920
    H = 1980
    canvas = Image.new("RGBA", (W, H), (14, 10, 24, 255))
    d = ImageDraw.Draw(canvas)
    f_hdr = load_font("DisplaySerif.ttf", 32)
    f_lbl = load_font("LabelMono.ttf", 17)

    d.text((28, 18), "15 KARAKTER PORTRESİ & İFADELERİ (HİZALI & 0-HALO)", font=f_hdr, fill=(244, 208, 138, 255))
    chars = [
        "deniz.png", "deniz_tense.png", "deniz_soft.png",
        "eylul.png", "eylul_hurt.png", "eylul_warm.png",
        "kemal.png", "kemal_guilty.png",
        "arda.png", "arda_excited.png", "arda_shocked.png",
        "nevin.png", "nevin_stern.png",
        "rasim.png", "rasim_warm.png",
    ]
    cw, ch = 220, 235
    for idx, name in enumerate(chars):
        r, c = divmod(idx, 5)
        x = 32 + c * 375
        y = 70 + r * 280
        d.rounded_rectangle([x, y, x + 345, y + 262], radius=10, fill=(26, 20, 42, 255), outline=(92, 78, 120, 255), width=1)
        sp = Image.open(GAME / "images" / "characters" / name).convert("RGBA")
        sp.thumbnail((cw, ch), Image.Resampling.LANCZOS)
        canvas.alpha_composite(sp, (x + (345 - sp.width) // 2, y + 236 - sp.height))
        d.text((x + 12, y + 238), name.replace(".png", ""), font=f_lbl, fill=(224, 218, 240, 255))

    y_sec2 = 930
    d.text((28, y_sec2), "DÜZELTİLEN 6 PROP + TEMİZ UI ALPHA + ANDROID VARLIKLARI", font=f_hdr, fill=(166, 203, 224, 255))
    props = [
        ("prop_c3_spur_map.png", "images/props/prop_c3_spur_map.png"),
        ("prop_c2_station_seal.png", "images/props/prop_c2_station_seal.png"),
        ("prop_c2_archive_key.png", "images/props/prop_c2_archive_key.png"),
        ("prop_clock_0017.png", "images/props/prop_clock_0017.png"),
        ("prop_c3_escapement_pin.png", "images/props/prop_c3_escapement_pin.png"),
        ("prop_c3_two_tickets.png", "images/props/prop_c3_two_tickets.png"),
    ]
    for idx, (lbl, rel) in enumerate(props):
        r, c = divmod(idx, 3)
        x = 32 + c * 624
        y = y_sec2 + 52 + r * 310
        d.rounded_rectangle([x, y, x + 600, y + 292], radius=10, fill=(24, 18, 38, 255), outline=(110, 92, 138, 255), width=1)
        im = Image.open(GAME / rel).convert("RGBA")
        im.thumbnail((576, 250), Image.Resampling.LANCZOS)
        canvas.alpha_composite(im, (x + (600 - im.width) // 2, y + 8 + (250 - im.height) // 2))
        d.text((x + 14, y + 266), lbl, font=f_lbl, fill=(244, 208, 138, 255))

    # Bottom row: Android presplash, adaptive icon, panel_dialogue alpha check
    y_sec3 = y_sec2 + 52 + 2 * 310 + 18
    # Presplash
    pre = Image.open(ROOT / "android-presplash.jpg").convert("RGBA")
    pre.thumbnail((560, 315), Image.Resampling.LANCZOS)
    canvas.alpha_composite(pre, (32, y_sec3))
    d.text((32, y_sec3 + pre.height + 6), "android-presplash.jpg (Sezon 1)", font=f_lbl, fill=(224, 218, 240, 255))

    # Android icon foreground on dark checkerboard to show clean transparent corners
    ico = Image.open(ROOT / "android-icon_foreground.png").convert("RGBA").resize((280, 280), Image.Resampling.LANCZOS)
    ix = 640
    for gy in range(0, 280, 20):
        for gx in range(0, 280, 20):
            col = (44, 38, 62, 255) if ((gx // 20 + gy // 20) % 2 == 0) else (28, 24, 42, 255)
            d.rectangle([ix + gx, y_sec3 + gy, ix + gx + 19, y_sec3 + gy + 19], fill=col)
    canvas.alpha_composite(ico, (ix, y_sec3))
    d.text((ix, y_sec3 + 286), "android-icon_foreground.png (0-alpha kose)", font=f_lbl, fill=(166, 203, 224, 255))

    # UI textures alpha check
    ux = 1020
    pd = Image.open(GAME / "images" / "ui" / "panel_dialogue.png").convert("RGBA").resize((860, 128), Image.Resampling.LANCZOS)
    bch = Image.open(GAME / "images" / "ui" / "btn_choice_hover.png").convert("RGBA").resize((860, 96), Image.Resampling.LANCZOS)
    canvas.alpha_composite(pd, (ux, y_sec3 + 12))
    d.text((ux, y_sec3 + 146), "panel_dialogue.png (alpha deliksiz)", font=f_lbl, fill=(244, 208, 138, 255))
    canvas.alpha_composite(bch, (ux, y_sec3 + 184))
    d.text((ux, y_sec3 + 286), "btn_choice_hover.png (alpha deliksiz)", font=f_lbl, fill=(244, 208, 138, 255))

    canvas.convert("RGB").save(out_dir / "qa_03_expressions_props_ui.jpg", quality=92)


def render_qa_04(out_dir: Path):
    L = GAME / "images" / "layers"
    def bgp(n):
        for e in ("webp", "jpg", "png"):
            for q in GAME.rglob(f"bg_{n}.{e}"): return q
    tiles = [("c2_carriage_interior", "l_carriage_mask.webp"), ("c3_clock_tower", "l_clock_tower_fg.webp"),
             ("c3_coastal_pier", "l_coastal_pier_fg.webp"), ("station_gate", "l_station_gate_fg.webp"),
             ("control_room", "l_control_room_fg.webp"), ("platform_3", "l_platform_3_train.webp")]
    W, H = 640, 360
    canvas = Image.new("RGB", (W * 3, H * 2), (10, 10, 14))
    for i, (bg, fg) in enumerate(tiles):
        p = bgp(bg)
        im = Image.open(p).convert("RGBA").resize((W, H)) if p else Image.new("RGBA", (W, H), (30, 30, 40, 255))
        if bg == "c2_carriage_interior":
            strip = Image.open(L / "l_window_journey_strip.webp").convert("RGBA").resize((W * 2, H))
            base = Image.new("RGBA", (W, H), (0, 0, 0, 255)); base.alpha_composite(strip.crop((200, 0, 200 + W, H)))
            im = base
        im.alpha_composite(Image.open(L / fg).convert("RGBA").resize((W, H)))
        canvas.paste(im.convert("RGB"), ((i % 3) * W, (i // 3) * H))
    canvas.save(out_dir / "qa_04_25d_layers_showcase.jpg", quality=92)


def main():
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else (ROOT / "artifacts_qa")
    out_dir.mkdir(parents=True, exist_ok=True)
    render_qa_01(out_dir)
    render_qa_02(out_dir)
    render_qa_03(out_dir)
    render_qa_04(out_dir)
    print(f"QA previews written to {out_dir}")


if __name__ == "__main__":
    main()
