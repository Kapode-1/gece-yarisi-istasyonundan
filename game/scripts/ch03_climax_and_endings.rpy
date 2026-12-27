## ============================================================================
## BÖLÜM 03 — ORTAK DORUK (00:18 İLK TAM VURUŞ), KARAR EŞİĞİ (SAHNE 08)
## VE ÜÇ TAMAMEN ÖZGÜN SEZON 1 FİNALİ (FİNAL 07, FİNAL 08, FİNAL 09)
## ============================================================================

## ============================================================================
## SAHNE 06 — 00:18 / İLK TAM VURUŞ (CANLI SAAT SERBEST KALIŞ ANİMASYONU)
## ============================================================================
label c3_s06_zero_eighteen:
    $ ms_set_scene_meta("c3_s06_zero_eighteen", "00:18 / İLK TAM VURUŞ", "00:18 — İlk Tam Vuruş")
    $ ms_play_sfx("brass_chime")

    ## CANLI ATL KOD ANİMASYONU: 00:17 titrer -> 00:18'e kurtulur -> 00:19'a yürür!
    call screen clock_release_modal()

    $ ms_play_sfx("clock_tick")

    if ch03_route == "tower":
        scene bg c3_clock_tower with flash_amber
        show fx amber_aura
        show fx golden_motes
        show nevin at ms_right("nevin") with dissolve
        show deniz at ms_left("deniz") with dissolve
        narrator "Saat kulesinin bütün pirinç dişlileri on yedi yıl sonra ilk kez tek bir akıcı nefesle dönüyor. Dev yelkovan cam kadranın üstünde 00:18 çizgisine temiz, tok bir sesle oturuyor."
        nevin "Geçti... Babamın saati sonunda 00:18'e geçti."
        deniz "Şimdi aşağı inelim. Eylül bizi bekliyor — ve rayların ucundaki deniz feneri ilk kez buradan görünüyor."
        $ ms_play_sfx("footsteps")
        jump c3_s07a_future_pier

    elif ch03_route == "signal":
        scene bg c3_signal_box with flash_amber
        show fx amber_aura
        show fx golden_motes
        show rasim at ms_right("rasim") with dissolve
        show kemal at ms_left("kemal") with dissolve
        narrator "Eski makas kulübesinin duvarındaki küçük istasyon saati aynı saniyede tık sesiyle 00:18'e atlıyor. Dışarıdaki yağmur tamamen kesiliyor."
        kemal "Rasim abi... Duydun mu? Kule saati on yedi yıl sonra ilk kez 00:18 vurdu."
        rasim "Duydum, Kemal. Hadi fenerleri alın — 1966'dan kalan son makasın nereye çıktığını artık gözünüzle görün."
        $ ms_play_sfx("footsteps")
        jump c3_s07b_founding_echo

    else:
        scene bg c2_carriage_interior with flash_cyan
        show fx train_headlights
        show fx golden_motes
        show eylul at ms_right("eylul") with dissolve
        show deniz at ms_left("deniz") with dissolve
        narrator "Vagonun koridorundaki analog saat 00:17'den kurtulup 00:18'e geçiyor. Camın ötesindeki koyu sis yerini gümüş ay ışığına ve deniz fenerine bırakıyor."
        eylul "Saat 00:18 oldu, Deniz. Ve tren yavaşlıyor..."
        deniz "Geldik. Peron 3'ün ötesine sonunda ulaştık."
        $ ms_play_sfx("footsteps")
        jump c3_s07c_coastal_terminus


## ============================================================================
## SAHNE 08 — RAYLARIN ÖTESİ (SEZON 1 FİNAL KARAR EŞİĞİ)
## ============================================================================
label c3_s08_beyond_the_rails:
    $ ms_set_scene_meta("c3_s08_beyond_the_rails", "00:18 / KIYI FENERİ İSKELESİ", "Rayların Ötesi")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("dawn_piano")

    scene bg c3_coastal_pier with slow_dissolve
    show fx dawn_glow
    show fx wind_gusts
    show fx golden_motes

    narrator "Doğu ufkunda ince, soluk altın-pembe bir şafak çizgisi beliriyor. Deniz sakin; fenerin sıcak ışığı gün ağarırken yavaşça yumuşuyor."
    narrator "Rayların bittiği taş iskelede altı kişi yan yana duruyor: Eylül, Kemal, Arda, Nevin, Rasim Usta ve ben."

    show deniz at ms_left("deniz") with dissolve
    show rasim at ms_right("rasim") with dissolve

    narrator "Rasim Usta yün kazağının cebinden altmış yıldır sakladığı ağır, sekizgen bir pirinç jeton çıkarıp avucuma bırakıyor."

    rasim "1966 açılış gecesinden kalma son hatıra jetonu, Deniz. Üstünde '00:17 — Peron 3' yazar."
    rasim "Ama benim için artık anlamı şu: raylar biter, yol bitmez. Bu emanet artık senin cebinde dursun."

    $ ms_add_clue("clue_c3_brass_token", notify=True)
    $ ms_add_fact("fact_c3_rasim_blessing")
    $ ms_add_memory("mem_c3_brass_token")

    deniz "Teşekkür ederim, Rasim Usta. Bunu ömrüm boyu saklayacağım."

    hide rasim with dissolve
    show eylul at ms_right("eylul") with dissolve

    eylul "Saat neredeyse 00:19'u geçip gerçek sabaha dönüyor, Deniz."
    eylul "Üç gecedir bu istasyonun içindeydik. Şimdi her şey yerini buldu — peki biz bu şafakta hangi adımı atacağız?"

    mono "Yedi yıl önce tek başıma bindiğim o trenden beri ilk kez göğsümde hiçbir düğüm yok."
    mono "İstasyon geçmişi silmedi. Ama bize bugünü ve yarını özgürce seçme şansı verdi."

    menu:
        "Şafak sökerken Sezon 1'in son adımını seç: (Bölüm 03 Final Kararı)"

        "Eylül'ün elini tut ve gün doğumu garına yürü; birlikte iki gerçek sabah bileti al." if ch03_route == "train" or (ch03_route == "tower" and rel_eylul >= 60) or (rel_eylul >= 65 and (ch01_ending == "eylul_yolu" or ms_has_flag("flag_c3_choose_future"))):
            $ ms_apply_choice("c3_08_choose_morning_train", add_flags=["c3_ending_morning_train"], set_ch03_ending="c3_sabah_treni")
            jump c3_s09_ending_morning_train

        "Nevin, Kemal ve Arda ile istasyona dön; 60 yıllık saatin ve defterin yeni dönemine tanık ol." if ch03_route in ("tower", "signal") or (ms_knows("fact_c3_founding_1966") and (rel_kemal >= 58 or rel_nevin >= 58)):
            $ ms_apply_choice("c3_08_choose_legacy", add_flags=["c3_ending_legacy"], set_ch03_ending="c3_saat_ustasinin_mirasi")
            jump c3_s09_ending_clockmaker_legacy

        "Herkesle birlikte Kıyı Feneri İskelesi'nde kal; Peron 3 treninin son vedasını ve açık ufku izle." if ch03_route == "train" or (ch03_route == "signal" and rel_arda >= 58) or (ch03_route == "tower" and ms_knows("fact_c3_coastal_spur") and ms_knows("fact_c3_two_tickets_arc")):
            $ ms_apply_choice("c3_08_choose_horizon", add_flags=["c3_ending_horizon"], set_ch03_ending="c3_acik_ufuk")
            jump c3_s09_ending_open_horizon

        "Şafağı birlikte karşıla; geçmişi bu iskelede huzurla bırakıp yeni sabaha yürü." if True:
            $ ms_apply_choice("c3_08_choose_morning_fallback", add_flags=["c3_ending_morning_train"], set_ch03_ending="c3_sabah_treni")
            jump c3_s09_ending_morning_train


## ============================================================================
## SAHNE 09A — SEZON 1 FİNAL 01 (FİNAL 07): SABAH TRENİ
## ============================================================================
label c3_s09_ending_morning_train:
    $ ms_set_scene_meta("c3_s09_ending_morning_train", "SEZON 1 · FİNAL 07 · 00:19", "Sabah Treni")
    $ ms_record_ch03_ending("c3_sabah_treni")
    $ ms_add_memory("mem_c3_ending_morning_train")
    $ ms_play_ambient("morning_harbor")
    $ ms_play_music("dawn_piano")
    $ ms_play_sfx("clock_tick")

    ## CANLI SAAT ARA SAHNESİ: 00:18 -> 00:19 ve arka plan altın şafağa dönüşür
    call screen clock_transition_cutscene(
        "00:18 → 00:19 · ŞAFAK GARI",
        "Pirinç yelkovan engelsizce 00:19'u aşıyor — yüksek taş kemerlerden ilk kez sıcak sabah güneşi içeri doluyor.",
        start_deg=108.0,
        end_deg=114.0,
        dial_img="images/props/prop_clock_dial_0019.png"
    )

    scene bg c3_dawn_station with slow_dissolve
    show fx dawn_glow
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Güneşin ilk sıcak altın-pembe ışıkları eski taş garın kemerlerinden içeri doluyor. Gece yarısının soğuk gölgeleri yerini berrak bir sabaha bırakmış."
    narrator "Kapının üstündeki büyük pirinç saate baktığımda yelkovan sakin, düzenli tıkırtılarla 00:19'u çoktan geride bırakmış; artık şehrin gerçek saatini gösteriyor."

    $ ms_play_sfx("clock_tick")

    eylul "Saat gerçekten çalışıyor, Deniz. İlk kez baktığımda içim daralmıyor."
    deniz "Çünkü artık beklediğimiz bir şey kalmadı."

    narrator "Gişenin arkasında Kemal son nöbetini gülümseyerek tamamlıyor; yanında Arda yeni sefer çizelgesini panoya asıyor."

    hide eylul with dissolve
    show kemal at ms_right("kemal") with dissolve

    kemal "Sabah 07:15 sahil trenine iki bilet mi, Deniz?"
    deniz "İki bilet, Kemal Bey. Bu kez varış yeri belli olsun — ve Peron 1'den."
    kemal "Biletleriniz hazır. Güney geçidi de ardına kadar açık, merak etmeyin."

    hide kemal with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Kemal camın altından iki taze, normal sabah bileti uzatıyor. Eylül birini alıp ceketinin cebine koyuyor — yedi yıl önceki solmuş biletin tam aksine, kırışıksız ve yeni."

    if rel_eylul >= 65:
        eylul "Kahveleri ben alırım, simitleri sen. Bu kez kimse kimseyi peronda beklemiyor."
        deniz "Anlaştık. Yedi yıl geç kaldık ama zamanımız bol."
    else:
        eylul "Bu şehirde ya da gideceğimiz yerde... artık aynı hikâyeyi iki ayrı uçtan hatırlamayacağız."
        deniz "Bu bile her şeye değerdi, Eylül."

    narrator "Güneş ışığı taş zemini altın bir nehre çevirirken ikimiz de omuz omuza Peron 1'e doğru yürüyoruz."

    mono "Zaman bazen söylenmeyen bir cümlede durur. Ama doğru cümle söylendiğinde, hiçbir saat sonsuza kadar 00:17'de kalmaz."

    call screen ch03_end_card("c3_sabah_treni")
    return


## ============================================================================
## SAHNE 09B — SEZON 1 FİNAL 02 (FİNAL 08): SAAT USTASININ MİRASI
## ============================================================================
label c3_s09_ending_clockmaker_legacy:
    $ ms_set_scene_meta("c3_s09_ending_clockmaker_legacy", "SEZON 1 · FİNAL 08 · 00:19", "Saat Ustasının Mirası")
    $ ms_record_ch03_ending("c3_saat_ustasinin_mirasi")
    $ ms_add_memory("mem_c3_ending_legacy")
    $ ms_play_ambient("morning_harbor")
    $ ms_play_music("dawn_piano")

    scene bg c3_dawn_station with slow_dissolve
    show fx dawn_glow
    show fx golden_motes
    show nevin at ms_left("nevin") with dissolve
    show kemal at ms_right("kemal") with dissolve

    narrator "Şafak ışığı yüksek gotik pencerelerden süzülüp ana holün bütün taş sütunlarını altın rengine boyuyor."
    narrator "Kapı üstündeki büyük pirinç saat düzenli, tok ve sağlıklı bir ritimle işliyor — 00:19 çoktan aşılmış, gerçek sabah saatine kavuşmuş."

    nevin "Babamın 1966'da kurduğu mekanizma bir altmış yıl daha çalışır. Tek eksiği eğik bir dişle değil, huzurla dönmekmiş."
    kemal "Bunca yıl bu garın bütün sessizliğini tek başıma sırtladım sanıyordum, Nevin Hanım. Meğer asıl yükü sakladığım gerçekler yapıyormuş."

    narrator "Kemal, kalın siyah gar kayıt defterini — hem 17 yıl önceki karbon kopya hem de 7 yıl önceki dürüst düzeltme sayfası yerinde duran o defteri — Arda'nın önüne bırakıyor."

    hide nevin with dissolve
    show arda at ms_left("arda") with dissolve

    kemal "Anahtarlar da defter de artık senin, Arda. Bir gün bir geçit bozulursa, ilanını kendi elinle as."
    arda "Söz, Kemal abi. Ama arada bir gelip çay içmezsen bu garın tadı çıkmaz."
    kemal "Emekli adamın işi ne? Rasim abiyle rıhtımda bol bol otururuz."

    hide arda with dissolve
    show deniz at ms_left("deniz") with dissolve
    hide kemal with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "Nevin saatçi çantasını kapatıp rıhtım atölyesine doğru gülümseyerek yürürken, Eylül yanıma gelip gün doğumunda parlayan büyük saate bakıyor."

    eylul "Üç kuşak boyunca yarım kalan bütün defterler bugün kapandı, Deniz."
    deniz "Ve ilk kez bu istasyondan geriye bakmadan çıkabiliyoruz."

    mono "Altmış yıllık saat kulesi sabah güneşinde parlıyor. Bazı yaralar iz bırakır — ama artık hiçbir sayfa eksik değil."

    call screen ch03_end_card("c3_saat_ustasinin_mirasi")
    return


## ============================================================================
## SAHNE 09C — SEZON 1 FİNAL 03 (FİNAL 09): AÇIK UFUK
## ============================================================================
label c3_s09_ending_open_horizon:
    $ ms_set_scene_meta("c3_s09_ending_open_horizon", "SEZON 1 · FİNAL 09 · PERON 03", "Açık Ufuk")
    $ ms_record_ch03_ending("c3_acik_ufuk")
    $ ms_add_memory("mem_c3_ending_open_horizon")
    $ ms_play_ambient("sea_waves")
    $ ms_play_music("dawn_piano")

    scene bg c3_coastal_pier with slow_dissolve
    show fx dawn_glow
    show fx golden_motes
    show deniz at ms_left("deniz") with dissolve
    show rasim at ms_right("rasim") with dissolve

    narrator "Kıyı Feneri İskelesi'nde gün tamamen ağarırken, karşı burundaki deniz fenerinin sarı lambası sabah ışığına karışıp sönüyor."
    narrator "Rayların hemen üstünde duran Peron 3 vagonunun farları son kez sıcakça yanıp sönüyor — altmış yıllık sessiz sefer artık huzurla dinleniyor."

    rasim "Görüyor musun, evlat? Ne bir patlama oldu ne bir mucize. Sadece işi biten eski bir tren farlarını kapattı."
    deniz "Bir daha 00:17'de kalkmayacak mı?"
    rasim "Bu şehirde biri yine söyleyecek sözünü yarım bırakıp kapıda kalmadıkça... hayır. Artık rahat uyuyabilir."

    hide rasim with dissolve
    show arda at ms_right("arda") with dissolve

    arda "Bütün bu olanları teknik rapora nasıl yazacağımı hâlâ bilmiyorum, Deniz."
    deniz "Yazma, Arda. Sadece 'sistem normal çalışıyor' de yeter."
    arda "Bak bu hayatımda duyduğum en iyi mühendislik tavsiyesi."

    hide arda with dissolve
    show eylul at ms_right("eylul") with dissolve

    narrator "İskelenin ucunda Kemal, Nevin ve Rasim Usta alçak sesle eski günlerden konuşup hafifçe gülümserken, Eylül rüzgârda dağılan saçlarını kulağının arkasına atıp açık denize bakıyor."

    eylul "İstasyonun tabelasında yıllarca 'Gitmediğin Yer' yazıyordu. Meğer burası sadece henüz başlamadığımız hayatmış."
    deniz "Cebimde 1966 jetonu, önümde açık deniz, yanımda sen. Başlamak için fena bir yer değil."

    narrator "Altı insan, rayların bittiği taşın üstünde sabah güneşinin denize vurmasını izliyor. Uzakta şehrin ilk gerçek sabah treninin sıcak, tanıdık düdüğü duyuluyor."

    $ ms_play_sfx("distant_train")

    mono "Bazı trenler bir yere gitmez, bir ihtimale gider. Ama en güzel yolculuk, trenden inip kendi ufkuna yürüdüğün sabah başlar."

    call screen ch03_end_card("c3_acik_ufuk")
    return
