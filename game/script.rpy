## ============================================================================
## GECE YARISI İSTASYONUNDAN — BÖLÜM 01: 00:17 / SON SEFER
## Giriş Noktası
## ============================================================================

label start:
    $ ms_stop_all_audio(fadeout=0.6)
    camera at ms_cam3d_reset
    scene black with mist_fade

    ## Açılış bölüm kartı
    centered "{font=fonts/LabelMono.ttf}{size=22}{color=#F4D08A}BÖLÜM 01{/color}{/size}{/font}\n\n{font=fonts/DisplaySerif.ttf}{size=64}00:17 — SON SEFER{/size}{/font}\n\n{font=fonts/DisplaySerif-Italic.ttf}{size=30}{color=#A6CBE0}“Bazı trenler bir yere gitmez. Bir ihtimale gider.”{/color}{/size}{/font}"

    jump s01_rainy_city
