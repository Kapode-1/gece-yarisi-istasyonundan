# GECE YARISI İSTASYONUNDAN — BÖLÜM 03 TECHNICAL PLAN (TEKNİK PLAN)

**Hedef Sürüm:** `v1.0.0-season1` (Bölüm 01 + Bölüm 02 + Bölüm 03 — Tam Sezon 1)  
**Motor:** Ren'Py 8.3+ (PC: Windows/macOS/Linux · Mobil: Android/iOS)  
**Önceki Bölümlerle Uyum:** Bölüm 01 ve Bölüm 02'nin mevcut bütün kayıtları, ipuçları ve kalıcı finalleri %100 korunur.

---

## 1. StoryState v3 Şema Genişlemesi (`game/story_state.rpy`)

Mevcut değişkenler korunarak yalnızca aşağıdakiler eklenir:
- `default story_version = 3`
- `default ch02_ending_carry = None` *(veya mevcut `ch02_ending` doğrudan devralınır)*
- `default ch03_route = None` (`None | "tower" | "signal" | "train"`)
- `default ch03_ending = None` (`None | "c3_sabah_treni" | "c3_saat_ustasinin_mirasi" | "c3_acik_ufuk"`)
- `default rel_rasim = 50` (0..100, `ms_clamp_rel` ve `ms_rel_label("rasim", val)` destekli)
- `default persistent.unlocked_ch03_endings = []`
- `default persistent.completed_ch03_routes = []`

### Yeni Yardımcı Fonksiyonlar
- `ms_record_ch03_ending(ending_id)` — Kalıcı galeri (`9/9`) güncellemesi.
- `ms_prepare_ch03_standalone(from_ch02_ending)` — Ana Menüden doğrudan Bölüm 03 başlatıldığında (`c2_sahibine_ulasan_zarf` | `c2_kirilan_suskunluk` | `c2_ikinci_bilet`) tutarlı B1+B2 özet durumunu kurar, `current_chapter = 3`, `clues_tab = 3`, `rel_rasim = 50` yapar ve **sıfır Bölüm 03 bilgi sızıntısı** garantiler.
- `ms_apply_choice(...)` — `rel_deltas["rasim"]`, `set_ch03_route`, `set_ch03_ending` desteği.

---

## 2. Görsel Varlık Stratejisi — İki Seçenek (Onay Kapısı 1 Kararı)

### Seçenek 1 (Önerilen — Hibrit: Yalnızca 1 Adet 2×2 Görsel Çağrısı + %100 Sıfır-Kota Kodla Üretim)
- **Tek bir 2×2 `generate_image` çağrısı** (`ms_ch03_option1_2x2`):
  1. **Rasim Usta** (`game/images/characters/rasim.png`) — 70 yaşında, sıcak bakışlı emekli makas şefi, beyaz sakal, lacivert yün kazak, eski demiryolu kasketi ve el feneri (şeffaf RGBA sprite).
  2. **Saat Kulesi Mekanizma Odası** (`game/images/bg/bg_c3_clock_tower.webp`, `1920×1080`) — Dev pirinç saat çarkları, içeriden bakılan ışıklı dev kadran camı, yağmurlu şehir silueti.
  3. **Eski Makas Kulübesi** (`game/images/bg/bg_c3_signal_box.webp`, `1920×1080`) — Sarmaşıklı taş demiryolu makas kulübesi, mekanik demir makas kolları, sıcak gaz lambası ve gece sisli raylar.
  4. **Kıyı Feneri İskelesi — Gitmediğin Yer** (`game/images/bg/bg_c3_coastal_pier.webp`, `1920×1080`) — Islak rayların deniz kıyısındaki yarım kalmış taş iskelede bittiği, uzakta sıcak kehribar deniz feneri ve gümüş ay ışığı yansıyan Sezon 1 Final mekânı.
- **%100 Yerel Kodla (0 Görsel Kotası — `tools/build_ch03_assets.py`):**
  - `bg_c3_dawn_station.webp` (`1920×1080`) — Gün doğumu altın-pembe ışıklı istasyon ön cephesi (0 kota renk/ışık derecelendirme).
  - **7 adet yüksek çözünürlüklü gizem prop'u** (`game/images/props/prop_c3_*.png`):
    1. `prop_c3_founding_plaque.png` (`1966 · 00:17` Pirinç Kuruluş Plaketi)
    2. `prop_c3_two_tickets.png` (Yan Yana İki Boş `00:17 / PERON 03` Bileti)
    3. `prop_c3_spur_map.png` (İptal Edilen Kıyı Hattı Haritası — Peron 3 → Kıyı Feneri)
    4. `prop_c3_escapement_pin.png` (Onarılan 17. Diş & Pirinç Eşapman Pimi)
    5. `prop_c3_halit_blueprint.png` (Mimar Halit Bey'in 1966 Mavi Ozalit Planı — `00:05 Vapur + 12 dk = 00:17`)
    6. `prop_c3_conductor_log.png` (Peron 3 Kondüktör Seyir Defteri)
    7. `prop_c3_brass_token.png` (1966 Pirinç Kuruluş Jetonu)
  - **Canlı ATL Görsel Efektler (0 Kota):**
    - `fx_dawn_glow.png` — Sıcak gün doğumu ışık huzmesi ve şafak sisi.
    - **Canlı `00:17 → 00:18 → 00:19` Yürüyen Saat Animasyonu (`screen clock_release_overlay` veya canlı ATL):** 17 yıl sonra yelkovanın ilk kez titreyip takılmadan `00:18` ve `00:19`'a ilerleyişini gösteren sinematik kod-animasyonu!

### Seçenek 2 (Saf 0 Görsel Kotası)
- Yeni AI çağrısı yapılmaz; mevcut 14 sahne gün doğumu / sisli kıyı / kule ışıklarıyla kodla derecelendirilir, Rasim Usta sahnede ses/anlatı ve portresiz fener ışığı vurgusuyla sunulur, 7 prop ve canlı saat animasyonu tamamen kodla çizilir.

---

## 3. Arayüz & Ren'Py Ekran Güncellemeleri (`game/screens.rpy`)

- **`main_menu`:** `BÖLÜM 03 — 00:19 / PERON 3'ÜN ÖTESİ` düğmesi + Sonlar sayacı **`X/9`**.
- **`ch03_start_picker`:** Bölüm 02'nin 3 finalinden birini seçerek doğrudan Bölüm 03'e başlama ekranı.
- **`ch02_end_card`:** `Bölüm 03'e Devam Et →` kesintisiz geçiş düğmesi (`ch02_climax_and_endings.rpy` içinde `if _return == "continue_ch03": jump ch03_start`).
- **`clues_screen`:** Üç sekmeli defter (`Bölüm 01 (x/7)` · `Bölüm 02 (y/7)` · `Bölüm 03 (z/7)`) + 5 karakter ilişki satırı (`Eylül`, `Kemal`, `Arda`, `Nevin`, `Rasim`).
- **`endings_gallery`:** Üç bölümlü Sezon 1 Sonlar Galerisi (`9/9` final).
- **`game_menu`:** Dinamik bölüm başlığı (`00:17 / SON SEFER`, `00:18 / YIRTIK SAYFA`, `00:19 / PERON 3'ÜN ÖTESİ`).
- **`ch03_end_card` & `season1_epilogue_card`:** Sezon 1 Final Kartı + tamamlanan tüm Sezon 1 istatistik özeti (`21` ipucu, `9` final, karakter kapanış notları).

---

## 4. Ses Tasarımı (`game/story_state.rpy` & `docs/AUDIO_MANIFEST.md`)
Mevcut 10 drop-in `.ogg` cue korunur, Bölüm 03 için **2 yeni opsiyonel `.ogg` cue** eklenir (toplam 12 cue, eksik dosyada 0 çökme):
- `sea_waves.ogg` (`ambient`) — Kıyı Feneri İskelesi gece/şafak hafif dalga ve rüzgâr sesi.
- `dawn_piano.ogg` (`music`) — Sezon 1 Finali için sıcak, umutlu, sade gün doğumu piyano teması.

---

## 5. Dosya Yapısı & Doğrulama Planı
- Yeni betik dosyaları (`game/scripts/`):
  - `ch03_opening.rpy`
  - `ch03_route_tower.rpy`
  - `ch03_route_signal.rpy`
  - `ch03_route_train.rpy`
  - `ch03_climax_and_endings.rpy`
- `tools/verify_renpy_project.py` 3 bölüme genişletilecek:
  - Tüm `21` `.rpy` dosyası, `19/19` HD sahne, `6/6` şeffaf RGBA sprite, `21/21` ipucu, `9/9` final, `3/3` bağımsız B3 devri, `0` kırık hedef, `0` yasak klişe, `0` bilgi sızıntısı ve tüm 9 rotanın süre/birim ölçümü otomatik test edilecek.
