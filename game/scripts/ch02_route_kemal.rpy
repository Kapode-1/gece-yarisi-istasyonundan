## ============================================================================
## BÖLÜM 02 — ROTA B: KEMAL (PERON 1 EKSENİ)
## Özgün Sahne 1: c2_s05b_lower_archive (Kilitli Alt Raf + Karbon Kopya Inspect)
## Özgün Sahne 2: c2_s07b_clockwork_room (Peron 1 & Canlı Saat Çarkları)
## ============================================================================

label c2_s05b_lower_archive:
    $ ms_set_scene_meta("c2_s05b_lower_archive", "21:20 / KİLİTLİ ALT RAF", "Kilitli Alt Raf")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg archive_room at ms_z_bg(-160, 1.22) with mist_fade
    show fx archive_lamp
    show fx golden_motes
    show fg archive_room
    camera at ms_cam3d_parallax_gentle
    show fx amber_aura
    show deniz neutral at ms_enter_left("deniz")
    show kemal guilty at ms_enter_right("kemal")

    narrator "Arşiv odası gece olunca daha dar görünüyor."
    narrator "Pirinç masa lambasının sıcak ışığı tozlu ciltlerin sırtında altın çizgiler bırakıyor; pencerenin dışında yağmur ince ince camı tıklatıyor."

    narrator "Kemal, masanın en altındaki dar meşe çekmecenin önüne eğiliyor."
    narrator "Avucundaki kararmış pirinç anahtarın dişleri kilitte sert bir tık sesiyle dönüyor."

    kemal "Bu çekmeceyi on yedi yıldır açmadım, Deniz."
    if ms_has_flag("flag_kemal_confronted") or ms_has_flag("flag_kemal_cold"):
        kemal "Dün gece yüzüme vurduğun korkaklığı bugün de tekrar etmeyeceğim. Rıfat Usta istifa ettiği sabah anahtarı bana bırakmıştı."
    elif ms_has_flag("flag_kemal_forgiven") or ms_has_flag("flag_kemal_empathy"):
        kemal "Dün gece bana söz hakkı verdiğin için bu çekmeceyi ilk kez birinin önünde açabiliyorum. Rıfat Usta istifa ettiği sabah anahtarı bana bırakmıştı."
    else:
        kemal "Rıfat Usta istifa ettiği sabah anahtarı bana bırakıp 'bir gün biri sorarsa göster' demişti."
    deniz "O zaman neden bunca yıl kimseye göstermediniz?"
    show kemal guilty at ms_react_sigh("right")
    narrator "Kemal derin bir nefes alıp masanın kenarına yaslanıyor."
    show kemal guilty at ms_right("kemal")
    kemal "Çünkü o gün gar şefi asıl sayfayı defterden gözümün önünde yırttı."
    kemal "'Sen yeni memursun, başını yakma' dedi. Elim titreyerek süpürgeyi tutup kenara çekildim."
    kemal "Akşam herkes çıkınca da kâğıdın altındaki mavi karbon yaprağını çöpten gizlice alıp buraya kilitledim."

    deniz "Yani o zamandan beri her şey bu çekmecedeydi."
    kemal "Evet. Atmaya gönlüm elvermedi, ortaya çıkarmaya da cesaretim yetmedi."

    narrator "Kemal çekmeceden şifreli küçük bir ahşap emanet kutusu çıkarıp masanın üstüne koyuyor."
    narrator "Kutunun pirinç plakasında 'R.U. 17' kazılı; kapağın yanındaki silik istifa damgası ise şimdiden (2026) tam on yedi yıl önceki o yıla işaret ediyor."

    ## MİNİ BULMACA #2: Rıfat Usta'nın R.U. 17 Emanet Kutusu (2009 — Yeni Şifre, Aşamalı İpuçlu)
    hide deniz with dissolve
    hide kemal with dissolve
    $ ms_puzzle_reset()
    camera at ms_cam3d_reset
    call screen puzzle_dial_lock(
        "R.U. 17 — Rıfat Usta'nın Emanet Kutusu",
        "Rıfat Usta'nın on yedi yıl önce istifa edip mühürlediği ahşap kutu dört haneli pirinç kilitle kapalı. Yırtık sayfanın ve istifasının dört haneli yılını kadranlara yerleştir.",
        "2009",
        "Gündüz garında gördüğün siyah ciltli defterin tarihini — yani şimdiki yıldan (2026) tam on yedi yıl gerisini düşün.",
        "Bilet & Notlar'daki 'Yırtık Sayfa' kaydına bak; 2026'dan 17 çıkarıldığında Rıfat Usta'nın istifa ettiği yıl ortaya çıkar.",
        "Dört haneli yıl iki binlerle başlar — iki bin dokuz yılının rakamlarını sırayla hizala."
    )
    camera at ms_cam3d_parallax_gentle

    ## ETKİLEŞİMLİ İNCELEME: Yırtık Sayfanın Mavi Karbon Kopyası
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c2_s05b_lower_archive",
        "Kutu açıldı! Masadaki mavi karbon kopyayı ve çevresindeki arşiv izlerini inceleyip 17 yıl önce yırtılan sayfanın aslını oku."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz tense at ms_left("deniz") with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    $ ms_add_fact("fact_c2_nevin_alive")
    $ ms_add_fact("fact_c2_rifat_gear")
    $ ms_add_fact("fact_c2_chief_coverup")

    show deniz soft at ms_react_shock("left")
    deniz "Kimse kaybolmamış..."
    show deniz soft at ms_left("deniz")
    deniz "Nevin Hanım arka servis kapısından yürüyüp çıkmış. Rıfat Usta da geçidi kızına bir zarf yetiştirmek için eliyle tutarken kilidi yamultmuş."
    kemal "Ve şef, 'yolcu kayıp' satırının altını boş bırakıp ertesi sabahın sayfasını yırttı."
    kemal "Soruşturma açılmasın, istasyonun adı çıkmasın diye koca bir geceyi yarım bıraktı."

    narrator "Kemal başını ellerinin arasına alıyor. Omuzlarından yılların yorgunluğu dökülüyor gibi."

    kemal "Yedi yıl önce senin gecende aynı geçit yine 00:17'de takıldığında neden öyle donup kaldığımı şimdi anlıyor musun?"
    kemal "Sadece işimden korkmadım — o eski şefin bana öğrettiği suskunluğu tekrar ettim."
    deniz "O sarı duyuru kâğıdını da bu yüzden çekmeceye sakladınız."
    kemal "Evet. İnsan bir kez sustu mu, ikinci seferde sesi hiç çıkmıyor."

    if ms_knows("fact_c2_bakery_address"):
        deniz "Nevin Hanım hâlâ bu şehirde, Kemal Bey."
        deniz "Rıhtım Sokak'ta babasının eski saatçi dükkânını işletiyor."
        show kemal neutral at ms_react_shock("right")
        kemal "Burada mı? Gerçekten burada mı?"
        show kemal guilty at ms_right("kemal")
        kemal "Bunca yıl gitti, bir daha dönmedi sanıyordum..."

    mono "Bir suskunluk başka bir suskunluğu büyütmüş."
    mono "On yedi yıl önceki şefin yırttığı sayfa, yedi yıl sonra benimle Eylül'ün gecesini yutmuş."

    menu:
        "Kemal'in itirafına nasıl karşılık vereceksin?"

        "“O zaman genç bir memurdunuz, Kemal Bey. Ama bu gece o zinciri kırma şansınız hâlâ var.”":
            $ ms_apply_choice("c2_05b_break_cycle", rel_deltas={"kemal": 12}, add_flags=["flag_c2_kemal_redeemed"])
            show kemal neutral at ms_react_nod("right")
            kemal "Haklısın."
            show kemal neutral at ms_right("kemal")
            kemal "On yedi yıl geç kaldım ama en azından bu defteri yalanla bırakmayacağım."

        "“On yedi yıl önce sustunuz, yedi yıl önce yine sustunuz. Bu kâğıtları saklamak kimseyi korumadı.”":
            $ ms_apply_choice("c2_05b_harsh_truth", rel_deltas={"kemal": -8}, add_flags=["flag_c2_kemal_guilt"])
            show deniz tense at ms_left("deniz") with dissolve
            show kemal guilty at ms_react_shiver("right")
            kemal "Korumadı. Sadece benim yükümü ağırlaştırdı."
            show kemal guilty at ms_right("kemal")
            kemal "Yine de bu gece yarım bırakmayacağım, Deniz."

    $ ms_play_sfx("brass_chime")
    show bg archive_room at ms_cam_tremor
    narrator "Tam o anda tavanın derinliklerinden ağır, tok bir pirinç çan sesi bütün arşivi titretiyor."
    narrator "Masadaki kalemler ve pirinç cetvel hafifçe yerinden oynuyor."

    kemal "Saat kulesinin çanı..."
    kemal "Peron 1'e inelim, Deniz. O kutunun içindekini görmen lazım."

    jump c2_s06_second_chime


## ============================================================================
## SAHNE 07B — İHTİMAL: PERON 1 (ON YEDİNCİ DİŞ — CANLI SAAT ÇARKLARI)
## ============================================================================
label c2_s07b_clockwork_room:
    $ ms_set_scene_meta("c2_s07b_clockwork_room", "00:17 / PERON 01 — ON YEDİNCİ DİŞ", "İhtimal: On Yedinci Diş")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("ambient_theme")
    $ ms_play_sfx("clock_tick")

    camera at ms_cam3d_reset
    scene bg platform_1 at ms_z_bg(-190, 1.25) with flash_amber
    show fx amber_aura
    show fx clockwork_gears
    show fg platform_1
    camera at ms_cam3d_parallax_gentle
    show fx amber_aura
    show fx clockwork_gears
    show fx golden_motes
    show deniz neutral at ms_left("deniz") with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    narrator "Peron 1'in kehribar ışıkları altında garip bir dinginlik var."
    narrator "Yüksek taş kemerlerin üstünde dev, soluk altın renkli bir saat çarkının gölgesi ağır ağır dönüyor — ama her on yedinci dişte takılıp hafifçe geri sıçrıyor."

    kemal "Bak, duyuyor musun? Kapı üstündeki saatin içi tam böyle vuruyor."
    kemal "İlerlemek istiyor ama tek bir eğik diş bırakmıyor."
    deniz "Mekanizmayı on yedi yıldır hiç mi açmadılar?"
    kemal "Kimse Rıfat Usta'nın kasasına dokunmak istemedi. Herkes bozuk deyip geçti."

    narrator "Kehribar ışık yoğunlaşırken peronun ucundaki eski ahşap vagonun camında on yedi yıl öncesinden bir yankı açılıyor."
    narrator "Genç Kemal, elinde mavi karbon yaprağıyla masanın başında; karşısında eski gar şefi defterden bir sayfayı yavaşça yırtıyor."

    narrator "Yankıdaki genç Kemal bir adım öne atılıyor — gerçekte hiç yapmadığı bir şeyi yapıyor."
    narrator "Şefin elindeki yırtık sayfayı geri isteyip masaya koyuyor: “O yolcu kayıp değil, efendim. Ve Rıfat Usta'nın zarfını kızına ulaştırmamız lazım.”"

    narrator "Yankıdaki eski şefin yüzü asılıyor; genç Kemal ertesi gün başka bir küçük istasyona sürülüyor, zor yıllar geçiriyor."
    narrator "Ama gece yatağına yattığında gözleri huzurlu. Ne yedi yıl sonra güney geçidi ihmal ediliyor ne de bir başka defter gizleniyor."

    mono "Yine masal değil. Doğruyu söylemenin de bir bedeli varmış — ama susmanın bedeli on yedi yıl sürmüş."

    narrator "Yankı altın bir toz bulutu gibi dağılıyor. Peron 1 yeniden ıslak taşları ve sıcak fenerleriyle gerçek hâline dönüyor."

    kemal "Eğer o sabah korkmasaydım, bugün burada bile olmayacaktım belki."
    kemal "Ama sizin geceniz de hiç yarım kalmayacaktı."

    narrator "Kemal elindeki küçük ahşap kutuyu açıyor."
    narrator "İçinden iki şey çıkıyor: 17. dişi bükülmüş küçük pirinç saat çarkı ve hiç açılmamış, üstünde kurşun kalemle “Nevin'e — 00:17” yazan soluk beyaz bir zarf."

    $ ms_add_clue("clue_c2_white_envelope", notify=True)
    $ ms_add_fact("fact_c2_envelope_owner")
    $ ms_add_memory("mem_c2_possibility_courage")

    kemal "Rıfat Usta bunu bana 'kızım dönerse ver' diye bıraktı."
    kemal "Ama ben utancımdan sormaya bile gidemedim. Artık bu emaneti saklamayacağım."

    menu:
        "Kemal açılmamış beyaz zarfı ve karbon kopyayı avucuna bırakıyor."

        "“Bu gece sadece zarfı değil, defterdeki o yırtık sayfayı da yerine koyalım, Kemal Bey.”":
            $ ms_apply_choice("c2_07b_restore_record", rel_deltas={"kemal": 10})
            show deniz soft at ms_left("deniz") with dissolve
            show kemal neutral at ms_react_nod("right")
            kemal "Evet."
            show kemal neutral at ms_right("kemal")
            kemal "On yedi yıl sonra ilk kez bir şeyi gizlemek yerine kayda geçirelim."

        "“Zarfı Nevin Hanım'a ulaştıracağım. Ama bu işin hesabı artık sizin vicdanınızda.”":
            $ ms_apply_choice("c2_07b_take_envelope", rel_deltas={"kemal": -2})
            show deniz tense at ms_left("deniz") with dissolve
            kemal "Anlıyorum, Deniz."
            kemal "Yeter ki on yedi yıl sonra sahibine ulaşsın."

    $ ms_play_sfx("clock_tick")
    narrator "Üç peronun kesiştiği ana geçitte fenerler hafifçe parlıyor. Son kararın vakti."

    jump c2_s08_the_envelope
