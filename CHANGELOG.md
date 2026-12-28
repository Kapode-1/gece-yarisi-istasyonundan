# Değişiklik Günlüğü (CHANGELOG)

## `v1.4.0-season1` — 2026-12-28 (18 Sahne 2.5D Derinlik & Canlı ATL Sahne Hareketleri)

### Ren'Py 8.6.2 GL2 2.5D Derinlik & Canlı Sahne İçi Aksiyonlar (0 `.webm` / 0 `Movie()`)
- **Tam 18 Sahne 2.5D Katmanlandırma (31 Katman & ATL Öğesi, ~2.3 MB VRAM-dengeli `1280×720` WebP):** Kademe 1'deki 10 ana sahne (yağmurlu şehir yürüyüşü, istasyon kapısı canlı `00:17` saati, Peron 1 çark derinliği, Peron 2 sis kayması, Peron 3 yaklaşan lokomotif + açılan vagon kapısı, gişe bilet düşüşü, saydam pencereli hareketli vagon yolculuğu, serbest kalan Saat Kulesi sarkaç/çark/ibre zinciri, dönen Kıyı Feneri ışığı + şafak gökyüzü, gün doğumu istasyon huzmeleri) ve Kademe 2'deki 8 iç mekân sahnesi (CRT osiloskoplar, sallanan saatçi sarkaçları, lamba/fener haleleri, 3 numaralı makas kolu çekilişi) gerçek GL2 `perspective True` + `xpos`/`ypos`/`zpos` + `zzoom True` kamerasıyla canlandırıldı.
- **Benzersiz `fx_*` Etiket Mimarisi & Piksel-Kilitli Yerleşim:** Ren'Py'de aynı `fx` etiketi altında efektlerin birbirini silme hatası tüm projede benzersiz `fx_*` etiketlerine geçilerek kökten giderildi; saat ibreleri, CRT dalgaları, sarkaçlar ve deniz feneri `ms_bg_world_pos()` ile arka plana sub-pixel kilitlendi.
- **Zorunlu Kamera Sıfırlama Güvenliği:** Her `scene` geçişi ve her `call screen` (inceleme, bulmaca, ara sahne, bölüm sonu) öncesi `camera at ms_cam3d_reset` (`perspective None`) garantisi eklendi ve `verify_renpy_project.py` ile otomatik denetlendi.

## `v1.3.0-season1` — 2026-12-28 (Kapsamlı Kalite, Görsel, Ses, Bulmaca & Animasyon Revizyonu)

### Kod, Rollback, Kronoloji & Altyapı
- **Taşınabilir Araçlar & CI:** `tools/` altındaki tüm 10 Python betiğinden sabit dosya yolları kaldırıldı (`Path(__file__).resolve().parent.parent`); `.github/workflows/build-rc.yml` içindeki geçici symlink hilesi temizlendi.
- **Karakter Çakışma & Kronoloji Düzeltmeleri:** Bölüm 03 `c3_s03_the_five_at_midnight` sahnesinde Kemal'in Deniz'in üstüne binmesi giderildi; Rasim Usta'nın yaşı ve 1966–1967 altmış yıllık zaman çizelgesi `docs/CANON_TIMELINE.md` ile tam hizalandı.
- **Rollback, Android Kalıcılık & `F1` Yardım:** `active_speaker_tag` rollback-uyumlu `default` değişkenine alındı; `persistent` kayıtları Android için anında `renpy.save_persistent()` ile yazılıyor; 30+ dinamik `text` bileşenine `substitute False` koruması ve PC `F1` için temalı `screen help():` eklendi.

### Diyalog Kutusu, Karakter Kadrajı & Arayüz
- **Ferah Diyalog Kutusu & Göğüs/Bel Kadrajı:** Diyalog kutusu PC'de `225 px`, mobilde `258 px` yüksekliğe indirildi; tüm karakter portrelerinin üstündeki 220–275 px boş şeffaf alan kırpılıp göz hizası eşitlendi (PC ve mobilde karakterlerin %70–80'i net görünür).
- **UI Alpha Düzeltmeleri & Mobil Uyum:** `panel_dialogue.png`, `btn_choice_hover.png` ve `fx_flashback_frame.png` üzerindeki şeffaf şerit hataları `Image.alpha_composite` ile giderildi; `preferences`, `endings_gallery` ve `memories_gallery` ekranlarına mobil (`small`/`touch`) ölçekleme eklendi; keşfedilmemiş inceleme noktaları yumuşak nabız animasyonlu ve tüm hotspotlar `y ≤ 660` güvenli bölgesinde.

### Yüksek Çözünürlüklü Arka Planlar, Yeni İfadeler, Proplar & Android
- **Keskin Tekil 16:9 Arka Planlar:** Bulanık ve aşırı `UnsharpMask` yemiş sahneler (özellikle gerçek gündüz `bg_c2_daylight_gate`, `bg_c3_coastal_pier`, `bg_last_train`, `bg_platform_3`, `bg_c3_clock_tower` ve diğer bulanık sahneler) tekil tam kadraj 16:9 yüksek çözünürlüklü WebP olarak yenilendi.
- **Yeni Karakter İfadeleri & Proplar:** `deniz_tense`, `deniz_soft`, `arda_excited`, `arda_shocked`, `rasim_warm`, `eylul_warm` ifadeleri eklendi; 6 kusurlu prop (`prop_c3_spur_map`, `prop_c2_station_seal`, `prop_c2_archive_key`, `prop_clock_dial*.png`, `prop_c3_escapement_pin`, `prop_c3_two_tickets`), `android-presplash.jpg` ve şeffaf `android-icon_foreground.png` düzeltildi.

### Ses Paketi, 4 Yeni Bulmaca & Sinematik Animasyonlar
- **17 / 17 Mastering'li `.ogg` Paketi (44.1 kHz Stereo):** Rahatsız edici anons çanı, karanlık şafak piyanosu ve dengesiz ortamlar değiştirildi; `mystery_tension.ogg`, `warm_memory.ogg` ve 3 arayüz efekti (`ui_click`, `page_turn`, `puzzle_success`) eklendi.
- **4 Yeni Özgün Mini Bulmaca & Zenginleştirilmiş İnceleme:** `puzzle_contradiction_match`, `puzzle_signal_tuner`, `puzzle_gear_align` ve `puzzle_switch_levers` tüm rotalara dengeli biçimde dağıtıldı; her inceleme sahnesi 2–3 anlamlı noktaya çıkarıldı.
- **Sinematik Hareketler:** Giriş/çıkış kaydırma transformları, 35–45 kilit satıra yayılan tepki animasyonları, kamera pan/titreme efektleri, hatasız dönen arka plan çarkı ve ATL ekran geçişleri eklendi.

## `v1.2.0-season1-rc1` — 2026-12-27 (Dalga 1–3 Kalite Revizyonu & RC1 Ön Sürümü)

- **Dalga 1 (Ses, Arayüz & Rollback):** 12 ses dosyası LUFS/peak mastering, lisans künyesi ekranı, mobil HUD *Geri Al* düğmesi, kayıt yuvası metaverisi/silme, Bölüm 03 çift final seçeneği düzeltmesi.
- **Dalga 2 (Sanat Yönetimi & Performans):** Saat tutarlılığı (`00:17`), portre ölçek hizalaması, ilk duygu ifadeleri (`eylul_hurt`, `kemal_guilty`, `nevin_stern`), 960×540 FX doku bellek optimizasyonu.
- **Dalga 3 (Anlatı, Dallanma & Bulmaca):** `CANON_TIMELINE.md`, 74 bayrak denetimi, `rel_rasim` entegrasyonu, Bölüm 2 şifresinin `2009` olarak özgünleştirilmesi, `known_facts` sızıntı koruması.

## `v1.1.0-season1` — 2026-12-27 (Canlı Test Düzeltmeleri, 12/12 Gerçek Ses Paketi & Sinematik Yükseltme)

### Kritik Hata Düzeltmeleri
- **İki Boş Peron 3 Bileti (`hs_c3_two_tickets`) Çökmesi Giderildi:** Ren'Py 8.6.2'de `[ GİTMEDİĞİN YER ]` metninin Python ifadesi sanılarak `SyntaxError` fırlatmasına yol açan köşeli parantez sorunu `«GİTMEDİĞİN YER»` olarak değiştirildi ve tüm dinamik katalog/ekran metinlerine `substitute False` koruması eklendi.
- **Otomatik Köşeli Parantez Koruması:** `tools/verify_renpy_project.py` içine katalog ve diyalog satırlarında kaçırılmamış `[...]` tarayıcısı eklendi (`0` risk).

### Gerçek Ses & Müzik Paketi (12 / 12 Ogg Vorbis)
- **Tüm 12 ses dosyası (`game/audio/*.ogg`)** Wikimedia Commons (CC0 / CC-BY / CC-BY-SA / Public Domain) kaynaklarından indirilip doğrudan projeye entegre edildi (`game/audio/CREDITS.txt` tam lisans atıflarıyla güncellendi):
  - **Müzik:** `ambient_theme.ogg` (Erik Satie – Gymnopédie No. 3), `dawn_piano.ogg` (Beethoven – Ay Işığı Sonatı).
  - **Ortam:** `rain_loop.ogg`, `station_ambience.ogg`, `morning_harbor.ogg`, `sea_waves.ogg`.
  - **Efektler:** `distant_train.ogg`, `clock_tick.ogg`, `footsteps.ogg`, `door_open.ogg`, `station_announcement.ogg`, `brass_chime.ogg`.

### Oynanış, Bulmaca, Flashback & Arayüz İyileştirmeleri
- **Diyalog Kutusu Hizalama:** `screen say` içindeki konuşma metni dikey olarak dengeli biçimde ortalandı (`yalign 0.5`), isim etiketi üst kenara temizce sabitlendi.
- **Gizemli Arama Modu (`inspect_scene_screen`):** İncelenecek nesnelerin isimleri artık baştan açıkça gösterilmiyor; sahne üzerinde hafif parıltı noktaları olarak gizleniyor. İstenirse alttaki **"İpucu Göster"** düğmesiyle açılabiliyor.
- **3 Etkileşimli Pirinç Kilit Bulmacası (`puzzle_dial_lock`):** B1 Arşiv mandalı (`0017`), B2 Rıfat Usta'nın alt raf kilidi (`2009` — v1.2.0'da güncellendi) ve B3 Mimar Halit Bey'in ozalit sandığı (`1966`) için 4 haneli pirinç kadran bulmacaları eklendi.
- **Tam Ekran Belge / Fotoğraf / Mektup Görüntüleyici (`prop_lightbox`):** İnceleme panelinde ve *Bilet & Notlar* defterinde herhangi bir belge, bilet, fotoğraf ya da mektup görseline tıklayarak tam ekran yakınlaştırma açılabiliyor.
- **Görsel Flashback Sahneleri:** Eylül (7 yıl önce) ve Nevin (17 yıl önce) geçmişi anlatırken `fx flashback_frame` sinematik anı kesitleri devreye giriyor.
- **Canlı Saat Geçiş Ara Sahneleri (`clock_transition_cutscene`):** `00:16 → 00:17` istasyon girişi ve `00:18 → 00:19` şafak dönüşümü canlı animasyonlu saat ara sahnesiyle açılıyor.
- **Karakter Tepki Animasyonları (`ms_react_*`):** Şaşırma (`ms_react_shock`), iç çekme (`ms_react_sigh`), onaylama (`ms_react_nod`), ürperme (`ms_react_shiver`) ve öne eğilme (`ms_react_lean`) ATL tepkileri eklendi.
- **Arka Plan Keskinleştirme & Hareketli Ortam Efektleri:** 18/18 HD `1920×1080` WebP arka plan YCbCr parlaklık kanalı üzerinden çok aşamalı keskinleştirildi (`tools/upgrade_v11_visuals.py`); süpüren güneş/ay ışığı (`ms_fx_sunbeams_sweep`) ve rüzgâr çizgileri (`fx wind_gusts`) eklendi.

## `v1.0.0-season1` — 2026-12-27 (Sezon 1 Tam Sürüm + Atmosfer & Cila)

### Tamamlanan Bölümler
- **Bölüm 01 — `00:17 / Son Sefer`:** 9 sahne, 3 araştırma rotası, 7 ipucu, 4 inceleme sahnesi, 3 özgün final (`EYLÜL'ÜN YOLU`, `KAYIP KAYIT`, `GİTMEDİĞİN YER`).
- **Bölüm 02 — `00:18 / Yırtık Sayfa`:** Bölüm 01'den kesintisiz devir + Ana Menüden doğrudan başlatma (`ch02_start_picker`), yeni karakter **Nevin**, 9 sahne, 3 rota, 7 yeni ipucu, Rıfat Usta'nın açılmış veda mektubu (`letter_modal`), 3 özgün final (`SAHİBİNE ULAŞAN ZARF`, `KIRILAN SUSKUNLUK`, `İKİNCİ BİLET`).
- **Bölüm 03 — `00:19 / Peron 3'ün Ötesi` *(Sezon 1 Finali)*:** Bölüm 02'den kesintisiz devir + Ana Menüden doğrudan başlatma (`ch03_start_picker`), yeni tanık **Rasim Usta**, 9 sahne, 3 rota, canlı `00:17 → 00:18 → 00:19` saat serbest kalış doruğu (`clock_release_modal`), 7 yeni ipucu ve 3 Sezon 1 Finali (`SABAH TRENİ`, `SAAT USTASININ MİRASI`, `AÇIK UFUK`).

### Atmosfer & Cila Katmanı (0 Ek Görsel Kotası)
- **Canlı Karakter Nefesi & Odak:** `SpeakerFocusMatrix` üzerine her karakter için faz-farklı doğal nefes animasyonu ve yumuşak odak geçişi.
- **Sinematik Kamera Hareketi:** Peron 3 hareketli vagon sahnesi için `ms_cam_train_sway` ve `ms_cam_gentle_zoom` ATL kamera hareketleri.
- **Hatıra & CG Galerisi (`memories_gallery` + `cg_lightbox`):** Tüm 3 bölümden 12 simgesel anıyı kalıcı olarak toplayan galeri ve tam ekran lightbox görüntüleyici.
- **Ses Paketi Hazırlığı:** Ayarlar ekranında canlı `Ses Paketi Durumu (X / 12 .ogg)` göstergesi, `game/audio/audio_pack_sources.json`, `game/audio/CREDITS.txt` ve tek komutluk `tools/prepare_audio_pack.py` FFmpeg normalleştirici.

### Doğrulama
- `21` `.rpy` dosyası, `357` Python bloğu, `18/18` HD `1920×1080` WebP sahne, `6/6` şeffaf RGBA sprite, `21/21` ipucu, `9/9` kalıcı final, `12/12` Hatıra/CG kartı, `0` sözdizimi/grafik/kanon/bilgi-sızıntısı hatası.
