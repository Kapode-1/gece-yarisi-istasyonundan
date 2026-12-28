## ============================================================================
## BÖLÜM 01 — ORTAK AÇILIŞ SAHNELERİ (SAHNE 01, 02, 03, 04)
## ============================================================================

## ============================================================================
## SAHNE 01 — YAĞMURLU ŞEHİR
## ============================================================================
label s01_rainy_city:
    $ ms_set_scene_meta("s01_rainy_city", "00:14 / YAĞMURLU ŞEHİR", "Yağmurlu Şehir")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music(None)

    camera at ms_cam3d_reset
    scene bg rainy_city at ms_z_bg(-260, 1.09) with mist_fade
    show fg rainy_city
    show fx_midnight_rain
    show fx_wind_gusts
    camera at ms_cam3d_rainy_walk

    narrator "Yağmur, istasyona inen taş kaldırımda ince bir çizgi gibi akıyor. Sokak fenerleri yarı kapalı dükkân kepenklerinde sıcak, altın lekeler bırakıyor."

    mono "Yedi yıl. Bir şehirden bu kadar uzak kalınca sokaklar küçülmüş gibi geliyor. Ya da ben başka yere bakmayı öğrenmişim."

    narrator "Caddenin sonunda eski gar binasının yüksek kemerleri ve fener ışıkları seçiliyor. Ay ışığı gül pencerenin arkasından sise karışarak iniyor."

    narrator "Karşı köşedeki küçük pastanenin tabelası sönük. Eskiden gece yarısına kadar ışığı açık kalır, camdan sıcak çörek kokusu taşardı. Şimdi kepenklerin üstünde ıslak bir afiş artığı sallanıyor."

    mono "Bu saatte istasyonun da kapalı olması lazım. Bu şehirde gece yarısından sonra kimse bir yere gitmez."

    narrator "Telefonun ekranı bileğimdeki saati doğruluyor: 00:14. Kaldırımın kenarında duruyorum. Yağmur yakamdan içeri sızmaya başlıyor."

    $ ms_play_sfx("distant_train")
    show fx_distant_train_light
    camera at ms_cam3d_tremor
    narrator "Tam geri dönecekken, şehrin alt tarafından, ıslak rayların üstünden boğuk ve uzun bir tren düdüğü yükseliyor."
    camera at ms_cam3d_parallax_gentle

    mono "Bir dakika. Son tren çoktan kalkmış olmalıydı."

    narrator "Ayaklarımın altındaki ıslak taş kaldırımda neredeyse hissedilmeyen ince bir titreşim geçiyor. Yakın bir hattan değil, sanki çok uzaktan gelen bir demir sesi."

    narrator "Ses kesiliyor. Geriye sadece yağmurun taşları döven ritmi kalıyor — ama garın yüksek pencerelerinden taşan altın ışık az önce olduğundan daha parlak."

    mono "Yedi yıl önce bu caddeden yürüyüp bir daha arkama bakmamıştım. Şimdi tam aynı saatte yine buradayım."

    mono "İnsan bazı yerleri unuttuğunu sanıyor. Ta ki yağmur aynı taşın üstüne düşünceye kadar."

    menu:
        "Kendine dürüst ol: Bu gece buraya neden geldin?"

        "Yarım kalan bir şeyi kapatmak için.":
            $ ms_apply_choice("c01_close_past", add_flags=["flag_tone_honest"])
            mono "İnsan bir defteri kapatmadığında, yeni açtığı her sayfanın kenarında eski mürekkep lekesi kalıyor."
            mono "En azından bir kez içeri girip bakacağım. Sonra ne olacaksa olsun."

        "Sadece bu sokaktan geçiyordum. Fazla anlam yükleme.":
            $ ms_apply_choice("c01_just_passing", add_flags=["flag_tone_avoidant"])
            mono "Otel bu caddenin iki sokak yukarısında. Hepsi bu. Yağmur dursun diye içeri girip çıkacağım."
            mono "Kendime bile inandırıcı gelmiyor ama şimdilik bu kadar yeter."

        "Bilmiyorum. Ayaklarım beni buraya getirdi.":
            $ ms_apply_choice("c01_drawn_here", add_flags=["flag_tone_curious"])
            mono "Bazen insan karar verdiğini sanıyor, oysa sadece bir alışkanlığın peşinden yürüyor."
            mono "Ve o tren sesi... Bu saatte kalkan bir trenin nereden geldiğini görmeden dönemem."

    $ ms_play_sfx("footsteps")
    narrator "Paltomun yakasını kaldırıp istasyon merdivenlerine doğru yürüyorum. Islak taş basamaklar her adımda yankılanıyor."

    $ ms_play_sfx("door_open")
    narrator "Ağır ahşap kapı ittiğimde kilitli değil. Pirinç kol elime soğuk değiyor, menteşeler uzun bir iç çekiş gibi gıcırdıyor."

    jump s02_station_gate


## ============================================================================
## SAHNE 02 — İSTASYONUN KAPISI (CANLI 00:16→00:17 ARA SAHNESİ + GİZEMLİ İNCELEME)
## ============================================================================
label s02_station_gate:
    $ ms_set_scene_meta("s02_station_gate", "00:17 / GİRİŞ HOLÜ", "İstasyonun Kapısı")
    $ ms_play_ambient("station_ambience")
    $ ms_play_sfx("clock_tick")
    camera at ms_cam3d_reset

    ## CANLI SAAT ARA SAHNESİ: Kapıdan girerken saat 00:16'dan 00:17'ye kayıp kilitlenir
    call screen clock_transition_cutscene(
        "00:16 → 00:17 · İSTASYON KAPISI",
        "Eşikten adım attığın saniye dışarıdaki yağmur susuyor — kapı üstündeki saat 00:17 çizgisine vurup takılı kalıyor.",
        start_deg=96.0,
        end_deg=102.0,
        dial_img="images/props/prop_clock_dial.png"
    )

    camera at ms_cam3d_reset
    scene bg station_gate at ms_z_bg(-260, 1.09) with mist_fade
    show fx_gate_clock_live
    show fx_moonlight_beams
    show fg station_gate
    camera at ms_cam3d_parallax_gentle

    narrator "İçerisi dışarıdaki yağmurdan kopmuş gibi sessiz. Yüksek gotik kemerlerden süzülen gümüş ay ışığı ile duvar fenerlerinin sıcak altın parıltısı taş zeminde buluşuyor."

    narrator "Gişenin önü bomboş. Yalnızca eski ahşap kokusu, ıslak ceketimden süzülen birkaç damla ve tavanın derinliklerinden gelen hafif bir uğultu var."

    mono "Giriş kapısının hemen üstündeki büyük saat gözüme çarpıyor. 00:17."

    mono "Sanki ben yedi yıl önce bu kapıdan çıktığım dakika neyse, içeride zaman orada kalmış."

    show deniz neutral at ms_enter_left("deniz")
    show kemal neutral at ms_enter_right("kemal")

    narrator "Oymalı ahşap gişenin arkasından bir sandalye gıcırtısı geliyor. Kır saçlı, lacivert görevli ceketli bir adam fincanını bırakıp bana bakıyor."

    kemal "Islanmışsın. Kapıyı kapat da soğuk girmesin."

    mono "Sesi tanıdık. Yüzündeki çizgiler derinleşmiş ama o geceden hatırladığım görevli bu — Kemal."

    ## GERÇEK İNCELEME ETKİLEŞİMİ (Gizemli Arama Modu)
    hide deniz with dissolve
    hide kemal with dissolve
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "s02_station_gate",
        "Konuşmayı derinleştirmeden önce giriş holünü dikkatlice tara — üç gizli iz gölgelerin arasında seni bekliyor."
    )
    camera at ms_cam3d_parallax_gentle

    show deniz neutral at ms_left("deniz") with dissolve
    show kemal neutral at ms_right("kemal") with dissolve

    deniz "Saat neden durmuş?"
    kemal "Hangisi?"
    deniz "Kapının üstündeki."
    kemal "O çalışıyor."
    show deniz tense at ms_react_lean("left")
    deniz "00:17'yi gösteriyor."
    show deniz tense at ms_left("deniz")
    kemal "Biliyorum."

    narrator "Kemal başka bir şey eklemiyor. Önündeki defterin köşesini parmağıyla düzeltiyor; gözlerini benden değil, tam arkamdaki kapıdan kaçırıyor."

    if ms_knows("fact_clock_stopped"):
        deniz "Az önce yakından dinledim. İçeriden tıkırtı geliyor ama yelkovan tek bir çizgi bile kıpırdamıyor."
        kemal "Eski mekanizma. Bazen aynı dişte takılır, kendi kendine döner durur. Alışırsın."

    if ms_knows("fact_no_official_0017"):
        deniz "Çizelgede son tren 23:55 görünüyor. Az önce dışarıdan tren sesi duydum."
        show kemal guilty at ms_react_nod("right")
        kemal "Yük hattıdır. Ya da yağmurlu gecelerde rüzgâr eski demir köprüden ses taşır. Çizelgede olmayan tren kalkmaz."
        show kemal neutral at ms_right("kemal")

    show deniz neutral at ms_left("deniz") with dissolve
    kemal "Birini mi bekliyorsun, yoksa sadece yağmurdan mı kaçtın?"

    menu:
        "Kemal'e nasıl karşılık vereceksin?"

        "“Beni hatırladınız mı, Kemal Bey?”":
            $ ms_apply_choice("c02_ask_recognition", rel_deltas={"kemal": 4})
            show kemal guilty at ms_react_shiver("right")
            narrator "Kemal'in eli defterin üstünde bir anlığına donuyor. Çok kısa, ama gözden kaçmayacak kadar net."
            show kemal guilty at ms_right("kemal")
            kemal "İstasyonun kapısından her yıl binlerce yüz geçer... Ama bazı geceler unutulmuyor. Hoş geldin, Deniz."

        "“Sadece biraz bekleyip çıkacağım.”":
            $ ms_apply_choice("c02_keep_short")
            show kemal neutral at ms_react_nod("right")
            kemal "Nasıl istersen. Bekleme salonu açık. Ama peron kapılarına fazla yaklaşma, zemin kaygan."
            show kemal neutral at ms_right("kemal")

    $ ms_play_sfx("footsteps")
    hide deniz with dissolve
    hide kemal with dissolve
    narrator "Gişenin önünden ayrılıp ana bekleme salonuna açılan taş kemerden geçiyorum. Yüksek pencerenin yanında duran bir siluet, yağmurun camdan süzülüşünü izliyor."

    mono "Adımım kendiliğinden yavaşlıyor. Omuzlarının duruşunu yedi yıl geçse de tanırım."

    jump s03_eylul_reunion


## ============================================================================
## SAHNE 03 — EYLÜL (İLK BÜYÜK DUYGUSAL KARŞILAŞMA + HAREKETLİ FLASHBACK)
## ============================================================================
label s03_eylul_reunion:
    $ ms_set_scene_meta("s03_eylul_reunion", "00:17 / ANA SALON", "Eylül")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with mist_fade
    show fx_midnight_rain
    show fx_moonlight_beams
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_enter_left("deniz")
    show eylul neutral at ms_enter_right("eylul")

    narrator "Eylül, yüksek gotik pencerenin önünde ellerini trençkotunun cebine sokmuş duruyor. Ayak sesimi duyunca başını yavaşça çeviriyor."
    show eylul hurt at ms_react_shock("right")
    narrator "Çok kısa bir an nefesi kesilir gibi oluyor — sonra hemen eski sakin duruşuna çekiliyor; sanki gerçekten burada olup olmadığımı tartıyor."
    show eylul neutral at ms_right("eylul")

    eylul "Deniz."
    show deniz soft at ms_left("deniz") with dissolve
    deniz "Eylül."

    narrator "Pencereden düşen gümüş ay ışığında yüzü yedi yıl öncesinden biraz daha durgun görünüyor. Saçının şakağına düşen tutamını alışkanlıkla kulağının arkasına itiyor."

    ## KISA GEÇMİŞ FLASHBACK'İ — HAREKETLİ TREN PENCERESİNDEN GERİDE KALAN PERON 1
    camera at ms_cam3d_reset
    scene bg platform_1 at ms_flashback_depart_bg with flashback_in
    show fx_midnight_rain
    show fx_flashback_window
    show fx_flashback_frame
    camera at ms_cam3d_train_sway
    narrator "{font=fonts/LabelMono.ttf}{size=20}{color=#F4D08A}ANILAR · YEDİ YIL ÖNCE · 00:16{/color}{/size}{/font}\nIslak peron pencerenin dışından geriye doğru kayıp uzaklaşıyordu. Elimde iki yerine tek bir bilet, gözüm güney geçidinin karanlık kemerinde. Tren düdüğü çaldığında kimse gelmemişti — ya da ben öyle sanmıştım."

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with flashback_in
    show fx_midnight_rain
    show fx_moonlight_beams
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show deniz soft at ms_left("deniz") with dissolve
    show eylul neutral at ms_right("eylul") with dissolve

    narrator "İki ismin arasına yedi yılın sessizliği düşüyor. Ne sarılacak kadar yakınız ne de yabancı gibi selamlaşıp geçecek kadar uzak."

    eylul "Ne zaman döndün?"
    deniz "Bu akşam. Eşyaları bırakıp dışarı çıktım."
    eylul "Şemsiye almayı hâlâ unutuyorsun. Paltonun omzu tamamen ıslanmış."
    deniz "Yağmur çıkarken bu kadar hızlı değildi."
    eylul "Ve ilk uğradığın yer gece yarısı eski istasyon oldu. Yedi yıl sonra yağmuru konuşmak için dönmedin herhalde."

    mono "Sesi ne öfkeli ne sıcak. Düz bir çizgi gibi. Tam da bir şeyleri yeniden açmaktan korkan birinin tuttuğu mesafe."

    menu:
        "Eylül'e nasıl yaklaşacaksın? (Bu seçim Eylül ile ilişkini ve sonraki konuşmaları etkiler.)"

        "“Seni görmek istedim.”":
            $ ms_apply_choice("c03_wanted_to_see", rel_deltas={"eylul": 10})
            show eylul warm at ms_react_sigh("right")
            narrator "Eylül bakışını pencereye çeviriyor. Çenesindeki gerginlik çok az, neredeyse fark edilmeyecek kadar çözülüyor."
            show eylul warm at ms_right("eylul")
            eylul "Bunu söylemek için biraz geç kalmadın mı?"
            deniz "Kaldım. İnkar etmiyorum."
            eylul "...En azından bahane uydurmadın. Bu da bir şey."

        "“Bir şey öğrenmem gerekiyor.”":
            $ ms_apply_choice("c03_need_answers", rel_deltas={"eylul": -2, "arda": 3})
            show deniz tense at ms_left("deniz") with dissolve
            show eylul hurt at ms_right("eylul") with dissolve
            eylul "Yedi yıl sonra hâlâ kafanda çözülmemiş bir hesap mı var?"
            deniz "Hesap değil. Sadece o geceye dair taşlar yerine oturmuyor."
            eylul "Taşlar çoktan yerine oturdu, Deniz. Sen trene bindin, ben kaldım. Bütün hikâye bu sanıyordum."

        "“Buraya gelmemeliydim.”":
            $ ms_apply_choice("c03_shouldnt_come", rel_deltas={"eylul": -8})
            show deniz tense at ms_left("deniz") with dissolve
            show eylul hurt at ms_react_shiver("right")
            eylul "Bence de. İkimiz için de daha kolay olurdu."
            show eylul hurt at ms_right("eylul")
            narrator "Sözleri keskin ama gözleri hemen kaçmıyor. Sanki gitmemi istiyor ama gerçekten gidersem yine aynı şey olacakmış gibi duruyor."
            deniz "Eski alışkanlık işte. Konuşmadan önce kapıyı aramak."

    eylul "Peki sen bu saatte burada ne yapıyorsun diye sormayacak mısın?"
    deniz "Soracaktım. Ama cevabı duymaya hazır mıyım bilmedim."

    if rel_eylul >= 55:
        show eylul warm at ms_right("eylul") with dissolve
        eylul "Bazen yağmur yağınca buradan geçiyorum. Eskisi kadar kalabalık değil. Ve hâlâ kahveyi şekersiz içiyorsun, değil mi? Ceketinin cebindeki karton bardak kokusundan belli."
    else:
        show eylul hurt at ms_right("eylul") with dissolve
        eylul "Sadece eve dönmeden önce yağmurun dinmesini bekliyordum. Büyük bir anlamı yok."

    ## KOŞULLU İPUCU SEÇENEĞİ (Yalnızca Sahne 02'de Eski Bilet incelendiyse açılır!)
    if ms_knows("fact_ticket_platform_2"):
        menu:
            "Cebindeki eski bileti az önce inceledin. Üzerinde “Peron 2” yazıyor."

            "Eski bileti çıkarıp göster: “O geceki bilet hâlâ cebimde. Üstünde Peron 2 yazıyor.”":
                $ ms_apply_choice("c03_show_ticket", rel_deltas={"eylul": 8}, add_flags=["flag_showed_ticket_eylul"])
                show eylul hurt at ms_react_shock("right")
                narrator "Eylül'ün bakışı elimdeki solmuş karton parçasına kilitleniyor. İlk kez o kontrollü sakinliği gerçekten sarsılıyor."
                show eylul neutral at ms_right("eylul")
                eylul "Bunu... yedi yıldır sakladın mı?"
                show deniz soft at ms_left("deniz") with dissolve
                deniz "Atamadım. Ama üstünde Peron 2 yazdığını daha bu gece fark ettim. Ben Peron 1'de beklemiştim."
                eylul "Peron 2... Deniz, ben birazdan eski bekleme salonuna geçeceğim. İstersen konuşabiliriz. Ama acele etme."

            "Bileti cebinde bırak; şimdilik açma.":
                $ ms_apply_choice("c03_hide_ticket", add_flags=["flag_kept_ticket_hidden"])
                mono "Henüz değil. Önce bu istasyonda neyin ters gittiğini biraz daha anlamam lazım."

    narrator "Tam o anda danışma bankosunun arkasından yükselen iki ses, salonun sessizliğini bölüyor. Biri Kemal'in ölçülü sesi, diğeri daha genç ve sabırsız bir ses."

    eylul "Ben şu taraftaki eski banklara geçiyorum. İşin biterse... oradayım."

    $ ms_play_sfx("footsteps")
    hide eylul with dissolve
    narrator "Eylül yağmurun vurduğu doğu pencerelerine doğru uzaklaşırken, danışma bankosunun önündeki tartışma daha net duyuluyor."

    jump s04_missing_record


## ============================================================================
## SAHNE 04 — EKSİK KAYIT (ÜÇ ANA ROTAYA BÜYÜK DALLANMA)
## ============================================================================
label s04_missing_record:
    $ ms_set_scene_meta("s04_missing_record", "00:17 / DANIŞMA BANKOSU", "Eksik Kayıt")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with slow_dissolve
    show fx_midnight_rain
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_enter_right("arda")

    narrator "Danışma bankosunun önünde yirmili yaşlarının ortasında, boynunda eski tip personel kartı asılı bir genç elindeki kâğıt dökümü Kemal'e uzatıyor."

    arda "Kemal abi, eski dijital arşivi onarırken çıktı. Yedi yıl önceki geceye ait sefer kaydıyla sabah bakım raporunun saatleri birbirini tutmuyor."

    hide arda with dissolve
    show kemal neutral at ms_right("kemal") with dissolve
    kemal "Eski sistem, Arda. Elektrik dalgalanmasında saat kayması olur. Kaç kere söyledim, kapanmış defterleri kurcalama."

    hide kemal with dissolve
    show arda excited at ms_react_lean("right")
    arda "Elektrik dalgalanması kâğıt rapordaki imzanın üstündeki saati değiştirmez ama. Biri sonradan düzeltmiş gibi duruyor."
    show arda excited at ms_right("arda")

    hide arda with dissolve
    show kemal guilty at ms_right("kemal") with dissolve
    narrator "Kemal beni fark edince bir an susuyor. Bakışı sertleşmiyor ama omuzları hafifçe geriliyor."
    kemal "Misafirimiz var, Arda. Bu konuyu yarın gündüz konuşuruz."

    hide kemal with dissolve
    show arda neutral at ms_right("arda") with dissolve
    arda "Kusura bakmayın, böldüm galiba. Ben Arda, gece teknik bakım. Siz de son treni mi bekliyorsunuz?"

    if ms_knows("fact_no_official_0017"):
        $ ms_apply_choice("c04_auto_timetable_arda", rel_deltas={"arda": 5})
        deniz "Çizelgede son tren 23:55 yazıyor. Ama demin dışarıdan tren sesi geldi."
        show arda excited at ms_react_nod("right")
        arda "Bakın, tam da bundan bahsediyorum. Çizelge boş, saat 00:17'de takılı, kayıtlar birbirini tutmuyor — sonra ben abartıyormuşum."
        show arda excited at ms_right("arda")
    else:
        deniz "Az önce yedi yıl önceki geceden bahsediyordunuz. Hangi kayıt tutmuyor?"
        arda "Sefer saatleriyle bakım raporu arasında garip bir boşluk var. Özellikle gece 00:17 civarı."

    if ms_knows("fact_clock_stopped"):
        $ ms_apply_choice("c04_auto_clock_arda", rel_deltas={"arda": 3})
        deniz "Kapının üstündeki saat de 00:17'de takılı. İçeriden tıkırtı geliyor ama ilerlemiyor."

    hide arda with dissolve
    show kemal neutral at ms_right("kemal") with dissolve
    kemal "Arşiv odasını kilitlemem lazım. Arda, sen de kontrol odasına dön, panoları boş bırakma."

    $ ms_play_sfx("footsteps")
    hide kemal with dissolve
    show arda excited at ms_right("arda") with dissolve
    narrator "Kemal anahtarlığını alıp karanlık koridorun solundaki arşiv odasına doğru yöneliyor. Arda ise elindeki çıktıyı sallayıp üst kata çıkan merdivene bakıyor."

    arda "Kontrol odasında ilginç bir şey buldum. Gerçekten merak ediyorsanız yukarı gelin; Kemal abi inmeden bakmış oluruz."

    hide arda with dissolve

    mono "Üç ayrı yön, üç ayrı kapı. Doğu pencerelerinin orada Eylül bekliyor. Sol koridorda Kemal eski defterleri kapatmaya gidiyor. Yukarıda Arda teknik kayıtları açıyor."

    mono "Bu gece her yere aynı anda yetişemem. Seçtiğim yol, diğer ikisini şimdilik geride bırakmak demek."

    menu:
        "Bu gece gerçeğin peşinden hangi yoldan gideceksin? (Büyük Rota Seçimi — Bölümün akışını değiştirir.)"

        "Eski Bekleme Salonu'na, Eylül'ün yanına git. {size=-6}{color=#A6CBE0}(Peron 2 — Duygusal Yüzleşme){/color}{/size}":
            $ ms_apply_choice("c04_route_eylul", rel_deltas={"eylul": 5}, set_route="eylul")
            mono "Kayıtlar ve saatler bekleyebilir. Yedi yıldır konuşmadığım insan şurada otururken başka kapıya yürüyemem."
            jump s05a_old_waiting_hall

        "Kemal'i Arşiv Odası'na kadar takip et. {size=-6}{color=#F4D08A}(Peron 1 — Belgeler ve Saklanan Gerçek){/color}{/size}":
            $ ms_apply_choice("c04_route_kemal", rel_deltas={"kemal": 2}, set_route="kemal")
            mono "Kemal bir şeyi saklıyor. Yedi yıl önceki gecenin defteri kapanmadan ne olduğunu anlamalıyım."
            jump s05b_archive_room

        "Arda ile birlikte Kontrol Odası'na çık. {size=-6}{color=#9BD3DA}(Peron 3 — Teknik Kanıtlar ve Kayıtsız Sefer){/color}{/size}":
            $ ms_apply_choice("c04_route_arda", rel_deltas={"arda": 8}, set_route="arda")
            mono "İnsanların hafızası yanılabilir. Ama sistem kayıtları neden yalan söylesin? Yukarı çıkıp kendi gözümle göreceğim."
            jump s05c_control_room
