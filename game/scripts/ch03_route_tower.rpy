## ============================================================================
## BÖLÜM 03 — ROTA A: SAAT KULESİ & KIYI FENERİNDE SABAH (NEVİN & EYLÜL)
## Özgün Sahne 1: c3_s05a_clock_tower (Saat Kulesi + Serbest Kalan 17. Diş Inspect)
## Özgün Sahne 2: c3_s07a_future_pier (İhtimal: Kıyı Fenerinde Sabah)
## ============================================================================

label c3_s05a_clock_tower:
    $ ms_set_scene_meta("c3_s05a_clock_tower", "00:08 / SAAT KULESİ", "Saat Kulesi")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg c3_clock_tower at ms_z_bg(-260, 1.09) with mist_fade
    show fx_tower_pendulum_stuck
    show fg clock_tower
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura
    show fx_clockwork_gears
    show deniz neutral at ms_enter_left("deniz")
    show nevin neutral at ms_enter_right("nevin")

    narrator "Saat kulesinin üst katında rüzgâr taş duvarların dışından uğulduyor."
    narrator "Dev cam kadranın arkasından şehrin ışıkları buğulu bir mavilikle içeri vuruyor; kocaman pirinç sarkaç hareketsiz ama gergin duruyor."

    narrator "Nevin küçük ahşap çantasını tezgâhın üstüne açıyor. İçinden pirinç kumpas, ince yağdanlık ve sapı parlamış eski bir eğe çıkıyor."

    nevin "Babamın eli bu aletlere alışıktı. Ben çocukken buraya çıktığımda çarkların gürültüsünden korkardım."
    if ms_has_flag("flag_c2_nevin_softened"):
        nevin "Dün gece atölyede 'babanız sizi hapsetmek için tutmadı' dediğin an, bu merdiveni çıkabileceğimi anladım."
    elif ms_has_flag("flag_c2_nevin_guarded"):
        nevin "Dün gece kapımda beni sıkıştırdığında kızmıştım ama... yine de bu kuleye birlikte çıkmamız gerekiyormuş."
    deniz "Şimdi korkuyor musunuz?"
    nevin "Hayır. Sadece... babamın neden bu kadar sessiz bir adam olduğunu ilk kez anlıyorum. Büyük makinelerin başında bağırmak işe yaramıyor."

    narrator "Kemal de merdivenden çıkıp elinde küçük bir fenerle mekanizmanın sol yanına geçiyor."

    hide deniz with dissolve
    show kemal neutral at ms_left("kemal") with dissolve

    kemal "Feneri şuraya tutayım mı, Nevin Hanım? On yedinci diş tam eşapman kolunun altında kalıyor."
    nevin "Tam oraya, Kemal Bey. Elin titremesin."
    kemal "On yedi yıl sonra ilk kez elim hiç titremiyor."

    hide kemal with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    nevin "Penseyi uzatır mısın, Deniz?"
    deniz "Bunu gerçekten on yedi yıl sonra mı düzeltiyoruz?"
    nevin "Hayır. On yedi yıl sonra ilk kez zorlamadan bırakıyoruz."

    ## YENİ MİNİ BULMACA (B3 ROTA A): Kule Çarkı & Eşapman Pimi Serbest Bırakma
    hide deniz with dissolve
    hide nevin with dissolve
    $ ms_gear_reset(9, 0)
    camera at ms_cam3d_reset
    call screen puzzle_gear_align(
        "Saat Kulesi — 17. Diş ve Eşapman Pimi",
        "Nevin eğik 17. dişi düzeltirken kule çarkını tam mercek hizasına getir ve eşapman pimini serbest 00:18 konumuna al.",
        17,
        2,
        ["Kilitli Konum (00:17 Takılı)", "Bakım Freni (Durdur)", "Eşapman Pimi — 00:18 Serbest"],
        "Çarkı takılı olan on yedinci dişe getir; ardından mekanizmayı 00:18'e serbest bırakacak eşapman konumunu seç.",
        "Aktif dişi #17 / 60 yap ve 'Eşapman Pimi — 00:18 Serbest' seçeneğini işaretleyip Mekanizmayı Hizala'ya bas."
    )
    hide fx_clockwork_gears
    hide fx_tower_pendulum_stuck
    show fx_clockwork_freed
    show fx_tower_gear_chain
    show fx_tower_pendulum_free
    show fx_tower_hand_0018
    camera at ms_cam3d_tower_release
    narrator "Nevin eğilmiş 17. pirinç dişi milim milim hizaya getiriyor. Metalden ince, temiz bir gıcırtı geliyor — ardından bütün kulede hafif bir rahatlama hissi."

    ## ETKİLEŞİMLİ İNCELEME: Onarılan 17. Diş & Serbest Dönen Pirinç Çark
    camera at ms_cam3d_reset
    call screen inspect_scene_screen(
        "c3_s05a_clock_tower",
        "Nevin'in onardığı 17. dişi ve kasanın içindeki 1966 kazımasını yakından inceleyebilirsin."
    )
    camera at ms_cam3d_tower_release

    show deniz soft at ms_left("deniz") with dissolve
    show nevin neutral at ms_right("nevin") with dissolve

    $ ms_add_fact("fact_c3_clock_freed")
    $ ms_add_fact("fact_c3_founding_1966")

    deniz "Kasanın iç duvarındaki kazımayı gördünüz mü? '1966 · 00:17 · R.U.'"
    show nevin neutral at ms_react_sigh("right")
    nevin "Babam bu saati ben daha doğmadan birkaç yıl önce, gencecik bir ustayken kurmuş."
    show nevin neutral at ms_right("nevin")
    nevin "Bunca yıl 00:17'yi yalnızca benim kaçtığım gece sandım. Meğer babamın ömrünün en güzel işiymiş."

    if ms_knows("fact_c3_coastal_spur"):
        deniz "1966 haritasına göre bu istasyonun üçüncü hattı denizin ucundaki Kıyı Feneri İskelesi'ne gidiyormuş."
        nevin "Kıyı Feneri... Babam pazar günleri beni oraya yürüyüşe götürürdü. Makasçı Rasim amca bize sıcak çay verirdi."

    narrator "Nevin eşapman pimini yerine oturtup bir adım geri çekiliyor. Dev sarkaç hafifçe sallanmaya başlıyor — bu kez takılmadan."

    menu:
        "Saat 00:17'yi vurmaya saniyeler kala mekanizma ilk kez serbestçe dönüyor."

        "“Babanızın yarım bıraktığı işi kendi ellerinizle tamamladınız, Nevin Hanım.”":
            $ ms_apply_choice("c3_05a_praise_nevin", rel_deltas={"nevin": 10, "kemal": 4})
            show nevin neutral at ms_react_nod("right")
            nevin "Birlikte tamamladık, Deniz. Tek başıma bu kapıdan bile giremezdim."
            show nevin neutral at ms_right("nevin")

        "“Şimdi aşağı inelim. Eylül ve Arda'yı bu anı yalnız izlerken bırakmayalım.”":
            $ ms_apply_choice("c3_05a_call_friends", rel_deltas={"eylul": 6, "nevin": 4})
            nevin "Haklısın. Bu gece kimse bir peronda tek başına beklemeyecek."

    $ ms_play_sfx("clock_tick")
    narrator "Saat kulesinin ağır çarkı tok, derin bir nefes alır gibi dönüyor. Kule çanı 00:17'den kurtulup ilk kez 00:18'e hazırlanıyor."

    jump c3_s06_zero_eighteen


## ============================================================================
## SAHNE 07A — İHTİMAL: KIYI FENERİNDE SABAH (EYLÜL, NEVİN & RASİM USTA)
## ============================================================================
label c3_s07a_future_pier:
    $ ms_set_scene_meta("c3_s07a_future_pier", "00:18 / KIYI FENERİ İSKELESİ", "İhtimal: Kıyı Fenerinde Sabah")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c3_coastal_pier at ms_z_bg(-260, 1.09) with flash_cyan
    show fx_lighthouse_beam
    show fx_cyan_mist
    show fg coastal_pier
    camera at ms_cam3d_pier_horizon

    narrator "00:18'in çanı göğü doldurduktan sonra üçüncü hattın ıslak taş yürüyüş yolundan şehrin ucuna kadar yürüyoruz."
    narrator "Sis yavaşça aralandığında önümüzde unutulmaz bir manzara açılıyor: iki paralel demir ray, eski taş iskelenin tam ucunda, sakin karanlık denizin kenarında son buluyor."
    narrator "Karşı burunda sıcak kehribar ışıklı bir deniz feneri yavaşça dönüp suyun üstüne altın çizgiler bırakıyor."

    show deniz soft at ms_left("deniz") with dissolve
    show rasim warm at ms_enter_right("rasim")

    narrator "İskelenin başındaki eski fener direğinin altında, koyu lacivert yün kazaklı, beyaz sakallı yaşlı bir adam elinde pirinç feneriyle bizi sakin bir gülümsemeyle karşılıyor."

    rasim "Saat kulesinin çanını ta buradan duydum. Demek 17. dişi sonunda serbest bıraktınız."
    deniz "Siz Rasim Usta olmalısınız."
    rasim "Ta kendisi, evlat. Altmış yıldır bu rayın bittiği yerde nöbet tutarım."

    hide deniz with dissolve
    show nevin neutral at ms_left("nevin") with dissolve

    nevin "Rasim amca..."
    show rasim warm at ms_react_nod("right")
    rasim "Nevin kızım! Babanın gözleri senden hiç eksilmemiş. O zarfı sonunda okudun mu?"
    show rasim warm at ms_right("rasim")
    nevin "Okudum, Rasim amca. On yedi yıl geç ama okudum."
    rasim "Geç diye bir şey yoktur, kızım. Yeter ki saat yeniden yürüsün."

    hide nevin with dissolve
    show eylul warm at ms_left("eylul") with dissolve
    hide rasim with dissolve
    show deniz soft at ms_right("deniz") with dissolve

    narrator "Rasim Usta fenerini indirip Nevin'le birkaç adım geride konuşurken, iskelenin ucundaki deniz sisi bir anlığına gümüş bir ışığa bürünüyor."
    narrator "Ama bu kez geçmişten bir sahne görünmüyor. Sisin içinde ilk kez {b}henüz yaşanmamış bir gelecek ihtimali{/b} beliriyor:"

    narrator "Yağmurlu ama aydınlık bir başka sonbahar sabahı. Küçük bir mutfak masasında iki fincan kahve, masanın kenarında açık bir defter. Ne her şey mükemmel ne de dertler bitmiş — ama ikimiz de kapıyı çarpıp gitmek yerine aynı masada oturup konuşuyoruz."

    eylul "Bu... yedi yıl öncesi değil."
    deniz "Değil. Bu henüz hiç yaşamadığımız bir gün."

    mono "Yedi yıl öncesini geri vermedi — ama ilk kez korkmadan bakabileceğimiz bir yarın gösterdi."

    eylul "Masal gibi değil. Yorgunuz, saçlarımız ıslak... ama oradayız."
    deniz "Bana masal lazım değil, Eylül. Gerçek bir sabah yeter."

    menu:
        "Sisin içindeki o sade gelecek ihtimali dağılırken Eylül'e ne söyleyeceksin?"

        "“Bu kez beklemek ya da kaçmak yok. Sabah olduğunda gerçek biletimizi birlikte alalım.”":
            $ ms_apply_choice("c3_07a_real_morning", rel_deltas={"eylul": 10, "rasim": 6})
            show eylul warm at ms_react_nod("left")
            eylul "Olur, Deniz. Bu kez hangi perondan kalkarsa kalksın, aynı vagonun içinde."
            show eylul warm at ms_left("eylul")

        "“Önce bu istasyonda kapanması gereken son defteri kapatalım; sonra dışarıdaki sabaha yürüyelim.”":
            $ ms_apply_choice("c3_07a_close_station_first", rel_deltas={"eylul": 5, "nevin": 6, "rasim": 10})
            eylul "Tamam. Herkesin hikâyesi yerini bulduğunda çıkmak daha güzel olacak."

    $ ms_play_sfx("footsteps")
    narrator "İskelenin gerisinden Kemal ve Arda'nın da fener ışıkları yaklaşıyor. Altı kişi ilk kez rayların bittiği yerde bir araya geliyor."

    jump c3_s08_beyond_the_rails
