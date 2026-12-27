#!/usr/bin/env python3
"""
Render realistic 1920x1080 in-game Ren'Py previews for Chapter 02 (0 image quota).
Outputs to the conversation artifact directory for visual QA and showcase.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = Path("/home/antigravity/gece-yarisi-istasyonundan")
GAME = ROOT / "game"
ART = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/6bedb761-dbc3-4fb0-ae2c-50d00a03cfb1")

F_SERIF = str(GAME / "fonts" / "DisplaySerif.ttf")
F_ITALIC = str(GAME / "fonts" / "DisplaySerif-Italic.ttf")
F_SANS = str(GAME / "fonts" / "BodySans.ttf")
F_MONO = str(GAME / "fonts" / "LabelMono.ttf")


def nine_slice(img_path: Path, target_w: int, target_h: int, border: int) -> Image.Image:
    src = Image.open(img_path).convert("RGBA")
    sw, sh = src.size
    b = border
    out = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))

    # Corners
    out.paste(src.crop((0, 0, b, b)), (0, 0))
    out.paste(src.crop((sw - b, 0, sw, b)), (target_w - b, 0))
    out.paste(src.crop((0, sh - b, b, sh)), (0, target_h - b))
    out.paste(src.crop((sw - b, sh - b, sw, sh)), (target_w - b, target_h - b))

    # Edges
    cw = max(1, target_w - 2 * b)
    ch = max(1, target_h - 2 * b)
    out.paste(src.crop((b, 0, sw - b, b)).resize((cw, b), Image.LANCZOS), (b, 0))
    out.paste(src.crop((b, sh - b, sw - b, sh)).resize((cw, b), Image.LANCZOS), (b, target_h - b))
    out.paste(src.crop((0, b, b, sh - b)).resize((b, ch), Image.LANCZOS), (0, b))
    out.paste(src.crop((sw - b, b, sw, sh - b)).resize((b, ch), Image.LANCZOS), (target_w - b, b))

    # Center
    out.paste(src.crop((b, b, sw - b, sh - b)).resize((cw, ch), Image.LANCZOS), (b, b))
    return out


def render_nevin_shop_ingame():
    bg = Image.open(GAME / "images" / "bg" / "bg_c2_clockmaker_shop.webp").convert("RGBA")
    aura = Image.open(GAME / "images" / "fx" / "fx_amber_aura.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)
    vig = Image.open(GAME / "images" / "ui" / "vignette_gothic.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)

    canvas = Image.alpha_composite(bg, aura)

    # Left: Eylul (listening, slightly dimmed)
    eylul = Image.open(GAME / "images" / "characters" / "eylul.png").convert("RGBA")
    eh = 960
    ew = int(eylul.width * (eh / eylul.height))
    eylul_r = eylul.resize((ew, eh), Image.LANCZOS)
    r, g, b, a = eylul_r.split()
    eylul_dim = Image.merge("RGBA", (
        r.point(lambda p: int(p * 0.72)),
        g.point(lambda p: int(p * 0.72)),
        b.point(lambda p: int(p * 0.78)),
        a,
    ))
    canvas.alpha_composite(eylul_dim, (440 - ew // 2, 1080 - eh + 30))

    # Right: Nevin (speaking, full brightness)
    nevin = Image.open(GAME / "images" / "characters" / "nevin.png").convert("RGBA")
    nh = 940
    nw = int(nevin.width * (nh / nevin.height))
    nevin_r = nevin.resize((nw, nh), Image.LANCZOS)
    canvas.alpha_composite(nevin_r, (1470 - nw // 2, 1080 - nh + 25))

    canvas = Image.alpha_composite(canvas, vig)

    # Top-left scene HUD pill
    hud_pill = nine_slice(GAME / "images" / "ui" / "btn_hud_idle.png", 440, 54, 18)
    canvas.alpha_composite(hud_pill, (36, 26))
    draw = ImageDraw.Draw(canvas)
    f_mono_sm = ImageFont.truetype(F_MONO, 19)
    draw.text((62, 42), "21:15 / RIHTIM ATÖLYESİ", font=f_mono_sm, fill=(244, 208, 138, 255))

    # Top-right quick HUD buttons
    rx = 1884
    for lbl in ["MENÜ", "GEÇMİŞ", "BİLET & NOTLAR (10/14)"]:
        tw = int(draw.textlength(lbl, font=f_mono_sm)) + 44
        rx -= tw
        btn = nine_slice(GAME / "images" / "ui" / ("btn_hud_selected.png" if "BİLET" in lbl else "btn_hud_idle.png"), tw, 50, 18)
        canvas.alpha_composite(btn, (rx, 28))
        draw = ImageDraw.Draw(canvas)
        col = (244, 208, 138, 255) if "BİLET" in lbl else (225, 220, 238, 255)
        draw.text((rx + 22, 43), lbl, font=f_mono_sm, fill=col)
        rx -= 12

    # Bottom ornate gothic dialogue box
    say_box = nine_slice(GAME / "images" / "ui" / "panel_dialogue.png", 1740, 268, 56)
    canvas.alpha_composite(say_box, (90, 782))

    # Nameplate
    np = nine_slice(GAME / "images" / "ui" / "btn_hud_selected.png", 240, 56, 18)
    canvas.alpha_composite(np, (132, 746))

    draw = ImageDraw.Draw(canvas)
    f_name = ImageFont.truetype(F_SERIF, 32)
    f_body = ImageFont.truetype(F_SANS, 31)
    draw.text((178, 756), "NEVİN", font=f_name, fill=(244, 208, 138, 255))
    draw.text(
        (162, 842),
        "“O istasyonun saatini babam kurdu. Ben tamir etmeye gitmem.\n Bırakın 00:17'de dursun.”",
        font=f_body,
        fill=(242, 238, 248, 255),
        spacing=12,
    )

    out = ART / "ch02_preview_nevin_shop.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


def render_ch02_scenes_gallery():
    canvas = Image.new("RGBA", (1920, 1080), (11, 7, 18, 255))
    draw = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(F_SERIF, 42)
    f_mono = ImageFont.truetype(F_MONO, 18)
    f_sub = ImageFont.truetype(F_SANS, 19)

    draw.text((54, 30), "BÖLÜM 02 — 00:18 / YIRTIK SAYFA · 5 YENİ SAHNE MEKÂNI", font=f_title, fill=(244, 208, 138, 255))
    draw.text((54, 84), "Hibrit Strateji: 3 Yeni İç Mekân (Tek 2×2 AI Çağrısı) + 2 Gündüz/Sabah Sahnesi (0 Kota Kodla Renk Derecelendirme)", font=f_sub, fill=(184, 178, 204, 255))

    # Row 1: 3 wide panels (588x331 each)
    # Row 2: 2 larger centered panels (780x439 each)
    row1 = [
        ("bg_c2_clockmaker_shop.webp", "SAHNE 05A · RIHTIM ATÖLYESİ (NEVİN)", "Hibrit 2×2 · Sıcak Kehribar"),
        ("bg_c2_relay_vault.webp", "SAHNE 05C · GÜNEY GEÇİDİ RÖLE ODASI", "Hibrit 2×2 · Pirinç & Camgöbeği"),
        ("bg_c2_carriage_interior.webp", "SAHNE 07C · PERON 03 VAGON İÇİ", "Hibrit 2×2 · Maun & Bordo Kadife"),
    ]
    row2 = [
        ("bg_c2_morning_city.webp", "SAHNE 01 · 10:00 ESKİ RIHTIM", "0 Kota Kod · Sabah Işığı & Sis"),
        ("bg_c2_daylight_gate.webp", "SAHNE 02 · 10:25 GÜNDÜZ GARI", "0 Kota Kod · Gündüz Taş Kemer"),
    ]

    x0 = 54
    y0 = 136
    pw1, ph1 = 584, 328
    for idx, (fname, label, tag) in enumerate(row1):
        im = Image.open(GAME / "images" / "bg" / fname).convert("RGBA").resize((pw1, ph1), Image.LANCZOS)
        px = x0 + idx * (pw1 + 30)
        canvas.alpha_composite(im, (px, y0))
        draw.rectangle((px, y0, px + pw1, y0 + ph1), outline=(212, 168, 92, 190), width=2)
        draw.rectangle((px + 2, y0 + ph1 - 54, px + pw1 - 2, y0 + ph1 - 2), fill=(11, 7, 18, 215))
        draw.text((px + 14, y0 + ph1 - 46), label, font=f_mono, fill=(244, 208, 138, 255))
        draw.text((px + 14, y0 + ph1 - 24), tag, font=f_sub, fill=(166, 203, 224, 255))

    y1 = 502
    pw2, ph2 = 880, 495
    x1 = (1920 - (2 * pw2 + 40)) // 2
    for idx, (fname, label, tag) in enumerate(row2):
        im = Image.open(GAME / "images" / "bg" / fname).convert("RGBA").resize((pw2, ph2), Image.LANCZOS)
        px = x1 + idx * (pw2 + 40)
        canvas.alpha_composite(im, (px, y1))
        draw.rectangle((px, y1, px + pw2, y1 + ph2), outline=(146, 198, 214, 200), width=2)
        draw.rectangle((px + 2, y1 + ph2 - 58, px + pw2 - 2, y1 + ph2 - 2), fill=(11, 7, 18, 215))
        draw.text((px + 18, y1 + ph2 - 50), label, font=f_mono, fill=(244, 208, 138, 255))
        draw.text((px + 18, y1 + ph2 - 26), tag, font=f_sub, fill=(166, 203, 224, 255))

    out = ART / "ch02_preview_scenes_5.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


def render_letter_modal_preview():
    bg = Image.open(GAME / "images" / "bg" / "bg_c2_clockmaker_shop.webp").convert("RGBA")
    dim = Image.new("RGBA", (1920, 1080), (7, 4, 12, 208))
    canvas = Image.alpha_composite(bg, dim)

    card_w, card_h = 1140, 740
    cx = (1920 - card_w) // 2
    cy = (1080 - card_h) // 2
    card = nine_slice(GAME / "images" / "ui" / "panel_card.png", card_w, card_h, 52)
    canvas.alpha_composite(card, (cx, cy))

    letter = Image.open(GAME / "images" / "props" / "prop_c2_letter_open.png").convert("RGBA")
    lw = int(letter.width * 1.12)
    lh = int(letter.height * 1.12)
    letter_r = letter.resize((lw, lh), Image.LANCZOS)
    canvas.alpha_composite(letter_r, ((1920 - lw) // 2, cy + 92))

    # CTA Button bottom-right of card
    bw_box = 430
    btn = nine_slice(GAME / "images" / "ui" / "btn_primary_idle.png", bw_box, 56, 24)
    bx = cx + card_w - bw_box - 54
    by = cy + card_h - 94
    canvas.alpha_composite(btn, (bx, by))

    draw = ImageDraw.Draw(canvas)
    f_hdr = ImageFont.truetype(F_MONO, 19)
    f_btn = ImageFont.truetype(F_MONO, 20)
    hdr = "ON YEDİ YILDIR AÇILMAMIŞ EMANET · RIFAT USTA'NIN VEDA MEKTUBU"
    hw = draw.textlength(hdr, font=f_hdr)
    draw.text(((1920 - hw) // 2, cy + 44), hdr, font=f_hdr, fill=(244, 208, 138, 255))

    bt = "Mektubu Katla ve Devam Et →"
    bw = draw.textlength(bt, font=f_btn)
    draw.text((bx + (bw_box - bw) // 2, by + 17), bt, font=f_btn, fill=(16, 10, 24, 255))

    out = ART / "ch02_preview_letter_modal.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


if __name__ == "__main__":
    render_nevin_shop_ingame()
    render_ch02_scenes_gallery()
    render_letter_modal_preview()
