## ============================================================================
## ROTA A — EYLÜL (PERON 2 EKSENİ: YAŞANMAMIŞ İHTİMAL)
## Özgün Sahne 1: s05a_old_waiting_hall
## Özgün Sahne 2: s07a_possibility_eylul
## ============================================================================

label s05a_old_waiting_hall:
    $ ms_set_scene_meta("s05a_old_waiting_hall", "00:17 / ESKİ BEKLEME SALONU", "Eski Bekleme Salonu")
    $ ms_play_music("ambient_theme")

    scene bg waiting_hall with mist_fade
    show fx golden_motes
    show fx crimson_petals
    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Eski bekleme salonunun ahşap bankları neredeyse boş. Yağmur, yüksek kemerli camlarda aşağı doğru ince yollar çiziyor; dışarıdaki fener ışığı Eylül'ün yüzünün bir yanını aydınlatıyor."

    narrator "Eylül dizlerinin üstünde küçük, kapağı yıpranmış bir not defteri tutuyor. Yanına oturduğumda defteri kapatmıyor ama hafifçe kendine doğru çekiyor."

    eylul "Yukarıdaki o gençle gitmedin demek. Meraklı görünüyordu."
    deniz "Arda bir şeyler kurcalıyor. Ama yedi yıl sonra konuşmam gereken kişi o değil."

    if rel_eylul >= 58:
        eylul "Hatırlıyor musun, bir keresinde son vapuru kaçırıp burada sabahlamıştık. Şu köşedeki otomattan aldığımız çay su gibiydi ama ikimiz de şikâyet etmemiştik."
        deniz "Sen parmaklarını ısıtmak için bardağı iki elinle tutmuştun. Sonra yarı yolda uyuyakaldın."
        narrator "Eylül'ün dudaklarının kenarında çok küçük, yarım saniyelik bir gülümseme belirip kayboluyor. Sanki gülmeye hakkı yokmuş gibi hemen toparlanıyor."
    else:
        eylul "Bunca yıl sonra gelip burada oturmak kolay değil, Deniz. Ne söylemek istiyorsan dolandırmadan söyle."

    deniz "O gece... 00:17'de Peron 1'de bekledim, Eylül. Trenin kapısı kapanana kadar."

    narrator "Eylül başını bana çeviriyor. Gözlerinde öfkeden çok yıllanmış bir şaşkınlık ve yorgunluk var."

    eylul "Bekledin mi? Ben trenin hareket ettiğini gördüğümde saat daha 00:17'ydi, Deniz. Bir dakika bile fazladan durmadı sandım."
    deniz "Dur bir dakika... Trenin hareket ettiğini mi gördün? Sen orada mıydın?"

    narrator "Eylül bir süre susuyor. Parmakları dizindeki defterin kapağına hafifçe vuruyor. Sonunda defterin arasından köşeleri kıvrılmış eski bir fotoğraf çıkarıp aramızdaki ahşap banka bırakıyor."

    ## ETKİLEŞİMLİ İNCELEME: Solmuş Fotoğraf ve 00:14 Damgası
    hide deniz with dissolve
    hide eylul with dissolve
    call screen inspect_scene_screen(
        "s05a_old_waiting_hall",
        "Eylül'ün banka bıraktığı solmuş fotoğrafı inceleyebilirsin. Arkasındaki not o geceye dair önemli bir ayrıntı taşıyor."
    )

    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    $ ms_add_fact("fact_eylul_came")
    $ ms_add_fact("fact_gate_malfunction")

    eylul "Ben o gece geldim, Deniz. Kararsızdım, evet. Ama bavulumu toplamadan, sadece sana yetişmek için koştum."
    eylul "Güney geçidine indiğimde demir kapı kilitliydi. Ne bir yazı vardı ne de anons. Üst yoldan dolaşmamı söylediler, beni yanlış perona çıkardılar."
    eylul "Rayların karşısından senin treninin arka ışıklarını gördüm. Telefonum çekmiyordu, sonra... sonra aramadım. Çünkü beklememişsin sandım."

    narrator "Eylül cümleyi bitirince gözlerini pencereye çeviriyor. Camda ikimizin yansıması yan yana duruyor; aramızda sadece bir kol boyu mesafe var ama yıllarca koca bir şehir kadar geniş gelmiş."

    deniz "Ben de istasyondan çıktığın anda vazgeçtin sandım, Eylül. “Kalmayı seçti, beni uğurlamaya bile gelmedi” diye düşündüm."
    eylul "İkimiz de aynı geceye bakıp iki ayrı hikâye yazmışız demek. Ne kadar aptalca... ve ne kadar yorucu."

    if ms_knows("fact_ticket_platform_2"):
        deniz "Benim biletimde Peron 2 yazıyordu ama treni Peron 1'den kaldırdılar. İkimiz de aynı istasyonun iki ayrı yakasında birbirimizi beklemişiz."

    mono "Yedi yıl. Bir telefon, bir mesaj, tek bir soru. İkimiz de kendi sessizliğimizi diğerinin cevabı sanmışız."

    menu:
        "Eylül'ün itirafına nasıl karşılık vereceksin?"

        "“Bunu yedi yıldır tek başına mı taşıdın? Özür dilerim, Eylül. Sormadan gittim.”":
            $ ms_apply_choice("c05a_listen_gently", rel_deltas={"eylul": 10}, add_flags=["flag_eylul_trusted"])
            narrator "Eylül başını öne eğiyor. Uzun bir nefes veriyor; sanki yıllardır tuttuğu omuzları ilk kez biraz düşüyor."
            eylul "Sadece senin suçun değil. Ben de ertesi sabah arayabilirdim. Gurur bazen kırgınlıktan daha inatçı çıkıyor."
            eylul "Ama bunu senden duymak... sandığımdan daha çok şeyi değiştirdi."

        "“Ben de saatlerce orada durdum, Eylül. Ertesi gün bir mesaj bile atmadın.”":
            $ ms_apply_choice("c05a_defend_self", rel_deltas={"eylul": -6}, add_flags=["flag_eylul_friction"])
            eylul "Sen de atmadın, Deniz. Trene binip şehri arkasında bırakan sendin."
            deniz "Çünkü gelmediğini sandım."
            eylul "İşte bu yüzden bu konuşmayı açmaktan korkuyordum. Gerçeği bilmek bile eski alışkanlıkları bir anda silmiyor."

    if ms_has_clue("clue_waiting_room_photo"):
        narrator "Eylül solmuş fotoğrafı geri alırken parmaklarımız kısaca değiyor. Kâğıdın köşesindeki 00:14 damgası fener ışığında hâlâ seçiliyor."

    narrator "Tam başka bir şey söyleyecekken, tavan hoparlörlerinden gelen keskin bir cızırtı bütün salonu dolduruyor."

    jump s06_announcement


## ============================================================================
## SAHNE 07A — İHTİMAL: PERON 2 (DENİZ'İN GİTMEDİĞİ GECE)
## ============================================================================
label s07a_possibility_eylul:
    $ ms_set_scene_meta("s07a_possibility_eylul", "00:17 / PERON 02 — YAŞANMAMIŞ İHTİMAL", "İhtimal: Kalınan Gece")
    $ ms_play_music("ambient_theme")

    scene bg platform_2 with flash_cyan
    show fx moonlight_beams
    show fx cyan_mist
    show fx golden_motes
    show fx crimson_petals
    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Peron 2'ye adım attığımızda yağmurun sesi bir anda uzaklaşıyor. Rayların üstünü ince, gümüş-camgöbeği bir sis örtmüş; sütun diplerinde bembeyaz zambaklar ay ışığında parlıyor."

    eylul "Deniz... Şuraya bak. Bankın yanındaki saat... bu geceki değil."

    narrator "Sisin içi ağır ağır berraklaşıyor. Yağmurun soğuğu bir anlığına yedi yıl öncesinin sonbahar kokusuna karışıyor. İleride, Peron 2'nin kemeri altında iki siluet duruyor."

    mono "Elinde küçük bir valizle trene binmekten vazgeçip geri dönen benim. Ve nefes nefese üst geçitten koşup karşıma çıkan Eylül."

    narrator "Sahne bir rüya gibi bulanık değil; tam tersine, gereğinden fazla gerçek. Birbirine sarılan o iki kişi gülüyor ama sesleri su altından gelir gibi yumuşak."

    narrator "O gecedeki ben valizini yere bırakıyor. “Tren kaçtı” diyor. Karşısındaki Eylül “Boş ver, sabaha ilk otobüs var” diye gülümsüyor. Bir anlığına her şeyin ne kadar hafif olabileceğini görüyorum."

    deniz "Trene binmediğim gece... Eğer iki dakika daha bekleyip güney geçidine yürüseydim."

    narrator "Sis kıpırdıyor. Görüntü perondan kopup dar, sıcak ışıklı küçük bir mutfak masasına kayıyor. İki yıl sonrası. Aynı şehirde kalmışız."

    narrator "Masanın üstünde iki soğumuş çay bardağı ve yarısı katlanmış eski bir iş ilanı var. O ihtimaldeki ben pencereden dışarı, gelmeyen bir trenin yönüne bakıyorum."

    narrator "Kimse bağırmıyor, kırılan bir tabak yok. Ama odada söylenmeyen bir cümle asılı duruyor: İkimiz de birbirimizi kırmamak için kendi hayalimizden sessizce biraz eksiltmişiz."

    narrator "Karşımdaki Eylül, sesi çok alçak ama net bir soru soruyor: “Benim yüzümden mi kaldın? Her yağmurda o şehre bakacaksan, ikimiz de burada eksileceğiz.”"

    mono "Burası masal satmıyor. Başka bir karar versem de başka bir yorgunluk, başka bir yarım kalmışlık doğacakmış."

    eylul "Görüyorsun değil mi? Kalmış olsaydın bile her şey kendiliğinden yoluna girmeyecekti."
    deniz "Evet. Ama yine de... o gece birbirimizi aradığımızı bilmek başka bir şey."
    eylul "Belki de o yüzden bunu gösterdi. “Kalsaydık kusursuz olurdu” yalanına sığınmayalım diye."

    $ ms_add_fact("fact_station_anomaly")
    $ ms_add_memory("mem_possibility_stayed")

    narrator "İhtimaldeki görüntü, raylardan gelen hafif bir rüzgârla dağılıyor. Soluk camgöbeği sis çekilirken Peron 2 yeniden boş, ıslak ve gerçek hâline dönüyor."

    mono "Hiçbir şey silinmedi. Yedi yıl önceki tren yine kalktı, ben yine gittim. İstasyon geçmişi değiştirmiyor — sadece “ya öyle olsaydı” yükünü omzundan indirmene izin veriyor."

    menu:
        "Sis dağılırken Eylül sana bakıyor. Gözlerinde hem yorgunluk hem de ilk kez gerçek bir sakinlik var."

        "“Geçmişi geri alamayız. Ama artık yanlış bir hikâyeye kızarak yaşamamız gerekmiyor.”":
            $ ms_apply_choice("c07a_accept_past", rel_deltas={"eylul": 8}, add_flags=["flag_accepted_past_eylul"])
            eylul "İlk kez ikimiz aynı cümlenin içinde duruyoruz, Deniz. Bu bana yeter."

        "“Yine de yedi yıl boşa geçmiş gibi hissediyorum.”":
            $ ms_apply_choice("c07a_mourn_lost_time", rel_deltas={"eylul": 2}, add_flags=["flag_mourned_years"])
            eylul "Boşa geçmedi. Sadece ayrı geçti. Eğer o gece kalsaydın belki bugün birbirimize böyle bakamazdık."

    $ ms_play_sfx("clock_tick")
    narrator "Ana holden boğuk bir zil sesi geliyor. Gişe makinesinin çalışmaya başladığını duyuyorum — son biletin vakti."

    eylul "Ana geçide dönelim. Bu gece burada neye karar vereceğimizi ertelemeyelim artık."

    jump s08_last_ticket
