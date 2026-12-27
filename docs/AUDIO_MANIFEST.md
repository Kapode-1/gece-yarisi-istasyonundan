# GECE YARISI İSTASYONUNDAN — AUDIO MANIFEST (SEZON 1 SES VARLIK BELGESİ)

**Klasör Yolu:** `game/audio/`  
**Yönetici Modül:** `game/story_state.rpy` (`AUDIO_FILES`, `ms_play_music`, `ms_play_ambient`, `ms_play_sfx`, `ms_stop_all_audio`)  
**Kanallar:** `music` (müzik), `ambient` (döngüsel ortam — `sfx` mikserine bağlı, efektlerle çakışmaz), `sound` (tek seferlik SFX)  
**Kapsam:** Tam Sezon 1 — Bölüm 01 (`00:17`), Bölüm 02 (`00:18`), Bölüm 03 (`00:19`)  
**Durum:** Gerçek `.ogg` ses dosyaları henüz projeye eklenmedi.

> [!NOTE]
> Üretim belgesi Bölüm 12.2 gereği sentetik bip sesleri veya yapay yağmur/piyano taklitleri **üretilmemiştir**. `game/story_state.rpy` her oynatma çağrısından önce `renpy.loadable(path)` denetimi yapar; eksik ses dosyalarını sessizce atlar ve oyunu asla çökertmez. Aşağıdaki **12 `.ogg` dosyası** `game/audio/` klasörüne bırakıldığında ek kod değişikliği gerekmeden otomatik olarak devreye girer.

---

## Gerekli 12 Ses Dosyası (8 B1 + 2 B2 + 2 B3)

| # | Dosya Yolu | Kanal | Döngü | Önerilen Karakter / Atmosfer | Kullanıldığı Sahneler |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `game/audio/rain_loop.ogg` | `ambient` | Evet | Yumuşak gece yağmuru, ıslak taş ve pencere camı dokusu | B1 Sahne 01 |
| 2 | `game/audio/station_ambience.ogg` | `ambient` | Evet | Geniş, sakin gotik taş gar holünün düşük iç uğultusu | B1, B2 & B3 istasyon sahneleri |
| 3 | `game/audio/morning_harbor.ogg` | `ambient` | Evet | Yağmur sonrası sakin sabah rıhtımı, serin esinti ve uzak martılar | B2 Sahne 01; B3 Final 07 & 08 |
| 4 | `game/audio/sea_waves.ogg` | `ambient` | Evet | Kıyı Feneri İskelesi gece/şafak dingin dalga ve deniz esintisi | B3 Sahne 07A/B/C, 08, Final 09 |
| 5 | `game/audio/ambient_theme.ogg` | `music` | Evet | Minimal melankolik piyano ve hafif ambient doku | B1, B2 & B3 duygusal sahneler |
| 6 | `game/audio/dawn_piano.ogg` | `music` | Evet | Sezon 1 Finali için sıcak, umutlu, sade gün doğumu piyano teması | B3 Sahne 08 & 3 Sezon 1 Finali |
| 7 | `game/audio/distant_train.ogg` | `sound` | Hayır | Uzaktan ıslak raylar üzerinden gelen boğuk tren düdüğü ve ray uğultusu | B1, B2 Final 03, B3 05C & Final 09 |
| 8 | `game/audio/clock_tick.ogg` | `sound` | Hayır | Ağır, boğuk analog duvar saati & 17. diş tıkırtısı | B1, B2 & B3 saat sahneleri |
| 9 | `game/audio/footsteps.ogg` | `sound` | Hayır | Islak taş / ahşap zemin üzerinde ölçülü ayak sesleri | B1, B2 & B3 sahne geçişleri |
| 10 | `game/audio/door_open.ogg` | `sound` | Hayır | Ağır ahşap istasyon / atölye / kule / kulübe / vagon kapısı | B1, B2 & B3 mekân girişleri |
| 11 | `game/audio/station_announcement.ogg` | `sound` | Hayır | Eski tavan hoparlörü cızırtısı ve yumuşak analog istasyon anonsu | B1 Sahne 06, 07B |
| 12 | `game/audio/brass_chime.ogg` | `sound` | Hayır | Saat kulesinden gelen ağır, tok, yankılı tek pirinç çan vuruşu | B2 Sahne 06; B3 05B/C & 06 (`00:18`) |

## Teknik Ses Kuralları
- **Format:** Ogg Vorbis (`.ogg`, 44.1 kHz, 96–128 kbps stereo, tepe seviyesi `-3 dBFS`).
- **Kontroller:** Ayarlar ekranında (`screen preferences`) **Tüm Sesleri Kapat / Aç**, **Müzik Seviyesi** ve **Ambiyans ve Efekt Seviyesi** kontrolleri hazırdır ve kalıcı saklanır.

## Önerilen Ücretsiz / CC0 (Kamu Malı) Ses Kaynakları
- **Yağmur, Deniz & Sabah Rıhtımı (`rain_loop.ogg`, `morning_harbor.ogg`, `sea_waves.ogg`):** [Wikimedia Commons — Category:Sounds of rain](https://commons.wikimedia.org/wiki/Category:Sounds_of_rain) & Freesound.org (`calm sea waves pier night` CC0).
- **Tren, İstasyon & Pirinç Çan (`distant_train.ogg`, `station_ambience.ogg`, `station_announcement.ogg`, `brass_chime.ogg`):** [Wikimedia Commons — Category:Sounds of rail transport](https://commons.wikimedia.org/wiki/Category:Sounds_of_rail_transport) & Freesound.org (`clock tower brass bell single` CC0).
- **Saat, Ayak Sesi, Kapı & Piyano (`clock_tick.ogg`, `footsteps.ogg`, `door_open.ogg`, `ambient_theme.ogg`, `dawn_piano.ogg`):** Freesound.org (CC0), OpenGameArt.org (CC0) veya Pixabay Audio — FFmpeg dönüşümü: `ffmpeg -i girdi.mp3 -c:a libvorbis -q:a 4 game/audio/<dosya>.ogg`.
