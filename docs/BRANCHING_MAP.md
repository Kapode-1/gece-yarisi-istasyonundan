# GECE YARISI İSTASYONUNDAN — BRANCHING MAP (DALLANMA VE İPUCU HARİTASI)

**Proje:** Gece Yarısı İstasyonundan (*The Midnight Station*)  
**Kapsam:** Bölüm 01 — `00:17 / Son Sefer`  
**Faz:** Faz 1 — Hikâye ve Mimari

---

## 1. Üç Rotanın Dallanma Grafiği

```mermaid
flowchart TD
    S01["Sahne 01: Yağmurlu Şehir (Ortak)"] --> S02["Sahne 02: İstasyonun Kapısı (Ortak + Inspect: Saat, Bilet, Çizelge)"]
    S02 --> S03["Sahne 03: Eylül (İlk Büyük Duygusal Seçim)"]
    S03 --> S04["Sahne 04: Eksik Kayıt (Büyük Dallanma Noktası)"]

    S04 -->|"Rota A: Eylül'ü Takip Et"| S05A["Sahne 05A: Eski Bekleme Salonu (Inspect: Solmuş Fotoğraf)"]
    S04 -->|"Rota B: Kemal'i Arşive İzle"| S05B["Sahne 05B: Arşiv Odası (Inspect: Bakım & Sefer Klasörü)"]
    S04 -->|"Rota C: Arda ile Kontrol Odasına Git"| S05C["Sahne 05C: Kontrol Odası (Inspect: Anons & Sensör Paneli)"]

    S05A --> S06["Sahne 06: Anons (Ortak Gizem Eşiği — Rotaya Göre Dinamik İpucu)"]
    S05B --> S06
    S05C --> S06

    S06 -->|"route = eylul"| S07A["Sahne 07A: İhtimal / Peron 2 (Deniz'in Gitmediği Gece)"]
    S06 -->|"route = kemal"| S07B["Sahne 07B: İhtimal / Peron 1 (Arızanın Duyurulduğu Gece + Asılmamış İlan)"]
    S06 -->|"route = arda"| S07C["Sahne 07C: İhtimal / Peron 3 (Kaydı Olmayan 00:17 Seferi)"]

    S07A --> S08["Sahne 08: Son Bilet (Final Karar Eşiği)"]
    S07B --> S08
    S07C --> S08

    S08 -->|"Eylül ile Kal ve Yüzleş"| S09A["Sahne 09A: FİNAL — EYLÜL'ÜN YOLU"]
    S08 -->|"Kayıtların Peşini Bırakma"| S09B["Sahne 09B: FİNAL — KAYIP KAYIT"]
    S08 -->|"Peron 3'e Yürü"| S09C["Sahne 09C: FİNAL — GİTMEDİĞİN YER"]
```

---

## 2. Rota Başına Özgün Dramatik Sahne Garantisi

Üç rota aynı sahnenin birkaç kelimesi değiştirilmiş kopyası **değildir**. Her rotada ortak çerçevenin yanında **3 tamamen özgün dramatik sahne** (2 orta/doruk sahnesi + 1 özgün final) bulunur:

| Rota | Ana Peron | Özgün Sahne 1 | Özgün Sahne 2 (İhtimal) | Özgün Final | "Eylül Geldi" Gerçeğine Ulaşma Biçimi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Rota A — Eylül** (`route_eylul`) | Peron 2 (*Yaşanmamış İhtimal*) | `s05a_old_waiting_hall` (Eski Bekleme Salonu) | `s07a_possibility_eylul` (Deniz'in Gitmediği Gece) | `s09_ending_eylul` (*EYLÜL'ÜN YOLU*) | Kişisel itiraf + solmuş fotoğrafın arkasındaki geçit notu ve damgalı bilet parçası |
| **Rota B — Kemal** (`route_kemal`) | Peron 1 (*Hatırladığın Geçmiş*) | `s05b_archive_room` (Arşiv Odası) | `s07b_possibility_kemal` (Arızanın Duyurulduğu Gece) | `s09_ending_record` (*KAYIP KAYIT*) | Değiştirilmiş zaman damgalı bakım raporu (`00:17` vs `00:45`) + hiç asılmamış geçit arıza ilanı |
| **Rota C — Arda** (`route_arda`) | Peron 3 (*Gitmediğin Yer*) | `s05c_control_room` (Kontrol Odası) | `s07c_possibility_arda` (Kaydı Olmayan Sefer) | `s09_ending_untraveled` (*GİTMEDİĞİN YER*) | `00:14` güney geçidi reddedilmiş giriş sensör logu + Peron 3'teki ses/yankı izi |

---

## 3. İpucu Sistemi ("Bilet & Notlar") — 7 Anlamlı İpucu

İlk bölümde toplam **7 anlamlı ipucu** vardır. Tek bir oynayışta oyuncu tüm 7 ipucunu toplayamaz (genellikle 4–5 ipucu toplar); böylece yeniden oynanabilirlik doğal biçimde desteklenir.

| # | İpucu ID | Başlık | Bulunduğu Sahne & Kaynak | İlgili Karakter | Kısa Açıklama | Çelişki / Not | Açtığı Özel Diyalog veya Etki |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `clue_stopped_clock` | **00:17'de Duran Saat** | `s02_station_gate` (Inspect: `hs_clock`) | Kemal | Kapı üstündeki büyük analog saat `00:17`'de sabit duruyor; akrep ilerlemiyor ama iç mekanizmadan hafif tıkırtı geliyor. | Kemal *"O çalışıyor"* dedi; oysa elektrik kesintisi yok ve dakika değişmiyor. | Sahne 02'de Kemal'e saat çelişkisini doğrudan sorma seçeneği açar; Sahne 04'te Arda'nın sözlerine teknik bağlantı kurar. |
| 2 | `clue_old_ticket` | **Yedi Yıl Öncesinden Eski Bilet** | `s02_station_gate` (Inspect: `hs_old_ticket`) | Deniz, Eylül | Deniz'in yedi yıldır cebinde taşıdığı soluk bilet. Tarih yedi yıl önce, saat `00:17`, yazan yer **Peron 2**. | Biletteki **Peron 2** bilgisi, o gece trenin kalktığı resmî **Peron 1** kaydıyla uyuşmuyor. | Sahne 03'te Eylül'e bileti gösterme seçeneği açar (`eylul +6`); Sahne 05B'de Kemal'in raporundaki peron çelişkisini yüzüne vurma seçeneği açar. |
| 3 | `clue_timetable_gap` | **Eksik Sefer Çizelgesi** | `s02_station_gate` (Inspect: `hs_timetable`) | Arda, Kemal | İstasyonun resmî sefer tabelasında son tren `23:55` olarak kayıtlı. `00:17` için hiçbir sefer yok. | Resmî çizelgede tren yok ama az önce raylardan uzak bir tren sesi geldi ve peron lambaları açık. | Sahne 04'te Arda'ya güven kazandırır (`arda +6`); Sahne 05C'de kayıtsız sefer analizinde özel soru açar. |
| 4 | `clue_waiting_room_photo` | **Solmuş Fotoğraf ve Damgalı Bilet Parçası** | `s05a_old_waiting_hall` (Inspect: `hs_waiting_photo` — Rota A) | Eylül | İkisinin yedi yıl önce çekilmiş solmuş fotoğrafı; arkasına kurşun kalemle *"Güney geçidi kapalı, üst yoldan dolaşıyorum — 00:14"* notu ve o geceki damga iliştirilmiş. | Deniz yedi yıl boyunca Eylül'ün hiç gelmediğini sandı; oysa Eylül `00:14`'te istasyon içindeydi. | `fact_eylul_came` bilgisini kesinleştirir; Sahne 08'de Eylül ile en derin yüzleşme satırını açar. |
| 5 | `clue_altered_log` | **Değiştirilmiş Bakım Raporu** | `s05b_archive_room` (Inspect: `hs_archive_ledger` — Rota B) | Kemal | Eski sefer defterinde güney geçidi arızası `00:17` olarak yazılı; ancak Kemal'in ertesi sabah imzaladığı resmî raporda saat `00:45`'e çekilmiş. | İki resmî kayıt arasında 28 dakikalık kasıtlı saat kaydırması var; imza Kemal'e ait. | Sahne 05B'de Kemal'i doğrudan yüzleştirme (sert veya anlayışlı) seçeneğini açar; Final B'de kanıt satırını tetikler. |
| 6 | `clue_unposted_notice` | **Hiç Asılmamış Geçit İlanı** | `s07b_possibility_kemal` (Olay / Kemal teslimi — Rota B) | Kemal, Eylül | *"Güney Geçidi Teknik Arıza Nedeniyle Kapalıdır — Yolcular Peron 1'e Üst Köprüden Geçsin"* yazılı, köşeleri hiç bantlanmamış sarı uyarı kâğıdı. | Duyuru zamanında hazırlanmış ama o gece asılmamış; Kemal bunu yedi yıl çekmecede saklamış. | `fact_eylul_came` + `fact_kemal_confessed` bilgisini belgeler; Final B'de Kemal'in suçluluk düğümünü çözer. |
| 7 | `clue_sensor_echo` | **00:14 Geçit Reddi ve Peron 3 Sinyali** | `s05c_control_room` (Inspect: `hs_control_panel` — Rota C) | Arda | Güney geçidi kart okuyucusu yedi yıl önce `00:14`'te bir geçişi reddetmiş; `00:17`'de ise sistemde tanımlı olmayan `"PERON 3 — GİTMEDİĞİN YER"` anons sinyali kayda geçmiş. | Şebekeden kopuk eski konsol bu gece tam `00:17`'de aynı sinyali tekrar üretmiş. | `fact_station_anomaly` + `fact_gate_malfunction` açar; Sahne 07C'de Eylül'ün geçitteki yankısını anlamlandırır ve Final C'de tam keşif satırını açar. |

---

## 4. `knownFacts` — Hikâye ve Bilgi Tutarlılığı Kuralları

> [!IMPORTANT]
> Bölüm 8.3 ve Zorunlu Test 19 gereği: Oyuncunun incelemediği veya tanık olmadığı hiçbir bilgi, Deniz'in diyaloglarında veya iç monologlarında biliniyormuş gibi kullanılamaz.

| Fact ID | Ne Anlama Gelir? | Yalnızca Nasıl Kazanılır? | Kilitlediği Diyalog / Seçenek |
| :--- | :--- | :--- | :--- |
| `fact_clock_stopped` | Deniz saatin çalışmadığını ama Kemal'in "çalışıyor" dediğini fark etti. | `hs_clock` incelendiğinde. | Sahne 02 & 04'te saat çelişkisine atıf yapan cümleler. |
| `fact_ticket_platform_2` | Deniz eski biletinde **Peron 2** yazdığını ve bunun tuhaf olduğunu fark etti. | `hs_old_ticket` incelendiğinde. | Sahne 03'te Eylül'e bileti açma seçeneği; Sahne 05B'de peron numarası sorgusu. |
| `fact_no_official_0017` | Deniz `00:17`'de resmî bir sefer olmadığını çizelgeden doğruladı. | `hs_timetable` incelendiğinde. | Sahne 04 ve 05C'de çizelge boşluğuna referans veren satırlar. |
| `fact_gate_malfunction` | Yedi yıl önce güney geçidinde arıza yaşandığı bilgisi. | `s05a` itirafı, `hs_archive_ledger` (05B) veya `hs_control_panel` (05C). | Sahne 06 ve 08'de geçit arızasından söz eden cümleler. |
| `fact_log_tampered` | Bakım raporundaki saatin sonradan değiştirildiği bilgisi. | `hs_archive_ledger` (05B) veya Arda'nın uyarısı + 05C incelemesi. | Sahne 06 ve 08'de Kemal'e rapor saatini sorma satırları. |
| `fact_eylul_came` | **Bölüm 1 Ana Gerçeği:** Eylül o gece istasyona gerçekten gelmişti. | `s05a` (kişisel itiraf / fotoğraf), `s05b`/`s07b` (Kemal'in belgesi), `s07c` (00:14 sensör + geçit yankısı). | Sahne 08'de Deniz'in *"Hiç gelmediğini sanmıştım"* gerçeğini dillendirmesi (her rotada kendi kaynağına uygun metinle!). |
| `fact_station_anomaly` | İstasyonun `00:17`'de resmî olmayan sefer/ihtimal ürettiği bilgisi. | `hs_control_panel` (05C) veya Sahne 07 ihtimal deneyimi tamamlandığında. | Sahne 08 ve Final C'de istasyonun doğasına dair değerlendirmeler. |
| `fact_kemal_confessed` | Kemal'in arıza ilanını asmadığını kendi ağzıyla kabul ettiği bilgisi. | `s07b_possibility_kemal` sonunda. | Final B'de Kemal'e yaklaşım ve arşivin ikinci anahtarı diyaloğu. |

---

## 5. Kritik Seçimler ve Etki Matrisi

Tüm kritik seçimler benzersiz `choiceId` taşır ve `appliedChoiceIds` sayesinde **asla iki kez uygulanmaz** (Zorunlu Test 12). İlişki değerleri `50` başlangıç değeriyle `0–100` aralığında tutulur.

| Sahne | Choice ID | Seçenek Metni (Özet) | İlişki Etkisi | Bayrak / Durum Etkisi | Sonraki Sahnelere Etkisi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `s01` | `c01_close_past` | *"Yarım kalan bir şeyi kapatmak için döndüm."* | — | `flag_tone_honest` | İç monolog tonunu daha doğrudan yapar. |
| `s01` | `c01_just_passing` | *"Sadece bu sokaktan geçiyordum."* | — | `flag_tone_avoidant` | Deniz'in kaçınmacı iç sesini vurgular. |
| `s01` | `c01_drawn_here` | *"Bilmiyorum. Ayaklarım beni buraya getirdi."* | — | `flag_tone_curious` | Merak odaklı iç monolog varyantı açar. |
| `s03` | `c03_wanted_to_see` | *"Seni görmek istedim."* | `eylul +10` | `flag_eylul_open` | Eylül'ün savunması daha çabuk yumuşar; 05A'da ek sıcak anı açılır. |
| `s03` | `c03_need_answers` | *"Bir şey öğrenmem gerekiyor."* | `eylul -2`, `arda +3` | `flag_truth_seeker` | Eylül temkinli kalır; araştırmacı diyalog vurgulanır. |
| `s03` | `c03_shouldnt_come` | *"Buraya gelmemeliydim."* | `eylul -8` | `flag_defensive_start` | Eylül keskin karşılık verir; 05A'da kırgınlığı aşmak daha fazla çaba gerektirir. |
| `s03` *(Koşullu)* | `c03_show_ticket` | *(Yalnızca `fact_ticket_platform_2` varsa)* *"O geceki bilet hâlâ cebimde."* | `eylul +8` | `flag_showed_ticket_eylul` | Eylül ilk kez şaşırır; Deniz'in gerçekten beklediğini sezmesini sağlar. |
| `s04` | `c04_route_eylul` | *"Eylül'ün peşinden Eski Bekleme Salonu'na git."* | `eylul +5` | `activeRoute = 'eylul'` | **Rota A** (`s05a` → `s06` → `s07a`). |
| `s04` | `c04_route_kemal` | *"Kemal'in sakladığı kayıtlar için Arşiv Odası'na git."* | `kemal +2` | `activeRoute = 'kemal'` | **Rota B** (`s05b` → `s06` → `s07b`). |
| `s04` | `c04_route_arda` | *"Arda ile teknik kayıtlar için Kontrol Odası'na git."* | `arda +8` | `activeRoute = 'arda'` | **Rota C** (`s05c` → `s06` → `s07c`). |
| `s05a` | `c05a_listen_gently` | *"Bana o geceyi baştan anlat. Sözünü kesmeyeceğim."* | `eylul +10` | `flag_eylul_trusted` | Eylül fotoğrafın arkasındaki notu gönüllü uzatır. |
| `s05a` | `c05a_defend_self` | *"Ben de saatlerce orada durdum, Eylül."* | `eylul -6` | `flag_eylul_friction` | Tartışma kısa sürer ama duygusal soğukluk kalır; itiraf daha acı bir tonda gelir. |
| `s05b` | `c05b_press_hard` | *"Bu raporu bile bile değiştirdiniz, Kemal Bey."* | `kemal -10` | `flag_kemal_confronted` | Kemal savunmaya çekilir; 07B ve Final B daha sert bir yüzleşme tonunda geçer. |
| `s05b` | `c05b_ask_why` | *"Neden sakladınız? Korktunuz mu?"* | `kemal +12` | `flag_kemal_empathy` | Kemal'in sesi kırılır; 07B'de arıza ilanını kendi isteğiyle verir. |
| `s05c` | `c05c_trust_data` | *"Bu kayıt tesadüf olamaz. Sinyali takip edelim."* | `arda +10` | `flag_arda_allied` | Arda ham `00:14` ses izini açar; 07C'de geçit yankısı daha net duyulur. |
| `s05c` | `c05c_skeptical` | *"Eski bir sistem hatasını fazla büyütüyor olabilir misin?"* | `arda -5` | `flag_arda_skeptic` | Arda inadına kanıtlamak için konsolu zorlar; ton daha gergin olur. |
| `s08` | `c08_choose_eylul` | *"Eylül'ün yanına dön."* | — | `ending = 'eylul_yolu'` | **Final A — EYLÜL'ÜN YOLU** (`s09_ending_eylul`). |
| `s08` | `c08_choose_record` | *"Kemal'in arşivine dön; bu kaydı kapatma."* | — | `ending = 'kayip_kayit'` | **Final B — KAYIP KAYIT** (`s09_ending_record`). |
| `s08` | `c08_choose_platform3` | *"Peron 3'e, 'Gitmediğin Yer' tabelasının altına yürü."* | — | `ending = 'gitmedigin_yer'` | **Final C — GİTMEDİĞİN YER** (`s09_ending_untraveled`). |

---

## 6. Üç Bölüm Sonunun Koşul ve Varyasyon Tanımları

### Erişilebilirlik & Kilitlenmeme Prensibi
Oyuncu Sahne 08'e ulaştığında **hiçbir zaman dead-end (çıkmaz)** yaşamaz. Seçtiği ana rota kendi finalini doğal olarak öne çıkarır ve zenginleştirir; ancak belirli koşullar sağlandığında oyuncu başka bir finale de yönelebilir. Her final, oyuncunun o rotayı oynayıp oynamadığına ve ilgili ipucu/ilişki durumuna göre **Tam (Derin) Varyant** veya **Çapraz/Temkinli Varyant** metin katmanlarıyla tepki verir.

| Final ID | Final Başlığı | Sahne ID | Birincil Koşul (Tam Varyant) | Alternatif Erişim (Çapraz Geçiş) | Özgün Keşif & Duygusal Sonuç | Bölüm 2 Kancası |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `eylul_yolu` | **EYLÜL'ÜN YOLU** | `s09_ending_eylul` | `activeRoute === 'eylul'` **ve** `eylul >= 55` **ve** `fact_eylul_came` | `activeRoute === 'eylul'` (ilişki `< 55` ise daha kırılgan/mesafeli ton) **veya** diğer rotalarda `eylul >= 58` ve `flag_showed_ticket_eylul` | Yedi yıllık yanlış anlama yüz yüze çözülür. Geçmiş silinmez ama ilk kez aynı geceyi aynı taraftan hatırlarlar. Sabah için küçük, gerçek bir buluşma sözü verilir. | İstasyondan çıktıklarında şehir saati `00:18`'i gösterir; ama arkalarına baktıklarında istasyonun kapı üstündeki saat hâlâ `00:17`'dedir. |
| `kayip_kayit` | **KAYIP KAYIT** | `s09_ending_record` | `activeRoute === 'kemal'` **ve** (`clue_altered_log` veya `clue_unposted_notice`) | `activeRoute === 'kemal'` (her zaman açık; `kemal >= 55` ise gönüllü itiraf, `< 55` ise sert yüzleşme) **veya** `activeRoute === 'arda'` ve `fact_log_tampered` | Kemal yedi yıllık ihmalini itiraf eder ve arşivde sakladığı ikinci gerçeği açar: Güney geçidi `00:17` arızası yedi yıl önceden de on yıl önce aynı dakika yaşanmıştır. | Kemal arşivin yedek anahtarını Deniz'e bırakır: *"O geceki ilk arıza değildi."* |
| `gitmedigin_yer` | **GİTMEDİĞİN YER** | `s09_ending_untraveled` | `activeRoute === 'arda'` **ve** `clue_sensor_echo` **ve** `fact_station_anomaly` | `activeRoute === 'arda'` (her zaman açık) **veya** diğer rotalarda `clue_timetable_gap` **ve** `fact_station_anomaly` | Deniz Peron 3'teki trenin eşiğine gelir; makine kendiliğinden varış yeri boş bir `00:17` bileti basar. İstasyonun yalnızca geçmişi değil, henüz seçilmemiş ihtimalleri de tuttuğu anlaşılır. | Boş biletin arkasında tek bir satır belirir: *Bölüm 02 — Peron 3'te Bekleyenler.* |

### Sahne 08 Seçenek Gösterimi
Sahne 08'de:
- Oyuncunun yürüdüğü ana rotanın final seçeneği **her zaman açık ve vurgulu** gelir.
- Diğer iki final seçeneği yalnızca oyuncunun o yönde yeterli ipucu/ilişki toplaması durumunda açılır (veya toplamadıysa görünmez — böylece oyuncu kendi seçimlerinin hangi kapıları açtığını ve hangilerini kapattığını gerçekten hisseder; *"Her şeye aynı oynayışta ulaşılamaz"* ilkesi korunur).
