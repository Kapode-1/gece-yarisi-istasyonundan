## ============================================================================
## ROTA C — ARDA (PERON 3 EKSENİ: GİTMEDİĞİN YER)
## Özgün Sahne 1: s05c_control_room
## Özgün Sahne 2: s07c_possibility_arda
## ============================================================================

label s05c_control_room:
    $ ms_set_scene_meta("s05c_control_room", "00:17 / KONTROL ODASI", "Kontrol Odası")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg control_room at ms_z_bg(-260, 1.09) with mist_fade
    show fx_midnight_rain
    show fx_crt_wave_left
    show fx_crt_wave_right
    show fg control_room
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_enter_left("deniz")
    show arda excited at ms_enter_right("arda")

    narrator "Dar demir merdivenin tepesindeki kontrol odası soğuk ve loş. Eski pirinç-ahşap anons konsolunun üstünde soluk camgöbeği monitörler tek başına parlıyor; yüksek kemerli pencerelerin ardında yağmurlu raylar uzanıyor."

    arda "Hoş geldiniz. Kahve ikram ederdim ama ısıtıcı üç yıldır bozuk. Kemal abi “ona da alışırsın” diyor."
    deniz "Aşağıda sözünü ettiğin tutarsızlık neydi? Sadece saat kayması mı?"
    arda "Keşke o kadar basit olsaydı. Ben yedi yıl önce burada çalışmıyordum, yani olayın şahidi değilim. Sadece eski manyetik yedekleri dijitale aktarırken iki şey birbirine çarptı."

    if ms_knows("fact_no_official_0017"):
        arda "Aşağıdaki çizelgeye baktığınızı söylemiştiniz, değil mi? 23:55'ten sonra sefer yok. Ama konsolun belleğinde tam 00:17'de açılan bir hat var."

    if ms_knows("fact_clock_stopped"):
        arda "Üstelik kapı üstündeki o durmuş saat... İçindeki darbe sinyali her gece aynı dakikada bu konsolla senkron oluyor. Bozuk bir saat bunu yapmaz."

    arda "Gelip ekrana kendiniz bakın. Ben anlatınca kulağa komplo teorisi gibi geliyor ama ham log yalan söylemez."

    ## ETKİLEŞİMLİ İNCELEME: Anons Konsolu ve 00:14 Sensör Dökümü
    hide deniz with dissolve
    hide arda with dissolve
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "s05c_control_room",
        "Anons konsolundaki soluk camgöbeği monitörü ve çevresindeki panoları incele — saat damgaları ile yayın satırı arasındaki uyumsuzluğu yakala."
    )

    ## YENİ MİNİ BULMACA (ROTA C): Analog Sinyal & Tambur Ayarlayıcı
    $ ms_sig_reset(3, 1, 2)
    camera at ms_cam3d_reset
    call screen puzzle_signal_tuner(
        "00:14 / 00:17 Anons Konsolu Sinyal Kilidi",
        "Konsolun tampon belleğindeki yedi yıl önceki 00:14:22 geçit kaydı parazit altında. Sinyal kilidini %100'e çıkarıp temiz dökümü aç.",
        7, 4, 6,
        "Frekans bandı yedi yıl öncesinin izinde (7), zaman fazı 00:14'ün son hanesinde (4), kazanç ise orta-yüksek seviyede (6) netleşir.",
        "Değerleri sırasıyla Frekans: 7 kHz · Zaman Fazı: 4 ms · Tambur Kazancı: 6 dB konumuna getirip Sinyali Kilitle'ye bas."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz tense at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    if not ms_knows("fact_station_anomaly"):
        $ ms_add_fact("fact_gate_malfunction")
        $ ms_add_fact("fact_station_anomaly")
        $ ms_add_fact("fact_log_tampered")

    ## ROTA C ETKİLEŞİMLİ ÇIKARIM: Zaman Damgası & Sinyal Eşleştirmesi
    menu:
        "Konsol dökümünde üç zaman damgası yan yana duruyor: 00:14:22 geçit reddi, 00:17:00 Peron 3 anonsu ve sabah 00:45 bakım raporu. Asıl kırılma noktası hangisi?"

        "“00:14:22 ile 00:45 çakışıyor — kapı son trenden üç dakika önce kilitlenmiş, sabah raporu kasten ileri alınmış.”":
            $ ms_apply_choice("c05c_deduce_gap", rel_deltas={"arda": 5})
            show arda excited at ms_react_nod("right")
            arda "Tam üstüne bastınız! Arada tam yirmi sekiz dakikalık makyaj var. Biri sabah raporundaki saati sonradan değiştirmiş."
            show arda excited at ms_right("arda")
            arda "Üstelik üç dakika sonra, 00:17'de, çizelgede hiç olmayan Peron 3 anonsu tetiklenmiş."

        "“00:17:00 Peron 3 anonsu çizelgede yok — üstelik şebekeden kopuk konsol bu gece aynı sinyali tekrar basmış.”":
            $ ms_apply_choice("c05c_deduce_signal", rel_deltas={"arda": 4})
            show arda excited at ms_react_lean("right")
            arda "İşte benim de uykumu kaçıran satır o. Bu istasyonda Peron 3'e yıllardır düzenli yolcu treni verilmiyor — ama hemen üç dakika öncesinde, 00:14:22'de, güney geçidi bir yolcuyu kilitlemiş."
            show arda excited at ms_right("arda")

        "“Saatler birbirine girmiş; 00:14 ile 00:45 arasındaki farkı bana netleştir.”":
            $ ms_apply_choice("c05c_ask_breakdown")
            arda "Kısacası: bakım raporunda geçit arızası 00:45 görünüyor ama sensör 00:14:22 diyor. Hemen ardından da çizelgede olmayan Peron 3 anons kodu düşmüş."

    deniz "Bunu Kemal Bey'e gösterdin mi?"
    arda "Gösterdim. Bana “o hatta rüzgâr ters eser, kablo nem yapmıştır” dedi. Nem kendi kendine Türkçe peron tabelası yazıyorsa elektrik mühendisliğini bırakmam lazım."

    narrator "Arda ekrana hafifçe vurup kemerli pencereden aşağıdaki karanlık raylara bakıyor. Peron 3 tarafındaki ışıklar hâlâ kapalı ama en uçta soğuk, hareketsiz bir pus toplanıyor."

    mono "00:14'te güney geçidinde kalan o yolcu... Yedi yıl önce o gece 00:17'de beni bekleyecek tek bir kişi vardı."

    show arda neutral at ms_right("arda") with dissolve
    arda "Yüzünüz değişti. O gece bu istasyonda mıydınız?"
    show deniz soft at ms_left("deniz") with dissolve
    deniz "Evet. 00:17 trenine bindim. Birinin hiç gelmediğini sanıyordum."
    arda "Bir kaydın yanlış olduğunu bilmek, gerçeği bilmek değilmiş demek... Ben sadece veri hatası sanıyordum."

    menu:
        "Arda'nın bulduğu kayıtsız 00:17 sinyali hakkında ne düşünüyorsun?"

        "“Bu kayıt tesadüf olamaz, Arda. Konsoldaki ses izini aç; bu sinyali sonuna kadar takip edelim.”":
            $ ms_apply_choice("c05c_trust_data", rel_deltas={"arda": 10}, add_flags=["flag_arda_allied"])
            show arda excited at ms_react_nod("right")
            arda "Sonunda beni geçiştirmeyen biri. Tamam, geçit mikrofonunun o geceden kalma birkaç saniyelik tampon kaydı var, onu da indiriyorum."
            show arda excited at ms_right("arda")

        "“Geçit arızası gerçek, anladım. Ama Peron 3 kısmı eski yazılımın bozuk bir döngüsü olabilir.”":
            $ ms_apply_choice("c05c_skeptical", rel_deltas={"arda": -5}, add_flags=["flag_arda_skeptic"])
            show arda shocked at ms_react_lean("right")
            arda "İyi, inanmayın. Ama bu eski yazılım kendi kendine “Gitmediğin Yer” diye başlık uydurmuyor. Birazdan aşağıda ne olacağını görürsünüz."
            show arda neutral at ms_right("arda")

    narrator "Tam o anda konsolun tüm gösterge ışıkları tek bir saniyeliğine camgöbeği yanıp sönüyor. Aşağıdaki ana holden tavan hoparlörlerinin cızırtısı yükseliyor."

    jump s06_announcement


## ============================================================================
## SAHNE 07C — İHTİMAL: PERON 3 (KAYDI OLMAYAN SEFER & 00:14 YANKISI)
## ============================================================================
label s07c_possibility_arda:
    $ ms_set_scene_meta("s07c_possibility_arda", "00:17 / PERON 03 — GİTMEDİĞİN YER", "İhtimal: Kayıtsız Sefer")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("mystery_tension")
    $ ms_play_sfx("distant_train")

    camera at ms_cam3d_reset
    scene bg platform_3 at ms_z_bg(-260, 1.09) with mist_fade
    show fx_p3_train_approach
    show fx_train_headlights
    show fx_midnight_rain
    show fg platform_3
    camera at ms_cam3d_train_approach
    show deniz tense at ms_left("deniz") with dissolve
    show arda shocked at ms_right("arda") with dissolve

    narrator "Peron 3, istasyonun en sessiz ucu. Yüksek gotik kemerlerin gölgesinde uzun, derin karanlıklar uzanıyor. Uzakta, sisli rayların üstünde iki parlak far yavaşça yaklaşıyor."

    narrator "Yağmur bu peronun saçaklarını geçemiyor; sadece iki metre ötedeki paslı rayların üstünde ince bir perde gibi dökülüyor. Sıcak altın ile soğuk camgöbeği ışık aynı su birikintisinde birleşiyor."

    show arda shocked at ms_react_shiver("right")
    arda "Bu hatta sinyalizasyon kapalı. Makas kilitli. Buraya tren girmesi fiziksel olarak imkânsız."
    show arda shocked at ms_right("arda")

    narrator "Ama rayların üstünde gürültüsüz, neredeyse fısıltı gibi süzülen eski bir lokomotif beliriyor. Kehribar fenerleri ile camgöbeği sis buğusu vagon camlarında birbirine karışıyor."

    narrator "Tam tren yavaşlarken Arda'nın elindeki küçük kayıt cihazı — ya da doğrudan peronun hoparlörü — kesik bir ses parçasını dışarı bırakıyor."

    $ ms_add_fact("fact_eylul_came")
    $ ms_add_fact("fact_station_anomaly")
    $ ms_add_memory("mem_possibility_unlisted_train")

    narrator "Demir bir kapıya hızla vurulan el sesleri. Yağmur gürültüsü. Ve nefes nefese, yedi yıl öncesinden tanıdık bir ses: “Kapı açılmıyor! 00:17 treni kalkıyor, kimse yok mu? Deniz!”"

    show deniz soft at ms_react_shock("left")
    narrator "Ses kesiliyor. Geriye yalnızca ıslak rayların üstündeki vagonun alçak, ritmik soluğu kalıyor — sanki yedi yıl önce söylenip kimseye ulaşmamış bir cümle nihayet sahibini bulmuş."
    show deniz soft at ms_left("deniz")

    mono "Kanım çekiliyor gibi. O ses Eylül'ün sesi. 00:14'teki reddedilmiş geçit kaydı bir istatistik değilmiş — o kapının arkasında kalan Eylül'müş."

    if rel_arda >= 55:
        arda "Ben cihazın oynat tuşuna basmadım, Deniz. O ses hoparlörden de gelmedi — sanki tren geçerken bu peron o dakikayı geri çaldı."
    else:
        arda "Hâlâ yazılım hatası mı diyorsunuz? 00:14'teki o ses... tanıdığınız biriydi, değil mi?"

    deniz "Evet. Yedi yıl boyunca hiç gelmediğini sandığım kişi."

    narrator "Kayıtsız tren Peron 3'te tamamen duruyor. Kapıları açılmıyor. Kararmış pencere camında yedi yıl önceki halim değil, bugünkü yüzüm görünüyor; arkamda ise henüz seçmediğim yolların açıldığı karanlık bir koridor."

    show arda excited at ms_right("arda") with dissolve
    arda "Vagonun tabelasında tarih bile yok. Sadece “GİTMEDİĞİN YER” yazıyor. Bu istasyonda çalışmaya başladığımdan beri ilk kez bir şeyi düzeltmek değil, sadece anlamak istiyorum."

    mono "Bazı trenler bir yere gitmez. Bir ihtimale gider — geride kalanı silmek için değil, önümdeki adımı görmek için."

    menu:
        "Trenin camına bakarken Arda sessizce yanında duruyor."

        "“Bu istasyon sadece geçmişimi saklamıyor, Arda. Neden 00:17'de durduğunu bulmadan çıkamayacağım.”":
            $ ms_apply_choice("c07c_embrace_mystery", rel_deltas={"arda": 8})
            show arda excited at ms_react_nod("right")
            arda "Aynı fikirdeyim. Ama önce ana geçide dönelim; gişe makinesi az önce çalıştı, duydun mu?"
            show arda excited at ms_right("arda")

        "“Önce gerçek dünyada olanı çözmeliyim. Eylül o gece gelmiş — bunu bilmeden bir trene daha binemem.”":
            $ ms_apply_choice("c07c_stay_grounded", rel_deltas={"arda": 2})
            show arda neutral at ms_right("arda") with dissolve
            arda "Haklısın. Veriyi bulduk ama hikâye hâlâ dışarıda, canlı insanların arasında."

    $ ms_play_sfx("clock_tick")
    narrator "Trenin farları sönmüyor ama sesi alçalıyor. Ana geçitteki bilet makinesinin tıkırtısı ikimizi de geri çağırıyor."

    jump s08_last_ticket
