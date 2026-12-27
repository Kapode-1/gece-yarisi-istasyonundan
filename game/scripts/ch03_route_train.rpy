## ============================================================================
## BÖLÜM 03 — ROTA C: HAREKET EDEN VAGON & RAYLARIN BİTTİĞİ YER (EYLÜL & ARDA)
## Özgün Sahne 1: c3_s05c_boarding_platform3 (Hareket Eden Vagon + Seyir Defteri Inspect)
## Özgün Sahne 2: c3_s07c_coastal_terminus (İhtimal: Kıyı Feneri İskelesi)
## ============================================================================

label c3_s05c_boarding_platform3:
    $ ms_set_scene_meta("c3_s05c_boarding_platform3", "00:08 / PERON 03 — HAREKET EDEN VAGON", "Hareket Eden Vagon")
    $ ms_play_sfx("door_open")
    $ ms_play_music("ambient_theme")

    scene bg c2_carriage_interior at ms_cam_train_sway with mist_fade
    show fx train_headlights
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Peron 3 gişesinden yan yana iki boş bileti geçirdiğimizde eski zımba makinesi yumuşak, tok bir ses çıkarıyor."
    narrator "Eylül, Arda ve ben vagonun maun koridoruna adım atıyoruz. Sıcak kehribar apliklerin altında bordo kadife koltuklar davetkâr ve dingin."

    $ ms_play_sfx("distant_train")
    narrator "Kapılar ağır, sessiz bir nefes gibi kapanıyor. Tren hiç sarsılmadan, neredeyse su üstünde kayar gibi hareket etmeye başlıyor."

    eylul "Gidiyoruz... Gerçekten gidiyoruz, Deniz."
    deniz "Korkuyor musun?"
    eylul "Hayır. Yedi yıl önce bu tren kalkarken arkadan koşuyordum. Şimdi içerideyim — ve yanımda sen varsın."

    hide eylul with dissolve
    show arda at ms_right("arda") with dissolve

    narrator "Arda camın kenarına eğilmiş, elindeki taşınabilir osiloskobun mavi ekranını izliyor."

    arda "İnanılmaz bir şey oluyor, Deniz. Tren hareket ettikçe kontrol odasından gelen o on yedi yıllık gürültü azalıyor."
    deniz "Nereye gidiyoruz, görebiliyor musun?"
    arda "Şehrin arka sokaklarını geçtik... Sarmaşıklı eski bir taş kulübenin yanından süzülüyoruz. İleride deniz var!"

    narrator "Pencereden baktığımda eski şehrin ışıkları yavaşça gümüş sise karışıyor. Sağımızdaki maun masanın üstünde dün gece beyaz zarfın durduğu yerde, bu kez deri ciltli ince bir seyir defteri açık duruyor."

    ## ETKİLEŞİMLİ İNCELEME: Peron 3 Kondüktör Seyir Defteri
    hide deniz with dissolve
    hide arda with dissolve
    call screen inspect_scene_screen(
        "c3_s05c_boarding_platform3",
        "Vagon masasında açık duran Peron 3 kondüktör seyir defterini inceleyebilirsin."
    )

    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    $ ms_add_fact("fact_c3_platform3_purpose")
    $ ms_add_fact("fact_c3_coastal_spur")

    deniz "Defterdeki üç satırı gördün mü, Eylül? 1966 yarım kalan kıyı iskelesi, 17 yıl önce Nevin'in zarfı ve 7 yıl önce bizim güney geçidi."
    eylul "Ve en alttaki cümle: 'Bu tren geçmişe dönmez; yalnızca rayların bittiği yere kadar eşlik eder.'"
    deniz "Demek ki o gece sana yetişemediğim için bu tren beni cezalandırmıyormuş."
    eylul "Hayır, Deniz. İkimiz de hazır olana kadar sadece burada beklemiş."

    narrator "Vagonun camlarından içeri soluk, sıcak bir deniz feneri ışığı vuruyor. Uzaktan dalgaların sakin sesi duyulmaya başlıyor."

    menu:
        "Tren yavaşlayıp kıyıya yaklaşırken pencere kenarında Eylül'e dönüyorsun."

        "“Yedi yıl önce bu trende tek başıma oturup seni düşünmüştüm. Bu gece o anı artık güzel bir yere taşıyabiliriz.”":
            $ ms_apply_choice("c3_05c_heal_train", rel_deltas={"eylul": 10}, add_flags=["flag_c3_healed_journey"])
            eylul "Bazen aynı koltukta farklı bir kalple oturmak her şeyi değiştiriyormuş, Deniz."

        "“Arda'ya da teşekkür borçluyuz. O şebekesiz sinyali takip etmeseydi bu kapıyı hiç göremezdik.”":
            $ ms_apply_choice("c3_05c_credit_arda", rel_deltas={"arda": 10, "eylul": 4}, add_flags=["flag_c3_arda_bond"])
            hide eylul with dissolve
            show arda at ms_right("arda") with dissolve
            arda "Bana teşekkür edeceğine şu ekranın sıfıra inmesine bak — hayatımın en güzel grafiği!"

    $ ms_play_sfx("brass_chime")
    narrator "Vagonun koridor saati ve uzak garın saat kulesi aynı anda tek, berrak bir pirinç çanla 00:18'i karşılıyor."

    jump c3_s06_zero_eighteen


## ============================================================================
## SAHNE 07C — İHTİMAL: RAYLARIN BİTTİĞİ YER (KIYI FENERİ İSKELESİ)
## ============================================================================
label c3_s07c_coastal_terminus:
    $ ms_set_scene_meta("c3_s07c_coastal_terminus", "00:18 / KIYI FENERİ İSKELESİ", "İhtimal: Rayların Bittiği Yer")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("ambient_theme")

    scene bg c3_coastal_pier with flash_cyan
    show fx cyan_mist
    show fx golden_motes

    narrator "Vagon, iki paralel rayın eski taş iskelede son bulduğu ahşap tamponun hemen önünde yumuşakça duruyor."
    narrator "Kapılar kendiliğinden açıldığında içeri taze, serin tuzlu deniz rüzgârı doluyor. İleri baktığımda yalnızca karanlık su, gümüş ay ışığı ve karşı burunda dönen sıcak deniz feneri var."

    show deniz at ms_left("deniz") with dissolve
    show rasim at ms_right("rasim") with dissolve

    narrator "İskelenin solundaki fener direğinin altında, koyu lacivert kazaklı ve beyaz sakallı yaşlı bir adam elinde sıcak gaz feneriyle bizi bekliyor."

    rasim "Hoş geldiniz, gençler. Elli yıldır bu tampona kadar gelen ilk vagon sizinki oldu."
    deniz "Bizi bekliyor muydunuz?"
    rasim "1967'de bu kıyı hattının makasını kapattığım günden beri, bir gün o treni korkmadan bitirecek iki yolcu iner mi diye bekledim."
    rasim "Adım Rasim. Eski makas şefi."

    hide deniz with dissolve
    show arda at ms_left("arda") with dissolve

    arda "Rasim Usta! Az önce osiloskop tamamen sıfırlandı — tek bir anomali sinyali bile kalmadı!"
    rasim "Normaldir, oğlum. Tren görevini bitirdi. Raylar suda biter, ama tren orada durdu diye yolculuk bitmez; sadece ayakkabını ıslatma sırası sana gelir."

    hide arda with dissolve
    show eylul at ms_left("eylul") with dissolve

    eylul "İstasyonun arkasında ne gizli diye merak ediyorduk... Meğer sadece açık deniz ve bir fener varmış."
    rasim "En büyük sırlar genelde bu kadar sadedir, kızım."

    narrator "Arkamızdaki Peron 3 vagonunun sıcak farları bir kez yumuşakça parlayıp sakinçe kısılıyor; sanki altmış yıllık bir nöbet sonunda huzurla dinlenmeye çekiliyor."

    hide eylul with dissolve
    show deniz at ms_left("deniz") with dissolve

    mono "Artık hiçbir soru işareti bizi geride tutmuyor. Peron 3'ün ötesinde mucize değil, özgürlük varmış."

    menu:
        "Rasim Usta fenerini kaldırıp açık denizi işaret ediyor."

        "“Bu geceyi ve bu kıyıyı hiç unutmayacağız, Rasim Usta. Artık ufka bakma zamanı.”":
            $ ms_apply_choice("c3_07c_embrace_horizon", rel_deltas={"rasim": 10, "arda": 6}, add_flags=["flag_c3_open_horizon"])
            rasim "İşte bu, evlat. İnsan geriye değil ileriye baktı mı, hiçbir saat bir daha durmaz."

        "“Eylül'ün elini bırakmadan şafakta istasyona dönelim; Kemal ve Nevin Hanım da bu anı görmeli.”":
            $ ms_apply_choice("c3_07c_return_together", rel_deltas={"eylul": 8, "rasim": 6}, add_flags=["flag_c3_everyone_together"])
            rasim "Bak arkana — zaten fenerleriyle yürüye yürüye geliyorlar."

    $ ms_play_sfx("footsteps")
    narrator "Rayların yanındaki taş yoldan Kemal ve Nevin de gülümseyerek iskeleye ulaşıyor. Altı kişi ilk kez aynı şafak eşiğinde."

    jump c3_s08_beyond_the_rails
