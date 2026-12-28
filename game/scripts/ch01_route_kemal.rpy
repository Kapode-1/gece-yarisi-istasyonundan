## ============================================================================
## ROTA B — KEMAL (PERON 1 EKSENİ: HATIRLADIĞIN GEÇMİŞ)
## Özgün Sahne 1: s05b_archive_room
## Özgün Sahne 2: s07b_possibility_kemal
## ============================================================================

label s05b_archive_room:
    $ ms_set_scene_meta("s05b_archive_room", "00:17 / ARŞİV ODASI", "Arşiv Odası")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg archive_room at ms_z_bg(-260, 1.09) with mist_fade
    show fx_amber_aura
    show fx_archive_lamp
    show fx_golden_motes
    show fg archive_room
    camera at ms_cam3d_parallax_gentle
    show deniz tense at ms_enter_left("deniz")
    show kemal neutral at ms_enter_right("kemal")

    narrator "Dar koridorun sonundaki kemerli ahşap kapı aralık kalmış. İçeriden eski kâğıt, nemli toz ve ısınmış pirinç masa lambasının kokusu geliyor."

    narrator "Kemal, duvar boyunca uzanan yüksek raflardan kalın, siyah ciltli bir defteri indirip kolunun altına sıkıştırmış. Beni eşikte görünce olduğu yerde kalıyor."

    kemal "Burası yolculara kapalı. Kapıyı kapatmamıştım, yanlışlıkla girdin herhalde."
    show deniz tense at ms_react_lean("left")
    deniz "Yanlışlıkla girmedim, Kemal Bey. Arda'nın sözünü ettiği kayıtlar yedi yıl önceki geceye ait. Ben o gece 00:17 trenine binen yolculardan biriydim."
    show deniz tense at ms_left("deniz")

    narrator "Kemal uzun bir nefes veriyor. Defteri rafa geri koymuyor; ağır ağır masanın üstüne bırakıyor."

    kemal "Arda genç. Her tutarsızlığın altında büyük bir hikâye arıyor. Eski istasyonlarda kâğıtlar bazen yanlış tutulur, hepsi bu."

    if ms_knows("fact_ticket_platform_2"):
        deniz "Cebimde o gecenin bileti var. Üstünde Peron 2 yazıyor ama tren Peron 1'den kalktı. Bu da mı basit bir yazım hatası?"
        show kemal guilty at ms_react_shiver("right")
        kemal "...O gece son dakikada makas değişti. Peron 2'ye geçen alt geçit arızalanmıştı. Ama kimseye zarar gelmedi."
        show kemal guilty at ms_right("kemal")

    deniz "Masadaki defterle şu yanındaki dosyaya bir dakika bakabilir miyim? Sadece tarih ve saate."

    show kemal guilty at ms_react_sigh("right")
    narrator "Kemal bir an masanın üstündeki pirinç kilitli klasörü kapatacak gibi elini uzatıyor, sonra duruyor. Omuzları düşüyor ve yana çekiliyor."
    show kemal guilty at ms_right("kemal")

    ## MİNİ BULMACA #1: Arşiv Klasörü Pirinç Kilidi (0017 — Aşamalı İpuçlu)
    hide deniz with dissolve
    hide kemal with dissolve
    camera at ms_cam3d_reset
    $ ms_puzzle_reset()
    call screen puzzle_dial_lock(
        "Arşiv Klasörü Pirinç Kilidi",
        "Yedi yıl önceki gece sefer defteri pirinç bir şifreli kelepçeyle kapalı. İstasyonun takılı kaldığı saatin dört hanesini kadranlara yerleştir.",
        "0017",
        "Giriş holünde başını kaldırdığında gördüğün, gece yarısını geçen o sabit dakikayı düşün.",
        "Bilet & Notlar'daki 'Duran Saat' veya 'Eski Bilet' kaydına bak; gece yarısı saati iki sıfırla başlar.",
        "İlk iki hane gece yarısı (00), son iki hane ise yelkovanın takılı kaldığı on yedinci dakika."
    )

    ## ETKİLEŞİMLİ İNCELEME: Sefer Defteri vs Resmî Bakım Raporu
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "s05b_archive_room",
        "Kilit açıldı! Masadaki belgeleri dikkatlice inceleyip iki zaman damgası arasındaki çelişkiyi bul."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz tense at ms_left("deniz") with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    if ms_knows("fact_log_tampered"):
        deniz "Sefer defterinde güney geçidi arızası 00:17 yazıyor. Ama sizin imzaladığınız sabah raporunda aynı arıza 00:45'e çekilmiş."
    else:
        $ ms_add_fact("fact_gate_malfunction")
        deniz "Arda'nın haklı olduğu bir yer var, Kemal Bey. O gece güney geçidinde bir şey oldu ve bunu kayıtlardan uzak tuttunuz."

    show kemal guilty at ms_react_sigh("right")
    narrator "Kemal sandalyeye çöküyor. Lambanın kehribar ışığı yüzündeki kırışıklıkları daha da belirginleştiriyor. İlk kez soruyu geçiştirmiyor."
    show kemal guilty at ms_right("kemal")

    $ ms_add_fact("fact_log_tampered")
    $ ms_add_fact("fact_gate_malfunction")

    kemal "Kilit 00:12 gibi sıkıştı. Teknik ekip gelene kadar anons verip yolcuları üst köprüye yönlendirmem gerekiyordu. “Beş dakikaya açılır” dedim. Açılmadı."
    kemal "Ertesi sabah şef raporu hazırlarken arızayı son trenden sonraya yazdı. “Yolcu mağduriyeti çıkmasın, soruşturma açılmasın” dedi. Ben de... sesimi çıkarmadım. İmzaladım."

    deniz "O gece geçit arkasında kalan kimse oldu mu? Hatırlıyor musunuz?"

    narrator "Kemal gözlerini masadaki deftere dikiyor. Uzun bir sessizlik oluyor."

    $ ms_add_fact("fact_eylul_came")

    kemal "Genç bir kadın vardı. Nefes nefese güney kapısından döndü, yanlış perona çıktı. Ben ona yetişemeden tren hareket etti. Rayların kenarında öylece kalakaldı."

    show deniz soft at ms_react_shock("left")
    deniz "Sonra yanına gidip ne olduğunu söylediniz mi?"
    show deniz soft at ms_left("deniz")
    kemal "Hayır. Gidemedim. Ben yaklaştığımda çoktan arkasına bakmadan çıkışa yürümüştü. Ertesi gün de gelmedi. Ben de... sustum."

    narrator "Odanın köşesindeki eski duvar saatinden boğuk bir tıkırtı geliyor. Kemal fincanını kavrayan ellerine bakıyor; parmak eklemleri beyazlamış."

    mono "Eylül. O gece gerçekten gelmiş. Ben Peron 1'de “gelmedi” diye trene binerken, o birkaç duvar ötede kilitli bir geçidin arkasında kalmış."

    menu:
        "Kemal'in itirafı karşısında nasıl davranacaksın?"

        "“Bir korkaklık yüzünden iki insanın yedi yılını sessizce sildiniz, Kemal Bey.”":
            $ ms_apply_choice("c05b_press_hard", rel_deltas={"kemal": -10}, add_flags=["flag_kemal_confronted"])
            show deniz tense at ms_left("deniz") with dissolve
            show kemal guilty at ms_react_shiver("right")
            narrator "Kemal'in çenesi kasılıyor. Kendini savunmuyor ama bakışlarını tamamen yere indiriyor."
            show kemal guilty at ms_right("kemal")
            kemal "Haklısın. Ne desem bahane olur. O kâğıdı imzaladığım günden beri bu istasyondan ayrılamadım zaten."

        "“Bunu yıllarca neden sakladınız? İşinizden mi korktunuz, yoksa yüzleşmekten mi?”":
            $ ms_apply_choice("c05b_ask_why", rel_deltas={"kemal": 12}, add_flags=["flag_kemal_empathy"])
            show kemal guilty at ms_react_sigh("right")
            kemal "İlk gün işimden korktum. İkinci gün utanmaktan. Yıllar geçince de... artık söylemenin kimseye faydası yok diye kendimi kandırdım."
            show kemal guilty at ms_right("kemal")
            kemal "Ama bir hatayı sakladıkça küçülmüyor, Deniz. Her gece kapıdaki saate bakıp büyüdüğünü izliyorsun."

    narrator "Tam Kemal masanın alt çekmecesine uzanacakken, koridordaki hoparlörlerden sert bir cızırtı yükseliyor."

    jump s06_announcement


## ============================================================================
## SAHNE 07B — İHTİMAL: PERON 1 (ARIZANIN DUYURULDUĞU GECE & ASILMAMIŞ İLAN)
## ============================================================================
label s07b_possibility_kemal:
    $ ms_set_scene_meta("s07b_possibility_kemal", "00:17 / PERON 01 — HATIRLADIĞIN GEÇMİŞ", "İhtimal: Duyurulan Geçit")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")
    $ ms_play_sfx("clock_tick")

    camera at ms_cam3d_reset
    scene bg platform_1 at ms_z_bg(-260, 1.09) with flash_amber
    show fx_amber_aura
    show fx_golden_motes
    show fg platform_1
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_left("deniz") with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    narrator "Peron 1'in uzun taş kemerleri altında sıcak, altın-kehribar fenerler ıslak zeminlerde sarı şeritler oluşturuyor. Hava durgun; saat tik takları sanki rayların içinden geliyor."

    narrator "Boş rayların yanında duran eski ahşap vagonun camlarında fener ışıkları titreşiyor. Yedi yıl önce tam şu sütunun altında valizimi yere koyup saate bakmıştım."

    kemal "Bazen gece 00:17'yi vurduğunda burada hava değişir. Ben delirdim sanırdım. Ama değil — istasyon, yapılmayanı gösteriyor."

    $ ms_play_sfx("station_announcement")
    narrator "Bir anda kehribar ışık keskinleşiyor. Peronun ucundaki eski gişe kulübesinin camında, yedi yıl daha genç bir Kemal beliriyor — elinde mikrofon tuşuna basılı."

    narrator "Sesi peronda yankılanıyor: “Dikkat. Güney geçidinde teknik arıza vardır. 00:17 yolcularının üst köprüden Peron 1'e geçmeleri rica olunur.”"

    narrator "Üst köprünün merdivenlerinden koşarak inen bir siluet seçiliyor — atkısı rüzgârda savrulan Eylül. Peronun ortasında bekleyen bana doğru el sallıyor."

    narrator "Gişe camındaki genç Kemal derin bir nefes verip deftere tek bir satır yazıyor: “00:14 — Geçit arızası duyuruldu. Tüm yolcular perona ulaştı.” Yüzünde o gece gerçekte hiç görmediği bir huzur var."

    mono "Tek bir cümle. Sadece on saniyelik bir anons. Her şeyin başka akması için bu kadar küçük bir şey yetermiş."

    narrator "Ama görüntüde trenin kapısı kapandığında ikisi de peronda duruyor; ne gidebilmişler ne kalabilmişler. Yüzlerinde rahatlamayla karışık tuhaf bir tedirginlik var — “peki şimdi ne yapacağız?” sessizliği."

    $ ms_add_fact("fact_station_anomaly")
    $ ms_add_memory("mem_possibility_open_gate")

    narrator "Kehribar parıltı bir göz kırpmasında sönüyor. Peron 1 yeniden boş, yağmur damlaları ıslak raylara vuruyor."

    kemal "Gördün mü... Anonsu o gece vermiş olsam bile olan oldu, zaman geri dönmüyor."
    show deniz soft at ms_left("deniz") with dissolve
    deniz "Ama artık neyi sakladığınızı biliyorsunuz. Ve ben de biliyorum."

    narrator "Kemal ceketinin iç cebinden dörde katlanmış, kenarları sararmış bir kâğıt çıkarıyor. Eli hafifçe titriyor ama bu kez geri çekmiyor."

    $ ms_add_clue("clue_unposted_notice", notify=True)
    $ ms_add_fact("fact_eylul_came")
    $ ms_add_fact("fact_kemal_confessed")

    kemal "Bunu o gece yazmıştım. “Güney geçidi kapalıdır” ilanı. Bantı bile almıştım... ama asmadım. Yedi yıldır arşiv çekmecesinin dibinde sakladım."

    mono "Sarı kâğıdı avucuma alıyorum. Köşelerinde tek bir yapışkan izi bile yok. Yedi yıl boyunca asılmamış tek bir uyarı."

    menu:
        "Kemal'in elindeki asılmamış ilanı aldın. Ona son olarak ne söyleyeceksin?"

        "“Bunu saklamayı bırakmak için geç kaldınız ama yine de verdiniz. Bu belge Eylül'ün hakkı.”":
            $ ms_apply_choice("c07b_forgive_quietly", rel_deltas={"kemal": 8}, add_flags=["flag_kemal_forgiven"])
            show kemal neutral at ms_react_nod("right")
            kemal "Teşekkür ederim, Deniz. Ve... arşivde bakmamız gereken bir dosya daha var. Sadece yedi yıl öncesine ait değil."
            show kemal neutral at ms_right("kemal")

        "“Bu kâğıdı alıyorum. Ama bir kâğıt parçası o geceyi temize çıkarmaz.”":
            $ ms_apply_choice("c07b_cold_receipt", rel_deltas={"kemal": -4}, add_flags=["flag_kemal_cold"])
            show deniz tense at ms_left("deniz") with dissolve
            kemal "Temize çıkmak için vermedim zaten. Sadece artık yalanın altında durmak istemiyorum."

    $ ms_play_sfx("clock_tick")
    narrator "Ana holden bilet makinesinin mekanik sesi yankılanıyor. Kehribar ışıklar yavaşça ana geçide doğru çekiliyor."

    jump s08_last_ticket
