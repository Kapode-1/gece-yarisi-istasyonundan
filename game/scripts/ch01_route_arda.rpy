## ============================================================================
## ROTA C — ARDA (PERON 3 EKSENİ: GİTMEDİĞİN YER)
## Özgün Sahne 1: s05c_control_room
## Özgün Sahne 2: s07c_possibility_arda
## ============================================================================

label s05c_control_room:
    $ ms_set_scene_meta("s05c_control_room", "00:17 / KONTROL ODASI", "Kontrol Odası")
    $ ms_play_sfx("door_open")
    $ ms_play_music(None)

    scene bg control_room with mist_fade
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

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
    call screen inspect_scene_screen(
        "s05c_control_room",
        "Anons konsolundaki soluk camgöbeği monitörü inceleyerek 00:14 geçit sensör kaydını ve kayıtsız 00:17 sinyalini görebilirsin."
    )

    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

    if ms_knows("fact_station_anomaly"):
        deniz "00:14:22... Güney geçidi kart okuyucusu bir geçişi reddetmiş. Hemen altında da Peron 3 yazıyor — “Gitmediğin Yer.”"
    else:
        $ ms_add_fact("fact_gate_malfunction")
        $ ms_add_fact("fact_station_anomaly")
        $ ms_add_fact("fact_log_tampered")
        deniz "Yani hem geçit kilidi o dakika arızalanmış, hem de çizelgede olmayan bir sefer sinyali kayda girmiş."

    arda "Aynen öyle. Bakım raporunda geçit arızası 00:45 görünüyor ama sensör 00:14 diyor. Biri rapordaki saati sonradan değiştirmiş. Nedenini bilmiyorum."
    arda "Ama beni asıl tutan şey ikinci satır. Bu istasyonda Peron 3'e yıllardır düzenli yolcu treni verilmiyor. Yine de 00:17'de biri — ya da bir şey — o perona anons kodu basmış."

    deniz "Bunu Kemal Bey'e gösterdin mi?"
    arda "Gösterdim. Bana “o hatta rüzgâr ters eser, kablo nem yapmıştır” dedi. Nem kendi kendine Türkçe peron tabelası yazıyorsa elektrik mühendisliğini bırakmam lazım."

    narrator "Arda ekrana hafifçe vurup kemerli pencereden aşağıdaki karanlık raylara bakıyor. Peron 3 tarafındaki ışıklar hâlâ kapalı ama en uçta soğuk, hareketsiz bir pus toplanıyor."

    mono "00:14'te güney geçidinde kalan o yolcu... Yedi yıl önce o gece 00:17'de beni bekleyecek tek bir kişi vardı."

    arda "Yüzünüz değişti. O gece bu istasyonda mıydınız?"
    deniz "Evet. 00:17 trenine bindim. Birinin hiç gelmediğini sanıyordum."
    arda "Bir kaydın yanlış olduğunu bilmek, gerçeği bilmek değilmiş demek... Ben sadece veri hatası sanıyordum."

    menu:
        "Arda'nın bulduğu kayıtsız 00:17 sinyali hakkında ne düşünüyorsun?"

        "“Bu kayıt tesadüf olamaz, Arda. Konsoldaki ses izini aç; bu sinyali sonuna kadar takip edelim.”":
            $ ms_apply_choice("c05c_trust_data", rel_deltas={"arda": 10}, add_flags=["flag_arda_allied"])
            arda "Sonunda beni geçiştirmeyen biri. Tamam, geçit mikrofonunun o geceden kalma birkaç saniyelik tampon kaydı var, onu da indiriyorum."

        "“Geçit arızası gerçek, anladım. Ama Peron 3 kısmı eski yazılımın bozuk bir döngüsü olabilir.”":
            $ ms_apply_choice("c05c_skeptical", rel_deltas={"arda": -5}, add_flags=["flag_arda_skeptic"])
            arda "İyi, inanmayın. Ama bu eski yazılım kendi kendine “Gitmediğin Yer” diye başlık uydurmuyor. Birazdan aşağıda ne olacağını görürsünüz."

    narrator "Tam o anda konsolun tüm gösterge ışıkları tek bir saniyeliğine camgöbeği yanıp sönüyor. Aşağıdaki ana holden tavan hoparlörlerinin cızırtısı yükseliyor."

    jump s06_announcement


## ============================================================================
## SAHNE 07C — İHTİMAL: PERON 3 (KAYDI OLMAYAN SEFER & 00:14 YANKISI)
## ============================================================================
label s07c_possibility_arda:
    $ ms_set_scene_meta("s07c_possibility_arda", "00:17 / PERON 03 — GİTMEDİĞİN YER", "İhtimal: Kayıtsız Sefer")
    $ ms_play_sfx("distant_train")

    scene bg platform_3 with mist_fade
    show fx train_headlights
    show fx midnight_rain
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

    narrator "Peron 3, istasyonun en sessiz ucu. Yüksek gotik kemerlerin gölgesinde uzun, derin karanlıklar uzanıyor. Uzakta, sisli rayların üstünde iki parlak far yavaşça yaklaşıyor."

    narrator "Yağmur bu peronun saçaklarını geçemiyor; sadece iki metre ötedeki paslı rayların üstünde ince bir perde gibi dökülüyor. Sıcak altın ile soğuk camgöbeği ışık aynı su birikintisinde birleşiyor."

    arda "Bu hatta sinyalizasyon kapalı. Makas kilitli. Buraya tren girmesi fiziksel olarak imkânsız."

    narrator "Ama rayların üstünde gürültüsüz, neredeyse fısıltı gibi süzülen eski bir lokomotif beliriyor. Kehribar fenerleri ile camgöbeği sis buğusu vagon camlarında birbirine karışıyor."

    narrator "Tam tren yavaşlarken Arda'nın elindeki küçük kayıt cihazı — ya da doğrudan peronun hoparlörü — kesik bir ses parçasını dışarı bırakıyor."

    $ ms_add_fact("fact_eylul_came")
    $ ms_add_fact("fact_station_anomaly")
    $ ms_add_memory("mem_possibility_unlisted_train")

    narrator "Demir bir kapıya hızla vurulan el sesleri. Yağmur gürültüsü. Ve nefes nefese, yedi yıl öncesinden tanıdık bir ses: “Kapı açılmıyor! 00:17 treni kalkıyor, kimse yok mu? Deniz!”"

    narrator "Ses kesiliyor. Geriye yalnızca ıslak rayların üstündeki vagonun alçak, ritmik soluğu kalıyor — sanki yedi yıl önce söylenip kimseye ulaşmamış bir cümle nihayet sahibini bulmuş."

    mono "Kanım çekiliyor gibi. O ses Eylül'ün sesi. 00:14'teki reddedilmiş geçit kaydı bir istatistik değilmiş — o kapının arkasında kalan Eylül'müş."

    if rel_arda >= 55:
        arda "Ben cihazın oynat tuşuna basmadım, Deniz. O ses hoparlörden de gelmedi — sanki tren geçerken bu peron o dakikayı geri çaldı."
    else:
        arda "Hâlâ yazılım hatası mı diyorsunuz? 00:14'teki o ses... tanıdığınız biriydi, değil mi?"

    deniz "Evet. Yedi yıl boyunca hiç gelmediğini sandığım kişi."

    narrator "Kayıtsız tren Peron 3'te tamamen duruyor. Kapıları açılmıyor. Kararmış pencere camına yaklaştığımda içeride boş koltuklar değil, soluk bir yansıma görüyorum."

    narrator "Camda yedi yıl önceki halim yok. Bugünkü yüzüm var; arkamda ise henüz seçmediğim yolların açıldığı karanlık bir koridor ve uzakta sıcak bir şehir ışığı."

    arda "Geçmişi geri vermiyor. Baksana, vagonun tabelasında tarih bile yok. Sadece “GİTMEDİĞİN YER” yazıyor."
    arda "Bu istasyonda çalışmaya başladığımdan beri ilk kez bir şeyi düzeltmek değil, sadece anlamak istiyorum."

    mono "Bazı trenler bir yere gitmez. Bir ihtimale gider. Ama o ihtimal, geride kalanı silmek için değil — önümdeki adımı görmek için burada."

    menu:
        "Trenin camına bakarken Arda sessizce yanında duruyor."

        "“Bu istasyon sadece geçmişimi saklamıyor, Arda. Neden 00:17'de durduğunu bulmadan çıkamayacağım.”":
            $ ms_apply_choice("c07c_embrace_mystery", rel_deltas={"arda": 8}, add_flags=["flag_committed_platform3"])
            arda "Aynı fikirdeyim. Ama önce ana geçide dönelim; gişe makinesi az önce çalıştı, duydun mu?"

        "“Önce gerçek dünyada olanı çözmeliyim. Eylül o gece gelmiş — bunu bilmeden bir trene daha binemem.”":
            $ ms_apply_choice("c07c_stay_grounded", rel_deltas={"arda": 2}, add_flags=["flag_grounded_truth"])
            arda "Haklısın. Veriyi bulduk ama hikâye hâlâ dışarıda, canlı insanların arasında."

    $ ms_play_sfx("clock_tick")
    narrator "Trenin farları sönmüyor ama sesi alçalıyor. Ana geçitteki bilet makinesinin tıkırtısı ikimizi de geri çağırıyor."

    jump s08_last_ticket
