## ============================================================================
## BÖLÜM 03 — ROTA C: HAREKET EDEN VAGON & RAYLARIN BİTTİĞİ YER (EYLÜL & ARDA)
## Özgün Sahne 1: c3_s05c_boarding_platform3 (Hareket Eden Vagon + Seyir Defteri Inspect)
## Özgün Sahne 2: c3_s07c_coastal_terminus (İhtimal: Kıyı Feneri İskelesi)
## ============================================================================

label c3_s05c_boarding_platform3:
    $ ms_set_scene_meta("c3_s05c_boarding_platform3", "00:08 / PERON 03 — HAREKET EDEN VAGON", "Hareket Eden Vagon")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene black with mist_fade
    show fx carriage_window_journey
    show fg carriage_mask
    show fx train_headlights
    camera at ms_cam3d_train_sway
    show fx train_headlights
    show deniz soft at ms_enter_left("deniz")
    show eylul warm at ms_enter_right("eylul")

    narrator "Peron 3 gişesinden yan yana iki boş bileti geçirdiğimizde eski zımba makinesi yumuşak, tok bir ses çıkarıyor."
    narrator "Eylül, Arda ve ben vagonun maun koridoruna adım atıyoruz. Sıcak kehribar apliklerin altında bordo kadife koltuklar davetkâr ve dingin."

    $ ms_play_sfx("distant_train")
    narrator "Kapılar ağır, sessiz bir nefes gibi kapanıyor. Tren hiç sarsılmadan, neredeyse su üstünde kayar gibi hareket etmeye başlıyor."

    eylul "Gidiyoruz... Gerçekten gidiyoruz, Deniz."
    deniz "Korkuyor musun?"
    eylul "Hayır. Yedi yıl önce bu tren kalkarken arkadan koşuyordum. Şimdi içerideyim — ve yanımda sen varsın."

    hide eylul with dissolve
    show arda excited at ms_right("arda") with dissolve

    narrator "Arda camın kenarına eğilmiş, elindeki taşınabilir osiloskobun mavi ekranını izliyor."

    show arda excited at ms_react_lean("right")
    arda "İnanılmaz bir şey oluyor, Deniz. Tren hareket ettikçe kontrol odasından gelen o on yedi yıllık gürültü azalıyor."
    show arda excited at ms_right("arda")
    if ms_has_flag("flag_c2_arda_partner") or ch01_ending == "gitmedigin_yer":
        arda "İlk geceden beri 'bu sinyalin sonuna kadar gidelim' demiştin ya — sonunda gerçekten içindeyiz!"
    deniz "Nereye gidiyoruz, görebiliyor musun?"
    arda "Şehrin arka sokaklarını geçtik... Sarmaşıklı eski bir taş kulübenin yanından süzülüyoruz. İleride deniz var!"

    narrator "Pencereden baktığımda eski şehrin ışıkları yavaşça gümüş sise karışıyor. Sağımızdaki maun masanın üstünde dün gece beyaz zarfın durduğu yerde, bu kez deri ciltli ince bir seyir defteri açık duruyor."

    ## ETKİLEŞİMLİ İNCELEME: Peron 3 Kondüktör Seyir Defteri
    hide deniz with dissolve
    hide arda with dissolve
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c3_s05c_boarding_platform3",
        "Vagon masasında açık duran Peron 3 kondüktör seyir defterini ve buğulu pencereyi inceleyebilirsin."
    )
    camera at ms_cam3d_train_sway

    ## YENİ MİNİ BULMACA (B3 ROTA C): Üç Kuşak Seyir Defteri Sentezi
    $ ms_match_reset()
    camera at ms_cam3d_reset
    call screen puzzle_contradiction_match(
        "Peron 3 Seyir Defteri — Trenin Gerçek Amacı",
        "Defterdeki dört nottan, 'Peron 3 geçmişi silmek için var' korkusunu kırıp trenin gerçek amacını özetleyen İKİ kartı eşleştir.",
        [
            {"tag": "SATIR 01 · ÜÇ KUŞAK", "title": "1966 · 2009 · 2019", "detail": "Yarım kalan kıyı hattı, açılmamış veda zarfı ve kilitli güney geçidi — üç ayrı çağın yarım kalmış sözleri."},
            {"tag": "SATIR 02 · YANLIŞ KORKU", "title": "“Geçmişi Geri Sarar”", "detail": "Zamanı sıfırlayan, kayıp yılları silen ya da insanı geçmişte hapseden bir hayalet tren söylentisi."},
            {"tag": "SATIR 03 · İPTAL DAMGASI", "title": "1967 Bütçe Kesintisi", "detail": "Kıyı Feneri İskelesi'ne inen üçüncü hattın yapımını yarım bırakan resmî idare kararı."},
            {"tag": "SATIR 04 · KONDÜKTÖR NOTU", "title": "“Yalnızca Eşiği Gösterir”", "detail": "Bu tren geçmişe dönmez; yalnızca rayların bittiği yere kadar eşlik eder. Sonrası yolcunun kararıdır."},
        ],
        [1, 3],
        "Trenle ilgili yıllardır duyulan yanlış korkuyu doğrudan çürüten kondüktör ilkesini eşleştir.",
        "Satır 02 ('Geçmişi Geri Sarar' korkusu) ile Satır 04 ('Yalnızca Eşiği Gösterir' ilkesi) birbirinin tam karşıtıdır."
    )
    camera at ms_cam3d_train_sway

    show deniz soft at ms_left("deniz") with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    $ ms_add_fact("fact_c3_platform3_purpose")
    $ ms_add_fact("fact_c3_coastal_spur")

    deniz "Defterdeki üç satırı gördün mü, Eylül? 1966 yarım kalan kıyı iskelesi, 17 yıl önce Nevin'in zarfı ve 7 yıl önce bizim güney geçidi."
    eylul "Ve en alttaki cümle: 'Bu tren geçmişe dönmez; yalnızca rayların bittiği yere kadar eşlik eder.'"
    deniz "Demek ki o gece sana yetişemediğim için bu tren beni cezalandırmıyormuş."
    show eylul warm at ms_react_sigh("right")
    eylul "Hayır, Deniz. İkimiz de hazır olana kadar sadece burada beklemiş."
    show eylul warm at ms_right("eylul")

    narrator "Vagonun camlarından içeri soluk, sıcak bir deniz feneri ışığı vuruyor. Uzaktan dalgaların sakin sesi duyulmaya başlıyor."

    menu:
        "Tren yavaşlayıp kıyıya yaklaşırken pencere kenarında Eylül'e dönüyorsun."

        "“Yedi yıl önce bu trende tek başıma oturup seni düşünmüştüm. Bu gece o anı artık güzel bir yere taşıyabiliriz.”":
            $ ms_apply_choice("c3_05c_heal_train", rel_deltas={"eylul": 10})
            show eylul warm at ms_step_closer("eylul", "right")
            eylul "Bazen aynı koltukta farklı bir kalple oturmak her şeyi değiştiriyormuş, Deniz."

        "“Arda'ya da teşekkür borçluyuz. O şebekesiz sinyali takip etmeseydi bu kapıyı hiç göremezdik.”":
            $ ms_apply_choice("c3_05c_credit_arda", rel_deltas={"arda": 10, "eylul": 4})
            hide eylul with dissolve
            show arda excited at ms_react_nod("right")
            arda "Bana teşekkür edeceğine şu ekranın sıfıra inmesine bak — hayatımın en güzel grafiği!"
            show arda excited at ms_right("arda")

    $ ms_play_sfx("brass_chime")
    narrator "Vagonun koridor saati ve uzak garın saat kulesi aynı anda tek, berrak bir pirinç çanla 00:18'i karşılıyor."

    jump c3_s06_zero_eighteen


## ============================================================================
## SAHNE 07C — İHTİMAL: RAYLARIN BİTTİĞİ YER (KIYI FENERİ İSKELESİ)
## ============================================================================
label c3_s07c_coastal_terminus:
    $ ms_set_scene_meta("c3_s07c_coastal_terminus", "00:18 / KIYI FENERİ İSKELESİ", "İhtimal: Rayların Bittiği Yer")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c3_coastal_pier at ms_z_bg(-200, 1.26) with flash_cyan
    show fx lighthouse_beam
    show fx cyan_mist
    show fg coastal_pier
    camera at ms_cam3d_pier_horizon
    show fx cyan_mist

    narrator "Vagon, iki paralel rayın eski taş iskelede son bulduğu ahşap tamponun hemen önünde yumuşakça duruyor."
    narrator "Kapılar kendiliğinden açıldığında içeri taze, serin tuzlu deniz rüzgârı doluyor. İleri baktığımda yalnızca karanlık su, gümüş ay ışığı ve karşı burunda dönen sıcak deniz feneri var."

    show deniz soft at ms_left("deniz") with dissolve
    show rasim warm at ms_enter_right("rasim")

    narrator "İskelenin solundaki fener direğinin altında, koyu lacivert kazaklı ve beyaz sakallı yaşlı bir adam elinde sıcak gaz feneriyle bizi bekliyor."

    rasim "Hoş geldiniz, gençler. Neredeyse altmış yıldır bu tampona kadar gelen ilk vagon sizinki oldu."
    deniz "Bizi bekliyor muydunuz?"
    rasim "1967'de bu kıyı hattının makasını kapattığım günden beri, bir gün o treni korkmadan bitirecek iki yolcu iner mi diye bekledim."
    rasim "Adım Rasim. Eski makas şefi."

    hide deniz with dissolve
    show arda excited at ms_left("arda") with dissolve

    show arda excited at ms_react_shock("left")
    arda "Rasim Usta! Az önce osiloskop tamamen sıfırlandı — tek bir anomali sinyali bile kalmadı!"
    show arda excited at ms_left("arda")
    rasim "Normaldir, oğlum. Tren görevini bitirdi. Raylar suda biter, ama tren orada durdu diye yolculuk bitmez; sadece ayakkabını ıslatma sırası sana gelir."

    hide arda with dissolve
    show eylul warm at ms_left("eylul") with dissolve

    eylul "İstasyonun arkasında ne gizli diye merak ediyorduk... Meğer sadece açık deniz ve bir fener varmış."
    rasim "En büyük sırlar genelde bu kadar sadedir, kızım."

    narrator "Arkamızdaki Peron 3 vagonunun sıcak farları bir kez yumuşakça parlayıp sakinçe kısılıyor; sanki altmış yıllık bir nöbet sonunda huzurla dinlenmeye çekiliyor."

    hide eylul with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    mono "Artık hiçbir soru işareti bizi geride tutmuyor. Peron 3'ün ötesinde mucize değil, özgürlük varmış."

    menu:
        "Rasim Usta fenerini kaldırıp açık denizi işaret ediyor."

        "“Bu geceyi ve bu kıyıyı hiç unutmayacağız, Rasim Usta. Artık ufka bakma zamanı.”":
            $ ms_apply_choice("c3_07c_embrace_horizon", rel_deltas={"rasim": 10, "arda": 6})
            show rasim warm at ms_react_nod("right")
            rasim "İşte bu, evlat. İnsan geriye değil ileriye baktı mı, hiçbir saat bir daha durmaz."
            show rasim warm at ms_right("rasim")

        "“Eylül'ün elini bırakmadan şafakta istasyona dönelim; Kemal ve Nevin Hanım da bu anı görmeli.”":
            $ ms_apply_choice("c3_07c_return_together", rel_deltas={"eylul": 8, "rasim": 6})
            rasim "Bak arkana — zaten fenerleriyle yürüye yürüye geliyorlar."

    $ ms_play_sfx("footsteps")
    narrator "Rayların yanındaki taş yoldan Kemal ve Nevin de gülümseyerek iskeleye ulaşıyor. Altı kişi ilk kez aynı şafak eşiğinde."

    jump c3_s08_beyond_the_rails
