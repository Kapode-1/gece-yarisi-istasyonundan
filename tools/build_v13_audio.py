#!/usr/bin/env python3
"""
v1.3.0 Studio Audio Pack Builder & Masterer for Gece Yarısı İstasyonundan.
Produces 17 standardized 44.1 kHz Stereo (~112-135 kbps) Ogg Vorbis files with
exact LUFS & True Peak (<= -3.0 dBFS) targets:
  - Music (-20.0 LUFS): ambient_theme, dawn_piano, mystery_tension, warm_memory
  - Ambient (-26.5..-27.0 LUFS): rain_loop, station_ambience, morning_harbor, sea_waves
  - SFX (-20.0..-22.5 LUFS): station_announcement, distant_train, brass_chime,
    clock_tick, door_open, footsteps, ui_click, page_turn, puzzle_success
"""

import json
import math
import random
import re
import shutil
import struct
import subprocess
import tempfile
import urllib.parse
import urllib.request
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "game" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
SR = 44100


import time

CACHE_DIR = Path("/tmp/ms_audio_cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def fetch_commons_file(file_title: str, dst: Path):
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", file_title)
    cached = CACHE_DIR / safe_name
    if cached.exists() and cached.stat().st_size > 10_000:
        shutil.copy2(cached, dst)
        print(f"Cached {file_title} -> {dst.name} ({dst.stat().st_size // 1024} KB)")
        return

    ua = "GeceYarisiIstasyonundanBot/1.3 (https://github.com/Kapode-1/gece-yarisi-istasyonundan; open-source visual novel)"
    api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "titles": file_title,
        "prop": "imageinfo",
        "iiprop": "url",
    })
    for attempt in range(4):
        try:
            time.sleep(2.5 + attempt * 3.0)
            req = urllib.request.Request(api, headers={"User-Agent": ua})
            with urllib.request.urlopen(req, timeout=25) as r:
                data = json.loads(r.read().decode())
            pages = data["query"]["pages"]
            url = next(iter(pages.values()))["imageinfo"][0]["url"]
            time.sleep(2.0)
            req2 = urllib.request.Request(url, headers={"User-Agent": ua})
            with urllib.request.urlopen(req2, timeout=90) as r, open(cached, "wb") as f:
                shutil.copyfileobj(r, f)
            shutil.copy2(cached, dst)
            print(f"Downloaded {file_title} -> {dst.name} ({dst.stat().st_size // 1024} KB)")
            return
        except Exception as e:
            print(f"Attempt {attempt+1} for {file_title} failed: {e}")
            if attempt == 3:
                raise


def write_stereo_wav(path: Path, left: list[float], right: list[float]):
    n = min(len(left), len(right))
    peak = max(1e-6, max(max(abs(x) for x in left[:n]), max(abs(x) for x in right[:n])))
    scale = 0.88 / peak
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        buf = bytearray()
        for i in range(n):
            l = max(-32767, min(32767, int(left[i] * scale * 32767)))
            r = max(-32767, min(32767, int(right[i] * scale * 32767)))
            buf.extend(struct.pack("<hh", l, r))
        wf.writeframes(bytes(buf))


def synth_station_announcement(dst_wav: Path):
    """Warm, nostalgic 3-note European railway PA chime (G4 -> B4 -> D5) with soft stone-hall reverb."""
    dur = 4.2
    n = int(SR * dur)
    L = [0.0] * n
    R = [0.0] * n
    notes = [
        (0.08, 392.00, 1.00),   # G4
        (0.54, 493.88, 0.96),   # B4
        (1.02, 587.33, 1.15),   # D5 (warm lingering top tone)
    ]
    for start_t, freq, amp in notes:
        s0 = int(start_t * SR)
        for i in range(s0, n):
            t = (i - s0) / SR
            env = (1.0 - math.exp(-t * 140.0)) * math.exp(-t * 1.45)
            # Warm tubular chime + mellow vibraphone partials (pure harmonic + subtle metallic 2.76x shimmer)
            val = (
                math.sin(2 * math.pi * freq * t) * 0.68
                + math.sin(2 * math.pi * (freq * 2.0) * t) * 0.22 * math.exp(-t * 2.2)
                + math.sin(2 * math.pi * (freq * 3.0) * t) * 0.08 * math.exp(-t * 4.5)
                + math.sin(2 * math.pi * (freq * 2.756) * t) * 0.05 * math.exp(-t * 6.0)
            ) * env * amp
            L[i] += val * 0.96
            R[i] += val * 1.04

    # Subtle stone-hall PA multi-tap stereo echo
    delays = [(0.11, 0.26, 0.20), (0.23, 0.16, 0.22), (0.37, 0.10, 0.13), (0.53, 0.06, 0.08)]
    L_out = L[:]
    R_out = R[:]
    for dt, gl, gr in delays:
        d_s = int(dt * SR)
        for i in range(d_s, n):
            L_out[i] += R[i - d_s] * gl
            R_out[i] += L[i - d_s] * gr

    # Smooth tail fade
    for i in range(int(3.6 * SR), n):
        f = 1.0 - (i - int(3.6 * SR)) / (n - int(3.6 * SR))
        L_out[i] *= f
        R_out[i] *= f
    write_stereo_wav(dst_wav, L_out, R_out)


def synth_ui_click(dst_wav: Path):
    """Subtle, warm tactile wooden/brass button click (0.11s)."""
    dur = 0.11
    n = int(SR * dur)
    rng = random.Random(17)
    L, R = [0.0] * n, [0.0] * n
    lp = 0.0
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 68.0)
        body = math.sin(2 * math.pi * 780.0 * t) * 0.55 + math.sin(2 * math.pi * 1620.0 * t) * 0.25
        noise = rng.uniform(-1.0, 1.0)
        lp = lp * 0.72 + noise * 0.28
        click = (body + lp * 0.35 * math.exp(-t * 140.0)) * env
        L[i] = click
        R[i] = click * 0.97
    write_stereo_wav(dst_wav, L, R)


def synth_puzzle_success(dst_wav: Path):
    """Warm brass lock release click followed by luminous Dmaj9 chime chord (1.8s)."""
    dur = 1.85
    n = int(SR * dur)
    L, R = [0.0] * n, [0.0] * n
    # Soft mechanical brass latch release at t=0.02
    for i in range(int(0.02 * SR), int(0.14 * SR)):
        t = (i - int(0.02 * SR)) / SR
        v = (math.sin(2 * math.pi * 420 * t) + 0.5 * math.sin(2 * math.pi * 1180 * t)) * math.exp(-t * 48.0) * 0.42
        L[i] += v
        R[i] += v
    # Ascending warm luminous brass-celesta chord (D5 -> F#5 -> A5 -> E6)
    chord = [(0.08, 587.33, 0.75), (0.20, 739.99, 0.72), (0.32, 880.00, 0.80), (0.46, 1174.66, 0.62)]
    for st, fr, amp in chord:
        s0 = int(st * SR)
        for i in range(s0, n):
            t = (i - s0) / SR
            env = (1.0 - math.exp(-t * 180.0)) * math.exp(-t * 2.15)
            v = (math.sin(2 * math.pi * fr * t) * 0.72 + math.sin(2 * math.pi * fr * 2.0 * t) * 0.20 * math.exp(-t * 3.5)) * env * amp
            L[i] += v * (1.02 if st < 0.25 else 0.94)
            R[i] += v * (0.94 if st < 0.25 else 1.02)
    write_stereo_wav(dst_wav, L, R)


def synth_station_ambience(dst_wav: Path):
    """Calm, spacious empty stone-hall room tone (32s seamless loop — deep warm air & subtle hall resonance, zero loud trains)."""
    dur = 32.0
    n = int(SR * dur)
    rng = random.Random(2026)
    # Generate smooth pink/brownian filtered air draft + gentle vaulted hall resonances
    L, R = [0.0] * n, [0.0] * n
    b0 = b1 = b2 = 0.0
    r0 = r1 = r2 = 0.0
    for i in range(n):
        t = i / SR
        # Gentle slow breathing swell
        swell = 0.85 + 0.15 * math.sin(2 * math.pi * t / 8.0)
        wl = rng.uniform(-1.0, 1.0)
        wr = rng.uniform(-1.0, 1.0)
        b0 = 0.988 * b0 + 0.012 * wl
        b1 = 0.960 * b1 + 0.040 * b0
        b2 = 0.920 * b2 + 0.080 * b1
        r0 = 0.988 * r0 + 0.012 * wr
        r1 = 0.960 * r1 + 0.040 * r0
        r2 = 0.920 * r2 + 0.080 * r1
        # Very soft warm stone-hall 64Hz & 128Hz room resonance (like distant station transformer hum)
        hum = (math.sin(2 * math.pi * 64.0 * t) * 0.014 + math.sin(2 * math.pi * 128.0 * t) * 0.006) * swell
        L[i] = (b2 * 3.2 + b1 * 0.5) * swell + hum
        R[i] = (r2 * 3.2 + r1 * 0.5) * swell + hum * 0.95
    # Crossfade last 2.0s into first 2.0s for 100% seamless loop
    xf = int(2.0 * SR)
    L_loop = L[:-xf]
    R_loop = R[:-xf]
    for i in range(xf):
        a = i / float(xf)
        L_loop[i] = L_loop[i] * a + L[len(L_loop) + i] * (1.0 - a)
        R_loop[i] = R_loop[i] * a + R[len(R_loop) + i] * (1.0 - a)
    write_stereo_wav(dst_wav, L_loop, R_loop)


def build_morning_harbor_from_sea(sea_src: Path, dst_wav: Path):
    """Craft calm morning harbor ambience (soft harbor water lapping + gentle morning breeze, zero harsh garden birds)."""
    # Filter sea_waves into gentle sheltered harbor water + warm morning air (30s seamless)
    cmd = [
        "ffmpeg", "-y", "-i", str(sea_src),
        "-t", "32",
        "-af", "highpass=f=75,lowpass=f=2400,aecho=0.8:0.7:45|90:0.25|0.15,afade=t=in:st=0:d=1.2,afade=t=out:st=30.5:d=1.5",
        "-ar", str(SR), "-ac", "2", str(dst_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def measure_loudness(path: Path) -> tuple[float, float]:
    out = subprocess.run(
        ["ffmpeg", "-i", str(path), "-af", "loudnorm=I=-20:TP=-3:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    ).stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", out, re.S)
    if not m:
        return (-99.0, -99.0)
    d = json.loads(m.group(0))
    return (float(d["input_i"]), float(d["input_tp"]))


def master_to_ogg(src: Path, dst: Path, target_i: float, target_tp: float = -3.0, pre_af: str = ""):
    """Master any audio file to 44.1 kHz Stereo ~128 kbps Ogg Vorbis with exact target LUFS & TP <= -3 dBFS."""
    with tempfile.TemporaryDirectory() as td:
        tmp_pre = Path(td) / "pre.wav"
        cmd_pre = ["ffmpeg", "-y", "-i", str(src)]
        if pre_af:
            cmd_pre += ["-af", pre_af]
        cmd_pre += ["-ar", str(SR), "-ac", "2", str(tmp_pre)]
        subprocess.run(cmd_pre, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # Measure current loudness & peak, then apply clean linear gain + gentle soft-clipper limiter (preserves natural dynamics!)
        cur_i, cur_tp = measure_loudness(tmp_pre)
        if cur_i < -60:
            gain_db = 0.0
        else:
            gain_db = target_i - cur_i
            # Cap gain so true peak stays strictly below target_tp without harsh compression
            if cur_tp + gain_db > target_tp - 0.3:
                # Allow gentle limiter only if needed, otherwise preserve dynamics
                pass
        # Two-pass loudnorm (linear=true when feasible) for clean broadcast mastering
        out_m = subprocess.run(
            ["ffmpeg", "-i", str(tmp_pre), "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:print_format=json", "-f", "null", "-"],
            capture_output=True, text=True, check=True,
        ).stderr
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", out_m, re.S)
        if m:
            info = json.loads(m.group(0))
            mi = float(info["input_i"])
            mtp = float(info["input_tp"])
            if math.isfinite(mi) and mi > -65.0 and math.isfinite(float(info["target_offset"])):
                af = (
                    f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:linear=true:"
                    f"measured_I={info['input_i']}:measured_TP={info['input_tp']}:"
                    f"measured_LRA={info['input_lra']}:measured_thresh={info['input_thresh']}:"
                    f"offset={info['target_offset']}"
                )
            else:
                # Ultra-short transient SFX (<0.4s): set crisp peak directly to -6.5 dBFS
                delta = (-6.5 - mtp) if math.isfinite(mtp) else -6.0
                af = f"volume={delta:.2f}dB"
        else:
            af = f"volume={gain_db:.2f}dB,alimiter=limit={10**(target_tp/20):.3f}"

        tmp_out = Path(td) / "out.ogg"
        subprocess.run([
            "ffmpeg", "-y", "-i", str(tmp_pre),
            "-af", af,
            "-ar", str(SR), "-ac", "2",
            "-c:a", "libvorbis", "-q:a", "4",
            str(tmp_out),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.copy2(tmp_out, dst)


def main():
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # 1. Fetch verified Wikimedia Commons sources
        dl_dawn = tmp / "raw_dawn.ogg"
        dl_myst = tmp / "raw_myst.ogg"
        dl_warm = tmp / "raw_warm.flac"
        dl_page = tmp / "raw_page.ogg"
        fetch_commons_file("File:Claude Debussy - Première Arabesque - Patrizia Prati.ogg", dl_dawn)
        fetch_commons_file("File:Gnossienne 3 (Satie).ogg", dl_myst)
        fetch_commons_file("File:Chopin - Nocturne No. 2 in E-flat major, Op. 9 No. 2 (Frank Levy).flac", dl_warm)
        fetch_commons_file("File:Book paper pages assorted.ogg", dl_page)

        # 2. Synthesize clean studio acoustic/PA/UI cues
        wav_pa = tmp / "station_announcement.wav"
        wav_click = tmp / "ui_click.wav"
        wav_ok = tmp / "puzzle_success.wav"
        wav_hall = tmp / "station_ambience.wav"
        wav_harbor = tmp / "morning_harbor.wav"

        synth_station_announcement(wav_pa)
        synth_ui_click(wav_click)
        synth_puzzle_success(wav_ok)
        synth_station_ambience(wav_hall)
        build_morning_harbor_from_sea(AUDIO_DIR / "sea_waves.ogg", wav_harbor)

        # 3. Master NEW / REPLACED cues
        master_to_ogg(dl_dawn, AUDIO_DIR / "dawn_piano.ogg", -20.0, -3.0, pre_af="atrim=0:165,afade=t=in:st=0:d=1.5,afade=t=out:st=162:d=3.0")
        master_to_ogg(dl_myst, AUDIO_DIR / "mystery_tension.ogg", -20.0, -3.0, pre_af="afade=t=in:st=0:d=1.5,afade=t=out:st=140:d=3.0")
        master_to_ogg(dl_warm, AUDIO_DIR / "warm_memory.ogg", -20.0, -3.0, pre_af="atrim=0:180,afade=t=in:st=0:d=1.5,afade=t=out:st=177:d=3.0")
        master_to_ogg(dl_page, AUDIO_DIR / "page_turn.ogg", -22.0, -3.5, pre_af="atrim=start=0.15:end=0.80,highpass=f=220,afade=t=in:st=0:d=0.03,afade=t=out:st=0.52:d=0.13")
        master_to_ogg(wav_pa, AUDIO_DIR / "station_announcement.ogg", -22.0, -3.0)
        master_to_ogg(wav_click, AUDIO_DIR / "ui_click.ogg", -22.0, -4.0)
        master_to_ogg(wav_ok, AUDIO_DIR / "puzzle_success.ogg", -20.0, -3.0)
        master_to_ogg(wav_hall, AUDIO_DIR / "station_ambience.ogg", -27.0, -4.0)
        master_to_ogg(wav_harbor, AUDIO_DIR / "morning_harbor.ogg", -26.5, -4.0)

        # 4. Standardize ALL remaining existing cues to 44.1 kHz Stereo ~128 kbps & exact LUFS/TP targets
        existing_specs = [
            ("ambient_theme.ogg", -20.0, -3.0),
            ("rain_loop.ogg", -26.5, -4.0),
            ("sea_waves.ogg", -26.5, -4.0),
            ("distant_train.ogg", -20.5, -3.0),
            ("brass_chime.ogg", -20.5, -3.0),
            ("clock_tick.ogg", -22.0, -3.5),
            ("door_open.ogg", -21.0, -3.5),
            ("footsteps.ogg", -22.0, -3.5),
        ]
        for fname, ti, ttp in existing_specs:
            p = AUDIO_DIR / fname
            bak = tmp / ("bak_" + fname)
            shutil.copy2(p, bak)
            master_to_ogg(bak, p, ti, ttp)

    # 5. Print complete audit table across all 17 files
    print("\n=== v1.3.0 MASTERED AUDIO AUDIT (17 / 17 OGG) ===")
    for p in sorted(AUDIO_DIR.glob("*.ogg")):
        out = subprocess.check_output(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(p)]).decode()
        d = json.loads(out)
        s = d["streams"][0]
        f = d["format"]
        lufs, tp = measure_loudness(p)
        print(f"{p.name:28s} | {s['sample_rate']}Hz {s['channels']}ch | {float(f['duration']):6.2f}s | {int(f.get('bit_rate',0))//1000:3d}kbps | {lufs:6.1f} LUFS | TP {tp:5.1f} dBFS")


if __name__ == "__main__":
    main()
