# GECE YARISI İSTASYONUNDAN — TECHNICAL PLAN (TEKNİK UYGULAMA PLANI)

**Proje:** Gece Yarısı İstasyonundan (*The Midnight Station*)  
**Repository:** `Kapode-1/YAMORA-Interactive-Indie-Gaming-Platform`  
**Aktif Feature Branch:** `feat/gece-yarisi-istasyonundan`  
**Faz:** Faz 1 — Hikâye ve Mimari *(Bu fazda oyun kodu yazılmaz; yalnızca mimari ve tasarım spesifikasyonu belirlenir.)*

---

## 1. Mevcut YAMORA Proje ve Konsept Sayfası Analizi

### 1.1. Teknoloji Yığını ve Çalışma Yapısı
Mevcut depo incelemesinden çıkarılan teknik yapı:
- **Framework:** Astro `^7.5.2` (statik site çıktısı + Cloudflare Pages Functions backend).
- **Dil & Tip Sistemi:** TypeScript (`astro/tsconfigs/strict`, `tsconfig.json`).
- **İstemci Etkileşimi:** React/Vue/Svelte yerine doğrudan yalın TypeScript/ESM modülleri (`src/scripts/*.ts`, `src/lib/*.ts`) ve `gsap ^3.15.1`.
- **İçerik & CMS:** `src/content/games/*.json` (Decap CMS `public/admin/config.yml` ile yönetilir); `npm run build` öncesi `scripts/sync-cms-registry.mjs` çalışır.
- **Doğrulama Betikleri:** `scripts/validate-games.mjs` ve `scripts/verify-phase08.mjs` .. `verify-phase18.mjs`.
- **Mevcut Fontlar (`src/layouts/BaseLayout.astro`):**
  - Display Serif: `Cormorant Garamond`
  - Gövde Sans: `Plus Jakarta Sans`
  - Monospace Etiketler: `JetBrains Mono`
  *(Üretim belgesinin Bölüm 9.3 tipografi hedefleriyle doğrudan uyumludur; yeni ağır font yüklemesine gerek yoktur.)*

### 1.2. Mevcut Konsept Sayfasının Analizi
- **Kayıt Dosyası:** `src/content/games/gece-yarisi-istasyondan.json`
- **Şablon Dosyası:** `src/pages/games/[slug].astro` (tüm katalog oyunlarını tek dinamik rotadan üretir)
- **Katalog Yükleyici:** `src/lib/games.ts`
- **Mevcut Alanlar:**
  - `title`: `"Gece Yarısı İstasyondan"`
  - `slug`: `"gece-yarisi-istasyondan"`
  - `filmCode`: `"YMR-35 · 03C"`
  - `isConceptPlaceholder`: `true`
  - `publishing.status`: `"coming-soon"`, `statusLabel`: `"Konsept Yer Tutucu"`
  - `visuals.coverImage`: `"/assets/scenes/story-03-concept.webp"`
  - `visuals.accentColor`: `"#E8FF36"`, `world.atmosphereMood`: `"midnight-railway"`, `world.ambientColor`: `"#1D4E89"`
  - `quote`: `"“Zaman bazen raylarda değil, söylenmeyen bir cümlede durur.”"` *(Üretim belgesinin birinci ana cümlesiyle birebir aynıdır.)*

### 1.3. Kritik Mimari Bulgular ve Güvenlik Kararları

1. **Slug Koruma Kararı (`gece-yarisi-istasyondan` vs `gece-yarisi-istasyonundan`):**
   - Mevcut katalog kaydı `slug: "gece-yarisi-istasyondan"` kullanır ve `scripts/verify-phase08.mjs` satır 106 doğrudan `assert.equal(r3.primary?.game.slug, 'gece-yarisi-istasyondan')` doğrulaması yapar.
   - Bu nedenle mevcut `slug: "gece-yarisi-istasyondan"` **değiştirilmeyecektir**.
   - Kanonik oynanabilir oyun rotası **`/games/gece-yarisi-istasyondan/play`** olarak oluşturulacaktır.
   - Ayrıca belgede örnek geçen `/games/gece-yarisi-istasyonundan/play` adresine gelen olası bağlantılar için hafif bir yönlendirme sayfası (meta refresh + canonical link) eklenmesi opsiyonel güvenlik katmanı olarak planlanmıştır.
   - Görünen başlık Faz 3'te konsept sayfasında `"Gece Yarısı İstasyonundan"` olarak güncellenebilir; bu değişiklik `slug`'a dokunmadığı için hiçbir mevcut testi veya URL'yi bozmaz.

2. **Mevcut `/story` Sayfasından Kesin Ayrım:**
   - Depoda halihazırda `src/pages/story.astro` (*Perdenin Ötesinde: Gece Yarısı Mektubu* — Lir karakterli kısa sahne) bulunmaktadır.
   - *Gece Yarısı İstasyonundan* tamamen ayrı bir yapımdır; `story.astro`, `storyScript.ts`, `storyAudio.ts` ve `story.css` dosyalarına **dokunulmayacaktır**.

3. **Sıfır Global CSS Çakışması & Tam Ekran Mobil Güvenliği:**
   - `BaseLayout.astro` sabit üst header ve altta `mobile-dock` barındırır.
   - Oyun sayfası (`/games/gece-yarisi-istasyondan/play`) için oyun içi özel, sade bir düzen (veya `BaseLayout` kullanılmadan kendi `<!doctype html>` belgesiyle izole `MidnightStationLayout.astro`) tercih edilecektir. Böylece:
     - `100dvh` tam ekran sinematik sahne garanti edilir,
     - Alt diyalog kutusu ile YAMORA `mobile-dock` asla üst üste binmez,
     - `env(safe-area-inset-top)` ve `env(safe-area-inset-bottom)` mobil çentik/gezinme çubuğu güvenli alanları eksiksiz uygulanır,
     - Tüm CSS sınıfları `.ms-*` önekiyle izole edilip global YAMORA stillerinden tamamen ayrılır.

4. **Dokunulmayacak Alanlar (Proje Güvenliği):**
   - Diğer 3 oyun JSON dosyası (`a-date-with-death.json`, `kul-ve-kadife.json`, `aynadaki-yanki.json`).
   - `/arcade` oyunları ve `public/play/*`.
   - `/admin` Decap CMS paneli (yalnızca gerekirse geriye uyumlu opsiyonel alan eklenir).
   - Süper Kaos dosyaları (`origin/feat/super-kaos` branch'inde ayrı durur, dokunulmaz).

---

## 2. `StoryState` Veri Şeması (Tek Doğruluk Kaynağı)

Oyun motoru ile arayüz arasındaki tek doğruluk kaynağı `StoryState` nesnesidir. Aşağıdaki şema Bölüm 8.1 gereksinimlerini birebir karşılar ve bilgi tutarlılığı (`knownFacts`) ile idempotent seçim (`appliedChoiceIds`) güvencelerini ekler:

```ts
export type CharacterId = 'deniz' | 'eylul' | 'kemal' | 'arda';
export type RelationshipCharacterId = 'eylul' | 'kemal' | 'arda';
export type RouteId = 'eylul' | 'kemal' | 'arda';
export type EndingId = 'eylul_yolu' | 'kayip_kayit' | 'gitmedigin_yer';

export interface DialogueHistoryEntry {
  sceneId: string;
  lineId: string;
  kind: 'dialogue' | 'monologue' | 'narration' | 'choice';
  speaker?: CharacterId;
  text: string;
  timestamp: number;
}

export interface StoryState {
  /** Kayıt şeması sürümü (migrasyon ve bozuk veri koruması için) */
  version: 1;
  chapter: 1;
  /** Aktif sahne ID (ör. "s01_rainy_city") */
  scene: string;
  /** Aktif sahne içindeki diyalog adımı indeksi */
  dialogueIndex: number;
  /** Karakter ilişki değerleri (0..100, başlangıç 50) */
  relationships: Record<RelationshipCharacterId, number>;
  /** Seçilen ana araştırma rotası (Sahne 04 sonrası dolar) */
  activeRoute: RouteId | null;
  /** Seçim ve sahne bayrakları (tekrarsız) */
  flags: string[];
  /** Toplanan ipucu ID'leri ("Bilet & Notlar") */
  clues: string[];
  /** Oyuncunun gerçekte öğrendiği bilgi ID'leri (bilgi sızıntısı önleyici) */
  knownFacts: string[];
  /** Açılan hatıra / ihtimal kayıtları */
  memories: string[];
  /** Uygulanan seçim ID'leri — aynı seçimin iki kez uygulanmasını önler */
  choices: string[];
  /** İncelenmiş hotspot ID'leri */
  inspectedHotspots: string[];
  /** Ziyaret edilen sahne ID'leri */
  visitedScenes: string[];
  /** Diyalog geçmişi (backlog çekmecesi için) */
  history: DialogueHistoryEntry[];
  /** Ulaşılan bölüm sonu */
  ending: EndingId | null;
  /** Kullanıcı ses tercihleri (kayıtla korunur) */
  audio: {
    muted: boolean;
    volume: number; // 0..1
  };
  /** Son kayıt zamanı (epoch ms) */
  updatedAt: number;
}
```

### Varsayılan Başlangıç Durumu
- `version: 1`, `chapter: 1`, `scene: 's01_rainy_city'`, `dialogueIndex: 0`
- `relationships: { eylul: 50, kemal: 50, arda: 50 }`
- `activeRoute: null`, `ending: null`
- Tüm diziler `[]`, `audio: { muted: false, volume: 0.7 }` (tarayıcı kuralı gereği ses oynatma ilk kullanıcı dokunuşundan sonra başlar).

### `localStorage` Anahtarı ve Güvenlik
- **Anahtar:** `yamora_midnight_station_save_v1`
- **Bozuk Veri Koruması:** `JSON.parse` try/catch içinde çalışır; `version`, `scene` (geçerli sahne haritasında var mı?), `dialogueIndex` (sayı ve sınır içinde mi?), `relationships` (sayı ve `0..100` aralığında mı?), dizi tipleri tek tek doğrulanır. Geçersiz kayıt tespit edilirse oyun çökmez, kullanıcıya uyarı verilmeden temiz başlangıç durumuna güvenli düşüş yapılır.

---

## 3. Veri Odaklı Modüler Oyun Motoru Mimarisi

Hikâye verileri hiçbir zaman UI bileşenlerine gömülmez. Faz 2'de veriler (`src/data/midnight-station/`), Faz 3'te motor (`src/lib/midnight-station/`) ve arayüz (`src/scripts/midnight-station/` + `src/pages/games/gece-yarisi-istasyondan/play.astro`) ayrı katmanlarda kurulur.

### Planlanan Dosya Yapısı (Faz 2 & Faz 3)

```text
docs/gece-yarisi-istasyonundan/
├── STORY_BIBLE.md                 # (Faz 1 — Hazır)
├── CHARACTER_BIBLE.md             # (Faz 1 — Hazır)
├── BRANCHING_MAP.md               # (Faz 1 — Hazır)
├── TECHNICAL_PLAN.md              # (Faz 1 — Hazır)
├── CHAPTER_01_SCRIPT.md           # (Faz 2 — Tam hikâye ve diyalog metni)
├── ASSETS_PROMPTS.md              # (Faz 3 — Görsel sanat promptları / üretim kaydı)
└── AUDIO_MANIFEST.md              # (Faz 3 — Gerekli ses dosyaları spesifikasyonu)

src/data/midnight-station/         # (Faz 2 — Saf veri katmanı, sıfır DOM bağımlılığı)
├── types.ts                       # Veri ve StoryState TypeScript sözleşmeleri
├── characters.ts                  # 4 karakter meta verisi ve portre haritası
├── clues.ts                       # 7 ipucu tanımı ("Bilet & Notlar")
├── scenes.ts                      # 9 sahne (dallarla birlikte 15 sahne kaydı) ve hotspotlar
├── dialogues.ts                   # Sahne satırları, koşullu bloklar ve seçimler
└── endings.ts                     # 3 özgün bölüm sonu verisi

src/lib/midnight-station/          # (Faz 3 — Saf TypeScript motor modülleri, Node'da test edilebilir)
├── conditionEngine.ts             # Koşul değerlendirici (flags, clues, knownFacts, relationships, route)
├── relationshipEngine.ts          # 0..100 clamp, kademe hesaplama (low/neutral/high)
├── choiceEngine.ts                # İdempotent seçim uygulama, etki işleyici
├── inspectEngine.ts               # Hotspot inceleme, ipucu & knownFacts ekleme
├── storyEngine.ts                 # Ana durum makinesi: ilerleme, sahne geçişi, final çözümleme
├── saveManager.ts                 # localStorage kalıcılık, bozuk veri kurtarma, yeni oyun sıfırlama
├── assetManifest.ts               # 9 sahne + 4 portre dosya yolları ve atmosferik CSS fallback tanımları
└── audioManager.ts                # Eksik dosyaya dayanıklı ses yöneticisi (sentetik bip yok)

src/scripts/midnight-station/      # (Faz 3 — İnce istemci UI bağlayıcı)
└── gameUI.ts                      # DOM render, dokunma debounce, oto-ilerleme kilidi, çekmeceler

src/styles/
└── midnight-station.css           # (Faz 3 — İzole .ms-* tasarım sistemi, mobil öncelikli)

src/pages/games/
├── gece-yarisi-istasyondan/
│   └── play.astro                 # (Faz 3 — Kanonik oynanabilir oyun rotası)
└── gece-yarisi-istasyonundan/
    └── play.astro                 # (Faz 3 — Kanonik rotaya temiz yönlendirme)

scripts/
└── verify-midnight-station.mjs    # (Faz 3 — 25 zorunlu testin otomatik doğrulama paketi)
```

### Motor Kuralları
- **Saf Fonksiyonel Tasarım:** `storyEngine`, `choiceEngine`, `conditionEngine`, `relationshipEngine` ve `inspectEngine` hiçbir `window` veya `document` nesnesine bağımlı olmaz. Böylece Faz 3'te tüm dallar, 3 rota, 3 son, bilgi sızıntısı kontrolleri ve idempotency kuralları Node.js ortamında %100 deterministik olarak test edilebilir.
- **Koşul Motoru (`conditionEngine.ts`):** Desteklenen atomik koşullar:
  - `hasFlags?: string[]`, `notFlags?: string[]`
  - `hasClues?: string[]`, `notClues?: string[]`
  - `hasFacts?: string[]`, `notFacts?: string[]`
  - `routeIn?: RouteId[]`
  - `relationshipMin?: Partial<Record<RelationshipCharacterId, number>>`
  - `relationshipMax?: Partial<Record<RelationshipCharacterId, number>>`
- **Satır Atlama & Otomatik Filtreleme:** `storyEngine.getNextVisibleIndex()` koşulu sağlanmayan satırları sessizce atlar; oyuncu hiçbir zaman bilmediği bir bilgiye dayanan satırı görmez.

---

## 4. Görsel Varlık Envanteri ve Üretim Stratejisi

### 4.1. Mevcut YAMORA Varlık Denetimi
`public/assets/` tamamı taranmıştır:
- `public/assets/scenes/story-03-concept.webp` mevcuttur; ancak incelendiğinde gotik-fantastik anime üslubunda (gümüş saçlı, mor dantelli elbiseli bir karakter — *Gece Yarısı Mektubu* Lir estetiğine yakın) bir yer tutucu görsel olduğu görülmüştür.
- *Gece Yarısı İstasyonundan*'ın gerçekçi-sinematik, OLED siyah (`#08090B`), kehribar (`#D9A35F`) ve soluk camgöbeği (`#8BBFC4`) sanat yönetimi için **mevcut uygun sahne veya portre dosyası henüz yoktur**.

### 4.2. Gerekli 13 Görsel Varlık Listesi

#### Sahne Görselleri (9 Adet — Önerilen: `16:9` / `1600×900` WebP, mobilde `object-position` merkez odaklı kırpma)
| # | Asset ID | Dosya Yolu (`public/...`) | Sahne / Kullanım | Baskın Renk & Işık |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `scene_rainy_city` | `/assets/midnight-station/scenes/01-rainy-city.webp` | Sahne 01 — Yağmurlu Şehir | OLED siyah, ıslak asfalt, uzakta sıcak kehribar ışık |
| 2 | `scene_station_exterior` | `/assets/midnight-station/scenes/02-station-exterior.webp` | Sahne 02 giriş / Kapı & 00:17 Saati | Eski taş/demir gar cephesi, yağmur, kehribar fenerler |
| 3 | `scene_waiting_hall` | `/assets/midnight-station/scenes/03-waiting-hall.webp` | Sahne 03, 04, 05A, 06 — Ana Bekleme Salonu | Yüksek kemerli camlar, eski ahşap banklar, kehribar + yağmur |
| 4 | `scene_archive_room` | `/assets/midnight-station/scenes/04-archive-room.webp` | Sahne 05B, 09B — Eski Arşiv Odası | Tozlu ahşap raflar, sarı kâğıt defterler, tek masa lambası |
| 5 | `scene_control_room` | `/assets/midnight-station/scenes/05-control-room.webp` | Sahne 05C — Kontrol Odası | Eski anons konsolu, soluk camgöbeği gösterge ışıkları |
| 6 | `scene_platform_1` | `/assets/midnight-station/scenes/06-platform-1.webp` | Sahne 07B — Peron 1 (*Hatırladığın Geçmiş*) | Sıcak kehribar lamba, ıslak raylar, solmuş tabelalar |
| 7 | `scene_platform_2` | `/assets/midnight-station/scenes/07-platform-2.webp` | Sahne 07A, 09A — Peron 2 (*Yaşanmamış İhtimal*) | Soluk camgöbeği, yoğun sis, yumuşak ışık, hafif gerçek dışılık |
| 8 | `scene_platform_3` | `/assets/midnight-station/scenes/08-platform-3.webp` | Sahne 07C, 09C — Peron 3 (*Gitmediğin Yer*) | OLED siyah, uzun gölgeler, uzak tren farları, kehribar + camgöbeği |
| 9 | `scene_last_train` | `/assets/midnight-station/scenes/09-last-train.webp` | Sahne 08 — Son Bilet / Son Tren Eşiği | Üç peron kesişimi, duran tren vagonu ışıkları, yağmur |

#### Karakter Portreleri (4 Adet — Önerilen: `3:4` / `768×1024` şeffaf veya temiz koyu fonlu WebP)
| # | Asset ID | Dosya Yolu (`public/...`) | Karakter | Görsel Kimlik Özeti |
| :--- | :--- | :--- | :--- | :--- |
| 10 | `portrait_deniz` | `/assets/midnight-station/portraits/deniz.webp` | **Deniz** | ~30 yaş, koyu yağmurluk/palto, yağmurdan nemli saç, sıcak kehribar kenar ışığı |
| 11 | `portrait_eylul` | `/assets/midnight-station/portraits/eylul.webp` | **Eylül** | ~30 yaş, antrasit trençkot, sade açık atkı, kontrollü ve derin bakış, soluk camgöbeği yansıma |
| 12 | `portrait_kemal` | `/assets/midnight-station/portraits/kemal.webp` | **Kemal** | ~60 yaş, kır saçlı eski görevli ceketi, yorgun ama vakur yüz, kehribar ışık |
| 13 | `portrait_arda` | `/assets/midnight-station/portraits/arda.webp` | **Arda** | ~25 yaş, koyu kapüşonlu + hafif teknik yelek, boyun kartı, meraklı bakış, camgöbeği ışık |

### 4.3. Eksik Görsel Politikası ve Faz 3 Seçeneği
- Ucuz SVG karakter çizimleri, rastgele stok fotoğraflar veya tek görseli filtreyle 9 sahneye kopyalama **kesinlikle yasaktır**.
- `assetManifest.ts` tüm 13 varlığın yolunu ve her sahne için özgün, çok katmanlı atmosferik CSS arka planını (yağmur dokusu, kehribar/camgöbeği ışık kırılımı, sis ve derinlik katmanı) tanımlar; gerçek görsel dosyası eksikse veya yüklenemezse `onerror` yakalanır ve oyun çökmeden zarif atmosferik katmana düşer (Test 16).
- **Görsel Üretim Aracı Notu:** Çalışma ortamında `generate_image` aracı mevcuttur. Faz 3'te kullanıcı isterse 9 sahne ve 4 portre tutarlı tek bir sanat yönetimiyle üretilip optimize edilerek `public/assets/midnight-station/` altına yerleştirilebilir; istenmezse `assetManifest.ts` + `ASSETS_PROMPTS.md` + atmosferik CSS katmanlarıyla teslim edilir ve eksik gerçek görseller raporda dürüstçe belirtilir. *(Bu karar Faz 1 veya Faz 2 onay kapısında kullanıcıya sorulacaktır.)*

---

## 5. Ses Varlık Envanteri ve Ses Mimarisi

### 5.1. Mevcut YAMORA Ses Denetimi
`public/` dizini taranmıştır:
- Yalnızca `/play/billiards/sounds/*` ve `/play/hexgl/audio/*` (üçüncü taraf arcade sesleri) mevcuttur.
- *Gece Yarısı İstasyonundan* atmosferine uygun **hiçbir ses dosyası mevcut değildir**.

### 5.2. Gerekli 8 Ses Dosyası (`public/assets/midnight-station/audio/`)
| # | Dosya Adı | Tür | Kullanım |
| :--- | :--- | :--- | :--- |
| 1 | `rain_loop.ogg` | Döngü (Loop) | Şehir ve istasyon dışı yağmur ambiyansı |
| 2 | `distant_train.ogg` | Tekil Efekt (SFX) | Sahne 01 ilk 60 saniye kancası ve Peron 3 geçişleri |
| 3 | `station_ambience.ogg` | Döngü (Loop) | Boş istasyon holü ve ray uğultusu |
| 4 | `clock_tick.ogg` | Döngü / Efekt | `00:17` saat incelemesi ve kritik duraklamalar |
| 5 | `footsteps.ogg` | Tekil Efekt (SFX) | Sahne ve peron geçişleri |
| 6 | `door_open.ogg` | Tekil Efekt (SFX) | İstasyon kapısı, Arşiv Odası ve Kontrol Odası girişleri |
| 7 | `station_announcement.ogg` | Tekil Efekt (SFX) | Sahne 06 hoparlör cızırtısı ve anons açılışı |
| 8 | `ambient_theme.ogg` | Döngü (Müzik) | Minimal melankolik piyano / lo-fi ambient *(sürekli çalmaz; sessiz sahneler korunur)* |

### 5.3. Ses Yöneticisi (`audioManager.ts`) Kuralları
- Sentetik WebAudio piyano veya kulak tırmalayan bip/yağmur taklitleri **üretilmeyecektir**.
- Tüm oynatmalar yalnızca ilk kullanıcı etkileşiminden (dokunma/tıklama) sonra başlatılır (tarayıcı autoplay politikasına tam uyum).
- Mute açma/kapama ve ses seviyesi (`0..1`) kontrolleri bulunur ve `StoryState.audio` içinde saklanır.
- Herhangi bir `.ogg` dosyası diskte yoksa `audioManager.ts` hatayı sessizce yakalar, konsolu kirletmez ve oyunu asla çökertmez (Test 15). Dosyalar sonradan `public/assets/midnight-station/audio/` klasörüne bırakıldığında kod değişikliği gerekmeden otomatik çalışır.
- Faz 3'te eksiksiz `AUDIO_MANIFEST.md` dosyası teslim edilir ve ses dosyalarının eksik olduğu dürüstçe raporlanır.

---

## 6. Mobil Öncelikli Arayüz ve Tasarım Sistemi

### 6.1. Renk Paleti (`.ms-*` İzole Tokenları)
- Ana siyah (OLED): `#08090B`
- Antrasit yüzeyler: `#191C20`
- Kehribar (Hatıralar, geçmiş, sıcaklık): `#D9A35F`
- Soluk camgöbeği (Bilinmeyen, ihtimaller): `#8BBFC4`
- Ana metin (Kırık beyaz): `#EAE5DA`
- İkincil metin / iç monolog: `#A8A7A2`

### 6.2. Mobil Ekran Yerleşimi (`320px+` Yatay Taşmasız)
- **Üst İnce HUD (minimal, dikkati dağıtmayan):**
  - Sol: Monospace sahne etiketi (`00:17 / PERON 03`) ve sahne adı.
  - Sağ: Yalnızca 3 kompakt simge — `Bilet & Notlar` (yeni ipucu noktalı), `Menü / Geçmiş & Ses`.
- **Orta Sinematik Sahne Alanı (`~52–58%` yükseklik):**
  - Tam genişlik sahne görseli / atmosfer katmanı.
  - Aktif konuşmacının portresi net ve hafif kehribar/camgöbeği vurgulu; pasif karakter portresi hafif geri planda (yüz asla tamamen karartılmaz).
  - İnceleme (Inspect) noktaları: Görsel üzerinde en az `44×44px` dokunma hedefli kehribar/camgöbeği zarif odak halkaları **ve** mobilde kolay erişim için altta açılabilen **"Mekânı İncele"** kart çekmecesi.
- **Alt Diyalog Alanı (görselin tamamını kaplamaz, `max-height: 44dvh`, safe-area dolgulu):**
  - **Sözlü Diyalog:** Konuşmacı adı + net `#EAE5DA` metin.
  - **İç Monolog:** Konuşmacı adı yok + italik + `#A8A7A2` metin + hafif sol kenar boşluğu.
  - **Anlatı:** Kırık beyazın yumuşak tonu, sade monospace/ince çerçeveli sahne betimi.
  - **Büyük Seçim Butonları:** Minimum `48px` yükseklik, tam genişlik, tek parmakla rahat dokunulabilir, `320px` genişlikte kelime kaydırmalı.
- **Etkileşim Korumaları:**
  - Çift dokunma koruması (`260ms` debounce) — tek yanlış dokunuşta iki satır birden atlanmaz.
  - Otomatik ilerleme (`Oto`) yalnızca normal anlatı/diyalog satırlarında akar; **kritik seçim ekranlarında, inceleme sahnelerinde ve final ekranında otomatik olarak durur** (Test 13).
  - **Açılış Perdesi:** Mevcut kayıt varsa `DEVAM ET` (kaldığı sahne/saat özetiyle) ve `YENİ OYUN` (tıklandığında mevcut ilerlemenin silineceğine dair açık onay uyarısı ile) seçenekleri sunulur.

---

## 7. YAMORA Konsept Sayfası Entegrasyon Planı (Faz 3)

1. `src/lib/games.ts`:
   - `GameRecord` ve `ValidatedGame` içine tamamen opsiyonel iki alan eklenir:
     - `playableRoute?: string` (yalnızca `/` ile başlayan güvenli dahili yol)
     - `playableLabel?: string` (varsayılan `"OYUNU BAŞLAT"`)
   - Mevcut 4 oyun ve sıkı indirme koruyucu (`isDownloadPubliclyAllowed`) hiç etkilenmez.
2. `src/pages/games/[slug].astro`:
   - `game.playableRoute` doluysa hero aksiyon çubuğunda öne çıkan **`OYUNU BAŞLAT`** birincil butonu gösterilir (`href={game.playableRoute}`).
   - `isConceptPlaceholder === false` ve `playableRoute` mevcut olan oyunlarda dağıtım panelindeki "Konsept Yer Tutucu" rozeti yerine gerçek tarayıcıda oynanabilir durum bilgisi gösterilir.
3. `src/content/games/gece-yarisi-istasyondan.json` *(Yalnızca Faz 3 tamamlandığında güncellenir)*:
   - `slug: "gece-yarisi-istasyondan"` **aynen korunur**.
   - `title`: `"Gece Yarısı İstasyonundan"`
   - `playableRoute`: `"/games/gece-yarisi-istasyondan/play"`
   - `publishing.statusLabel`: `"İLK BÖLÜM OYNANABİLİR"`
   - `publishing.statusDetail`: `"Bölüm 01 — 00:17 / Son Sefer"`
   - `isConceptPlaceholder`: `false` *(Not: `scripts/verify-phase08.mjs` içindeki zayıf eşleşme testi `androidAvailable: false` üzerinden çalışır; bu alan `false` kalacağı için testler geçmeye devam edecektir.)*
4. `src/pages/sitemap.xml.ts`:
   - `/games/gece-yarisi-istasyondan/play` rotası site haritasına eklenir.

---

## 8. Test ve Doğrulama Stratejisi (25 Zorunlu Test + Regresyon)

Faz 3 sonunda üç katmanlı doğrulama yürütülecektir:

1. **Otomatik Motor ve Veri Doğrulama (`scripts/verify-midnight-station.mjs`):**
   - Test 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 19, 20, 21, 22, 23:
     - Üç rotanın tamamının baştan sona simüle edilerek 3 farklı bölüm sonuna ulaşılması.
     - Aynı seçimin iki kez uygulanamadığının doğrulanması.
     - İnceleme yapılmadığında ilgili `knownFacts` satırlarının **asla** tetiklenmediğinin (bilgi sızıntısı = 0) doğrulanması.
     - İnceleme yapıldığında ipucunun eklendiği ve özel diyalog seçeneğinin açıldığının doğrulanması.
     - Bozuk `localStorage` JSON verisinin oyunu çökertmeden kurtardığının doğrulanması.
     - Yeni oyun başlatıldığında kayıt durumunun eksiksiz sıfırlandığının doğrulanması.
     - Üç rotanın sahne ID'lerinin gerçekten ayrıştığının doğrulanması.
2. **Mevcut YAMORA Regresyon ve Build Testleri:**
   - `npm run build` (sıfır TypeScript/Astro hatası).
   - `node scripts/validate-games.mjs` ve `node scripts/verify-phase08.mjs` (Test 18).
3. **Tarayıcı / Mobil Viewport Doğrulaması (`320×568` & `390×844`):**
   - Test 1, 2, 11, 14, 15, 16, 17, 24, 25:
     - `320px` genişlikte `document.documentElement.scrollWidth <= window.innerWidth` (sıfır yatay taşma).
     - Sayfa yenileme sonrası `localStorage` durumunun korunması.
     - Eksik ses / görsel durumunda sıfır uncaught exception.
     - İç monolog / sözlü diyalog / anlatı görsel ayrımı ve aktif portre vurgusu.
4. **Gerçek Kullanıcı Testi Gerektiren Öznel Değerlendirme (Bölüm 19):**
   - Otomatik testlerle doğrulanamayan yaratıcı deneyim soruları (atmosfer hissi, diyalog doğallığı, duygusal bağ, diğer peronu merak etme, gerçek dokunmatik telefon okuma süresi) Faz 3 raporunda **ayrı ve şeffaf bir başlık** altında belirtilecektir.

---

## 9. Riskler ve Azaltma Planı

| Risk | Etki | Azaltma Stratejisi |
| :--- | :--- | :--- |
| **`slug` uyuşmazlığı (`istasyondan` vs `istasyonundan`)** | Mevcut Pusula/test betikleri (`verify-phase08.mjs`) kırılabilir. | Mevcut `gece-yarisi-istasyondan` slug'ı korunur; `/games/gece-yarisi-istasyondan/play` kanonik rota olur, istenirse `istasyonundan/play` yönlendirmesi eklenir. |
| **Bilgi sızıntısı (Oyuncunun bilmediği bilginin konuşulması)** | Hikâye inandırıcılığı bozulur (Test 19). | Her bilgi referansı `knownFacts` koşuluna bağlanır ve otomatik testle "sıfır inceleme" koşusunda doğrulanır. |
| **Üç rotanın birbirinin tekrarına düşmesi** | Oyuncu yeniden oynama isteği duymaz. | Her rota için 3 tamamen özgün sahne (`05A/B/C`, `07A/B/C`, `09A/B/C`) ayrı veri blokları ve ayrı duygusal/kanıt kaynaklarıyla yazılır. |
| **Görsel ve ses varlıklarının eksikliği** | Eksik dosya hataları veya boş ekran. | `assetManifest.ts` ve `audioManager.ts` eksik dosyaları çökmeden yakalar; görseller için estetik CSS atmosfer katmanı, sesler için sessiz güvenli mod kullanılır; eksikler açıkça raporlanır. |
| **Mobilde `320px` taşma ve YAMORA `mobile-dock` çakışması** | Mobilde diyalog/seçim butonları kapanabilir. | Oyun sayfası izole tam ekran düzen (`100dvh`, `env(safe-area-inset-*)`, `.ms-*` namespace) kullanır; `320px` viewport'ta doğrulanır. |
| **Decap CMS / Katalog doğrulama kırılması** | `validate-games.mjs` veya `/admin` hata verebilir. | `gece-yarisi-istasyondan.json` tüm zorunlu alan ve hex/status kurallarına uyar; yeni alanlar opsiyonel tutulur. |
