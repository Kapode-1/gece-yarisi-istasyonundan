# GECE YARISI İSTASYONUNDAN — BÖLÜM 03 TAM SENARYO (CHAPTER_03_SCRIPT.md)

**Bölüm Adı:** `00:19 — PERON 3'ÜN ÖTESİ` *(Sezon 1 Finali)*  
**Hedef:** Tek rota 18–25 dakika · ~195–225 anlamlı anlatı/diyalog/inceleme birimi  
**Kanon:** Sıfır klişe · 1966 kuruluş sırrı (`00:05` vapuru + 12 dk = `00:17`, iptal edilen Kıyı Feneri İskelesi hattı) · Saat `00:17 → 00:18 → 00:19` serbest kalışı  
**Bağlantı:** Bölüm 02'nin tüm 3 finalinden (`c2_sahibine_ulasan_zarf`, `c2_kirilan_suskunluk`, `c2_ikinci_bilet`) kesintisiz devir + Ana Menüden bağımsız başlangıç

---

## SAHNE 01 — `c3_s01_half_past_seventeen` (`22:50 / İSTASYON ÖNÜ — 00:17 BUÇUK`)
- **Atmosfer:** Yağmur sonrası serin gece, kapı üstündeki saat 17 yıl sonra ilk kez `00:17`'nin yarım çizgi ötesinde titriyor.
- **3 B2 Final Devri:**
  - *`c2_sahibine_ulasan_zarf` (Final 04):* Nevin elinde küçük ahşap saatçi alet çantasıyla ilk kez kendi isteğiyle istasyon kapısında. "Babamın saatini on yedi yıl sonra zorlamadan bırakmaya geldim."
  - *`c2_kirilan_suskunluk` (Final 05):* Kemal elinde `1966 · 00:17` iç kasa kopyasıyla. "Rıfat Usta'dan bile önce bu saat garın açıldığı gece 00:17'ye vurulmuş."
  - *`c2_ikinci_bilet` (Final 06):* Deniz ve Arda yan yana iki boş `00:17 / PERON 03` biletiyle kapıda; sabah Nevin'e zarf ulaştırıldıktan sonra biletlerin arkasındaki harita belirginleşmiş.
- **İlk 60 Saniye Kancası:** Kapı üstündeki saatten boğuk değil, ilk kez **berrak bir pirinç çark sesi** gelir; yelkovan `00:18` çizgisine milim kala yeniden duraksar. Saat kulesinin dar merdiven kapısı on yıllar sonra ilk kez aralıktır.

## SAHNE 02 — `c3_s02_clock_tower_landing` (`23:10 / KULE EŞİĞİ` — Inspect #1)
- **Mekân:** Saat Kulesi alt sahanlığı (`bg_c3_clock_tower`).
- **3 Gerçek İnceleme Nesnesi:**
  1. `hs_c3_founding_plaque` → **1966 Kuruluş Plaketi (`00:17`)** (`clue_c3_founding_plaque`, `fact_c3_founding_1966`)
  2. `hs_c3_two_tickets` → **İki Boş Peron 3 Bileti** (`clue_c3_two_tickets`, `fact_c3_two_tickets_arc`)
  3. `hs_c3_spur_map` → **İptal Edilen Kıyı Hattı Haritası (1967)** (`clue_c3_spur_map`, `fact_c3_coastal_spur`)
- **Diyalog Tutarlılığı:** İncelenen nesnelere göre Deniz, Arda ve Kemal 1966 kuruluşunu, iki biletin arka satırını ve Peron 3'ün iptal edilen kıyı feneri hattını yalnızca **oyuncu gerçekten incelediyse** dile getirir.

## SAHNE 03 — `c3_s03_the_five_at_midnight` (`23:40 / ANA BEKLEME SALONU — GECE YARISINA YİRMİ KALA`)
- **Beş Karakter Bir Arada:** Deniz, Eylül, Kemal, Arda ve Nevin ilk ve tek kez aynı uzun ahşap bankların çevresinde oturur. Arda gişenin arkasından beş karton bardak sıcak demli çay getirir.
- **İnsani Sıcaklık:** Kemal Nevin'den 17 yıl gecikmiş sade, abartısız özrünü diler; Nevin affetmenin bir günde olmadığını ama aynı çay masasında oturabildiklerini söyler.
- **Kritik Duygusal Karar #1:** Deniz, saatler `00:18`'e yaklaşırken bu geceyi ne için bitirmek istediğini seçer:
  - *"Eylül'le ve kendimle yeni bir sabah kurmak için."* (`rel_eylul +8`, `flag_c3_choose_future`)
  - *"Rıfat Usta'nın ve Kemal Bey'in 60 yıllık emanetini tam kapatmak için."* (`rel_kemal +6, rel_nevin +6`, `flag_c3_honor_legacy`)
  - *"Peron 3'ün nereye çıktığını kendi gözümle görüp bu sırrı bitirmek için."* (`rel_arda +8`, `flag_c3_seek_horizon`)

## SAHNE 04 — `c3_s04_last_departure_choice` (`23:58 / ÜÇ PERON EŞİĞİ — SON MAKAS`)
- **Büyük 3 Rota Dallanması (`ch03_route`):**
  - **Rota A (`tower`) — Saat Kulesi (Nevin & Kemal):** Yukarı çıkıp bükülmüş 17. dişi onarmak ve mekanizmayı serbest bırakmak.
  - **Rota B (`signal`) — Eski Makas Kulübesi (Kemal & Arda):** Üçüncü hattın sonundaki kulübeye yürüyüp emekli makas şefi Rasim Usta'dan 1966 planlarını dinlemek.
  - **Rota C (`train`) — Peron 3 Vagonu (Eylül & Arda):** İki boş `00:17` bileti kullanıp kapısı açık trene binmek ve rayların bittiği yere gitmek.

## ROTA A — SAAT KULESİ (`c3_s05a_clock_tower` & `c3_s07a_future_pier`)
- **05A (`Saat Kulesi`):** Nevin dev pirinç çarkların başında alet çantasını açar. **Inspect:** `hs_c3_tower_escapement` (`clue_c3_escapement_pin`). İç kasada `1966 · 00:17` kazıması ve Rıfat Usta'nın el notu bulunur. Nevin yamulmuş 17. dişi ince pirinç eğesi ve kumpasla sabırla düzeltir; Kemal ömründe ilk kez kaçmadan yanında durur.
- **07A (`İhtimal: Kıyı Fenerinde Sabah`):** `00:18` vuruşundan sonra Deniz, Eylül ve Nevin sisli kıyı hattından Kıyı Feneri İskelesi'ne yürür; Rasim Usta feneriyle karşılar. İskelede sis bir an aralanır: geçmişten değil **gelecekten** sade, masalsız bir ihtimal görünür — yağmurlu bir başka sabah, Deniz ve Eylül yorgun ama aynı masada, kaçmadan birbirini dinliyor.

## ROTA B — ESKİ MAKAS KULÜBESİ (`c3_s05b_signal_box` & `c3_s07b_founding_echo`)
- **05B (`Eski Makas Kulübesi`):** Kemal ve Arda ile sarmaşıklı taş kulübeye varılır. 70 yaşındaki **Rasim Usta** çay demlerken onları karşılar. **Inspect:** `hs_c3_halit_blueprint` (`clue_c3_halit_blueprint`). `00:05` vapuru + 12 dk yokuş = `00:17` gerçeği ve 1967 bütçe kesintisiyle iptal edilen Kıyı Feneri İskelesi hattı belgelenir.
- **07B (`İhtimal: 1966 Açılış Gecesi`):** Rasim Usta 50 yıldır kilitli duran 3 numaralı demir makas kolunu indirir. Kıyı iskelesinde 1966 açılış gecesinin kısa, sıcak bir yankısı belirir: Mimar Halit Bey ve genç Rıfat Usta ilk `00:17` yolcularını beklemektedir. İstasyonun hiçbir zaman bir tuzak değil, bir *buluşma köprüsü* olarak kurulduğu görülür.

## ROTA C — HAREKET EDEN VAGON (`c3_s05c_boarding_platform3` & `c3_s07c_coastal_terminus`)
- **05C (`Hareket Eden Vagon`):** Deniz, Eylül ve Arda iki boş `00:17` bileti gişeden geçirir. Peron 3'teki tren sarsıntısız, neredeyse sessizce hareket eder; pencereden şehrin ışıkları yavaşça kıyı sisine karışır. **Inspect:** `hs_c3_conductor_log` (`clue_c3_conductor_log`) — 1966, 17 yıl önce ve 7 yıl öncesine ait üç sessiz satır; dördüncü satır boş. Eylül ve Deniz 7 yıl sonra ilk kez bir trenin içinde korkmadan yan yana oturur.
- **07C (`İhtimal: Rayların Bittiği Yer`):** Tren rayların deniz kenarında bittiği yarım kalmış taş iskelede durur. Kapı açılır, tuzlu deniz havası içeri dolar. Rasim Usta feneriyle karşılar; Arda'nın osiloskobu ilk kez sıfıra oturup susar — istasyonun son yarım kalmış yolculuğu tamamlanmıştır.

## SAHNE 06 — `c3_s06_zero_eighteen` (`00:18 / İLK TAM VURUŞ`)
- Canlı kod-animasyonlu **`clock_release_modal`** ekranı açılır: büyük pirinç saatin yelkovanı `00:17`'de son kez titrer, 17. dişten kurtulur ve tok bir pirinç çanla **`00:18`** çizgisine oturur! Üç rotada (Saat Kulesi / Makas Kulübesi / Hareket Eden Vagon) farklı yankılarla yaşanır.

## SAHNE 08 — `c3_s08_beyond_the_rails` (`00:18 / KIYI FENERİ İSKELESİ — RAYLARIN ÖTESİ`)
- Altı karakter (Deniz, Eylül, Kemal, Arda, Nevin, Rasim Usta) şafak sökerken Kıyı Feneri İskelesi'nde buluşur. Rasim Usta 1966 kuruluşundan sakladığı **Pirinç Kuruluş Jetonunu** (`clue_c3_brass_token`) Deniz'in avucuna bırakır.
- Oyuncu **Sezon 1'in nihai kapanışını** (Final 07 / Final 08 / Final 09) seçer.

## SAHNE 09 — ÜÇ ÖZGÜN SEZON 1 FİNALİ (`09A`, `09B`, `09C`)
- **09A — `SABAH TRENİ` (`c3_sabah_treni`):** Gün doğumu garında saat `00:19`'a geçip normal zamana akar. Deniz ve Eylül gişeden iki gerçek sabah bileti alır — kaçmak için değil, birlikte yeni bir yola çıkmak için.
- **09B — `SAAT USTASININ MİRASI` (`c3_saat_ustasinin_mirasi`):** Nevin babasının saatini tamamen serbest bırakır; Kemal tüm sayfaları onarılmış defteri Arda'ya devredip huzurla emekli olur. İstasyon güneş ışığına açılır.
- **09C — `AÇIK UFUK` (`c3_acik_ufuk`):** Peron 3'teki tren Kıyı Feneri İskelesi'nde son kez farlarını söndürüp dinlenir; altı karakter deniz fenerinin altında şafağı izler ve Sezon 1'in tüm karakterleri için sıcak, gerçekçi epilogla perde iner.
