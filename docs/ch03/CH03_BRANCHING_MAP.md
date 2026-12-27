# GECE YARISI İSTASYONUNDAN — BÖLÜM 03 BRANCHING MAP (DALLANMA HARİTASI)

**Bölüm:** Bölüm 03 — `00:19 / Peron 3'ün Ötesi` *(Sezon 1 Finali)*  
**Toplam Sahne:** 9 ana sahne (3 ortak + 3×2 özgün rota sahnesi + 3 özgün Sezon 1 Finali = **13 sahne etiketi** + **4 giriş etiketi**)  
**Yeni İpucu:** 7 anlamlı ipucu (B1 `7` + B2 `7` + B3 `7` = **21/21 toplam ipucu**)  
**Yeni Final:** 3 özgün Sezon 1 Finali (B1 `3` + B2 `3` + B3 `3` = **9/9 toplam final**)

---

## 1. Akış Diyagramı (Bölüm 02 Devri + Bölüm 03 Tam Dallanma)

```mermaid
flowchart TD
    B2A["B2 Final 04: SAHİBİNE ULAŞAN ZARF"] --> S01["c3_s01_half_past_seventeen\n(00:17 Buçuk · 3 Devir Açılışı)"]
    B2B["B2 Final 05: KIRILAN SUSKUNLUK"] --> S01
    B2C["B2 Final 06: İKİNCİ BİLET"] --> S01
    MENU["Ana Menü · ch03_start_picker"] --> S01

    S01 --> S02["c3_s02_clock_tower_landing\n(Kule Eşiği · Inspect #1: 3 Nesne)"]
    S02 --> S03["c3_s03_the_five_at_midnight\n(Gece Yarısına Yirmi Kala · 5 Karakter & İlk Büyük Karar)"]
    S03 --> S04["c3_s04_last_departure_choice\n(Son Makas · Büyük 3 Rota Seçimi)"]

    S04 -->|"Rota A: Saat Kulesi (Nevin & Kemal)"| S05A["c3_s05a_clock_tower\n(Saat Kulesi + Eşapman Inspect)"]
    S04 -->|"Rota B: Makas Kulübesi (Kemal & Arda)"| S05B["c3_s05b_signal_box\n(Eski Makas Kulübesi · Rasim Usta + 1966 Plan Inspect)"]
    S04 -->|"Rota C: Peron 3 Vagonu (Eylül & Arda)"| S05C["c3_s05c_boarding_platform3\n(Hareket Eden Vagon + Seyir Defteri Inspect)"]

    S05A --> S06["c3_s06_zero_eighteen\n(00:18 — İlk Tam Vuruş · 3 Dinamik Rota Varyasyonu)"]
    S05B --> S06
    S05C --> S06

    S06 -->|"ch03_route == tower"| S07A["c3_s07a_future_pier\n(İhtimal: Kıyı Fenerinde Sabah)"]
    S06 -->|"ch03_route == signal"| S07B["c3_s07b_founding_echo\n(İhtimal: 1966 Açılış Gecesi)"]
    S06 -->|"ch03_route == train"| S07C["c3_s07c_coastal_terminus\n(İhtimal: Rayların Bittiği Yer)"]

    S07A --> S08["c3_s08_beyond_the_rails\n(Rayların Ötesi · 1966 Pirinç Jeton + Sezon 1 Final Kararı)"]
    S07B --> S08
    S07C --> S08

    S08 -->|"Final 07"| E07["c3_s09_ending_morning_train\nSABAH TRENİ"]
    S08 -->|"Final 08"| E08["c3_s09_ending_clockmaker_legacy\nSAAT USTASININ MİRASI"]
    S08 -->|"Final 09"| E09["c3_s09_ending_open_horizon\nAÇIK UFUK"]
```

---

## 2. Bölüm 03 — 7 Yeni İpucu (21/21 Toplam) ve Bilgi Kilidi (`known_facts`)

| # | İpucu ID | Başlık | Bulunduğu Sahne | İnceleme / Olay | Açtığı `known_facts` | Bilgi Sızıntısı Kuralı (Koşullu Diyalog) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `clue_c3_founding_plaque` | **1966 Kuruluş Plaketi (`00:17`)** | Sahne 02 (`c3_s02_clock_tower_landing`) | `hs_c3_founding_plaque` | `fact_c3_founding_1966` | İncelenmezse Deniz `1966` yılını Sahne 03'te kendiliğinden söyleyemez. |
| 2 | `clue_c3_two_tickets` | **İki Boş Peron 3 Bileti** | Sahne 02 (`c3_s02_clock_tower_landing`) | `hs_c3_two_tickets` | `fact_c3_two_tickets_arc` | İncelenirse Sahne 03'te biletlerin arka yüzündeki satır hakkında özel diyalog açılır. |
| 3 | `clue_c3_spur_map` | **İptal Edilen Kıyı Hattı Haritası** | Sahne 02 (`c3_s02_clock_tower_landing`) | `hs_c3_spur_map` | `fact_c3_coastal_spur` | İncelenmezse Deniz Peron 3'ün deniz feneri iskelesine uzandığını Sahne 03/04'te bilemez. |
| 4 | `clue_c3_escapement_pin` | **Onarılan 17. Diş & Eşapman Pimi** | Sahne 05A (`c3_s05a_clock_tower`) | `hs_c3_tower_escapement` *(Canlı Dişli)* | `fact_c3_clock_freed`, `fact_c3_founding_1966` | Rota A'ya özgü; saatin 1966 iç kazımasını ve serbest kalışını belgeler. |
| 5 | `clue_c3_halit_blueprint` | **Mimar Halit Bey'in 1966 Planı** | Sahne 05B (`c3_s05b_signal_box`) | `hs_c3_halit_blueprint` | `fact_c3_ferry_0017`, `fact_c3_coastal_spur`, `fact_c3_founding_1966` | Rota B'ye özgü; `00:05` vapuru + 12 dk yokuş = `00:17` gerçeğini kanıtlar. |
| 6 | `clue_c3_conductor_log` | **Peron 3 Kondüktör Seyir Defteri** | Sahne 05C (`c3_s05c_boarding_platform3`) | `hs_c3_conductor_log` | `fact_c3_platform3_purpose`, `fact_c3_coastal_spur` | Rota C'ye özgü; trenin yalnızca yarım kalmış emanetlerin eşiğine gittiğini belgeler. |
| 7 | `clue_c3_brass_token` | **1966 Pirinç Kuruluş Jetonu** | Sahne 08 (`c3_s08_beyond_the_rails`) | Rasim Usta'nın teslimi *(Ortak)* | `fact_c3_rasim_blessing` | Üç rotada da Sahne 08'de kazanılır; Sezon 1 finalinin kalıcı hatırasıdır. |

---

## 3. Üç Sezon 1 Finalinin Açılma Koşulları (Sahne 08 — `c3_s08_beyond_the_rails`)

Her rota kendi doğal finaline **her zaman** erişebilir; ayrıca yüksek ilişki ve doğru kanıtları toplayan oyuncular **çapraz final** seçeneklerini de açabilir (sıfır kilitlenme garantisi):

1. **FİNAL 07 — `SABAH TRENİ` (`c3_sabah_treni`):**
   - **Doğal Yol:** `ch03_route == "train"` **veya** `ch03_route == "tower"` ve `rel_eylul >= 60`
   - **Çapraz Kilit Açma:** Herhangi bir rotada `rel_eylul >= 65` ve (`ch01_ending == "eylul_yolu"` veya `ms_has_flag("flag_c3_choose_future")`)
   - **Sonuç:** Deniz ve Eylül, saat `00:19`'a yürürken iki gerçek gündüz bileti alır; geçmişin eşiğinden birlikte yeni bir sabaha çıkarlar.

2. **FİNAL 08 — `SAAT USTASININ MİRASI` (`c3_saat_ustasinin_mirasi`):**
   - **Doğal Yol:** `ch03_route == "tower"` **veya** `ch03_route == "signal"`
   - **Çapraz Kilit Açma:** `ch03_route == "train"` iken `ms_knows("fact_c3_founding_1966")` ve (`rel_kemal >= 58` veya `rel_nevin >= 58`)
   - **Sonuç:** Nevin büyük istasyon saatini tamamen onarır; Kemal dürüst defteri Arda'ya devredip huzurla emekli olur; istasyon bütün sayfaları tamamlanmış hâlde gün doğumuna açılır.

3. **FİNAL 09 — `AÇIK UFUK` (`c3_acik_ufuk`):**
   - **Doğal Yol:** `ch03_route == "train"` **veya** `ch03_route == "signal"` ve `rel_arda >= 58`
   - **Çapraz Kilit Açma:** `ch03_route == "tower"` iken `ms_knows("fact_c3_coastal_spur")` ve `ms_knows("fact_c3_two_tickets_arc")`
   - **Sonuç:** Peron 3'teki tren Kıyı Feneri İskelesi'nde farlarını huzurla söndürür; 6 karakter gün doğumunda açık denize bakar; tüm Sezon 1 karakterleri için kapsamlı epilog ve kapanış kartı açılır.

---

## 4. Çelişki ve Bilgi Sızıntısı Koruma Matrisi
- **B2 → B3 Bağımsız Başlangıç (`ms_prepare_ch03_standalone`):** Seçilen B2 finaline uygun B1+B2 temel gerçekleri yüklenir (`fact_eylul_came`, `fact_c2_nevin_alive`, `fact_c2_rifat_gear`, `fact_c2_envelope_owner`), ancak **hiçbir Bölüm 03 gerçeği** (`fact_c3_founding_1966`, `fact_c3_two_tickets_arc`, `fact_c3_coastal_spur`, `fact_c3_clock_freed`, `fact_c3_ferry_0017`, `fact_c3_platform3_purpose`, `fact_c3_rasim_blessing`) önceden açık gelmez!
- **Her Rota En Az 2 Özgün Sahne + 1 Özgün Final:** Rota A (`05A`, `07A`), Rota B (`05B`, `07B`), Rota C (`05C`, `07C`) tamamen ayrı mekânlar, ayrı inceleme nesneleri, ayrı ipuçları ve ayrı duygusal doruklar içerir.
