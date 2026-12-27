# GECE YARISI İSTASYONUNDAN — GOTİK-ANİME GÖRSEL SANAT YÖNETİMİ VE VARLIK HATTI

**Referans Atmosfer:** `docs/reference/style_reference_concept.webp` (YAMORA Film Şeridi Gotik İstasyon Estetiği)  
**Hedef Motor:** Ren'Py 8.3+ (`1920×1080` PC + Android/iOS Mobil)  
**Durum:** Bölüm 01 için gerekli **tüm 13/13 görsel varlık + UI parçacıkları + uygulama ikonu ÜRETİLDİ ve entegre edildi.**

---

## Sanat Yönetimi Çekirdeği
- **Üslup:** Gotik-eteryal sinematik anime görsel roman illüstrasyonu — yüksek gotik katedral-gar kemerleri, ince fırçalı anime karakter çizimi, pürüzsüz ay ışığı huzmeleri, sıcak altın fener parıltıları.
- **Renk Dili:**
  - Derin gece mor-siyahı: `#0B0712` / `#1A122B`
  - Sıcak kehribar-altın fener ışığı: `#F4D08A` (hatıralar, insan sıcaklığı, geçmiş)
  - Gümüş ay ışığı / soluk camgöbeği: `#A6CBE0` (bilinmeyen, yaşanmamış ihtimaller)
  - Kırmızı gül yaprağı vurgusu: `#C84B68` (Peron 2 ve Bekleme Salonu canlı parçacıkları)
- **Kota Dostu 2×2 Toplu Üretim Hattı (`tools/build_assets.py`):**
  - 13 varlığı tek tek üretip görsel kotasını tüketmek yerine **yalnızca 3 adet 2×2 kontakt-sayfa üretim çağrısı** kullanılmıştır:
    1. **Çağrı 1 (`ms_gothic_chars_2x2`):** 4 karakter portresi tek sayfada → otomatik temiz arka plan kesimi ve dengeli omuz hizalamasıyla şeffaf RGBA PNG'lere ayrıştırıldı.
    2. **Çağrı 2 (`ms_gothic_scenes_a_2x2`):** Yağmurlu Şehir, İstasyon Kapısı (`00:17`), Arşiv Odası, Kontrol Odası → 1920×1080 WebP sahneler.
    3. **Çağrı 3 (`ms_gothic_scenes_b_2x2`):** Ana Bekleme Salonu, Peron 1, Peron 2 (zambak & kırmızı yapraklar), Peron 3 (gece treni) → 1920×1080 WebP sahneler + Peron 3 odak kırpımından `bg_last_train.webp`.
  - **Sıfır ek görsel kotasıyla** yerel Pillow + Ren'Py ATL (`SnowBlossom`) parçacıkları (`fx golden_motes`, `fx crimson_petals`, `fx midnight_rain`), inceleme odak halkaları (`hotspot_*.png`), uygulama ikonu (`gui/window_icon.png`) ve Android açılış ekranı üretilmiştir.

---

## Entegre Edilen Tüm Varlıklar (13/13 Tamamlandı)

### 1. Sahne Arka Planları (`game/images/bg/`, `1920×1080` WebP)
| # | Dosya | Ren'Py Tanımı | Kullanıldığı Sahneler |
| :--- | :--- | :--- | :--- |
| 1 | `bg_rainy_city.webp` | `bg rainy_city` | Ana Menü, Sahne 01, Final 01 Çıkışı |
| 2 | `bg_station_gate.webp` | `bg station_gate` | Sahne 02 (`00:17` saat, gişe, çizelge incelemesi) |
| 3 | `bg_waiting_hall.webp` | `bg waiting_hall` | Sahne 03, 04, 05A, 06, Oyun Menüleri |
| 4 | `bg_archive_room.webp` | `bg archive_room` | Sahne 05B, Final 02 (`Kayıp Kayıt`) |
| 5 | `bg_control_room.webp` | `bg control_room` | Sahne 05C (Arda kontrol konsolu) |
| 6 | `bg_platform_1.webp` | `bg platform_1` | Sahne 07B (Peron 1 — Hatırladığın Geçmiş) |
| 7 | `bg_platform_2.webp` | `bg platform_2` | Sahne 07A, Final 01 (`Eylül'ün Yolu`) |
| 8 | `bg_platform_3.webp` | `bg platform_3` | Sahne 07C, Final 03 (`Gitmediğin Yer`) |
| 9 | `bg_last_train.webp` | `bg last_train` | Sahne 08 (`Son Bilet` karar eşiği) |

### 2. Şeffaf Karakter Portreleri (`game/images/characters/`, RGBA PNG)
| # | Dosya | Ren'Py Tanımı | Görünüm Özeti |
| :--- | :--- | :--- | :--- |
| 10 | `deniz.png` | `deniz` | ~30 yaş, nemli koyu dalgalı saç, koyu gece-mavi/antrasit yün palto ve atkı, durgun dikkatli bakış |
| 11 | `eylul.png` | `eylul` | ~30 yaş, omuz hizasında koyu dalgalı saç, uzun trençkot ve bej örgü atkı, kontrollü ama derin bakış |
| 12 | `kemal.png` | `kemal` | ~60 yaş, kır saçlı, pirinç düğmeli lacivert istasyon görevlisi ceketi, ağırbaşlı suçluluk ifadesi |
| 13 | `arda.png` | `arda` | ~25 yaş, dağınık koyu saç, teknik ceket ve boynunda eski personel kartı, meraklı enerjik ifade |

### 3. Prosedürel Parçacık & Arayüz Varlıkları (`game/images/ui/` & `game/gui/`)
- `particle_mote.png`, `particle_petal.png`, `particle_rain.png`
- `hotspot_amber.png`, `hotspot_amber_hover.png`, `hotspot_cyan.png`, `hotspot_cyan_hover.png`, `hotspot_done.png`
- `gui/window_icon.png` (`256×256` gotik `00:17` saat ikonu)
