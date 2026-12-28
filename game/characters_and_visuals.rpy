## ============================================================================
## GECE YARISI İSTASYONUNDAN — KARAKTERLER, SAHNELER & CANLI ATL ATMOSFERLERİ
## ============================================================================

## Aktif konuşmacıyı takip eden rollback-uyumlu durum değişkeni
default active_speaker_tag = None

init -2 python:
    import math

    _BREATH_PHASE = {
        "deniz": 0.0,
        "eylul": 1.3,
        "kemal": 2.4,
        "arda": 0.7,
        "nevin": 3.1,
        "rasim": 4.2,
    }

    def ms_speaker_cb(tag):
        def _cb(event, interact=True, **kwargs):
            if event == "begin":
                store.active_speaker_tag = tag
        return _cb

    class SpeakerFocusMatrix(object):
        """Konuşan karakteri net ve sıcak ışıkla öne çıkarır, dinleyeni hafifçe gölgeler ve yumuşak nefes ekler."""
        def __init__(self, char_tag):
            self.char_tag = char_tag
            self.phase = _BREATH_PHASE.get(char_tag, 0.0)

        def __call__(self, trans, st, at):
            sp = getattr(store, "active_speaker_tag", None)
            breath = math.sin(st * 1.45 + self.phase)
            sway = math.sin(st * 0.72 + self.phase * 1.3)
            if sp is None:
                trans.matrixcolor = BrightnessMatrix(-0.03) * SaturationMatrix(0.96)
                trans.zoom = 1.00 + breath * 0.004
                trans.yoffset = 4 + int(round(breath * 3.0))
                trans.xoffset = int(round(sway * 1.5))
            elif sp == self.char_tag:
                trans.matrixcolor = BrightnessMatrix(0.04) * SaturationMatrix(1.06)
                trans.zoom = 1.028 + breath * 0.006
                trans.yoffset = int(round(breath * 4.0))
                trans.xoffset = int(round(sway * 2.0))
            else:
                trans.matrixcolor = BrightnessMatrix(-0.17) * SaturationMatrix(0.84)
                trans.zoom = 0.972 + breath * 0.003
                trans.yoffset = 12 + int(round(breath * 2.5))
                trans.xoffset = 0
            return 0.04

    def ms_bg_world_pos(px, py, z=-260.0, bg_zoom=1.09):
        """1920x1080 arka plan koordinatını Ren'Py 3D perspektif düzlemine (zpos=z) kilitler."""
        zone = 1251.115
        scale = bg_zoom * ((zone - z) / zone)
        return (int(round(960.0 + (px - 960.0) * scale)), int(round(540.0 + (py - 540.0) * scale)))


## ============================================================================
## KARAKTER TANIMLARI (Sözlü Diyalog / İç Monolog / Anlatı görsel ayrımı)
## ============================================================================

define deniz = Character(
    "Deniz",
    color="#F4D08A",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("deniz"),
)

define eylul = Character(
    "Eylül",
    color="#A6CBE0",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("eylul"),
)

define kemal = Character(
    "Kemal",
    color="#E6BA7A",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("kemal"),
)

define arda = Character(
    "Arda",
    color="#9BD3DA",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("arda"),
)

define nevin = Character(
    "Nevin",
    color="#DFB09E",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("nevin"),
)

define rasim = Character(
    "Rasim Usta",
    color="#D8C294",
    what_color="#F2EEF8",
    what_font="fonts/BodySans.ttf",
    callback=ms_speaker_cb("rasim"),
)

## İç Monolog (Konuşmacı adı yok, soluk gümüş-lila, italik; PC & Mobil ölçekli)
define mono = Character(
    None,
    what_color="#C6C1D8",
    what_font="fonts/DisplaySerif-Italic.ttf",
    what_size=gui.text_size + 2,
    what_prefix="│  ",
    callback=ms_speaker_cb(None),
)

## Anlatı (Sahne betimleri — sinematik serif, sözlü diyalogdan net biçimde ayrı)
define narrator = Character(
    None,
    what_color="#E4DFEC",
    what_font="fonts/DisplaySerif.ttf",
    what_size=gui.text_size + 2,
    callback=ms_speaker_cb(None),
)


## ============================================================================
## KARAKTER PORTRELERİ & KONUM / GİRİŞ-ÇIKIŞ TRANSFORMLARI
## ============================================================================

image deniz         = "images/characters/deniz.png"
image deniz neutral = "images/characters/deniz.png"
image deniz tense   = "images/characters/deniz_tense.png"
image deniz soft    = "images/characters/deniz_soft.png"
image eylul         = "images/characters/eylul.png"
image eylul neutral = "images/characters/eylul.png"
image eylul hurt    = "images/characters/eylul_hurt.png"
image eylul warm    = "images/characters/eylul_warm.png"
image kemal         = "images/characters/kemal.png"
image kemal neutral = "images/characters/kemal.png"
image kemal guilty  = "images/characters/kemal_guilty.png"
image arda          = "images/characters/arda.png"
image arda neutral  = "images/characters/arda.png"
image arda excited  = "images/characters/arda_excited.png"
image arda shocked  = "images/characters/arda_shocked.png"
image nevin         = "images/characters/nevin.png"
image nevin neutral = "images/characters/nevin.png"
image nevin stern   = "images/characters/nevin_stern.png"
image rasim         = "images/characters/rasim.png"
image rasim neutral = "images/characters/rasim.png"
image rasim warm    = "images/characters/rasim_warm.png"

transform ms_left(char_tag):
    anchor (0.5, 1.0)
    pos (0.25, 0.995)
    function SpeakerFocusMatrix(char_tag)

transform ms_right(char_tag):
    xzoom -1.0
    anchor (0.5, 1.0)
    pos (0.75, 0.995)
    function SpeakerFocusMatrix(char_tag)

transform ms_center(char_tag):
    anchor (0.5, 1.0)
    pos (0.50, 0.995)
    function SpeakerFocusMatrix(char_tag)

## Sinematik Giriş, Çıkış ve Yakınlaşma Hareketleri
transform ms_enter_left(char_tag):
    anchor (0.5, 1.0)
    pos (0.14, 0.995)
    alpha 0.0
    parallel:
        easeout 0.42 pos (0.25, 0.995)
    parallel:
        easeout 0.36 alpha 1.0
    function SpeakerFocusMatrix(char_tag)

transform ms_enter_right(char_tag):
    xzoom -1.0
    anchor (0.5, 1.0)
    pos (0.86, 0.995)
    alpha 0.0
    parallel:
        easeout 0.42 pos (0.75, 0.995)
    parallel:
        easeout 0.36 alpha 1.0
    function SpeakerFocusMatrix(char_tag)

transform ms_exit_left:
    anchor (0.5, 1.0)
    parallel:
        easein 0.34 xoffset -160
    parallel:
        easein 0.30 alpha 0.0

transform ms_exit_right:
    anchor (0.5, 1.0)
    parallel:
        easein 0.34 xoffset 160
    parallel:
        easein 0.30 alpha 0.0

transform ms_step_closer(char_tag, side="right"):
    anchor (0.5, 1.0)
    xzoom (-1.0 if side == "right" else 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    easeout 0.38 pos (0.69 if side == "right" else 0.31, 0.995) zoom 1.06
    function SpeakerFocusMatrix(char_tag)


## ============================================================================
## GOTİK-ETERYAL SAHNE ARKA PLANLARI (B1: 9 + B2: 5 + B3: 4 = 18 HD SAHNE)
## ============================================================================

image bg rainy_city           = "images/bg/bg_rainy_city.webp"
image bg station_gate         = "images/bg/bg_station_gate.webp"
image bg waiting_hall         = "images/bg/bg_waiting_hall.webp"
image bg archive_room         = "images/bg/bg_archive_room.webp"
image bg control_room         = "images/bg/bg_control_room.webp"
image bg platform_1           = "images/bg/bg_platform_1.webp"
image bg platform_2           = "images/bg/bg_platform_2.webp"
image bg platform_3           = "images/bg/bg_platform_3.webp"
image bg last_train           = "images/bg/bg_last_train.webp"

## Bölüm 02 Yeni Mekânlar & Kodla Aydınlatılmış Sabah Varyantları
image bg c2_morning_city      = "images/bg/bg_c2_morning_city.webp"
image bg c2_daylight_gate     = "images/bg/bg_c2_daylight_gate.webp"
image bg c2_clockmaker_shop   = "images/bg/bg_c2_clockmaker_shop.webp"
image bg c2_relay_vault       = "images/bg/bg_c2_relay_vault.webp"
image bg c2_carriage_interior = "images/bg/bg_c2_carriage_interior.webp"

## Bölüm 03 Sezon 1 Final Mekânları & Kodla Şafak Derecelendirmesi
image bg c3_clock_tower       = "images/bg/bg_c3_clock_tower.webp"
image bg c3_signal_box        = "images/bg/bg_c3_signal_box.webp"
image bg c3_coastal_pier      = "images/bg/bg_c3_coastal_pier.webp"
image bg c3_dawn_station      = "images/bg/bg_c3_dawn_station.webp"


## ============================================================================
## CANLI MOTOR İÇİ ATMOSFER PARÇACIKLARI (SIFIR EK RESİM KOTASI)
## ============================================================================

image fx_golden_motes = SnowBlossom(
    "images/ui/particle_mote.png",
    count=26,
    border=80,
    xspeed=(-14, 14),
    yspeed=(-28, -10),
    start=6,
    fast=True,
)

image fx_crimson_petals = SnowBlossom(
    "images/ui/particle_petal.png",
    count=12,
    border=100,
    xspeed=(-35, 18),
    yspeed=(24, 52),
    start=8,
    fast=True,
)

image fx_midnight_rain = SnowBlossom(
    "images/ui/particle_rain.png",
    count=55,
    border=80,
    xspeed=(-85, -55),
    yspeed=(520, 740),
    start=4,
    fast=True,
)

## Kodla Üretilen Hacimsel Işık, Sis, Sabah/Şafak & Saat Çarkı Katmanları
transform ms_fx_moonlight:
    blend "add"
    alpha 0.48
    block:
        easein 3.8 alpha 0.78
        easeout 3.8 alpha 0.45
        repeat

transform ms_fx_mist_drift:
    xalign 0.5
    yalign 1.0
    alpha 0.58
    block:
        parallel:
            ease 6.0 xoffset 26
            ease 6.0 xoffset -26
        parallel:
            ease 4.5 alpha 0.84
            ease 4.5 alpha 0.54
        repeat

transform ms_fx_amber_breath:
    blend "add"
    alpha 0.42
    block:
        ease 3.2 alpha 0.74
        ease 3.2 alpha 0.40
        repeat

transform ms_fx_headlight_pulse:
    blend "add"
    alpha 0.55
    block:
        ease 2.4 alpha 0.90
        ease 2.4 alpha 0.52
        repeat

transform ms_fx_gear_bg_spin:
    ## Takılı 17. diş için kırılmasız (snap'siz) ileri-geri zorlanma salınımı
    anchor (0.5, 0.5)
    pos (0.50, 0.42)
    zpos -120
    zzoom True
    alpha 0.24
    blend "add"
    zoom 1.45
    rotate 0.0
    subpixel True
    block:
        easein 1.05 rotate 10.5
        easeout 0.16 rotate 7.5
        pause 0.35
        easein 0.95 rotate 14.0
        easeout 0.18 rotate 10.5
        pause 0.40
        ease 1.10 rotate 0.0
        pause 0.30
        repeat

transform ms_fx_gear_bg_freed:
    ## Serbest kalmış saat kulesi için kesintisiz 360° yumuşak dönüş
    anchor (0.5, 0.5)
    pos (0.50, 0.42)
    zpos -120
    zzoom True
    alpha 0.26
    blend "add"
    zoom 1.45
    rotate 0.0
    subpixel True
    linear 28.0 rotate 360.0
    repeat

transform ms_fx_sunbeams_sweep:
    blend "add"
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.04
    alpha 0.48
    block:
        parallel:
            easein 4.2 alpha 0.82
            easeout 4.2 alpha 0.44
        parallel:
            ease 5.5 xoffset 22 yoffset -6
            ease 5.5 xoffset -18 yoffset 6
        repeat

transform ms_fx_flashback_pulse:
    alpha 0.84
    block:
        ease 3.2 alpha 0.96
        ease 3.2 alpha 0.80
        repeat

image fx_wind_gusts = SnowBlossom(
    "images/ui/particle_wind.png",
    count=16,
    border=120,
    xspeed=(260, 440),
    yspeed=(14, 42),
    start=4,
    fast=True,
)

image fx_moonlight_beams  = At(Transform("images/fx/fx_moonlight_beams.png", zoom=2.0), ms_fx_sunbeams_sweep)
image fx_morning_sunbeams = At(Transform("images/fx/fx_morning_sunbeams.png", zoom=2.0), ms_fx_sunbeams_sweep)
image fx_dusk_amber       = At(Transform("images/fx/fx_dusk_amber.png", zoom=2.0), ms_fx_amber_breath)
image fx_dawn_glow        = At(Transform("images/fx/fx_dawn_glow.png", zoom=2.0), ms_fx_sunbeams_sweep)
image fx_cyan_mist        = At(Transform("images/fx/fx_cyan_mist.png", zoom=2.0), ms_fx_mist_drift)
image fx_amber_aura       = At(Transform("images/fx/fx_amber_aura.png", zoom=2.0), ms_fx_amber_breath)
image fx_train_headlights = At(Transform("images/fx/fx_train_headlights.png", zoom=2.0), ms_fx_headlight_pulse)
image fx_clockwork_gears  = At("images/props/prop_c2_gear_wheel.png", ms_fx_gear_bg_spin)
image fx_clockwork_freed  = At("images/props/prop_c2_gear_wheel.png", ms_fx_gear_bg_freed)
image fx_flashback_frame  = At(Transform("images/fx/fx_flashback_frame.png", zoom=2.0), ms_fx_flashback_pulse)
image fx_vignette         = Transform("images/ui/vignette_gothic.png", zoom=2.0)

## Canlı 00:17 Takılı Saat İbreleri (ATL — her saniye 17. dakikada titreyip geri atar)
transform ms_clock_hour_0017(sc=0.76):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate 8.5

transform ms_clock_minute_stuck(sc=0.76):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate 102.0
    block:
        pause 0.72
        ease 0.07 rotate 103.6
        pause 0.10
        ease 0.09 rotate 102.0
        repeat

## Canlı Ara Sahne Saat Süpürmesi (00:14→00:17, 00:16→00:17, 00:17→00:18, 00:18→00:19)
transform ms_clock_minute_sweep(start_deg=96.0, end_deg=102.0, sc=0.84):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate start_deg
    pause 0.45
    ease 0.85 rotate end_deg
    pause 0.15
    ease 0.08 rotate (end_deg + 1.4)
    ease 0.09 rotate end_deg

## Canlı 00:17 -> 00:18 -> 00:19 Serbest Kalan Saat İbresi (Bölüm 03 Doruk Animasyonu)
transform ms_clock_minute_release_0018(sc=0.92):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate 102.0
    pause 0.65
    ease 0.08 rotate 103.8
    ease 0.08 rotate 102.4
    pause 0.45
    ease 0.38 rotate 108.0
    pause 1.15
    ease 0.55 rotate 114.0

## Canlı Takılan 17. Diş Pirinç Çarkı (Bölüm 02) & Serbest Dönen Çark (Bölüm 03)
transform ms_gear_stuck_17(sc=0.58):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate 0.0
    block:
        pause 0.65
        ease 0.16 rotate 6.5
        ease 0.08 rotate 3.5
        pause 0.18
        ease 0.12 rotate 0.0
        repeat

transform ms_gear_freed_spin(sc=0.58):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom sc
    rotate 0.0
    linear 12.0 rotate 360.0
    repeat

## ============================================================================
## KARAKTER DUYGU TEPKİ ANİMASYONLARI (0-KOTA ATL — Şaşırma, İç Çekme, Onay, Ürperme)
## ============================================================================
transform ms_react_shock(side="right"):
    anchor (0.5, 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    xzoom (-1.0 if side == "right" else 1.0)
    yzoom 1.0
    ease 0.08 yoffset -26 xzoom (-1.045 if side == "right" else 1.045) yzoom 1.045
    ease 0.07 yoffset 6 xoffset 10
    ease 0.07 xoffset -8
    ease 0.09 xoffset 0 yoffset 0 xzoom (-1.02 if side == "right" else 1.02) yzoom 1.02

transform ms_react_sigh(side="right"):
    anchor (0.5, 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    xzoom (-1.0 if side == "right" else 1.0)
    yzoom 1.0
    ease 0.36 yoffset 20 xzoom (-0.99 if side == "right" else 0.99) yzoom 0.99
    pause 0.18
    ease 0.42 yoffset 0 xzoom (-1.01 if side == "right" else 1.01) yzoom 1.01

transform ms_react_nod(side="right"):
    anchor (0.5, 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    xzoom (-1.0 if side == "right" else 1.0)
    yzoom 1.0
    ease 0.13 yoffset 14
    ease 0.13 yoffset 0
    ease 0.13 yoffset 10
    ease 0.15 yoffset 0

transform ms_react_shiver(side="right"):
    anchor (0.5, 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    xzoom (-1.0 if side == "right" else 1.0)
    yzoom 1.0
    linear 0.05 xoffset -7
    linear 0.05 xoffset 7
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.06 xoffset 0

transform ms_react_lean(side="right"):
    anchor (0.5, 1.0)
    pos (0.75 if side == "right" else 0.25, 0.995)
    xzoom (-1.0 if side == "right" else 1.0)
    yzoom 1.0
    ease 0.28 xzoom (-1.055 if side == "right" else 1.055) yzoom 1.055 yoffset -8
    pause 0.4
    ease 0.35 xzoom (-1.02 if side == "right" else 1.02) yzoom 1.02 yoffset 0

## Sinematik 0-Kota Kamera Hareketleri (Hareketli Vagon, Yavaş Zoom, Pan & Tren Sarsıntısı)
transform ms_cam_train_sway:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.035
    block:
        ease 2.6 xoffset 8 yoffset 4
        ease 2.6 xoffset -8 yoffset -3
        ease 2.4 xoffset 5 yoffset -4
        ease 2.4 xoffset -5 yoffset 3
        repeat

transform ms_cam_gentle_zoom:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.0
    ease 14.0 zoom 1.038

transform ms_cam_pan_slow(dx=28):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.045
    xoffset -dx
    ease 12.0 xoffset dx

transform ms_cam_tremor:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.02
    linear 0.05 xoffset -9 yoffset 4
    linear 0.05 xoffset 8 yoffset -5
    linear 0.05 xoffset -6 yoffset 3
    linear 0.05 xoffset 5 yoffset -2
    linear 0.06 xoffset 0 yoffset 0

## Sinematik Geçişler
define slow_dissolve = Dissolve(0.75)
define mist_fade = Fade(0.55, 0.2, 0.65, color="#0D0917")
define flash_cyan = Fade(0.15, 0.1, 0.45, color="#8BBFC4")
define flash_amber = Fade(0.15, 0.1, 0.45, color="#D9A35F")
define flashback_in = Fade(0.35, 0.15, 0.45, color="#D9C8A9")


## ============================================================================
## 2.5D DERİNLİK SİSTEMİ (REN'PY 8.6.2 GL2 PERSPECTIVE CAMERA + ZPOS KATMANLARI)
## Sıfır video dosyası · Sıfır yapay 3D model · Android VRAM optimize (1280x720)
## ============================================================================

## 1. ZORUNLU KAMERA SIFIRLAMA (Her sahne geçişinde ve ekran/menü öncesi çağrılır)
transform ms_cam3d_reset:
    perspective None
    xpos 0
    ypos 0
    zpos 0
    xoffset 0
    yoffset 0
    zoom 1.0
    rotate 0

## 2. 2.5D SAHNE KAMERALARI (Gerçek GL2 3D xpos/ypos/zpos paralaks — Kademe 1 & 2)
transform ms_cam3d_parallax_gentle:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    block:
        ease 6.5 xpos 22 ypos 5 zpos -26
        ease 6.5 xpos -22 ypos -5 zpos -4
        repeat

transform ms_cam3d_rainy_walk:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    parallel:
        ease 14.0 zpos -135
    parallel:
        block:
            ease 3.6 xpos 20 ypos 6
            ease 3.6 xpos -20 ypos -5
            repeat

transform ms_cam3d_platform2_glide:
    perspective True
    subpixel True
    xpos -36
    ypos 0
    zpos 0
    parallel:
        ease 12.0 xpos 36 zpos -76
    parallel:
        block:
            ease 4.8 ypos 7
            ease 4.8 ypos -7
            repeat

transform ms_cam3d_train_approach:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    parallel:
        ease 6.5 zpos -88
    parallel:
        pause 1.8
        linear 0.06 xpos -14 ypos 6
        linear 0.06 xpos 12 ypos -6
        linear 0.06 xpos -9 ypos 4
        linear 0.06 xpos 7 ypos -3
        linear 0.08 xpos 0 ypos 0

transform ms_cam3d_train_sway:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos -16
    block:
        ease 2.2 xpos 18 ypos 7 zpos -36
        ease 2.2 xpos -18 ypos -6 zpos -14
        ease 2.0 xpos 12 ypos -6 zpos -28
        ease 2.0 xpos -12 ypos 6 zpos -16
        repeat

transform ms_cam3d_tower_release:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    ease 8.5 zpos -95 ypos -14
    block:
        ease 5.5 xpos 20 ypos -8
        ease 5.5 xpos -20 ypos -16
        repeat

transform ms_cam3d_pier_horizon:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    block:
        ease 7.0 xpos 28 ypos 5 zpos -48
        ease 7.0 xpos -28 ypos -4 zpos -8
        repeat

transform ms_cam3d_dawn_sweep:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos 0
    ease 12.0 zpos -92 ypos -12

transform ms_cam3d_tremor:
    perspective True
    subpixel True
    xpos 0
    ypos 0
    zpos -12
    linear 0.05 xpos -18 ypos 7
    linear 0.05 xpos 16 ypos -7
    linear 0.05 xpos -12 ypos 5
    linear 0.05 xpos 10 ypos -4
    linear 0.06 xpos 0 ypos 0

## 3. Z-DERİNLİK KONUMLANDIRMA YARDIMCILARI (zzoom True ile sıfır kenar boşluğu)
transform ms_z_bg(z=-260, sc=1.09):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zpos z
    zzoom True
    zoom sc
    subpixel True

transform ms_z_mid(z=-120, sc=1.09):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zpos z
    zzoom True
    zoom sc
    subpixel True

transform ms_z_fg(z=110, sc=1.635):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zpos z
    zzoom True
    zoom sc
    subpixel True

## 4. 18 SAHNE ÖN PLAN 2.5D KATMANLARI (1280x720 RGBA WebP — Düşük Android VRAM)
image fg rainy_city           = At("images/layers/l_rainy_city_fg.webp", ms_z_fg(115, 1.635))
image fg station_gate         = At("images/layers/l_station_gate_fg.webp", ms_z_fg(110, 1.635))
image fg platform_1           = At("images/layers/l_platform_1_fg.webp", ms_z_fg(115, 1.635))
image fg platform_2           = At("images/layers/l_platform_2_fg.webp", ms_z_fg(120, 1.635))
image fg platform_3           = At("images/layers/l_platform_3_fg.webp", ms_z_fg(115, 1.635))
image fg last_train           = At("images/layers/l_last_train_fg.webp", ms_z_fg(110, 1.635))
image fg carriage_mask        = At("images/layers/l_carriage_mask.webp", ms_z_fg(60, 1.635))
image fg clock_tower          = At("images/layers/l_clock_tower_fg.webp", ms_z_fg(115, 1.635))
image fg coastal_pier         = At("images/layers/l_coastal_pier_fg.webp", ms_z_fg(120, 1.635))
image fg dawn_station         = At("images/layers/l_dawn_station_fg.webp", ms_z_fg(110, 1.635))
image fg waiting_hall         = At("images/layers/l_waiting_hall_fg.webp", ms_z_fg(105, 1.635))
image fg archive_room         = At("images/layers/l_archive_room_fg.webp", ms_z_fg(100, 1.635))
image fg control_room         = At("images/layers/l_control_room_fg.webp", ms_z_fg(100, 1.635))
image fg morning_city         = At("images/layers/l_morning_city_fg.webp", ms_z_fg(105, 1.635))
image fg daylight_gate        = At("images/layers/l_daylight_gate_fg.webp", ms_z_fg(105, 1.635))
image fg clockmaker_shop      = At("images/layers/l_clockmaker_shop_fg.webp", ms_z_fg(100, 1.635))
image fg relay_vault          = At("images/layers/l_relay_vault_fg.webp", ms_z_fg(105, 1.635))
image fg signal_box           = At("images/layers/l_signal_box_fg.webp", ms_z_fg(105, 1.635))

## 5. KADEME 1 & 2 CANLI SAHNE İÇİ ATL AKSİYON ÖĞELERİ (Benzersiz fx_* etiketleri)

## B1 S01 — Uzak köprüden geçen tren ışığı yansıması
transform ms_distant_train_pass:
    blend "add"
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(320, 670, -260, 1.09)
    zpos -260
    zzoom True
    zoom 1.25
    subpixel True
    alpha 0.0
    easein 0.8 alpha 0.78 xpos (ms_bg_world_pos(920, 670, -260, 1.09)[0])
    easeout 1.4 alpha 0.0 xpos (ms_bg_world_pos(1640, 670, -260, 1.09)[0])

image fx_distant_train_light = At("images/layers/l_distant_train_glow.png", ms_distant_train_pass)

## B1 S02, B2 S02, B3 S09 — Kapı üstü canlı duvar saati yelkovanları (arka plana piksel-kilitli)
transform ms_live_clock_stuck(px, py, sc=0.68, z=-260):
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(px, py, z, 1.09)
    zpos z
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    rotate 102.0
    block:
        pause 0.75
        ease 0.07 rotate 104.2
        pause 0.10
        ease 0.09 rotate 102.0
        repeat

transform ms_live_clock_dawn_0019(px=818, py=466, sc=0.52, z=-260):
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(px, py, z, 1.09)
    zpos z
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    rotate 108.0
    ease 2.4 rotate 120.0
    linear 45.0 rotate 210.0
    repeat

image fx_gate_clock_live     = At("images/layers/l_clock_hand_min.png", ms_live_clock_stuck(1046, 266, 0.72, -260))
image fx_daylight_clock_live = At("images/layers/l_clock_hand_min.png", ms_live_clock_stuck(955, 294, 0.44, -260))
image fx_dawn_clock_live     = At("images/layers/l_clock_hand_min.png", ms_live_clock_dawn_0019(818, 466, 0.52, -260))

## B1 S03 Flashback — Hareketli tren penceresinden geride kalan Peron 1
transform ms_flashback_depart_bg:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zpos -220
    zzoom True
    zoom 1.24
    subpixel True
    xoffset 80
    linear 10.0 xoffset -180

image fx_flashback_window = At("images/layers/l_flashback_window_frame.webp", ms_z_fg(90, 1.635))

## B1 07C & 09C — Peron 3'e yaklaşan lokomotif & yana kayarak açılan vagon kapısı
transform ms_p3_train_approach:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zpos -240
    zzoom True
    zoom 1.48
    subpixel True
    alpha 0.0
    parallel:
        easein 1.4 alpha 1.0
    parallel:
        easeout 4.8 zpos 20 zoom 1.66

transform ms_p3_door_open:
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(520, 560, -260, 1.09)
    zpos -120
    zzoom True
    zoom 1.15
    subpixel True
    alpha 0.0
    easein 0.35 alpha 0.94
    pause 0.25
    easeout 1.15 xoffset 96 alpha 0.0

image fx_p3_train_approach = At("images/layers/l_platform_3_train.webp", ms_p3_train_approach)
image fx_p3_door_slide     = At("images/layers/l_platform_3_door.png", ms_p3_door_open)

## B1 S08, B2 09C — Gişe makinesinden tepsiye düşen bilet(ler)
transform ms_ticket_drop_1:
    anchor (0.5, 0.5)
    pos (0.34, 0.42)
    zpos 40
    zzoom True
    subpixel True
    rotate -10
    alpha 0.0
    parallel:
        easein 0.25 alpha 1.0
    parallel:
        easeout 0.65 ypos 0.64 rotate -3
    pause 2.2
    easeout 0.7 alpha 0.0

transform ms_ticket_drop_2:
    anchor (0.5, 0.5)
    pos (0.46, 0.40)
    zpos 45
    zzoom True
    subpixel True
    rotate 8
    alpha 0.0
    pause 0.35
    parallel:
        easein 0.25 alpha 1.0
    parallel:
        easeout 0.65 ypos 0.66 rotate 4
    pause 2.2
    easeout 0.7 alpha 0.0

image fx_ticket_drop_single = At("images/layers/l_ticket_card_0017.png", ms_ticket_drop_1)
image fx_ticket_drop_second = At("images/layers/l_ticket_card_0017.png", ms_ticket_drop_2)

## B3 05C — Hareketli vagon pencerelerinin arkasından akan 2.5D gece panoraması
transform ms_window_journey_scroll:
    anchor (0.0, 0.5)
    pos (-260, 500)
    zpos -260
    zzoom True
    zoom 1.85
    subpixel True
    xoffset 0
    block:
        linear 22.0 xoffset -2400
        xoffset 0
        repeat

image fx_carriage_window_journey = At("images/layers/l_window_journey_strip.webp", ms_window_journey_scroll)

## B3 S02/05A/06 — Saat Kulesi canlı sarkaç, ikiz zincirleme çarklar & dev cam ibre
transform ms_tower_pendulum_stuck:
    anchor (0.5, 0.03)
    pos ms_bg_world_pos(958, 390, -260, 1.09)
    zpos -260
    zzoom True
    zoom 1.24
    subpixel True
    alpha 0.80
    rotate 4.0
    block:
        pause 0.7
        ease 0.12 rotate 7.0
        ease 0.12 rotate 4.0
        repeat

transform ms_tower_pendulum_free:
    anchor (0.5, 0.03)
    pos ms_bg_world_pos(958, 390, -260, 1.09)
    zpos -260
    zzoom True
    zoom 1.24
    subpixel True
    alpha 0.88
    rotate -15.0
    block:
        ease 1.35 rotate 15.0
        ease 1.35 rotate -15.0
        repeat

transform ms_tower_gear_secondary_free:
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(540, 670, -140, 1.09)
    zpos -140
    zzoom True
    alpha 0.34
    blend "add"
    zoom 0.96
    subpixel True
    rotate 0.0
    linear 18.0 rotate -360.0
    repeat

transform ms_tower_hand_advance:
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(958, 420, -260, 1.09)
    zpos -260
    zzoom True
    zoom 3.70
    subpixel True
    alpha 0.56
    rotate 102.0
    pause 0.5
    ease 2.2 rotate 108.0
    linear 36.0 rotate 168.0

image fx_tower_pendulum_stuck = At("images/layers/l_pendulum_brass.png", ms_tower_pendulum_stuck)
image fx_tower_pendulum_free  = At("images/layers/l_pendulum_brass.png", ms_tower_pendulum_free)
image fx_tower_gear_chain     = At("images/props/prop_c2_gear_wheel.png", ms_tower_gear_secondary_free)
image fx_tower_hand_0018      = At("images/layers/l_clock_hand_min.png", ms_tower_hand_advance)

## B3 07/08/09C — Kıyı Feneri dönen ışık huzmesi & geceden altın şafağa gökyüzü açılışı
transform ms_lighthouse_sweep:
    blend "add"
    anchor (0.03, 0.5)
    pos ms_bg_world_pos(1216, 286, -260, 1.09)
    zpos -260
    zzoom True
    zoom 1.48
    subpixel True
    alpha 0.76
    rotate -8.0
    block:
        parallel:
            ease 5.5 rotate 172.0
            ease 5.5 rotate -8.0
        parallel:
            ease 2.75 alpha 0.28
            ease 2.75 alpha 0.80
            ease 2.75 alpha 0.28
            ease 2.75 alpha 0.74
        repeat

transform ms_dawn_sky_wash:
    blend "add"
    alpha 0.0
    ease 9.0 alpha 0.36

image fx_lighthouse_beam = At("images/layers/l_lighthouse_beam.png", ms_lighthouse_sweep)
image fx_dawn_sky_wash   = At(Solid("#F4B878"), ms_dawn_sky_wash)

## Kademe 2 — Canlı CRT osiloskop, duvar sarkaçları, lamba halesi & 1966 makas kolu çekilişi
transform ms_crt_pulse(px, py, sc=0.42, z=-260):
    blend "add"
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(px, py, z, 1.09)
    zpos z
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    alpha 0.74
    block:
        ease 1.1 alpha 0.96 xoffset 8
        ease 1.1 alpha 0.60 xoffset -8
        repeat

transform ms_lamp_flicker(px, py, sc=1.0, z=-260):
    blend "add"
    anchor (0.5, 0.5)
    pos ms_bg_world_pos(px, py, z, 1.09)
    zpos z
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    alpha 0.45
    block:
        ease 1.8 alpha 0.68 zoom (sc * 1.15)
        ease 2.1 alpha 0.40 zoom (sc * 1.09)
        ease 0.9 alpha 0.62
        repeat

transform ms_shop_pendulum(px, py, sc=0.38, ph=0.0):
    anchor (0.5, 0.03)
    pos ms_bg_world_pos(px, py, -260, 1.09)
    zpos -260
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    alpha 0.86
    pause ph
    rotate -11.0
    block:
        ease 1.15 rotate 11.0
        ease 1.15 rotate -11.0
        repeat

transform ms_lantern_sway(px, py, sc=1.15):
    blend "add"
    anchor (0.5, 0.1)
    pos ms_bg_world_pos(px, py, -260, 1.09)
    zpos -260
    zzoom True
    zoom (sc * 1.09)
    subpixel True
    alpha 0.55
    rotate -4.0
    block:
        ease 2.8 rotate 4.0 alpha 0.74
        ease 2.8 rotate -4.0 alpha 0.48
        repeat

transform ms_lever_3_pull_anim:
    anchor (0.5, 0.94)
    pos (0.46, 0.86)
    zpos 50
    zzoom True
    zoom 1.18
    subpixel True
    alpha 0.0
    rotate -22.0
    easein 0.25 alpha 0.96
    pause 0.20
    easein 0.55 rotate 24.0
    pause 0.90
    easeout 0.45 alpha 0.0

image fx_crt_wave_left    = At("images/layers/l_crt_wave.png", ms_crt_pulse(1042, 695, 0.36, -260))
image fx_crt_wave_right   = At("images/layers/l_crt_wave.png", ms_crt_pulse(1408, 745, 0.44, -260))
image fx_crt_wave_vault   = At("images/layers/l_crt_wave.png", ms_crt_pulse(1080, 620, 0.38, -260))
image fx_archive_lamp     = At("images/layers/l_lamp_halo_warm.png", ms_lamp_flicker(760, 610, 1.35, -260))
image fx_shop_lamp        = At("images/layers/l_lamp_halo_warm.png", ms_lamp_flicker(1085, 450, 1.25, -260))
image fx_bakery_glow      = At("images/layers/l_lamp_halo_warm.png", ms_lamp_flicker(340, 620, 1.50, -260))
image fx_shop_pendulum_a  = At("images/layers/l_pendulum_brass.png", ms_shop_pendulum(1585, 310, 0.34, 0.0))
image fx_shop_pendulum_b  = At("images/layers/l_pendulum_brass.png", ms_shop_pendulum(1745, 290, 0.36, 0.45))
image fx_vault_lantern    = At("images/layers/l_lamp_halo_warm.png", ms_lantern_sway(960, 220, 1.45))
image fx_signal_lantern   = At("images/layers/l_lamp_halo_warm.png", ms_lantern_sway(1555, 630, 1.25))
image fx_lever_3_pull     = At("images/layers/l_switch_lever_3.png", ms_lever_3_pull_anim)


