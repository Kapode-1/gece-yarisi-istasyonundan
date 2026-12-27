# GECE YARISI İSTASYONUNDAN — BÖLÜM 02 TECHNICAL PLAN (TEKNİK MİMARİ & SIFIR-KOTA PLANI)

**Proje:** Gece Yarısı İstasyonundan (*The Midnight Station*)  
**Motor & Platform:** Ren'Py 8.3+ — Bağımsız PC (Windows / macOS / Linux) + Mobil (Android / iOS)  
**Proje Dizini:** `/home/antigravity/gece-yarisi-istasyonundan/` *(Bölüm 01 ile aynı tek uygulama içinde)*  
**Faz:** Faz 1 — Hikâye ve Mimari *(Kodlama öncesi teknik plan)*

---

## 1. Bölüm 01 → Bölüm 02 Kesintisiz Mimari Entegrasyonu

Bölüm 02 ayrı bir oyun klasörü değil, doğrudan `gece-yarisi-istasyonundan` projesinin doğal devamı olacak şekilde tasarlanır:

1. **Bölüm 01 Finalinden Doğrudan Geçiş:**
   - `screen chapter_end_card(ending_id)` içine **`Bölüm 02'ye Geç →`** birincil düğmesi eklenecek.
   - Oyuncu bu düğmeye bastığında `StoryState` içindeki **tüm ilişkiler (`rel_eylul`, `rel_kemal`, `rel_arda`), ipuçları (`clues`), bilinen gerçekler (`known_facts`), bayraklar (`flags`) ve Bölüm 01 finali (`reached_ending`)** eksiksiz biçimde Bölüm 02'ye aktarılır.
2. **Ana Menüden Doğrudan Bölüm 02 Başlatma (Test & Hızlı Erişim):**
   - Ana Menü'de (veya **Bölüm Seç** ekranında) oyuncu Bölüm 01'i bitirmese bile Bölüm 02'yi başlatabilecek.
   - Bu durumda kısa, gotik-filigranlı bir **“Bölüm 01 Özeti / Başlangıç Durumu”** ekranı açılır ve oyuncu 3 Bölüm 01 finalinden birini (`Eylül'ün Yolu`, `Kayıp Kayıt`, `Gitmediğin Yer`) seçerek tutarlı bir başlangıç `StoryState`'i ile Bölüm 02'ye girer.

---

## 2. `StoryState` Veri Şeması Genişlemesi (`story_version = 2`)

Mevcut Bölüm 01 kayıtlarını **asla bozmadan** geriye dönük uyumlu yeni `default` değişkenler eklenecektir:

```python
# Bölüm 02 Ek Durum Değişkenleri (game/story_state.rpy)
default current_chapter = 1              # 1 veya 2
default ch01_ending = None               # Bölüm 01 finalini Bölüm 02 boyunca saklar
default ch02_route = None                # None | "eylul" | "kemal" | "arda"
default ch02_ending = None               # None | "c2_sahibine_ulasan_zarf" | "c2_kirilan_suskunluk" | "c2_ikinci_bilet"
default rel_nevin = 50                   # Yeni karakter ilişkisi (0..100)
default persistent.unlocked_ch02_endings = []
```

- **Bilet & Notlar (`clues_screen`):** Üstte **`Bölüm 01 (x/7)`** ve **`Bölüm 02 (y/7)`** sekme düğmeleri olacak; böylece oyuncu 14 ipucunun tamamını karmaşa olmadan, her birinin kodla çizilmiş kanıt görseliyle inceleyebilecek.
- **Sonlar Galerisi (`endings_gallery`):** Bölüm 01 (`3/3`) ve Bölüm 02 (`3/3`) sonlarını iki temiz sekmede/grupta gösterecek.

---

## 3. Kota Dostu & Kod-Öncelikli Görsel Strateji (Bölüm 02)

Kullanıcının öğrettiği ilkeye birebir uyarak **resim kotasını doldurmadan** aynı gotik-eteryal anime atmosferini koruyoruz:

### A. %100 Kodla Görselleştirilecek Katmanlar (**0 Ek Resim Kotası!**)
1. **7 Yeni Bölüm 02 Gizem Kanıtı (`tools/build_procedural_art.py` genişlemesi → `game/images/props/`):**
   - `prop_c2_bakery_note.png` — Kahve lekeli rıhtım fırını peçetesi ve saatçi adresi
   - `prop_c2_archive_key.png` — `R.U. 17` kazımalı antik pirinç arşiv anahtarı
   - `prop_c2_station_seal.png` — Eski gar şefinin yarı kopmuş “GİZLİ TASNİF” mührü
   - `prop_c2_brass_gear.png` — 17. dişi yamulmuş pirinç saat çarkı + kumpas ölçümü
   - `prop_c2_torn_carbon.png` — Mavi karbon kâğıdına geçmiş 17 yıl önceki yırtık sayfa & istifa satırı
   - `prop_c2_relay_drum.png` — Güney geçidi röle devre şeması + CRT osiloskop `00:17` el müdahalesi izi
   - `prop_c2_white_envelope.png` — Üzerinde el yazısıyla *"Nevin'e — 00:17"* yazan açılmamış beyaz zarf + canlı açılma animasyonu (ATL)
2. **Canlı Kodla Aydınlatma & Zaman Geçişi (`MatrixColor` + Prosedürel FX — `game/images/fx/`):**
   - **Sabah & Bulutlu Gündüz Şehir / Gar Dönüşümü:** Mevcut `bg_rainy_city.webp`, `bg_station_gate.webp` ve `bg_waiting_hall.webp` görselleri, Ren'Py `MatrixColor` (`TintMatrix` + `BrightnessMatrix` + `SaturationMatrix`) ve yeni prosedürel `fx morning_sunbeams` (serin gümüş-altın sabah huzmeleri) + `fx dusk_amber` (alacakaranlık geçişi) ile günün farklı saatlerinde bambaşka, tutarlı bir atmosfere bürünür.
   - **Canlı Saat Çarkı & Vagon Pencere Işıkları (ATL):** Saat mekanizması sahnesi (`c2_s07b`) ve Peron 3 vagon içi (`c2_s07c`) için dönen/takılan dev pirinç dişliler ve vagon penceresinden akan gece ışıkları tamamen Ren'Py ATL + kodla çizilen PNG parçalarıyla canlandırılır.

### B. Yeni Mekânlar ve Nevin Portresi İçin İki Kota Seçeneği *(Kullanıcı Onayı İçin)*
Bölüm 02'de 1 yeni karakter (**Nevin**) ve 3 yeni iç mekân (**Nevin'in Rıhtım Atölyesi**, **Güney Geçidi Röle Odası**, **Peron 3 Vagon İçi**) vardır:

| Seçenek | Harcanacak Resim Kotası | Nasıl Uygulanır? | Görsel Kalite |
| :--- | :---: | :--- | :--- |
| **Seçenek 1 (Önerilen — Hibrit 1 Çağrı)** | **Yalnızca 1 çağrı** *(tek 2×2 sheet)* | Tek bir 2×2 çağrıda: (1) Nevin'in gotik-anime portresi, (2) Rıhtım Saatçi Atölyesi, (3) Güney Geçidi Röle Odası, (4) Peron 3 Vagon İçi üretilir; geri kalan 7 prop, sabah/alacakaranlık varyantları, çark animasyonları ve tüm UI **%100 kodla** yapılır. | Bölüm 01 ile birebir aynı en yüksek anime görsel bütünlük + neredeyse sıfır kota |
| **Seçenek 2 (Mutlak 0 Kota)** | **0 çağrı** | 3 yeni iç mekân mevcut 9 sahnenin prosedürel kod kompozitleriyle (arşiv + saat çarkı, kontrol odası + röle panosu, Peron 3 + vagon çerçevesi) oluşturulur; Nevin ise kodla çizilen stilize gotik portre/siluet + atölye ışığıyla sunulur. | %0 resim kotası; ancak Nevin'in yüzü diğer 4 anime karakterin çizim üslubundan biraz daha stilize kalır |

> [!NOTE]
> Faz 1 onayında **Seçenek 1 (tek 2×2 çağrı + geri kalan her şey kodla)** mi yoksa **Seçenek 2 (mutlak 0 çağrı)** mi istediğini seçebilirsin; Faz 3'te ona göre ilerleyeceğiz.

---

## 4. Dosya Yapısı (Bölüm 02 Eklenecek Modüller — Faz 3'te Oluşturulacak)

```text
game/scripts/
├── ch01_opening.rpy                # (Mevcut — dokunulmaz)
├── ch01_route_eylul.rpy            # (Mevcut — dokunulmaz)
├── ch01_route_kemal.rpy            # (Mevcut — dokunulmaz)
├── ch01_route_arda.rpy             # (Mevcut — dokunulmaz)
├── ch01_climax_and_endings.rpy     # (Mevcut — dokunulmaz)
├── ch02_opening.rpy                # Sahne 01–04 (3 Bölüm 01 final devri + Gündüz Garı Inspect + 3 Rota)
├── ch02_route_eylul.rpy            # Rota A — Rıhtım Atölyesi (Nevin) & Peron 2 İhtimal
├── ch02_route_kemal.rpy            # Rota B — Kilitli Alt Raf & Saat Mekanizması İhtimal
├── ch02_route_arda.rpy             # Rota C — Röle Odası & Peron 3 Vagon İçi İhtimal
└── ch02_climax_and_endings.rpy     # Sahne 06 (İkinci Çan), 08 (Açılmamış Zarf) ve 3 Bölüm 02 Finali
```

---

## 5. Ses Tasarımı (Bölüm 02 Ek İpuçları — Drop-In `.ogg`, Sentetik Ses Yok)

Bölüm 01'in 8 `.ogg` ses dosyasının tamamı yeniden kullanılır; Bölüm 02 için isteğe bağlı yalnızca **2 yeni ses cue'su** tanımlanır (eksikse sessizce atlanır, oyunu asla çökertmez):
- `morning_harbor.ogg` — Hafif sabah rüzgârı ve uzak rıhtım dinginliği (`ambient` kanalı — Sahne 01–02)
- `brass_chime.ogg` — Ağır, tok tek pirinç saat çanı (`sound` kanalı — Sahne 06 *İkinci Çan* ve Final A)

---

## 6. Bölüm 02 Doğrulama Planı (`tools/verify_renpy_project.py` Genişlemesi)

Faz 3 tamamlandığında doğrulayıcı hem Bölüm 01'i hem Bölüm 02'yi birlikte test edecek:
1. Bölüm 01'in tüm 16 sahne etiketi, 7 ipucu ve 3 finali **hiç bozulmadan** geçmeye devam edecek.
2. Bölüm 02'nin 15+ yeni sahne etiketi, 7 yeni ipucu, 4 yeni Inspect sahnesi, `rel_nevin` ilişkisi ve 3 yeni finali doğrulanacak.
3. Bölüm 01'in her 3 finalinden Bölüm 02'ye geçişte **0 bilgi sızıntısı** ve **0 kırık atlama** doğrulanacak.
4. Tüm Bölüm 02 diyaloglarında **0 yasaklı klişe** (ölüm/hayalet/rüya/koma/zihin) taraması yapılacak.
5. Her Bölüm 02 rotası için hedef **180–220 anlamlı birim / 15–25 dk** okuma süresi ölçülecek.
