## ============================================================================
## GECE YARISI İSTASYONUNDAN — STORY STATE, İPUCU, İLİŞKİ & KOŞUL MOTORU
## Sezon 1 (Bölüm 01 + Bölüm 02 + Bölüm 03) Tek Doğruluk Kaynağı
## ============================================================================

## Aktif StoryState (Her Ren'Py kayıt slotunda otomatik saklanır ve geri alınabilir)
default story_version = 3
default current_chapter = 1
default current_scene_tag = "00:14 / YAĞMURLU ŞEHİR"
default current_scene_title = "Yağmurlu Şehir"
default active_route = None              # Bölüm 01: None | "eylul" | "kemal" | "arda"
default reached_ending = None            # Bölüm 01: None | "eylul_yolu" | "kayip_kayit" | "gitmedigin_yer"
default ch01_ending = None               # Bölüm 02'ye devredilen Bölüm 01 finali
default ch02_route = None                # Bölüm 02: None | "eylul" | "kemal" | "arda"
default ch02_ending = None               # Bölüm 02: None | "c2_sahibine_ulasan_zarf" | "c2_kirilan_suskunluk" | "c2_ikinci_bilet"
default ch03_route = None                # Bölüm 03: None | "tower" | "signal" | "train"
default ch03_ending = None               # Bölüm 03: None | "c3_sabah_treni" | "c3_saat_ustasinin_mirasi" | "c3_acik_ufuk"

## Karakter İlişkileri (0..100, Başlangıç: 50)
default rel_eylul = 50
default rel_kemal = 50
default rel_arda = 50
default rel_nevin = 50
default rel_rasim = 50

## Bayraklar, İpuçları, Bilinen Gerçekler, İdempotent Seçimler ve Hatıralar
default flags = []
default clues = []
default known_facts = []
default memories = []
default applied_choices = []
default inspected_hotspots = []
default visited_scenes = []

## Arayüz Durumu (İnceleme, Bilet/Notlar Sekmesi, Prop Lightbox & Bulmaca)
default active_inspect_hotspot = None
default active_inspect_first_time = False
default inspect_hints_visible = False
default clues_tab = 1
default active_cg_id = None
default active_prop_image = None
default active_prop_title = ""
default puzzle_d0 = 0
default puzzle_d1 = 0
default puzzle_d2 = 0
default puzzle_d3 = 0
default puzzle_attempts = 0
default puzzle_feedback = ""
default puzzle_match_sel = []
default puzzle_sig_freq = 4
default puzzle_sig_phase = 2
default puzzle_sig_gain = 3
default puzzle_gear_tooth = 0
default puzzle_gear_pin = 0
default puzzle_levers = [False, False, False, False]

## Kalıcı Açılan Sonlar & Hatıralar Galerisi (Tüm Sezon 1 oynayışları boyunca hatırlanır)
default persistent.unlocked_endings = []
default persistent.completed_routes = []
default persistent.unlocked_ch02_endings = []
default persistent.completed_ch02_routes = []
default persistent.unlocked_ch03_endings = []
default persistent.completed_ch03_routes = []
default persistent.unlocked_memories = []


init -5 python:
    ## ------------------------------------------------------------------------
    ## BİLET & NOTLAR — 21 Anlamlı İpucu (7 B1 + 7 B2 + 7 B3)
    ## ------------------------------------------------------------------------
    CLUE_CATALOG = {
        ## === BÖLÜM 01 (7 İpucu) ===
        "clue_stopped_clock": {
            "chapter": 1,
            "title": "00:17'de Duran Saat",
            "subtitle": "Giriş Holü Analog Saati",
            "date": "Bu gece",
            "time": "00:17",
            "scene": "İstasyonun Kapısı",
            "characters": "Kemal",
            "prop_image": "images/props/prop_clock_0017.png",
            "description": (
                "Kapı üstündeki büyük analog saat 00:17'de sabit duruyor. Akrep kıpırdamıyor "
                "ama yakından bakınca mekanizmadan düzenli, boğuk bir tıkırtı geliyor."
            ),
            "contradiction": (
                "Kemal saatin çalıştığını söyledi; ancak elektrik kesintisi yok ve dakika tek bir saniye bile ilerlemiyor."
            ),
        },
        "clue_old_ticket": {
            "chapter": 1,
            "title": "Eski Bilet",
            "subtitle": "Ceket Cebindeki Solmuş Karton Bilet",
            "date": "Yedi yıl önce",
            "time": "00:17",
            "scene": "İstasyonun Kapısı",
            "characters": "Deniz, Eylül",
            "prop_image": "images/props/prop_old_ticket.png",
            "description": (
                "Yedi yıl önceki geceye ait kat izli karton bilet. Üzerinde kalkış saati 00:17, "
                "peron bilgisi ise açıkça 'PERON 02' olarak basılı."
            ),
            "contradiction": (
                "Bilette Peron 2 yazıyor; oysa o gece bindiğim trenin resmî kalkış peronu Peron 1'di."
            ),
        },
        "clue_timetable_gap": {
            "chapter": 1,
            "title": "Resmî Sefer Çizelgesi",
            "subtitle": "Ana Hol Hareket Tabelası",
            "date": "Güncel çizelge",
            "time": "Son sefer: 23:55",
            "scene": "İstasyonun Kapısı",
            "characters": "Arda, Kemal",
            "prop_image": "images/props/prop_timetable.png",
            "description": (
                "Duvara asılı resmî çizelgeye göre istasyondan kalkan son tren 23:55'te. "
                "Gece yarısından sonra hiçbir sefer kayıtlı değil."
            ),
            "contradiction": (
                "Resmî çizelgede 00:17 seferi yok; ama az önce raylardan uzak bir tren sesi geldi ve peron fenerleri hâlâ yanık."
            ),
        },
        "clue_waiting_room_photo": {
            "chapter": 1,
            "title": "Solmuş Fotoğraf ve Damga",
            "subtitle": "Eski Bekleme Salonu — Eylül'ün Sakladığı Parça",
            "date": "Yedi yıl önce",
            "time": "00:14",
            "scene": "Eski Bekleme Salonu",
            "characters": "Eylül, Deniz",
            "prop_image": "images/props/prop_waiting_photo.png",
            "description": (
                "Eylül'ün defterinin arasından çıkan eski fotoğrafın arkasına kurşun kalemle aceleyle yazılmış "
                "tek bir not: 'Güney geçidi kapalı. Üst yoldan dolaşıyorum.' Köşesinde o geceki 00:14 turnike damgası var."
            ),
            "contradiction": (
                "Yedi yıl boyunca hiç gelmediğini sandım. Oysa Eylül saat 00:14'te istasyonun içindeydi."
            ),
        },
        "clue_altered_log": {
            "chapter": 1,
            "title": "Değiştirilmiş Bakım Raporu",
            "subtitle": "Arşiv Odası — İki Farklı Zaman Damgası",
            "date": "Yedi yıl önce",
            "time": "00:17 / 00:45",
            "scene": "Eski Arşiv Odası",
            "characters": "Kemal, Arda",
            "prop_image": "images/props/prop_archive_ledger.png",
            "description": (
                "Gece sefer defterinde 'Güney geçidi kilit arızası' saat 00:17 olarak düşülmüş. "
                "Fakat Kemal'in ertesi sabah imzaladığı resmî bakım raporunda aynı arıza 00:45'e çekilmiş."
            ),
            "contradiction": (
                "İki resmî belgede 28 dakikalık kasıtlı saat farkı var. 00:45 yazıldığında son tren yolcuları etkilenmemiş gibi görünüyor."
            ),
        },
        "clue_unposted_notice": {
            "chapter": 1,
            "title": "Asılmamış Geçit İlanı",
            "subtitle": "Kemal'in Çekmecesindeki Sarı Duyuru Kâğıdı",
            "date": "Yedi yıl önce",
            "time": "00:17 öncesi",
            "scene": "Peron 1 / Arşiv Çekmecesi",
            "characters": "Kemal, Eylül",
            "prop_image": "images/props/prop_unposted_notice.png",
            "description": (
                "'GÜNEY GEÇİDİ ARIZA NEDENİYLE KAPALIDIR — YOLCULAR PERON 1'E ÜST KÖPRÜDEN GEÇSİN.' "
                "Köşelerinde tek bir bant izi bile yok; o gece hiç duvara asılmamış."
            ),
            "contradiction": (
                "Duyuru hazırlanmış ama geçide asılmamış. O gece geçit arkasında kalan Eylül bu yüzden yanlış perona yönelmiş."
            ),
        },
        "clue_sensor_echo": {
            "chapter": 1,
            "title": "00:14 Geçit Reddi ve Peron 3 Sinyali",
            "subtitle": "Kontrol Odası — Ham Sensör ve Anons Dökümü",
            "date": "Yedi yıl önce & Bu gece",
            "time": "00:14 / 00:17",
            "scene": "Kontrol Odası",
            "characters": "Arda",
            "prop_image": "images/props/prop_control_panel.png",
            "description": (
                "Dijital arşiv yedeğinde güney geçidi okuyucusu yedi yıl önce 00:14'te bir geçişi reddetmiş. "
                "Üç dakika sonra, 00:17'de, çizelgede hiç olmayan 'PERON 3 — GİTMEDİĞİN YER' anons sinyali tetiklenmiş."
            ),
            "contradiction": (
                "Şebekeden kopuk eski konsol bu gece de tam 00:17'de aynı kayıtsız Peron 3 sinyalini yeniden üretti."
            ),
        },

        ## === BÖLÜM 02 (7 Yeni Kodla Çizilen İpucu) ===
        "clue_c2_bakery_note": {
            "chapter": 2,
            "title": "Rıhtım Fırını Peçetesi & Kartvizit",
            "subtitle": "Rıfat Usta Saat & Cilt — Yeni İşletmeci: N. A.",
            "date": "Ertesi sabah",
            "time": "10:00",
            "scene": "Gündüz Garı",
            "characters": "Eylül, Nevin",
            "prop_image": "images/props/prop_c2_bakery_note.png",
            "description": (
                "Eski rıhtım fırınının iki kapı altındaki saat tamiri ve cilt atölyesinin kartviziti. "
                "Üstünde garın eski saat ustası 'Rıfat Usta'nın adı, altında ise yeni işletmeci 'N. A.' yazıyor."
            ),
            "contradiction": (
                "Garın saatini kuran ustanın dükkânı hâlâ açık — ama istasyonda kimse bu aileden söz etmiyor."
            ),
        },
        "clue_c2_archive_key": {
            "chapter": 2,
            "title": "Kazımalı Pirinç Anahtar (R.U. 17)",
            "subtitle": "Arşiv Alt Rafı Eski Anahtarı",
            "date": "On yedi yıl önce",
            "time": "00:17",
            "scene": "Gündüz Garı",
            "characters": "Kemal",
            "prop_image": "images/props/prop_c2_archive_key.png",
            "description": (
                "Kemal'in arşiv alt rafı için sakladığı kararmış pirinç anahtar. Gövdesinde resmî gar numarası yerine "
                "el aletiyle kazınmış tek bir işaret var: 'R.U. 17'."
            ),
            "contradiction": (
                "Anahtar gar idaresinin değil, 17 yıl önce görevden ayrılan saat ustası Rıfat Usta'nın özel dolabına ait."
            ),
        },
        "clue_c2_station_seal": {
            "chapter": 2,
            "title": "Yırtık Sayfa & Eski Şef Mührü",
            "subtitle": "17 Yıl Önceki Defterin Dikiş Payı",
            "date": "On yedi yıl önce",
            "time": "Ertesi sabah",
            "scene": "Gündüz Garı",
            "characters": "Kemal, Arda",
            "prop_image": "images/props/prop_c2_station_seal.png",
            "description": (
                "'Bir yolcu Peron 3 yönünde kayıp' satırının hemen sağındaki sayfa kökten yırtılmış. "
                "Kalan dar dikiş payında yalnızca eski gar şefinin mor 'GİZLİ TASNİF' mührünün sol yarısı seçiliyor."
            ),
            "contradiction": (
                "Sayfa rastgele kaybolmamış; ertesi sabah mühürlendikten hemen sonra bilerek defterden koparılmış."
            ),
        },
        "clue_c2_nevin_gear": {
            "chapter": 2,
            "title": "17. Dişi Bükülmüş Pirinç Çark",
            "subtitle": "Nevin'in Tezgâhındaki 60 Dişli Gar Saati Çarkı",
            "date": "On yedi yıl önce",
            "time": "00:17",
            "scene": "Rıhtım Atölyesi",
            "characters": "Nevin, Eylül",
            "prop_image": "images/props/prop_c2_brass_gear.png",
            "description": (
                "Nevin'in atölye tezgâhında duran 142 mm'lik 60 dişli pirinç saat çarkı. "
                "Tam on yedinci dişinde mekanizmanın zorla durdurulmasından kalma keskin bir içe bükülme izi var."
            ),
            "contradiction": (
                "Garın saati aşınmadan değil, 17 yıl önce birisi tam 00:17'de çarkı elle tuttuğu için o dişte takılı kalmış."
            ),
        },
        "clue_c2_torn_carbon": {
            "chapter": 2,
            "title": "Yırtık Sayfanın Karbon Kopyası",
            "subtitle": "Kilitli Alt Raftan Çıkan Mavi Karbon Yaprağı",
            "date": "On yedi yıl önce",
            "time": "06:40 / 08:15",
            "scene": "Kilitli Alt Raf",
            "characters": "Kemal, Nevin",
            "prop_image": "images/props/prop_c2_torn_carbon.png",
            "description": (
                "Eski defterden yırtılan sayfanın altına konmuş mavi karbon yaprağı: 'Kayıp sanılan yolcu Nevin A. "
                "arka servis kapısından yürüyüp çıkmış. Saat ustası Rıfat Usta geçidi kızı için elle tuttuğunu yazıp istifa etti.'"
            ),
            "contradiction": (
                "17 yıl önce kimse kaybolmamış. Eski gar şefi soruşturma açılmasın diye asıl sayfayı yırttırmış; genç Kemal o gece susmayı öğrenmiş."
            ),
        },
        "clue_c2_relay_drum": {
            "chapter": 2,
            "title": "00:17 El Müdahalesi & Bakır Tambur",
            "subtitle": "Güney Geçidi Röle Odası — Teknik Analiz",
            "date": "On yedi yıl önce",
            "time": "00:15 / 00:17",
            "scene": "Güney Geçidi Röle Odası",
            "characters": "Arda",
            "prop_image": "images/props/prop_c2_relay_drum.png",
            "description": (
                "Şebekeden tamamen bağımsız bakır anons tamburu ve mekanik geçit rölesi. "
                "Kilit kolu 00:15'te içeriden elle tutulmuş, 00:17'de dişli kilitlenmiş; tamburda 'Nevin! Bekle, zarf...' sesi kayıtlı kalmış."
            ),
            "contradiction": (
                "İlk 00:17 arızası mekanik bir tesadüf değilmiş; bir babanın kızına son anda ulaşma çabasıymış."
            ),
        },
        "clue_c2_white_envelope": {
            "chapter": 2,
            "title": "Açılmamış Beyaz Zarf (“Nevin'e — 00:17”)",
            "subtitle": "17 Yıldır Sahibini Bekleyen Emanet",
            "date": "On yedi yıl önce",
            "time": "00:17",
            "scene": "Peron 3 / Emanet",
            "characters": "Nevin, Deniz",
            "prop_image": "images/props/prop_c2_white_envelope.png",
            "description": (
                "17 mührü kırılmamış soluk beyaz zarf. Ön yüzünde kurşun kalemle yalnızca 'Nevin'e — 00:17' yazılı. "
                "Rıfat Usta'nın o gece kızına yetiştiremediği veda mektubu."
            ),
            "contradiction": (
                "Nevin 17 yıl boyunca babasının ona öfkeli olduğunu sandı; oysa o gece geçidi tutmasının tek sebebi bu zarfı vermekmiş."
            ),
        },

        ## === BÖLÜM 03 (7 Yeni Sezon 1 Final İpucu) ===
        "clue_c3_founding_plaque": {
            "chapter": 3,
            "title": "1966 Kuruluş Plaketi (00:17)",
            "subtitle": "Saat Kulesi Döküm Plaketi — Mimar Halit Bey",
            "date": "Altmış yıl önce (1966)",
            "time": "00:17",
            "scene": "Kule Eşiği",
            "characters": "Kemal, Nevin",
            "prop_image": "images/props/prop_c3_founding_plaque.png",
            "description": (
                "Saat kulesinin taş girişine perçinlenmiş kararmış pirinç plaket: '1966 · 00:17 — Kıyı vapurundan "
                "yürüyen son yolcu yetişsin diye ilk gece seferi 00:17'ye kuruldu. Saat Ustası: Rıfat A.'"
            ),
            "contradiction": (
                "00:17 uğursuz bir tesadüf değilmiş; ta istasyonun kurulduğu gece vapurdan yürüyen yolcular geride kalmasın diye seçilmiş."
            ),
        },
        "clue_c3_two_tickets": {
            "chapter": 3,
            "title": "İki Boş Peron 3 Bileti",
            "subtitle": "Gişeden Yan Yana Basılan 0017-A & 0017-B",
            "date": "Bu gece",
            "time": "00:17",
            "scene": "Kule Eşiği",
            "characters": "Deniz, Eylül, Arda",
            "prop_image": "images/props/prop_c3_two_tickets.png",
            "description": (
                "Peron 3 gişesinin kendiliğinden bastığı yan yana iki karton bilet. Varış yerlerinde '«GİTMEDİĞİN YER»', "
                "arka yüzlerinde ise 'Emanet sahibine ulaştığında kapı iki kişiye açılır' satırı basılı."
            ),
            "contradiction": (
                "Bölüm 01'de tek bilet basan şebekesiz makine, Nevin'in zarfı bulunduktan sonra ilk kez iki kişilik geçiş açtı."
            ),
        },
        "clue_c3_spur_map": {
            "chapter": 3,
            "title": "İptal Edilen Kıyı Hattı Haritası",
            "subtitle": "1967 Bütçe İptali — Peron 3 → Kıyı Feneri İskelesi",
            "date": "1966–1967",
            "time": "Peron 03",
            "scene": "Kule Eşiği",
            "characters": "Arda, Rasim Usta",
            "prop_image": "images/props/prop_c3_spur_map.png",
            "description": (
                "Ana gardan ayrılıp Eski Makas Kulübesi üzerinden denizin ucundaki Kıyı Feneri İskelesi'ne uzanan "
                "üçüncü ray hattının haritası. Üstünde kırmızı damgayla 'İPTAL EDİLDİ · 1967 — GİTMEDİĞİN YER' yazılı."
            ),
            "contradiction": (
                "Peron 3 boşluğa değil, 1967'de bütçe yüzünden yarım bırakılan gerçek bir kıyı taş iskelesine çıkıyormuş."
            ),
        },
        "clue_c3_escapement_pin": {
            "chapter": 3,
            "title": "Onarılan 17. Diş & Eşapman Pimi",
            "subtitle": "Saat Kulesi Mekanizması — Nevin'in Tamiri",
            "date": "Bu gece",
            "time": "00:17 → 00:18",
            "scene": "Saat Kulesi",
            "characters": "Nevin, Kemal",
            "prop_image": "images/props/prop_c3_escapement_pin.png",
            "description": (
                "Nevin, babası Rıfat Usta'nın 17 yıl önce yamulttuğu 17. dakika pirinç dişini ve eşapman pimini "
                "kendi kumpasıyla düzeltti. Kasanın iç duvarında '1966 · 00:17 · R.U.' kazıması açığa çıktı."
            ),
            "contradiction": (
                "Mekanizma zorlandığı için 17 yıldır aynı dişte takılıymış; onarıldığı anda 00:18'e engelsiz yürümeye başladı."
            ),
        },
        "clue_c3_halit_blueprint": {
            "chapter": 3,
            "title": "Mimar Halit Bey'in 1966 Ozaliti",
            "subtitle": "Eski Makas Kulübesi — 00:05 Vapur Hesabı",
            "date": "1966",
            "time": "00:05 + 12 dk",
            "scene": "Eski Makas Kulübesi",
            "characters": "Rasim Usta, Kemal, Arda",
            "prop_image": "images/props/prop_c3_halit_blueprint.png",
            "description": (
                "Rasim Usta'nın 60 yıldır sakladığı mavi ozalit mimari plan: Son kıyı vapuru 00:05'te yanaşır, "
                "rıhtım yokuşu 12 dakika sürer; son tren 00:17'de kalkar. Not: 'Hiçbir yolcu vapurdan inip kapıda kalmasın.'"
            ),
            "contradiction": (
                "İki insanı yıllarca ayıran o dakika, aslında kimse geride kalmasın diye ince düşünülmüş bir buluşma saatiymiş."
            ),
        },
        "clue_c3_conductor_log": {
            "chapter": 3,
            "title": "Peron 3 Kondüktör Seyir Defteri",
            "subtitle": "Hareket Eden Vagon — Üç Kuşağın Kaydı",
            "date": "1966 — Bu gece",
            "time": "00:17 → 00:18",
            "scene": "Hareket Eden Vagon",
            "characters": "Deniz, Eylül, Arda",
            "prop_image": "images/props/prop_c3_conductor_log.png",
            "description": (
                "Vagon masasında açık duran deri ciltli seyir defteri. 1966 yarım kalan kıyı iskelesi, 17 yıl önceki "
                "açılmamış zarf ve 7 yıl önceki güney geçidi alt alta işli; son satırda 'Bu tren geçmişe dönmez' yazılı."
            ),
            "contradiction": (
                "Peron 3 bir kaçış ya da zaman makinesi değil; yalnızca rayların bittiği eşiğe kadar eşlik eden son köprüymüş."
            ),
        },
        "clue_c3_brass_token": {
            "chapter": 3,
            "title": "1966 Pirinç Kuruluş Jetonu",
            "subtitle": "Rasim Usta'nın 60 Yıllık Emaneti",
            "date": "1966 · Şafak",
            "time": "00:17 → 00:19",
            "scene": "Kıyı Feneri İskelesi",
            "characters": "Rasim Usta, Deniz",
            "prop_image": "images/props/prop_c3_brass_token.png",
            "description": (
                "Rasim Usta'nın açılış gecesinden beri cebinde taşıdığı sekizgen pirinç hatıra jetonu. "
                "Ön yüzünde '1966 · 00:17 · PERON 03', kenarında ise 'Raylar biter ama yol bitmez' kazılı."
            ),
            "contradiction": None,
        },
    }

    ## ------------------------------------------------------------------------
    ## İNCELEME NOKTALARI (HOTSPOTS) — Bölüm 01 (4 Sahne) + Bölüm 02 (4 Sahne)
    ## ------------------------------------------------------------------------
    HOTSPOT_CATALOG = {
        ## === BÖLÜM 01 HOTSPOTS ===
        "s02_station_gate": [
            {
                "id": "hs_clock",
                "label": "Kapı Üstündeki Saat",
                "short": "Saat (00:17)",
                "x": 960,
                "y": 355,
                "accent": "amber",
                "is_live_clock": True,
                "prop_image": "images/props/prop_clock_0017.png",
                "lines": [
                    "Kemerli taş kapının tam üstünde büyük, pirinç çerçeveli bir istasyon saati asılı.",
                    "Akrep on ikide, yelkovan on yedinin üstünde. Kıpırdamıyor.",
                    "Ama biraz yaklaşınca camın arkasından düzenli, boğuk bir tıkırtı duyuluyor — sanki mekanizma hâlâ bir saniyeyi aşmaya çalışıyor da geçemiyor.",
                    "Elektrikler kesik değil; üstündeki altın fenerler bile titremiyor.",
                ],
                "clues": ["clue_stopped_clock"],
                "facts": ["fact_clock_stopped"],
                "sfx": "clock_tick",
            },
            {
                "id": "hs_old_ticket",
                "label": "Ceket Cebindeki Eski Bilet",
                "short": "Eski Bilet",
                "x": 360,
                "y": 640,
                "accent": "amber",
                "prop_image": "images/props/prop_old_ticket.png",
                "lines": [
                    "Elim istemsizce paltomun iç cebine gidiyor. Kenarları yumuşamış karton bilet hâlâ orada.",
                    "Mürekkebi solmuş ama tarih ve saat seçiliyor: Yedi yıl önce. 00:17.",
                    "Alt satırda küçük, siyah harflerle basılı bir ayrıntı gözüme takılıyor: 'PERON 02'.",
                    "Duraksıyorum. O gece bindiğim tren Peron 1'den kalkmıştı. Bilette neden Peron 2 yazıyor — bunu yedi yıldır nasıl fark etmedim?",
                ],
                "clues": ["clue_old_ticket"],
                "facts": ["fact_ticket_platform_2"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_timetable",
                "label": "Duvar Sefer Çizelgesi",
                "short": "Sefer Çizelgesi",
                "x": 1620,
                "y": 635,
                "accent": "cyan",
                "prop_image": "images/props/prop_timetable.png",
                "lines": [
                    "Gişenin karşısındaki oymalı ahşap panoda güncel sefer çizelgesi asılı.",
                    "Parmağımla satırları aşağı doğru takip ediyorum: 21:40, 22:30, 23:15... En altta son sefer: 23:55.",
                    "Gece yarısından sonra hiçbir tren görünmüyor. 00:17 diye bir kalkış ne burada var ne de ek sefer notlarında.",
                    "Ama kemerlerin ardında peron fenerleri hâlâ yanık. Ve az önce o tren sesini hayal etmedim.",
                ],
                "clues": ["clue_timetable_gap"],
                "facts": ["fact_no_official_0017"],
                "sfx": "page_turn",
            },
        ],
        "s05a_old_waiting_hall": [
            {
                "id": "hs_waiting_photo",
                "label": "Eylül'ün Defterindeki Solmuş Fotoğraf",
                "short": "Solmuş Fotoğraf",
                "x": 960,
                "y": 620,
                "accent": "amber",
                "prop_image": "images/props/prop_waiting_photo.png",
                "lines": [
                    "Kâğıdın köşeleri yumuşamış. Yedi yıl önce, bu şehrin rıhtımında rüzgâr yüzünden ikimizin de gözlerini kıstığı o fotoğraf.",
                    "Fotoğrafı çevirdiğimde arkasında aceleyle kurşun kalemle karalanmış bir satır görüyorum: 'Güney geçidi kapalı. Üst yoldan dolaşıyorum.'",
                    "Satırın hemen altında, bilet kâğıdından koparılmış küçük bir parçada soluk mor bir turnike damgası duruyor: 00:14.",
                    "Boğazımda yıllardır düğümlenmiş bir şey bir anda yer değiştiriyor. Eylül o gece gelmişti.",
                ],
                "clues": ["clue_waiting_room_photo"],
                "facts": ["fact_eylul_came", "fact_gate_malfunction"],
                "memories": ["mem_eylul_photo_note"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_waiting_bench_carving",
                "label": "Meşe Bankın Kolçağındaki Eski Kalem İzi",
                "short": "Meşe Bank İzi",
                "x": 420,
                "y": 595,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Eylül'ün yıllarca oturduğu pencere kenarı bankının kolçağında silik bir çentik ve altında iki soluk harf seçiliyor: D & E.",
                    "Yağmur camdan süzülürken sokak feneri tam bu ahşap köşeye vuruyor — yedi yıl önce vedalaşmayı planladığımız yer tam burasıydı.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
            {
                "id": "hs_waiting_rain_window",
                "label": "Yağmurlu Kemer Penceresinden Güney Geçidi",
                "short": "Güney Geçidi Görünümü",
                "x": 1480,
                "y": 430,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Islak camın ardından baktığımda Peron 1 ile Peron 2'yi birbirine bağlayan eski taş geçidin demir kepengi buradan bile görünüyor.",
                    "O gece kepenk inikse, Eylül'ün Peron 1'e yetişmek için tüm üst köprüyü dolaşması gerekirdi — en az beş dakikalık bir yol.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
        ],
        "s05b_archive_room": [
            {
                "id": "hs_archive_ledger",
                "label": "Yedi Yıl Önceki Sefer & Bakım Klasörü",
                "short": "Sefer & Bakım Klasörü",
                "x": 850,
                "y": 635,
                "accent": "amber",
                "prop_image": "images/props/prop_archive_ledger.png",
                "lines": [
                    "Masada yan yana iki belge açık duruyor: Solda kalın ciltli gece sefer defteri, sağda tek yapraklık resmî bakım raporu.",
                    "Sefer defterinin kenarında kurşun kalemle düşülmüş saat net: '00:17 — Güney geçidi sürgü kilidi arızası, geçiş kapalı.'",
                    "Sağdaki resmî raporda ise aynı arıza mavi tükenmezle '00:45' diye yazılmış. Altında Kemal'in imzası var.",
                    "00:45 yazıldığında son tren yolcuları bu arızadan hiç etkilenmemiş gibi görünüyor. Yirmi sekiz dakikalık fark tesadüf değil.",
                ],
                "clues": ["clue_altered_log"],
                "facts": ["fact_log_tampered", "fact_gate_malfunction"],
                "memories": ["mem_altered_timestamp"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_archive_padlock_drawer",
                "label": "Masanın Altındaki Pirinç Asma Kilitli Çekmece",
                "short": "Pirinç Kilitli Çekmece",
                "x": 450,
                "y": 585,
                "accent": "amber",
                "prop_image": None,
                "lines": [
                    "Arşiv masasının alt dolabında dört haneli eski bir pirinç şifre kilidi takılı. Kulpun üstündeki toz taze parmak iziyle silinmiş.",
                    "Kemal bu dolabı yalnızca yedi yıl önce değil, daha yakın zamanlarda da açıp kapatmış — içinden eski sarı duyuru kâğıdı çıkmak üzere.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "clock_tick",
            },
        ],
        "s05c_control_room": [
            {
                "id": "hs_control_panel",
                "label": "Anons Konsolu ve Sensör Dökümü",
                "short": "Kontrol Paneli",
                "x": 1080,
                "y": 630,
                "accent": "cyan",
                "prop_image": "images/props/prop_control_panel.png",
                "lines": [
                    "Eski monitörde soluk gümüş-camgöbeği satırlar akıyor. Arda yedi yıl önceki gecenin ham sensör dökümünü sabitlemiş.",
                    "İlk kırmızı satır saat 00:14:22 — 'GÜNEY GEÇİDİ / KART OKUYUCU: ERİŞİM REDDİ (MEKANİK KİLİT).' Bir yolcu tam o dakika kilitli kapıda kalmış.",
                    "Üç dakika sonrası, 00:17:00 — resmî çizelgede karşılığı olmayan tek bir yayın kaydı: 'PERON 03 / GİTMEDİĞİN YER.'",
                    "En altta bugünün tarihi parlıyor. Şebekeden kopuk olan eski konsol, birkaç dakika önce aynı 00:17 sinyalini yeniden kaydetmiş.",
                ],
                "clues": ["clue_sensor_echo"],
                "facts": ["fact_gate_malfunction", "fact_station_anomaly", "fact_log_tampered"],
                "memories": ["mem_sensor_0014"],
                "sfx": "ui_click",
            },
            {
                "id": "hs_control_track_board",
                "label": "Duvardaki Işıklı Hat ve Peron Panosu",
                "short": "Işıklı Hat Panosu",
                "x": 1460,
                "y": 380,
                "accent": "amber",
                "prop_image": None,
                "lines": [
                    "Duvardaki eski demiryolu şemasında Peron 1 ve Peron 2'nin lambaları sönük; ama en alttaki kâğıt bantla kapatılmış 3. hat ışığı hafifçe titreşiyor.",
                    "Bandın kenarı yıllar içinde sararmış — sanki istasyon idaresi o hattı haritadan silmiş ama devresini hiç sökmemiş.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
        ],

        ## === BÖLÜM 02 HOTSPOTS ===
        "c2_s02_daylight_station": [
            {
                "id": "hs_c2_bakery_note",
                "label": "Fırın Peçetesi & Eski Saatçi Kartviziti",
                "short": "Fırın & Kartvizit",
                "x": 380,
                "y": 630,
                "accent": "amber",
                "prop_image": "images/props/prop_c2_bakery_note.png",
                "lines": [
                    "Sabah fırın masasında yan yana duran peçete ve eski kalın kartvizit hâlâ cebimde.",
                    "Kartvizitin üstünde siyah kabartma harflerle 'RIFAT USTA — SAAT TAMİRİ & CİLT ATÖLYESİ, Rıhtım Sokak No: 17' yazıyor.",
                    "En altta, sonradan kırmızı damgayla basılmış küçük bir ek var: 'Yeni İşletmeci: N. A.'",
                    "İstasyonun pirinç saatini kuran ustanın dükkânı buradan sadece on dakikalık yürüme mesafesinde.",
                ],
                "clues": ["clue_c2_bakery_note"],
                "facts": ["fact_c2_bakery_address"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_c2_archive_key",
                "label": "Gişe Kenarındaki Kazımalı Pirinç Anahtar",
                "short": "Anahtar (R.U. 17)",
                "x": 960,
                "y": 540,
                "accent": "amber",
                "prop_image": "images/props/prop_c2_archive_key.png",
                "lines": [
                    "Kararmış pirinç anahtarı sabah ışığına doğru çevirdiğimde sapındaki ince kazıma ilk kez net seçiliyor: 'R.U. 17'.",
                    "Gar idaresinin standart anahtarlarında böyle baş harfler olmaz; bu el işçiliği bir ustanın kendi çekmece anahtarı.",
                    "R.U. — Rıfat Usta. Ve hemen yanında yine aynı sayı: on yedi.",
                ],
                "clues": ["clue_c2_archive_key"],
                "facts": ["fact_c2_key_initials"],
                "sfx": "ui_click",
            },
            {
                "id": "hs_c2_station_seal",
                "label": "17 Yıl Önceki Defterin Kopuk Dikiş Payı",
                "short": "Yırtık Dikiş Payı",
                "x": 1580,
                "y": 630,
                "accent": "cyan",
                "prop_image": "images/props/prop_c2_station_seal.png",
                "lines": [
                    "Gişe tezgâhının arkasında açık kalmış 2009 tarihli eski siyah ciltli defterin on yedi yıl önceki sayfasına yakından bakıyorum.",
                    "Soldaki sayfada o meşhur satır duruyor: '00:17 — Güney geçidi kilit arızası. Bir yolcu Peron 3 yönünde kayıp.'",
                    "Sağdaki sayfa ise kökten yırtılmış. Ama dikiş payında eski gar şefinin mor 'GİZLİ TASNİF' mührünün tam sol yarısı kalmış.",
                    "Bu sayfa eskidiği için düşmemiş; mühürlendikten sonra birisi tarafından bilerek koparılmış.",
                ],
                "clues": ["clue_c2_station_seal"],
                "facts": ["fact_c2_chief_seal"],
                "sfx": "page_turn",
            },
        ],
        "c2_s05a_clockmaker_shop": [
            {
                "id": "hs_c2_nevin_bench",
                "label": "Nevin'in Tezgâhındaki 60 Dişli Gar Saati Çarkı",
                "short": "17. Diş Pirinç Çark",
                "x": 1160,
                "y": 635,
                "accent": "amber",
                "is_live_gear": True,
                "prop_image": "images/props/prop_c2_brass_gear.png",
                "lines": [
                    "Sarı pirinç lambanın altında, büyütecin hemen yanında 60 dişli büyük bir saat çarkı duruyor.",
                    "Yakından bakınca on yedinci dişin aşınmadığı, tam tersine ani bir zorlamayla içe doğru büküldüğü apaçık görülüyor.",
                    "Kumpas ölçüsü 142 milimetre — istasyonun kapı üstündeki saatle birebir aynı kalıp.",
                    "O saat kendi kendine bozulmamış; on yedi yıl önce birisi tam 00:17'de çarkı eliyle durdurmaya çalışmış.",
                ],
                "clues": ["clue_c2_nevin_gear"],
                "facts": ["fact_c2_rifat_gear"],
                "memories": ["mem_c2_bent_tooth_17"],
                "sfx": "clock_tick",
            },
            {
                "id": "hs_c2_shop_bookpress",
                "label": "Dökme Demir Cilt Presi & Eski Defter Sırtı",
                "short": "Cilt Presi",
                "x": 1460,
                "y": 540,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Tezgâhın sağında Rıfat Usta'dan kalma siyah dökme demir cilt presi duruyor. Yanında istasyon defterlerinin birebir aynı keten dikiş ipi sarılı.",
                    "Nevin babasının dükkânında hem saatleri hem de garın eski defterlerini onarmış — yırtılan sayfayı ilk bakışta tanıyacak kadar iyi biliyor.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
        ],
        "c2_s05b_lower_archive": [
            {
                "id": "hs_c2_torn_carbon",
                "label": "Kilitli Alt Raftaki Mavi Karbon Kopya",
                "short": "Karbon Kopya",
                "x": 860,
                "y": 635,
                "accent": "amber",
                "prop_image": "images/props/prop_c2_torn_carbon.png",
                "lines": [
                    "R.U. 17 anahtarı alt çekmeceyi tek çevirişte açıyor. En altta, tozlu bir dosyanın içinde mavi bir karbon kâğıdı katlı duruyor.",
                    "Işığa tuttuğumda on yedi yıl önce defterden yırtılan sayfanın her kelimesi okunuyor: '06:40 — Kayıp sanılan yolcu Nevin A. arka servis kapısından çıkmış.'",
                    "Hemen altında Rıfat Usta'nın kendi imzasıyla istifa notu var: 'Güney geçidini kızım Nevin'e zarfı yetiştirmek için elimle tuttum. Kilit 00:17'de yamuldu.'",
                    "En altta eski gar şefinin kırmızı kalem emri: 'Soruşturma açılmasın — asıl sayfayı yırtın.' Kemal bu karbon yaprağını on yedi yıldır saklamış.",
                ],
                "clues": ["clue_c2_torn_carbon"],
                "facts": ["fact_c2_nevin_alive", "fact_c2_rifat_gear", "fact_c2_chief_coverup"],
                "memories": ["mem_c2_carbon_truth"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_c2_archive_2009_tag",
                "label": "2009 Tarihli Sararmış Vardiya Etiketi",
                "short": "2009 Vardiya Etiketi",
                "x": 1320,
                "y": 460,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Üst raftaki deri klasörün sırtında kabartma yaldızla tek bir yıl yazıyor: '2009 — GECE VARDİYASI'.",
                    "Kemal o yıl hâlâ genç bir memurmuş; eski gar şefinin emrine karşı çıkamadığı gece, on yıl sonra kendi hatasında aynı suskunluğu tekrarlamış.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "page_turn",
            },
        ],
        "c2_s05c_relay_vault": [
            {
                "id": "hs_c2_relay_drum",
                "label": "Bakır Anons Tamburu & Röle Konsolu",
                "short": "Röle & Bakır Tambur",
                "x": 1240,
                "y": 620,
                "accent": "cyan",
                "prop_image": "images/props/prop_c2_relay_drum.png",
                "lines": [
                    "Arda'nın osiloskobu taş kemerin altındaki eski bakır tambura bağlı. Şebeke kablosu yıllar önce kesilmiş ama ekranda hâlâ temiz bir dalga izi duruyor.",
                    "Mekanik kayıtta kilit kolunun saat 00:15:10'da içeriden elle durdurulduğu görünüyor — elektrik arızası değil, fiziksel bir müdahale.",
                    "İki dakika sonra, tam 00:17:00'de ana saatin 17. dişi takılmış ve tambur boğuk bir insan sesini belleğine kazımış: 'Nevin! Bekle, zarf...'",
                    "Yedi yıl önce Eylül'ün kapıda kalmasına sebep olan arıza, ilk kez on yedi yıl önce bir babanın kızına yetişme çabasıyla başlamış.",
                ],
                "clues": ["clue_c2_relay_drum"],
                "facts": ["fact_c2_rifat_gear", "fact_c2_manual_override"],
                "memories": ["mem_c2_drum_voice"],
                "sfx": "brass_chime",
            },
            {
                "id": "hs_c2_relay_cable_cut",
                "label": "Kesilmiş Şebeke Kablosu & Bakır Topraklama",
                "short": "Kesik Şebeke Hattı",
                "x": 540,
                "y": 540,
                "accent": "amber",
                "prop_image": None,
                "lines": [
                    "Taş duvarın kenarındaki kalın siyah ana besleme kablosu yıllar önce kesilip yalıtım bandıyla sarılmış.",
                    "Yani tamburu döndüren şey şehir elektriği değil; saat kulesinden aşağı uzanan eski pirinç mekanik aktarma şaftı.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
        ],

        ## === BÖLÜM 03 HOTSPOTS (4 SAHNE) ===
        "c3_s02_clock_tower_landing": [
            {
                "id": "hs_c3_founding_plaque",
                "label": "1966 Saat Kulesi Kuruluş Plaketi",
                "short": "1966 Plaketi",
                "x": 460,
                "y": 420,
                "accent": "amber",
                "prop_image": "images/props/prop_c3_founding_plaque.png",
                "lines": [
                    "Saat kulesinin taş girişine dört pirinç perçinle tutturulmuş eski döküm plaket el fenerinin altında parlıyor.",
                    "Üstünde net, derin harflerle '1966 · 00:17 — MİMAR HALİT BEY' kazılı.",
                    "Alt satırdaki cümle bütün düğümü başka bir yere taşıyor: 'Kıyı vapurundan yürüyen son yolcu yetişsin diye ilk gece seferi 00:17'ye kuruldu.'",
                    "En altta ise tanıdık bir imza: 'Saat Ustası: Rıfat A.' — bu saat Rıfat Usta'nın gençliğinden beri buradaymış.",
                ],
                "clues": ["clue_c3_founding_plaque"],
                "facts": ["fact_c3_founding_1966"],
                "sfx": "ui_click",
            },
            {
                "id": "hs_c3_two_tickets",
                "label": "Tezgâhtaki İki Boş Peron 3 Bileti",
                "short": "İki Boş Bilet",
                "x": 1460,
                "y": 640,
                "accent": "cyan",
                "prop_image": "images/props/prop_c3_two_tickets.png",
                "lines": [
                    "Ahşap masanın kenarında yan yana iki taze karton bilet duruyor: 0017-A ve 0017-B.",
                    "İkisinde de kalkış 00:17, peron PERON 03. Varış yeri kutusunda '«GİTMEDİĞİN YER»' yazılı.",
                    "Biletleri çevirdiğimde arka yüzlerindeki cümle sarı lambanın altında beliriyor: 'Emanet sahibine ulaştığında kapı iki kişiye açılır.'",
                    "Bölüm 01'de tek kişiye kesilen o kapı, Nevin'in zarfı bulunduktan sonra ilk kez iki kişiye açılmış.",
                ],
                "clues": ["clue_c3_two_tickets"],
                "facts": ["fact_c3_two_tickets_arc"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_c3_spur_map",
                "label": "Duvara İğnelenmiş 1966 Kıyı Hattı Haritası",
                "short": "Kıyı Hattı Haritası",
                "x": 1020,
                "y": 620,
                "accent": "amber",
                "prop_image": "images/props/prop_c3_spur_map.png",
                "lines": [
                    "Tezgâhın üstündeki sararmış haritada Peron 1 ve 2 ana demiryoluna uzanıyor; Peron 3 ise güneye kıvrılıp şehrin dışına çıkıyor.",
                    "Kırmızı çizgi önce 'ESKİ MAKAS KULÜBESİ'nden geçiyor, sonra doğrudan denizin içindeki küçük bir noktada bitiyor: 'KIYI FENERİ İSKELESİ'.",
                    "Sağ üst köşede kalın kırmızı bir iptal damgası var: 'İPTAL EDİLDİ · 1967 — GİTMEDİĞİN YER.'",
                    "Peron 3 bir masal ya da hiçlik değilmiş — 1967'de bütçe yüzünden yarım bırakılan gerçek bir kıyı iskelesiymiş.",
                ],
                "clues": ["clue_c3_spur_map"],
                "facts": ["fact_c3_coastal_spur"],
                "sfx": "page_turn",
            },
        ],
        "c3_s05a_clock_tower": [
            {
                "id": "hs_c3_tower_escapement",
                "label": "17. Diş & Saat Kulesi Eşapman Mekanizması",
                "short": "Onarılan 17. Diş",
                "x": 620,
                "y": 540,
                "accent": "amber",
                "is_freed_gear": True,
                "prop_image": "images/props/prop_c3_escapement_pin.png",
                "lines": [
                    "Dev pirinç çarkların ortasında, on yedi yıldır zorlanmaktan yamulmuş olan on yedinci diş Nevin'in kumpası ve ince pirinç eğesiyle yavaşça hizaya geliyor.",
                    "Çarkın arkasındaki iç kasa duvarına ışık tuttuğumda, Rıfat Usta'nın gençliğinde kazıdığı ilk tarih beliriyor: '1966 · 00:17 · R.U.'",
                    "Eşapman pimi yerine oturduğu anda tıkırtı değişiyor — o boğuk takılma yerini tok, sakin, engelsiz bir ritme bırakıyor.",
                    "On yedi yıldır ilk kez mekanizma zorlanmadan bir sonraki dakikaya yürümeye hazır.",
                ],
                "clues": ["clue_c3_escapement_pin"],
                "facts": ["fact_c3_clock_freed", "fact_c3_founding_1966"],
                "memories": ["mem_c3_clock_repaired"],
                "sfx": "clock_tick",
            },
            {
                "id": "hs_c3_tower_moon_dial",
                "label": "Ay Işığıyla Aydınlanan Dev Cam Kadran",
                "short": "Dev Cam Kadran",
                "x": 1020,
                "y": 380,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Buzlu cam kadranın arkasından tüm şehir ve kıyı fenerinin uzak ışığı seçiliyor. Yelkovanın gölgesi tam on yedinci çizginin üstünde titriyor.",
                    "Nevin'in eli çarktan çekildiğinde, bu kule altmış yılın ardından ilk kez sadece mekanik bir saat olarak özgürce akacak.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "brass_chime",
            },
        ],
        "c3_s05b_signal_box": [
            {
                "id": "hs_c3_halit_blueprint",
                "label": "Mimar Halit Bey'in 1966 Mavi Ozalit Planı",
                "short": "1966 Ozalit Planı",
                "x": 1340,
                "y": 620,
                "accent": "cyan",
                "prop_image": "images/props/prop_c3_halit_blueprint.png",
                "lines": [
                    "Rasim Usta'nın eski meşe çekmecesinden çıkardığı koyu mavi ozalit plan gaz lambasının altında hâlâ tertemiz.",
                    "Sağ sütunda Mimar Halit Bey'in kendi el yazısıyla yaptığı saat hesabı duruyor: 'Son Kıyı Vapuru İnişi: 00:05 + Rıhtım Yokuşu: 12 dk = Son Tren Kalkışı: 00:17.'",
                    "Altında tek bir insani not: 'Hiçbir yolcu vapurdan inip kapıda kalmasın.'",
                    "Yıllarca acının ve kaçırılmışlığın sembolü sandığımız o dakika, aslında kimse geride kalmasın diye seçilmiş bir buluşma saatiymiş.",
                ],
                "clues": ["clue_c3_halit_blueprint"],
                "facts": ["fact_c3_ferry_0017", "fact_c3_coastal_spur", "fact_c3_founding_1966"],
                "memories": ["mem_c3_halit_blueprint"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_c3_signal_levers_row",
                "label": "1966 Kırmızı-Demir Makas Kolları",
                "short": "Demir Makas Kolları",
                "x": 520,
                "y": 580,
                "accent": "amber",
                "prop_image": None,
                "lines": [
                    "Zemine cıvatalı ağır dökme demir makas kollarının pirinç plakalarında hâlâ 1966'dan kalma hat numaraları okunuyor: HAT 01, HAT 02, GÜNEY, KIYI.",
                    "Rasim Usta yağdanlığını hiç eksik etmemiş; demirler altmış yıl sonra bile tek bir gıcırtıyla kımıldamaya hazır.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "door_open",
            },
        ],
        "c3_s05c_boarding_platform3": [
            {
                "id": "hs_c3_conductor_log",
                "label": "Vagon Masasındaki Peron 3 Seyir Defteri",
                "short": "Seyir Defteri",
                "x": 1440,
                "y": 635,
                "accent": "amber",
                "prop_image": "images/props/prop_c3_conductor_log.png",
                "lines": [
                    "Bordo kadife koltuğun yanındaki maun masada ince deri ciltli bir seyir defteri açık duruyor.",
                    "Sol sayfada üç farklı kuşağın sessiz izleri alt alta yazılmış: '1966 — Yarım kalan kıyı iskelesi', '17 Yıl Önce — Açılmamış beyaz zarf kaldı', '7 Yıl Önce — Güney geçidi ikiye böldü.'",
                    "Sağ sayfada ise taze mürekkeple bu gecenin satırı beliriyor: 'İki bilet okutuldu. Varış: Kıyı Feneri İskelesi.'",
                    "En altta tek bir cümle: 'Bu tren geçmişe dönmez; yalnızca rayların bittiği yere kadar eşlik eder. Sonrası yolcunun kararıdır.'",
                ],
                "clues": ["clue_c3_conductor_log"],
                "facts": ["fact_c3_platform3_purpose", "fact_c3_coastal_spur"],
                "memories": ["mem_c3_conductor_log"],
                "sfx": "page_turn",
            },
            {
                "id": "hs_c3_carriage_window_fog",
                "label": "Buğulu Vagon Camından Akıp Giden Kıyı Işıkları",
                "short": "Vagon Penceresi",
                "x": 760,
                "y": 460,
                "accent": "cyan",
                "prop_image": None,
                "lines": [
                    "Maun masanın başındaki sıcak abajurun ışığı camda yansıyor; dışarıda sisli gece rayları yavaş yavaş tuzlu deniz ufkuna yaklaşıyor.",
                    "Vagonun hafif salınımı korkutucu değil — yıllardır ertelenmiş bir konuşmayı tamamlamaya yetecek kadar dingin.",
                ],
                "clues": [],
                "facts": [],
                "sfx": "ui_click",
            },
        ],
    }

    ## ------------------------------------------------------------------------
    ## SEZON 1 SONLARI (B1: 3 + B2: 3 + B3: 3 = 9 ÖZGÜN FİNAL)
    ## ------------------------------------------------------------------------
    ENDING_CATALOG = {
        "eylul_yolu": {
            "code": "BÖLÜM 01 · FİNAL 01 · PERON 02",
            "title": "EYLÜL'ÜN YOLU",
            "platform": "Peron 2 — Yaşanmamış İhtimal",
            "summary": "Yedi yıllık 'hiç gelmedi' yanılgısı yüz yüze kırıldı. Geçmiş geri alınmadı, ama iki insan ilk kez aynı geceyi aynı taraftan hatırlayarak istasyondan çıktı.",
            "hook": "Dışarıda şehir saati 00:18'e geçerken, istasyonun kapı üstündeki saat hâlâ 00:17'de duruyor.",
        },
        "kayip_kayit": {
            "code": "BÖLÜM 01 · FİNAL 02 · PERON 01",
            "title": "KAYIP KAYIT",
            "platform": "Peron 1 — Hatırladığın Geçmiş",
            "summary": "Kemal yedi yıllık ihmalini ve asılmamış geçit ilanını saklamayı bıraktı. Belgeler o geceden on yıl önce de aynı 00:17 arızasının yaşandığını ortaya çıkardı.",
            "hook": "Kemal arşivin yedek anahtarını avucuna bıraktı: 'Yedi yıl önceki gece ilk değildi.'",
        },
        "gitmedigin_yer": {
            "code": "BÖLÜM 01 · FİNAL 03 · PERON 03",
            "title": "GİTMEDİĞİN YER",
            "platform": "Peron 3 — Gitmediğin Yer",
            "summary": "Deniz, Arda'nın yakaladığı kayıtsız 00:17 sinyalini Peron 3'ün sonuna kadar takip etti. İstasyonun geçmişi silmediği, yalnızca henüz seçilmemiş ihtimallere kapı açtığı anlaşıldı.",
            "hook": "Gişe makinesi kendiliğinden varış yeri boş bir 00:17 bileti bastı: 'Bölüm 02 — Yırtık Sayfa.'",
        },
    }

    CH02_ENDING_CATALOG = {
        "c2_sahibine_ulasan_zarf": {
            "code": "BÖLÜM 02 · FİNAL 01 · PERON 02",
            "title": "SAHİBİNE ULAŞAN ZARF",
            "platform": "Rıhtım & Peron 2 — Söylenen Veda",
            "summary": "Rıfat Usta'nın on yedi yıldır açılmamış beyaz zarfı sonunda kızı Nevin'e ulaştı. İki insanın yarım kalmış vedası tamamlanırken, kapı üstündeki saat on yedi yıl sonra ilk kez yarım tık ileri oynadı.",
            "hook": "Saat 00:18'e henüz tam geçmedi — bu istasyonda kapanmayı bekleyen son bir hikâye daha var.",
        },
        "c2_kirilan_suskunluk": {
            "code": "BÖLÜM 02 · FİNAL 02 · PERON 01",
            "title": "KIRILAN SUSKUNLUK",
            "platform": "Arşiv & Peron 1 — On Yedinci Diş",
            "summary": "Kemal, on yedi yıl önce yırtılan sayfanın karbon kopyasını ve kendi yedi yıl önceki gerçek raporunu resmî deftere geri işledi. Kuşaklar boyu süren örtbas geleneği sona erdi.",
            "hook": "Saat kasasının iç kapağında istasyonun açılış yılından kalma üçüncü bir 00:17 kazıması belirdi.",
        },
        "c2_ikinci_bilet": {
            "code": "BÖLÜM 02 · FİNAL 03 · PERON 03",
            "title": "İKİNCİ BİLET",
            "platform": "Peron 3 — Boş Vagonun Ötesi",
            "summary": "Deniz ve Arda, 00:17 rezonansının insani kaynağını çözerken Peron 3'teki trenin ışıkları ilk kez iki kişi için yandı. Gişe makinesi yan yana iki boş bilet bastı.",
            "hook": "Biletlerin arkasında tek bir satır belirdi: 'Bölüm 03 — Peron 3'ün Ötesi.'",
        },
    }

    CH03_ENDING_CATALOG = {
        "c3_sabah_treni": {
            "code": "BÖLÜM 03 · SEZON 1 FİNAL 01 · 00:19",
            "title": "SABAH TRENİ",
            "platform": "Şafak Garı — Birlikte Yeni Bir Sayfa",
            "summary": "Kapı üstündeki büyük pirinç saat altmış yılın ardından 00:17'yi geride bırakıp 00:19'a ve gerçek sabaha yürüdü. Deniz ve Eylül artık geçmişten kaçmadan, gişeden iki gerçek gündüz bileti alarak yan yana yeni hayatlarına adım attı.",
            "hook": "Sezon 1 Tamamlandı — Saat artık akıyor; rayların bittiği yerde gerçek hayat başlıyor.",
        },
        "c3_saat_ustasinin_mirasi": {
            "code": "BÖLÜM 03 · SEZON 1 FİNAL 02 · 00:19",
            "title": "SAAT USTASININ MİRASI",
            "platform": "Saat Kulesi & Arşiv — Tamamlanan Defter",
            "summary": "Nevin, babası Rıfat Usta'nın 1966 mekanizmasını kendi elleriyle onarıp serbest bıraktı. Kemal bütün sayfaları dürüstçe onarılmış gar defterini Arda'ya teslim edip huzurla emekli oldu; istasyon ilk kez yalan olmadan gün doğumuna açıldı.",
            "hook": "Sezon 1 Tamamlandı — Altmış yıllık saat kulesi artık her sabah aynı berraklıkla vuruyor.",
        },
        "c3_acik_ufuk": {
            "code": "BÖLÜM 03 · SEZON 1 FİNAL 03 · PERON 03",
            "title": "AÇIK UFUK",
            "platform": "Kıyı Feneri İskelesi — Gitmediğin Yer",
            "summary": "Peron 3'teki gece treni, rayların denize kavuştuğu Kıyı Feneri İskelesi'nde son kez farlarını söndürüp dinlendi. Deniz, Eylül, Arda, Kemal, Nevin ve Rasim Usta açık denize karşı gün doğumunu izlerken istasyon son emanetini huzurla kapattı.",
            "hook": "Sezon 1 Tamamlandı — Bazı trenler seni yalnızca kıyıya kadar taşır; gerisi senin ufkundur.",
        },
    }

    ## ------------------------------------------------------------------------
    ## SAF DURUM YARDIMCILARI (İdempotent, Kırılmaz, Bilgi Sızıntısı Önleyici)
    ## ------------------------------------------------------------------------
    def ms_clamp_rel(val):
        return max(0, min(100, int(val)))

    def ms_rel_label(char_id, val):
        if char_id == "eylul":
            if val < 40:
                return "Mesafeli ve Kırgın"
            if val >= 65:
                return "Açık ve Güvenen"
            return "Temkinli"
        if char_id == "kemal":
            if val < 40:
                return "Savunmada"
            if val >= 65:
                return "Yükü Hafiflemiş"
            return "Tedirgin"
        if char_id == "nevin":
            if val < 40:
                return "Kapalı"
            if val >= 65:
                return "Barışmış ve Açık"
            return "Ölçülü"
        if char_id == "rasim":
            if val < 40:
                return "Suskun"
            if val >= 65:
                return "Gönlü Rahat Dost"
            return "Dingin ve Bilge"
        if val < 40:
            return "Mesafeli"
        if val >= 65:
            return "Ortak Güven"
        return "Meraklı ve İşbirlikçi"

    def ms_clues_for_chapter(ch):
        return [cid for cid in store.clues if CLUE_CATALOG.get(cid, {}).get("chapter", 1) == ch]

    def ms_chapter_label(ch=None):
        c = store.current_chapter if ch is None else ch
        if c >= 3:
            return "Bölüm 03 · 00:19"
        if c == 2:
            return "Bölüm 02 · 00:18"
        return "Bölüm 01 · 00:17"

    def ms_set_scene_meta(scene_id, tag, title):
        store.current_scene_tag = tag
        store.current_scene_title = title
        store.inspect_hints_visible = False
        store.active_inspect_hotspot = None
        store.save_name = ms_chapter_label() + " | " + title
        if scene_id not in store.visited_scenes:
            store.visited_scenes.append(scene_id)
        ms_sync_gallery_from_trigger(scene_id)

    def ms_add_flag(flag_id):
        if flag_id and flag_id not in store.flags:
            store.flags.append(flag_id)

    def ms_has_flag(flag_id):
        return flag_id in store.flags

    def ms_add_fact(fact_id):
        if fact_id and fact_id not in store.known_facts:
            store.known_facts.append(fact_id)

    def ms_knows(fact_id):
        return fact_id in store.known_facts

    def ms_add_memory(mem_id):
        if mem_id and mem_id not in store.memories:
            store.memories.append(mem_id)
        ms_sync_gallery_from_trigger(mem_id)

    def ms_add_clue(clue_id, notify=True):
        if clue_id in CLUE_CATALOG and clue_id not in store.clues:
            store.clues.append(clue_id)
            store.clues_tab = CLUE_CATALOG[clue_id].get("chapter", 1)
            if notify:
                renpy.notify("Bilet & Notlar'a eklendi: " + CLUE_CATALOG[clue_id]["title"])
            return True
        return False

    def ms_has_clue(clue_id):
        return clue_id in store.clues

    def ms_apply_choice(
        choice_id,
        rel_deltas=None,
        add_flags=None,
        add_clues=None,
        add_facts=None,
        set_route=None,
        set_ending=None,
        set_ch02_route=None,
        set_ch02_ending=None,
        set_ch03_route=None,
        set_ch03_ending=None,
    ):
        """İdempotent seçim motoru: aynı `choice_id` asla iki kez uygulanmaz."""
        if choice_id in store.applied_choices:
            return False
        store.applied_choices.append(choice_id)

        if rel_deltas:
            if "eylul" in rel_deltas:
                store.rel_eylul = ms_clamp_rel(store.rel_eylul + rel_deltas["eylul"])
            if "kemal" in rel_deltas:
                store.rel_kemal = ms_clamp_rel(store.rel_kemal + rel_deltas["kemal"])
            if "arda" in rel_deltas:
                store.rel_arda = ms_clamp_rel(store.rel_arda + rel_deltas["arda"])
            if "nevin" in rel_deltas:
                store.rel_nevin = ms_clamp_rel(store.rel_nevin + rel_deltas["nevin"])
            if "rasim" in rel_deltas:
                store.rel_rasim = ms_clamp_rel(store.rel_rasim + rel_deltas["rasim"])

        if add_flags:
            for fl in add_flags:
                ms_add_flag(fl)
        if add_clues:
            for cl in add_clues:
                ms_add_clue(cl)
        if add_facts:
            for fc in add_facts:
                ms_add_fact(fc)
        if set_route:
            store.active_route = set_route
        if set_ending:
            ms_record_ending(set_ending)
        if set_ch02_route:
            store.ch02_route = set_ch02_route
        if set_ch02_ending:
            ms_record_ch02_ending(set_ch02_ending)
        if set_ch03_route:
            store.ch03_route = set_ch03_route
        if set_ch03_ending:
            ms_record_ch03_ending(set_ch03_ending)
        return True

    def ms_inspect_hotspot(scene_id, hotspot_id):
        """Bir inceleme nesnesini idempotent biçimde işler ve detay panelini açar."""
        items = HOTSPOT_CATALOG.get(scene_id, [])
        target = None
        for it in items:
            if it["id"] == hotspot_id:
                target = it
                break
        if target is None:
            return

        first_time = hotspot_id not in store.inspected_hotspots
        if first_time:
            store.inspected_hotspots.append(hotspot_id)
            for cl in target.get("clues", []):
                ms_add_clue(cl, notify=True)
            for fc in target.get("facts", []):
                ms_add_fact(fc)
            for mm in target.get("memories", []):
                ms_add_memory(mm)

        if target.get("sfx"):
            ms_play_sfx(target["sfx"])

        store.active_inspect_hotspot = target
        store.active_inspect_first_time = first_time
        renpy.show_screen("inspect_detail_overlay")

    def ms_record_ending(ending_id):
        store.reached_ending = ending_id
        store.ch01_ending = ending_id
        changed = False
        if ending_id not in persistent.unlocked_endings:
            persistent.unlocked_endings.append(ending_id)
            changed = True
        if store.active_route and store.active_route not in persistent.completed_routes:
            persistent.completed_routes.append(store.active_route)
            changed = True
        if changed and hasattr(renpy, "save_persistent"):
            renpy.save_persistent()

    def ms_record_ch02_ending(ending_id):
        store.ch02_ending = ending_id
        changed = False
        if ending_id not in persistent.unlocked_ch02_endings:
            persistent.unlocked_ch02_endings.append(ending_id)
            changed = True
        if store.ch02_route and store.ch02_route not in persistent.completed_ch02_routes:
            persistent.completed_ch02_routes.append(store.ch02_route)
            changed = True
        if changed and hasattr(renpy, "save_persistent"):
            renpy.save_persistent()

    def ms_record_ch03_ending(ending_id):
        store.ch03_ending = ending_id
        changed = False
        if ending_id not in persistent.unlocked_ch03_endings:
            persistent.unlocked_ch03_endings.append(ending_id)
            changed = True
        if store.ch03_route and store.ch03_route not in persistent.completed_ch03_routes:
            persistent.completed_ch03_routes.append(store.ch03_route)
            changed = True
        if changed and hasattr(renpy, "save_persistent"):
            renpy.save_persistent()

    def ms_prepare_ch02_standalone(from_ending):
        """Ana Menüden doğrudan Bölüm 02 açıldığında tutarlı Bölüm 01 devir durumu hazırlar."""
        store.current_chapter = 2
        store.clues_tab = 2
        store.reached_ending = from_ending
        store.ch01_ending = from_ending
        store.ch02_route = None
        store.ch02_ending = None
        store.rel_nevin = 50
        ms_add_fact("fact_eylul_came")
        ms_add_fact("fact_gate_malfunction")
        ms_add_fact("fact_clock_stopped")
        ms_add_clue("clue_stopped_clock", notify=False)
        if from_ending == "eylul_yolu":
            store.active_route = "eylul"
            store.rel_eylul = 68
            store.rel_kemal = 50
            store.rel_arda = 52
            ms_add_flag("flag_tone_honest")
            ms_add_flag("flag_showed_ticket_eylul")
            ms_add_flag("flag_eylul_trusted")
            ms_add_clue("clue_old_ticket", notify=False)
            ms_add_clue("clue_waiting_room_photo", notify=False)
            ms_add_fact("fact_ticket_platform_2")
            ms_add_fact("fact_station_anomaly")
        elif from_ending == "kayip_kayit":
            store.active_route = "kemal"
            store.rel_eylul = 52
            store.rel_kemal = 64
            store.rel_arda = 54
            ms_add_flag("flag_tone_curious")
            ms_add_flag("flag_kemal_empathy")
            ms_add_flag("flag_kemal_forgiven")
            ms_add_clue("clue_altered_log", notify=False)
            ms_add_clue("clue_unposted_notice", notify=False)
            ms_add_fact("fact_log_tampered")
            ms_add_fact("fact_kemal_confessed")
        else:
            store.active_route = "arda"
            store.rel_eylul = 52
            store.rel_kemal = 48
            store.rel_arda = 68
            ms_add_flag("flag_tone_curious")
            ms_add_flag("flag_arda_allied")
            ms_add_clue("clue_timetable_gap", notify=False)
            ms_add_clue("clue_sensor_echo", notify=False)
            ms_add_fact("fact_no_official_0017")
            ms_add_fact("fact_station_anomaly")
            ms_add_fact("fact_log_tampered")

    def ms_prepare_ch03_standalone(from_ch02_ending):
        """Ana Menüden doğrudan Bölüm 03 açıldığında tutarlı B1+B2 devir durumu hazırlar (0 B3 sızıntısı)."""
        store.current_chapter = 3
        store.clues_tab = 3
        store.ch02_ending = from_ch02_ending
        store.ch03_route = None
        store.ch03_ending = None
        store.rel_rasim = 50
        ms_add_fact("fact_eylul_came")
        ms_add_fact("fact_gate_malfunction")
        ms_add_fact("fact_clock_stopped")
        ms_add_fact("fact_c2_nevin_alive")
        ms_add_fact("fact_c2_rifat_gear")
        ms_add_fact("fact_c2_envelope_owner")
        ms_add_clue("clue_stopped_clock", notify=False)
        ms_add_clue("clue_c2_white_envelope", notify=False)
        if from_ch02_ending == "c2_sahibine_ulasan_zarf":
            store.ch01_ending = "eylul_yolu"
            store.ch02_route = "eylul"
            store.rel_eylul = 70
            store.rel_kemal = 54
            store.rel_arda = 56
            store.rel_nevin = 70
            ms_add_flag("flag_eylul_trusted")
            ms_add_flag("flag_showed_ticket_eylul")
            ms_add_flag("flag_c2_together")
            ms_add_flag("flag_c2_nevin_softened")
            ms_add_clue("clue_c2_nevin_gear", notify=False)
            ms_add_clue("clue_c2_bakery_note", notify=False)
        elif from_ch02_ending == "c2_kirilan_suskunluk":
            store.ch01_ending = "kayip_kayit"
            store.ch02_route = "kemal"
            store.rel_eylul = 58
            store.rel_kemal = 70
            store.rel_arda = 58
            store.rel_nevin = 60
            ms_add_flag("flag_kemal_forgiven")
            ms_add_flag("flag_c2_kemal_redeemed")
            ms_add_clue("clue_c2_torn_carbon", notify=False)
            ms_add_clue("clue_c2_archive_key", notify=False)
            ms_add_fact("fact_c2_chief_coverup")
        else:
            store.ch01_ending = "gitmedigin_yer"
            store.ch02_route = "arda"
            store.rel_eylul = 60
            store.rel_kemal = 52
            store.rel_arda = 72
            store.rel_nevin = 58
            ms_add_flag("flag_arda_allied")
            ms_add_flag("flag_c2_driven")
            ms_add_flag("flag_c2_arda_partner")
            ms_add_clue("clue_c2_relay_drum", notify=False)
            ms_add_fact("fact_c2_manual_override")

    ## ------------------------------------------------------------------------
    ## EKSİK SES DOSYASINA DAYANIKLI SES YÖNETİCİSİ (12 Cue — Sentetik bip YOK)
    ## ------------------------------------------------------------------------
    renpy.music.register_channel(
        "ambient",
        mixer="sfx",
        loop=True,
        stop_on_mute=True,
        tight=False,
        file_prefix="",
        file_suffix="",
        buffer_queue=True,
    )

    AUDIO_FILES = {
        "rain_loop": "audio/rain_loop.ogg",
        "distant_train": "audio/distant_train.ogg",
        "station_ambience": "audio/station_ambience.ogg",
        "clock_tick": "audio/clock_tick.ogg",
        "footsteps": "audio/footsteps.ogg",
        "door_open": "audio/door_open.ogg",
        "station_announcement": "audio/station_announcement.ogg",
        "ambient_theme": "audio/ambient_theme.ogg",
        "mystery_tension": "audio/mystery_tension.ogg",
        "warm_memory": "audio/warm_memory.ogg",
        "morning_harbor": "audio/morning_harbor.ogg",
        "brass_chime": "audio/brass_chime.ogg",
        "sea_waves": "audio/sea_waves.ogg",
        "dawn_piano": "audio/dawn_piano.ogg",
        "ui_click": "audio/ui_click.ogg",
        "page_turn": "audio/page_turn.ogg",
        "puzzle_success": "audio/puzzle_success.ogg",
    }

    def ms_play_music(cue_id, fadein=1.5):
        if cue_id is None:
            renpy.music.stop(channel="music", fadeout=1.2)
            return
        path = AUDIO_FILES.get(cue_id)
        if path and renpy.loadable(path):
            renpy.music.play(path, channel="music", loop=True, fadein=fadein, if_changed=True)

    def ms_play_ambient(cue_id, fadein=1.2):
        if cue_id is None:
            renpy.music.stop(channel="ambient", fadeout=1.0)
            return
        path = AUDIO_FILES.get(cue_id)
        if path and renpy.loadable(path):
            renpy.music.play(path, channel="ambient", loop=True, fadein=fadein, if_changed=True)

    def ms_play_sfx(cue_id):
        path = AUDIO_FILES.get(cue_id)
        if path and renpy.loadable(path):
            renpy.sound.play(path, channel="sound")

    def ms_stop_all_audio(fadeout=0.6):
        renpy.music.stop(channel="music", fadeout=fadeout)
        renpy.music.stop(channel="ambient", fadeout=fadeout)
        renpy.sound.stop(channel="sound")

    def ms_continue_latest():
        try:
            slot = renpy.newest_slot()
            if not slot:
                renpy.notify("Devam edilecek kayıtlı oyun bulunamadı.")
                return False
            renpy.load(slot)
            return True
        except Exception:
            renpy.notify("Son kayıt dosyası bozuk veya uyumsuz; lütfen Kayıt Yükle ekranından başka bir yuva seç.")
            return False

    ## ------------------------------------------------------------------------
    ## SES DOSYALARI LİSANS & ATIF KATALOĞU (17 KAYNAK — OYUN İÇİ KÜNYE EKRANI)
    ## ------------------------------------------------------------------------
    AUDIO_LICENSES_CATALOG = [
        {
            "file": "ambient_theme.ogg",
            "category": "Müzik",
            "title": "Erik Satie — Gymnopédie No. 3",
            "author": "Kevin MacLeod",
            "license": "CC BY 3.0",
            "license_url": "https://creativecommons.org/licenses/by/3.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Kevin_MacLeod_-_Erik_Satie_Gymnopedie_No_3.ogg",
            "modifications": "44.1 kHz Stereo Ogg (-20 LUFS, TP <= -3 dBFS) mastering ve yumuşak geçiş uygulandı.",
        },
        {
            "file": "dawn_piano.ogg",
            "category": "Müzik",
            "title": "Claude Debussy — Première Arabesque",
            "author": "Patrizia Prati (Besteci: Claude Debussy)",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Claude_Debussy_-_Premi%C3%A8re_Arabesque_-_Patrizia_Prati.ogg",
            "modifications": "165 sn şafak piyano döngüsü olarak kırpıldı, 44.1 kHz Stereo (-20 LUFS) dengelendi (CC BY-SA 4.0).",
        },
        {
            "file": "mystery_tension.ogg",
            "category": "Müzik",
            "title": "Erik Satie — Gnossienne No. 3",
            "author": "La Pianista (Besteci: Erik Satie)",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Gnossienne_3_(Satie).ogg",
            "modifications": "44.1 kHz Stereo (-20 LUFS, TP <= -3 dBFS) arşiv/gizem atmosferi için dengelendi.",
        },
        {
            "file": "warm_memory.ogg",
            "category": "Müzik",
            "title": "Frédéric Chopin — Nocturne Op. 9 No. 2",
            "author": "Frank Lévy (Besteci: Frédéric Chopin)",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Chopin_-_Nocturne_No._2_in_E-flat_major,_Op._9_No._2_(Frank_Levy).flac",
            "modifications": "180 sn duygusal piyano döngüsü, 44.1 kHz Stereo (-20 LUFS, TP <= -3 dBFS) mastering uygulandı.",
        },
        {
            "file": "rain_loop.ogg",
            "category": "Ortam",
            "title": "Sound of light rainfall",
            "author": "Mijesty",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Sound_of_light_rainfall.ogg",
            "modifications": "44.1 kHz Stereo (-26.5 LUFS) diyalog dostu ortam dengesi uygulandı (CC BY-SA 4.0).",
        },
        {
            "file": "station_ambience.ogg",
            "category": "Ortam",
            "title": "Gece Yarısı Taş Gar Holü Sakin Ambiyansı",
            "author": "YAMORA Interactive (Özgün Stüdyo Tasarımı)",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": "https://github.com/Kapode-1/gece-yarisi-istasyonundan",
            "modifications": "Boş taş gar holü için 30 sn kesintisiz düşük frekanslı sakin oda uğultusu (-27 LUFS).",
        },
        {
            "file": "morning_harbor.ogg",
            "category": "Ortam",
            "title": "Sabah Rıhtımı Sakin Su ve Esinti (Beach sounds türevi)",
            "author": "Anthropic42 (en.wikipedia) / YAMORA Mastering",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Beach_sounds_South_Carolina.ogg",
            "modifications": "2.4 kHz alçak geçiren sabah rıhtımı filtresi ve 32 sn yumuşak döngü (-26.5 LUFS) uygulandı.",
        },
        {
            "file": "sea_waves.ogg",
            "category": "Ortam",
            "title": "Beach sounds South Carolina",
            "author": "Anthropic42 (en.wikipedia)",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Beach_sounds_South_Carolina.ogg",
            "modifications": "44.1 kHz Stereo (-26.5 LUFS) ortam dengesi ve yumuşak geçiş uygulandı.",
        },
        {
            "file": "station_announcement.ogg",
            "category": "Efekt",
            "title": "Nostaljik 3 Notalı Gar Anons Çanı (G4-B4-D5)",
            "author": "YAMORA Interactive (Özgün Stüdyo Tasarımı)",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": "https://github.com/Kapode-1/gece-yarisi-istasyonundan",
            "modifications": "Sıcak 3 notalı Avrupa gar gongu ve yumuşak taş hol yankısı (-22 LUFS, 4.2 sn).",
        },
        {
            "file": "distant_train.ogg",
            "category": "Efekt",
            "title": "WWS SignallingWhistle",
            "author": "Work With Sounds / Konrad Gutkowski",
            "license": "CC BY 4.0",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:WWS_SignallingWhistle.ogg",
            "modifications": "3.4 sn uzak düdük kesiti, 44.1 kHz Stereo (-20.5 LUFS, TP <= -3 dBFS) dengelendi.",
        },
        {
            "file": "brass_chime.ogg",
            "category": "Efekt",
            "title": "Bytom Margaret church John of Nepomuk bell ringing",
            "author": "Adrian Tync",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Bytom_Margaret_church_John_of_Nepomuk_bell_ringing.ogg",
            "modifications": "5.0 sn çan vuruşu, 44.1 kHz Stereo (-20.5 LUFS) dengelendi (CC BY-SA 4.0).",
        },
        {
            "file": "clock_tick.ogg",
            "category": "Efekt",
            "title": "Clock (tic tac)",
            "author": "Saaabaaato",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Clock_(tic_tac).ogg",
            "modifications": "1.9 sn tık kesiti, 44.1 kHz Stereo (-22 LUFS) dönüştürüldü.",
        },
        {
            "file": "door_open.ogg",
            "category": "Efekt",
            "title": "Door handle creaking",
            "author": "stephan",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Door_handle_creaking.ogg",
            "modifications": "2.7 sn kapı açılış kesiti, 44.1 kHz Stereo (-21 LUFS) dönüştürüldü.",
        },
        {
            "file": "footsteps.ogg",
            "category": "Efekt",
            "title": "Concrete Steps 2",
            "author": "Pwaivers",
            "license": "CC BY-SA 3.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Concrete_Steps_2.ogg",
            "modifications": "2.4 sn adım kesiti, 44.1 kHz Stereo (-22 LUFS) dönüştürüldü (CC BY-SA 3.0).",
        },
        {
            "file": "page_turn.ogg",
            "category": "Efekt",
            "title": "Book paper pages assorted",
            "author": "stephan",
            "license": "Public Domain",
            "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
            "source_url": "https://commons.wikimedia.org/wiki/File:Book_paper_pages_assorted.ogg",
            "modifications": "0.65 sn temiz belge/sayfa çevirme kesiti, 44.1 kHz Stereo (-22 LUFS) dengelendi.",
        },
        {
            "file": "ui_click.ogg",
            "category": "Efekt",
            "title": "Pirinç / Ahşap Arayüz Düğme Tıkı",
            "author": "YAMORA Interactive (Özgün Stüdyo Tasarımı)",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": "https://github.com/Kapode-1/gece-yarisi-istasyonundan",
            "modifications": "0.11 sn sıcak, dokunsal arayüz düğme tıkı (-22 LUFS, 44.1 kHz Stereo).",
        },
        {
            "file": "puzzle_success.ogg",
            "category": "Efekt",
            "title": "Pirinç Mandal Çözülme & Bulmaca Başarı Akoru",
            "author": "YAMORA Interactive (Özgün Stüdyo Tasarımı)",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": "https://github.com/Kapode-1/gece-yarisi-istasyonundan",
            "modifications": "1.85 sn kilit açılış + sıcak pirinç çan akoru (-20 LUFS, 44.1 kHz Stereo).",
        },
    ]

    ## ------------------------------------------------------------------------
    ## HATIRA & CG GALERİSİ (12 SİMGESEL SEZON 1 SAHNESİ — 0 EK GÖRSEL KOTASI)
    ## ------------------------------------------------------------------------
    MEMORY_GALLERY_CATALOG = [
        {
            "id": "cg_b1_rainy_city",
            "chapter": 1,
            "code": "BÖLÜM 01 · 00:14",
            "title": "Yağmurlu Şehir",
            "image": "images/bg/bg_rainy_city.webp",
            "quote": "“Son trenin çoktan kalkmış olması gerekiyordu; ama ıslak raylardan hâlâ bir uğultu geliyordu.”",
            "triggers": ["s01_rainy_city", "s02_station_gate"],
        },
        {
            "id": "cg_b1_eylul_photo",
            "chapter": 1,
            "code": "BÖLÜM 01 · PERON 02",
            "title": "00:14 Damgası ve Eylül",
            "image": "images/bg/bg_platform_2.webp",
            "quote": "“Yedi yıl boyunca hiç gelmediğini sandım. Oysa aynı gecede, birkaç metre ötede kalmışız.”",
            "triggers": ["s05a_old_waiting_hall", "s07a_possibility_eylul", "mem_eylul_photo_note"],
        },
        {
            "id": "cg_b1_archive_ledger",
            "chapter": 1,
            "code": "BÖLÜM 01 · PERON 01",
            "title": "Yirmi Sekiz Dakikalık Fark",
            "image": "images/bg/bg_archive_room.webp",
            "quote": "“Gece defterinde 00:17, sabah raporunda 00:45 — bir suskunluk iki insanın yedi yılını aldı.”",
            "triggers": ["s05b_archive_room", "s07b_possibility_kemal", "mem_altered_timestamp"],
        },
        {
            "id": "cg_b1_platform3",
            "chapter": 1,
            "code": "BÖLÜM 01 · PERON 03",
            "title": "Gitmediğin Yer",
            "image": "images/bg/bg_platform_3.webp",
            "quote": "“Bazı trenler bir yere gitmez; henüz cesaret edemediğin bir ihtimale gider.”",
            "triggers": ["s05c_control_room", "s07c_possibility_arda", "mem_sensor_0014"],
        },
        {
            "id": "cg_b2_morning_harbor",
            "chapter": 2,
            "code": "BÖLÜM 02 · 10:00",
            "title": "00:18'den Sonra",
            "image": "images/bg/bg_c2_morning_city.webp",
            "quote": "“Yağmur dinince şehir sıradan bir yere dönmüş gibiydi — ama garın saati gün ışığında bile ilerlemiyordu.”",
            "triggers": ["c2_s01_morning_after", "c2_s02_daylight_station"],
        },
        {
            "id": "cg_b2_clockmaker_shop",
            "chapter": 2,
            "code": "BÖLÜM 02 · RIHTIM",
            "title": "Rıhtım Atölyesi ve Nevin",
            "image": "images/bg/bg_c2_clockmaker_shop.webp",
            "quote": "“O istasyonun saatini babam kurdu. Ben tamir etmeye gitmem; bırakın 00:17'de dursun.”",
            "triggers": ["c2_s05a_clockmaker_shop", "mem_c2_bent_tooth_17", "mem_c2_ending_letter"],
        },
        {
            "id": "cg_b2_relay_vault",
            "chapter": 2,
            "code": "BÖLÜM 02 · RÖLE ODASI",
            "title": "Bakır Tamburdaki Ses",
            "image": "images/bg/bg_c2_relay_vault.webp",
            "quote": "“İlk 00:17 arızası mekanik bir tesadüf değilmiş; bir babanın kızına son anda ulaşma çabasıymış.”",
            "triggers": ["c2_s05c_relay_vault", "mem_c2_drum_voice", "mem_c2_carbon_truth"],
        },
        {
            "id": "cg_b2_carriage",
            "chapter": 2,
            "code": "BÖLÜM 02 · VAGON İÇİ",
            "title": "Boş Vagonun Masası",
            "image": "images/bg/bg_c2_carriage_interior.webp",
            "quote": "“Sıcak apliklerin altında tek bir açılmamış beyaz zarf: Nevin'e — 00:17.”",
            "triggers": ["c2_s07c_carriage_interior", "mem_c2_carriage_envelope", "mem_c2_ending_departure"],
        },
        {
            "id": "cg_b3_clock_tower",
            "chapter": 3,
            "code": "BÖLÜM 03 · SAAT KULESİ",
            "title": "On Yedinci Dişin Kurtuluşu",
            "image": "images/bg/bg_c3_clock_tower.webp",
            "quote": "“Bunu on yedi yıl sonra düzeltmiyoruz; on yedi yıl sonra ilk kez zorlamadan bırakıyoruz.”",
            "triggers": ["c3_s02_clock_tower_landing", "c3_s05a_clock_tower", "mem_c3_clock_repaired"],
        },
        {
            "id": "cg_b3_signal_box",
            "chapter": 3,
            "code": "BÖLÜM 03 · 1966",
            "title": "Eski Makas Kulübesi",
            "image": "images/bg/bg_c3_signal_box.webp",
            "quote": "“Son kıyı vapuru 00:05, rıhtım yokuşu 12 dakika — kimse kapıda kalmasın diye 00:17.”",
            "triggers": ["c3_s05b_signal_box", "mem_c3_halit_blueprint"],
        },
        {
            "id": "cg_b3_coastal_pier",
            "chapter": 3,
            "code": "BÖLÜM 03 · 00:18",
            "title": "Kıyı Feneri İskelesi",
            "image": "images/bg/bg_c3_coastal_pier.webp",
            "quote": "“Raylar suda biter, evlat; ama tren durdu diye yolculuk bitmez.”",
            "triggers": ["c3_s07a_future_pier", "c3_s07b_founding_echo", "c3_s07c_coastal_terminus", "c3_s08_beyond_the_rails", "mem_c3_brass_token"],
        },
        {
            "id": "cg_b3_dawn_station",
            "chapter": 3,
            "code": "BÖLÜM 03 · 00:19",
            "title": "Şafak Garı",
            "image": "images/bg/bg_c3_dawn_station.webp",
            "quote": "“Doğru cümle söylendiğinde, hiçbir saat sonsuza kadar 00:17'de kalmaz.”",
            "triggers": ["c3_s09_ending_morning_train", "c3_s09_ending_clockmaker_legacy", "mem_c3_ending_morning_train", "mem_c3_ending_legacy"],
        },
    ]

    def ms_unlock_gallery(cg_id):
        if cg_id and cg_id not in persistent.unlocked_memories:
            persistent.unlocked_memories.append(cg_id)
            if hasattr(renpy, "save_persistent"):
                renpy.save_persistent()

    def ms_sync_gallery_from_trigger(trigger_id):
        if not trigger_id:
            return
        for item in MEMORY_GALLERY_CATALOG:
            if trigger_id in item["triggers"]:
                ms_unlock_gallery(item["id"])

    def ms_get_gallery_item(cg_id):
        for item in MEMORY_GALLERY_CATALOG:
            if item["id"] == cg_id:
                return item
        return None

    def ms_audio_pack_status():
        """game/audio/ içindeki 17 .ogg dosyasının canlı yüklenme durumunu döndürür."""
        loaded = 0
        details = []
        for cue_id in sorted(AUDIO_FILES.keys()):
            path = AUDIO_FILES[cue_id]
            present = bool(renpy.loadable(path))
            if present:
                loaded += 1
            details.append((cue_id, path, present))
        return loaded, len(AUDIO_FILES), details

    def ms_puzzle_reset():
        store.puzzle_d0 = 0
        store.puzzle_d1 = 0
        store.puzzle_d2 = 0
        store.puzzle_d3 = 0
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""

    def ms_puzzle_clear_digits():
        store.puzzle_d0 = 0
        store.puzzle_d1 = 0
        store.puzzle_d2 = 0
        store.puzzle_d3 = 0
        store.puzzle_feedback = ""

    def ms_puzzle_step(idx, delta):
        attr = "puzzle_d" + str(idx)
        cur = getattr(store, attr, 0)
        setattr(store, attr, (cur + delta) % 10)
        store.puzzle_feedback = ""
        ms_play_sfx("clock_tick")

    def ms_puzzle_check(target_code):
        entered = "%d%d%d%d" % (store.puzzle_d0, store.puzzle_d1, store.puzzle_d2, store.puzzle_d3)
        if entered == target_code:
            store.puzzle_feedback = "✓ KİLİT AÇILDI!"
            ms_play_sfx("puzzle_success")
            return True
        store.puzzle_attempts = getattr(store, "puzzle_attempts", 0) + 1
        exact = sum(1 for a, b in zip(entered, target_code) if a == b)
        if exact == 0:
            store.puzzle_feedback = "Kilit dönmedi — hiçbir hane yerine oturmadı. (Deneme %d)" % store.puzzle_attempts
        elif exact == 1:
            store.puzzle_feedback = "Kilit dönmedi — 1 hane doğru yerinde tık etti. (Deneme %d)" % store.puzzle_attempts
        else:
            store.puzzle_feedback = "Kilit dönmedi — %d hane doğru yerinde tık etti. (Deneme %d)" % (exact, store.puzzle_attempts)
        return False

    ## --- 1. ÇELİŞKİ & BELGE EŞLEŞTİRME BULMACASI ---
    def ms_match_reset():
        store.puzzle_match_sel = []
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""

    def ms_match_toggle(idx):
        sel = list(store.puzzle_match_sel)
        if idx in sel:
            sel.remove(idx)
        elif len(sel) < 2:
            sel.append(idx)
        else:
            sel = [sel[1], idx]
        store.puzzle_match_sel = sel
        store.puzzle_feedback = ""
        ms_play_sfx("page_turn")

    def ms_match_is_solved(correct_pair):
        return sorted(store.puzzle_match_sel) == sorted(list(correct_pair))

    def ms_match_check(correct_pair):
        if len(store.puzzle_match_sel) < 2:
            store.puzzle_feedback = "Karşılaştırmak için iki ayrı belge kartı seçmelisin."
            return False
        if ms_match_is_solved(correct_pair):
            store.puzzle_feedback = "✓ ÇELİŞKİ DOĞRULANDI!"
            ms_play_sfx("puzzle_success")
            return True
        store.puzzle_attempts = getattr(store, "puzzle_attempts", 0) + 1
        hits = sum(1 for i in store.puzzle_match_sel if i in correct_pair)
        if hits == 1:
            store.puzzle_feedback = "Seçtiğin kartlardan biri doğru, diğeri bu çelişkiyi doğrudan kırmıyor. (Deneme %d)" % store.puzzle_attempts
        else:
            store.puzzle_feedback = "Bu iki kart birbiriyle doğrudan çelişmiyor; tarih ve saatlere tekrar bak. (Deneme %d)" % store.puzzle_attempts
        return False

    ## --- 2. ANALOG SİNYAL & TAMBUR AYARLAYICI BULMACASI ---
    def ms_sig_reset(f=3, p=1, g=2):
        store.puzzle_sig_freq = f
        store.puzzle_sig_phase = p
        store.puzzle_sig_gain = g
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""

    def ms_sig_step(kind, delta):
        attr = "puzzle_sig_" + kind
        cur = getattr(store, attr, 5)
        setattr(store, attr, max(1, min(10, cur + delta)))
        store.puzzle_feedback = ""
        ms_play_sfx("ui_click")

    def ms_sig_lock_pct(tf, tp, tg):
        df = abs(store.puzzle_sig_freq - tf)
        dp = abs(store.puzzle_sig_phase - tp)
        dg = abs(store.puzzle_sig_gain - tg)
        err = df + dp + dg
        return max(8, int(round(100 - err * 9.5)))

    def ms_sig_is_solved(tf, tp, tg):
        return (
            abs(store.puzzle_sig_freq - tf) <= 0
            and abs(store.puzzle_sig_phase - tp) <= 0
            and abs(store.puzzle_sig_gain - tg) <= 0
        )

    def ms_sig_check(tf, tp, tg):
        if ms_sig_is_solved(tf, tp, tg):
            store.puzzle_feedback = "✓ SİNYAL KİLİTLENDİ — NET KAYIT ÇÖZÜLDÜ!"
            ms_play_sfx("puzzle_success")
            return True
        store.puzzle_attempts = getattr(store, "puzzle_attempts", 0) + 1
        hints = []
        if store.puzzle_sig_freq != tf:
            hints.append("Frekans " + ("daha yüksek" if store.puzzle_sig_freq < tf else "daha düşük"))
        if store.puzzle_sig_phase != tp:
            hints.append("Faz " + ("ileri" if store.puzzle_sig_phase < tp else "geri"))
        if store.puzzle_sig_gain != tg:
            hints.append("Kazanç " + ("artırılmalı" if store.puzzle_sig_gain < tg else "kısılmalı"))
        store.puzzle_feedback = "Parazit sürüyor: " + " · ".join(hints) + (" (Deneme %d)" % store.puzzle_attempts)
        return False

    ## --- 3. 60 DİŞLİ PİRİNÇ ÇARK & EŞAPMAN HİZALAMA BULMACASI ---
    def ms_gear_reset(start_tooth=4, start_pin=0):
        store.puzzle_gear_tooth = start_tooth
        store.puzzle_gear_pin = start_pin
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""

    def ms_gear_step(delta):
        store.puzzle_gear_tooth = (store.puzzle_gear_tooth + delta) % 60
        store.puzzle_feedback = ""
        ms_play_sfx("clock_tick")

    def ms_gear_set_pin(val):
        store.puzzle_gear_pin = val
        store.puzzle_feedback = ""
        ms_play_sfx("ui_click")

    def ms_gear_is_solved(target_tooth, target_pin):
        return store.puzzle_gear_tooth == target_tooth and store.puzzle_gear_pin == target_pin

    def ms_gear_check(target_tooth, target_pin):
        if ms_gear_is_solved(target_tooth, target_pin):
            store.puzzle_feedback = "✓ 17. DİŞ VE EŞAPMAN KUSURSUZ HİZALANDI!"
            ms_play_sfx("puzzle_success")
            return True
        store.puzzle_attempts = getattr(store, "puzzle_attempts", 0) + 1
        if store.puzzle_gear_tooth != target_tooth:
            diff = (target_tooth - store.puzzle_gear_tooth) % 60
            direction = "saat yönünde" if diff <= 30 else "saat yönünün tersinde"
            store.puzzle_feedback = "Çark henüz takılı dişe oturmadı — merceği %s kaydır. (Deneme %d)" % (direction, store.puzzle_attempts)
        else:
            store.puzzle_feedback = "17. diş hizada ama kumpas / eşapman pimi henüz doğru konumda değil. (Deneme %d)" % store.puzzle_attempts
        return False

    ## --- 4. 1966 MAKAS KULÜBESİ DEMİR KOL DİZİSİ BULMACASI ---
    def ms_lever_reset():
        store.puzzle_levers = [False, False, False, False]
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""

    def ms_lever_toggle(idx):
        arr = list(store.puzzle_levers)
        arr[idx] = not arr[idx]
        store.puzzle_levers = arr
        store.puzzle_feedback = ""
        ms_play_sfx("door_open")

    def ms_lever_is_solved(target_states):
        return list(store.puzzle_levers) == list(target_states)

    def ms_lever_check(target_states):
        if ms_lever_is_solved(target_states):
            store.puzzle_feedback = "✓ KIYI HATTI MAKASI AÇILDI — PERON 3 GÜVENLİ!"
            ms_play_sfx("puzzle_success")
            return True
        store.puzzle_attempts = getattr(store, "puzzle_attempts", 0) + 1
        ok = sum(1 for a, b in zip(store.puzzle_levers, target_states) if a == b)
        store.puzzle_feedback = "Ray kilidi henüz oturmadı — 4 koldan %d tanesi 1966 planına uygun. (Deneme %d)" % (ok, store.puzzle_attempts)
        return False
