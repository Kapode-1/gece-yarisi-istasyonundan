## ============================================================================
## BÖLÜM 02 — ROTA A: EYLÜL & NEVİN (PERON 2 EKSENİ)
## Özgün Sahne 1: c2_s05a_clockmaker_shop (Rıhtım Atölyesi + Canlı Dişli Inspect)
## Özgün Sahne 2: c2_s07a_possibility_nevin (Peron 2 — Söylenen Veda)
## ============================================================================

label c2_s05a_clockmaker_shop:
    $ ms_set_scene_meta("c2_s05a_clockmaker_shop", "21:15 / RIHTIM ATÖLYESİ", "Rıhtım Atölyesi")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c2_clockmaker_shop at ms_z_bg(-260, 1.09) with mist_fade
    show fx_shop_pendulum_a
    show fx_shop_pendulum_b
    show fx_shop_lamp
    show fx_midnight_rain
    show fg clockmaker_shop
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura

    narrator "Rıhtım Sokak No: 17'nin dar ahşap kapısını ittiğimizde üstteki küçük pirinç çıngırak yumuşak bir ses çıkarıyor."
    narrator "İçerisi eski kâğıt, makine yağı ve sıcak çay kokuyor. Duvar boyunca onlarca küçük saat düzenli, sakin bir ritimle işliyor."

    narrator "Yüksek gotik kemerli pencerenin ardında yağmur yeniden ince ince çiselemeye başlamış."
    narrator "Meşe tezgâhın başında, yuvarlak pirinç gözlüklü, saçlarına zarifçe ak düşmüş bir kadın başını kaldırmadan küçük bir cep saatini kapatıyor."

    show eylul neutral at ms_enter_left("eylul")
    show nevin stern at ms_enter_right("nevin")

    nevin "Kapıdaki tabelayı çevirmeyi unutmuşum. Saat dokuzdan sonra tamir almıyorum, çocuklar."
    eylul "Saat bırakmaya gelmedik, Nevin Hanım."
    eylul "Sadece birkaç dakikanızı alabilir miyiz?"

    narrator "Kadın büyütecini tezgâha bırakıp ilk kez başını kaldırıyor."
    narrator "Bakışı ne sert ne de telaşlı; uzun yıllar küçük parçalarla uğraşmış birinin sakin dikkati var."

    nevin "Adımı tabeladan mı okudunuz, yoksa eski bir yerden mi?"
    eylul "Tabelada sadece baş harfleriniz var. Asıl adını fırındaki yaşlı kadın söyledi."

    hide eylul with dissolve
    show deniz neutral at ms_left("deniz") with dissolve

    deniz "Eski tren garından geliyoruz. Kapı üstündeki büyük saat hakkında konuşmak istedik."

    show nevin stern at ms_react_shock("right")
    narrator "Nevin'in parmakları masadaki cımbızın üstünde bir saniyeliğine donuyor."
    narrator "Çok kısa bir duraksama — ama tezgâhtaki sarı lambanın altında gözden kaçmıyor."
    show nevin stern at ms_right("nevin")

    nevin "O istasyonun saatini babam kurdu."
    nevin "Ben tamir etmeye gitmem. Bırakın 00:17'de dursun."

    mono "Demek 00:17'de durduğunu zaten biliyor. Ve o istasyondan hiç uzaklaşmamış."

    deniz "Babanız Rıfat Usta... On yedi yıl önceki o geceye ait gar defterinde bir satır gördük."

    narrator "Nevin sandalyesini hafifçe geri itip pencereye bakıyor."
    narrator "Tezgâhın kenarında, sarı ışığın tam altında parlayan büyük, 60 dişli bir pirinç çark gözüme çarpıyor."

    ## ETKİLEŞİMLİ İNCELEME: Canlı Takılan 17. Diş Pirinç Çarkı
    hide deniz with dissolve
    hide nevin with dissolve
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c2_s05a_clockmaker_shop",
        "Atölye tezgâhını dikkatlice tara — sarı lambanın altında garın saatine ait eski bir parça ve Rıfat Usta'nın notları duruyor."
    )
    camera at ms_cam3d_parallax_gentle

    ## YENİ MİNİ BULMACA (B2 ROTA A): 60 Dişli Pirinç Çark & Kumpas Hizalama
    $ ms_gear_reset(4, 0)
    camera at ms_cam3d_reset
    call screen puzzle_gear_align(
        "Rıfat Usta'nın 60 Dişli Gar Çarkı",
        "Nevin'in tezgâhındaki 60 dişli pirinç çarkın hangi dişinin elle zorlanıp büküldüğünü mercek altına getir ve gar saatine uygun kumpas kalıbını seç.",
        17,
        1,
        ["98 mm Cep Saati Kumpası", "142 mm Gar Saati Kumpası", "210 mm Kule Sarkaç Kalıbı"],
        "Çarkı, kapı üstündeki saatin on yedi yıldır takılı kaldığı dakika dişine çevir; kalıp ise büyük duvar/gar saati ölçüsünde olmalı.",
        "Aktif dişi #17 / 60 konumuna getir ve '142 mm Gar Saati Kumpası' seçeneğini işaretleyip Mekanizmayı Hizala'ya bas."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz soft at ms_left("deniz") with dissolve
    show nevin stern at ms_right("nevin") with dissolve

    $ ms_add_fact("fact_c2_nevin_alive")
    $ ms_add_fact("fact_c2_rifat_gear")

    if ms_has_clue("clue_c2_nevin_gear"):
        deniz "Tezgâhınızdaki bu çarkın on yedinci dişi zorlanıp bükülmüş."
        deniz "Garın saati kendiliğinden bozulmamış — o gece birisi mekanizmayı elle tutmuş."
        nevin "Bunu babamın eski çekmecesinden çıkardım."
        nevin "Yedek çark değil; o geceden sonra söküp yenisini takmadan bıraktığı parça."

    nevin "Defterde hakkımda ne yazıyordu? 'Peron 3 yönünde kayıp' mı?"
    deniz "Evet. Ertesi sabahki sayfa da yırtılmış."
    narrator "Nevin kısa, buruk bir tebessümle çayından bir yudum alıyor."
    nevin "Kayıp falan olmadım."

    ## GEÇMİŞ FLASHBACK'İ — ON YEDİ YIL ÖNCE (PERON 03)
    camera at ms_cam3d_reset
    scene bg platform_3 at ms_z_bg(-260, 1.09) with flashback_in
    show fx_midnight_rain
    show fg platform_3
    show fx_flashback_frame
    camera at ms_cam3d_parallax_gentle
    narrator "{font=fonts/LabelMono.ttf}{size=20}{color=#F4D08A}ANILAR · ON YEDİ YIL ÖNCE · 00:17{/color}{/size}{/font}\n“O gece babama haber vermeden şehirden ayrılmaya karar verdim. Güney geçidi kilitliydi; yan kapıdan Peron 3'e çıktım. Trene binmedim — bavulumu bırakıp arka servis kapısından yürüdüm.”"

    camera at ms_cam3d_reset
    scene bg c2_clockmaker_shop at ms_z_bg(-260, 1.09) with flashback_in
    show fx_shop_pendulum_a
    show fx_shop_pendulum_b
    show fx_shop_lamp
    show fx_midnight_rain
    show fx_amber_aura
    show fg clockmaker_shop
    camera at ms_cam3d_parallax_gentle
    show deniz soft at ms_left("deniz") with dissolve
    show nevin stern at ms_right("nevin") with dissolve

    nevin "Sabah ilk otobüsle gittim. İnsanlar açıklayamadığı gidişlere 'kayıp' yazıyor."

    hide deniz with dissolve
    show eylul neutral at ms_left("eylul") with dissolve

    eylul "Peki yıllar sonra neden geri döndünüz, Nevin Hanım?"
    show nevin neutral at ms_react_sigh("right")
    nevin "Babam vefat ettiğinde bu dükkânı kapatmaya geldim."
    show nevin neutral at ms_right("nevin")
    nevin "Sonra tezgâhın başına oturdum... yarıda kalmış bir cep saatini topladım. Bir daha kilitleyip gidemedim."
    nevin "Ama o günden beri o garın kapısından tek bir adım bile atmadım."

    hide eylul with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    if ms_has_flag("flag_c2_together"):
        eylul "Sabah 'yanımda gel' demiştin — o yüzden bu kapıyı birlikte çalıyoruz, Deniz."
    elif ms_has_flag("flag_c2_driven"):
        eylul "Yine o saatin peşinden koştun ama en azından bu kez yaşayan bir insana geldik."

    mono "Yedi yıl önce Eylül'le yaşadığımız şeyin on yıl daha eski aynası."
    mono "Bir baba ile kızı, aynı kilitli geçidin iki yanında."

    menu:
        "Nevin'e babanın o gece geçidi neden durdurmaya çalıştığını nasıl söyleyeceksin?"

        "“Babanız sizi hapsetmek için değil, size bir şey yetiştirmek için o geçidi tutmaya çalışmış olabilir.”":
            $ ms_apply_choice("c2_05a_gentle_truth", rel_deltas={"nevin": 12, "eylul": 4}, add_flags=["flag_c2_nevin_softened"])
            show nevin neutral at ms_react_sigh("right")
            narrator "Nevin gözlüğünü çıkarıp masaya bırakıyor. Gözlerinin kenarındaki yorgunluk ilk kez yumuşuyor."
            show nevin neutral at ms_right("nevin")
            nevin "On yedi yıl boyunca bana kırgın olduğu için kapıyı kilitledi sandım."
            nevin "Ama... bunu söylerken sesin boş konuşmuyor, genç adam."

        "“Gar defterinde kayıp yazıyordu. Gerçeği bilmek istiyorsanız bu gece istasyona gelmelisiniz.”":
            $ ms_apply_choice("c2_05a_direct_push", rel_deltas={"nevin": -6}, add_flags=["flag_c2_nevin_guarded"])
            show deniz tense at ms_left("deniz") with dissolve
            show nevin stern at ms_right("nevin") with dissolve
            nevin "Bana ne yapmam gerektiğini söylemek için biraz gençsin."
            nevin "Ama madem yedi yıl önce aynı geçitte kalan sizmişsiniz... en azından kapıya kadar yürüyüp bakacağım."

    if ms_knows("fact_c2_key_initials"):
        deniz "Kemal'in sakladığı eski bir anahtar var, üstünde 'R.U. 17' kazılı."
        deniz "Babanızın istasyonda bıraktığı bir emanet hâlâ açılmadan duruyor olabilir."
        nevin "R.U. 17... Babam bütün özel çekmecelerine o işareti vururdu."

    narrator "Pencerenin dışından, ta gar yönünden tok ve ağır bir pirinç çan sesi rüzgârla birlikte rıhtıma kadar ulaşıyor."

    $ ms_play_sfx("brass_chime")
    show nevin neutral at ms_react_shiver("right")
    nevin "Garın çanı... Yirmi yıldır çalmamıştı."
    show nevin neutral at ms_right("nevin")
    nevin "Bekleyin, ceketimi alayım."

    jump c2_s06_second_chime


## ============================================================================
## SAHNE 07A — İHTİMAL: PERON 2 (SÖYLENEN VEDA — NEVİN & RIFAT USTA)
## ============================================================================
label c2_s07a_possibility_nevin:
    $ ms_set_scene_meta("c2_s07a_possibility_nevin", "00:17 / PERON 02 — SÖYLENEN VEDA", "İhtimal: Söylenen Veda")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg platform_2 at ms_z_bg(-260, 1.09) with flash_cyan
    show fx_cyan_mist
    show fg platform_2
    camera at ms_cam3d_platform2_glide
    show fx_moonlight_beams
    show fx_golden_motes
    show fx_crimson_petals
    show eylul warm at ms_left("eylul") with dissolve
    show nevin neutral at ms_right("nevin") with dissolve

    narrator "Peron 2'nin kemerleri altında gümüş-camgöbeği sis bu gece daha dingin."
    narrator "Beyaz zambaklar ıslak taşların kenarında ay ışığıyla parlıyor; kırmızı yapraklar havada ağır ağır süzülüyor."

    nevin "On yedi yıl... Bu taşların kokusunu unuttuğumu sanıyordum."
    eylul "İyi misiniz, Nevin Hanım?"
    nevin "İyiyim. Sadece... hiç bu kadar sessiz hatırlamıyordum."

    narrator "Rayların ilerisinde sis yavaşça aralanıyor. On yedi yıl öncesinin yağmurlu gecesinden berrak bir yankı beliriyor."
    narrator "Güney geçidinin demir kapısı kilitlenmemiş; elinde beyaz bir zarf tutan kır saçlı yaşlı bir adam nefes nefese perona çıkıyor."

    narrator "Karşısında otuz sekiz yaşındaki Nevin, elinde küçük deri bavuluyla duruyor."
    narrator "Babası ona bağırmıyor, bavulunu elinden almıyor. Sadece beyaz zarfı avucuna bırakıp alnından öpüyor."

    narrator "Yankının içinden yaşlı ustanın yorgun ama sıcak sesi duyuluyor:"
    narrator "“Kalman için koşmadım, kızım. Sadece gözlerine bakıp uğurlamak istedim. Bu dükkânın borcu senin yükün değil.”"

    show nevin neutral at ms_react_sigh("right")
    nevin "...Babam."
    show nevin neutral at ms_right("nevin")

    narrator "Ama sis hemen dağılmıyor. Bir hafta sonrasına kayıyor."
    narrator "O ihtimalde de Nevin yine sabah otobüsüne binmiş, yeni bir şehirde yorgun ama kendi ayakları üzerinde yürümeye başlamış."
    narrator "Birbirlerine kırılmamışlar — ama hayat yine de ikisini ayrı şehirlere götürmüş."

    eylul "Aynı dün gece bizim gördüğümüz gibi."
    eylul "Geçmişte başka bir şey olsaydı bile her şey bir anda kolaylaşmayacaktı... ama o kırgınlık hiç doğmayacaktı."

    hide eylul with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    narrator "Sis çekilirken Peron 2'nin boş ahşap bankının üzerinde, yağmurdan hiç ıslanmamış soluk beyaz bir zarf duruyor."
    narrator "Ön yüzünde kurşun kalemle tek bir satır: “Nevin'e — 00:17.”"

    $ ms_add_clue("clue_c2_white_envelope", notify=True)
    $ ms_add_fact("fact_c2_envelope_owner")
    $ ms_add_memory("mem_c2_possibility_farewell")

    nevin "Bu el yazısı... Yirmi yıl oldu görmeyeli."
    nevin "Mührü bile kırılmamış. Zarf hâlâ kapalı."

    mono "On yedi yıl geri gelmiyor — ama sahibine ulaşmamış tek bir cümle yıllar sonra doğru avuca düştü."

    menu:
        "Nevin elinde titreyen beyaz zarfla sana bakıyor."

        "“Acele etme, Nevin Hanım. Zarf artık sizin; hazır olduğunuzda açın.”":
            $ ms_apply_choice("c2_07a_respect_space", rel_deltas={"nevin": 10, "eylul": 6})
            show nevin neutral at ms_react_nod("right")
            nevin "Teşekkür ederim, Deniz. İkinize de."
            show nevin neutral at ms_right("nevin")
            nevin "Bazen insanın bir kapıyı kapatabilmesi için sadece başka birinin yanında durması yetiyormuş."

        "“İçinde ne yazdığını okuduğunuzda, belki bu istasyonun saati de ilk kez ilerler.”":
            $ ms_apply_choice("c2_07a_mention_clock", rel_deltas={"nevin": 4})
            nevin "Saat ilerlese de ilerlemese de..."
            nevin "Benim içimdeki saat az önce kırk dakikadan fazla ileri gitti."

    $ ms_play_sfx("clock_tick")
    narrator "Ana geçitten gelen yumuşak bir fener titreşimi üçümüzü de peronların birleştiği eşiğe çağırıyor."

    jump c2_s08_the_envelope
