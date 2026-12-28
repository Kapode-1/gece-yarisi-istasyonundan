## ============================================================================
## GECE YARISI İSTASYONUNDAN — GOTİK-ETERYAL ANİME GUI TEMASI (PC + MOBİL)
## Referans: YAMORA Film Şeridi Gotik İstasyon Estetiği
## ============================================================================

init offset = -2

init python:
    gui.init(1920, 1080)

## Renk Paleti — Gotik Gece Moru, Gümüş Ay Işığı, Sıcak Altın Fener, Kırmızı Yaprak
define gui.accent_color = u'#F4D08A'        # Sıcak kehribar-altın fener ışığı
define gui.idle_color = u'#B8B3C8'          # Soluk gümüş-lavanta metin
define gui.idle_small_color = u'#9A94B0'
define gui.hover_color = u'#FFE7B0'         # Parlayan sıcak altın vurgu
define gui.selected_color = u'#EAE5F5'
define gui.insensitive_color = u'#6E688288'
define gui.muted_color = u'#3A2F54'
define gui.hover_muted_color = u'#514275'
define gui.text_color = u'#F2EEF8'          # Kırık gümüş-beyaz ana metin
define gui.interface_text_color = u'#EAE5F5'

## Özel Tema Tokenları
define MS_BG_DEEP = "#0B0712"               # Gece yarısı derin kadife siyah-mor
define MS_BG_PANEL = "#120C1EE4"            # Yarı şeffaf gotik diyalog camı
define MS_BG_CARD = "#1A122BE8"             # Bilet & Notlar / Menü kart zemini
define MS_GOLD = "#F4D08A"                  # Kehribar / Altın fener
define MS_SILVER_CYAN = "#A6CBE0"           # Gümüş ay ışığı / soluk camgöbeği
define MS_LAVENDER = "#C6B7E8"              # Gotik lila vurgusu
define MS_CRIMSON = "#C84B68"               # Düşen kırmızı yaprak / uyarı vurgusu
define MS_MONOLOGUE = "#C4BFD4"             # İç monolog italik tonu

## Tipografi (Türkçe karakter tam uyumlu gömülü fontlar)
define gui.text_font = "fonts/BodySans.ttf"
define gui.name_text_font = "fonts/DisplaySerif-Bold.ttf"
define gui.interface_text_font = "fonts/BodySans.ttf"
define gui.mono_font = "fonts/LabelMono.ttf"
define gui.serif_font = "fonts/DisplaySerif.ttf"
define gui.serif_italic_font = "fonts/DisplaySerif-Italic.ttf"

define gui.text_size = 30
define gui.name_text_size = 32
define gui.interface_text_size = 28
define gui.label_text_size = 34
define gui.notify_text_size = 25
define gui.title_text_size = 76

## PC & Mobil Diyalog Kutusu Ölçüleri (İnceltilmiş — karakter gövdesi %70-80 net görünür)
define gui.textbox_height = 225
define gui.textbox_yalign = 0.985
define gui.name_xpos = 210
define gui.name_ypos = 10
define gui.dialogue_xpos = 210
define gui.dialogue_ypos = 64
define gui.dialogue_width = 1548
define gui.dialogue_text_xalign = 0.0

## Seçim Butonu Ölçüleri (Dokunmatik dostu genişlik/yükseklik)
define gui.choice_button_width = 1240
define gui.choice_button_height = None
define gui.choice_button_text_size = 31
define gui.choice_spacing = 20

## Mobil ("small" varyantı — Android / iOS telefonlar) için ferah, okunabilir ölçek
init python:
    if renpy.variant("small"):
        gui.text_size = 35
        gui.name_text_size = 36
        gui.interface_text_size = 34
        gui.notify_text_size = 30
        gui.choice_button_width = 1660
        gui.choice_button_text_size = 36
        gui.textbox_height = 258
        gui.dialogue_xpos = 110
        gui.dialogue_width = 1748
        gui.name_xpos = 110
