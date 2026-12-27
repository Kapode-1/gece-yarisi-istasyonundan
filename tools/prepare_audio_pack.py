#!/usr/bin/env python3
"""
Gece Yarısı İstasyonundan — Season 1 Audio Pack Checker & FFmpeg Normalizer.

Usage:
  python3 tools/prepare_audio_pack.py --status
      Lists all 12 expected OGG files in game/audio/ and reports readiness.

  python3 tools/prepare_audio_pack.py --convert
      Scans audio_inbox/ for any matching <cue_id>.{mp3,wav,flac,m4a,ogg} files,
      loudness-normalizes them (-16 LUFS, -3 dBFS peak, 44.1 kHz stereo Ogg Vorbis),
      and writes them directly to game/audio/<cue_id>.ogg.
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/antigravity/gece-yarisi-istasyonundan")
MANIFEST = ROOT / "game" / "audio" / "audio_pack_sources.json"
AUDIO_OUT = ROOT / "game" / "audio"
INBOX = ROOT / "audio_inbox"
SUPPORTED_EXTS = (".ogg", ".mp3", ".wav", ".flac", ".m4a", ".aac", ".opus")


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def cmd_status(cfg):
    cues = cfg["cues"]
    present = 0
    print("=== GECE YARISI İSTASYONUNDAN — SES PAKETİ DURUMU (12 CUE) ===")
    for c in cues:
        out_p = AUDIO_OUT / c["file"]
        ok = out_p.exists() and out_p.stat().st_size > 1024
        if ok:
            present += 1
            size_kb = out_p.stat().st_size / 1024.0
            print(f"  [OK]   game/audio/{c['file']:<26} ({c['channel']:<7}) {size_kb:6.1f} KB")
        else:
            print(f"  [WAIT] game/audio/{c['file']:<26} ({c['channel']:<7}) Öneri: {c['cc0_search']}")
    print(f"\nToplam Hazır: {present} / {len(cues)} dosya.")
    if present < len(cues):
        print(f"İpucu: İndirdiğiniz CC0 ses dosyalarını '{INBOX.name}/' içine '<cue_id>.mp3' (veya .wav/.ogg) olarak")
        print("bırakıp 'python3 tools/prepare_audio_pack.py --convert' çalıştırarak tek tıkla normalize edebilirsiniz.")


def cmd_convert(cfg):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("HATA: Sistemde 'ffmpeg' bulunamadı. Lütfen önce ffmpeg kurun (ör. sudo apt install ffmpeg veya brew install ffmpeg).")
        sys.exit(1)

    INBOX.mkdir(parents=True, exist_ok=True)
    converted = 0
    for c in cfg["cues"]:
        cid = c["id"]
        src = None
        for ext in SUPPORTED_EXTS:
            cand = INBOX / f"{cid}{ext}"
            if cand.exists() and cand.stat().st_size > 0:
                src = cand
                break
        if src is None:
            continue

        dst = AUDIO_OUT / c["file"]
        # Normalize to -16 LUFS, true peak -3 dBFS, 44.1kHz stereo Ogg Vorbis
        cmd = [
            ffmpeg, "-y", "-i", str(src),
            "-af", "loudnorm=I=-16:TP=-3:LRA=11",
            "-ar", "44100", "-ac", "2",
            "-c:a", "libvorbis", "-q:a", "4",
            str(dst),
        ]
        print(f"Dönüştürülüyor: {src.name} -> game/audio/{dst.name} ...")
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"  [HATA] {src.name}: {res.stderr.splitlines()[-1] if res.stderr else 'ffmpeg error'}")
        else:
            converted += 1
            print(f"  [OK] game/audio/{dst.name} ({dst.stat().st_size / 1024:.1f} KB)")

    print(f"\nDönüştürülen dosya sayısı: {converted}")
    cmd_status(cfg)


def main():
    parser = argparse.ArgumentParser(description="Season 1 Audio Pack Checker & FFmpeg OGG Normalizer")
    parser.add_argument("--status", action="store_true", help="Report status of all 12 expected OGG files")
    parser.add_argument("--convert", action="store_true", help="Convert & normalize files from audio_inbox/ to game/audio/")
    args = parser.parse_args()

    cfg = load_manifest()
    if args.convert:
        cmd_convert(cfg)
    else:
        cmd_status(cfg)


if __name__ == "__main__":
    main()
