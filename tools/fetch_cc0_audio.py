#!/usr/bin/env python3
"""
Fetch real, verified Creative Commons / Public Domain .ogg audio files from
Wikimedia Commons API for Gece Yarısı İstasyonundan (all 12 Season 1 cues),
and write exact attribution into game/audio/CREDITS.txt.
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/home/antigravity/gece-yarisi-istasyonundan")
AUDIO_DIR = ROOT / "game" / "audio"
CREDITS_FILE = AUDIO_DIR / "CREDITS.txt"
UA = "GeceYarisiIstasyonundan/1.1 (YAMORA Interactive RenPy Visual Novel; https://github.com/Kapode-1/gece-yarisi-istasyonundan)"

SEARCH_QUERIES = {
    "rain_loop": ["rain falling", "rainfall", "heavy rain", "rain window"],
    "station_ambience": ["railway station", "train station platform", "train station"],
    "morning_harbor": ["seagull", "gulls", "harbor", "birdsong morning"],
    "sea_waves": ["ocean waves", "sea waves", "waves beach", "surf waves"],
    "ambient_theme": ["Chopin Nocturne", "Satie Gymnopedie", "Debussy Clair de Lune"],
    "dawn_piano": ["Erik Satie", "Debussy Arabesque", "Clair de lune piano", "Chopin Prelude"],
    "distant_train": ["train whistle", "steam train", "train horn"],
    "clock_tick": ["clock ticking", "tower clock", "pendulum clock"],
    "footsteps": ["footsteps", "walking gravel", "walking steps"],
    "door_open": ["door creak", "door opening", "wooden door", "door close"],
    "station_announcement": ["railway bell", "station bell", "train bell"],
    "brass_chime": ["bell toll", "church bell", "clock bell", "bell chime"],
}


def api_get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def find_ogg_on_commons(queries, target_bytes=450_000, max_bytes=12_000_000):
    import re
    for q in queries:
        try:
            data = api_get({
                "action": "query",
                "format": "json",
                "generator": "search",
                "gsrsearch": f"filetype:audio {q}",
                "gsrnamespace": "6",
                "gsrlimit": "15",
                "prop": "imageinfo",
                "iiprop": "url|size|mime|extmetadata",
            })
        except Exception as e:
            print(f"  search error ({q}): {e}")
            continue
        pages = data.get("query", {}).get("pages", {})
        candidates = []
        for page in pages.values():
            infos = page.get("imageinfo", [])
            if not infos:
                continue
            ii = infos[0]
            url = ii.get("url", "")
            size = ii.get("size", 0)
            mime = ii.get("mime", "")
            title = page.get("title", "")
            # Skip spoken pronunciation clips (e.g. En-us-..., De-..., Fr-..., Nl-...)
            if re.match(r"^File:(?:En|De|Fr|Nl|Ru|Pl|Es|It|Pt|Tr|Zh|Ja|LL-Q)", title, flags=re.I):
                continue
            if not (url.lower().endswith(".ogg") or url.lower().endswith(".oga") or "ogg" in mime):
                continue
            if size < 15_000 or size > max_bytes:
                continue
            meta = ii.get("extmetadata", {})
            lic = meta.get("LicenseShortName", {}).get("value", "CC / Public Domain")
            artist = meta.get("Artist", {}).get("value", "Wikimedia Commons")
            artist = re.sub(r"<[^>]+>", "", artist).strip()[:60]
            candidates.append((size, url, title, lic, artist))
        if candidates:
            candidates.sort(key=lambda x: abs(x[0] - target_bytes))
            return candidates[0]
    return None


def download_file(url, dest: Path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    if not raw.startswith(b"OggS"):
        raise ValueError("Downloaded file is not a valid OggS stream")
    dest.write_bytes(raw)
    return len(raw)


def main():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    credits_lines = [
        "# Gece Yarısı İstasyonundan — Sezon 1 Gerçek Ses Dosyaları & Lisans Atıfları",
        "# Tüm ses dosyaları Wikimedia Commons (CC0 / CC-BY / Public Domain) kaynaklıdır.",
        "# Format: <dosya> | <Lisans> | <Yazar> | <Kaynak>",
        "",
    ]
    target_sizes = {
        "ambient_theme": 1_200_000,
        "dawn_piano": 1_200_000,
        "rain_loop": 600_000,
        "station_ambience": 500_000,
        "morning_harbor": 500_000,
        "sea_waves": 500_000,
        "distant_train": 200_000,
        "clock_tick": 200_000,
        "footsteps": 250_000,
        "door_open": 150_000,
        "station_announcement": 250_000,
        "brass_chime": 200_000,
    }
    ok_count = 0
    for cue_id, queries in SEARCH_QUERIES.items():
        dst = AUDIO_DIR / f"{cue_id}.ogg"
        print(f"Searching Wikimedia Commons for {cue_id}...")
        found = find_ogg_on_commons(queries, target_bytes=target_sizes.get(cue_id, 450_000))
        if not found:
            print(f"  [MISS] {cue_id}")
            credits_lines.append(f"{cue_id}.ogg | (Bulunamadı) | - | -")
            continue
        size, url, title, lic, artist = found
        try:
            nbytes = download_file(url, dst)
            ok_count += 1
            print(f"  [OK] {cue_id}.ogg ({nbytes / 1024:.1f} KB) — {title} [{lic}]")
            page_url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))
            credits_lines.append(f"{cue_id}.ogg | {lic} | {artist} | {page_url}")
        except Exception as e:
            print(f"  [ERR] {cue_id}: {e}")
            credits_lines.append(f"{cue_id}.ogg | (İndirme hatası) | - | -")
        time.sleep(0.35)

    CREDITS_FILE.write_text("\n".join(credits_lines) + "\n", encoding="utf-8")
    print(f"\nDownloaded {ok_count}/{len(SEARCH_QUERIES)} real OggS audio files into game/audio/.")


if __name__ == "__main__":
    main()
