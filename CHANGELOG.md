# Değişiklik Günlüğü (CHANGELOG)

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
