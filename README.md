# Gece Yarısı İstasyonundan — SEZON 1 (Tam Sürüm: Bölüm 01 + 02 + 03)

> *“Zaman bazen raylarda değil, söylenmeyen bir cümlede durur.”*  
> *“Bir sayfa defterden yırtılınca yaşanmamış olmaz; sadece okunacağı geceyi bekler.”*  
> *“Raylar bir yerde biter; sonrası trenin değil, yürümeye cesaret edenin yoludur.”*  
> **YAMORA Original Games** · Bağımsız PC & Mobil Sinematik Görsel Roman (**Ren'Py 8.3+ · `v1.1.0-season1`**)

## Proje Özeti

Bu klasör, **Gece Yarısı İstasyonundan** oyununun web sitesinden tamamen bağımsız, doğrudan **PC (Windows / macOS / Linux)** ve **Mobil (Android / iOS)** için paketlenebilir tam **Sezon 1 Ren'Py 8.3+** projesidir.

- **Üç Eksiksiz, Kesintisiz Bağlı Bölüm (~60–70 dakika tek rota oynanışı):**
  - **Bölüm 01 — `00:17 / Son Sefer`:** 9 sahne, 3 araştırma rotası, 7 ipucu, 3 özgün final (`EYLÜL'ÜN YOLU`, `KAYIP KAYIT`, `GİTMEDİĞİN YER`).
  - **Bölüm 02 — `00:18 / Yırtık Sayfa`:** Bölüm 01'in tüm 3 finalinden kesintisiz devir + Ana Menüden bağımsız başlatma (`ch02_start_picker`), yeni karakter **Nevin**, 9 sahne, 3 rota, 7 yeni ipucu ve 3 özgün final (`SAHİBİNE ULAŞAN ZARF`, `KIRILAN SUSKUNLUK`, `İKİNCİ BİLET`).
  - **Bölüm 03 — `00:19 / Peron 3'ün Ötesi` *(Sezon 1 Finali)*:** Bölüm 02'nin tüm 3 finalinden kesintisiz devir + Ana Menüden bağımsız başlatma (`ch03_start_picker`), yeni tanık **Rasim Usta**, 9 sahne, 3 rota, canlı `00:17 → 00:18 → 00:19` saat serbest kalış sahnesi (`clock_release_modal`), 7 yeni ipucu ve 3 Sezon 1 Finali (`SABAH TRENİ`, `SAAT USTASININ MİRASI`, `AÇIK UFUK`).
- **Sıfır-Kota Hibrit Sanat & Sinematik Efekt Hattı:**
  - **18 adet keskinleştirilmiş `1920×1080` WebP sahne** (9 B1 + 5 B2 + 4 B3) ve **6 adet şeffaf RGBA anime karakter portresi** (`Deniz`, `Eylül`, `Kemal`, `Arda`, `Nevin`, `Rasim Usta`).
  - **Canlı Karakter Tepkileri & Ortam Efektleri:** Şaşırma/ürperme/iç çekme ATL animasyonları, süpüren ay/güneş ışıkları, rüzgâr çizgileri, yağmur derinliği, görsel **Flashback** kesitleri ve canlı **`00:16→00:17` / `00:18→00:19` saat geçiş ara sahneleri**.
- **Oynanış, Bulmaca & Motor Özellikleri:**
  - 12 sahnede **Gizemli Arama Modu** (`Inspect` — gizli parıltı noktaları + isteğe bağlı *İpucu Göster* anahtarı) ve **Tam Ekran Belge/Fotoğraf/Mektup Büyütme (`prop_lightbox`)**.
  - 3 bölüm boyunca **etkileşimli 4 haneli pirinç kilit bulmacaları (`puzzle_dial_lock`)**.
  - **21 anlamlı ipucunu** 3 bölüm sekmesiyle (`B1 7/7 · B2 7/7 · B3 7/7`) saklayan **Bilet & Notlar** defteri, **12 kartlık Hatıra/CG Galerisi** ve **9/9 kalıcı Sonlar Galerisi**.

---

## Hızlı Başlatma (PC & Mobil)

### PC (Windows / macOS / Linux)
1. [Ren'Py 8.3+](https://www.renpy.org/latest.html) SDK'sını açın.
2. **Tercihler → Projeler Dizini** olarak bu klasörün üst dizinini seçin, **`gece-yarisi-istasyonundan`** projesini seçip **Projeyi Başlat (Launch Project)** deyin.
3. Dağıtım paketi için **Dağıtımları İnşa Et (Build Distributions)** seçeneğini kullanın.

### Android (APK / Google Play AAB) & iOS
1. Ren'Py Launcher → **Android** → SDK kurulumu → [`android.json`](android.json) (`tr.com.yamora.geceyarisiistasyonundan`, yatay `sensorLandscape`) otomatik okunur → **Paket İnşa Et**.
2. iOS için macOS + Xcode üzerinden Ren'Py Launcher → **iOS** paketleme akışı kullanılır.

---

## Gerçek Ses & Müzik Paketi (12 / 12 Dâhil)

Tüm 12 gerçek `.ogg` (Ogg Vorbis) dosyası `game/audio/` klasörüne gömülüdür ve tam Wikimedia Commons (CC0 / CC-BY / CC-BY-SA / Public Domain) atıfları `game/audio/CREDITS.txt` dosyasında yer alır:
- **Ortam (`ambient`):** `rain_loop.ogg`, `station_ambience.ogg`, `morning_harbor.ogg`, `sea_waves.ogg`
- **Müzik (`music`):** `ambient_theme.ogg`, `dawn_piano.ogg`
- **Efektler (`sound`):** `distant_train.ogg`, `clock_tick.ogg`, `footsteps.ogg`, `door_open.ogg`, `station_announcement.ogg`, `brass_chime.ogg`

---

## Klasör Yapısı

```text
gece-yarisi-istasyonundan/
├── android.json                           # Ren'Py RAPT Android yapılandırması (v1.1.0)
├── README.md                              # Kurulum ve PC/Mobil derleme kılavuzu
├── game/
│   ├── options.rpy                        # Ren'Py 8.3+ proje ayarları (v1.1.0-season1)
│   ├── gui.rpy                            # Gotik-anime renk paleti, fontlar & mobil ölçek
│   ├── story_state.rpy                    # StoryState v3, 21 ipucu, 12 inceleme sahnesi, 9 final, bulmaca & 12 ses cue'su
│   ├── characters_and_visuals.rpy         # 6 karakter, 18 HD sahne, tepki animasyonları, flashback & saat/rüzgâr FX
│   ├── screens.rpy                        # 30 PC & Mobil ekranı (prop_lightbox, clock_transition, puzzle_dial_lock, galeri)
│   ├── script.rpy                         # Bölüm 01 giriş noktası (`label start`)
│   ├── scripts/                           # 15 hikâye betiği (5 B1 + 5 B2 + 5 B3)
│   ├── images/                            # 18 keskinleştirilmiş WebP sahne, 6 RGBA sprite, 24+ prop, FX & 9-slice UI
│   ├── gui/window_icon.png                # 00:17 gotik istasyon saati uygulama ikonu
│   ├── fonts/                             # Türkçe tam destekli gömülü TTF fontları
│   └── audio/                             # 12/12 gerçek Wikimedia Commons CC0/CC-BY/PD .ogg ses dosyası + CREDITS.txt
├── tools/
│   ├── build_assets.py                    # Bölüm 01 varlık hattı
│   ├── build_procedural_art.py            # 0-kota UI, B1 prop & FX üreticisi
│   ├── build_ch02_assets.py               # Bölüm 02 hibrit + 0-kota üreticisi
│   ├── build_ch03_assets.py               # Bölüm 03 hibrit + 0-kota şafak/prop/00:18 kadran üreticisi
│   ├── render_ch02_previews.py            # Bölüm 02 oyun içi görsel doğrulama önizleyicisi
│   ├── render_ch03_previews.py            # Bölüm 03 oyun içi görsel doğrulama önizleyicisi
│   └── verify_renpy_project.py            # Otomatik 3-bölüm (Sezon 1) doğrulayıcısı
└── docs/                                  # B1, B2 (docs/ch02/) ve B3 (docs/ch03/) tam üretim belgeleri
```
