## ============================================================================
## BÖLÜM 02 — 00:18 / YIRTIK SAYFA
## GİRİŞ ETİKETLERİ + ORTAK AÇILIŞ SAHNELERİ (SAHNE 01, 02, 03, 04)
## ============================================================================

label ch02_start_from_eylul:
    $ ms_prepare_ch02_standalone("eylul_yolu")
    jump ch02_start

label ch02_start_from_record:
    $ ms_prepare_ch02_standalone("kayip_kayit")
    jump ch02_start

label ch02_start_from_untraveled:
    $ ms_prepare_ch02_standalone("gitmedigin_yer")
    jump ch02_start

label ch02_start:
    $ current_chapter = 2
    $ clues_tab = 2
    if ch01_ending is None:
        $ ch01_ending = reached_ending if reached_ending else "eylul_yolu"
    $ ms_stop_all_audio(fadeout=0.6)
    camera at ms_cam3d_reset
    scene black with mist_fade

    centered "{font=fonts/LabelMono.ttf}{size=22}{color=#F4D08A}BÖLÜM 02{/color}{/size}{/font}\n\n{font=fonts/DisplaySerif.ttf}{size=64}00:18 — YIRTIK SAYFA{/size}{/font}\n\n{font=fonts/DisplaySerif-Italic.ttf}{size=30}{color=#A6CBE0}“Bir sayfa defterden yırtılınca yaşanmamış olmaz; sadece okunacağı geceyi bekler.”{/color}{/size}{/font}"

    jump c2_s01_morning_after


## ============================================================================
## SAHNE 01 — 00:18'DEN SONRA (BÖLÜM 01 FİNALİNE GÖRE 3 DEVİR VARYANTI)
## ============================================================================
label c2_s01_morning_after:
    $ ms_set_scene_meta("c2_s01_morning_after", "10:00 / ESKİ RIHTIM", "00:18'den Sonra")
    $ ms_play_ambient("morning_harbor")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c2_morning_city at ms_z_bg(-180, 1.25) with mist_fade
    show fx morning_sunbeams
    show fx bakery_glow
    show fg morning_city
    camera at ms_cam3d_parallax_gentle
    show fx morning_sunbeams

    narrator "Sabah yağmur dinmiş. Islak taş kaldırımlardan hafif bir serinlik yükseliyor."
    narrator "Bulutlu göğün altından eski garın yüksek taş kemerleri ilk kez gündüz ışığında seçiliyor."

    mono "Dün geceki karanlık çekilince şehir sıradan bir yere dönmüş gibi duruyor."
    if ms_has_flag("flag_tone_avoidant"):
        mono "Dün gece sadece yağmurdan kaçtığımı söyleyip duruyordum; şimdi sabahın köründe yine bu istasyonun izindeyim."
    elif ms_has_flag("flag_tone_honest"):
        mono "Yarım kalan defteri kapatmak için gelmiştim; meğer sadece benim defterim değilmiş."
    elif ms_has_flag("flag_tone_curious"):
        mono "Dün gece o tren sesinin peşinden yürümüştüm; şimdi sabah ışığında bile aklım hâlâ o saatte."
    else:
        mono "Otel penceresinden baktığımda bile saatlerin normal aktığına ikna olmak birkaç dakikamı aldı."

    narrator "Rıhtıma inen eski fırının dışarıdaki iki küçük ahşap masasında buharı tüten iki karton bardak kahve duruyor."
    narrator "Eylül, ceketinin yakasını kaldırmış, beni görünce elini hafifçe kaldırıyor."

    show deniz soft at ms_enter_left("deniz")
    show eylul warm at ms_enter_right("eylul")

    if ch01_ending == "eylul_yolu":
        eylul "Saat on dedim, dokuz elli sekizde geldin. Yedi yılda bir şeyi kesin değiştirmişsin."
        deniz "Şekersiz aldın mı?"
        eylul "Şekersiz. Yanına da iki sıcak simit koydum — dün geceki yüzün hâlâ solgun."
        if ms_has_flag("flag_eylul_trusted"):
            eylul "Dün gece 'sormadan gittim' dediğin an, yedi yılın yarısı o an düştü, Deniz."
        elif ms_has_flag("flag_eylul_friction"):
            eylul "Dün gece eski savunmamıza düşer gibi olduk... ama yine de sabah burada oturuyorsun. Bu da bir şey."
        else:
            eylul "En azından bugün ikimiz de aynı masadayız."
        narrator "İkimiz de ilk kez yedi yıl öncesinin ağırlığı olmadan gülümsüyoruz. Küçük, abartısız, gerçek bir sabah anı."
        show eylul neutral at ms_right("eylul") with dissolve
        eylul "Ama masaya oturmadan önce fırındaki yaşlı kadın şunu bıraktı."
        eylul "Dün gece istasyondan çıktığımızda ceketinden düşmüş sanmış — ama bizim değil."
        narrator "Eylül, peçetenin üstüne kalın, köşeleri hafif sararmış eski bir kartvizit koyuyor."
        narrator "Üstünde kabartma harflerle “Rıfat Usta — Saat Tamiri & Cilt Atölyesi. Yeni İşletmeci: N. A.” yazıyor."
        narrator "Peçetenin kenarında ise Arda'nın aceleyle kurşun kalemle düştüğü bir not var: “Gündüz gelin, konsol 00:17'yi tekrar sayıyor.”"
        mono "Geceyi arkamızda bıraktığımızı sanmıştım. Ama garın saati sabah güneşiyle bile ilerlemiyor."

    elif ch01_ending == "kayip_kayit":
        eylul "Gece yarısından sonra arşive döndüğünü duyunca sabah gelmeyeceksin sandım, Deniz."
        deniz "Söz vermiştim. Bir daha yarım bırakmayacağımı söyledim."
        eylul "İyi. Kahven soğumadan iç — şekersiz aldım."
        deniz "Önce sana göstermem gereken bir şey var."
        narrator "Cebimden Kemal'in teslim ettiği, köşelerinde tek bir bant izi bile olmayan sarı geçit ilanını çıkarıp masaya bırakıyorum."
        show eylul hurt at ms_react_shock("right")
        narrator "Eylül kâğıdı iki eliyle tutuyor; uzun bir süre tek kelime etmiyor."
        show eylul hurt at ms_right("eylul")
        eylul "Hiç asmamış..."
        eylul "Yedi yıl boyunca kendime kızdığım o gece, tek bir bant parçası yüzündenmiş."
        deniz "Kemal de saklamayı bıraktı. Ama arşivde başka bir şey daha çıktı, Eylül."
        deniz "Bizim gecemizden tam on yıl önce aynı 00:17 arızası yaşanmış — ve ertesi sabahın sayfası defterden yırtılmış."
        show eylul neutral at ms_right("eylul") with dissolve
        narrator "Eylül başını kaldırıp masanın kenarına koyduğum kararmış pirinç anahtara bakıyor. Sapındaki ince kazımayı işaret ediyor: “R.U. 17.”"
        eylul "Rıfat Usta... İki kapı aşağıdaki eski saatçi dükkânının tabelasında hâlâ o isim yazıyor, Deniz."

    else:
        eylul "Sabaha karşı istasyonun kapısında seni görünce bir an yine trene bindin sandım."
        deniz "Binmedim. Kapısı açıldı ama eşikte durdum."
        deniz "Senin burada olduğunu bilerek bir daha gözüm kapalı gidemezdim."
        show eylul warm at ms_react_sigh("right")
        eylul "Bunu duyduğuma sevindim. Otur, kahven soğuyor."
        show eylul neutral at ms_right("eylul")
        narrator "Cebimden varış yeri boş 00:17 Peron 3 biletini çıkarıp masanın kenarına koyuyorum."
        narrator "Eylül'ün gözleri biletin üstündeki taze mürekkebe takılıyor."
        eylul "Bu bilet... yeni basılmış."
        deniz "Vagonun en ucundaki masada da açılmamış beyaz bir zarf vardı."
        deniz "Az önce Arda aradı: şebekesiz konsol bu sabah gündüz vakti bile 00:17 sinyalini tekrar verdi."
        eylul "O zaman bu kahveyi bitirip istasyona yürüyelim."
        eylul "Bu kez tek başına girmeni istemiyorum."

    narrator "Eylül bardağını iki avucunun arasına alıyor. Sabah rüzgârı rıhtımdan hafif bir deniz ve taze ekmek kokusu getiriyor."
    narrator "Karşı sokaktan bir martı alçaktan süzülüp eski garın taş çatısına konuyor."

    eylul "Garip, değil mi? Dün gece o kemerlerin altında nefes alamıyorduk. Sabah olunca sıradan bir taş bina gibi görünüyor."
    deniz "Sıradan değil. Sadece gündüzleri susuyor."

    mono "Dün gece yedi yıllık yanlış anlama kırıldı."
    mono "Bugün önümüzde iki ayrı şey duruyor: gerçek dünyada yeni kurulan bu sessiz yakınlık — ve istasyonda hâlâ cevapsız duran o on yedi yıllık yırtık sayfa."

    menu:
        "Kahveni içerken Eylül'e ne söyleyeceksin?"

        "“Ne bulursak bulalım, bu kez tek başıma kaybolmayacağım. Yanımda gel.”":
            $ ms_apply_choice("c2_01_stay_present", rel_deltas={"eylul": 6}, add_flags=["flag_c2_together"])
            show eylul warm at ms_react_nod("right")
            eylul "Bunu duymaya ihtiyacım vardı."
            show eylul warm at ms_right("eylul")
            eylul "İstasyondan hoşlanmıyorum ama geride kalmaktan daha çok yoruldum."

        "“O saatin neden 00:17'de takıldığını çözmeden bu şehirde rahat edemeyeceğim.”":
            $ ms_apply_choice("c2_01_follow_clock", rel_deltas={"arda": 4}, add_flags=["flag_c2_driven"])
            show deniz tense at ms_left("deniz") with dissolve
            eylul "Biliyorum. Merak ettiğin şeyi yarım bırakmazsın."
            eylul "Yeter ki dün geceyi unutup sadece o saate kilitlenme."

    $ ms_play_sfx("footsteps")
    hide deniz with dissolve
    hide eylul with dissolve
    narrator "Rıhtım yokuşundan yukarı, eski gar binasına doğru yürüyoruz. Gündüz ışığında bile taşın rengi serin ve ağır."

    jump c2_s02_daylight_station


## ============================================================================
## SAHNE 02 — GÜNDÜZ GARI (BÖLÜM 02 İLK GERÇEK İNCELEME)
## ============================================================================
label c2_s02_daylight_station:
    $ ms_set_scene_meta("c2_s02_daylight_station", "10:25 / GÜNDÜZ GARI", "Gündüz Garı")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music(None)

    camera at ms_cam3d_reset
    scene bg c2_daylight_gate at ms_z_bg(-180, 1.24) with mist_fade
    show fx daylight_clock_live
    show fx morning_sunbeams
    show fg daylight_gate
    camera at ms_cam3d_parallax_gentle
    show fx morning_sunbeams

    narrator "Yüksek gotik pencerelerden soluk sabah ışığı süzülüp taş zemine düşüyor."
    narrator "Gündüz saatinde gar boş ama ürkütücü değil; sadece unutulmuş bir kütüphane gibi sakin."

    narrator "Ama kapının üstündeki büyük pirinç saat yine 00:17'de duruyor. Gün ışığının altında bile akrep bir milim oynamamış."

    mono "Dün gece karanlıktan sandığım o boğuk tıkırtı, sabah sessizliğinde daha bile net duyuluyor."

    show deniz neutral at ms_enter_left("deniz")
    show kemal neutral at ms_enter_right("kemal")

    narrator "Kemal hâlâ gişenin arkasında. Üzerinde aynı koyu lacivert ceket var; sanki gece vardiyasından sonra hiç eve gitmemiş."

    kemal "Sabah sabah yine mi buradasın, Deniz? Gündüz treni iki saat sonra."
    deniz "Siz de nöbeti devretmemişsiniz, Kemal Bey."
    kemal "Gündüz görevlisi izinli."
    narrator "Kemal masadaki soğumuş çay bardağını elinde çeviriyor."
    kemal "Hem... dün geceden sonra eve gidip uyuyamadım."

    if ms_has_flag("flag_kemal_confronted") or ms_has_flag("flag_kemal_cold"):
        show kemal guilty at ms_right("kemal") with dissolve
        kemal "Dün gece yüzüme söylediklerin kulağımdan gitmedi. Haklıydın da — bir kâğıt parçası o geceyi temize çıkarmıyor."
        deniz "Buraya hesap sormaya değil, on yedi yıl önce başlayan şeyi anlamaya geldim."
    elif ms_has_flag("flag_kemal_forgiven") or ms_has_flag("flag_kemal_empathy"):
        kemal "Dün gece beni yargılamak yerine neden sustuğumu sorman... on yedi yıldır ilk kez biri dinledi, Deniz."
        deniz "Bugün de saklanacak bir şey kalmasın diye buradayız."
    elif ch01_ending == "kayip_kayit":
        kemal "Yedi yıl sakladığım kâğıdı sana verdikten sonra, evin duvarları üstüme geldi sanki."
        deniz "Bence bugün ilk kez daha rahat nefes alıyorsunuz."
    else:
        kemal "Dün gece o geçitten çıkarken yüzündeki ifadeyi gördüm. Bir şeylerin hâlâ yarım kaldığını biliyordum."

    narrator "Gişe tezgâhının üstünde eski eşyalar ve açık bırakılmış bir kayıt defteri sabah güneşinde seçiliyor."

    ## ETKİLEŞİMLİ İNCELEME #1 (Gizemli Arama — Nesne Adlarını Ele Vermez)
    hide deniz with dissolve
    hide kemal with dissolve
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c2_s02_daylight_station",
        "Kemal'le derinleşmeden önce gündüz ışığında giriş holünü ve gişe çevresini dikkatlice tara — üç iz sabah ışığında seçilmeyi bekliyor."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz neutral at ms_left("deniz") with dissolve
    show kemal neutral at ms_right("kemal") with dissolve

    if ms_knows("fact_c2_key_initials"):
        deniz "Şu anahtarın üstünde 'R.U. 17' kazılı."
        deniz "Gar idaresinin anahtarı değil bu — eski saat ustası Rıfat Usta'nın mı?"
        show kemal guilty at ms_react_shiver("right")
        narrator "Kemal'in gözleri bir anlığına anahtara kayıyor. İnkar etmeye yeltenip vazgeçiyor."
        show kemal guilty at ms_right("kemal")
        kemal "Gözünden kaçmamış."
        kemal "Evet. Bu istasyonun büyük saatini de güney geçidinin mekanik kilidini de Rıfat Usta kurmuştu."
    else:
        deniz "On yedi yıl önce yırtılan şu sayfa... O gece gerçekten bir yolcu kayıp mı oldu?"
        kemal "Defterde öyle yazıyor."
        kemal "Ama bazen deftere yazılanla sabah olan aynı şey değildir, Deniz."

    if ms_knows("fact_c2_chief_seal"):
        deniz "Yırtılan sayfanın dikiş payında mor bir mühür yarısı kalmış: 'Gizli Tasnif — Gar Şefi'."
        deniz "Sayfa eskidiği için düşmemiş, bilerek koparılmış."
        show kemal guilty at ms_react_sigh("right")
        kemal "Eski şef soruşturmadan korkardı. 'Dosya kapanırsa kimse başımızı ağrıtmaz' derdi."
        show kemal guilty at ms_right("kemal")
        kemal "2009 yılıydı; daha otuzlarımdaydım... sustum."

    if ms_knows("fact_c2_bakery_address"):
        deniz "Rıhtım Sokak No: 17'deki eski saatçi dükkânı hâlâ açık. Kartvizitte 'Yeni İşletmeci: N. A.' yazıyor."
        show kemal neutral at ms_react_shock("right")
        kemal "Dur bir dakika... Rıfat Usta'nın dükkânı mı açık?"
        show kemal neutral at ms_right("kemal")
        kemal "Ben kızı bu şehirden temelli gitti sanıyordum."

    narrator "Tam o anda ana bekleme salonunun kemerinden Arda elinde bir tomar kâğıtla çıkıp bize işaret ediyor; gündüz boyunca ayrı kollardan iz sürmeye karar veriyoruz."

    jump c2_s03_the_torn_edge


## ============================================================================
## SAHNE 03 — YIRTIK KENAR (DÖRT KARAKTERİN KESİŞİMİ & KRİTİK KARAR)
## ============================================================================
label c2_s03_the_torn_edge:
    $ ms_set_scene_meta("c2_s03_the_torn_edge", "18:10 / ANA SALON", "Yırtık Kenar")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-170, 1.23) with slow_dissolve
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show fx dusk_amber

    narrator "Öğleden sonrayı üç ayrı koldan geçiriyoruz: Arda kontrol odasında eski manyetik yedekleri söküyor, Eylül rıhtım esnafına Rıfat Usta'nın atölyesini soruyor, ben de gişedeki ciltleri tarıyorum."
    narrator "Güneş rıhtımın ardında alçalıp hava alacakaranlığa döndüğünde saat 18:10'u gösteriyor; dört kişi ilk kez ana bekleme salonunun uzun ahşap banklarının yanında yan yana duruyor."

    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_enter_right("arda")

    if ms_has_flag("flag_arda_allied"):
        arda "Dün gece bana inanıp o konsolu açtırdığından beri elimdeki en net veri bu, Deniz."
    elif ms_has_flag("flag_arda_skeptic"):
        arda "Dün gece 'eski yazılım döngüsüdür' demiştin ya — fişini söktüğüm makine gündüz vakti bile satır attı."

    arda "Dışarıda güneş varken bile kontrol odasındaki konsol her saat başının on yedinci dakikasında tek bir darbe sinyali verdi."
    deniz "Şebekeyi dün gece sökmemiş miydin?"
    show arda shocked at ms_react_lean("right")
    arda "Söktüm! Fişi elimde tutarken bile ekran tek bir satır attı."
    show arda excited at ms_right("arda")
    arda "Üstelik bu sinyal ne yedi yıl önceki geceden ne de bugünden başlıyor. En eski iz tam on yedi yıl öncesine, 2009'a tarihleniyor."

    hide arda with dissolve
    show kemal guilty at ms_right("kemal") with dissolve

    kemal "On yedi yıl önce... O geceyi kapatın artık."
    kemal "Rıfat Usta yıllar önce vefat etti. Kızı da bu şehri terk edip gitti."
    kemal "Eski tozları kaldırmanın kimseye faydası yok."

    if ms_knows("fact_c2_bakery_address"):
        deniz "Şehri terk etmemiş olabilir, Kemal Bey. Rıhtımdaki dükkân 'N. A.' adına hâlâ açık."
        narrator "Kemal bir an duraksıyor; bakışı yüksek pencerelerin dışındaki rıhtım yönüne kayıyor."
        kemal "...Eğer geri döndüyse bile, bu istasyonun adını duymak isteyeceğini hiç sanmam."

    hide kemal with dissolve
    show eylul hurt at ms_right("eylul") with dissolve

    narrator "Eylül pencerenin önünden dönüp doğrudan bana bakıyor. Yüzünde öfke yok ama çok tanıdık bir tedirginlik var."

    eylul "Deniz, dün gece yedi yılın hesabını zor kapattık."
    eylul "Sabah kahve içerken ilk kez nefes aldık."
    eylul "Şimdi soruyorum: bu on yedi yıllık hikâyenin peşinden gidersek, yine bu istasyonun içinde mi sıkışacağız?"

    mono "Haklı bir soru. Merakım yüzünden az önce yeniden kurduğum bağı örselemek istemiyorum."
    mono "Ama o saat hâlâ duruyor — ve birisinin yarım kalmış emaneti hâlâ burada."

    menu:
        "Eylül, Kemal ve Arda senin cevabını bekliyor. Bu gece neye söz vereceksin?"

        "Eylül'e dön: “Bu kez kaçmak için değil, bu istasyonun gölgesini aramızdan kaldırmak için bakıyorum.”":
            $ ms_apply_choice("c2_03_promise_eylul", rel_deltas={"eylul": 8, "kemal": 2})
            show deniz soft at ms_left("deniz") with dissolve
            show eylul warm at ms_react_nod("right")
            eylul "Peki. Ama tek başına kaybolmak yok."
            show eylul warm at ms_right("eylul")
            eylul "Bu kez ne görüyorsak birlikte göreceğiz."

        "Kemal'e dön: “On yedi yıl önce de susmuşsunuz, Kemal Bey. Bugün o sayfayı açmazsak aynı şey tekrar edecek.”":
            $ ms_apply_choice("c2_03_press_kemal", rel_deltas={"kemal": -6, "arda": 5})
            show deniz tense at ms_left("deniz") with dissolve
            hide eylul with dissolve
            show kemal guilty at ms_right("kemal") with dissolve
            kemal "Sert konuşuyorsun, Deniz. Belki de haklısın."
            kemal "Ama gençken bir şefin emrine karşı çıkmak sandığın kadar kolay değildi."

        "Üçüne de bak: “Kimseyi yargılamak için burada değilim. Sadece yarım kalmış bir insan hikâyesini tamamlamak istiyorum.”":
            $ ms_apply_choice("c2_03_balance_both", rel_deltas={"eylul": 4, "kemal": 5, "arda": 3})
            show deniz soft at ms_left("deniz") with dissolve
            show eylul warm at ms_right("eylul") with dissolve
            eylul "Bu cümle... dün gecekinden çok daha farklı."
            eylul "Tamam, dinliyorum."

    jump c2_s04_three_leads


## ============================================================================
## SAHNE 04 — ÜÇ İZ (BÖLÜM 02 BÜYÜK ROTA DALLANMASI)
## ============================================================================
label c2_s04_three_leads:
    $ ms_set_scene_meta("c2_s04_three_leads", "19:40 / ALACAKARANLIK HOLÜ", "Üç İz")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-170, 1.23) with slow_dissolve
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show fx dusk_amber
    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    narrator "Akşam kararıyor. Yüksek kemerlerin ardındaki peron fenerleri tek tek yanmaya başlıyor."
    narrator "Gece yarısına birkaç saat kala üç ayrı iz önümüzde netleşiyor."

    arda "Bence olayın mekanik kalbi aşağıda: güney geçidinin altındaki eski röle odası."
    arda "Orada şebekesiz bakır bir anons tamburu var. Aşağı inip neyin tetiklendiğini kendi gözümüzle görebiliriz."
    deniz "Aşağısı kilitli değil mi?"
    arda "Eski bakım kapısının sürgüsü gevşek. Fenerim de osiloskobum da hazır."

    hide arda with dissolve
    show kemal neutral at ms_right("kemal") with dissolve

    kemal "Eğer gerçekten on yedi yıl önceki sabah ne yazıldığını görmek istiyorsan... arşivde kilitli alt raf var."
    kemal "Anahtarı ben açarım. Ama neyle karşılaşacağımızı bilerek gel."

    hide kemal with dissolve
    show eylul neutral at ms_right("eylul") with dissolve

    eylul "İstasyondaki tozlu kâğıtları boş verip doğrudan yaşayan insana soralım derim."
    eylul "Rıhtımdaki o eski saatçi atölyesi kapanmadan gidelim; belki o gece 'kayıp' yazılan yolcu hâlâ kapının ardındadır."

    hide eylul with dissolve

    mono "Üç ayrı iz, üç ayrı kapı."
    mono "Rıhtımdaki atölyede yaşayan bir tanık, arşivin alt rafında 17 yıl saklanmış bir belge, güney geçidinin altında ise ilk 00:17 sinyalinin mekanik kalbi."

    menu:
        "Gece 00:17'yi vurmadan önce hangi izin peşinden gideceksin? (Bölüm 02 Büyük Rota Seçimi)"

        "Eylül ile Rıhtım Sokak No: 17'deki Saatçi Atölyesi'ne git. {size=-6}{color=#A6CBE0}(Rota A — Nevin ve Yaşayan Tanık){/color}{/size}":
            $ ms_apply_choice("c2_04_route_eylul", rel_deltas={"eylul": 6}, set_ch02_route="eylul")
            mono "Defterler insanın ne hissettiğini yazmaz. Eğer o yolcu hâlâ bu şehirdeyse, gerçeği doğrudan ondan dinlemeliyiz."
            jump c2_s05a_clockmaker_shop

        "Kemal ile Arşiv Odası'ndaki kilitli alt rafı aç. {size=-6}{color=#F4D08A}(Rota B — Yırtık Sayfa ve Suskunluk){/color}{/size}":
            $ ms_apply_choice("c2_04_route_kemal", rel_deltas={"kemal": 6}, set_ch02_route="kemal")
            mono "Kemal 17 yıl sonra ilk kez kendi eliyle o çekmeceyi açmaya razı oldu. O kâğıdı görmeden çıkamam."
            jump c2_s05b_lower_archive

        "Arda ile Güney Geçidi altındaki Röle Odası'na in. {size=-6}{color=#9BD3DA}(Rota C — Bakır Tambur ve Peron 3){/color}{/size}":
            $ ms_apply_choice("c2_04_route_arda", rel_deltas={"arda": 6}, set_ch02_route="arda")
            mono "Şebekesiz bir mekanizma 17 yıldır aynı dakikada neden vuruyor? Önce aşağıdaki röle odasını kendi gözümle göreceğim."
            jump c2_s05c_relay_vault
