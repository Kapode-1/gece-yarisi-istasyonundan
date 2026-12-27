# GECE YARISI İSTASYONUNDAN — BÖLÜM 02 BRANCHING MAP (DALLANMA VE İPUCU HARİTASI)

**Proje:** Gece Yarısı İstasyonundan (*The Midnight Station*)  
**Kapsam:** Bölüm 02 — `00:18 / Yırtık Sayfa`  
**Faz:** Faz 1 — Hikâye ve Mimari

---

## 1. Bölüm 01 → Bölüm 02 Devir ve Üç Rota Dallanma Grafiği

```mermaid
flowchart TD
    CH1A["Bölüm 01 Final A: Eylül'ün Yolu"] --> C2S01["Sahne 01: 00:18'den Sonra (3 Devir Varyantlı Ortak Açılış)"]
    CH1B["Bölüm 01 Final B: Kayıp Kayıt"] --> C2S01
    CH1C["Bölüm 01 Final C: Gitmediğin Yer"] --> C2S01

    C2S01 --> C2S02["Sahne 02: Gündüz Garı (Inspect: Peçete Notu, Arşiv Anahtarı, Eski Şef Mührü)"]
    C2S02 --> C2S03["Sahne 03: Yırtık Kenar (4 Karakterin Kesişimi + İlk Büyük Duygusal Karar)"]
    C2S03 --> C2S04["Sahne 04: Üç İz (Büyük Rota Seçimi)"]

    C2S04 -->|"Rota A: Eylül ile Rıhtım Atölyesine Git"| C2S05A["Sahne 05A: Rıhtım Atölyesi (Nevin ile Tanışma + Inspect: Tezgâh & Dişli)"]
    C2S04 -->|"Rota B: Kemal ile Arşiv Alt Rafını Aç"| C2S05B["Sahne 05B: Kilitli Alt Raf (Inspect: Yırtık Sayfa Karbon Kopyası)"]
    C2S04 -->|"Rota C: Arda ile Röle Odasına İn"| C2S05C["Sahne 05C: Güney Geçidi Röle Odası (Inspect: Anons Tamburu & Devre Şeması)"]

    C2S05A --> C2S06["Sahne 06: İkinci Çan 00:17 (Ortak Gizem Eşiği — 3 Dinamik Rota Varyasyonu)"]
    C2S05B --> C2S06
    C2S05C --> C2S06

    C2S06 -->|"ch02_route = eylul"| C2S07A["Sahne 07A: İhtimal / Peron 2 (Söylenen Veda — Nevin & Rıfat Usta)"]
    C2S06 -->|"ch02_route = kemal"| C2S07B["Sahne 07B: İhtimal / Peron 1 (On Yedinci Diş — Eski Şefin Örtbası)"]
    C2S06 -->|"ch02_route = arda"| C2S07C["Sahne 07C: İhtimal / Peron 3 (Boş Vagonun Masası — Beyaz Zarf)"]

    C2S07A --> C2S08["Sahne 08: Açılmamış Zarf (Bölüm 02 Final Karar Eşiği)"]
    C2S07B --> C2S08
    C2S07C --> C2S08

    C2S08 -->|"Zarfı Nevin'e Bizzat Teslim Et"| C2S09A["Sahne 09A: FİNAL 01 — SAHİBİNE ULAŞAN ZARF"]
    C2S08 -->|"17 Yıllık Defteri ve Dişliyi Resmî Kayda İşle"| C2S09B["Sahne 09B: FİNAL 02 — KIRILAN SUSKUNLUK"]
    C2S08 -->|"Peron 3'teki İkinci Boş Biletin Peşine Düş"| C2S09C["Sahne 09C: FİNAL 03 — İKİNCİ BİLET"]
```

---

## 2. Rota Başına Özgün Sahne ve Kanıt Garantisi

Her ana rotada ortak çerçevenin yanında **3 tamamen özgün dramatik sahne** (2 orta/doruk sahnesi + 1 özgün final) bulunur:

| Rota | Ana Eksen | Özgün Sahne 1 | Özgün Sahne 2 (İhtimal) | Özgün Final | Bölüm 02 Ana Gerçeğine Ulaşma Biçimi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Rota A — Eylül & Nevin** (`eylul`) | Peron 2 (*Yaşanmamış İhtimal*) | `c2_s05a_clockmaker_shop` (Rıhtım Atölyesi) | `c2_s07a_possibility_nevin` (Söylenen Veda) | `c2_s09_ending_letter` (*SAHİBİNE ULAŞAN ZARF*) | Nevin'le yüz yüze tanışma; 17 yıl önce kaybolmadığını ve Peron 3'ten yürüyüp çıktığını kendi ağzından dinleme |
| **Rota B — Kemal** (`kemal`) | Peron 1 (*Hatırladığın Geçmiş*) | `c2_s05b_lower_archive` (Kilitli Alt Raf) | `c2_s07b_clockwork_room` (On Yedinci Diş) | `c2_s09_ending_clock` (*KIRILAN SUSKUNLUK*) | Yırtık sayfanın karbon kopyası, Rıfat Usta'nın istifa tutanağı ve 17. dakikada yamulmuş pirinç dişli belgesi |
| **Rota C — Arda** (`arda`) | Peron 3 (*Gitmediğin Yer*) | `c2_s05c_relay_vault` (Röle Odası) | `c2_s07c_carriage_interior` (Boş Vagonun Masası) | `c2_s09_ending_departure` (*İKİNCİ BİLET*) | Güney geçidi röle odasındaki el müdahalesi devre izi, 17 yıllık tambur kaydı ve vagon masasında *"Nevin'e — 00:17"* yazılı beyaz zarf |

---

## 3. Bölüm 02 İpucu Sistemi ("Bilet & Notlar" — 7 Yeni Kodla Çizilen İpucu)

Bölüm 02, Bölüm 01'in 7 ipucunun yanına **Bölüm 02 sekmesinde** 7 yeni anlamlı ipucu ekler. **Tüm 7 kanıt nesnesi sıfır resim kotasıyla kodla görselleştirilecektir.**

| # | İpucu ID | Başlık | Bulunduğu Sahne & Kaynak | İlgili Karakter | Kodla Çizilecek Prop Görseli | Çelişki / Not | Açtığı Özel Diyalog veya Etki |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `clue_c2_bakery_note` | **Rıhtım Fırını Peçete Notu** | `c2_s02_daylight_station` (Inspect: `hs_c2_bakery_note`) | Eylül, Nevin | `prop_c2_bakery_note.png` *(kahve halkalı peçete + rıhtım saatçi adresi)* | Fırındaki eski kartvizitte "Rıfat Usta Saat & Cilt — Yeni İşletmeci: N." yazıyor; garın saat ustasıyla aynı soyad. | Sahne 03'te Nevin'in atölyesini doğrudan işaretleme seçeneği açar (`eylul +5`). |
| 2 | `clue_c2_archive_key` | **Kazımalı Pirinç Anahtar (`R.U. 17`)** | `c2_s02_daylight_station` (Inspect: `hs_c2_archive_key`) | Kemal | `prop_c2_archive_key.png` *(pirinç anahtar yakın çekimi + `R.U. 17` kazıması)* | Kemal'in "arşiv alt rafı anahtarı" dediği anahtarın sapında gar mührü değil, saat ustası Rıfat Usta'nın baş harfleri kazılı. | Sahne 03 ve 05B'de Kemal'e Rıfat Usta adını doğrudan sorma seçeneği açar (`kemal +5`). |
| 3 | `clue_c2_station_seal` | **Eski Gar Şefi Mühür İzi** | `c2_s02_daylight_station` (Inspect: `hs_c2_station_seal`) | Arda, Kemal | `prop_c2_station_seal.png` *(eski gişe defterindeki mor mühür ve kopuk kenar ölçümü)* | 17 yıl önceki defterden yırtılan sayfanın dikiş payında yalnızca eski gar şefinin kullandığı “GİZLİ TASNİF” mührünün yarısı kalmış. | Sahne 04 ve 05C'de Arda'nın dijital silme saatleriyle eşleşme kurmasını sağlar (`arda +5`). |
| 4 | `clue_c2_nevin_gear` | **Eşleşen 17. Dakika Pirinç Dişlisi** | `c2_s05a_clockmaker_shop` (Inspect: `hs_c2_nevin_bench` — Rota A) | Nevin, Eylül | `prop_c2_brass_gear.png` *(kodla çizilen, 17. dişinde yamulma izi olan saat çarkı + kumpas ölçümü)* | Nevin'in tezgâhında duran yedek dişli, garın kapı üstündeki saatiyle birebir aynı ölçüde — 17. diş eğik. | `fact_c2_nevin_alive` + `fact_c2_rifat_gear` açar; Sahne 07A'da Nevin'i istasyona adım atmaya ikna etmede kritik rol oynar. |
| 5 | `clue_c2_torn_carbon` | **Yırtık Sayfanın Karbon Kopyası** | `c2_s05b_lower_archive` (Inspect: `hs_c2_torn_carbon` — Rota B) | Kemal | `prop_c2_torn_carbon.png` *(mavi karbon kâğıdına geçmiş 17 yıl önceki sayfa + Rıfat Usta istifa satırı)* | Yırtılan sayfada “yolcu kayıp” değil, *“Yolcu Nevin A. servis kapısından çıktı; bavulu emanette. Rıfat Usta görevden ayrıldı”* yazıyor. | `fact_c2_nevin_alive` + `fact_c2_chief_coverup` açar; Final B'de 17 yıllık suskunluğu belgeyle kırar. |
| 6 | `clue_c2_relay_drum` | **00:17 El Müdahalesi & Anons Tamburu** | `c2_s05c_relay_vault` (Inspect: `hs_c2_relay_drum` — Rota C) | Arda | `prop_c2_relay_drum.png` *(röle devre şeması + CRT dalga izi + `MANUEL KİLİT: 00:17`)* | Güney geçidi 17 yıl önce kendiliğinden arızalanmamış; mekanik kol saat `00:15`'te içeriden elle durdurulmaya çalışılırken `00:17`'de kilitlenmiş. | `fact_c2_rifat_gear` + `fact_c2_manual_override` açar; Sahne 07C'deki vagon masası keşfini anlamlandırır. |
| 7 | `clue_c2_white_envelope` | **Açılmamış Beyaz Zarf (“Nevin'e — 00:17”)** | `c2_s07a` / `c2_s07b` / `c2_s07c` *(Her rotada farklı kanaldan açılır!)* | Nevin, Deniz | `prop_c2_white_envelope.png` *(mühürsüz ama hiç açılmamış soluk beyaz zarf, kurşun kalemle “Nevin'e — 00:17”)* | 17 yıl önce Rıfat Usta'nın kızına yetiştiremediği tek sayfalık veda mektubu. İçinde suçlama yok: *“Kalman için değil, gözlerine bakıp uğurlamak için koştum.”* | `fact_c2_envelope_owner` kesinleşir; Sahne 08 final kararının duygusal çekirdeğini oluşturur. |

---

## 4. `known_facts` — Bölüm 02 Bilgi Tutarlılığı Matrisi (0 Bilgi Sızıntısı)

| Fact ID | Ne Anlama Gelir? | Yalnızca Nasıl Kazanılır? | Kilitlediği Diyalog / Seçenek |
| :--- | :--- | :--- | :--- |
| `fact_c2_bakery_address` | Rıhtımdaki saatçi atölyesinin garın eski saat ustasının soyadını taşıdığı bilgisi. | `hs_c2_bakery_note` incelendiğinde. | Sahne 03'te Nevin'in atölyesine doğrudan bağlantı kuran soru. |
| `fact_c2_key_initials` | Arşiv alt raf anahtarında `R.U. 17` kazıması olduğu bilgisi. | `hs_c2_archive_key` incelendiğinde. | Sahne 03/05B'de Kemal'e Rıfat Usta'yı sorma seçeneği. |
| `fact_c2_chief_seal` | Yırtık sayfanın eski gar şefinin mührüyle kapatıldığı bilgisi. | `hs_c2_station_seal` incelendiğinde. | Sahne 04/05C'de örtbasın tek kişilik olmadığını söyleme satırı. |
| `fact_c2_nevin_alive` | **Bölüm 02 Ana Gerçeği #1:** 17 yıl önceki yolcu kaybolmadı, Nevin hâlâ bu şehirde yaşıyor. | `c2_s05a` (yüz yüze), `c2_s05b` (karbon kopya) veya `c2_s07c` (vagon zarfı + Arda şehir kaydı). | Sahne 08'de Nevin'in yaşadığını bilerek konuşma satırları. |
| `fact_c2_rifat_gear` | **Bölüm 02 Ana Gerçeği #2:** `00:17` kilidi ilk kez 17 yıl önce Rıfat Usta kızına yetişmeye çalışırken yamuldu. | `hs_c2_nevin_bench`, `hs_c2_torn_carbon` veya `hs_c2_relay_drum`. | Sahne 06 ve 08'de saatin neden `00:17`'de takıldığını açıklama satırları. |
| `fact_c2_chief_coverup` | Eski gar şefinin ertesi sabah sayfayı kasten yırttığı ve genç Kemal'in buna sustuğu bilgisi. | `c2_s05b` / `c2_s07b`. | Final B'de Kemal'in 17 yıllık suskunluk zincirini kırma diyaloğu. |
| `fact_c2_manual_override` | Güney geçidi rölesinin elektrik kesintisiyle değil, elle müdahaleyle `00:17`'de kilitlendiği bilgisi. | `hs_c2_relay_drum` (`c2_s05c`). | Sahne 07C ve Final C'de Arda ile mekanizma analizi. |
| `fact_c2_envelope_owner` | Peron 3 vagonundaki açılmamış beyaz zarfın Rıfat Usta'dan Nevin'e yazıldığı bilgisi. | `c2_s07a`, `c2_s07b` veya `c2_s07c`. | Sahne 08 ve tüm 3 finalde zarfın sahibine göre tepkiler. |

---

## 5. Kritik Seçimler ve Bölüm 02 Sonlarının Koşulları

### Kritik Seçimler (İdempotent `c2_*` Kimlikleri)
- **`c2_s01` (Açılış Tonu):** Bölüm 01 finalinin gündüzdeki duygusal karşılığı (*“Gerçek hayatta kalmak istiyorum”* / *“Bu saatin neden durduğunu bilmeden rahat edemem”*).
- **`c2_s03` (Dörtlü Yüzleşme):** Eylül'ün *“Yine istasyona mı dönüyoruz?”* sorusuna Deniz'in cevabı (`c2_03_promise_eylul` `eylul +8`, `c2_03_press_kemal` `kemal -6, arda +5`, `c2_03_balance_both` `eylul +3, kemal +4`).
- **`c2_s04` (Büyük Rota Seçimi):** `ch02_route = "eylul" | "kemal" | "arda"`.
- **`c2_s05a` / `c2_s05b` / `c2_s05c` (Rota İçi Ahlaki Karar):**
  - Rota A: Nevin'e babasının adını nazikçe açmak (`nevin +12`) vs. defterdeki "kayıp" satırını doğrudan söylemek (`nevin -6`).
  - Rota B: Kemal'e *“O zaman gençtin, şefin emrine karşı çıkamadın”* demek (`kemal +10`) vs. *“17 yıl önce de sustun, 7 yıl önce de”* demek (`kemal -8`).
  - Rota C: Arda'yla röle odasındaki tambur kaydını sonuna kadar açmak (`arda +10`) vs. sistemi zorlamadan kapatmak (`arda -4`).
- **`c2_s08` (Final Kararı):** Üç özgün Bölüm 02 finali.

### Üç Bölüm 02 Finalinin Erişim Koşulları (Dead-End Yok)

| Final ID | Başlık | Birincil Koşul | Çapraz Geçiş Koşulu | Duygusal Sonuç & Bölüm 03 Kancası |
| :--- | :--- | :--- | :--- | :--- |
| `c2_sahibine_ulasan_zarf` | **SAHİBİNE ULAŞAN ZARF** | `ch02_route == "eylul"` (her zaman açık; `rel_nevin >= 55` ve `rel_eylul >= 60` ise Nevin istasyona bizzat gelir) | Diğer rotalarda `fact_c2_nevin_alive` **ve** `fact_c2_envelope_owner` **ve** `rel_eylul >= 62` | Nevin 17 yıl sonra babasının mektubunu açar. İstasyon saati `00:17`'den `00:18`'e doğru yarım tık ilerler ama tamamen geçmez — geriye tek bir söylenmemiş veda daha kalmıştır. |
| `c2_kirilan_suskunluk` | **KIRILAN SUSKUNLUK** | `ch02_route == "kemal"` (her zaman açık; `rel_kemal >= 55` ise gönüllü düzeltme, `< 55` ise sert hesaplaşma) | `ch02_route == "arda"` **ve** `fact_c2_chief_seal` **ve** `fact_c2_rifat_gear` | Kemal 17 yıllık yırtık sayfanın karbon kopyasını ve 7 yıl önceki raporunu resmî deftere geri işler. Saatin pirinç kasasının iç kapağında istasyonun kuruluş yılından kalma üçüncü bir `00:17` tarihi bulunur. |
| `c2_ikinci_bilet` | **İKİNCİ BİLET** | `ch02_route == "arda"` (her zaman açık; `rel_arda >= 60` ise Arda birlikte adım atmaya hazır) | Diğer rotalarda `fact_c2_manual_override` veya (`reached_ending == "gitmedigin_yer"` ve `fact_c2_envelope_owner`) | Peron 3'teki vagonun kapısı ilk kez iki kişi için açılır; gişe makinesi iki adet boş `00:17` bileti basar. Bölüm 03 (*Peron 3'ün Ötesi*) için doğrudan eşik açılır. |
