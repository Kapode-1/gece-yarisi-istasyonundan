#!/usr/bin/env python3
"""
Render realistic 1920x1080 in-game Ren'Py previews for Chapter 03 (0 image quota).
Outputs to the conversation artifact directory for visual QA and Season 1 showcase.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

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
    out.paste(src.crop((0, 0, b, b)), (0, 0))
    out.paste(src.crop((sw - b, 0, sw, b)), (target_w - b, 0))
    out.paste(src.crop((0, sh - b, b, sh)), (0, target_h - b))
    out.paste(src.crop((sw - b, sh - b, sw, sh)), (target_w - b, target_h - b))
    cw = max(1, target_w - 2 * b)
    ch = max(1, target_h - 2 * b)
    out.paste(src.crop((b, 0, sw - b, b)).resize((cw, b), Image.LANCZOS), (b, 0))
    out.paste(src.crop((b, sh - b, sw - b, sh)).resize((cw, b), Image.LANCZOS), (b, target_h - b))
    out.paste(src.crop((0, b, b, sh - b)).resize((b, ch), Image.LANCZOS), (0, b))
    out.paste(src.crop((sw - b, b, sw, sh - b)).resize((b, ch), Image.LANCZOS), (target_w - b, b))
    out.paste(src.crop((b, b, sw - b, sh - b)).resize((cw, ch), Image.LANCZOS), (b, b))
    return out


def render_coastal_pier_ingame():
    bg = Image.open(GAME / "images" / "bg" / "bg_c3_coastal_pier.webp").convert("RGBA")
    mist = Image.open(GAME / "images" / "fx" / "fx_cyan_mist.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)
    vig = Image.open(GAME / "images" / "ui" / "vignette_gothic.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)
    canvas = Image.alpha_composite(bg, mist)

    # Left: Eylul (listening, slightly dimmed)
    eylul = Image.open(GAME / "images" / "characters" / "eylul.png").convert("RGBA")
    eh = 950
    ew = int(eylul.width * (eh / eylul.height))
    er = eylul.resize((ew, eh), Image.LANCZOS)
    r, g, b, a = er.split()
    eylul_dim = Image.merge("RGBA", (
        r.point(lambda p: int(p * 0.72)),
        g.point(lambda p: int(p * 0.72)),
        b.point(lambda p: int(p * 0.78)),
        a,
    ))
    canvas.alpha_composite(eylul_dim, (440 - ew // 2, 1080 - eh + 30))

    # Right: Rasim Usta (speaking, full brightness)
    rasim = Image.open(GAME / "images" / "characters" / "rasim.png").convert("RGBA")
    rh = 930
    rw = int(rasim.width * (rh / rasim.height))
    rr = rasim.resize((rw, rh), Image.LANCZOS)
    canvas.alpha_composite(rr, (1470 - rw // 2, 1080 - rh + 25))

    canvas = Image.alpha_composite(canvas, vig)

    # Top-left HUD pill
    hud_pill = nine_slice(GAME / "images" / "ui" / "btn_hud_idle.png", 470, 54, 18)
    canvas.alpha_composite(hud_pill, (36, 26))
    draw = ImageDraw.Draw(canvas)
    f_mono_sm = ImageFont.truetype(F_MONO, 19)
    draw.text((62, 42), "00:18 / KIYI FENERİ İSKELESİ", font=f_mono_sm, fill=(244, 208, 138, 255))

    # Top-right quick HUD
    rx = 1884
    for lbl in ["MENÜ", "GEÇMİŞ", "BİLET & NOTLAR (18/21)"]:
        tw = int(draw.textlength(lbl, font=f_mono_sm)) + 44
        rx -= tw
        btn = nine_slice(GAME / "images" / "ui" / ("btn_hud_selected.png" if "BİLET" in lbl else "btn_hud_idle.png"), tw, 50, 18)
        canvas.alpha_composite(btn, (rx, 28))
        draw = ImageDraw.Draw(canvas)
        col = (244, 208, 138, 255) if "BİLET" in lbl else (225, 220, 238, 255)
        draw.text((rx + 22, 43), lbl, font=f_mono_sm, fill=col)
        rx -= 12

    say_box = nine_slice(GAME / "images" / "ui" / "panel_dialogue.png", 1740, 268, 56)
    canvas.alpha_composite(say_box, (90, 782))
    np = nine_slice(GAME / "images" / "ui" / "btn_hud_selected.png", 310, 56, 18)
    canvas.alpha_composite(np, (132, 746))

    draw = ImageDraw.Draw(canvas)
    f_name = ImageFont.truetype(F_SERIF, 32)
    f_body = ImageFont.truetype(F_SANS, 31)
    draw.text((166, 756), "RASİM USTA", font=f_name, fill=(216, 194, 148, 255))
    draw.text(
        (162, 842),
        "“Raylar suda biter, evlat. Ama tren orada durdu diye yolculuk bitmez;\n sadece ayakkabını ıslatma sırası sana gelir.”",
        font=f_body,
        fill=(242, 238, 248, 255),
        spacing=12,
    )

    out = ART / "ch03_preview_coastal_pier.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


def render_ch03_scenes_4():
    canvas = Image.new("RGBA", (1920, 1080), (11, 7, 18, 255))
    draw = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(F_SERIF, 42)
    f_mono = ImageFont.truetype(F_MONO, 18)
    f_sub = ImageFont.truetype(F_SANS, 19)

    draw.text((54, 28), "BÖLÜM 03 — 00:19 / PERON 3'ÜN ÖTESİ · 4 YENİ SEZON FİNALİ MEKÂNI", font=f_title, fill=(244, 208, 138, 255))
    draw.text((54, 80), "Hibrit Strateji: 3 Yeni Final Mekânı (Tek 2×2 AI Çağrısı) + 1 Gün Doğumu Şafak Garı (0 Kota Kodla Derecelendirme)", font=f_sub, fill=(184, 178, 204, 255))

    panels = [
        ("bg_c3_clock_tower.webp", "SAHNE 02 & 05A · SAAT KULESİ MEKANİZMA ODASI", "Hibrit 2×2 · Pirinç Çark & Dolunay"),
        ("bg_c3_signal_box.webp", "SAHNE 05B · ESKİ MAKAS KULÜBESİ (RASİM USTA)", "Hibrit 2×2 · Demir Makas & Gaz Lambası"),
        ("bg_c3_coastal_pier.webp", "SAHNE 07 & 08 · KIYI FENERİ İSKELESİ (GİTMEDİĞİN YER)", "Hibrit 2×2 · Biten Raylar & Deniz Feneri"),
        ("bg_c3_dawn_station.webp", "SAHNE 09 · 00:19 ŞAFAK GARI (GÜN DOĞUMU)", "0 Kota Kod · Altın-Pembe Gün Doğumu"),
    ]
    pw, ph = 880, 442
    coords = [(60, 134), (980, 134), (60, 606), (980, 606)]
    for (fname, lbl, tag), (px, py) in zip(panels, coords):
        im = Image.open(GAME / "images" / "bg" / fname).convert("RGBA").resize((pw, ph), Image.LANCZOS)
        canvas.alpha_composite(im, (px, py))
        outline = (146, 198, 214, 210) if "0 Kota" in tag else (212, 168, 92, 200)
        draw.rectangle((px, py, px + pw, py + ph), outline=outline, width=2)
        draw.rectangle((px + 2, py + ph - 58, px + pw - 2, py + ph - 2), fill=(11, 7, 18, 218))
        draw.text((px + 18, py + ph - 50), lbl, font=f_mono, fill=(244, 208, 138, 255))
        draw.text((px + 18, py + ph - 26), tag, font=f_sub, fill=(166, 203, 224, 255))

    out = ART / "ch03_preview_scenes_4.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


def render_clock_release_modal_preview():
    bg = Image.open(GAME / "images" / "bg" / "bg_c3_clock_tower.webp").convert("RGBA")
    dim = Image.new("RGBA", (1920, 1080), (7, 4, 12, 216))
    canvas = Image.alpha_composite(bg, dim)

    card_w, card_h = 1080, 740
    cx = (1920 - card_w) // 2
    cy = (1080 - card_h) // 2
    card = nine_slice(GAME / "images" / "ui" / "panel_card.png", card_w, card_h, 52)
    canvas.alpha_composite(card, (cx, cy))

    # Composite live analog clock at 00:18 (hour 8.5 deg, minute 108 deg clockwise -> Pillow CCW negative)
    dial = Image.open(GAME / "images" / "props" / "prop_clock_dial_0018.png").convert("RGBA")
    hour = Image.open(GAME / "images" / "props" / "prop_clock_hour.png").convert("RGBA").rotate(-8.5, resample=Image.BICUBIC)
    minute = Image.open(GAME / "images" / "props" / "prop_clock_minute.png").convert("RGBA").rotate(-108.0, resample=Image.BICUBIC)
    clock = Image.alpha_composite(Image.alpha_composite(dial, hour), minute)
    cs = 410
    clock = clock.resize((cs, cs), Image.LANCZOS)
    canvas.alpha_composite(clock, ((1920 - cs) // 2, cy + 102))

    bw_box = 340
    btn = nine_slice(GAME / "images" / "ui" / "btn_primary_idle.png", bw_box, 56, 24)
    bx = cx + card_w - bw_box - 56
    by = cy + card_h - 94
    canvas.alpha_composite(btn, (bx, by))

    draw = ImageDraw.Draw(canvas)
    f_hdr = ImageFont.truetype(F_MONO, 19)
    f_ital = ImageFont.truetype(F_ITALIC, 24)
    f_btn = ImageFont.truetype(F_MONO, 20)

    hdr = "ON YEDİ YIL SONRA İLK TAM VURUŞ · 00:17 → 00:18 → 00:19"
    hw = draw.textlength(hdr, font=f_hdr)
    draw.text(((1920 - hw) // 2, cy + 48), hdr, font=f_hdr, fill=(244, 208, 138, 255))

    cap1 = "Pirinç yelkovan on yedinci dişte son kez titriyor —"
    cap2 = "sonra tok, berrak bir çan sesiyle kurtulup 00:18'e ve ötesine yürüyor."
    draw.text(((1920 - draw.textlength(cap1, font=f_ital)) // 2, cy + 532), cap1, font=f_ital, fill=(228, 223, 236, 255))
    draw.text(((1920 - draw.textlength(cap2, font=f_ital)) // 2, cy + 566), cap2, font=f_ital, fill=(228, 223, 236, 255))

    bt = "00:18'e Adım At →"
    bw = draw.textlength(bt, font=f_btn)
    draw.text((bx + (bw_box - bw) // 2, by + 17), bt, font=f_btn, fill=(16, 10, 24, 255))

    out = ART / "ch03_preview_clock_release.jpg"
    canvas.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")


if __name__ == "__main__":
    render_coastal_pier_ingame()
    render_ch03_scenes_4()
    render_clock_release_modal_preview()
