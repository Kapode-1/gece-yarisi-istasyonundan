## ============================================================================
## BÖLÜM 03 — 00:19 / PERON 3'ÜN ÖTESİ (SEZON 1 FİNALİ)
## GİRİŞ ETİKETLERİ + ORTAK AÇILIŞ SAHNELERİ (SAHNE 01, 02, 03, 04)
## ============================================================================

label ch03_start_from_letter:
    $ ms_prepare_ch03_standalone("c2_sahibine_ulasan_zarf")
    jump ch03_start

label ch03_start_from_clock:
    $ ms_prepare_ch03_standalone("c2_kirilan_suskunluk")
    jump ch03_start

label ch03_start_from_departure:
    $ ms_prepare_ch03_standalone("c2_ikinci_bilet")
    jump ch03_start

label ch03_start:
    $ current_chapter = 3
    $ clues_tab = 3
    if ch02_ending is None:
        $ ch02_ending = "c2_sahibine_ulasan_zarf"
    $ ms_stop_all_audio(fadeout=0.6)
    camera at ms_cam3d_reset
    scene black with mist_fade

    centered "{font=fonts/LabelMono.ttf}{size=22}{color=#F4D08A}BÖLÜM 03 · SEZON 1 FİNALİ{/color}{/size}{/font}\n\n{font=fonts/DisplaySerif.ttf}{size=64}00:19 — PERON 3'ÜN ÖTESİ{/size}{/font}\n\n{font=fonts/DisplaySerif-Italic.ttf}{size=30}{color=#A6CBE0}“Raylar bir yerde biter; sonrası trenin değil, yürümeye cesaret edenin yoludur.”{/color}{/size}{/font}"

    jump c3_s01_half_past_seventeen


## ============================================================================
## SAHNE 01 — 00:17 BUÇUK (BÖLÜM 02 FİNALİNE GÖRE 3 DEVİR AÇILIŞI)
## ============================================================================
label c3_s01_half_past_seventeen:
    $ ms_set_scene_meta("c3_s01_half_past_seventeen", "22:50 / İSTASYON ÖNÜ", "00:17 Buçuk")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg station_gate at ms_z_bg(-260, 1.09) with mist_fade
    show fx_gate_clock_live
    show fg station_gate
    camera at ms_cam3d_parallax_gentle
    show fx_moonlight_beams

    narrator "Ertesi gece yağmur ince bir sise dönmüş. Eski garın yüksek kemerleri gümüş ay ışığıyla sessizce parlıyor."
    narrator "Ama kapının üstündeki büyük pirinç saatte ilk kez gözle görülür bir fark var: yelkovan on yedinci çizginin yarım adım ötesinde duruyor."

    mono "Ne tam 00:17, ne de 00:18. Sanki altmış yıllık koca bina derin bir nefes almış da henüz vermemiş gibi."

    if ch02_ending == "c2_sahibine_ulasan_zarf":
        show deniz soft at ms_enter_left("deniz")
        show nevin neutral at ms_enter_right("nevin")
        narrator "Yanımda elinde küçük, yıpranmış ahşap bir saatçi alet çantasıyla Nevin duruyor. On yedi yıl sonra ilk kez garın kapısından kendi adımıyla giriyor."
        nevin "Babamın veda mektubunu bu sabah yeniden okudum, Deniz."
        deniz "Buraya dönmek hâlâ ağır geliyor mu?"
        nevin "Ağır değil. Sadece yarım kalmış bir iş gibi."
        nevin "Baksana şu yelkovana — yarım çizgi oynamış ama takılıyor. Babamın saatini on yedi yıl sonra zorlamadan bırakmaya geldim."
        narrator "Nevin çantasını hafifçe kaldırıp saat kulesine çıkan dar taş kapıyı işaret ediyor."
        nevin "Yukarıdaki mekanizma kapağı yıllar sonra ilk kez aralık duruyor."

    elif ch02_ending == "c2_kirilan_suskunluk":
        show deniz neutral at ms_enter_left("deniz")
        show kemal neutral at ms_enter_right("kemal")
        narrator "Kemal, ceketinin cebinden dün gece saat kasasının içinden kurşun kalemle kopyaladığı küçük kâğıt şeridi çıkarıyor."
        kemal "Bütün gün o kazımayı düşündüm, Deniz. '1966 · 00:17.'"
        deniz "Yani Rıfat Usta'nın bile genç olduğu yıl."
        kemal "Bu istasyonun açıldığı ilk gece. Ben daha doğmamışım bile."
        kemal "Defterdeki yedi yıllık hatamı da on yedi yıllık yırtık sayfayı da yerine koydum. Ama saat hâlâ yarım çizgide takılı."
        narrator "Kemal başıyla gişenin arkasındaki dar taş merdiven kapısını gösteriyor."
        kemal "Saat kulesinin kilidi yıllardır paslıydı — bu akşam kendi kendine açılmış gibi aralık duruyor."

    else:
        show deniz neutral at ms_enter_left("deniz")
        show arda excited at ms_enter_right("arda")
        narrator "Arda el fenerini avucumdaki yan yana iki karton bilete tutuyor: 0017-A ve 0017-B."
        arda "Sabah Nevin Hanım'a babasının zarfını bıraktıktan sonra arka yüzdeki harita iyice koyulaştı, gördün mü?"
        deniz "Gördüm. Dün gece sadece silik bir çizgiydi."
        arda "Bir de kapı üstündeki saate bak — yarım çizgi ileri kaymış. Benim osiloskop bile ilk kez düzenli aralıklarla vuruyor."
        arda "Sanki koca istasyon bu gece son kez bir kapı açmaya hazırlanıyor."
        narrator "Gişenin hemen yanındaki saat kulesi merdiveninin ağır demir kapısı hafif bir gıcırtıyla aralanıyor."

    $ ms_play_sfx("clock_tick")
    narrator "Tam o saniyede başımızın üstünden boğuk değil, ilk kez berrak, madeni bir pirinç çark sesi duyuluyor."
    narrator "Yelkovan 00:18 çizgisine milim kala hafifçe titreyip bekliyor."

    mono "Üç gecedir bu kapıdan geçiyoruz. İlk gece yedi yılın yanılgısı kırıldı, dün gece on yedi yıllık suskunluk çözüldü."
    mono "Bu gece sırada en eski katman var — istasyonun açıldığı 1966 gecesi ve Peron 3'ün gerçek sonu."

    hide deniz with dissolve
    hide nevin with dissolve
    hide kemal with dissolve
    hide arda with dissolve
    $ ms_play_sfx("footsteps")
    narrator "Dar, döner taş basamaklardan yukarı, saat kulesinin alt sahanlığına çıkıyoruz."

    jump c3_s02_clock_tower_landing


## ============================================================================
## SAHNE 02 — KULE EŞİĞİ (BÖLÜM 03 İLK GERÇEK İNCELEME — 3 NESNE)
## ============================================================================
label c3_s02_clock_tower_landing:
    $ ms_set_scene_meta("c3_s02_clock_tower_landing", "23:10 / KULE EŞİĞİ", "Kule Eşiği")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg c3_clock_tower at ms_z_bg(-260, 1.09) with mist_fade
    show fx_tower_pendulum_stuck
    show fg clock_tower
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura

    narrator "Taş merdiven bittiğinde kendimizi devasa, yarı saydam bir saat kadranının hemen arkasında buluyoruz."
    narrator "Camın ardında yağmurlu şehrin loş ışıkları ve dolunay seçiliyor; solda iki insan boyu yüksekliğinde pirinç çarklar sessizce bekliyor."

    narrator "Sağdaki çalışma tezgâhının üstünde sıcak bir pirinç lamba yanık bırakılmış. Çevrede altmış yıllık üç belirgin iz hemen gözüme çarpıyor."

    ## ETKİLEŞİMLİ İNCELEME #1 (Gizemli Arama — Nesne Adlarını Ele Vermez)
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c3_s02_clock_tower_landing",
        "Aşağıda herkesle buluşmadan önce saat kulesinin taş duvarını ve tezgâhını dikkatlice tara — altmış yıllık üç iz seni bekliyor."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    if ms_knows("fact_c3_founding_1966"):
        deniz "Şu taş duvardaki döküm plakete bak, Arda: '1966 · 00:17 — Kıyı vapurundan yürüyen son yolcu yetişsin diye.'"
        show arda shocked at ms_react_shock("right")
        arda "Bir saniye... Yani 00:17 uğursuz bir saat değilmiş! Sadece vapurdan inen insanlar yokuşu çıkıp trene yetişsin diye seçilmiş."
        show arda excited at ms_right("arda")
        deniz "Ve saati kuran genç usta da Nevin'in babası Rıfat Usta'ymış."
    else:
        deniz "Bu kule düşündüğümden çok daha eski, Arda. Her parçada altmış yıllık el işçiliği var."
        arda "Öyle. Makine hâlâ ayakta — sanki birisi tek bir pimi düzeltse tıkır tıkır çalışacak."

    if ms_knows("fact_c3_coastal_spur"):
        deniz "Masadaki 1966 haritasında Peron 3'ün nereye gittiği açıkça çizili. Hiçliğe değil — şehrin ucundaki Kıyı Feneri İskelesi'ne."
        show arda excited at ms_react_lean("right")
        arda "1967'de bütçe yüzünden iptal edilmiş! Kırmızı damgayı gördüm: 'Gitmediğin Yer.'"
        show arda excited at ms_right("arda")
        arda "Yani Peron 3'ün tabelasında yazan o cümle, aslında yarım bırakılmış gerçek bir kıyı hattının lakabıymış!"

    if ms_knows("fact_c3_two_tickets_arc"):
        deniz "İki biletin arkasındaki satırı okudun mu? 'Emanet sahibine ulaştığında kapı iki kişiye açılır.'"
        arda "Nevin Hanım'a babasının mektubu ulaştığına göre... bu gece o kapı son kez açılacak demektir."

    narrator "Aşağıdaki ana bekleme salonundan hafif bir kapı sesi ve tanıdık adımlar yükseliyor."
    arda "Eylül, Kemal abi ve Nevin Hanım aşağıda toplandı. İnelim, Deniz — bu gece hiçbir şeyi saklamadan konuşacağız."

    hide deniz with dissolve
    hide arda with dissolve
    $ ms_play_sfx("footsteps")

    jump c3_s03_the_five_at_midnight


## ============================================================================
## SAHNE 03 — GECE YARISINA YİRMİ KALA (BEŞ KARAKTER BİR ARADA & KRİTİK KARAR)
## ============================================================================
label c3_s03_the_five_at_midnight:
    $ ms_set_scene_meta("c3_s03_the_five_at_midnight", "23:40 / ANA SALON", "Gece Yarısına Yirmi Kala")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with slow_dissolve
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura

    narrator "Ana bekleme salonunun uzun ahşap banklarının yanında ilk kez beş kişi bir aradayız: Eylül, Kemal, Arda, Nevin ve ben."
    narrator "Arda gişenin arkasındaki eski elektrikli demlikten beş karton bardak sıcak çay doldurup herkese uzatıyor."

    show deniz soft at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    arda "İstasyonun tek çalışan cihazı şu çay demliği olabilir. Şeker isteyen?"
    deniz "Şekersiz, biliyorsun."

    hide arda with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    eylul "Benimkini de şekersiz koymuşsun, sağ ol Arda."
    narrator "Eylül bardağını avuçlayıp bana kısa, sıcak bir bakış atıyor. İki gece önceki gerginlikten eser yok."

    if ch01_ending == "eylul_yolu" and rel_eylul >= 65:
        eylul "İlk gece şu eski bankta oturup göz göze bile bakamıyorduk. Şimdi beş kişi çay içiyoruz."
        deniz "Bazen insanın bir yeri yeniden görebilmesi için karanlıktan korkmayı bırakması gerekiyormuş."
    elif ch01_ending == "kayip_kayit":
        eylul "İlk gece arşivden o sarı ilanla çıktığın an, yedi yıllık düğüm çözülmüştü zaten."
        deniz "O düğümü açmasaydık bugün beş kişi aynı masada oturamazdık."
    elif ch01_ending == "gitmedigin_yer":
        eylul "İlk gece Peron 3'ün eşiğinde durup geri döndüğün için hâlâ şükrediyorum, Deniz."
        deniz "Tek başıma binmeyecektim — bu gece ne göreceksek birlikte göreceğiz."
    else:
        eylul "Hâlâ her şey tuhaf geliyor ama... en azından bu kez kimse kapının arkasında tek başına kalmadı."

    hide deniz with dissolve
    hide eylul with dissolve
    show kemal guilty at ms_left("kemal") with dissolve
    show nevin stern at ms_right("nevin") with dissolve

    show kemal guilty at ms_react_lean("left")
    narrator "Kemal çay bardağını masaya bırakıp Nevin'in karşısında hafifçe öne eğiliyor. Sesi alçak ama bu kez hiç titremiyor."
    show kemal guilty at ms_left("kemal")

    kemal "Nevin Hanım... On yedi yıl önce o sabah şef defterden sayfayı yırttığında karşı çıkmadım."
    kemal "Babanın bana emanet ettiği zarfı da utancımdan dükkânına kadar götüremedim. Bunun bir bahanesi yok. Özür dilerim."

    narrator "Salonda kısa, dürüst bir sessizlik oluyor. Nevin gözlüğünü hafifçe düzeltip Kemal'e bakıyor."

    nevin "On yedi yılı tek bir özür geri getirmez, Kemal Bey. Bunu ikimiz de biliyoruz."
    show nevin neutral at ms_right("nevin") with dissolve
    if ms_knows("fact_c2_chief_coverup"):
        nevin "Ama o karbon kopyayı çöpten alıp saklamasaydın, ben babamın bana kırgın olduğunu sanarak ömrümü bitirecektim."
        nevin "Aynı masada çay içebiliyorsak... o yük ikimizin de sırtından biraz inmiş demektir."
    else:
        kemal "Bilmediğin bir şey daha var: şef asıl sayfayı yırttı ama altındaki mavi karbon kopyayı çöpten alıp on yedi yıl çekmecede sakladım. Gerçeği yok edemedim."
        $ ms_add_fact("fact_c2_chief_coverup")
        nevin "Demek o gece her şeyi yakıp atmamışsın, Kemal Bey... Bunu saklamadan söylemen bile yükümüzü biraz indiriyor."

    show kemal neutral at ms_react_sigh("left")
    narrator "Kemal'in omuzları yıllar sonra ilk kez gerçekten gevşiyor. Başını hafifçe öne eğip teşekkür ediyor."
    show kemal neutral at ms_left("kemal")

    hide kemal with dissolve
    show deniz soft at ms_left("deniz") with dissolve
    hide nevin with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    eylul "Gece yarısına yirmi dakika kaldı, Deniz."
    eylul "Bütün bu parçaları birleştirdikten sonra... bu gece 00:17'den neyle çıkmak istiyorsun?"

    mono "İlk gece kendimi savunuyordum. İkinci gece başkasının yarım kalmış hikâyesini taşıdım."
    mono "Şimdi saat neredeyse gece yarısı — ve bu kez sorunun cevabı tamamen bana ait."

    menu:
        "Gece yarısına yirmi dakika kala, bu geceyi ne için kapatmak istediğini söyle:"

        "Eylül'e bak: “Geçmişi çözmek için değil, seninle ve kendimle gerçekten ileri yürüyebilmek için.”":
            $ ms_apply_choice("c3_03_choose_future", rel_deltas={"eylul": 8}, add_flags=["flag_c3_choose_future"])
            show eylul warm at ms_react_nod("right")
            eylul "Bunu doğrudan gözlerime bakarak söylediğin için teşekkür ederim, Deniz."
            show eylul warm at ms_right("eylul")
            eylul "O zaman bu gece hangi kapı açılırsa açılsın, geriye bakmadan çıkalım."

        "Nevin ve Kemal'e dön: “Altmış yıllık bu emeği ve kırılan suskunluğu eksiksiz onarmak için.”":
            $ ms_apply_choice("c3_03_honor_legacy", rel_deltas={"kemal": 6, "nevin": 6}, add_flags=["flag_c3_honor_legacy"])
            hide eylul with dissolve
            show nevin neutral at ms_react_nod("right")
            nevin "Babam bunu duysa gurur duyardı. Hadi, yarım kalan tek bir diş bile bırakmayalım."
            show nevin neutral at ms_right("nevin")

        "Arda'ya dön: “Peron 3'ün bittiği yeri kendi gözümle görüp bu istasyonun son sırrını tamamlamak için.”":
            $ ms_apply_choice("c3_03_seek_horizon", rel_deltas={"arda": 8}, add_flags=["flag_c3_seek_horizon"])
            hide eylul with dissolve
            show arda excited at ms_react_nod("right")
            arda "İşte benim tanıdığım Deniz! Bu gece son sinyalin nereye çıktığını kesin göreceğiz."
            show arda excited at ms_right("arda")

    jump c3_s04_last_departure_choice


## ============================================================================
## SAHNE 04 — SON MAKAS (BÖLÜM 03 BÜYÜK 3 ROTA DALLANMASI)
## ============================================================================
label c3_s04_last_departure_choice:
    $ ms_set_scene_meta("c3_s04_last_departure_choice", "23:58 / ÜÇ PERON EŞİĞİ", "Son Makas")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg last_train at ms_z_bg(-260, 1.09) with slow_dissolve
    show fg last_train
    camera at ms_cam3d_parallax_gentle
    show fx_train_headlights
    show deniz neutral at ms_left("deniz") with dissolve
    show nevin neutral at ms_right("nevin") with dissolve

    narrator "Saat 23:58. Üç peronun kesiştiği ana geçitte yağmur tamamen durmuş; havada serin bir deniz kokusu var."
    narrator "Peron 3'teki trenin sarı farları sisin içinden yumuşakça yanıyor. Önümüzde son üç yol açılıyor."

    nevin "Ben yukarı, saat kulesine çıkıyorum. Babamın bükülen 17. dişini bu gece düzeltirsem saat ilk kez zorlanmadan 00:18'e geçecek."
    nevin "İstersen benimle gel, Deniz — feneri tutacak sakin bir ele ihtiyacım var."

    hide nevin with dissolve
    show kemal neutral at ms_right("kemal") with dissolve

    kemal "Üçüncü hattın bittiği yerde eski taş makas kulübesi var. Altmış yıl önce o makası kapatan emekli şef Rasim Usta hâlâ orada oturur."
    kemal "Eğer bu istasyonun 1966'da neden 00:17'ye kurulduğunu yaşayan son tanığından dinlemek istiyorsan, Arda'yla oraya yürüyelim."

    hide kemal with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    eylul "Ya da... elimizde yan yana iki boş Peron 3 bileti var, Deniz."
    eylul "İki gecedir o vagonun eşiğinde duruyoruz. İstersen Arda'yla birlikte kapısından içeri binelim ve rayların bizi nereye götürdüğünü kendi gözümüzle görelim."

    hide eylul with dissolve

    mono "Saat kulesinde onarılacak 17. diş. Eski makas kulübesinde 1966'nın yaşayan tanığı Rasim Usta. Ve Peron 3'te kapısı ilk kez iki bilet için açık bekleyen son tren."
    mono "Hangi yoldan gidersek gidelim, gece yarısını on sekiz geçe bütün yollar aynı kıyıya çıkacak."

    menu:
        "Gece yarısına iki dakika kala hangi yoldan ilerleyeceksin? (Bölüm 03 Büyük Rota Seçimi)"

        "Nevin ve Kemal ile Saat Kulesi'ne çık; 17. dişi onar. {size=-6}{color=#F4D08A}(Rota A — Saat Kulesi ve Miras){/color}{/size}":
            $ ms_apply_choice("c3_04_route_tower", rel_deltas={"nevin": 6, "kemal": 4}, set_ch03_route="tower")
            mono "On yedi yıldır duran bu saati kendi ellerimizle serbest bırakmadan hiçbir yere gitmeyeceğim."
            jump c3_s05a_clock_tower

        "Kemal ve Arda ile Eski Makas Kulübesi'ne yürü; Rasim Usta'yı bul. {size=-6}{color=#A6CBE0}(Rota B — 1966 Kuruluş Sırrı){/color}{/size}":
            $ ms_apply_choice("c3_04_route_signal", rel_deltas={"kemal": 6, "arda": 4}, set_ch03_route="signal")
            mono "Altmış yıl önce o ilk makası kapatan adam hâlâ hayattaysa, gerçeği kaynağından dinleyelim."
            jump c3_s05b_signal_box

        "Eylül ve Arda ile iki boş bileti okut; Peron 3'teki vagona bin. {size=-6}{color=#9BD3DA}(Rota C — Hareket Eden Vagon){/color}{/size}":
            $ ms_apply_choice("c3_04_route_train", rel_deltas={"eylul": 6, "arda": 6}, set_ch03_route="train")
            mono "Yedi yıl önce o trene yalnız binmiştim. Bu gece korkmadan, yan yana binelim."
            jump c3_s05c_boarding_platform3
