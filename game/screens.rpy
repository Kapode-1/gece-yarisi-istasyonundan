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
    activate_sound "audio/ui_click.ogg"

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

## UI & İnceleme ATL Geçişleri (Ferah, akıcı giriş/çıkış ve keşif nabzı)
transform ms_ui_say_in:
    on show:
        alpha 0.0 yoffset 14
        easeout 0.18 alpha 1.0 yoffset 0
    on hide:
        easein 0.14 alpha 0.0 yoffset 10

transform ms_ui_choice_in:
    on show:
        alpha 0.0 yoffset 18
        easeout 0.22 alpha 1.0 yoffset 0
    on hide:
        easein 0.14 alpha 0.0 yoffset 10

transform ms_ui_modal_in:
    on show:
        alpha 0.0 zoom 0.96
        easeout 0.20 alpha 1.0 zoom 1.0
    on hide:
        easein 0.14 alpha 0.0 zoom 0.97

transform ms_hotspot_pulse:
    anchor (0.5, 0.5)
    alpha 0.44 zoom 0.96
    block:
        easein 1.15 alpha 0.80 zoom 1.06
        easeout 1.15 alpha 0.42 zoom 0.96
        repeat


## ============================================================================
## 1. DİYALOG EKRANI (SAY) + SİNEMATİK VİGNETTE + MİNİMAL ÜST HUD
## ============================================================================

screen say(who, what):
    style_prefix "say"

    ## Hafif gotik sinema vinyeti (960x540 VRAM optimize -> 2x ölçekli)
    add "fx_vignette"

    ## Üst İnce Sinematik HUD (PC + Mobil/Tablet Dokunmatik Uyumlu)
    $ is_mobile_hud = renpy.variant("small") or renpy.variant("touch")
    frame:
        background Solid("#0B0712BC")
        xfill True
        ysize (90 if is_mobile_hud else 72)
        padding (30, 8)
        yalign 0.0

        hbox:
            xfill True
            yalign 0.5

            vbox:
                spacing 2
                yalign 0.5
                text current_scene_tag:
                    substitute False
                    font gui.mono_font
                    size (23 if is_mobile_hud else 17)
                    color MS_GOLD
                text current_scene_title:
                    substitute False
                    font gui.serif_font
                    size (30 if is_mobile_hud else 23)
                    color "#F2EEF8"

            hbox:
                xalign 1.0
                yalign 0.5
                spacing (14 if is_mobile_hud else 12)

                textbutton "← Geri Al":
                    action Rollback()
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (24 if is_mobile_hud else 19)
                    text_idle_color "#D7D2E6"
                    text_hover_color MS_GOLD
                    text_insensitive_color "#5F5A72"

                textbutton ("Bilet & Notlar (" + str(len(clues)) + ")"):
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (24 if is_mobile_hud else 19)
                    text_idle_color MS_GOLD
                    text_hover_color "#FFE8B8"

                textbutton "Geçmiş":
                    action ShowMenu("history")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (24 if is_mobile_hud else 19)
                    text_idle_color "#D7D2E6"
                    text_hover_color MS_GOLD

                textbutton ("Oto: Açık" if _preferences.afm_enable else "Oto"):
                    action Preference("auto-forward", "toggle")
                    background Frame("images/ui/btn_hud_selected.png" if _preferences.afm_enable else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (24 if is_mobile_hud else 19)
                    text_idle_color (MS_GOLD if _preferences.afm_enable else "#D7D2E6")
                    text_hover_color "#FFE8B8"

                textbutton "Menü":
                    action ShowMenu("save")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (18, 10)
                    text_font gui.mono_font
                    text_size (24 if is_mobile_hud else 19)
                    text_idle_color "#D7D2E6"
                    text_hover_color MS_GOLD

    ## Alt Gotik Filigranlı Diyalog Paneli (Ferah & kompakt — karakterlerin %70-80'i görünür)
    window at ms_ui_say_in:
        id "window"
        xalign 0.5
        yalign gui.textbox_yalign
        xsize (1860 if renpy.variant("small") else 1660)
        ysize gui.textbox_height
        background Frame("images/ui/panel_dialogue.png", 52, 52)
        padding (0, 0)

        fixed:
            xfill True
            yfill True

            if who is not None:
                frame:
                    background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    padding ((22, 5) if renpy.variant("small") else (24, 6))
                    xpos 44
                    ypos (-20 if renpy.variant("small") else -22)
                    text who id "who":
                        font gui.name_text_font
                        size gui.name_text_size

            frame:
                background None
                xfill True
                yfill True
                padding ((48, 24, 56, 20) if renpy.variant("small") else (52, 26, 60, 22))

                text what id "what":
                    xfill True
                    yalign 0.5
                    line_spacing 6

            ## Sağ altta sade ilerleme göstergesi
            text "▾":
                xalign 0.982
                yalign 0.90
                font gui.mono_font
                size 24
                color MS_GOLD


screen quick_menu():
    pass


screen skip_indicator():
    zorder 100
    frame:
        xpos 36
        ypos (108 if renpy.variant("small") else 84)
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

    vbox at ms_ui_choice_in:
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
                yminimum (102 if renpy.variant("small") else 84)
                background Frame("images/ui/btn_choice_idle.png", 36, 36)
                hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                padding (44, 18)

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
                    substitute False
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

    ## Görsel Üzerindeki Gizemli Arama Noktaları (Keşfedilmemiş noktalar yumuşak nabız atar: 0.42 ↔ 0.80)
    for hs in hotspots:
        $ is_done = hs["id"] in inspected_hotspots
        $ idle_img = "images/ui/hotspot_done.png" if is_done else ("images/ui/hotspot_cyan.png" if hs["accent"] == "cyan" else "images/ui/hotspot_amber.png")
        $ hover_img = "images/ui/hotspot_done.png" if is_done else ("images/ui/hotspot_cyan_hover.png" if hs["accent"] == "cyan" else "images/ui/hotspot_amber_hover.png")

        vbox:
            anchor (0.5, 0.5)
            pos (hs["x"], hs["y"])
            spacing 6

            if is_done or inspect_hints_visible:
                imagebutton:
                    xalign 0.5
                    idle idle_img
                    hover hover_img
                    action Function(ms_inspect_hotspot, scene_id, hs["id"])
            else:
                imagebutton at ms_hotspot_pulse:
                    xalign 0.5
                    idle idle_img
                    hover hover_img
                    action Function(ms_inspect_hotspot, scene_id, hs["id"])

            if is_done or inspect_hints_visible:
                frame:
                    xalign 0.5
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    padding (16, 6)
                    text (("✓ " + hs["short"]) if is_done else "?"):
                        substitute False
                        font gui.mono_font
                        size (22 if renpy.variant("small") else 17)
                        color (MS_SILVER_CYAN if hs["accent"] == "cyan" else MS_GOLD)

    ## Alt Panel: Gizemli Keşif Yönergesi + İpucu Göster/Gizle + Bulunanlar + Devam Butonu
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
                substitute False
                font gui.text_font
                size (32 if renpy.variant("small") else 25)
                color "#E4DFEC"

            hbox:
                xfill True
                yalign 0.5

                hbox:
                    spacing 12
                    yalign 0.5
                    textbutton ("İpucu Işıkları: AÇIK" if inspect_hints_visible else "İpucu Göster"):
                        action ToggleVariable("inspect_hints_visible")
                        background Frame("images/ui/btn_hud_selected.png" if inspect_hints_visible else "images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (20, 12)
                        text_font gui.mono_font
                        text_size (22 if renpy.variant("small") else 18)
                        text_idle_color (MS_GOLD if inspect_hints_visible else "#D7D2E6")
                        text_hover_color MS_GOLD

                    for hs in hotspots:
                        $ is_done = hs["id"] in inspected_hotspots
                        if is_done or inspect_hints_visible:
                            textbutton (("✓ " + hs["short"]) if is_done else "◈ ???"):
                                action Function(ms_inspect_hotspot, scene_id, hs["id"])
                                background Frame("images/ui/btn_hud_selected.png" if is_done else "images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding (20, 12)
                                text_font gui.mono_font
                                text_size (22 if renpy.variant("small") else 18)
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


## İnceleme Detay Paneli — Tıklanabilir Tam Ekran Büyütmeli Gizem Nesnesi + Canlı Saat/Çark
screen inspect_detail_overlay():
    modal True
    zorder 60

    add Solid("#07040CD4")

    if active_inspect_hotspot is not None:
        frame at ms_ui_modal_in:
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
                            substitute False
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

                ## Tıklanınca Tam Ekran Okuma (prop_lightbox) Açılan Nesne Görseli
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
                        button:
                            background Solid("#0D0816CC")
                            hover_background Solid("#221738E8")
                            padding (12, 10)
                            yalign 0.5
                            action [Function(ms_play_sfx, "page_turn"), SetVariable("active_prop_image", active_inspect_hotspot["prop_image"]), SetVariable("active_prop_title", active_inspect_hotspot["label"]), Show("prop_lightbox")]
                            vbox:
                                spacing 6
                                add active_inspect_hotspot["prop_image"] zoom (0.54 if renpy.variant("small") else 0.60)
                                text "◈ Tam Ekran Büyüt":
                                    xalign 0.5
                                    font gui.mono_font
                                    size 15
                                    color MS_GOLD
                elif active_inspect_hotspot.get("prop_image"):
                    button:
                        xalign 0.5
                        background Solid("#0D0816CC")
                        hover_background Solid("#221738E8")
                        padding (12, 10)
                        action [Function(ms_play_sfx, "page_turn"), SetVariable("active_prop_image", active_inspect_hotspot["prop_image"]), SetVariable("active_prop_title", active_inspect_hotspot["label"]), Show("prop_lightbox")]
                        vbox:
                            spacing 6
                            add active_inspect_hotspot["prop_image"] xalign 0.5 zoom (0.62 if renpy.variant("small") else 0.68)
                            text "◈ Belgeyi / Görseli Tam Ekran Okumak İçin Tıkla":
                                xalign 0.5
                                font gui.mono_font
                                size 16
                                color MS_GOLD

                viewport:
                    ymaximum (300 if renpy.variant("small") else 285)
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
                                substitute False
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
                                            substitute False
                                            font gui.text_font
                                            size (30 if renpy.variant("small") else 25)
                                            color "#FFFFFF"
                                        if cl.get("contradiction"):
                                            text ("Çelişki: " + cl["contradiction"]):
                                                substitute False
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
                    action [Function(ms_play_sfx, "page_turn"), SetVariable("clues_tab", 1)]
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 1 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 1 else "#D7D2E6")
                textbutton ("Bölüm 02 (" + str(len(ch2_list)) + "/7)"):
                    action [Function(ms_play_sfx, "page_turn"), SetVariable("clues_tab", 2)]
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 2 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 2 else "#D7D2E6")
                textbutton ("Bölüm 03 (" + str(len(ch3_list)) + "/7)"):
                    action [Function(ms_play_sfx, "page_turn"), SetVariable("clues_tab", 3)]
                    background Frame("images/ui/btn_hud_selected.png" if clues_tab == 3 else "images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (20, 10)
                    text_font gui.mono_font
                    text_size (22 if renpy.variant("small") else 18)
                    text_idle_color (MS_GOLD if clues_tab == 3 else "#D7D2E6")

            if current_chapter >= 3:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + " · Kemal: " + ms_rel_label("kemal", rel_kemal) + " · Arda: " + ms_rel_label("arda", rel_arda) + "\nNevin: " + ms_rel_label("nevin", rel_nevin) + " · Rasim Usta: " + ms_rel_label("rasim", rel_rasim)):
                    substitute False
                    font gui.mono_font
                    size (21 if renpy.variant("small") else 17)
                    color MS_GOLD
            elif current_chapter >= 2:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + " · Kemal: " + ms_rel_label("kemal", rel_kemal) + " · Arda: " + ms_rel_label("arda", rel_arda) + " · Nevin: " + ms_rel_label("nevin", rel_nevin)):
                    substitute False
                    font gui.mono_font
                    size (22 if renpy.variant("small") else 18)
                    color MS_GOLD
            else:
                text ("Eylül: " + ms_rel_label("eylul", rel_eylul) + "   ·   Kemal: " + ms_rel_label("kemal", rel_kemal) + "   ·   Arda: " + ms_rel_label("arda", rel_arda)):
                    substitute False
                    font gui.mono_font
                    size (24 if renpy.variant("small") else 20)
                    color MS_GOLD

            if len(active_list) == 0:
                frame:
                    xfill True
                    background Frame("images/ui/panel_card.png", 52, 52)
                    padding (36, 30)
                    text "Bu bölümde henüz toplanmış bir kanıt yok. Sahneleri dikkatle inceledikçe notların ve tam ekran okunabilir belgelerin burada birikecek.":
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
                                    button:
                                        background Solid("#0C0815E0")
                                        hover_background Solid("#221738E8")
                                        padding (10, 10)
                                        yalign 0.5
                                        action [SetVariable("active_prop_image", cl["prop_image"]), SetVariable("active_prop_title", cl["title"]), Show("prop_lightbox")]
                                        vbox:
                                            spacing 6
                                            add cl["prop_image"] zoom 0.34 xalign 0.5 yalign 0.5
                                            text "◈ Büyüt":
                                                xalign 0.5
                                                font gui.mono_font
                                                size 14
                                                color MS_GOLD

                                vbox:
                                    spacing 10
                                    xfill True
                                    hbox:
                                        xfill True
                                        text cl["title"]:
                                            substitute False
                                            font gui.serif_font
                                            size (38 if renpy.variant("small") else 32)
                                            color "#F5EFE6"
                                        text cl["time"]:
                                            substitute False
                                            xalign 1.0
                                            yalign 0.5
                                            font gui.mono_font
                                            size (24 if renpy.variant("small") else 20)
                                            color MS_GOLD

                                    text (cl["date"] + " · " + cl["scene"] + " · İlgili: " + cl["characters"]):
                                        substitute False
                                        font gui.mono_font
                                        size (22 if renpy.variant("small") else 18)
                                        color MS_LAVENDER

                                    text cl["description"]:
                                        substitute False
                                        size (28 if renpy.variant("small") else 24)
                                        color "#E6E1F0"
                                        line_spacing 6

                                    if cl.get("contradiction"):
                                        frame:
                                            xfill True
                                            background Solid("#131F2CE0")
                                            padding (18, 12)
                                            text ("Çelişki: " + cl["contradiction"]):
                                                substitute False
                                                size (26 if renpy.variant("small") else 22)
                                                color MS_SILVER_CYAN


## ============================================================================
## 5. ANA MENÜ (GOTHIC-ANIME TITLE SCREEN — PC + MOBİL)
## ============================================================================

screen main_menu():
    tag menu

    $ has_existing_save = renpy.newest_slot() is not None

    add "bg rainy_city"
    add "fx_moonlight_beams"
    add "fx_midnight_rain"
    add "fx_vignette"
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

            text "YAMORA ORIGINAL GAMES · SEZON 1 (BÖLÜM 01–03)":
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text "GECE YARISI\nİSTASYONUNDAN":
                font gui.serif_font
                size (76 if renpy.variant("small") else 68)
                color "#F7F2FA"
                line_spacing -6

            text "00:17 SON SEFER  ·  00:18 YIRTIK SAYFA  ·  00:19 PERON 3'ÜN ÖTESİ":
                font gui.mono_font
                size (22 if renpy.variant("small") else 18)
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
                                substitute False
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
                            substitute False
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
                                substitute False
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
                            substitute False
                            size (27 if renpy.variant("small") else 23)
                            color "#D8D2E8"


## ============================================================================
## 6. ORTAK OYUN MENÜSÜ ÇERÇEVESİ (KAYDET / YÜKLE / AYARLAR / GEÇMİŞ / NOTLAR)
## ============================================================================

screen game_menu(title, scroll=None, yinitial=0.0):
    style_prefix "game_menu"

    add "bg waiting_hall"
    add "fx_moonlight_beams"
    add Solid("#0B0712D4")

    hbox:
        xfill True
        yfill True

        ## Sol Navigasyon Sütunu
        frame:
            background Solid("#110B1EEF")
            xsize (430 if renpy.variant("small") else 370)
            yfill True
            padding (34, 34)

            vbox:
                spacing 11
                xfill True

                text ("00:19 / PERON 3'ÜN ÖTESİ" if current_chapter >= 3 else ("00:18 / YIRTIK SAYFA" if current_chapter == 2 else "00:17 / SON SEFER")):
                    substitute False
                    font gui.mono_font
                    size 18
                    color MS_GOLD

                text title:
                    substitute False
                    font gui.serif_font
                    size 42
                    color "#F5EFE6"

                null height 10

                if not main_menu:
                    textbutton ("Bilet & Notlar (" + str(len(clues)) + ")"):
                        action ShowMenu("clues_screen")
                        xfill True
                        padding (16, 10)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (28 if renpy.variant("small") else 22)
                    textbutton "Diyalog Geçmişi":
                        action ShowMenu("history")
                        xfill True
                        padding (16, 10)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (28 if renpy.variant("small") else 22)
                    textbutton "Kaydet":
                        action ShowMenu("save")
                        xfill True
                        padding (16, 10)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        text_size (28 if renpy.variant("small") else 22)

                textbutton "Yükle":
                    action ShowMenu("load")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                textbutton "Sonlar Galerisi":
                    action ShowMenu("endings_gallery")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                textbutton "Hatıra & CG Galerisi":
                    action ShowMenu("memories_gallery")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                textbutton "Ayarlar":
                    action ShowMenu("preferences")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                textbutton "Yardım & Kontroller":
                    action ShowMenu("help")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                textbutton "Hakkında":
                    action ShowMenu("about")
                    xfill True
                    padding (16, 10)
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                    text_size (28 if renpy.variant("small") else 22)

                if not main_menu:
                    textbutton "Ana Menüye Dön":
                        action MainMenu()
                        xfill True
                        padding (16, 10)
                        background Solid("#261529")
                        hover_background Solid("#3F1F3D")
                        text_size (26 if renpy.variant("small") else 21)

                null height 10

                textbutton "← Oyuna Dön":
                    action Return()
                    xfill True
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (20, 12)
                    text_font gui.mono_font
                    text_size (26 if renpy.variant("small") else 21)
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
                spacing 20
                xfill True
                for i in range(1, 7):
                    $ slot_used = FileLoadable(i)
                    frame:
                        xfill True
                        ysize 318
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        padding (14, 14)
                        vbox:
                            spacing 8
                            xfill True
                            yfill True

                            button:
                                action FileAction(i)
                                xfill True
                                background None
                                hover_background Solid("#2A1E4466")
                                padding (4, 4)
                                vbox:
                                    spacing 6
                                    xfill True
                                    fixed:
                                        xalign 0.5
                                        xysize (300, 168)
                                        add Solid("#120C1E")
                                        add FileScreenshot(i) xalign 0.5 yalign 0.5 fit "contain"
                                    text (FileSaveName(i) if slot_used else "Boş Kayıt Yuvası"):
                                        substitute False
                                        font gui.serif_font
                                        size (22 if renpy.variant("small") else 20)
                                        color ("#F5EFE6" if slot_used else "#7B7491")
                                        xalign 0.5
                                        text_align 0.5

                            hbox:
                                xfill True
                                yalign 1.0
                                text FileTime(i, format=_("{#file_time}%d.%m.%Y %H:%M"), empty=_("—")):
                                    font gui.mono_font
                                    size (18 if renpy.variant("small") else 16)
                                    color MS_GOLD
                                    yalign 0.5
                                if slot_used:
                                    textbutton "Sil ×":
                                        xalign 1.0
                                        yalign 0.5
                                        action FileDelete(i)
                                        background Solid("#331724")
                                        hover_background Solid("#592238")
                                        padding (12, 4)
                                        text_font gui.mono_font
                                        text_size (18 if renpy.variant("small") else 15)
                                        text_idle_color "#F5B7C4"
                                        text_hover_color "#FFFFFF"


## Ayarlar Ekranı (PC Ekran Modu + Ses Seviyesi + Metin & Oto Hızı + Mobil Ölçek)
screen preferences():
    tag menu
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    use game_menu(_("Ayarlar"), scroll="viewport"):
        vbox:
            spacing (32 if is_mob else 26)
            xfill True

            if renpy.variant("pc") or renpy.variant("web"):
                vbox:
                    spacing 10
                    text "EKRAN MODU" font gui.mono_font size (26 if is_mob else 21) color MS_GOLD
                    hbox:
                        spacing 16
                        textbutton "Pencere":
                            action Preference("display", "window")
                            background Frame("images/ui/btn_hud_idle.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                            padding ((28, 16) if is_mob else (22, 12))
                            text_size (30 if is_mob else 24)
                            text_selected_color MS_GOLD
                        textbutton "Tam Ekran":
                            action Preference("display", "fullscreen")
                            background Frame("images/ui/btn_hud_idle.png", 18, 18)
                            hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                            selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                            padding ((28, 16) if is_mob else (22, 12))
                            text_size (30 if is_mob else 24)
                            text_selected_color MS_GOLD

            vbox:
                spacing (16 if is_mob else 12)
                text "SES KONTROLÜ (Eksik ses dosyası oyunu etkilemez)" font gui.mono_font size (25 if is_mob else 21) color MS_GOLD
                hbox:
                    spacing 20
                    textbutton "Tüm Sesleri Kapat / Aç":
                        action Preference("all mute", "toggle")
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        selected_background Frame("images/ui/btn_hud_selected.png", 18, 18)
                        padding ((28, 16) if is_mob else (22, 12))
                        text_size (30 if is_mob else 24)
                        text_selected_color MS_GOLD
                vbox:
                    spacing 8
                    text "Müzik Seviyesi" size (32 if is_mob else 26)
                    bar value Preference("music volume"):
                        xsize (920 if is_mob else 640)
                        ysize (28 if is_mob else 18)
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None
                vbox:
                    spacing 8
                    text "Ambiyans ve Efekt Seviyesi" size (32 if is_mob else 26)
                    bar value Preference("sound volume"):
                        xsize (920 if is_mob else 640)
                        ysize (28 if is_mob else 18)
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None

            vbox:
                spacing (16 if is_mob else 12)
                text "OKUMA VE OTO-İLERLEME" font gui.mono_font size (25 if is_mob else 21) color MS_GOLD
                vbox:
                    spacing 8
                    text "Yazı Hızı" size (32 if is_mob else 26)
                    bar value Preference("text speed"):
                        xsize (920 if is_mob else 640)
                        ysize (28 if is_mob else 18)
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None
                vbox:
                    spacing 8
                    text "Otomatik İlerleme Bekleme Süresi" size (32 if is_mob else 26)
                    bar value Preference("auto-forward time"):
                        xsize (920 if is_mob else 640)
                        ysize (28 if is_mob else 18)
                        left_bar Solid(MS_GOLD)
                        right_bar Solid("#261B3E")
                        thumb None

            ## Canlı Ses Paketi Durumu (game/audio/*.ogg)
            $ au_loaded, au_total, au_details = ms_audio_pack_status()
            vbox:
                spacing 12
                xfill True
                text ("SES PAKETİ DURUMU (" + str(au_loaded) + " / " + str(au_total) + " .ogg YÜKLÜ)"):
                    substitute False
                    font gui.mono_font
                    size (25 if is_mob else 21)
                    color (MS_GOLD if au_loaded == au_total else MS_SILVER_CYAN)
                frame:
                    xfill True
                    background Solid("#140E22D8")
                    padding (24, 18)
                    vbox:
                        spacing 10
                        xfill True
                        text "Tüm müzik, ortam ve arayüz ses dosyaları 44.1 kHz Stereo Ogg Vorbis olarak gömülüdür:":
                            size (26 if is_mob else 21)
                            color "#D0CAE0"
                        vpgrid:
                            cols (1 if is_mob else 2)
                            spacing 10
                            xfill True
                            for cue_id, cue_path, cue_ok in au_details:
                                text (("✓ " if cue_ok else "○ ") + cue_path):
                                    substitute False
                                    font gui.mono_font
                                    size (22 if is_mob else 18)
                                    color (MS_GOLD if cue_ok else "#8A849E")


## Hatıra & CG Galerisi Ekranı (12 Simgesel Sezon 1 Anısı — PC & Mobil Ölçekli)
screen memories_gallery():
    tag menu
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    use game_menu(_("Hatıra & CG Galerisi"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True
            text ("SEZON 1 HATIRALARI (AÇILAN: " + str(len(persistent.unlocked_memories)) + " / 12)"):
                substitute False
                font gui.mono_font
                size (26 if is_mob else 22)
                color MS_GOLD

            text "Hikâyede ziyaret ettiğin simgesel sahneler ve topladığın hatıralar burada kalıcı olarak açılır. Büyütmek için karta dokun:":
                size (30 if is_mob else 25)
                color "#D6D0E6"

            vpgrid:
                cols (1 if is_mob else 2)
                spacing 22
                xfill True
                for item in MEMORY_GALLERY_CATALOG:
                    $ is_open = item["id"] in persistent.unlocked_memories
                    if is_open:
                        button:
                            action [Function(ms_play_sfx, "page_turn"), SetVariable("active_cg_id", item["id"]), Show("cg_lightbox")]
                            xfill True
                            background Frame("images/ui/panel_card.png", 52, 52)
                            hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                            padding ((26, 22) if is_mob else (22, 20))
                            vbox:
                                spacing 10
                                xfill True
                                fixed:
                                    xalign 0.5
                                    xysize ((960, 540) if is_mob else (540, 304))
                                    add item["image"] xalign 0.5 yalign 0.5 zoom (0.50 if is_mob else 0.281)
                                text item["code"]:
                                    substitute False
                                    font gui.mono_font
                                    size (22 if is_mob else 17)
                                    color MS_GOLD
                                text item["title"]:
                                    substitute False
                                    font gui.serif_font
                                    size (38 if is_mob else 30)
                                    color "#F5EFE6"
                                text item["quote"]:
                                    substitute False
                                    font gui.serif_italic_font
                                    size (26 if is_mob else 20)
                                    color "#D0CAE0"
                    else:
                        frame:
                            xfill True
                            background Solid("#120C20CC")
                            padding ((26, 22) if is_mob else (22, 20))
                            vbox:
                                spacing 10
                                xfill True
                                fixed:
                                    xalign 0.5
                                    xysize ((960, 540) if is_mob else (540, 304))
                                    add Solid("#0B0714")
                                    text "KİLİTLİ HATIRA":
                                        xalign 0.5
                                        yalign 0.5
                                        font gui.mono_font
                                        size (28 if is_mob else 22)
                                        color "#625C78"
                                text item["code"]:
                                    substitute False
                                    font gui.mono_font
                                    size (22 if is_mob else 17)
                                    color "#726C86"
                                text "???":
                                    font gui.serif_font
                                    size (38 if is_mob else 30)
                                    color "#6A647E"
                                text "Bu hatırayı açmak için ilgili sahneye veya rotaya ulaş.":
                                    size (25 if is_mob else 20)
                                    color "#807A96"


## Tam Ekran CG / Hatıra Lightbox Görüntüleyici
screen cg_lightbox():
    modal True
    zorder 120
    $ cg = ms_get_gallery_item(active_cg_id)
    if cg:
        add Solid("#050309EC")
        add cg["image"] xalign 0.5 yalign 0.45 zoom (0.94 if renpy.variant("small") else 0.86)
        add "fx_vignette"

        frame at ms_ui_modal_in:
            xalign 0.5
            yalign 0.96
            xsize (1760 if renpy.variant("small") else 1480)
            background Frame("images/ui/panel_dialogue.png", 52, 52)
            padding (46, 24)
            hbox:
                xfill True
                spacing 24
                vbox:
                    spacing 6
                    xfill True
                    text (cg["code"] + "  ·  " + cg["title"]):
                        substitute False
                        font gui.mono_font
                        size (24 if renpy.variant("small") else 20)
                        color MS_GOLD
                    text cg["quote"]:
                        substitute False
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
                    text_size (26 if renpy.variant("small") else 22)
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
                                size (26 if renpy.variant("small") else 22)
                                color MS_GOLD
                        text h.what:
                            substitute False
                            size (30 if renpy.variant("small") else 25)
                            color "#EAE5F5"


## Sonlar Galerisi Ekranı (Bölüm 01 + Bölüm 02 + Bölüm 03 · PC & Mobil Ölçekli)
screen endings_gallery():
    tag menu
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    use game_menu(_("Sonlar Galerisi"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True
            text ("Bölüm 01 — 00:17 / Son Sefer (Açılan: " + str(len(persistent.unlocked_endings)) + " / 3)"):
                substitute False
                font gui.mono_font
                size (26 if is_mob else 22)
                color MS_GOLD

            for eid in ["eylul_yolu", "kayip_kayit", "gitmedigin_yer"]:
                $ ed = ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding ((36, 28) if is_mob else (32, 24))
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "KİLİTLİ FİNAL"):
                            substitute False
                            font gui.mono_font
                            size (24 if is_mob else 20)
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            substitute False
                            font gui.serif_font
                            size (46 if is_mob else 40)
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                substitute False
                                font gui.mono_font
                                size (23 if is_mob else 19)
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                substitute False
                                size (30 if is_mob else 25)
                                color "#E4DFEC"
                            text ("Bölüm 02 İpucu: " + ed["hook"]):
                                substitute False
                                font gui.serif_italic_font
                                size (29 if is_mob else 25)
                                color MS_GOLD
                        else:
                            text "Bu sona ulaşmak için farklı bir peron ve araştırma rotası dene.":
                                size (28 if is_mob else 24)
                                color "#8A849E"

            null height 10
            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.9

            text ("Bölüm 02 — 00:18 / Yırtık Sayfa (Açılan: " + str(len(persistent.unlocked_ch02_endings)) + " / 3)"):
                substitute False
                font gui.mono_font
                size (26 if is_mob else 22)
                color MS_SILVER_CYAN

            for eid in ["c2_sahibine_ulasan_zarf", "c2_kirilan_suskunluk", "c2_ikinci_bilet"]:
                $ ed = CH02_ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_ch02_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding ((36, 28) if is_mob else (32, 24))
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "BÖLÜM 02 · KİLİTLİ FİNAL"):
                            substitute False
                            font gui.mono_font
                            size (24 if is_mob else 20)
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            substitute False
                            font gui.serif_font
                            size (46 if is_mob else 40)
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                substitute False
                                font gui.mono_font
                                size (23 if is_mob else 19)
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                substitute False
                                size (30 if is_mob else 25)
                                color "#E4DFEC"
                            text ("Bölüm 03 İpucu: " + ed["hook"]):
                                substitute False
                                font gui.serif_italic_font
                                size (29 if is_mob else 25)
                                color MS_GOLD
                        else:
                            text "Bölüm 02'de farklı bir iz (Rıhtım Atölyesi / Alt Raf / Röle Odası) takip ederek bu sonu açabilirsin.":
                                size (28 if is_mob else 24)
                                color "#8A849E"

            null height 10
            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.9

            text ("Bölüm 03 — 00:19 / Peron 3'ün Ötesi · Sezon 1 Finali (Açılan: " + str(len(persistent.unlocked_ch03_endings)) + " / 3)"):
                substitute False
                font gui.mono_font
                size (26 if is_mob else 22)
                color MS_GOLD

            for eid in ["c3_sabah_treni", "c3_saat_ustasinin_mirasi", "c3_acik_ufuk"]:
                $ ed = CH03_ENDING_CATALOG[eid]
                $ unlocked = eid in persistent.unlocked_ch03_endings
                frame:
                    xfill True
                    background (Frame("images/ui/panel_card.png", 52, 52) if unlocked else Solid("#130D21CC"))
                    padding ((36, 28) if is_mob else (32, 24))
                    vbox:
                        spacing 8
                        xfill True
                        text (ed["code"] if unlocked else "SEZON 1 FİNALİ · KİLİTLİ"):
                            substitute False
                            font gui.mono_font
                            size (24 if is_mob else 20)
                            color (MS_GOLD if unlocked else "#78728C")
                        text (ed["title"] if unlocked else "???"):
                            substitute False
                            font gui.serif_font
                            size (46 if is_mob else 40)
                            color ("#F5EFE6" if unlocked else "#6A647E")
                        if unlocked:
                            text ed["platform"]:
                                substitute False
                                font gui.mono_font
                                size (23 if is_mob else 19)
                                color MS_SILVER_CYAN
                            text ed["summary"]:
                                substitute False
                                size (30 if is_mob else 25)
                                color "#E4DFEC"
                            text ed["hook"]:
                                substitute False
                                font gui.serif_italic_font
                                size (29 if is_mob else 25)
                                color MS_GOLD
                        else:
                            text "Bölüm 03'te Saat Kulesi, Eski Makas Kulübesi veya Peron 3 Vagonu yollarını deneyerek bu Sezon 1 finalini açabilirsin.":
                                size (28 if is_mob else 24)
                                color "#8A849E"


## Yardım & Kontroller Ekranı (PC F1 tuşu + Fare + Dokunmatik Kısayollar)
screen help():
    tag menu
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    use game_menu(_("Yardım & Kontroller"), scroll="viewport"):
        vbox:
            spacing 22
            xfill True

            text "KLAVYE, FARE VE DOKUNMATİK KISAYOLLARI":
                font gui.mono_font
                size (26 if is_mob else 21)
                color MS_GOLD

            frame:
                xfill True
                background Frame("images/ui/panel_card.png", 52, 52)
                padding (30, 24)
                vbox:
                    spacing 14
                    xfill True
                    text "KLAVYE & FARE (PC)":
                        font gui.mono_font
                        size (24 if is_mob else 19)
                        color MS_SILVER_CYAN
                    for key_lbl, desc_lbl in [
                        ("Sol Tık / Space / Enter", "Diyalogda bir sonraki satıra ilerler ve seçimleri onaylar."),
                        ("Sağ Tık / Esc", "Oyun menüsünü (Kaydet, Yükle, Ayarlar) açar veya kapatır."),
                        ("Fare Tekerleği Yukarı / PageUp", "Önceki satıra veya karara güvenle geri döner (Geri Al / Rollback)."),
                        ("H Tuşu", "Sahneyi temiz görmek için arayüzü ve diyalog kutusunu gizler."),
                        ("Ctrl (Basılı) / Tab", "Daha önce okunan metinleri hızlı geçirir (seçimlerde durur)."),
                        ("F / Alt+Enter", "Tam ekran ve pencere modu arasında geçiş yapar."),
                        ("F1", "Bu Yardım ve Kontroller ekranını açar."),
                    ]:
                        hbox:
                            spacing 18
                            xfill True
                            text key_lbl:
                                substitute False
                                xsize (420 if is_mob else 360)
                                font gui.mono_font
                                size (23 if is_mob else 18)
                                color MS_GOLD
                            text desc_lbl:
                                substitute False
                                size (25 if is_mob else 21)
                                color "#EAE5F5"

            frame:
                xfill True
                background Frame("images/ui/panel_card.png", 52, 52)
                padding (30, 24)
                vbox:
                    spacing 14
                    xfill True
                    text "DOKUNMATİK & MOBİL (ANDROID / TABLET)":
                        font gui.mono_font
                        size (24 if is_mob else 19)
                        color MS_SILVER_CYAN
                    for key_lbl, desc_lbl in [
                        ("Ekrana Dokun", "Diyalogda ilerler ve inceleme parıltılarını açar."),
                        ("← Geri Al (Üst HUD)", "Önceki diyaloga veya karar anına geri döner."),
                        ("Bilet & Notlar", "Toplanan 21 görsel kanıtı, çelişkileri ve ilişkileri gösterir."),
                        ("Belgeye Dokun", "Fotoğraf, mektup, harita ve defterleri tam ekran büyütür."),
                        ("İpucu Göster", "İnceleme sahnelerindeki gizli noktaları parlaklaştırır."),
                    ]:
                        hbox:
                            spacing 18
                            xfill True
                            text key_lbl:
                                substitute False
                                xsize (420 if is_mob else 360)
                                font gui.mono_font
                                size (23 if is_mob else 18)
                                color MS_GOLD
                            text desc_lbl:
                                substitute False
                                size (25 if is_mob else 21)
                                color "#EAE5F5"


## Hakkında Ekranı
screen about():
    tag menu
    use game_menu(_("Hakkında"), scroll="viewport"):
        vbox:
            spacing 20
            xfill True
            text "[gui.about!t]" size (31 if renpy.variant("small") else 28) line_spacing 8

            add "images/ui/divider_gothic.png" xalign 0.0 zoom 0.72

            hbox:
                spacing 16
                textbutton ("Ses & Lisans Künyesi (" + str(len(AUDIO_LICENSES_CATALOG)) + " Kaynak) →"):
                    action ShowMenu("licenses_screen")
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (25 if renpy.variant("small") else 20)
                    text_color "#100A18"


## Oyun İçi Ses & Lisans Künyesi Ekranı (CC BY / CC BY-SA / CC0 / Public Domain)
screen licenses_screen():
    tag menu
    use game_menu(_("Lisanslar & Künye"), scroll="viewport"):
        vbox:
            spacing 16
            xfill True

            text ("SES DOSYALARI LİSANS & ATIF KÜNYESİ (" + str(len(AUDIO_LICENSES_CATALOG)) + " KAYNAK)"):
                substitute False
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text "Bu yapımda kullanılan tüm müzik, ortam ve efekt kayıtları Wikimedia Commons üzerinden açık lisanslarla (Public Domain, CC0, CC BY ve CC BY-SA) sağlanmıştır. CC BY-SA lisanslı ses dosyaları üzerinde yapılan kırpma ve seviye düzenlemeleri aynı lisans altında paylaşılır.":
                substitute False
                size (25 if renpy.variant("small") else 21)
                color "#DCD6EB"
                line_spacing 5

            for item in AUDIO_LICENSES_CATALOG:
                frame:
                    xfill True
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    padding (24, 16)
                    vbox:
                        spacing 6
                        xfill True
                        hbox:
                            xfill True
                            text (item["file"] + "  ·  " + item["category"]):
                                substitute False
                                font gui.mono_font
                                size (21 if renpy.variant("small") else 17)
                                color MS_GOLD
                            text item["license"]:
                                substitute False
                                xalign 1.0
                                font gui.mono_font
                                size (20 if renpy.variant("small") else 16)
                                color MS_SILVER_CYAN
                        text (item["title"] + " — Yazar: " + item["author"]):
                            substitute False
                            font gui.serif_font
                            size (26 if renpy.variant("small") else 22)
                            color "#F5EFE6"
                        text ("Değişiklik: " + item["modifications"]):
                            substitute False
                            size (22 if renpy.variant("small") else 18)
                            color "#D4CEE4"
                        text ("Kaynak: " + item["source_url"]):
                            substitute False
                            font gui.mono_font
                            size (16 if renpy.variant("small") else 14)
                            color "#9E97B4"
                        text ("Lisans: " + item["license_url"]):
                            substitute False
                            font gui.mono_font
                            size (16 if renpy.variant("small") else 14)
                            color "#8A84A2"

            hbox:
                xalign 1.0
                textbutton "← Hakkında'ya Dön":
                    action ShowMenu("about")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (26, 12)
                    text_font gui.mono_font
                    text_size 20
                    text_idle_color "#EAE5F5"
                    text_hover_color MS_GOLD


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

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1620 if renpy.variant("small") else 1200)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                substitute False
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                substitute False
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                substitute False
                size (34 if renpy.variant("small") else 28)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ("Bölüm 02'ye Kalan İz: " + ed["hook"]):
                    substitute False
                    font gui.serif_italic_font
                    size (32 if renpy.variant("small") else 26)
                    color MS_SILVER_CYAN

            text ("Bölüm 01 İpuçları: " + str(len(ms_clues_for_chapter(1))) + " / 7   ·   Açılan Sonlar: " + str(len(persistent.unlocked_endings)) + " / 3"):
                substitute False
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

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1620 if renpy.variant("small") else 1200)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                substitute False
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                substitute False
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                substitute False
                size (34 if renpy.variant("small") else 28)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ("Bölüm 03'e Kalan İz: " + ed["hook"]):
                    substitute False
                    font gui.serif_italic_font
                    size (32 if renpy.variant("small") else 26)
                    color MS_SILVER_CYAN

            text ("Bölüm 02 İpuçları: " + str(len(ms_clues_for_chapter(2))) + " / 7   ·   Toplam Açılan Sonlar: " + str(len(persistent.unlocked_endings) + len(persistent.unlocked_ch02_endings) + len(persistent.unlocked_ch03_endings)) + " / 9"):
                substitute False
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

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1640 if renpy.variant("small") else 1240)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (56, 46)

        vbox:
            spacing 18
            xfill True

            text (ed["code"] + "  ·  " + ed["platform"]):
                substitute False
                font gui.mono_font
                size (24 if renpy.variant("small") else 20)
                color MS_GOLD

            text ed["title"]:
                substitute False
                font gui.serif_font
                size (72 if renpy.variant("small") else 64)
                color "#F7F2FA"

            add "images/ui/divider_gothic.png" xalign 0.5 zoom 0.95

            text ed["summary"]:
                substitute False
                size (33 if renpy.variant("small") else 27)
                color "#EAE5F5"
                line_spacing 8

            frame:
                xfill True
                background Solid("#131C2AE0")
                padding (24, 18)
                text ed["hook"]:
                    substitute False
                    font gui.serif_italic_font
                    size (31 if renpy.variant("small") else 25)
                    color MS_GOLD

            text ("Sezon 1 İpuçları: " + str(len(clues)) + " / 21 (B3: " + str(len(ms_clues_for_chapter(3))) + "/7)   ·   Açılan Sezon 1 Sonları: " + str(total_endings) + " / 9"):
                substitute False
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


## ============================================================================
## 7. TAM EKRAN BELGE / MEKTUP / FOTOĞRAF BÜYÜTME (PROP LIGHTBOX)
## ============================================================================
screen prop_lightbox():
    modal True
    zorder 140
    if active_prop_image:
        add Solid("#05030AF0")
        vbox:
            xalign 0.5
            yalign 0.5
            spacing 20

            text active_prop_title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (42 if renpy.variant("small") else 34)
                color MS_GOLD

            frame:
                xalign 0.5
                background Frame("images/ui/panel_card.png", 52, 52)
                padding (26, 22)
                add active_prop_image xalign 0.5 yalign 0.5 zoom (1.58 if renpy.variant("small") else 1.78)

            textbutton "Tam Ekranı Kapat ×":
                xalign 0.5
                action Hide("prop_lightbox")
                background Frame("images/ui/btn_primary_idle.png", 24, 24)
                hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                padding (42, 14)
                text_font gui.mono_font
                text_size (26 if renpy.variant("small") else 21)
                text_color "#100A18"


## ============================================================================
## 8. CANLI SAAT ARA SAHNESİ (00:16→00:17 / 00:17→00:18 / 00:18→00:19)
## ============================================================================
screen clock_transition_cutscene(time_header, caption, start_deg=96.0, end_deg=102.0, dial_img="images/props/prop_clock_dial.png"):
    modal True
    zorder 95
    add Solid("#06040CE6")

    frame:
        xalign 0.5
        yalign 0.5
        xsize (1500 if renpy.variant("small") else 1020)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (54, 42)

        vbox:
            spacing 18
            xfill True

            text time_header:
                substitute False
                xalign 0.5
                font gui.mono_font
                size (24 if renpy.variant("small") else 19)
                color MS_GOLD

            fixed:
                xalign 0.5
                xysize (430, 430)
                add dial_img xalign 0.5 yalign 0.5 zoom 0.82
                add "images/props/prop_clock_hour.png" at ms_clock_hour_0017(0.82)
                add "images/props/prop_clock_minute.png" at ms_clock_minute_sweep(start_deg, end_deg, 0.82)

            text caption:
                substitute False
                xalign 0.5
                text_align 0.5
                font gui.serif_italic_font
                size (30 if renpy.variant("small") else 25)
                color "#E4DFEC"

            textbutton "Devam Et →":
                xalign 1.0
                action Return(True)
                background Frame("images/ui/btn_primary_idle.png", 24, 24)
                hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                padding (40, 14)
                text_font gui.mono_font
                text_size (26 if renpy.variant("small") else 21)
                text_color "#100A18"


## ============================================================================
## 9. ETKİLEŞİMLİ GİZEM BULMACASI — 4 HANELİ PİRİNÇ KİLİT KADRANI (0 KOTA)
## ============================================================================
screen puzzle_dial_lock(title, riddle_text, target_code, hint_text, hint_2=None, hint_3=None):
    modal True
    zorder 85
    add Solid("#07040CE0")

    $ active_hint_label = "Gözlem Notu (1/3): "
    $ active_hint_body = hint_text
    if hint_3 is not None and puzzle_attempts >= 3:
        $ active_hint_label = "Açık İpucu (3/3): "
        $ active_hint_body = hint_3
    elif hint_2 is not None and puzzle_attempts >= 2:
        $ active_hint_label = "Yönlendirme (2/3): "
        $ active_hint_body = hint_2
    elif hint_2 is None:
        $ active_hint_label = "Gözlem Notu: "

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1560 if renpy.variant("small") else 1080)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (54, 40)

        vbox:
            spacing 20
            xfill True

            text "GİZEM BULMACASI · PİRİNÇ KİLİT":
                xalign 0.5
                font gui.mono_font
                size (22 if renpy.variant("small") else 18)
                color MS_GOLD

            text title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (44 if renpy.variant("small") else 36)
                color "#F7F2FA"

            text riddle_text:
                substitute False
                xalign 0.5
                text_align 0.5
                font gui.text_font
                size (28 if renpy.variant("small") else 24)
                color "#DCD6EB"
                line_spacing 6

            ## 4 Haneli Pirinç Kadran
            hbox:
                xalign 0.5
                spacing 24
                for idx, val in [(0, puzzle_d0), (1, puzzle_d1), (2, puzzle_d2), (3, puzzle_d3)]:
                    frame:
                        background Solid("#140D24F0")
                        padding (22, 16)
                        vbox:
                            spacing 10
                            xalign 0.5
                            textbutton "▲":
                                xalign 0.5
                                action Function(ms_puzzle_step, idx, 1)
                                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding (20, 8)
                                text_size 24
                                text_idle_color MS_GOLD
                            text str(val):
                                substitute False
                                xalign 0.5
                                font gui.mono_font
                                size 56
                                color "#F7F2FA"
                            textbutton "▼":
                                xalign 0.5
                                action Function(ms_puzzle_step, idx, -1)
                                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding (20, 8)
                                text_size 24
                                text_idle_color MS_GOLD

            frame:
                xfill True
                background Solid("#131C2AD8")
                padding (22, 14)
                text (active_hint_label + active_hint_body):
                    substitute False
                    xalign 0.5
                    text_align 0.5
                    font gui.serif_italic_font
                    size (24 if renpy.variant("small") else 21)
                    color MS_SILVER_CYAN

            if puzzle_feedback:
                text puzzle_feedback:
                    substitute False
                    xalign 0.5
                    font gui.mono_font
                    size 20
                    color ("#9AE6B4" if "AÇILDI" in puzzle_feedback else "#F6AD55")

            hbox:
                xfill True
                textbutton "Bilet & Notlar":
                    xalign 0.0
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (24, 14)
                    text_font gui.mono_font
                    text_size 20
                    text_idle_color MS_SILVER_CYAN
                    text_hover_color MS_GOLD

                hbox:
                    xalign 1.0
                    spacing 16
                    textbutton "Kadranı Sıfırla":
                        action Function(ms_puzzle_clear_digits)
                        background Frame("images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (26, 14)
                        text_font gui.mono_font
                        text_size 20
                        text_idle_color "#D7D2E6"
                        text_hover_color MS_GOLD
                    textbutton "Kilidi Dene →":
                        action If(("%d%d%d%d" % (puzzle_d0, puzzle_d1, puzzle_d2, puzzle_d3)) == target_code, true=[Function(ms_play_sfx, "puzzle_success"), Return(True)], false=Function(ms_puzzle_check, target_code))
                        background Frame("images/ui/btn_primary_idle.png", 24, 24)
                        hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                        padding (36, 14)
                        text_font gui.mono_font
                        text_size 22
                        text_color "#100A18"


## ============================================================================
## 10. BULMACA 2 — BELGE & ÇELİŞKİ EŞLEŞTİRME (EYLÜL & PERON 3 ROTALARI)
## ============================================================================
screen puzzle_contradiction_match(title, prompt_text, items, correct_pair, hint_1, hint_2):
    modal True
    zorder 85
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    $ hint_body = hint_2 if puzzle_attempts >= 2 else hint_1
    add Solid("#07040CE2")

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1660 if is_mob else 1240)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (48, 34)

        vbox:
            spacing 16
            xfill True

            text "KANIT KARŞILAŞTIRMASI · ÇELİŞKİ EŞLEŞTİR":
                xalign 0.5
                font gui.mono_font
                size (22 if is_mob else 18)
                color MS_GOLD

            text title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (42 if is_mob else 34)
                color "#F7F2FA"

            text prompt_text:
                substitute False
                xalign 0.5
                text_align 0.5
                size (27 if is_mob else 22)
                color "#DCD6EB"

            vpgrid:
                cols 2
                spacing 16
                xfill True
                for idx, card in enumerate(items):
                    $ is_sel = idx in puzzle_match_sel
                    button:
                        action Function(ms_match_toggle, idx)
                        xfill True
                        yminimum (142 if is_mob else 124)
                        background Frame("images/ui/btn_hud_selected.png" if is_sel else "images/ui/btn_choice_idle.png", 24, 24)
                        hover_background Frame("images/ui/btn_choice_hover.png", 36, 36)
                        padding (26, 16)
                        vbox:
                            spacing 6
                            xfill True
                            hbox:
                                xfill True
                                text card["tag"]:
                                    substitute False
                                    font gui.mono_font
                                    size (20 if is_mob else 16)
                                    color (MS_GOLD if is_sel else MS_SILVER_CYAN)
                                text ("✦ SEÇİLDİ" if is_sel else "○"):
                                    xalign 1.0
                                    font gui.mono_font
                                    size (20 if is_mob else 16)
                                    color (MS_GOLD if is_sel else "#7A7490")
                            text card["title"]:
                                substitute False
                                font gui.serif_font
                                size (29 if is_mob else 24)
                                color "#F7F2FA"
                            text card["detail"]:
                                substitute False
                                size (23 if is_mob else 19)
                                color "#D8D2E8"

            frame:
                xfill True
                background Solid("#131C2AD8")
                padding (20, 12)
                text (("Açık Yönlendirme: " if puzzle_attempts >= 2 else "Gözlem Notu: ") + hint_body):
                    substitute False
                    xalign 0.5
                    text_align 0.5
                    font gui.serif_italic_font
                    size (23 if is_mob else 20)
                    color MS_SILVER_CYAN

            if puzzle_feedback:
                text puzzle_feedback:
                    substitute False
                    xalign 0.5
                    font gui.mono_font
                    size (22 if is_mob else 19)
                    color ("#9AE6B4" if "DOĞRULANDI" in puzzle_feedback else "#F6AD55")

            hbox:
                xfill True
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 12)
                    text_font gui.mono_font
                    text_size (22 if is_mob else 19)
                    text_idle_color MS_SILVER_CYAN
                textbutton ("İki Kartı Karşılaştır (" + str(len(puzzle_match_sel)) + "/2) →"):
                    xalign 1.0
                    action If(ms_match_is_solved(correct_pair), true=[Function(ms_play_sfx, "puzzle_success"), Return(True)], false=Function(ms_match_check, correct_pair))
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (24 if is_mob else 20)
                    text_color "#100A18"


## ============================================================================
## 11. BULMACA 3 — ANALOG SİNYAL & TAMBUR AYARLAYICI (ARDA ROTALARI)
## ============================================================================
screen puzzle_signal_tuner(title, prompt_text, target_freq, target_phase, target_gain, hint_1, hint_2):
    modal True
    zorder 85
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    $ lock_pct = ms_sig_lock_pct(target_freq, target_phase, target_gain)
    $ hint_body = hint_2 if puzzle_attempts >= 2 else hint_1
    add Solid("#07040CE2")

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1600 if is_mob else 1160)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (48, 34)

        vbox:
            spacing 16
            xfill True

            text "OSİLOSKOP & TAMBUR AYARI · SİNYAL KİLİDİ":
                xalign 0.5
                font gui.mono_font
                size (22 if is_mob else 18)
                color MS_SILVER_CYAN

            text title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (42 if is_mob else 34)
                color "#F7F2FA"

            text prompt_text:
                substitute False
                xalign 0.5
                text_align 0.5
                size (26 if is_mob else 22)
                color "#DCD6EB"

            ## Canlı Sinyal Netliği Göstergesi
            frame:
                xfill True
                background Solid("#0D1520EC")
                padding (26, 16)
                vbox:
                    spacing 10
                    xfill True
                    hbox:
                        xfill True
                        text ("SİNYAL KİLİDİ: %" + str(lock_pct)):
                            substitute False
                            font gui.mono_font
                            size (24 if is_mob else 20)
                            color ("#9AE6B4" if lock_pct >= 100 else (MS_GOLD if lock_pct >= 75 else MS_SILVER_CYAN))
                        text ("NET KAYIT HAZIR" if lock_pct >= 100 else "PARAZİT FİLTRELENİYOR..."):
                            xalign 1.0
                            font gui.mono_font
                            size (20 if is_mob else 17)
                            color ("#9AE6B4" if lock_pct >= 100 else "#8F9BB0")
                    bar value StaticValue(lock_pct, 100):
                        xfill True
                        ysize (22 if is_mob else 16)
                        left_bar Solid("#9AE6B4" if lock_pct >= 100 else (MS_GOLD if lock_pct >= 75 else MS_SILVER_CYAN))
                        right_bar Solid("#1B2838")

            ## 3 Analog Ayar Kanalı (Frekans / Faz / Kazanç)
            vbox:
                spacing 12
                xfill True
                for kind, lbl, val, unit in [
                    ("freq", "Frekans Bandı", puzzle_sig_freq, " kHz"),
                    ("phase", "Zaman Fazı", puzzle_sig_phase, " ms"),
                    ("gain", "Tambur Kazancı", puzzle_sig_gain, " dB"),
                ]:
                    frame:
                        xfill True
                        background Solid("#140D24E8")
                        padding (22, 12)
                        hbox:
                            xfill True
                            yalign 0.5
                            spacing 16
                            text lbl:
                                substitute False
                                xsize (280 if is_mob else 240)
                                yalign 0.5
                                font gui.mono_font
                                size (23 if is_mob else 19)
                                color MS_GOLD
                            textbutton " − ":
                                action Function(ms_sig_step, kind, -1)
                                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding ((24, 10) if is_mob else (18, 8))
                                text_font gui.mono_font
                                text_size (28 if is_mob else 22)
                                text_idle_color MS_GOLD
                            bar value StaticValue(val, 10):
                                xfill True
                                yalign 0.5
                                ysize (22 if is_mob else 16)
                                left_bar Solid(MS_SILVER_CYAN)
                                right_bar Solid("#261B3E")
                            textbutton " + ":
                                action Function(ms_sig_step, kind, 1)
                                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding ((24, 10) if is_mob else (18, 8))
                                text_font gui.mono_font
                                text_size (28 if is_mob else 22)
                                text_idle_color MS_GOLD
                            text (str(val) + unit):
                                substitute False
                                xsize 110
                                xalign 1.0
                                text_align 1.0
                                yalign 0.5
                                font gui.mono_font
                                size (24 if is_mob else 20)
                                color "#F7F2FA"

            frame:
                xfill True
                background Solid("#131C2AD8")
                padding (20, 12)
                text (("Arda'nın İpucu: " if puzzle_attempts >= 2 else "Teknik Not: ") + hint_body):
                    substitute False
                    xalign 0.5
                    text_align 0.5
                    font gui.serif_italic_font
                    size (23 if is_mob else 20)
                    color MS_SILVER_CYAN

            if puzzle_feedback:
                text puzzle_feedback:
                    substitute False
                    xalign 0.5
                    font gui.mono_font
                    size (21 if is_mob else 18)
                    color ("#9AE6B4" if "KİLİTLENDİ" in puzzle_feedback else "#F6AD55")

            hbox:
                xfill True
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 12)
                    text_font gui.mono_font
                    text_size (22 if is_mob else 19)
                    text_idle_color MS_SILVER_CYAN
                textbutton "Sinyali Kilitle →":
                    xalign 1.0
                    action If(ms_sig_is_solved(target_freq, target_phase, target_gain), true=[Function(ms_play_sfx, "puzzle_success"), Return(True)], false=Function(ms_sig_check, target_freq, target_phase, target_gain))
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (24 if is_mob else 20)
                    text_color "#100A18"


## ============================================================================
## 12. BULMACA 4 — 60 DİŞLİ PİRİNÇ ÇARK & EŞAPMAN HİZALAMA (NEVİN & KULE)
## ============================================================================
screen puzzle_gear_align(title, prompt_text, target_tooth, target_pin, pin_options, hint_1, hint_2):
    modal True
    zorder 85
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    $ hint_body = hint_2 if puzzle_attempts >= 2 else hint_1
    $ gear_deg = -(puzzle_gear_tooth * 6.0)
    add Solid("#07040CE2")

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1620 if is_mob else 1180)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (48, 32)

        vbox:
            spacing 16
            xfill True

            text "SAATÇİ TEZGÂHI · 60 DİŞLİ PİRİNÇ ÇARK HİZALAMA":
                xalign 0.5
                font gui.mono_font
                size (22 if is_mob else 18)
                color MS_GOLD

            text title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (42 if is_mob else 34)
                color "#F7F2FA"

            text prompt_text:
                substitute False
                xalign 0.5
                text_align 0.5
                size (25 if is_mob else 21)
                color "#DCD6EB"

            hbox:
                xalign 0.5
                spacing 40
                ## Sol: Canlı dönen 60 dişli pirinç çark + üst mercek işareti
                vbox:
                    spacing 6
                    xalign 0.5
                    text "▼ MERCEK HİZASI ▼":
                        xalign 0.5
                        font gui.mono_font
                        size (19 if is_mob else 16)
                        color MS_SILVER_CYAN
                    fixed:
                        xalign 0.5
                        xysize (300, 300)
                        add Transform("images/props/prop_c2_gear_wheel.png", zoom=0.56, rotate=gear_deg) xalign 0.5 yalign 0.5
                    text ("AKTİF DİŞ: #" + str(puzzle_gear_tooth).zfill(2) + " / 60"):
                        substitute False
                        xalign 0.5
                        font gui.mono_font
                        size (24 if is_mob else 20)
                        color (MS_GOLD if puzzle_gear_tooth == target_tooth else "#F2EEF8")

                ## Sağ: Çark döndürme & eşapman/kumpas pimi seçici
                vbox:
                    spacing 16
                    yalign 0.5
                    xsize (620 if is_mob else 520)

                    text "1. ÇARKI MERCEK ALTINA ÇEVİR":
                        font gui.mono_font
                        size (21 if is_mob else 17)
                        color MS_GOLD
                    hbox:
                        spacing 12
                        for lbl, delta in [("−5 Diş", -5), ("−1 Diş", -1), ("+1 Diş", 1), ("+5 Diş", 5)]:
                            textbutton lbl:
                                action Function(ms_gear_step, delta)
                                background Frame("images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding ((20, 12) if is_mob else (16, 10))
                                text_font gui.mono_font
                                text_size (22 if is_mob else 18)
                                text_idle_color MS_GOLD

                    text "2. KUMPAS / EŞAPMAN KONUMU":
                        font gui.mono_font
                        size (21 if is_mob else 17)
                        color MS_SILVER_CYAN
                    vbox:
                        spacing 10
                        xfill True
                        for p_idx, p_lbl in enumerate(pin_options):
                            textbutton (("✦ " if puzzle_gear_pin == p_idx else "○ ") + p_lbl):
                                action Function(ms_gear_set_pin, p_idx)
                                xfill True
                                background Frame("images/ui/btn_hud_selected.png" if puzzle_gear_pin == p_idx else "images/ui/btn_hud_idle.png", 18, 18)
                                hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                                padding (20, 12)
                                text_font gui.mono_font
                                text_size (21 if is_mob else 18)
                                text_idle_color (MS_GOLD if puzzle_gear_pin == p_idx else "#DCD6EB")

            frame:
                xfill True
                background Solid("#131C2AD8")
                padding (18, 12)
                text (("Usta Notu: " if puzzle_attempts >= 2 else "Atölye Gözlemi: ") + hint_body):
                    substitute False
                    xalign 0.5
                    text_align 0.5
                    font gui.serif_italic_font
                    size (23 if is_mob else 20)
                    color MS_SILVER_CYAN

            if puzzle_feedback:
                text puzzle_feedback:
                    substitute False
                    xalign 0.5
                    font gui.mono_font
                    size (21 if is_mob else 18)
                    color ("#9AE6B4" if "HİZALANDI" in puzzle_feedback else "#F6AD55")

            hbox:
                xfill True
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 12)
                    text_font gui.mono_font
                    text_size (22 if is_mob else 19)
                    text_idle_color MS_SILVER_CYAN
                textbutton "Mekanizmayı Hizala →":
                    xalign 1.0
                    action If(ms_gear_is_solved(target_tooth, target_pin), true=[Function(ms_play_sfx, "puzzle_success"), Return(True)], false=Function(ms_gear_check, target_tooth, target_pin))
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (24 if is_mob else 20)
                    text_color "#100A18"


## ============================================================================
## 13. BULMACA 5 — 1966 MAKAS KULÜBESİ DEMİR KOL DİZİSİ (RASİM USTA ROTASI)
## ============================================================================
screen puzzle_switch_levers(title, prompt_text, target_states, lever_labels, hint_1, hint_2):
    modal True
    zorder 85
    $ is_mob = renpy.variant("small") or renpy.variant("touch")
    $ hint_body = hint_2 if puzzle_attempts >= 2 else hint_1
    add Solid("#07040CE2")

    frame at ms_ui_modal_in:
        xalign 0.5
        yalign 0.5
        xsize (1620 if is_mob else 1180)
        background Frame("images/ui/panel_card.png", 52, 52)
        padding (48, 34)

        vbox:
            spacing 18
            xfill True

            text "1966 ESKİ MAKAS KULÜBESİ · RAY KİLİDİ":
                xalign 0.5
                font gui.mono_font
                size (22 if is_mob else 18)
                color MS_GOLD

            text title:
                substitute False
                xalign 0.5
                font gui.serif_font
                size (42 if is_mob else 34)
                color "#F7F2FA"

            text prompt_text:
                substitute False
                xalign 0.5
                text_align 0.5
                size (26 if is_mob else 22)
                color "#DCD6EB"

            ## 4 Dökme Demir Makas Kolu
            hbox:
                xalign 0.5
                spacing (24 if is_mob else 28)
                for idx, lbl in enumerate(lever_labels):
                    $ is_open = puzzle_levers[idx]
                    button:
                        action Function(ms_lever_toggle, idx)
                        xsize (330 if is_mob else 238)
                        yminimum (260 if is_mob else 230)
                        background Frame("images/ui/btn_hud_selected.png" if is_open else "images/ui/btn_hud_idle.png", 18, 18)
                        hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                        padding (20, 18)
                        vbox:
                            spacing 12
                            xfill True
                            text ("KOL 0" + str(idx + 1)):
                                substitute False
                                xalign 0.5
                                font gui.mono_font
                                size (20 if is_mob else 16)
                                color (MS_GOLD if is_open else "#9892AC")
                            text lbl:
                                substitute False
                                xalign 0.5
                                text_align 0.5
                                font gui.serif_font
                                size (26 if is_mob else 22)
                                color "#F7F2FA"
                            frame:
                                xalign 0.5
                                xsize 140
                                ysize 68
                                background Solid("#1A353AE8" if is_open else "#2A1624E8")
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    text ("▼ AÇIK" if is_open else "▲ KAPALI"):
                                        xalign 0.5
                                        font gui.mono_font
                                        size (22 if is_mob else 18)
                                        color ("#9AE6B4" if is_open else "#F5B7C4")
                            text ("Kıyıya Aktif" if is_open else "Hatta Kilitli"):
                                xalign 0.5
                                font gui.mono_font
                                size (17 if is_mob else 14)
                                color (MS_SILVER_CYAN if is_open else "#88809B")

            frame:
                xfill True
                background Solid("#131C2AD8")
                padding (20, 12)
                text (("Rasim Usta'nın Notu: " if puzzle_attempts >= 2 else "1966 Planı: ") + hint_body):
                    substitute False
                    xalign 0.5
                    text_align 0.5
                    font gui.serif_italic_font
                    size (23 if is_mob else 20)
                    color MS_SILVER_CYAN

            if puzzle_feedback:
                text puzzle_feedback:
                    substitute False
                    xalign 0.5
                    font gui.mono_font
                    size (21 if is_mob else 18)
                    color ("#9AE6B4" if "AÇILDI" in puzzle_feedback else "#F6AD55")

            hbox:
                xfill True
                textbutton "Bilet & Notlar":
                    action ShowMenu("clues_screen")
                    background Frame("images/ui/btn_hud_idle.png", 18, 18)
                    hover_background Frame("images/ui/btn_hud_hover.png", 18, 18)
                    padding (22, 12)
                    text_font gui.mono_font
                    text_size (22 if is_mob else 19)
                    text_idle_color MS_SILVER_CYAN
                textbutton "Makasları Kilitle →":
                    xalign 1.0
                    action If(ms_lever_is_solved(target_states), true=[Function(ms_play_sfx, "puzzle_success"), Return(True)], false=Function(ms_lever_check, target_states))
                    background Frame("images/ui/btn_primary_idle.png", 24, 24)
                    hover_background Frame("images/ui/btn_primary_hover.png", 24, 24)
                    padding (32, 14)
                    text_font gui.mono_font
                    text_size (24 if is_mob else 20)
                    text_color "#100A18"
