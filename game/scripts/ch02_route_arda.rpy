## ============================================================================
## BÖLÜM 02 — ROTA C: ARDA (PERON 3 EKSENİ)
## Özgün Sahne 1: c2_s05c_relay_vault (Güney Geçidi Röle Odası + Tambur Inspect)
## Özgün Sahne 2: c2_s07c_carriage_interior (Peron 3 — Boş Vagonun Masası)
## ============================================================================

label c2_s05c_relay_vault:
    $ ms_set_scene_meta("c2_s05c_relay_vault", "21:25 / GÜNEY GEÇİDİ RÖLE ODASI", "Röle Odası")
    $ ms_play_sfx("door_open")
    $ ms_play_music(None)

    scene bg c2_relay_vault with mist_fade
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

    narrator "Güney geçidinin hemen yanındaki ağır demir kapıdan dar taş basamaklarla aşağı iniyoruz."
    narrator "Rutubetli tonozların altında tek bir sarı bakım feneri sallanıyor; duvarlar soğuk taş ve eski bakır kablo kokuyor."

    narrator "Sol duvarda eski pirinç röle dolapları ve kocaman bakır bir anons tamburu var."
    narrator "Sağda ise Arda'nın dün geceden beri aşağı taşıdığı küçük camgöbeği osiloskop sessizce parlıyor."

    arda "Burası istasyonun kalp pili gibi bir yer. Kafasını çarpmamaya dikkat et."
    arda "Yirmi yıl önce otomasyona geçilince şebeke hattını kestiler; teoride burada tek bir volt elektrik bile olmaması lazım."
    deniz "Ama ekran çalışıyor."
    arda "Ekranı kendi akümden besliyorum — yoksa mühendislik diplomamı yırtmam gerekirdi."
    arda "Asıl tuhaf olan şu bakır tambur. Hiçbir yere bağlı değil ama her gece 00:17'de incecik bir mekanik titreşim veriyor."

    narrator "Arda tamburun yanındaki pirinç kilit koluna el fenerini tutuyor."
    narrator "Metalin üstünde tornavida değil, sert bir avuç içi darbesini andıran derin bir bükülme izi var."

    arda "Gel de ekrandaki döküme bak, Deniz."
    arda "Yedi yıl önceki gece sadece yankıymış; asıl ilk darbe on yedi yıl önce buraya kazınmış."

    ## ETKİLEŞİMLİ İNCELEME: Bakır Anons Tamburu & 00:15/00:17 Manuel Kilit Analizi
    hide deniz with dissolve
    hide arda with dissolve
    call screen inspect_scene_screen(
        "c2_s05c_relay_vault",
        "Bakır anons tamburunu ve osiloskop ekranını inceleyerek 17 yıl önceki ilk 00:17 sinyalinin kaynağını çözebilirsin."
    )

    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

    $ ms_add_fact("fact_c2_rifat_gear")
    $ ms_add_fact("fact_c2_manual_override")

    deniz "Saat 00:15'te kilit kolu içeriden elle durdurulmuş."
    deniz "Bu bir arıza değilmiş, Arda — birisi geçidi iki dakikalığına kendi eliyle tutmaya çalışmış."
    arda "Ve tamburun içine kazınmış o boğuk ses... 'Nevin! Bekle, zarf...'"
    arda "Bir babanın kızına yetişmek için mekanizmayı eliyle kilitlemesi... Bunun şeması hiçbir bakım kitabında yazmıyor, Deniz."

    if ms_knows("fact_c2_bakery_address"):
        deniz "Nevin bu şehirde, Arda."
        deniz "Sabah fırında gördüğümüz kartvizitte Rıfat Usta'nın eski saatçi dükkânının yeni işletmecisi 'N. A.' yazıyordu."
        arda "Vay be... Yani on yedi yıl önce deftere 'kayıp' diye yazdıkları kişi hâlâ üç sokak ötede saat tamir ediyor."
        $ ms_add_fact("fact_c2_nevin_alive")
    else:
        arda "Bekle, eski esnaf rehberinde 'Rıfat Usta Saat Atölyesi' diye bir kayıt görmüştüm."
        arda "Kızı hâlâ bu şehirde olabilir mi?"

    if ms_knows("fact_c2_chief_seal"):
        deniz "Eski gar şefi ertesi sabah sayfayı 'Gizli Tasnif' mührüyle yırtmış. Teknik ihmal çıkmasın diye koca bir hikâyeyi gömmüşler."
        arda "Kemal abiyi hep fazla sessiz sanırdım. Meğer bütün istasyon aynı suskunlukla büyümüş."

    mono "Yedi yıl önce Eylül'ün kapıda kalmasına yol açan o arıza, on yedi yıl önce söylenmemiş bir baba-kız vedasından kalma kırığın yankısıymış."

    menu:
        "Arda bakır tamburun kapağına dokunuyor; içeride ince bir titreşim başlıyor."

        "“Tamburun o kaydını sonuna kadar aç, Arda. 00:17'de Peron 3'e ne bağlanıyor görmek istiyorum.”":
            $ ms_apply_choice("c2_05c_push_signal", rel_deltas={"arda": 10}, add_flags=["flag_c2_arda_full_sync"])
            arda "İşte bu! Tampon bellekteki son üç saniyeyi çözüyorum."
            arda "Hazır ol, yukarıda garın çanı vurmak üzere."

        "“Mekanizmayı zorlama, Arda. Bu bir makine arızası değil, bir insanın vedasıymış.”":
            $ ms_apply_choice("c2_05c_gentle_stop", rel_deltas={"arda": -2, "eylul": 4}, add_flags=["flag_c2_arda_cautious"])
            arda "...Haklısın galiba."
            arda "İlk kez bir veriyi çözmek değil, sadece anlamak istiyorum."

    $ ms_play_sfx("brass_chime")
    narrator "Taş kemerlerin üstünden ağır, tok bir pirinç çan sesi mahzeni dolduruyor."
    narrator "Osiloskop çizgisi tek bir keskin tepe yapıp yatay bir gümüş çizgiye dönüyor."

    arda "Peron 3'teki vagonun ışıkları yandı."
    arda "Yukarı çıkalım, Deniz — o açılmamış beyaz zarfı bu gece görmeden bitiremeyiz."

    jump c2_s06_second_chime


## ============================================================================
## SAHNE 07C — İHTİMAL: PERON 3 (BOŞ VAGONUN MASASI & BEYAZ ZARF)
## ============================================================================
label c2_s07c_carriage_interior:
    $ ms_set_scene_meta("c2_s07c_carriage_interior", "00:17 / PERON 03 — VAGON İÇİ", "İhtimal: Boş Vagonun Masası")
    $ ms_play_sfx("door_open")
    $ ms_play_music("ambient_theme")

    scene bg c2_carriage_interior with mist_fade
    show fx train_headlights
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show arda at ms_right("arda") with dissolve

    narrator "Peron 3'teki trenin açık kapısından ilk kez içeri adım atıyoruz."
    narrator "Maun kaplı koridor sıcak kehribar apliklerle aydınlık; bordo kadife koltuklar bomboş ve tertemiz."

    narrator "Yüksek gotik pencerelerin camlarından ince yağmur damlaları süzülüyor."
    narrator "Dışarıda peronun gümüş sisi var — ama trenin içi garip biçimde sakin, sıcak ve güvenli."

    arda "İçeride zaman durmuş gibi değil de..."
    arda "Sanki birisi birazdan gelip oturacakmış gibi bekliyor."
    deniz "Koltukların üstünde tek bir toz zerresi bile yok."
    arda "Kayıtlarda olmayan bir seferin bu kadar özenli olması insanı daha çok düşündürüyor."

    narrator "Sağ taraftaki ahşap pencere masasının üstünde tek bir nesne duruyor: 17 mührü kırılmamış, kenarları tertemiz, soluk beyaz bir zarf."

    narrator "Zarfı masadan elime alıyorum. Ön yüzünde kurşun kalemle sakin bir el yazısı: “Nevin'e — 00:17.”"

    $ ms_add_clue("clue_c2_white_envelope", notify=True)
    $ ms_add_fact("fact_c2_envelope_owner")
    $ ms_add_fact("fact_c2_nevin_alive")
    $ ms_add_memory("mem_c2_carriage_envelope")

    arda "Bekle... Telefonumda gündüz baktığım belediye esnaf kaydı burada!"
    arda "'Nevin A. — Rıhtım Sokak No: 17, Eski Saat & Cilt Atölyesi.' O yolcu hiç kaybolmamış, Deniz! Hâlâ bu şehirde!"

    narrator "Tam o anda vagonun penceresindeki yağmur damlaları bir anlığına ışıldıyor."
    narrator "Camın dışında Peron 3'ün taşları yerine iki farklı gece görüntüsü yan yana beliriyor."

    narrator "Birinde rıhtımdaki küçük atölyede sarı lambanın altında çalışan Nevin'in penceresi."
    narrator "Diğerinde ise henüz hiç gitmediğim, ışıklarının rengi bile yabancı, serin bir sahil istasyonu."

    mono "İstasyon sadece yarım kalmış geçmişi tutmuyor."
    mono "Bir emanet sahibine dönmeye hazır olduğunda, henüz seçilmemiş yeni bir ihtimale yer açıyor."

    arda "Görüyor musun? Vagon bizi bir yere hapsetmiyor. Kapı hâlâ arkamızda açık."

    menu:
        "Elinde “Nevin'e — 00:17” yazılı beyaz zarfla vagonun ortasında duruyorsun."

        "“Bu zarfı önce gerçek dünyadaki sahibine götüreceğiz. Ama sonra bu vagonun nereye gittiğini bulacağız, Arda.”":
            $ ms_apply_choice("c2_07c_commit_mystery", rel_deltas={"arda": 10}, add_flags=["flag_c2_arda_partner"])
            arda "Anlaştık."
            arda "Bu kez konsolun arkasında tek başıma kalmayacağım demek."

        "“Emaneti aldık. Şimdi vagonun kapısı kapanmadan ana geçide dönelim.”":
            $ ms_apply_choice("c2_07c_step_back", rel_deltas={"arda": 3, "eylul": 4}, add_flags=["flag_c2_cautious_exit"])
            arda "Haklısın."
            arda "Önce yaşayan insanların yarım kalan hesabını kapatalım."

    $ ms_play_sfx("clock_tick")
    narrator "Vagonun tavan fenerleri yumuşakça titreşiyor."
    narrator "İkimiz de açık kapıdan ıslak perona, oradan üç peronun birleştiği ana geçide yürüyüyoruz."

    jump c2_s08_the_envelope
