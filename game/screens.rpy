## ============================================================================
## GECE YARISI İSTASYONUNDAN — GOTİK-ANİME PC & MOBİL REN'PY EKRANLARI
## Tüm çerçeve, düğme, inceleme nesnesi ve canlı saat kodla üretilmiş varlıkları kullanır.
## Hem 16:9 PC hem Android/iOS dokunmatik (`variant "small"`) uyumludur.
## ============================================================================

init offset = -1

## Ortak Gotik Stil Tanımları (Self-contained, sıfır eksik varsayılan GUI dosyası)
style default:
    font gui.text_font
    size gui.text_size
    color gui.text_color
    outlines [(1, "#08050E99", 0, 1)]

style window:
    background None

style frame:
    background Frame("images/ui/panel_card.png", 52, 52)
    padding (28, 22)

style button:
    background None

style button_text:
    font gui.interface_text_font
    size gui.interface_text_size
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color MS_GOLD
    insensitive_color gui.insensitive_color

style bar:
    ysize 18
    left_bar Solid(MS_GOLD)
    right_bar Solid("#261B3E")
    thumb None

style slider:
    ysize 18
    left_bar Solid(MS_GOLD)
    right_bar Solid("#261B3E")
    thumb None

style scrollbar:
    ysize 12
    base_bar Solid("#1B132E")
    thumb Solid("#F4D08A99")
    hover_thumb Solid("#F4D08AE0")
    unscrollable "hide"

style vscrollbar:
    xsize 12
    base_bar Solid("#1B132E")
    thumb Solid("#F4D08A99")
    hover_thumb Solid("#F4D08AE0")
    unscrollable "hide"

style ms_mono_tag:
    font gui.mono_font
    size 20
    color MS_GOLD

style ms_serif_title:
    font gui.serif_font
    size 54
    color "#F5EFE6"


## ============================================================================
## 1. DİYALOG EKRANI (SAY) + SİNEMATİK VİGNETTE + MİNİMAL ÜST HUD
## ============================================================================

screen say(who, what):
    style_prefix "say"

    ## Hafif gotik sinema vinyeti (tüm sahneleri çerçeveler)
    add "images/ui/vignette_gothic.png"

    ## Üst İnce Sinematik HUD
    frame:
        background Solid("#0B0712C2")
        xfill True
        ysize (94 if renpy.variant("small") else 76)
        padding (32, 10)
        yalign 0.0

        hbox:
            xfill True
            yalign 0.5

            vbox:
                spacing 2
                yalign 0.5
                text current_scene_tag:
                    font gui.mono_font
                    size (24 if renpy.variant("small") else 18)
                    color MS_GOLD
                text current_scene_title:
                    font gui.serif_font
                    size (32 if renpy.variant("small") else 24)
                    color "#F2EEF8"

            hbox:
                xalign 1.0
                yalign 0.5
                spacing (16 if renpy.variant("small") else 12)

                textbutton ("Bilet & Notlar (" + str(len(clues)) + ")"):
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 10)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 20)
                    text_idle_color MS_GOLD
                    text_hover_color "#FFE8B8"

                textbutton "Geçmiş":
                    action ShowMenu("history")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 20)
                    text_idle_color "#D7D2E6"
                    text_hover_color MS_GOLD

                textbutton ("Oto: Açık" if _preferences.afm_enable else "Oto"):
                    action Preference("auto-forward", "toggle")
                    background Frame("images/ui/btn_hud_selected.png" if _preferences.afm_enable else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 20)
                    text_idle_color (MS_GOLD if _preferences.afm_enable else "#D7D2E6")
                    text_hover_color "#FFE8B8"

                textbutton "Menü":
                    action ShowMenu("save")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 20)
                    text_idle_color "#D7D2E6"
                    text_hover_color MS_GOLD

    ## Alt Gotik Filigranlı Diyalog Paneli (Ren'Py kuralı: window içinde tek bir fixed çocuk)
    window:
        id "window"
        xalign 0.5
        yalign 0.975
        xsize (1840 if renpy.variant("small") else 1660)
        ysize gui.textbox_height
        background Frame("images/ui/panel_dialogue.png", 52, 52)
        padding (0, 0)

        fixed:
            xfill True
            yfill True

            frame:
                background None
                xfill True
                yfill True
                padding (50, 26, 50, 24)

                vbox:
                    spacing 10
                    xfill True

                    if who is not None:
                        frame:
                            background Frame("images/ui/btn_hud_selected.png", 18, 18)
                            padding (22, 6)
                            xalign 0.0
                            text who id "who":
                                font gui.name_text_font
                                size gui.name_text_size
                    else:
                        null height 6

                    text what id "what":
                        xfill True
                        line_spacing 8

            ## Sağ altta sade ilerleme göstergesi
            text "▾":
                xalign 0.978
                yalign 0.92
                font gui.mono_font
                size 26
                color MS_GOLD


screen quick_menu():
    pass


screen skip_indicator():
    zorder 100
    frame:
        xpos 36
        ypos (112 if renpy.variant("small") else 88)
        background Frame("images/ui/btn_hud_selected.png", 18, 18)
        padding (22, 8)
        text "Hızlı İlerleme ▸▸":
            font gui.mono_font
            size (24 if renpy.variant("small") else 19)
            color MS_GOLD


## ============================================================================
## 2. SEÇİM EKRANI (CHOICE) — Gotik Filigranlı Karar Bannerları
## ============================================================================

screen choice(items):
    style_prefix "choice"

    add Solid("#08050E8A")

    vbox:
        xalign 0.5
        yalign 0.52
        spacing gui.choice_spacing

        text "KARAR ANI":
            xalign 0.5
            font gui.mono_font
            size (26 if renpy.variant("small") else 20)
            color MS_GOLD

        add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.65

        for i in items:
            button:
                action i.action
                xsize gui.choice_button_width
                yminimum (108 if renpy.variant("small") else 86)
                background Frame("images/ui/btn_choice_idle.png", 36, 36)
                hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                padding (46, 20)

                text i.caption:
                    font gui.text_font
                    size gui.choice_button_text_size
                    idle_color "#F2EEF8"
                    hover_color MS_GOLD
                    yalign 0.5


## ============================================================================
## 3. GERÇEK İNCELEME EKRANI (INSPECT SYSTEM)
## Görsel üzerindeki odak noktaları + Mobil alt hızlı seçim kartları
## ============================================================================

screen inspect_scene_screen(scene_id, prompt_text="Sahnedeki işaretli nesnelere dokunarak inceleyebilirsin."):
    modal True
    zorder 40

    $ hotspots = HOTSPOT_CATALOG.get(scene_id, [])
    $ done_count = len([h for h in hotspots if h["id"] in inspected_hotspots])

    ## Üst İnceleme Çubuğu
    frame:
        background Solid("#0B0712CC")
        xfill True
        ysize (94 if renpy.variant("small") else 76)
        padding (32, 10)
        yalign 0.0

        hbox:
            xfill True
            yalign 0.5
            vbox:
                text ("ETKİLEŞİMLİ İNCELEME · " + str(done_count) + "/" + str(len(hotspots))):
                    font gui.mono_font
                    size (24 if renpy.variant("small") else 18)
                    color MS_SILVER_CYAN
                text current_scene_title:
                    font gui.serif_font
                    size (32 if renpy.variant("small") else 24)
                    color "#F2EEF8"

            textbutton ("Bilet & Notlar (" + str(len(clues)) + ")"):
                xalign 1.0
                yalign 0.5
                action ShowMenu("clues_screen")
                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                padding (22, 10)
                text_font gui.mono_font
                text_size (26 if renpy.variant("small") else 20)
                text_idle_color MS_GOLD
                text_hover_color "#FFE8B8"

    ## Görsel Üzerindeki Dokunmatik/Tıklanabilir Odak Noktaları
    for hs in hotspots:
        $ is_done = hs["id"] in inspected_hotspots
        $ idle_img = "images/ui/hotspot_done.png" if is_done else ("images/ui/hotspot_cyan.png" if hs["accent"] == "cyan" else "images/ui/hotspot_amber.png")
        $ hover_img = "images/ui/hotspot_done.png" if is_done else ("images/ui/hotspot_cyan_hover.png" if hs["accent"] == "cyan" else "images/ui/hotspot_amber_hover.png")

        vbox:
            anchor (0.5, 0.5)
            pos (hs["x"], hs["y"])
            spacing 6

            imagebutton:
                xalign 0.5
                idle idle_img
                hover hover_img
                action Function(ms_inspect_hotspot, scene_id, hs["id"])

            frame:
                xalign 0.5
                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                padding (16, 6)
                text (("✓ " if is_done else "") + hs["short"]):
                    font gui.mono_font
                    size (22 if renpy.variant("small") else 17)
                    color (MS_SILVER_CYAN if hs["accent"] == "cyan" else MS_GOLD)

    ## Alt Panel: İnceleme Yönergesi + Mobilde Kolay Dokunulabilir Kartlar + Devam Butonu
    frame:
        xalign 0.5
        yalign 0.975
        xsize (1840 if renpy.variant("small") else 1660)
        background Frame("images/ui/panel_dialogue.png", 52, 52)
        padding (44, 24)

        vbox:
            spacing 16
            xfill True

            text prompt_text:
                font gui.text_font
                size (34 if renpy.variant("small") else 26)
                color "#E4DFEC"

            hbox:
                xfill True
                yalign 0.5

                hbox:
                    spacing 14
                    yalign 0.5
                    for hs in hotspots:
                        $ is_done = hs["id"] in inspected_hotspots
                        textbutton (("✓ " if is_done else "◈ ") + hs["short"]):
                            action Function(ms_inspect_hotspot, scene_id, hs["id"])
                            background Frame("images/ui/btn_hud_idle.png" if not is_done else "images/ui/btn_hud_selected.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            padding (22, 14)
                            text_font gui.mono_font
                            text_size (26 if renpy.variant("small") else 21)
                            text_idle_color (MS_SILVER_CYAN if hs["accent"] == "cyan" else MS_GOLD)
                            text_hover_color "#FFFFFF"

                textbutton "Konuşmaya Devam Et →":
                    xalign 1.0
                    yalign 0.5
                    action Return(True)
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (30, 14)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 21)
                    text_color "#100A18"


## İnceleme Detay Paneli — Kodla Çizilen Gizem Nesnesi + Canlı 00:17 Saati
screen inspect_detail_overlay():
    modal True
    zorder 60

    add Solid("#07040CD4")

    if active_inspect_hotspot is not None:
        frame:
            xalign 0.5
            yalign 0.5
            xsize (1720 if renpy.variant("small") else 1280)
            background Frame("images/ui/panel_card.png", 52, 52)
            padding (48, 34)

            vbox:
                spacing 16
                xfill True

                hbox:
                    xfill True
                    vbox:
                        text ("İNCELEME · YENİ NOT" if active_inspect_first_time else "İNCELEME"):
                            font gui.mono_font
                            size (24 if renpy.variant("small") else 18)
                            color MS_GOLD
                        text active_inspect_hotspot["label"]:
                            font gui.serif_font
                            size (46 if renpy.variant("small") else 38)
                            color "#F5EFE6"

                    textbutton "×":
                        xalign 1.0
                        yalign 0.0
                        action Hide("inspect_detail_overlay")
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (20, 8)
                        text_size 34
                        text_idle_color "#EAE5F5"
                        text_hover_color MS_GOLD

                add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.92

                ## Kodla Üretilen Nesne Görseli (Canlı 00:17 Saat / Canlı Takılan 17. Diş Çark / Statik Prop)
                if active_inspect_hotspot.get("is_live_clock"):
                    fixed:
                        xalign 0.5
                        xysize (330, 330)
                        add "images/props/prop_clock_dial.png" xalign 0.5 yalign 0.5 zoom 0.62
                        add "images/props/prop_clock_hour.png" at ms_clock_hour_0017(0.62)
                        add "images/props/prop_clock_minute.png" at ms_clock_minute_stuck(0.62)
                elif active_inspect_hotspot.get("is_live_gear") or active_inspect_hotspot.get("is_freed_gear"):
                    hbox:
                        xalign 0.5
                        spacing 24
                        fixed:
                            xysize (310, 310)
                            yalign 0.5
                            if active_inspect_hotspot.get("is_freed_gear"):
                                add "images/props/prop_c2_gear_wheel.png" at ms_gear_freed_spin(0.58)
                            else:
                                add "images/props/prop_c2_gear_wheel.png" at ms_gear_stuck_17(0.58)
                        frame:
                            background Solid("#0D0816CC")
                            padding (12, 10)
                            yalign 0.5
                            add active_inspect_hotspot["prop_image"] zoom (0.56 if renpy.variant("small") else 0.62)
                elif active_inspect_hotspot.get("prop_image"):
                    frame:
                        xalign 0.5
                        background Solid("#0D0816CC")
                        padding (12, 10)
                        add active_inspect_hotspot["prop_image"] xalign 0.5 zoom (0.64 if renpy.variant("small") else 0.70)

                viewport:
                    ymaximum (310 if renpy.variant("small") else 300)
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 10
                    vscrollbar_base_bar Solid("#1B132E")
                    vscrollbar_thumb Solid("#F4D08AA0")

                    vbox:
                        spacing 14
                        xfill True
                        for line in active_inspect_hotspot["lines"]:
                            text line:
                                font gui.text_font
                                size (32 if renpy.variant("small") else 26)
                                color "#EAE5F5"
                                line_spacing 6

                        for cid in active_inspect_hotspot.get("clues", []):
                            $ cl = CLUE_CATALOG.get(cid)
                            if cl:
                                frame:
                                    xfill True
                                    background Solid("#261C3DF0")
                                    padding (22, 16)
                                    vbox:
                                        spacing 6
                                        xfill True
                                        text "✦ BİLET & NOTLAR'A KAYDEDİLDİ":
                                            font gui.mono_font
                                            size (22 if renpy.variant("small") else 18)
                                            color MS_GOLD
                                        text (cl["title"] + " (" + cl["time"] + ")"):
                                            font gui.text_font
                                            size (30 if renpy.variant("small") else 25)
                                            color "#FFFFFF"
                                        if cl.get("contradiction"):
                                            text ("Çelişki: " + cl["contradiction"]):
                                                font gui.text_font
                                                size (26 if renpy.variant("small") else 22)
                                                color MS_SILVER_CYAN

                textbutton "İncelemeyi Kapat":
                    xalign 1.0
                    action Hide("inspect_detail_overlay")
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (28 if renpy.variant("small") else 22)
                    text_color "#100A18"


## ============================================================================
## 4. BİLET & NOTLAR EKRANI (SEZON 1 — 3 BÖLÜM SEKMELİ KANIT DEFTERİ)
## ============================================================================

screen clues_screen():
    tag menu
    $ ch1_list = ms_clues_for_chapter(1)
    $ ch2_list = ms_clues_for_chapter(2)
    $ ch3_list = ms_clues_for_chapter(3)
    $ active_list = ch3_list if clues_tab == 3 else (ch2_list if clues_tab == 2 else ch1_list)

    use game_menu(_("Bilet & Notlar"), scroll="viewport"):
        vbox:
            spacing 18
            xfill True

            hbox:
                spacing 12
                textbutton ("Bölüm 01 (" + str(len(ch1_list)) + "/7)"):
                    action SetVariable("clues_tab", 1)
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 1 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 1 else "#D7D2E6")
                textbutton ("Bölüm 02 (" + str(len(ch2_list)) + "/7)"):
                    action SetVariable("clues_tab", 2)
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 2 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 2 else "#D7D2E6")
                textbutton ("Bölüm 03 (" + str(len(ch3_list)) + "/7)"):
                    action SetVariable("clues_tab", 3)
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 3 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 3 else "#D7D2E6")

            if current_chapter >= 3:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + " · Kemal: " + ms_rel_label("kemal", rel_kemal) + " · Arda: " + ms_rel_label("arda", rel_arda) + "\nNevin: " + ms_rel_label("nevin", rel_nevin) + " · Rasim Usta: " + ms_rel_label("rasim", rel_rasim)):
                    font gui.mono_font
                    size (21 if renpy.variant("small") else 17)
                    color MS_GOLD
            elif current_chapter >= 2:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + " · Kemal: " + ms_rel_label("kemal", rel_kemal) + " · Arda: " + ms_rel_label("arda", rel_arda) + " · Nevin: " + ms_rel_label("nevin", rel_nevin)):
                    font gui.mono_font
                    size (22 if renpy.variant("small") else 18)
                    color MS_GOLD
            else:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + "   ·   Kemal: " + ms_rel_label("kemal", rel_kemal) + "   ·   Arda: " + ms_rel_label("arda", rel_arda)):
                    font gui.mono_font
                    size (24 if renpy.variant("small") else 20)
                    color MS_GOLD

            if len(active_list) == 0:
                frame:
                    xfill True
                    background Frame("images/ui/panel_card.png", 52, 52)
                    padding (36, 30)
                    text "Bu bölümde henüz toplanmış bir kanıt yok. Sahnelerdeki işaretli nesneleri inceledikçe notların ve görsel kanıtların burada birikecek.":
                        size (32 if renpy.variant("small") else 26)
                        color "#C2BCD4"
            else:
                for cid in active_list:
                    $ cl = CLUE_CATALOG.get(cid)
                    if cl:
                        frame:
                            xfill True
                            background Frame("images/ui/panel_card.png", 52, 52)
                            padding (32, 24)
                            hbox:
                                spacing 26
                                xfill True

                                if cl.get("prop_image"):
                                    frame:
                                        background Solid("#0C0815E0")
                                        padding (10, 10)
                                        yalign 0.5
                                        add cl["prop_image"] zoom 0.34 xalign 0.5 yalign 0.5

                                vbox:
                                    spacing 10
                                    xfill True
                                    hbox:
                                        xfill True
                                        text cl["title"]:
                                            font gui.serif_font
                                            size (38 if renpy.variant("small") else 32)
                                            color "#F5EFE6"
                                        text cl["time"]:
                                            xalign 1.0
                                            yalign 0.5
                                            font gui.mono_font
                                            size (24 if renpy.variant("small") else 20)
                                            color MS_GOLD

                                    text (cl["date"] + " · " + cl["scene"] + " · İlgili: " + cl["characters"]):
                                        font gui.mono_font
                                        size (22 if renpy.variant("small") else 18)
                                        color MS_LAVENDER

                                    text cl["description"]:
                                        size (28 if renpy.variant("small") else 24)
                                        color "#E6E1F0"
                                        line_spacing 6

                                    if cl.get("contradiction"):
                                        frame:
                                            xfill True
                                            background Solid("#131F2CE0")
                                            padding (18, 12)
                                            text ("Çelişki: " + cl["contradiction"]):
                                                size (26 if renpy.variant("small") else 22)
                                                color MS_SILVER_CYAN


## ============================================================================
## 5. ANA MENÜ (GOTHIC-ANIME TITLE SCREEN — PC + MOBİL)
## ============================================================================

screen main_menu():
    tag menu

    $ has_existing_save = renpy.newest_slot() is not None

    add "bg rainy_city"
    add "fx moonlight_beams"
    add "fx midnight_rain"
    add "fx golden_motes"
    add "images/ui/vignette_gothic.png"
    add Solid("#0B071288")

    ## Sol sinematik tipografi ve filigranlı gotik menü bloğu
    frame:
        background Frame("images/ui/panel_card.png", 52, 52)
        xpos (60 if renpy.variant("small") else 108)
        yalign 0.5
        xsize (890 if renpy.variant("small") else 780)
        padding (56, 46)

        vbox:
            spacing 14
            xfill True

            text "YAMORA ORIGINAL GAMES · BÖLÜM 01 & 02":
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text "GECE YARISI\nİSTASYONUNDAN":
                font gui.serif_font
                size (76 if renpy.variant("small") else 68)
                color "#F7F2FA"
                line_spacing -6

            text "00:17 SON SEFER  ·  00:18 YIRTIK SAYFA":
                font gui.mono_font
                size (26 if renpy.variant("small") else 20)
                color MS_SILVER_CYAN

            add "images/ui/divider_gothic.png" xalign 0.0 zoom 0.68

            frame:
                background Solid("#1A122BA8")
                padding (20, 14)
                xfill True
                text "“Zaman bazen raylarda değil, söylenmeyen bir cümlede durur.”":
                    font gui.serif_italic_font
                    size (32 if renpy.variant("small") else 27)
                    color "#DCD6EB"

            null height 8

            vbox:
                spacing 12
                xfill True

                if has_existing_save:
                    textbutton "DEVAM ET (SON KAYIT)":
                        action Function(ms_continue_latest)
                        xfill True
                        background Frame("images/ui/btn_primary_idle.png", 24, 24)
                        hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                        padding (28, 16)
                        text_font gui.mono_font
                        text_size (30 if renpy.variant("small") else 23)
                        text_color "#100A18"

                    textbutton "BÖLÜM 01 — YENİ OYUN":
                        action Confirm(
                            "Yeni bir Bölüm 01 oyunu başlatılacak. Mevcut kayıt yuvaların Yükle ekranında korunur. Baştan başlamak istiyor musun?",
                            yes=Start(),
                        )
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (28, 14)
                        text_font gui.mono_font
                        text_size (28 if renpy.variant("small") else 21)
                        text_idle_color "#F2EEF8"
                        text_hover_color MS_GOLD
                else:
                    textbutton "BÖLÜM 01 — YENİ OYUN":
                        action Start()
                        xfill True
                        background Frame("images/ui/btn_primary_idle.png", 24, 24)
                        hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                        padding (28, 16)
                        text_font gui.mono_font
                        text_size (30 if renpy.variant("small") else 23)
                        text_color "#100A18"

                hbox:
                    spacing 12
                    xfill True
                    textbutton "BÖLÜM 02: 00:18":
                        action ShowMenu("ch02_start_picker")
                        xfill True
                        background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (18, 14)
                        text_font gui.mono_font
                        text_size (24 if renpy.variant("small") else 19)
                        text_idle_color MS_GOLD
                        text_hover_color "#FFE8B8"
                    textbutton "BÖLÜM 03: 00:19":
                        action ShowMenu("ch03_start_picker")
                        xfill True
                        background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (18, 14)
                        text_font gui.mono_font
                        text_size (24 if renpy.variant("small") else 19)
                        text_idle_color MS_SILVER_CYAN
                        text_hover_color "#E2F6FF"

                hbox:
                    spacing 12
                    xfill True
                    textbutton "KAYIT YÜKLE":
                        action ShowMenu("load")
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (14, 14)
                        text_font gui.mono_font
                        text_size (23 if renpy.variant("small") else 18)
                        text_idle_color "#F2EEF8"
                        text_hover_color MS_GOLD
                    textbutton ("SONLAR (" + str(len(persistent.unlocked_endings) + len(persistent.unlocked_ch02_endings) + len(persistent.unlocked_ch03_endings)) + "/9)"):
                        action ShowMenu("endings_gallery")
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (14, 14)
                        text_font gui.mono_font
                        text_size (23 if renpy.variant("small") else 18)
                        text_idle_color "#D7D2E6"
                        text_hover_color MS_GOLD
                    textbutton ("HATIRALAR (" + str(len(persistent.unlocked_memories)) + "/12)"):
                        action ShowMenu("memories_gallery")
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (14, 14)
                        text_font gui.mono_font
                        text_size (23 if renpy.variant("small") else 18)
                        text_idle_color "#D7D2E6"
                        text_hover_color MS_SILVER_CYAN

                hbox:
                    spacing 14
                    xfill True
                    textbutton "AYARLAR":
                        action ShowMenu("preferences")
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (22, 13)
                        text_font gui.mono_font
                        text_size (26 if renpy.variant("small") else 20)
                        text_idle_color "#D7D2E6"
                        text_hover_color MS_GOLD
                    textbutton "HAKKINDA":
                        action ShowMenu("about")
                        xfill True
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (22, 13)
                        text_font gui.mono_font
                        text_size (26 if renpy.variant("small") else 20)
                        text_idle_color "#D7D2E6"
                        text_hover_color MS_GOLD
                    if renpy.variant("pc"):
                        textbutton "ÇIKIŞ":
                            action Quit(confirm=False)
                            xfill True
                            background Frame("images/ui/btn_hud_idle.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            padding (22, 13)
                            text_font gui.mono_font
                            text_size 20
                            text_idle_color "#D7D2E6"
                            text_hover_color "#FFD6DC"


## Bölüm 02 Doğrudan Başlatma — Bölüm 01 Final Devir Seçici
screen ch02_start_picker():
    tag menu
    use game_menu(_("Bölüm 02: Başlangıç"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True

            text "BÖLÜM 01 FİNALİNİ SEÇEREK DOĞRUDAN BÖLÜM 02'YE BAŞLA":
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text "Bölüm 02'nin açılış sahnesi, elindeki belgeler ve karakterlerin yaklaşımı Bölüm 01'de ulaştığın finale göre değişir:":
                size (30 if renpy.variant("small") else 25)
                color "#DCD6EB"

            for eid, lbl_target in [
                ("eylul_yolu", "ch02_start_from_eylul"),
                ("kayip_kayit", "ch02_start_from_record"),
                ("gitmedigin_yer", "ch02_start_from_untraveled"),
            ]:
                $ ed = ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_endings
                button:
                    action Start(lbl_target)
                    xfill True
                    background Frame("images/ui/btn_choice_idle.png", 36, 36)
                    hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                    padding (38, 24)
                    vbox:
                        spacing 8
                        xfill True
                        hbox:
                            xfill True
                            text ed["title"]:
                                font gui.serif_font
                                size (40 if renpy.variant("small") else 34)
                                color "#F5EFE6"
                            text ("✓ AÇILDI" if unlocked else "DOĞRUDAN BAŞLAT →"):
                                xalign 1.0
                                yalign 0.5
                                font gui.mono_font
                                size 20
                                color (MS_GOLD if unlocked else MS_SILVER_CYAN)
                        text ed["summary"]:
                            size (27 if renpy.variant("small") else 23)
                            color "#D8D2E8"


## Bölüm 03 Doğrudan Başlatma — Bölüm 02 Final Devir Seçici (Sezon 1 Finali)
screen ch03_start_picker():
    tag menu
    use game_menu(_("Bölüm 03: Sezon 1 Finali"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True

            text "BÖLÜM 02 FİNALİNİ SEÇEREK DOĞRUDAN BÖLÜM 03'E BAŞLA":
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_SILVER_CYAN

            text "Sezon 1 Finali'nin açılış sahnesi, elindeki emanetler ve ilişkiler Bölüm 02'de ulaştığın sona göre şekillenir:":
                size (30 if renpy.variant("small") else 25)
                color "#DCD6EB"

            for eid, lbl_target in [
                ("c2_sahibine_ulasan_zarf", "ch03_start_from_letter"),
                ("c2_kirilan_suskunluk", "ch03_start_from_clock"),
                ("c2_ikinci_bilet", "ch03_start_from_departure"),
            ]:
                $ ed = CH02_ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_ch02_endings
                button:
                    action Start(lbl_target)
                    xfill True
                    background Frame("images/ui/btn_choice_idle.png", 36, 36)
                    hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                    padding (38, 24)
                    vbox:
                        spacing 8
                        xfill True
                        hbox:
                            xfill True
                            text ed["title"]:
                                font gui.serif_font
                                size (40 if renpy.variant("small") else 34)
                                color "#F5EFE6"
                            text ("✓ AÇILDI" if unlocked else "DOĞRUDAN BAŞLAT →"):
                                xalign 1.0
                                yalign 0.5
                                font gui.mono_font
                                size 20
                                color (MS_GOLD if unlocked else MS_SILVER_CYAN)
                        text ed["summary"]:
                            size (27 if renpy.variant("small") else 23)
                            color "#D8D2E8"


## ============================================================================
## 6. ORTAK OYUN MENÜSÜ ÇERÇEVESİ (KAYDET / YÜKLE / AYARLAR / GEÇMİŞ / NOTLAR)
## ============================================================================

screen game_menu(title, scroll=None, yinitial=0.0):
    style_prefix "game_menu"

    add "bg waiting_hall"
    add "fx moonlight_beams"
    add Solid("#0B0712D4")

    hbox:
        xfill True
        yfill True

        ## Sol Navigasyon Sütunu
        frame:
            background Solid("#110B1EEF")
            xsize (430 if renpy.variant("small") else 370)
            yfill True
            padding (34, 42)

            vbox:
                spacing 14
                xfill True

                text ("00:19 / PERON 3'ÜN ÖTESİ" if current_chapter >= 3 else ("00:18 / YIRTIK SAYFA" if current_chapter == 2 else "00:17 / SON SEFER")):
                    font gui.mono_font
                    size 19
                    color MS_GOLD

                text title:
                    font gui.serif_font
                    size 44
                    color "#F5EFE6"

                null height 18

                if not main_menu:
                    textbutton ("Bilet & Notlar (" + str(len(clues)) + ")"):
                        action ShowMenu("clues_screen")
                        xfill True
                        padding (16, 12)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (30 if renpy.variant("small") else 24)
                    textbutton "Diyalog Geçmişi":
                        action ShowMenu("history")
                        xfill True
                        padding (16, 12)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (30 if renpy.variant("small") else 24)
                    textbutton "Kaydet":
                        action ShowMenu("save")
                        xfill True
                        padding (16, 12)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (30 if renpy.variant("small") else 24)

                textbutton "Yükle":
                    action ShowMenu("load")
                    xfill True
                    padding (16, 12)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (30 if renpy.variant("small") else 24)

                textbutton "Sonlar Galerisi":
                    action ShowMenu("endings_gallery")
                    xfill True
                    padding (16, 12)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (30 if renpy.variant("small") else 24)

                textbutton "Hatıra & CG Galerisi":
                    action ShowMenu("memories_gallery")
                    xfill True
                    padding (16, 12)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (30 if renpy.variant("small") else 24)

                textbutton "Ayarlar":
                    action ShowMenu("preferences")
                    xfill True
                    padding (16, 12)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (30 if renpy.variant("small") else 24)

                textbutton "Hakkında":
                    action ShowMenu("about")
                    xfill True
                    padding (16, 12)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (30 if renpy.variant("small") else 24)

                if not main_menu:
                    textbutton "Ana Menüye Dön":
                        action MainMenu()
                        xfill True
                        padding (16, 12)
                        background Solid("#261529")
                        hover_background Solid("#3F1F3D")
                        text_size (28 if renpy.variant("small") else 22)

                null height 18

                textbutton "← Oyuna Dön":
                    action Return()
                    xfill True
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (20, 14)
                    text_font gui.mono_font
                    text_size (28 if renpy.variant("small") else 22)
                    text_color "#100A18"

        ## Sağ İçerik Alanı
        frame:
            background None
            xfill True
            yfill True
            padding (48, 44, 52, 44)

            if scroll == "viewport":
                viewport:
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    xfill True
                    yfill True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 10
                    vscrollbar_base_bar Solid("#1B132E")
                    vscrollbar_thumb Solid("#F4D08AA0")
                    transclude
            else:
                transclude


## Kaydet ve Yükle Ekranları (6 slot × 4 sayfa + Otomatik Kayıtlar)
screen save():
    tag menu
    use file_slots(_("Kaydet"))

screen load():
    tag menu
    use file_slots(_("Yükle"))

screen file_slots(title):
    use game_menu(title):
        vbox:
            spacing 24
            xfill True

            hbox:
                spacing 14
                textbutton "Otomatik":
                    action FilePage("auto")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    padding (18, 10)
                    text_selected_color MS_GOLD
                for p in range(1, 5):
                    textbutton str(p):
                        action FilePage(p)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        padding (18, 10)
                        text_selected_color MS_GOLD

            grid 3 2:
                spacing 22
                xfill True
                for i in range(1, 7):
                    button:
                        action FileAction(i)
                        xfill True
                        ysize 272
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (18, 16)
                        vbox:
                            spacing 10
                            xfill True
                            fixed:
                                xalign 0.5
                                xysize (320, 180)
                                add Solid("#120C1E")
                                add FileScreenshot(i) xalign 0.5 yalign 0.5
                            text FileTime(i, format=_("{#file_time}%d.%m.%Y %H:%M"), empty=_("Boş Kayıt Yuvası")):
                                font gui.mono_font
                                size 20
                                color MS_GOLD
                                xalign 0.5


## Ayarlar Ekranı (PC Ekran Modu + Ses Seviyesi + Metin & Oto Hızı)
screen preferences():
    tag menu
    use game_menu(_("Ayarlar"), scroll="viewport"):
        vbox:
            spacing 28
            xfill True

            if renpy.variant("pc") or renpy.variant("web"):
                vbox:
                    spacing 10
                    text "EKRAN MODU" font gui.mono_font size 22 color MS_GOLD
                    hbox:
                        spacing 16
                        textbutton "Pencere":
                            action Preference("display", "window")
                            background Frame("images/ui/btn_hud_idle.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                            padding (22, 12)
                            text_selected_color MS_GOLD
                        textbutton "Tam Ekran":
                            action Preference("display", "fullscreen")
                            background Frame("images/ui/btn_hud_idle.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                            padding (22, 12)
                            text_selected_color MS_GOLD

            vbox:
                spacing 12
                text "SES KONTROLÜ (Eksik ses dosyası oyunu etkilemez)" font gui.mono_font size 22 color MS_GOLD
                hbox:
                    spacing 20
                    textbutton "Tüm Sesleri Kapat / Aç":
                        action Preference("all mute", "toggle")
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        padding (22, 12)
                        text_selected_color MS_GOLD
                vbox:
                    spacing 6
                    text "Müzik Seviyesi" size 26
                    bar value Preference("music volume"):
                        xsize 620
                        ysize 18
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None
                vbox:
                    spacing 6
                    text "Ambiyans ve Efekt Seviyesi" size 26
                    bar value Preference("sound volume"):
                        xsize 620
                        ysize 18
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None

            vbox:
                spacing 12
                text "OKUMA VE OTO-İLERLEME" font gui.mono_font size 22 color MS_GOLD
                vbox:
                    spacing 6
                    text "Yazı Hızı" size 26
                    bar value Preference("text speed"):
                        xsize 620
                        ysize 18
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None
                vbox:
                    spacing 6
                    text "Otomatik İlerleme Bekleme Süresi" size 26
                    bar value Preference("auto-forward time"):
                        xsize 620
                        ysize 18
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None

            ## Canlı Ses Paketi Durumu (game/audio/*.ogg)
            $ au_loaded, au_total, au_details = ms_audio_pack_status()
            vbox:
                spacing 12
                xfill True
                text ("SES PAKETİ DURUMU (" + str(au_loaded) + " / " + str(au_total) + " .ogg YÜKLÜ)"):
                    font gui.mono_font
                    size 22
                    color (MS_GOLD if au_loaded == au_total else MS_SILVER_CYAN)
                frame:
                    xfill True
                    background Solid("#140E22D8")
                    padding (24, 18)
                    vbox:
                        spacing 10
                        xfill True
                        text "Gerçek .ogg ses dosyalarını game/audio/ klasörüne (veya tools/prepare_audio_pack.py ile) eklediğinde tüm kanallar otomatik devreye girer:":
                            size 22
                            color "#D0CAE0"
                        grid 2 6:
                            spacing 10
                            xfill True
                            for cue_id, cue_path, cue_ok in au_details:
                                text (("✓ " if cue_ok else "○ ") + cue_path):
                                    font gui.mono_font
                                    size 18
                                    color (MS_GOLD if cue_ok else "#8A849E")


## Hatıra & CG Galerisi Ekranı (12 Simgesel Sezon 1 Anısı — 0 Ek Görsel Kotası)
screen memories_gallery():
    tag menu
    use game_menu(_("Hatıra & CG Galerisi"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True
            text ("SEZON 1 HATIRALARI (AÇILAN: " + str(len(persistent.unlocked_memories)) + " / 12)"):
                font gui.mono_font
                size 22
                color MS_GOLD

            text "Hikâyede ziyaret ettiğin simgesel sahneler ve topladığın hatıralar burada kalıcı olarak açılır. Büyütmek için karta dokun:":
                size 25
                color "#D6D0E6"

            grid 2 6:
                spacing 22
                xfill True
                for item in MEMORY_GALLERY_CATALOG:
                    $ is_open = item["id"] in persistent.unlocked_memories
                    if is_open:
                        button:
                            action [SetVariable("active_cg_id", item["id"]), Show("cg_lightbox")]
                            xfill True
                            background Frame("images/ui/panel_card.png", 52, 52)
                            hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                            padding (22, 20)
                            vbox:
                                spacing 10
                                xfill True
                                fixed:
                                    xalign 0.5
                                    xysize (540, 304)
                                    add item["image"] xalign 0.5 yalign 0.5 zoom 0.281
                                text item["code"]:
                                    font gui.mono_font
                                    size 17
                                    color MS_GOLD
                                text item["title"]:
                                    font gui.serif_font
                                    size 30
                                    color "#F5EFE6"
                                text item["quote"]:
                                    font gui.serif_italic_font
                                    size 20
                                    color "#D0CAE0"
                    else:
                        frame:
                            xfill True
                            background Solid("#120C20CC")
                            padding (22, 20)
                            vbox:
                                spacing 10
                                xfill True
                                fixed:
                                    xalign 0.5
                                    xysize (540, 304)
                                    add Solid("#0B0714")
                                    text "KİLİTLİ HATIRA":
                                        xalign 0.5
                                        yalign 0.5
                                        font gui.mono_font
                                        size 22
                                        color "#625C78"
                                text item["code"]:
                                    font gui.mono_font
                                    size 17
                                    color "#726C86"
                                text "???":
                                    font gui.serif_font
                                    size 30
                                    color "#6A647E"
                                text "Bu hatırayı açmak için ilgili sahneye veya rotaya ulaş.":
                                    size 20
                                    color "#807A96"


## Tam Ekran CG / Hatıra Lightbox Görüntüleyici
screen cg_lightbox():
    modal True
    zorder 120
    $ cg = ms_get_gallery_item(active_cg_id)
    if cg:
        add Solid("#050309EC")
        add cg["image"] xalign 0.5 yalign 0.45 zoom (0.94 if renpy.variant("small") else 0.86)
        add "images/ui/vignette_gothic.png"

        frame:
            xalign 0.5
            yalign 0.96
            xsize (1760 if renpy.variant("small") else 1480)
            background Frame("images/ui/panel_dialogue.png", 56, 56)
            padding (46, 26)
            hbox:
                xfill True
                spacing 24
                vbox:
                    spacing 6
                    xfill True
                    text (cg["code"] + "  ·  " + cg["title"]):
                        font gui.mono_font
                        size 20
                        color MS_GOLD
                    text cg["quote"]:
                        font gui.serif_italic_font
                        size (30 if renpy.variant("small") else 25)
                        color "#F2EEF8"
                textbutton "Kapat ×":
                    yalign 0.5
                    action Hide("cg_lightbox")
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size 22
                    text_color "#100A18"


## Diyalog Geçmişi Ekranı (History)
screen history():
    tag menu
    predict False

    use game_menu(_("Diyalog Geçmişi"), scroll="viewport", yinitial=1.0):
        vbox:
            spacing 16
            xfill True
            if not _history_list:
                text "Henüz kaydedilmiş bir diyalog yok." color "#B8B3C8"
            for h in _history_list:
                frame:
                    xfill True
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    padding (24, 16)
                    vbox:
                        spacing 6
                        xfill True
                        if h.who:
                            text h.who:
                                substitute False
                                font gui.mono_font
                                size 22
                                color MS_GOLD
                        text h.what:
                            substitute False
                            size (30 if renpy.variant("small") else 25)
                            color "#EAE5F5"


## Sonlar Galerisi Ekranı (Bölüm 01: 3 Son + Bölüm 02: 3 Son)
screen endings_gallery():
    tag menu
    use game_menu(_("Sonlar Galerisi"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True
            text ("Bölüm 01 — 00:17 / Son Sefer (Açılan: " + str(len(persistent.unlocked_endings)) + " / 3)"):
                font gui.mono_font
                size 22
                color MS_GOLD

            for eid in ["eylul_yolu", "kayip_kayit", "gitmedigin_yer"]:
                $ ed = ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding (32, 24)
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "KİLİTLİ FİNAL"):
                            font gui.mono_font
                            size 20
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            font gui.serif_font
                            size 40
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                font gui.mono_font
                                size 19
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                size 25
                                color "#E4DFEC"
                            text ("Bölüm 02 İpucu: " + ed["hook"]):
                                font gui.serif_italic_font
                                size 25
                                color MS_GOLD
                        else:
                            text "Bu sona ulaşmak için farklı bir peron ve araştırma rotası dene.":
                                size 24
                                color "#8A849E"

            null height 10
            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.9

            text ("Bölüm 02 — 00:18 / Yırtık Sayfa (Açılan: " + str(len(persistent.unlocked_ch02_endings)) + " / 3)"):
                font gui.mono_font
                size 22
                color MS_SILVER_CYAN

            for eid in ["c2_sahibine_ulasan_zarf", "c2_kirilan_suskunluk", "c2_ikinci_bilet"]:
                $ ed = CH02_ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_ch02_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding (32, 24)
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "BÖLÜM 02 · KİLİTLİ FİNAL"):
                            font gui.mono_font
                            size 20
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            font gui.serif_font
                            size 40
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                font gui.mono_font
                                size 19
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                size 25
                                color "#E4DFEC"
                            text ("Bölüm 03 İpucu: " + ed["hook"]):
                                font gui.serif_italic_font
                                size 25
                                color MS_GOLD
                        else:
                            text "Bölüm 02'de farklı bir iz (Rıhtım Atölyesi / Alt Raf / Röle Odası) takip ederek bu sonu açabilirsin.":
                                size 24
                                color "#8A849E"

            null height 10
            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.9

            text ("Bölüm 03 — 00:19 / Peron 3'ün Ötesi · Sezon 1 Finali (Açılan: " + str(len(persistent.unlocked_ch03_endings)) + " / 3)"):
                font gui.mono_font
                size 22
                color MS_GOLD

            for eid in ["c3_sabah_treni", "c3_saat_ustasinin_mirasi", "c3_acik_ufuk"]:
                $ ed = CH03_ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_ch03_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding (32, 24)
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "SEZON 1 FİNALİ · KİLİTLİ"):
                            font gui.mono_font
                            size 20
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            font gui.serif_font
                            size 40
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                font gui.mono_font
                                size 19
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                size 25
                                color "#E4DFEC"
                            text ed["hook"]:
                                font gui.serif_italic_font
                                size 25
                                color MS_GOLD
                        else:
                            text "Bölüm 03'te Saat Kulesi, Eski Makas Kulübesi veya Peron 3 Vagonu yollarını deneyerek bu Sezon 1 finalini açabilirsin.":
                                size 24
                                color "#8A849E"


## Hakkında Ekranı
screen about():
    tag menu
    use game_menu(_("Hakkında"), scroll="viewport"):
        vbox:
            spacing 18
            xfill True
            text "[gui.about!t]" size 28 line_spacing 8


## Onay Penceresi (Yeni Oyun / Çıkış / Üzerine Yazma)
screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#07040CD0")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1180 if renpy.variant("small") else 860)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (50, 42)

        vbox:
            spacing 26
            xfill True
            text _(message):
                xalign 0.5
                text_align 0.5
                size (36 if renpy.variant("small") else 30)
                color "#F2EEF8"
            hbox:
                xalign 0.5
                spacing 28
                textbutton "EVET":
                    action yes_action
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (36, 14)
                    text_font gui.mono_font
                    text_size 26
                    text_color "#100A18"
                textbutton "HAYIR":
                    action no_action
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (36, 14)
                    text_font gui.mono_font
                    text_size 26
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD


## Bildirim Çubuğu (Yeni İpucu Toast)
screen notify(message):
    zorder 100
    frame:
        xalign 0.5
        ypos (115 if renpy.variant("small") else 92)
        background Frame("images/ui/btn_hud_selected.png", 18, 18)
        padding (28, 12)
        text "[message!tq]":
            font gui.mono_font
            size (26 if renpy.variant("small") else 21)
            color MS_GOLD

    timer 3.4 action Hide("notify")


## Rıfat Usta'nın Açılmış Veda Mektubu (Bölüm 02 Final 01 Özel Kartı)
screen letter_modal():
    modal True
    zorder 85
    add Solid("#07040CD8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1620 if renpy.variant("small") else 1120)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (48, 38)

        vbox:
            spacing 20
            xfill True

            text "ON YEDİ YILDIR AÇILMAMIŞ EMANET · RIFAT USTA'NIN VEDA MEKTUBU":
                xalign 0.5
                font gui.mono_font
                size (22 if renpy.variant("small") else 18)
                color MS_GOLD

            add "images/props/prop_c2_letter_open.png" xalign 0.5 zoom (0.98 if renpy.variant("small") else 1.08)

            textbutton "Mektubu Katla ve Devam Et →":
                xalign 1.0
                action Return(True)
                background Frame("images/ui/btn_primary_idle.png", 24, 24)
                hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                padding (44, 14)
                text_font gui.mono_font
                text_size (26 if renpy.variant("small") else 21)
                text_color "#100A18"


## Canlı 00:17 → 00:18 → 00:19 Serbest Kalan Saat Doruk Kartı (Bölüm 03 Sahne 06)
screen clock_release_modal():
    modal True
    zorder 85
    add Solid("#07040CE0")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1560 if renpy.variant("small") else 1040)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (54, 42)

        vbox:
            spacing 18
            xfill True

            text "ON YEDİ YIL SONRA İLK TAM VURUŞ · 00:17 → 00:18 → 00:19":
                xalign 0.5
                font gui.mono_font
                size (23 if renpy.variant("small") else 19)
                color MS_GOLD

            fixed:
                xalign 0.5
                xysize (440, 440)
                add "images/props/prop_clock_dial_0018.png" xalign 0.5 yalign 0.5 zoom 0.84
                add "images/props/prop_clock_hour.png" at ms_clock_hour_0017(0.84)
                add "images/props/prop_clock_minute.png" at ms_clock_minute_release_0018(0.84)

            text "Pirinç yelkovan on yedinci dişte son kez titriyor — sonra tok, berrak bir çan sesiyle kurtulup 00:18'e ve ötesine yürüyor.":
                xalign 0.5
                text_align 0.5
                font gui.serif_italic_font
                size (30 if renpy.variant("small") else 25)
                color "#E4DFEC"

            textbutton "00:18'e Adım At →":
                xalign 1.0
                action Return(True)
                background Frame("images/ui/btn_primary_idle.png", 24, 24)
                hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                padding (44, 14)
                text_font gui.mono_font
                text_size (26 if renpy.variant("small") else 21)
                text_color "#100A18"


## Bölüm 01 Sonu Sinematik Final Kartı (Bölüm 02'ye Kesintisiz Devam Düğmeli)
screen chapter_end_card(ending_id):
    modal True
    zorder 90

    $ ed = ENDING_CATALOG[ending_id]
    add Solid("#08050ED8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1620 if renpy.variant("small") else 1200)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                size (34 if renpy.variant("small") else 28)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ("Bölüm 02'ye Kalan İz: " + ed["hook"]):
                    font gui.serif_italic_font
                    size (32 if renpy.variant("small") else 26)
                    color MS_SILVER_CYAN

            text ("Bölüm 01 İpuçları: " + str(len(ms_clues_for_chapter(1))) + " / 7   ·   Açılan Sonlar: " + str(len(persistent.unlocked_endings)) + " / 3"):
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_LAVENDER

            null height 10

            hbox:
                spacing 14
                xalign 1.0
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 14)
                    text_font gui.mono_font
                    text_size (24 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Ana Menü":
                    action MainMenu(confirm=False)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 14)
                    text_font gui.mono_font
                    text_size (24 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Bölüm 02'ye Devam Et →":
                    action Return("continue_ch02")
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 21)
                    text_color "#100A18"


## Bölüm 02 Sonu Sinematik Final Kartı (Bölüm 03'e Kesintisiz Devam Düğmeli)
screen ch02_end_card(ending_id):
    modal True
    zorder 90

    $ ed = CH02_ENDING_CATALOG[ending_id]
    add Solid("#08050ED8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1620 if renpy.variant("small") else 1200)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                size (34 if renpy.variant("small") else 28)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ("Bölüm 03'e Kalan İz: " + ed["hook"]):
                    font gui.serif_italic_font
                    size (32 if renpy.variant("small") else 26)
                    color MS_SILVER_CYAN

            text ("Bölüm 02 İpuçları: " + str(len(ms_clues_for_chapter(2))) + " / 7   ·   Toplam Açılan Sonlar: " + str(len(persistent.unlocked_endings) + len(persistent.unlocked_ch02_endings) + len(persistent.unlocked_ch03_endings)) + " / 9"):
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_LAVENDER

            null height 10

            hbox:
                spacing 14
                xalign 1.0
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 14)
                    text_font gui.mono_font
                    text_size (24 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Ana Menü":
                    action MainMenu(confirm=False)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 14)
                    text_font gui.mono_font
                    text_size (24 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Bölüm 03'e Devam Et →":
                    action Return("continue_ch03")
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 21)
                    text_color "#100A18"


## Bölüm 03 — SEZON 1 FİNALİ KAPANIŞ KARTI
screen ch03_end_card(ending_id):
    modal True
    zorder 90

    $ ed = CH03_ENDING_CATALOG[ending_id]
    $ total_endings = len(persistent.unlocked_endings) + len(persistent.unlocked_ch02_endings) + len(persistent.unlocked_ch03_endings)
    add Solid("#08050ED8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1640 if renpy.variant("small") else 1240)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                size (33 if renpy.variant("small") else 27)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ed["hook"]:
                    font gui.serif_italic_font
                    size (31 if renpy.variant("small") else 25)
                    color MS_GOLD

            text ("Sezon 1 İpuçları: " + str(len(clues)) + " / 21 (B3: " + str(len(ms_clues_for_chapter(3))) + "/7)   ·   Açılan Sezon 1 Sonları: " + str(total_endings) + " / 9"):
                font gui.mono_font
                size (23 if renpy.variant("small") else 19)
                color MS_LAVENDER

            null height 10

            hbox:
                spacing 16
                xalign 1.0
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (24, 14)
                    text_font gui.mono_font
                    text_size (25 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Sonlar Galerisi (9)":
                    action ShowMenu("endings_gallery")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (24, 14)
                    text_font gui.mono_font
                    text_size (25 if renpy.variant("small") else 20)
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD
                textbutton "Ana Menüye Dön":
                    action MainMenu(confirm=False)
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (36, 14)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 21)
                    text_color "#100A18"
