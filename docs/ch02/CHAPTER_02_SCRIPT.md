# GECE YARISI İSTASYONUNDAN — BÖLÜM 02 TAM SENARYO METNİ (FAZ 2)
## BÖLÜM 02: `00:18 / YIRTIK SAYFA`

**Kapsam:** Ortak Açılış (Sahne 01–04, Bölüm 01'in 3 finalinden devralınan girişlerle), 3 Özgün Araştırma Rotası (`05A+07A`, `05B+07B`, `05C+07C`), Ortak Gizem Eşiği (Sahne 06), Karar Eşiği (Sahne 08) ve 3 Tamamen Özgün Bölüm 02 Finali (`09A`, `09B`, `09C`).  
**Kanon Güvencesi:** 0 klişe (ölüm/hayalet/rüya/koma/zihin oyunu yok); istasyon geçmişi değiştirmez; tüm 3 rotada Nevin'in yaşadığı ve `00:17` kilidinin 17 yıl önce Rıfat Usta'nın yarım kalan vedasıyla başladığı somut kanıtlarla açılır.

---

## ORTAK AÇILIŞ (SAHNE 01–04)

### SAHNE 01 — `c2_s01_morning_after` — 00:18'den Sonra
- **Mekân:** `bg c2_morning_city` (Serin sabah sisi, dinen yağmur, rıhtım fırını önü)
- **Atmosfer:** `fx morning_sunbeams`, `fx golden_motes`, `morning_harbor.ogg`
- **Bölüm 01 Devir Varyasyonları:**
  - `ch01_ending == "eylul_yolu"`: Deniz ve Eylül sabah 10:00'da eski fırının önünde iki şekersiz kahveyle buluşur; Eylül ceket cebinden fırın masasına bırakılmış eski bir kartvizit uzatır (*Rıfat Usta Saat & Cilt — Yeni İşletmeci: N. A.*) ve Arda'nın bıraktığı kısa mesaj ikisini istasyona çağırır.
  - `ch01_ending == "kayip_kayit"`: Deniz sabaha Kemal'in verdiği arşiv anahtarı ve asılmamış geçit ilanıyla çıkar; Eylül'le rıhtım fırınında buluşup yedi yıl önceki gerçeği belgeyle teslim eder. Eylül kâğıdı elinde tutarken anahtarın sapındaki `R.U. 17` kazımasını fark eder.
  - `ch01_ending == "gitmedigin_yer"`: Deniz elinde varış yeri boş `00:17 / PERON 03` biletiyle sabahın ilk ışığında vagondan geri çekilmiştir. Eylül'le buluşup dün gece öğrendiğini paylaşırken Arda yanlarına gelir: gündüz vakti bile kontrol konsolu `00:17` sinyali üretmektedir ve vagonun masasında hâlâ açılmamış beyaz bir zarf vardır.
- **Ton Seçimi (`c2_01_stay_present` / `c2_01_follow_clock`):** Deniz'in sabah güneşi karşısındaki tutumu.

### SAHNE 02 — `c2_s02_daylight_station` — Gündüz Garı *(Inspect #1)*
- **Mekân:** `bg c2_daylight_gate` (Gündüz ışığında sessiz istasyon holü; ama kapı üstündeki saat hâlâ `00:17`!)
- **İnceleme Noktaları (3 Kodla Çizilmiş Kanıt):**
  1. `hs_c2_bakery_note` → `clue_c2_bakery_note` (*Rıhtım Fırını Peçete Notu & Saatçi Kartı*) + `fact_c2_bakery_address`
  2. `hs_c2_archive_key` → `clue_c2_archive_key` (*Kazımalı Pirinç Anahtar — R.U. 17*) + `fact_c2_key_initials`
  3. `hs_c2_station_seal` → `clue_c2_station_seal` (*Eski Gar Şefi Mühür İzi*) + `fact_c2_chief_seal`
- **Diyalog:** Kemal gündüz nöbetini devretmemiştir; Deniz'in incelediği nesnelere göre koşullu diyaloglar açılır (0 bilgi sızıntısı).

### SAHNE 03 — `c2_s03_the_torn_edge` — Yırtık Kenar *(İlk Kritik Karar)*
- **Mekân:** `bg waiting_hall` + `fx dusk_amber` (Alacakaranlık geçişi)
- **Karakterler:** Deniz, Eylül, Kemal, Arda — dört karakter ilk kez aynı çemberde buluşur.
- **Dramatik Gerilim:** 17 yıl önce defterden yırtılan sayfa açılır. Kemal *"O kapıyı açmayın"* der; Arda gündüz saatinde konsolun tekrar `00:17` yazdığını söyler; Eylül ise Deniz'e bakar: *"Dün gece yedi yılı zor kapattık. Bu istasyon seni yine benden uzağa mı çekecek?"*
- **Kritik Seçim:** `c2_03_promise_eylul` (`eylul +8`), `c2_03_press_kemal` (`kemal -6, arda +5`), `c2_03_balance_both` (`eylul +3, kemal +4`).

### SAHNE 04 — `c2_s04_three_leads` — Üç İz *(Büyük 3 Rota Seçimi)*
- **Mekân:** `bg waiting_hall` + `fx dusk_amber`
- **Üç Araştırma Yönü:**
  - **Rota A (`ch02_route = "eylul"`):** Eylül ile birlikte Rıhtım Sokak No: 17'deki eski saatçi/cilt atölyesine git (*"Kayıp yazılan yolcu hâlâ burada mı?"*).
  - **Rota B (`ch02_route = "kemal"`):** Kemal ile Arşiv Odası'ndaki kilitli alt rafı `R.U. 17` anahtarıyla aç (*"Yırtık sayfanın arkasında ne saklanıyor?"*).
  - **Rota C (`ch02_route = "arda"`):** Arda ile Güney Geçidi'nin altındaki şebekesiz Röle Odası'na in (*"00:17 mekanizması nasıl tetiklendi?"*).

---

## ÜÇ ÖZGÜN ARAŞTIRMA ROTASI

### ROTA A — EYLÜL & NEVİN (PERON 2 EKSENİ)
- **`c2_s05a_clockmaker_shop` (Rıhtım Atölyesi):** `bg c2_clockmaker_shop` + `nevin` portresi. Deniz ve Eylül 55 yaşındaki saat/cilt ustası Nevin'le tanışır. **Inspect (`hs_c2_nevin_bench`)** → `clue_c2_nevin_gear` (*17. Dişi Yamulmuş Pirinç Çark*). Nevin 17 yıl önce kaybolmadığını, Peron 3'te trene binmeyip sabah otobüsüyle gittiğini itiraf eder (`fact_c2_nevin_alive`, `fact_c2_rifat_gear`).
- **`c2_s07a_possibility_nevin` (Peron 2 — Söylenen Veda):** Nevin 17 yıl sonra ilk kez istasyona girer. Peron 2'deki gümüş-camgöbeği sisin içinde babası Rıfat Usta'nın geçidi açıp kızına yetiştiği yaşanmamış ihtimal belirir — ama o ihtimalde bile Nevin birkaç gün sonra yine kendi hayatını kurmak için gitmek zorundadır. Nevin babasının öfkeli değil, yalnızca geç kalmış olduğunu görür. Açılmamış beyaz zarfın izi kesinleşir (`clue_c2_white_envelope`, `fact_c2_envelope_owner`).

### ROTA B — KEMAL (PERON 1 EKSENİ)
- **`c2_s05b_lower_archive` (Kilitli Alt Raf):** `bg archive_room` + `fx amber_aura`. `R.U. 17` anahtarıyla alt çekmece açılır. **Inspect (`hs_c2_torn_carbon`)** → `clue_c2_torn_carbon` (*Mavi Karbon Kopya — 17 Yıl Önce*). Nevin'in arka kapıdan çıktığı, Rıfat Usta'nın geçidi elle tutarken kilidi yamulttuğu ve eski gar şefinin sayfayı yırttırdığı belgelenir (`fact_c2_nevin_alive`, `fact_c2_rifat_gear`, `fact_c2_chief_coverup`).
- **`c2_s07b_clockwork_room` (Peron 1 — On Yedinci Diş):** `bg platform_1` + canlı dönen/takılan dev pirinç çarklar (`fx clockwork_gears`). Kemal gençliğinde eski şefin örtbasına sustuğu ilk geceyi görür — susmayı orada öğrenmiştir. Bu kez susmaz: Rıfat Usta'nın 17 yıldır emanet kutusunda duran gerçek **açılmamış beyaz zarfını** çıkarıp Deniz'e verir (`clue_c2_white_envelope`, `fact_c2_envelope_owner`).

### ROTA C — ARDA (PERON 3 EKSENİ)
- **`c2_s05c_relay_vault` (Güney Geçidi Röle Odası):** `bg c2_relay_vault`. Arda ile istasyonun altındaki taş röle mahzenine inilir. **Inspect (`hs_c2_relay_drum`)** → `clue_c2_relay_drum` (*00:17 El Müdahalesi & Bakır Anons Tamburu*). Arızanın teknik kaza değil, 17 yıl önce `00:15`'te bir babanın el müdahalesi olduğu ve bakır tamburda *“Nevin! Bekle, zarf...”* sesinin kaldığı anlaşılır (`fact_c2_rifat_gear`, `fact_c2_manual_override`).
- **`c2_s07c_carriage_interior` (Peron 3 — Boş Vagonun Masası):** `bg c2_carriage_interior` + `fx train_headlights`. Deniz ve Arda ilk kez Peron 3 vagonunun içine adım atar. Sağ pencere masasında duran **açılmamış beyaz zarf** (`clue_c2_white_envelope`) alınır: üstünde *"Nevin'e — 00:17"* yazar. Arda rıhtım esnaf kaydından Nevin'in hâlâ birkaç sokak ötede yaşadığını doğrular (`fact_c2_nevin_alive`, `fact_c2_envelope_owner`).

---

## ORTAK GİZEM EŞİĞİ, KARAR EŞİĞİ VE ÜÇ ÖZGÜN FİNAL

- **`c2_s06_second_chime` (İkinci Çan — 00:17):** Saat `00:17`'yi vururken gar boyunca tek bir ağır pirinç çan sesi yankılanır. Üç rotada farklı ipuçları ve yönler açılır.
- **`c2_s08_the_envelope` (Açılmamış Zarf):** Üç peronun kesişiminde (`bg last_train`) son karar verilir:
  - **Final 01 (`c2_s09_ending_letter` — SAHİBİNE ULAŞAN ZARF):** Zarf Nevin'e bizzat teslim edilir; kodla çizilmiş **açılmış veda mektubu** (`prop_c2_letter_open.png`) ekranda okunur. 17 yıllık ağırlık iner; kapı üstündeki saat ilk kez `00:17`'den yarım tık ileri oynar ama tam geçmez.
  - **Final 02 (`c2_s09_ending_clock` — KIRILAN SUSKUNLUK):** Kemal karbon kopyayı ve kendi 7 yıl önceki raporunu resmî deftere geri işler. Saat kasasının iç kapağında istasyonun kuruluş yılından kalma üçüncü bir `00:17` tarihi bulunur.
  - **Final 03 (`c2_s09_ending_departure` — İKİNCİ BİLET):** Peron 3 vagonu ilk kez iki kişi için aydınlanır; gişe makinesi iki adet boş `00:17` bileti basar. Bölüm 03 (*Peron 3'ün Ötesi*) için kapı aralanır.
