## ============================================================================
## BÖLÜM 03 — ROTA B: ESKİ MAKAS KULÜBESİ & 1966 YANKISI (KEMAL, ARDA & RASİM)
## Özgün Sahne 1: c3_s05b_signal_box (Eski Makas Kulübesi + 1966 Ozalit Inspect)
## Özgün Sahne 2: c3_s07b_founding_echo (İhtimal: 1966 Açılış Gecesi)
## ============================================================================

label c3_s05b_signal_box:
    $ ms_set_scene_meta("c3_s05b_signal_box", "00:08 / ESKİ MAKAS KULÜBESİ", "Eski Makas Kulübesi")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg c3_signal_box at ms_z_bg(-260, 1.09) with mist_fade
    show fx_midnight_rain
    show fx_signal_lantern
    show fg signal_box
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura

    narrator "Peron 3'ün ot bürümüş taş kenarından birkaç yüz metre yürüdüğümüzde sarmaşıklarla kaplı eski taş makas kulübesi beliriyor."
    narrator "İçeride uzun sıra hâlinde antik demir makas kolları dizili; yüksek kemerli pencerelerden yağmur ve sis süzülüyor. Tavandan asılı gaz lambasının sıcak ışığı odayı dolduruyor."

    show kemal neutral at ms_enter_left("kemal")
    show rasim warm at ms_enter_right("rasim")

    narrator "Köşedeki masada yetmişlerinin sonlarında, kısa beyaz sakallı, kasketli bir adam eski bir pirinç fenerin fitilini kısıyor. Kapının açıldığını duyunca başını sakinçe kaldırıyor."

    rasim "Kemal? Gece yarısına beş kala benim kulübeme en son yirmi yıl önce gelmiştin."
    kemal "Biliyorum, Rasim abi. Utancımdan gelemedim."
    rasim "Otur bakalım, çay taze. Yanındaki gençleri de tanıştır."

    hide kemal with dissolve
    show deniz neutral at ms_left("deniz") with dissolve

    deniz "Ben Deniz. Bu da Arda — garın yeni teknik sorumlusu."
    rasim "Hoş geldiniz, evlat. Arda, geçen hafta benim üçüncü hattın sensörüne kablo çeken delikanlı sensin demek?"

    hide deniz with dissolve
    show arda shocked at ms_react_shock("left")

    arda "Beni gördünüz mü?! Kimse o hatta inmiyor sanıyordum!"
    show arda excited at ms_left("arda")
    rasim "Ben bu rayın üstünde altmış yıl yaşadım, oğlum. Çakıl taşı yerinden oynasa duyarım."

    hide arda with dissolve
    show deniz neutral at ms_left("deniz") with dissolve

    deniz "Rasim Usta... Bize 1966'da bu garın açıldığı geceyi ve Peron 3'ü anlatabilir misiniz?"
    narrator "Rasim Usta kısa bir an duvardaki demir makas kollarına bakıyor, sonra masanın altından pirinç kilitli eski ozalit sandığını çıkarıyor."

    rasim "Herkes 00:17'yi garip bir uğursuzluk sanıyor. Şu sandığın kuruluş yılını çevir de Mimar Halit Bey'in kendi el yazısını gör, evlat."

    ## MİNİ BULMACA #3: 1966 Kuruluş Sandığı Kilidi (1966 — Aşamalı İpuçlu)
    hide deniz with dissolve
    hide rasim with dissolve
    $ ms_puzzle_reset()
    camera at ms_cam3d_reset
    call screen puzzle_dial_lock(
        "Mimar Halit Bey'in Kuruluş Ozalit Sandığı",
        "Rasim Usta'nın altmış yıldır sakladığı mimari plan sandığı istasyonun açılış yılıyla kilitli. Dört haneli kuruluş yılını kadranlara yerleştir.",
        "1966",
        "Saat kulesindeki döküm plakette ya da Rasim Usta'nın altmış yıl önceki açılış anısında geçen yılı düşün.",
        "Bilet & Notlar'daki 'Kuruluş Plaketi' kaydına bak; şimdiki yıldan (2026) tam altmış yıl geriye git.",
        "İstasyon bin dokuz yüz altmış altı yılında açıldı — bu dört rakamı sırayla hizala."
    )
    camera at ms_cam3d_parallax_gentle

    ## ETKİLEŞİMLİ İNCELEME: Mimar Halit Bey'in 1966 Mavi Ozalit Planı
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c3_s05b_signal_box",
        "Sandık açıldı! Masaya yayılan mavi ozalit planı ve 1966 demir makas kollarını incele."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz soft at ms_left("deniz") with dissolve
    show rasim warm at ms_right("rasim") with dissolve

    $ ms_add_fact("fact_c3_ferry_0017")
    $ ms_add_fact("fact_c3_coastal_spur")
    $ ms_add_fact("fact_c3_founding_1966")

    deniz "Son kıyı vapuru 00:05'te yanaşıyormuş. Rıhtım yokuşu on iki dakika — son tren tam 00:17'de kalksın ki kimse kapıda kalmasın."
    rasim "Aynen öyle, evlat. Mimar Halit Bey 'insanlar vedalaşmak için koşmasın' derdi."
    rasim "Sonra 1967'de bütçe kesildi; şu kapının ötesindeki kıyı feneri hattını yarım bıraktılar. En son makası kendi elimle kilitledim."

    hide deniz with dissolve
    show kemal guilty at ms_left("kemal") with dissolve

    kemal "Rasim abi... On yedi yıl önce Rıfat Usta kızına zarfı yetiştiremeyip istifa ettiğinde... ben o sabah şefin yırttığı sayfaya sustum."
    show rasim warm at ms_react_sigh("right")
    rasim "Biliyorum, Kemal. Rıfat o sabah buraya gelip ağlamadan bir bardak çay içti. 'Kemal kötü çocuk değil, sadece korktu' dedi."
    show rasim warm at ms_right("rasim")
    kemal "Bunu mu söyledi? Bana kırgın gitmedi mi?"
    rasim "Sana değil, kendi geç kalışına kırgındı. Dün gece o zarfın Nevin'e ulaştığını duyunca benim bile içim soğudu."

    hide kemal with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    mono "Altmış yıllık bir mimarın inceliği, on yedi yıllık bir babanın telaşı ve yedi yıllık bir yanlış anlama... Hepsi tek bir dakikanın içinde üst üste binmiş."

    menu:
        narrator "Rasim Usta, neredeyse altmış yıldır kilitli duran 3 numaralı demir makas kolunun yanına geçiyor."

        "“O makası bu gece son kez açalım, Rasim Usta. Yarım kalan bu hikâyeyi şafakta kapatalım.”":
            $ ms_apply_choice("c3_05b_open_switch", rel_deltas={"rasim": 10, "kemal": 6})
            show rasim warm at ms_react_nod("right")
            rasim "İşte neredeyse altmış yıldır beklediğim cümle buydu, evlat. Tut bakalım kolun ucundan."
            show rasim warm at ms_right("rasim")

        "“Bu hattı açarsak istasyonun sırrı gerçekten bitecek mi?”":
            $ ms_apply_choice("c3_05b_ask_closure", rel_deltas={"rasim": 5, "arda": 6})
            rasim "İstasyon sır saklamayı sevmez, evlat. İnsanlar yarım kalanı bitirdi mi o da susup dinlenir."

    ## YENİ MİNİ BULMACA (B3 ROTA B): 1966 Demir Makas Kolları
    hide deniz with dissolve
    hide rasim with dissolve
    $ ms_lever_reset()
    camera at ms_cam3d_reset
    call screen puzzle_switch_levers(
        "1966 Kıyı Feneri İskelesi — Makas Kilidini Aç",
        "Ana şehir hatlarını kapalı tutup yalnızca Peron 3 (Güney Makası) ile Kıyı Feneri İskelesi yolunu serbest bırak.",
        [False, False, True, True],
        ["PERON 01\n(Ana Hat)", "PERON 02\n(Ana Hat)", "GÜNEY MAKASI\n(Peron 3)", "KIYI FENERİ\n(İskele Hattı)"],
        "Şehir içi ana hatlar (Peron 01 ve Peron 02) kapalı kalmalı; yalnızca Peron 3 ve Kıyı Feneri kolları aşağı (AÇIK) çekilmeli.",
        "Kol 01 ve Kol 02'yi KAPALI bırak; Kol 03 (Güney Makası) ile Kol 04'ü (Kıyı Feneri) AÇIK konuma alıp Makasları Kilitle'ye bas."
    )
    camera at ms_cam3d_parallax_gentle

    $ ms_play_sfx("brass_chime")
    show fx_lever_3_pull
    camera at ms_cam3d_tremor
    narrator "3 numaralı demir makas kolu ağır, tok bir madeni sesle yerine oturuyor. Aynı saniyede uzaktaki saat kulesinden 00:18'in ilk berrak çanı yankılanıyor."

    jump c3_s06_zero_eighteen


## ============================================================================
## SAHNE 07B — İHTİMAL: 1966 AÇILIŞ GECESİ (KIYI FENERİ İSKELESİ)
## ============================================================================
label c3_s07b_founding_echo:
    $ ms_set_scene_meta("c3_s07b_founding_echo", "00:18 / KIYI FENERİ — 1966 YANKISI", "İhtimal: 1966 Açılış Gecesi")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c3_coastal_pier at ms_z_bg(-260, 1.09) with flash_amber
    show fx_lighthouse_beam
    show fx_cyan_mist
    show fg coastal_pier
    camera at ms_cam3d_pier_horizon
    show fx_amber_aura
    show fx_golden_motes
    show kemal neutral at ms_left("kemal") with dissolve
    show rasim warm at ms_right("rasim") with dissolve

    narrator "Makas kulübesinin arka kapısından çıkıp ıslak rayları takip ettiğimizde, sisin içinden taş iskele ve karşı burundaki sıcak deniz feneri beliriyor."
    narrator "Raylar tam denizin kıyısındaki ahşap tamponda bitiyor. Su durgun; üstünde gümüş ay ışığı ve fenerin kehribar yansıması geziniyor."

    rasim "İşte, 'Gitmediğin Yer' dedikleri yer burası, çocuklar."
    kemal "Çocukken babamla burada durduğumu hatırlıyorum... O zaman bile bu taş iskele bana ne kadar geniş görünüyordu."

    narrator "Sıcak kehribar ışık iskelenin taşlarını sararken 1966 açılış gecesinden dingin, kısa bir yankı beliriyor."
    narrator "İskelenin ucunda uzun paltolu Mimar Halit Bey, yanında henüz yirmili yaşlarındaki Rıfat Usta ve on sekiz yaşındaki kasketli çırak Rasim duruyor."
    narrator "Üçü de ceplerinden çıkardıkları cep saatlerine bakıp gülümsüyor. Mimar Halit Bey'in sakin sesi rüzgârla duyuluyor:"
    narrator "“Vapur 00:05'te yanaşır. Yokuş on iki dakika. Kimse sevdiğini beş dakika için kaçırmasın — saatimizi 00:17'ye bağlayalım.”"

    hide kemal with dissolve
    show arda excited at ms_left("arda") with dissolve

    arda "Bütün bu gar... hiçbir zaman insanları geçmişte tutmak için yapılmamış."
    rasim "Hiçbir zaman, oğlum. Garlar insanı tutmak için değil, kavuşturmak için yapılır."
    rasim "Yarım kaldığı için kırıldı. Ama kırılan şey de el birliğiyle onarılır."

    if rel_rasim >= 58:
        show rasim warm at ms_react_nod("right")
        rasim "Sana bir şey daha söyleyeyim, Deniz — o gece kolu birlikte çektiğimiz an anladım: Halit Bey planın kenarına 'rayın bittiği yerde fener yanar, korkmasınlar' yazmıştı. Bunu altmış yıldır kimseye okumamıştım."
        show rasim warm at ms_right("rasim")

    hide arda with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    narrator "1966 yankısı altın ışık tozlarına karışıp sakinçe sönüyor. Deniz feneri bir tam tur daha dönüyor."

    mono "Artık hiçbir korku kalmadı. Ne 00:17 bir lanet ne de Peron 3 bir çıkmaz sokak."

    menu:
        "Kemal derin bir nefes alıp yıllardır taşıdığı anahtar destesini elinde tartıyor."

        "“Kemal Bey, bu gece görevinizi başınız dik bitirdiniz. Artık huzurla dinlenmeyi hak ediyorsunuz.”":
            $ ms_apply_choice("c3_07b_kemal_peace", rel_deltas={"kemal": 10, "rasim": 6})
            hide rasim with dissolve
            show kemal neutral at ms_react_sigh("right")
            kemal "Sağ ol, Deniz. Altmış yıllık defterin son sayfasını yalansız kapatmak... bundan büyük huzur olmaz."
            show kemal neutral at ms_right("kemal")

        "“Arda, bu istasyonun hem makinelerini hem hikâyesini artık en iyi sen biliyorsun.”":
            $ ms_apply_choice("c3_07b_arda_torch", rel_deltas={"arda": 10, "rasim": 4})
            hide rasim with dissolve
            show arda excited at ms_react_nod("right")
            arda "Cihazları kapatıp insanı dinlemeyi öğrendim diyelim. Bu garı iyi koruyacağım, söz."
            show arda excited at ms_right("arda")

    $ ms_play_sfx("footsteps")
    narrator "İskelenin gar tarafından Eylül ve Nevin'in adımları duyuluyor. Altı kişi şafak öncesinde rayların bittiği yerde buluşuyor."

    jump c3_s08_beyond_the_rails
