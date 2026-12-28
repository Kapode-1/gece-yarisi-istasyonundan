# Gece Yarısı İstasyonundan — SEZON 1 (Tam Sürüm: Bölüm 01 + 02 + 03)

> *“Zaman bazen raylarda değil, söylenmeyen bir cümlede durur.”*  
> *“Bir sayfa defterden yırtılınca yaşanmamış olmaz; sadece okunacağı geceyi bekler.”*  
> *“Raylar bir yerde biter; sonrası trenin değil, yürümeye cesaret edenin yoludur.”*  
> **YAMORA Original Games** · Bağımsız PC & Mobil Sinematik Görsel Roman (**Ren'Py 8.3+ · `v1.4.0-season1`**)

## Proje Özeti

Bu klasör, **Gece Yarısı İstasyonundan** oyununun web sitesinden tamamen bağımsız, doğrudan **PC (Windows / macOS / Linux)** ve **Mobil (Android / iOS)** için paketlenebilir tam **Sezon 1 Ren'Py 8.3+** projesidir.

- **Üç Eksiksiz, Kesintisiz Bağlı Bölüm (~60–70 dakika tek rota oynanışı):**
  - **Bölüm 01 — `00:17 / Son Sefer`:** 9 sahne, 3 araştırma rotası, 7 ipucu, 3 özgün final (`EYLÜL'ÜN YOLU`, `KAYIP KAYIT`, `GİTMEDİĞİN YER`).
  - **Bölüm 02 — `00:18 / Yırtık Sayfa`:** Bölüm 01'in tüm 3 finalinden kesintisiz devir + Ana Menüden bağımsız başlatma (`ch02_start_picker`), yeni karakter **Nevin**, 9 sahne, 3 rota, 7 yeni ipucu ve 3 özgün final (`SAHİBİNE ULAŞAN ZARF`, `KIRILAN SUSKUNLUK`, `İKİNCİ BİLET`).
  - **Bölüm 03 — `00:19 / Peron 3'ün Ötesi` *(Sezon 1 Finali)*:** Bölüm 02'nin tüm 3 finalinden kesintisiz devir + Ana Menüden bağımsız başlatma (`ch03_start_picker`), yeni tanık **Rasim Usta**, 9 sahne, 3 rota, canlı `00:17 → 00:18 → 00:19` saat serbest kalış sahnesi (`clock_release_modal`), 7 yeni ipucu ve 3 Sezon 1 Finali (`SABAH TRENİ`, `SAAT USTASININ MİRASI`, `AÇIK UFUK`).
- **Yüksek Çözünürlüklü Sanat & Sinematik Efekt Hattı:**
  - **18 adet tekil tam kadraj `1920×1080` WebP sahne** (9 B1 + 5 B2 + 4 B3) ve **6 karakter için 15 şeffaf RGBA ifade portresi** (`Deniz`, `Eylül`, `Kemal`, `Arda`, `Nevin`, `Rasim Usta`).
  - **Canlı Karakter Tepkileri & Ortam Efektleri:** Giriş/çıkış kaydırma hareketleri, 35+ sahne tepkisi (`shock`, `sigh`, `nod`, `shiver`, `lean`), kamera pan/zoom/salınım, süpüren ay/güneş ışıkları, rüzgâr çizgileri, yağmur derinliği, görsel **Flashback** kesitleri ve canlı **`00:16→00:17` / `00:18→00:19` saat geçiş ara sahneleri**.
- **Oynanış, Bulmaca & Motor Özellikleri:**
  - 12 sahnede **2–3 noktalı Gizemli Arama Modu** (`Inspect` — nabız atan parıltı noktaları + isteğe bağlı *İpucu Göster* anahtarı) ve **Tam Ekran Belge/Fotoğraf/Mektup Büyütme (`prop_lightbox`)**.
  - 3 bölüm boyunca **5 farklı etkileşimli bulmaca mekaniği:** 4 haneli pirinç kilit (`puzzle_dial_lock`), çelişki/belge eşleştirme (`puzzle_contradiction_match`), analog sinyal ayarlayıcı (`puzzle_signal_tuner`), 60 dişli pirinç çark hizalama (`puzzle_gear_align`) ve 1966 makas kolu dizisi (`puzzle_switch_levers`).
  - **21 anlamlı ipucunu** 3 bölüm sekmesiyle (`B1 7/7 · B2 7/7 · B3 7/7`) saklayan **Bilet & Notlar** defteri, **12 kartlık Hatıra/CG Galerisi**, **9/9 kalıcı Sonlar Galerisi** ve PC `F1` Yardım ekranı.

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

## Gerçek Ses & Müzik Paketi (17 / 17 Dâhil — 44.1 kHz Stereo)

Tüm 17 `.ogg` (Ogg Vorbis) dosyası `game/audio/` klasörüne gömülüdür ve tam lisans atıfları `game/audio/CREDITS.txt` ile oyun içi *Lisanslar & Künye* ekranında yer alır:
- **Ortam (`ambient`):** `rain_loop.ogg`, `station_ambience.ogg`, `morning_harbor.ogg`, `sea_waves.ogg`
- **Müzik (`music`):** `ambient_theme.ogg`, `dawn_piano.ogg`, `mystery_tension.ogg`, `warm_memory.ogg`
- **Efektler (`sound`):** `distant_train.ogg`, `clock_tick.ogg`, `footsteps.ogg`, `door_open.ogg`, `station_announcement.ogg`, `brass_chime.ogg`, `ui_click.ogg`, `page_turn.ogg`, `puzzle_success.ogg`

---

## Klasör Yapısı

```text
gece-yarisi-istasyonundan/
├── android.json                           # Ren'Py RAPT Android yapılandırması (v1.3.0)
├── README.md                              # Kurulum ve PC/Mobil derleme kılavuzu
├── game/
│   ├── options.rpy                        # Ren'Py 8.3+ proje ayarları (v1.3.0-season1)
│   ├── gui.rpy                            # Gotik-anime renk paleti, fontlar & PC/Mobil ölçek
│   ├── story_state.rpy                    # StoryState v3, 21 ipucu, 12 inceleme sahnesi, 9 final, 5 bulmaca & 17 ses cue'su
│   ├── characters_and_visuals.rpy         # 6 karakter (15 ifade), 18 HD sahne, tepki/giriş animasyonları & kamera FX
│   ├── screens.rpy                        # PC & Mobil ekranları (5 bulmaca, prop_lightbox, help, galeri, lisans)
│   ├── script.rpy                         # Bölüm 01 giriş noktası (`label start`)
│   ├── scripts/                           # 15 hikâye betiği (5 B1 + 5 B2 + 5 B3)
│   ├── images/                            # 18 HD WebP sahne, 15 RGBA ifade sprite, 24+ prop, FX & 9-slice UI
│   ├── gui/window_icon.png                # 00:17 gotik istasyon saati uygulama ikonu
│   ├── fonts/                             # Türkçe tam destekli gömülü TTF fontları
│   └── audio/                             # 17/17 mastering'li .ogg ses dosyası + CREDITS.txt
├── tools/
│   ├── build_assets.py                    # Bölüm 01 varlık hattı
│   ├── build_procedural_art.py            # UI, B1 prop & FX üreticisi
│   ├── build_ch02_assets.py               # Bölüm 02 varlık üreticisi
│   ├── build_ch03_assets.py               # Bölüm 03 varlık üreticisi
│   ├── render_qa_previews.py              # PC + Mobil görsel QA önizleme üreticisi
│   └── verify_renpy_project.py            # Otomatik 3-bölüm (Sezon 1) doğrulayıcısı
└── docs/                                  # B1, B2 (docs/ch02/) ve B3 (docs/ch03/) tam üretim belgeleri
```
