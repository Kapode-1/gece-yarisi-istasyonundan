## ============================================================================
## BÖLÜM 01 — ORTAK GİZEM EŞİĞİ (SAHNE 06), KARAR EŞİĞİ (SAHNE 08)
## VE ÜÇ TAMAMEN ÖZGÜN BÖLÜM FİNALİ (SAHNE 09A, 09B, 09C)
## ============================================================================

## ============================================================================
## SAHNE 06 — ANONS (ROTAYA GÖRE DİNAMİK FARKLILAŞAN ORTAK EŞİK)
## ============================================================================
label s06_announcement:
    $ ms_set_scene_meta("s06_announcement", "00:17 / ANA HOL", "Anons")
    $ ms_play_sfx("station_announcement")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with mist_fade
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle

    narrator "İstasyonun yüksek tavanındaki eski metal hoparlörlerden önce kuru bir cızırtı, ardından yıllar öncesinin analog bant kayıtlarını andıran sakin bir ses yayılıyor."

    narrator "“Son sefer için yolcuların perona geçmesi rica olunur.”"

    mono "Ses kesiliyor. Bir şey eksik. Hangi peron olduğunu söylemedi."

    if active_route == "eylul":
        show deniz neutral at ms_left("deniz") with dissolve
        show eylul neutral at ms_right("eylul") with dissolve
        narrator "Ana hole çıktığımızda Peron 2'nin kemerinin altından gümüş-camgöbeği bir ışık ve ince bir yağmur sisi süzülüyor. Diğer iki peron karanlık."
        eylul "Bu ses... O gece hiç duymadığım anons bu. Sadece peron numarası yok."
        deniz "Peron 2'nin ışığı yanıyor. Az önce kapalıydı."
        show eylul warm at ms_react_nod("right")
        eylul "Bazen bir şeyin cevabını konuşarak bulamıyorsun, Deniz. Gidip bakalım mı?"
        show eylul warm at ms_right("eylul")
        $ ms_play_sfx("footsteps")
        narrator "Eylül'le yan yana, soluk sisin içinden Peron 2'ye doğru yürüyoruz. Rayların üstünde hava garip biçimde serin ve hareketsiz."
        jump s07a_possibility_eylul

    elif active_route == "kemal":
        show deniz neutral at ms_left("deniz") with dissolve
        show kemal guilty at ms_right("kemal") with dissolve
        narrator "Arşiv kapısından hole adım attığımızda, hoparlörün altındaki eski mekanik pano tık diye atıyor ve yalnızca tek bir lamba yanıyor: PERON 01."
        show kemal guilty at ms_react_shiver("right")
        kemal "Bu kayıt yıllardır banttan silindi sanıyordum... O gece güney geçidi kapanmadan tam bir dakika önce bu anonsu vermem gerekiyordu."
        show kemal guilty at ms_right("kemal")
        deniz "Peron 1 ışığı yanık, Kemal Bey. Neden orayı gösteriyor?"
        kemal "Çünkü bu istasyon, yarım bırakılan işi kolay kolay kapatmaz. Gel... Peron 1'e kadar yürü. Sana göstermem gereken son bir şey daha var."
        $ ms_play_sfx("footsteps")
        narrator "Kemal anahtarlığını sıkıca kavrayıp altın fenerlerin aydınlattığı Peron 1'e doğru yürüyor. Adımları olduğundan daha ağır."
        jump s07b_possibility_kemal

    else:
        show deniz neutral at ms_left("deniz") with dissolve
        show arda shocked at ms_right("arda") with dissolve
        narrator "Merdivenden hole indiğimizde başımızın üstündeki mekanik sefer tabelası sert bir şakırtıyla dönmeye başlıyor. En alt satırdaki harfler tek tek yerine oturuyor."
        narrator "00:17 — PERON 03 — GİTMEDİĞİN YER."
        show arda shocked at ms_react_shock("right")
        arda "Şu tabelanın güç kablosunu geçen hafta ben söktüm. Ciddiyim, şebekeye bağlı bile değil!"
        show arda excited at ms_right("arda")
        deniz "Peron 3'ün ucunda ışık var. İki far gibi."
        arda "Tamam, artık mantıklı bir açıklama aramıyorum. Gidip ne geldiğine bakacağız."
        $ ms_play_sfx("distant_train")
        narrator "Uzaktan gelen düşük bir ray titreşimi tabanlarımızdan hissediliyor. Karanlık geçitten Peron 3'e doğru ilerliyoruz."
        jump s07c_possibility_arda


## ============================================================================
## SAHNE 08 — SON BİLET (BÖLÜM 01 FİNAL KARARI)
## ============================================================================
label s08_last_ticket:
    $ ms_set_scene_meta("s08_last_ticket", "00:17 / SON BİLET", "Son Bilet")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg last_train at ms_z_bg(-260, 1.09) with mist_fade
    show fx_train_headlights
    show fx_midnight_rain
    show fx_golden_motes
    show fg last_train
    camera at ms_cam3d_parallax_gentle

    narrator "Üç peronun birleştiği ana geçide geri döndüğümde yağmur cam tavanın üstünde hafiflemiş. Kapı üstündeki saat hâlâ 00:17."

    show fx_ticket_drop_single
    narrator "Gişe tezgâhının üstünde eski bilet makinesi sessizce bekliyor. Şeridin ucunda henüz kesilmemiş, boş bir karton bilet duruyor."

    if ms_knows("fact_eylul_came"):
        mono "Yedi yıl boyunca kendime anlattığım hikâye bu gece bitti. Eylül o gece gelmişti. Kimse diğerini bilerek bırakmadı — sadece birbirimize yetişemedik."
    else:
        mono "Bu istasyonun taşlarında yedi yıl önceki geceden kalma bir eksik parça var. Her şeyi çözmedim ama artık aynı insan değilim."

    mono "Yedi yıl geri gelmiyor. Ama bu kapıdan bu gece nasıl çıkacağım hâlâ benim elimde."

    if active_route == "eylul":
        show deniz soft at ms_left("deniz") with dissolve
        show eylul warm at ms_right("eylul") with dissolve
        if rel_eylul >= 55:
            eylul "Aynı treni bir daha yakalayamayız, Deniz. Bunu ikimiz de gördük. Ama o geceden sonra ilk kez... senden kaçmak istemiyorum."
        else:
            show eylul neutral at ms_right("eylul") with dissolve
            eylul "Her şey bir gecede düzelmez. Ama artık ne olduğunu biliyorum. Ne yapacağına sen karar ver."
    elif active_route == "kemal":
        show deniz neutral at ms_left("deniz") with dissolve
        show kemal guilty at ms_right("kemal") with dissolve
        kemal "Arşiv masasında o defter hâlâ açık duruyor. İstersen çık git, bu geceyi burada bırak. İstersen gel — o kaydın altında bilmediğin bir satır daha var."
    else:
        show deniz neutral at ms_left("deniz") with dissolve
        show arda excited at ms_right("arda") with dissolve
        arda "Peron 3'teki trenin ışıkları hâlâ sönmedi. O kapının ardında geçmiş yok, Deniz. Başka bir şey var. Ben tek başıma inemem."

    narrator "Üç peronun fenerleri aynı anda hafifçe titriyor. Gişe saatinden tek, net bir tık sesi geliyor — sanki bir karar verilmesini bekliyor."

    menu:
        "Bu gece son biletini nereye keseceksin? (Bölüm 01 Final Kararı)"

        "Eylül'ün yanına yürü. Yarım kalan konuşmayı gerçek dünyada tamamla." if active_route == "eylul":
            $ ms_apply_choice("c08_choose_eylul", set_ending="eylul_yolu")
            jump s09_ending_eylul

        "Eylül'ün yanına dön; cebindeki bileti ve bu gece öğrendiğini ona anlat." if active_route in ("kemal", "arda") and ms_has_flag("flag_showed_ticket_eylul") and rel_eylul >= 58:
            $ ms_apply_choice("c08_choose_eylul_cross", add_flags=["flag_cross_route_ending"], set_ending="eylul_yolu")
            jump s09_ending_eylul

        "Kemal'in arşivine dön. Saklanan kaydın arkasındaki gerçeği kapatma." if active_route == "kemal":
            $ ms_apply_choice("c08_choose_record", set_ending="kayip_kayit")
            jump s09_ending_record

        "Arşiv Odası'na in ve Kemal'den saatlerin neden değiştiğini sor." if active_route == "arda" and ms_knows("fact_log_tampered"):
            $ ms_apply_choice("c08_choose_record_cross", add_flags=["flag_cross_route_ending"], set_ending="kayip_kayit")
            jump s09_ending_record

        "Peron 3'e, “Gitmediğin Yer” tabelasının altına yürü." if active_route == "arda":
            $ ms_apply_choice("c08_choose_platform3", set_ending="gitmedigin_yer")
            jump s09_ending_untraveled

        "Çizelgede olmayan 00:17 seferinin peşinden Peron 3'e in." if active_route in ("eylul", "kemal") and ms_has_clue("clue_timetable_gap") and ms_knows("fact_station_anomaly"):
            $ ms_apply_choice("c08_choose_platform3_cross", add_flags=["flag_cross_route_ending"], set_ending="gitmedigin_yer")
            jump s09_ending_untraveled


## ============================================================================
## SAHNE 09A — FİNAL 01: EYLÜL'ÜN YOLU
## ============================================================================
label s09_ending_eylul:
    $ ms_set_scene_meta("s09_ending_eylul", "FİNAL 01 / EYLÜL'ÜN YOLU", "Eylül'ün Yolu")
    $ ms_record_ending("eylul_yolu")
    $ ms_add_memory("mem_ending_eylul_yolu")
    $ ms_play_sfx("footsteps")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg platform_2 at ms_z_bg(-260, 1.09) with mist_fade
    show fx_cyan_mist
    show fg platform_2
    show fx_crimson_petals
    camera at ms_cam3d_parallax_gentle
    show deniz soft at ms_left("deniz") with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    narrator "Gişedeki boş bilete dokunmuyorum. Geri dönüp Peron 2'nin eşiğinde bekleyen Eylül'e doğru yürüyorum."
    narrator "Adımımı attığım anda Peron 2'deki o soluk camgöbeği sis ağır ağır çekiliyor. Rayların üstünde artık sadece gece yağmuru ve ıslak taş kokusu kalıyor."

    if ms_has_flag("flag_cross_route_ending"):
        eylul "Bilet hâlâ elinde. Az önce arşivin ya da kontrol odasının oradan geldin — ne öğrendin?"
        if ms_knows("fact_eylul_came"):
            deniz "O gece geldiğini, güney geçidinde kaldığını öğrendim, Eylül. Yedi yıl boyunca yanlış bir hikâyeye inanmışım."

    if rel_eylul >= 55:
        show eylul warm at ms_step_closer("eylul", "right")
        eylul "Biliyor musun, buraya bu gece gelirken seninle karşılaşacağımı hiç düşünmemiştim. Ama karşılaşınca... yedi yılın birden omuzlarımdan indiğini hissettim."
    else:
        show eylul neutral at ms_right("eylul") with dissolve
        eylul "Bir gecede her şeyi unutacak değiliz, Deniz. Bunu ikimiz de biliyoruz. Ama en azından artık o gece beni bırakıp gittiğini düşünmüyorum."

    deniz "Ben de senin gelmediğini sanmıyorum artık. Yedi yıl boyunca en çok o sessizlik yormuştu."

    narrator "Eylül trençkotunun cebinden o eski fotoğrafı değil, bu kez elini çıkarıyor. Parmakları soğuk; yağmur dinmeye başlarken giriş kapısına doğru birlikte yürüyoruz."

    if ms_has_flag("flag_kept_ticket_hidden"):
        deniz "Girişte cebimde saklamıştım — üstünde Peron 2 yazan o eski bilet. Az önce gişenin kenarına bıraktım; artık saklamanın bir anlamı kalmadı."
    elif ms_knows("fact_ticket_platform_2"):
        deniz "Cebimdeki eski bileti gişenin kenarına bıraktım. Artık yedi yıl öncesinin peron numarasını taşımama gerek yok."

    show eylul warm at ms_react_nod("right")
    eylul "Yarın sabah on gibi rıhtımdaki eski fırının önünde buluşalım mı? Tren yok, bavul yok. Sadece iki kahve."
    show eylul warm at ms_right("eylul")
    deniz "Şekersiz."
    eylul "Şekersiz. Ve bu kez geç kalırsam üst geçitten değil, doğrudan arayıp haber vereceğim."

    $ ms_play_sfx("door_open")
    camera at ms_cam3d_reset
    scene bg rainy_city at ms_z_bg(-260, 1.09) with slow_dissolve
    show fx_moonlight_beams
    show fg rainy_city
    camera at ms_cam3d_parallax_gentle

    narrator "İstasyonun ağır ahşap kapısını itip dışarı çıkıyoruz. Yağmur ince bir çiselemeye dönmüş; gece havası serin ama temiz."
    narrator "Caddenin karşısındaki eski belediye binasının ışıklı saati hafif bir tıkla rakam değiştiriyor: 00:18."

    mono "Yedi yıl sonra ilk kez bir dakika ileri gitti gibi geliyor."

    narrator "Eylül yağmurun ıslattığı kaldırımda birkaç adım önden yürüyor, sonra durup omzunun üstünden bana bakıyor. Bu kez beklemek için bir perona ya da bir trene ihtiyacımız yok."

    narrator "Ama köşeyi dönmeden önce son bir kez omzumun üstünden gar binasına bakıyorum. Kemerli kapının üstündeki yuvarlak saat, içerideki altın fener ışığının altında hâlâ 00:17'yi gösteriyor."
    narrator "Pencerenin arkasında, boş peronlara doğru bakan iki gölge seçiliyor — Kemal ve Arda. İstasyon bu gece henüz kapanmamış."

    mono "Eylül'le hikâyemiz yeniden başlıyor olabilir. Ama bu istasyonun saati hâlâ duruyor — ve nedenini henüz bilmiyorum."

    camera at ms_cam3d_reset
    call screen chapter_end_card("eylul_yolu")
    if _return == "continue_ch02":
        jump ch02_start
    return


## ============================================================================
## SAHNE 09B — FİNAL 02: KAYIP KAYIT
## ============================================================================
label s09_ending_record:
    $ ms_set_scene_meta("s09_ending_record", "FİNAL 02 / KAYIP KAYIT", "Kayıp Kayıt")
    $ ms_record_ending("kayip_kayit")
    $ ms_add_memory("mem_ending_kayip_kayit")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg archive_room at ms_z_bg(-260, 1.09) with mist_fade
    show fx_amber_aura
    show fx_archive_lamp
    show fg archive_room
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_left("deniz") with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    narrator "Arşiv odasının kapısını yeniden ittiğimde pirinç masa lambası hâlâ yanık. Kemal masanın başında, siyah ciltli eski defterin önünde oturuyor."

    if rel_kemal >= 50:
        kemal "Döneceğini biliyordum. Kapıdan çıkıp gitseydin seni suçlamazdım, Deniz. Ama bu defteri tek başıma kapatmaya artık gücüm yetmiyor."
    else:
        kemal "Hesabı yarım bırakmak istemedin, anlıyorum. Buyur, otur. Saklayacak hiçbir şeyim kalmadı."

    if ms_has_clue("clue_altered_log"):
        deniz "00:17'yi 00:45'e çevirdiğiniz geceyi konuştuk. Ama az önce “bilmediğin bir satır daha var” dediniz."
    else:
        deniz "Kayıtlardaki saat farkının arkasında yalnızca sizin korkunuz yok, değil mi Kemal Bey?"

    narrator "Kemal siyah ciltli defterin altından çok daha eski, sırtı yıpranmış ikinci bir kayıt defteri çıkarıyor. Sayfaları sarı, mürekkebi neredeyse kahverengiye dönmüş."

    kemal "Ben yedi yıl önceki gece korkak davrandım. İlanı asmadım, rapora itiraz etmedim. Bu benim günahım. Eylül'e gerçeği anlatmak için ne gerekiyorsa şahitlik ederim."
    kemal "Ama ertesi hafta eski defterleri tasnif ederken şunu buldum. Bak, tarihe bak."

    show deniz tense at ms_react_lean("left")
    narrator "İşaret ettiği satıra eğiliyorum. Sizin gecenizden tam on yıl önceki bir tarih. Altında el yazısıyla düşülmüş aynı arıza notu: “00:17 — Güney geçidi kilit arızası. Bir yolcu Peron 3 yönünde kayıp.”"
    show deniz tense at ms_left("deniz")
    narrator "Satırın kenarına kurşun kalemle, neredeyse silinmiş bir soru işareti konmuş. Kâğıdın geri kalanı ise dikiş yerinden düzgünce yırtılıp çıkarılmış."

    mono "O geceki geçit arızası ilk değilmiş. On yıl önce de aynı kapı, aynı dakika içinde kilitlenmiş."

    deniz "“Peron 3 yönünde kayıp” ne demek? O yolcuya ne oldu?"
    show kemal guilty at ms_react_sigh("right")
    kemal "Ertesi sabahki sayfa koparılmış. Ben göreve başladığımda o sayfa zaten yoktu. O yüzden yedi yıl önce o kilit yine 00:17'de takıldığında... sadece şefin soruşturmasından değil, bu istasyondan da korktum."
    show kemal guilty at ms_right("kemal")

    narrator "Kemal pirinç anahtarlığından küçük, kararmış bir anahtarı çıkarıp masanın üstüne bırakıyor."

    if not ms_has_clue("clue_unposted_notice"):
        $ ms_add_clue("clue_unposted_notice", notify=True)
        $ ms_add_fact("fact_kemal_confessed")
        narrator "Ardından çekmecenin dibinden kenarları sararmış, köşelerinde hiç bant izi olmayan bir duyuru kâğıdı çıkarıp anahtarın yanına koyuyor: “Güney geçidi kapalıdır.”"
        kemal "Bunu o gece yazıp hiç asmamıştım. Artık çekmecede durmasının bir anlamı yok."

    kemal "Biri arşivin alt rafının anahtarı. Diğeri de o gecenin asılmamış ilanı. Önce Eylül'e gerçeği götür, Deniz. Sonra geri dönersen... on yıl önceki o kayıp sayfayı birlikte ararız."
    show deniz soft at ms_left("deniz") with dissolve
    deniz "Götüreceğim, Kemal Bey. Ve o sayfayı da yarım bırakmayacağım."

    $ ms_play_sfx("clock_tick")
    narrator "Masa lambasının altında iki defter yan yana duruyor. Dışarıda yağmur dinerken, kapı üstündeki saat hâlâ aynı saniyede tıkırdıyor."

    mono "Yedi yıllık suskunluk artık belgelendi. Eylül'e gösterecek gerçeğim var — ama bu istasyonun sakladığı kayıtlar benim hikâyemden çok daha eskiye uzanıyor."

    camera at ms_cam3d_reset
    call screen chapter_end_card("kayip_kayit")
    if _return == "continue_ch02":
        jump ch02_start
    return


## ============================================================================
## SAHNE 09C — FİNAL 03: GİTMEDİĞİN YER
## ============================================================================
label s09_ending_untraveled:
    $ ms_set_scene_meta("s09_ending_untraveled", "FİNAL 03 / GİTMEDİĞİN YER", "Gitmediğin Yer")
    $ ms_record_ending("gitmedigin_yer")
    $ ms_add_memory("mem_ending_gitmedigin_yer")
    $ ms_play_sfx("footsteps")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg platform_3 at ms_z_bg(-260, 1.09) with mist_fade
    show fx_train_headlights
    show fg platform_3
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    narrator "Ana geçitten ayrılıp gece karanlığındaki Peron 3'e doğru iniyorum. Uzakta, duran trenin iki farı ıslak rayların üstünde altın ve camgöbeği iki uzun çizgi çekiyor."

    show fx_ticket_drop_single
    narrator "Tam peronun girişindeki eski gişe makinesinin yanından geçerken dişliler kısa bir tıkırtıyla dönüyor ve tek bir karton bilet tepsiye düşüyor."

    narrator "Bileti elime alıyorum. Mürekkebi hâlâ nemli: Kalkış saati 00:17. Peron 03. Varış yeri ise tamamen boş."

    if active_route == "arda":
        show arda shocked at ms_react_shock("right")
        arda "Makinenin şeridi yıllardır bitikti... Gerçekten senin için bastı. Üstünde nereye gideceği bile yazmıyor."
        show arda excited at ms_right("arda")
    elif ms_has_flag("flag_cross_route_ending"):
        show arda shocked at ms_react_shock("right")
        arda "Hey — gerçekten buraya mı indin? Az önce çizelgedeki o boşluktan bahsederken şaka yapıyorsun sanmıştım. Biletin üstüne baksana."
        show arda excited at ms_right("arda")

    deniz "Varış yeri boş. Çünkü bu tren geçmişe gitmiyor."

    $ ms_play_sfx("door_open")
    show fx_p3_door_slide
    narrator "Önümüzdeki vagonun tek bir kapısı yumuşak bir hava sesiyle yana kayıp açılıyor. İçeride ürkütücü bir karanlık yok — yalnızca sıcak altın fenerlerle aydınlatılmış boş ahşap koltuklar ve camlarda süzülen yağmur izleri."
    narrator "Açık kapıdan içeriye doğru hafif bir rüzgâr esiyor. Bu şehrin yağmur kokusu değil; henüz yürümediğim bir caddenin serin gece havası."
    narrator "Vagonun en ucundaki pencerenin önünde tek bir küçük valiz ya da çanta yok — ama masanın üstünde henüz açılmamış beyaz bir zarf duruyor."

    if active_route == "arda" and rel_arda >= 55:
        arda "Deniz, dur. O gece 00:14'te güney geçidinde kalan kişinin Eylül olduğunu artık biliyorsun. Şimdi o kapıdan girersen nereye çıkacağımızı bilmiyoruz."
    elif ms_knows("fact_eylul_came"):
        arda "Deniz, dur. Aşağıda o geceyle ilgili ne öğrendin bilmiyorum ama o kapıdan girersen nereye çıkacağımızı kimse bilmiyor."
    else:
        arda "Gerçekten adım atacak mısın? Ne olduğunu bile bilmiyoruz."

    show deniz soft at ms_left("deniz") with dissolve
    deniz "Yedi yıl önce yanlış bir hikâyeye inanıp bindim o trene. Bu kez gözüm kapalı binmeyeceğim. Ama bu istasyonun neden 00:17'de durduğunu bulmadan da buradan çıkamayacağım."
    show arda excited at ms_react_nod("right")
    arda "O zaman en azından yalnız gitme. Bu konsolun arkasında ne varsa birlikte çözelim."
    show arda excited at ms_right("arda")

    narrator "Elimdeki boş bileti çeviriyorum. Kartonun arka yüzünde, ince kurşun kalemle değil, eski istasyon mührüyle basılmış tek bir satır seçiliyor."
    narrator "“HERKES UYURKEN BAŞKA BİR EVRENE BİLET KESİLEN YER — PERON 03.”"

    mono "Eylül bu istasyonda, gerçek dünyada hâlâ beni bekliyor. Ve önümde, gitmediğim bütün ihtimallere açılan tek bir eşik duruyor."

    $ ms_play_sfx("distant_train")
    camera at ms_cam3d_tremor
    narrator "Uzak raylardan alçak bir uğultu yükseliyor. Deniz vagonun eşiğinde duruyor — ne tamamen içeride ne tamamen dışarıda."

    camera at ms_cam3d_reset
    call screen chapter_end_card("gitmedigin_yer")
    if _return == "continue_ch02":
        jump ch02_start
    return
