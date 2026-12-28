## ============================================================================
## GECE YARISI İSTASYONUNDAN — REN'PY 8.3+ PROJE YAPILANDIRMASI (PC + MOBİL)
## ============================================================================

define config.name = _("Gece Yarısı İstasyonundan")
define gui.show_name = True
define config.version = "1.3.0-season1"

define gui.about = _p("""
{b}GECE YARISI İSTASYONUNDAN — SEZON 1 (TAM SÜRÜM){/b}
Bölüm 01: 00:17 / Son Sefer  ·  Bölüm 02: 00:18 / Yırtık Sayfa  ·  Bölüm 03: 00:19 / Peron 3'ün Ötesi

{i}“Zaman bazen raylarda değil, söylenmeyen bir cümlede durur.”{/i}

{b}Yapım:{/b} YAMORA Interactive (YAMORA Original Games)
{b}Platformlar:{/b} PC (Windows / Linux / macOS) ve Mobil (Android / iOS)
{b}Tür:{/b} Gotik-Melankolik Sinematik Görsel Roman · Psikolojik Gizem

Üç eksiksiz bölüm. Dokuz araştırma rotası. Yirmi bir görsel kanıt. Dokuz özgün final.
""")

define build.name = "GeceYarisiIstasyonundan"
define config.save_directory = "GeceYarisiIstasyonundan-YAMORA"
define config.window_icon = "gui/window_icon.png"

## Ekran Çözünürlüğü ve Mobil/PC Ölçekleme
define config.screen_width = 1920
define config.screen_height = 1080

## Ses Kanalları (Eksik dosya varsa sessizce atlanır — story_state.rpy)
define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.default_music_volume = 0.68
define config.default_sfx_volume = 0.78
define config.default_text_cps = 48
define config.default_afm_time = 10

## Kritik seçim ekranlarında otomatik ilerleme ve hızlı geçme asla seçimi atlamaz
define config.allow_skipping = True
define config.has_autosave = True
define config.autosave_frequency = 40
define config.autosave_on_quit = True
define config.autosave_on_choice = True
define config.history_length = 250
define config.thumbnail_width = 320
define config.thumbnail_height = 180

## Ren'Py Geçişleri
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = Fade(0.35, 0.1, 0.35, color="#0B0712")
define config.end_game_transition = Fade(0.6, 0.2, 0.6, color="#0B0712")
define config.window = "auto"
define config.window_show_transition = Dissolve(0.2)
define config.window_hide_transition = Dissolve(0.2)
define config.check_conflicting_properties = True

## Mobil Android / iOS Paketleme ve Dokunmatik Optimizasyon
define config.gl2 = True
define config.image_cache_size_mb = 220

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('docs/**', None)
    build.classify('game/audio/README.txt', None)
    build.classify('game/audio/audio_pack_sources.json', None)
    build.classify('game/**.png', 'archive')
    build.classify('game/**.webp', 'archive')
    build.classify('game/**.ogg', 'archive')
    build.classify('game/**.ttf', 'archive')
    build.documentation('README.md')
