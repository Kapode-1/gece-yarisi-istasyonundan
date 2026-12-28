## ============================================================================
## BÖLÜM 02 — ORTAK GİZEM EŞİĞİ (SAHNE 06), KARAR EŞİĞİ (SAHNE 08)
## VE ÜÇ TAMAMEN ÖZGÜN BÖLÜM 02 FİNALİ (SAHNE 09A, 09B, 09C)
## ============================================================================

## ============================================================================
## SAHNE 06 — İKİNCİ ÇAN (00:17 — ROTAYA GÖRE 3 DİNAMİK VARYASYON)
## ============================================================================
label c2_s06_second_chime:
    $ ms_set_scene_meta("c2_s06_second_chime", "00:17 / ANA HOL — İKİNCİ ÇAN", "İkinci Çan")
    $ ms_play_sfx("brass_chime")

    camera at ms_cam3d_reset
    scene bg waiting_hall at ms_z_bg(-260, 1.09) with mist_fade
    show fg waiting_hall
    camera at ms_cam3d_parallax_gentle
    show fx_moonlight_beams

    narrator "Gece tam 00:17'yi bulduğunda istasyonun yüksek taş kemerleri boyunca tek, derin bir pirinç çan sesi yankılanıyor."
    narrator "Ardından tavan hoparlörleri yumuşak bir cızırtıyla açılıyor."

    narrator "“Sahipsiz emanet için yolcuların perona geçmesi rica olunur.”"

    mono "Bu kez treni değil, bir emaneti çağırıyor."
    mono "İstasyon yedi yıl öncesini değil, on yedi yıl önce yarım bırakılmış o ilk geceyi açıyor."

    if ch02_route == "eylul":
        show deniz neutral at ms_left("deniz") with dissolve
        show nevin neutral at ms_right("nevin") with dissolve
        narrator "Ana hole adım attığımızda Peron 2'nin kemeri altından gümüş-camgöbeği bir sis ve rıhtım yağmurunun kokusu süzülüyor."
        narrator "Nevin on yedi yıl sonra ilk kez bu taşın üstünde duruyor."
        show nevin neutral at ms_react_shiver("right")
        nevin "Aynı ses... Babamın kurduğu çanın sesi bu."
        show nevin neutral at ms_right("nevin")
        nevin "Peron 2 tarafında ışık var."
        hide deniz with dissolve
        show eylul warm at ms_left("eylul") with dissolve
        eylul "İsterseniz kapıda kalabilirsiniz, Nevin Hanım. Zorunda değilsiniz."
        nevin "Hayır, kızım. On yedi yıl kaçtım, bir gece daha kaçmayacağım."
        nevin "Yürüyelim."
        $ ms_play_sfx("footsteps")
        jump c2_s07a_possibility_nevin

    elif ch02_route == "kemal":
        show deniz neutral at ms_left("deniz") with dissolve
        show kemal guilty at ms_right("kemal") with dissolve
        narrator "Arşivden ana hole çıktığımızda Peron 1'in kehribar fenerleri normalden iki kat parlak yanıyor."
        narrator "Kapı üstündeki saatin tıkırtısı bütün holün taşlarından yankılanıyor."
        kemal "Peron 1..."
        kemal "On yedi yıl önce Rıfat Usta'nın istifa ettiği sabah onunla son konuştuğumuz yer."
        deniz "Kutuda hâlâ göstermediğiniz bir şey var, Kemal Bey."
        kemal "Gel. Onu karanlık bir arşiv masasında değil, Peron 1'in ışığında vereceğim."
        $ ms_play_sfx("footsteps")
        jump c2_s07b_clockwork_room

    else:
        show deniz neutral at ms_left("deniz") with dissolve
        show arda shocked at ms_right("arda") with dissolve
        narrator "Röle odasından ana hole çıktığımızda başımızın üstündeki mekanik sefer tabelası sert bir takırtıyla dönüyor."
        narrator "Harfler yerine oturduğunda tek bir satır parlıyor: 00:17 — PERON 03 — AÇILMAMIŞ EMANET."
        show arda excited at ms_react_shock("right")
        arda "Bak, bu kez trenin sadece farları değil, vagonun iç ışıkları da yanık!"
        show arda excited at ms_right("arda")
        arda "Kapısı da açık!"
        deniz "On yedi yıl önceki beyaz zarf hâlâ o masanın üstünde olmalı."
        arda "Öyleyse yürüyelim, Deniz. Bu kez eşikte durmak yok, içeri bakacağız."
        $ ms_play_sfx("footsteps")
        jump c2_s07c_carriage_interior


## ============================================================================
## SAHNE 08 — AÇILMAMIŞ ZARF (BÖLÜM 02 FİNAL KARAR EŞİĞİ)
## ============================================================================
label c2_s08_the_envelope:
    $ ms_set_scene_meta("c2_s08_the_envelope", "00:17 / ÜÇ PERON KESİŞİMİ", "Açılmamış Zarf")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg last_train at ms_z_bg(-260, 1.09) with mist_fade
    show fg last_train
    camera at ms_cam3d_parallax_gentle
    show fx_train_headlights
    show fx_midnight_rain

    narrator "Üç peronun birleştiği ana geçide geri döndüğümüzde yağmur hafif bir çiselemeye dönmüş."
    narrator "Solda gişenin altın ışığı, ortada Peron 3'teki trenin farları, sağda Peron 2'nin gümüş sisi aynı zeminde buluşuyor."

    mono "Artık parçaların hepsi önümde. On yedi yıl önce kimse kaybolmamış — 00:17 kilidi, kızına tek bir veda zarfı yetiştirmeye çalışan bir babanın elinde yamulmuş."
    mono "On yedi yıldır bekleyen bu emanetle bu gece ne yapacağım hâlâ benim elimde."

    if ch02_route == "eylul":
        show eylul warm at ms_left("eylul") with dissolve
        show nevin neutral at ms_right("nevin") with dissolve
        nevin "Zarf elimde, Deniz. Ama mührünü kırmadan önce... bu istasyonda kapanması gereken tek şey benim hikâyem değil."
        eylul "Karar senin, Deniz."
        eylul "Nevin Hanım'ın yanında kalıp bu vedayı mı tamamlayalım, yoksa başka bir kapıyı mı açacaksın?"
    elif ch02_route == "kemal":
        show deniz neutral at ms_left("deniz") with dissolve
        show kemal neutral at ms_right("kemal") with dissolve
        kemal "Karbon kopya da, yedi yıl önceki gerçek rapor da, beyaz zarf da masada."
        kemal "İstersen bu gece defteri resmen düzeltip on yedi yıllık suskunluğu kıralım."
    else:
        show deniz neutral at ms_left("deniz") with dissolve
        show arda excited at ms_right("arda") with dissolve
        arda "Zarfı bulduk, Nevin'in yaşadığını da doğruladık."
        arda "Ama Peron 3'teki bilet makinesi az önce yeniden ısındı — bu kez tek bilet için değil gibi duruyor."

    narrator "Kapı üstündeki saatten derin, net bir tık sesi geliyor. Sanki on yedinci diş ilk kez küçük bir esneme yapıyor."

    menu:
        "Bu gece on yedi yıllık emanetle nasıl bir son seçeceksin? (Bölüm 02 Final Kararı)"

        "Nevin'in yanında kal; Rıfat Usta'nın beyaz zarfını bizzat açıp 17 yıllık vedayı tamamla." if ch02_route == "eylul":
            $ ms_apply_choice("c2_08_choose_letter", set_ch02_ending="c2_sahibine_ulasan_zarf")
            jump c2_s09_ending_letter

        "Zarfı alıp Eylül'le birlikte rıhtım atölyesine, Nevin'e bizzat teslim etmeye git." if ch02_route in ("kemal", "arda") and ms_knows("fact_c2_nevin_alive") and ms_knows("fact_c2_envelope_owner") and rel_eylul >= 58:
            $ ms_apply_choice("c2_08_choose_letter_cross", add_flags=["flag_c2_cross_ending"], set_ch02_ending="c2_sahibine_ulasan_zarf")
            jump c2_s09_ending_letter

        "Kemal ile arşive dön; yırtık sayfanın karbon kopyasını ve 7 yıl önceki gerçeği deftere geri işle." if ch02_route == "kemal":
            $ ms_apply_choice("c2_08_choose_clock", set_ch02_ending="c2_kirilan_suskunluk")
            jump c2_s09_ending_clock

        "Kemal'in arşivine in; eski şefin mührünü ve 17. diş gerçeğini resmî deftere birlikte işle." if ch02_route == "arda" and ms_knows("fact_c2_chief_seal") and ms_knows("fact_c2_rifat_gear"):
            $ ms_apply_choice("c2_08_choose_clock_cross", add_flags=["flag_c2_cross_ending"], set_ch02_ending="c2_kirilan_suskunluk")
            jump c2_s09_ending_clock

        "Arda ile Peron 3'teki aydınlanmış vagonun başına yürü; ikinci biletin sırrını aç." if ch02_route == "arda":
            $ ms_apply_choice("c2_08_choose_departure", set_ch02_ending="c2_ikinci_bilet")
            jump c2_s09_ending_departure

        "Peron 3'e in; emanetin açtığı ikinci boş biletin peşinden git." if ch02_route in ("eylul", "kemal") and (ch01_ending == "gitmedigin_yer" or ms_knows("fact_c2_manual_override")) and ms_knows("fact_c2_envelope_owner"):
            $ ms_apply_choice("c2_08_choose_departure_cross", add_flags=["flag_c2_cross_ending"], set_ch02_ending="c2_ikinci_bilet")
            jump c2_s09_ending_departure


## ============================================================================
## SAHNE 09A — BÖLÜM 02 FİNAL 01: SAHİBİNE ULAŞAN ZARF
## ============================================================================
label c2_s09_ending_letter:
    $ ms_set_scene_meta("c2_s09_ending_letter", "BÖLÜM 02 · FİNAL 01", "Sahibine Ulaşan Zarf")
    $ ms_record_ch02_ending("c2_sahibine_ulasan_zarf")
    $ ms_add_memory("mem_c2_ending_letter")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("warm_memory")

    camera at ms_cam3d_reset
    scene bg c2_clockmaker_shop at ms_z_bg(-260, 1.09) with mist_fade
    show fx_shop_pendulum_a
    show fx_shop_pendulum_b
    show fx_shop_lamp
    show fx_midnight_rain
    show fg clockmaker_shop
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura
    show fx_golden_motes
    show eylul warm at ms_left("eylul") with dissolve
    show nevin neutral at ms_right("nevin") with dissolve

    narrator "Rıhtımdaki saatçi atölyesinin sarı masa lambası yeniden yanıyor."
    narrator "Yağmur camda yumuşak bir uğultuya dönmüş; raflardaki onlarca küçük saat düzenli, sakin bir ritimle işliyor."

    if ms_has_flag("flag_c2_cross_ending"):
        narrator "Beyaz zarfı meşe tezgâhın üstüne bıraktığımda Nevin önce zarftaki el yazısına, sonra Eylül'le bana uzun uzun bakıyor."
        nevin "Bunu on yedi yıl sonra bana siz getirdiniz demek... Babamın yazısı."
    else:
        narrator "Nevin paltosunu çıkarıp tezgâhın başına oturuyor."
        narrator "Parmakları kırmızı 17 mührünü yavaşça, kırmamaya özen göstererek açıyor."

    narrator "Katlanmış kâğıt açıldığında sarı lambanın altında ince, özenli bir el yazısı beliriyor."
    narrator "Nevin sessizce okuyor — ve kâğıdı bize doğru çeviriyor."

    ## KODLA ÇİZİLMİŞ AÇILMIŞ VEDA MEKTUBU TAM EKRAN KARTI
    $ ms_play_sfx("page_turn")
    camera at ms_cam3d_reset
    call screen letter_modal()
    camera at ms_cam3d_parallax_gentle

    narrator "Odada bir süre kimse konuşmuyor. Yalnızca duvardaki sarkaçlı saatlerin dingin tik takları duyuluyor."

    if ms_has_flag("flag_c2_nevin_softened") or rel_nevin >= 55:
        show nevin neutral at ms_react_sigh("right")
        nevin "On yedi yıl... Bana kızgın olduğu için o kapıyı kilitledi sanmıştım."
        show nevin neutral at ms_right("nevin")
        nevin "Oysa sadece gözlerime bakıp yolun açık olsun demek istemiş. Bana bunu ilk sen hatırlattın, Deniz."
    elif ms_has_flag("flag_c2_nevin_guarded"):
        nevin "Atölyede biraz sert konuşmuştun ama... yine de beni o kapıya kadar yürütmeseydin bu mektubu hiç okumayacaktım."
        nevin "İlk kez bu dükkânda nefes alırken göğsüm daralmıyor."
    else:
        nevin "Bir kâğıt parçası on yedi yılı geri getirmez, biliyorum."
        nevin "Ama... ilk kez bu dükkânda nefes alırken göğsüm daralmıyor."

    eylul "Zamanında söylenemeyen bir cümle insanı yıllarca olduğu yerde tutuyor, Nevin Hanım. Bunu en iyi biz biliyoruz."

    hide eylul with dissolve
    show deniz soft at ms_left("deniz") with dissolve

    deniz "Artık o saate kızgın bakmanız gerekmiyor, Nevin Hanım."
    nevin "Sizin de öyle, Deniz."
    nevin "Eylül'le birbirinizi yedi yıl sonra yeniden bulmuşsunuz — sakın benim gibi bir cümleyi on yedi yıl ertelemeyin."

    $ ms_play_sfx("footsteps")
    $ ms_play_ambient("morning_harbor")
    camera at ms_cam3d_reset
    scene bg c2_daylight_gate at ms_z_bg(-260, 1.09) with slow_dissolve
    show fx_daylight_clock_live
    show fx_morning_sunbeams
    show fg daylight_gate
    camera at ms_cam3d_parallax_gentle
    show fx_golden_motes
    show deniz soft at ms_left("deniz") with dissolve
    show eylul warm at ms_right("eylul") with dissolve

    narrator "Atölyeden çıkıp gün ağarırken garın önünden geçtiğimizde, ikimiz de istemsizce kapı üstündeki büyük pirinç saate bakıyoruz."

    $ ms_play_sfx("clock_tick")
    narrator "Gözlerimin önünde, pirinç yelkovan sert bir tık sesiyle on yedinci çizgiden kurtulup yarım çizgi ileri oynuyor."
    narrator "00:18'e çok yakın — ama tam üstüne basmadan duruyor."

    show eylul warm at ms_react_nod("right")
    eylul "Gördün mü? İlk kez kıpırdadı. Ama hâlâ tam geçmedi."
    show eylul warm at ms_right("eylul")
    deniz "Çünkü bu istasyonda kapanmayı bekleyen tek hikâye bizimki ve Nevin Hanım'ınki değilmiş."

    mono "Sabah ışığı garın taşlarına vururken Eylül elimi tutuyor — yaşayan iki insanın omzundan on yedi yıllık bir yük indi."

    camera at ms_cam3d_reset
    call screen ch02_end_card("c2_sahibine_ulasan_zarf")
    if _return == "continue_ch03":
        jump ch03_start
    return


## ============================================================================
## SAHNE 09B — BÖLÜM 02 FİNAL 02: KIRILAN SUSKUNLUK
## ============================================================================
label c2_s09_ending_clock:
    $ ms_set_scene_meta("c2_s09_ending_clock", "BÖLÜM 02 · FİNAL 02", "Kırılan Suskunluk")
    $ ms_record_ch02_ending("c2_kirilan_suskunluk")
    $ ms_add_memory("mem_c2_ending_clock")
    $ ms_play_sfx("door_open")
    $ ms_play_ambient("station_ambience")
    $ ms_play_music("mystery_tension")

    camera at ms_cam3d_reset
    scene bg archive_room at ms_z_bg(-260, 1.09) with mist_fade
    show fx_archive_lamp
    show fx_golden_motes
    show fg archive_room
    camera at ms_cam3d_parallax_gentle
    show fx_amber_aura
    show fx_clockwork_gears
    show deniz soft at ms_left("deniz") with dissolve
    show kemal neutral at ms_right("kemal") with dissolve

    narrator "Arşiv masasının başında pirinç lamba sabaha kadar sönmemiş."
    narrator "Kemal, elindeki ince fırça ve zamkla mavi karbon kopyayı on yedi yıl önce yırtılan sayfanın dikiş payına özenle yerleştiriyor."

    if ms_has_flag("flag_c2_kemal_redeemed") or rel_kemal >= 55:
        show kemal neutral at ms_react_sigh("right")
        kemal "Yıllarca bu defterin eksik sayfasına bakıp başımı çevirdim. O zinciri kırmama yardım ettiğin için sağ ol, Deniz."
        show kemal neutral at ms_right("kemal")
        kemal "Şimdi yerine koyunca ne kadar hafiflediğini tarif edemem."
    elif ms_has_flag("flag_c2_kemal_guilt"):
        show kemal guilty at ms_right("kemal") with dissolve
        kemal "Haklıydın — susmak kimseyi korumadı. Beni affetmeni beklemiyorum."
        kemal "Ama en azından senden sonra bu masaya oturacak kişi yalan bir defter devralmayacak."
    else:
        kemal "Beni affetmeni beklemiyorum."
        kemal "Ama en azından senden sonra bu masaya oturacak kişi yalan bir defter devralmayacak."

    narrator "Ardından yedi yıl önceki geceye ait sayfayı açıyor."
    narrator "00:45 yazılı satırın üstünü tek, düzgün bir çizgiyle çizip yanına gerçek saati ve kendi imzasını düşüyor:"
    narrator "“00:17 — Güney geçidi kilitli, ilan asılmadı. Kemal A.”"

    deniz "Beyaz zarfı sabah ilk iş Rıhtım Sokak'a, Nevin Hanım'a götüreceğiz."
    kemal "Ben de seninle geleceğim. On yedi yıl geç de olsa Rıfat Usta'nın kızından özür dilemek boynumun borcu."
    deniz "Zamanında konuşamadığınız şeyleri şimdi saklamadan anlatabilirsiniz."

    $ ms_play_sfx("clock_tick")
    narrator "Kemal, masanın kenarındaki kutudan pirinç kapak anahtarını alıp saatin arka bakım kapağını indiriyor."
    narrator "Feneri kasanın iç yüzeyine tuttuğunda ikimiz de duraksıyoruz."

    narrator "Pirinç kasanın iç duvarında, 'R.U. 17' işaretinin çok daha üstünde, garın kuruluş yılından kalma kararmış bir kazıma seçiliyor."
    narrator "1966 — ve yanında yine aynı dört rakam: 00:17."

    show kemal neutral at ms_react_shock("right")
    kemal "Dur bir dakika... Rıfat Usta bu saati daha gençliğinde, istasyonun açıldığı 1966 yılında kurmuş."
    show kemal neutral at ms_right("kemal")
    kemal "On yedi yıl önceki gece de ilk değilmiş, Deniz."

    mono "Bir suskunluk zincirini kırdık."
    mono "Ama kapının ardında istasyonun kurulduğu ilk geceye kadar uzanan çok daha eski bir iz açıldı."

    camera at ms_cam3d_reset
    call screen ch02_end_card("c2_kirilan_suskunluk")
    if _return == "continue_ch03":
        jump ch03_start
    return


## ============================================================================
## SAHNE 09C — BÖLÜM 02 FİNAL 03: İKİNCİ BİLET
## ============================================================================
label c2_s09_ending_departure:
    $ ms_set_scene_meta("c2_s09_ending_departure", "BÖLÜM 02 · FİNAL 03", "İkinci Bilet")
    $ ms_record_ch02_ending("c2_ikinci_bilet")
    $ ms_add_memory("mem_c2_ending_departure")
    $ ms_play_sfx("distant_train")
    $ ms_play_ambient("rain_loop")
    $ ms_play_music("ambient_theme")

    camera at ms_cam3d_reset
    scene bg c2_carriage_interior at ms_z_bg(-260, 1.09) with mist_fade
    show fx_train_headlights
    show fg carriage_mask
    camera at ms_cam3d_parallax_gentle
    show deniz neutral at ms_left("deniz") with dissolve
    show arda excited at ms_right("arda") with dissolve

    narrator "Peron 3'teki vagonun kapısına döndüğümüzde bu kez yalnızca tek bir masa değil, bütün koridor sıcak kehribar apliklerle ışıl ışıl yanıyor."

    $ ms_play_sfx("clock_tick")
    show fx_ticket_drop_single
    show fx_ticket_drop_second
    narrator "Peron girişindeki eski gişe makinesi arka arkaya iki net tıkırtı çıkarıyor."
    narrator "Tepsiye yan yana iki adet karton bilet düşüyor."

    show arda shocked at ms_react_shock("right")
    arda "İki bilet!"
    show arda excited at ms_right("arda")
    arda "Şerit yıllardır boştu, dün gece senin için tek bilet bastı — bu gece iki tane bastı, Deniz!"

    narrator "Biletleri avucuma alıyorum. İkisinde de kalkış saati 00:17, peron bilgisi PERON 03."
    narrator "Varış yerleri hâlâ boş — ama bu kez arka yüzlerinde silik bir istasyon haritası ve tek bir satır seçiliyor:"
    narrator "“EMANET SAHİBİNE ULAŞTIĞINDA, GİTMEDİĞİN YERİN KAPISI İKİ KİŞİYE AÇILIR.”"

    if ms_has_flag("flag_c2_arda_partner") or rel_arda >= 60:
        arda "Vagonda verdiğin sözü unutmadım: sabah ilk iş beyaz zarfı Nevin Hanım'a verelim."
        arda "Sonra... gece 00:17'de bu iki biletle o kapıdan içeri adım atmaya var mısın?"
    else:
        show arda neutral at ms_right("arda") with dissolve
        arda "Ne yalan söyleyeyim, biraz ürküyorum."
        arda "Ama bu istasyonun kurulduğu günden beri sakladığı şeyi görmeden de uyuyamayacağım."

    show deniz soft at ms_left("deniz") with dissolve
    deniz "Sabah Nevin Hanım'a babasının zarfını teslim edeceğiz."
    deniz "Eylül'e de tek bir yalan söylemeden anlatacağım. Sonra Peron 3'ün nereye çıktığını birlikte göreceğiz, Arda."

    narrator "Vagonun yağmur damlalı camının ötesinde, sisin içinden uzak bir istasyon tabelasının soluk altın ışığı belirip kayboluyor."
    narrator "Tren yavaşça nefes alır gibi uğulduyor."

    mono "Bölüm 01'de geçmişin yanılgısını kırdık. Bölüm 02'de on yedi yıllık yırtık sayfayı bulduk."
    mono "Şimdi sırada hiç kimsenin henüz haritasını çizmediği o üçüncü peron var."

    camera at ms_cam3d_reset
    call screen ch02_end_card("c2_ikinci_bilet")
    if _return == "continue_ch03":
        jump ch03_start
    return
