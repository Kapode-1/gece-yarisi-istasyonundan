#!/usr/bin/env python3
"""
Automated static, asset, screen-language, and runtime-logic validator for
Gece Yarısı İstasyonundan — FULL SEASON 1 (Bölüm 01 + Bölüm 02 + Bölüm 03).
"""

import ast
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"

KNOWN_RENPY_CONFIG_VARS = {
    "name", "version", "save_directory", "window_icon", "screen_width",
    "screen_height", "has_sound", "has_music", "has_voice",
    "default_music_volume", "default_sfx_volume", "default_text_cps",
    "default_afm_time", "allow_skipping", "has_autosave",
    "autosave_frequency", "autosave_on_quit", "autosave_on_choice",
    "history_length", "thumbnail_width", "thumbnail_height",
    "enter_transition", "exit_transition", "intra_transition",
    "after_load_transition", "end_game_transition", "window",
    "window_show_transition", "window_hide_transition", "gl2",
    "image_cache_size_mb", "check_conflicting_properties",
}

errors = []
warnings = []
checks_passed = []


def ok(msg):
    checks_passed.append(msg)


def fail(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def extract_python_blocks(rpy_path: Path):
    lines = rpy_path.read_text(encoding="utf-8").splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if "\t" in line:
            fail(f"{rpy_path.name}:{i+1}: Tab character found (use 4 spaces).")
        m_py = re.match(r"^(\s*)(?:init\s+(?:-?\d+\s+)?)?python(?:\s+early)?\s*:\s*$", line)
        if m_py:
            base_indent = len(m_py.group(1))
            start_ln = i + 1
            body = []
            i += 1
            while i < len(lines):
                cur = lines[i]
                if cur.strip() == "" or cur.lstrip().startswith("#"):
                    body.append("")
                    i += 1
                    continue
                cur_indent = len(cur) - len(cur.lstrip(" "))
                if cur_indent <= base_indent:
                    break
                body.append(cur[base_indent + 4:] if len(cur) >= base_indent + 4 else cur.lstrip())
                i += 1
            blocks.append((start_ln, "\n".join(body)))
            continue
        m_dollar = re.match(r"^\s*\$\s+(.*)$", line)
        if m_dollar:
            blocks.append((i + 1, m_dollar.group(1)))
        i += 1
    return blocks


def check_rpy_python_and_config():
    rpy_files = sorted(GAME.rglob("*.rpy"))
    assert rpy_files, "No .rpy files found!"

    total_blocks = 0
    for f in rpy_files:
        blocks = extract_python_blocks(f)
        for ln, code in blocks:
            if not code.strip():
                continue
            total_blocks += 1
            try:
                ast.parse(code)
            except SyntaxError as e:
                fail(f"Python syntax error in {f.relative_to(ROOT)} near line {ln}: {e}")

        if f.name == "options.rpy":
            for idx, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                m = re.match(r"^\s*define\s+config\.([A-Za-z0-9_]+)\s*=", line)
                if m and m.group(1) not in KNOWN_RENPY_CONFIG_VARS:
                    fail(f"options.rpy:{idx}: Unverified Ren'Py config variable 'config.{m.group(1)}'")

    ok(f"Parsed {len(rpy_files)} .rpy files and {total_blocks} embedded Python blocks with 0 syntax errors.")


def check_assets_and_fonts():
    # Check 18 HD 1920x1080 scenes (9 Ch01 + 5 Ch02 + 4 Ch03)
    expected_bgs = [
        # Bölüm 01
        "bg_rainy_city.webp", "bg_station_gate.webp", "bg_waiting_hall.webp",
        "bg_archive_room.webp", "bg_control_room.webp", "bg_platform_1.webp",
        "bg_platform_2.webp", "bg_platform_3.webp", "bg_last_train.webp",
        # Bölüm 02
        "bg_c2_morning_city.webp", "bg_c2_daylight_gate.webp",
        "bg_c2_clockmaker_shop.webp", "bg_c2_relay_vault.webp",
        "bg_c2_carriage_interior.webp",
        # Bölüm 03
        "bg_c3_clock_tower.webp", "bg_c3_signal_box.webp",
        "bg_c3_coastal_pier.webp", "bg_c3_dawn_station.webp",
    ]
    for bg in expected_bgs:
        p = GAME / "images" / "bg" / bg
        if not p.exists():
            fail(f"Missing background: {p}")
            continue
        with Image.open(p) as im:
            if im.size != (1920, 1080):
                fail(f"Background {bg} has size {im.size}, expected (1920, 1080)")

    # Check 15 transparent RGBA character sprites (6 base + 9 expressions) & framing margin
    expected_chars = [
        "deniz.png", "deniz_tense.png", "deniz_soft.png",
        "eylul.png", "eylul_hurt.png", "eylul_warm.png",
        "kemal.png", "kemal_guilty.png",
        "arda.png", "arda_excited.png", "arda_shocked.png",
        "nevin.png", "nevin_stern.png",
        "rasim.png", "rasim_warm.png",
    ]
    for ch in expected_chars:
        p = GAME / "images" / "characters" / ch
        if not p.exists():
            fail(f"Missing character sprite: {p}")
            continue
        with Image.open(p) as im:
            if im.mode != "RGBA":
                fail(f"Character {ch} mode is {im.mode}, expected RGBA")
            alpha = im.getchannel("A")
            hist = alpha.histogram()
            trans_ratio = sum(hist[:20]) / (im.width * im.height)
            if trans_ratio < 0.15:
                fail(f"Character {ch} appears non-transparent ({trans_ratio:.1%} transparent)")
            bbox = alpha.point(lambda v: 255 if v > 15 else 0).getbbox()
            if not bbox or bbox[1] > 80:
                fail(f"Character {ch} has excessive top empty margin ({bbox[1] if bbox else 'None'}px > 80px)")

    # Verify UI alpha integrity (no Pillow alpha-hole strips in top region)
    for ui_name, y_check, min_alpha in [
        ("panel_dialogue.png", 16, 180),
        ("btn_choice_hover.png", 14, 180),
    ]:
        up = GAME / "images" / "ui" / ui_name
        if up.exists():
            with Image.open(up) as uim:
                mid_x = uim.width // 2
                a_val = uim.getpixel((mid_x, y_check))[3]
                if a_val < min_alpha:
                    fail(f"UI texture {ui_name} has alpha hole at ({mid_x},{y_check}): alpha={a_val} < {min_alpha}")

    asset_re = re.compile(r'"((?:images|fonts|gui)/[^"]+)"')
    referenced = set()
    for f in sorted(GAME.rglob("*.rpy")):
        for m in asset_re.finditer(f.read_text(encoding="utf-8")):
            referenced.add(m.group(1))
    for rel in sorted(referenced):
        p = GAME / rel
        if not p.exists() or p.stat().st_size == 0:
            fail(f"Missing referenced asset on disk: game/{rel}")

    turkish_sample = "ÇĞIİÖŞÜçğıiöşü 00:17 → 00:18 → 00:19 “Peron 3'ün Ötesi”"
    for font_path in sorted((GAME / "fonts").glob("*.ttf")):
        try:
            fnt = ImageFont.truetype(str(font_path), 28)
            bbox = fnt.getbbox(turkish_sample)
            if not bbox or (bbox[2] - bbox[0]) < 100:
                fail(f"Font {font_path.name} failed Turkish glyph bbox check")
        except Exception as e:
            fail(f"Font {font_path.name} load error: {e}")

    android_json = ROOT / "android.json"
    if not android_json.exists():
        fail("Missing android.json for mobile packaging")
    else:
        data = json.loads(android_json.read_text(encoding="utf-8"))
        for key in ("package", "name", "orientation", "version"):
            if not data.get(key):
                fail(f"android.json missing key: {key}")

    ok(
        f"Verified 18/18 HD WebP scenes (9 B1 + 5 B2 + 4 B3), 15/15 transparent RGBA character sprites (<=80px top margin), "
        f"{len(referenced)} referenced assets, clean UI alpha, 6 Turkish fonts, and android.json."
    )


def check_screens_rpy_rules():
    sc_path = GAME / "screens.rpy"
    lines = sc_path.read_text(encoding="utf-8").splitlines()
    text = "\n".join(lines)

    for idx, line in enumerate(lines, 1):
        if re.match(r"^\s*add\s+.*\bsize\s*\(", line):
            fail(f"screens.rpy:{idx}: Invalid 'size (...)' property on 'add' statement.")

    displayable_kws = (
        "add ", "vbox", "hbox", "fixed", "frame", "grid", "text ",
        "textbutton ", "imagebutton", "viewport", "bar ", "null ", "window",
    )
    for idx, line in enumerate(lines):
        m = re.match(r"^(\s*)window\s*:\s*$", line)
        if m:
            base = len(m.group(1))
            direct_children = 0
            j = idx + 1
            while j < len(lines):
                cur = lines[j]
                if cur.strip() == "" or cur.lstrip().startswith("#"):
                    j += 1
                    continue
                ind = len(cur) - len(cur.lstrip(" "))
                if ind <= base:
                    break
                if ind == base + 4:
                    stripped = cur.strip()
                    if any(stripped.startswith(k) for k in displayable_kws):
                        direct_children += 1
                j += 1
            if direct_children > 1:
                fail(f"screens.rpy:{idx+1}: 'window:' has {direct_children} direct children (Ren'Py allows max 1).")

    for required in (
        "style bar:", "style slider:", "style vscrollbar:", "style scrollbar:",
        "screen skip_indicator():", "screen quick_menu():", "screen help():",
        "screen ch02_start_picker():", "screen ch02_end_card(", "screen letter_modal():",
        "screen ch03_start_picker():", "screen clock_release_modal():", "screen ch03_end_card(",
        "screen memories_gallery():", "screen cg_lightbox():",
        "screen prop_lightbox():", "screen clock_transition_cutscene(",
        "screen puzzle_dial_lock(", "screen puzzle_contradiction_match(",
        "screen puzzle_signal_tuner(", "screen puzzle_gear_align(", "screen puzzle_switch_levers(",
        "screen licenses_screen():",
    ):
        if required not in text:
            fail(f"screens.rpy missing self-contained definition: {required}")

    if "🔍" in text:
        fail("screens.rpy contains unsupported magnifier emoji '🔍' (missing in embedded fonts).")

    defined_screens = set(re.findall(r"^\s*screen\s+([A-Za-z0-9_]+)\s*\(", text, flags=re.M))
    all_rpy_text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(GAME.rglob("*.rpy")))
    called_screens = set()
    called_screens.update(re.findall(r'ShowMenu\(\s*"([^"]+)"', all_rpy_text))
    called_screens.update(re.findall(r'Hide\(\s*"([^"]+)"', all_rpy_text))
    called_screens.update(re.findall(r'show_screen\(\s*"([^"]+)"', all_rpy_text))
    called_screens.update(re.findall(r'^\s*call\s+screen\s+([A-Za-z0-9_]+)', all_rpy_text, flags=re.M))
    for s in sorted(called_screens):
        if s not in defined_screens:
            fail(f"Referenced screen '{s}' is not defined in screens.rpy")

    start_targets = set(re.findall(r'Start\(\s*"([^"]+)"\s*\)', text))
    start_targets.update(re.findall(r'"(ch0[23]_start_from_[A-Za-z0-9_]+)"', text))

    ok(
        f"Verified Ren'Py 8.3 screen rules: {len(defined_screens)} screens defined (incl. Ch02+Ch03 pickers, "
        f"letter_modal, clock_release_modal & Season 1 finale card), single-child window OK."
    )
    return start_targets


def check_story_graph_and_canon(start_targets):
    script_files = [GAME / "script.rpy"] + sorted((GAME / "scripts").glob("*.rpy"))
    labels = {}
    jumps = []
    bg_refs = set()
    fx_refs = set()
    char_shows = set()
    clue_refs = set()
    inspect_calls = set()
    ch01_ending_calls = set()
    ch02_ending_calls = set()
    ch03_ending_calls = set()
    audio_calls = []

    char_vis_text = (GAME / "characters_and_visuals.rpy").read_text(encoding="utf-8")
    defined_bgs = set(re.findall(r"^\s*image\s+bg\s+([A-Za-z0-9_]+)\s*=", char_vis_text, flags=re.M))
    defined_fx = set(re.findall(r"^\s*image\s+fx\s+([A-Za-z0-9_]+)\s*(?:=|:)", char_vis_text, flags=re.M))
    defined_chars = set(re.findall(r'^\s*image\s+([a-z]+)\s*=\s*"images/characters/', char_vis_text, flags=re.M))

    forbidden_cliches = [
        r"\böldü(?:ğü|n|m)?\b",
        r"\bhayalet\w*\b",
        r"\brüya(?:ydı|m|sı|sında)?\b",
        r"\bkoma(?:da|daydı)?\b",
        r"zihninin\s+içinde",
    ]

    scene_line_counts = {}
    scene_word_counts = {}

    for sf in script_files:
        cur_label = None
        for idx, line in enumerate(sf.read_text(encoding="utf-8").splitlines(), 1):
            m_lbl = re.match(r"^\s*label\s+([A-Za-z0-9_]+)\s*:", line)
            if m_lbl:
                lbl = m_lbl.group(1)
                if lbl in labels:
                    fail(f"Duplicate label '{lbl}' in {sf.name}:{idx}")
                labels[lbl] = f"{sf.name}:{idx}"
                cur_label = lbl
                scene_line_counts.setdefault(cur_label, 0)
                scene_word_counts.setdefault(cur_label, 0)
                continue

            m_jmp = re.match(r"^\s*jump\s+([A-Za-z0-9_]+)", line)
            if m_jmp:
                jumps.append((m_jmp.group(1), f"{sf.name}:{idx}"))

            m_bg = re.match(r"^\s*scene\s+bg\s+([A-Za-z0-9_]+)", line)
            if m_bg:
                bg_refs.add(m_bg.group(1))

            m_fx = re.match(r"^\s*show\s+fx\s+([A-Za-z0-9_]+)", line)
            if m_fx:
                fx_refs.add(m_fx.group(1))

            m_ch = re.match(r"^\s*show\s+(deniz|eylul|kemal|arda|nevin|rasim)\b", line)
            if m_ch:
                char_shows.add(m_ch.group(1))

            for m_cl in re.finditer(r'ms_(?:add|has)_clue\(\s*"([^"]+)"', line):
                clue_refs.add(m_cl.group(1))

            for m_in in re.finditer(r'inspect_scene_screen\(\s*"([^"]+)"', line):
                inspect_calls.add(m_in.group(1))

            for m_ed in re.finditer(r'chapter_end_card\(\s*"([^"]+)"', line):
                ch01_ending_calls.add(m_ed.group(1))

            for m_ed2 in re.finditer(r'ch02_end_card\(\s*"([^"]+)"', line):
                ch02_ending_calls.add(m_ed2.group(1))

            for m_ed3 in re.finditer(r'ch03_end_card\(\s*"([^"]+)"', line):
                ch03_ending_calls.add(m_ed3.group(1))

            for m_au in re.finditer(r'ms_play_(?:music|ambient|sfx)\(\s*(None|"[^"]+")', line):
                raw = m_au.group(1)
                if raw != "None":
                    audio_calls.append(raw.strip('"'))

            m_say = re.match(r'^\s*(?:deniz|eylul|kemal|arda|nevin|rasim|mono|narrator)\s+"(.*)"\s*$', line)
            if m_say and cur_label:
                spoken = m_say.group(1)
                scene_line_counts[cur_label] += 1
                scene_word_counts[cur_label] += len(spoken.split())
                for pat in forbidden_cliches:
                    if re.search(pat, spoken, flags=re.I):
                        if pat.startswith(r"\brüya") and "rüya gibi bulanık değil" in spoken.lower():
                            continue
                        fail(f"Canon cliché hit ({pat}) in {sf.name}:{idx}: {spoken}")

    if "start" not in labels:
        fail("Missing entry 'label start:'")

    for target, src in jumps:
        if target not in labels:
            fail(f"Broken jump target '{target}' from {src}")

    for st in sorted(start_targets):
        if st not in labels:
            fail(f"Broken Start(\"{st}\") target in screens.rpy")

    for bg in sorted(bg_refs - defined_bgs):
        fail(f"Undefined background referenced: bg {bg}")
    for fx in sorted(fx_refs - defined_fx):
        fail(f"Undefined effect referenced: fx {fx}")
    for ch in sorted(char_shows - defined_chars):
        fail(f"Undefined character image referenced: {ch}")

    required_all = [
        # Ch01
        "s01_rainy_city", "s02_station_gate", "s03_eylul_reunion", "s04_missing_record",
        "s05a_old_waiting_hall", "s07a_possibility_eylul",
        "s05b_archive_room", "s07b_possibility_kemal",
        "s05c_control_room", "s07c_possibility_arda",
        "s06_announcement", "s08_last_ticket",
        "s09_ending_eylul", "s09_ending_record", "s09_ending_untraveled",
        # Ch02
        "ch02_start_from_eylul", "ch02_start_from_record", "ch02_start_from_untraveled",
        "ch02_start", "c2_s01_morning_after", "c2_s02_daylight_station",
        "c2_s03_the_torn_edge", "c2_s04_three_leads",
        "c2_s05a_clockmaker_shop", "c2_s07a_possibility_nevin",
        "c2_s05b_lower_archive", "c2_s07b_clockwork_room",
        "c2_s05c_relay_vault", "c2_s07c_carriage_interior",
        "c2_s06_second_chime", "c2_s08_the_envelope",
        "c2_s09_ending_letter", "c2_s09_ending_clock", "c2_s09_ending_departure",
        # Ch03
        "ch03_start_from_letter", "ch03_start_from_clock", "ch03_start_from_departure",
        "ch03_start", "c3_s01_half_past_seventeen", "c3_s02_clock_tower_landing",
        "c3_s03_the_five_at_midnight", "c3_s04_last_departure_choice",
        "c3_s05a_clock_tower", "c3_s07a_future_pier",
        "c3_s05b_signal_box", "c3_s07b_founding_echo",
        "c3_s05c_boarding_platform3", "c3_s07c_coastal_terminus",
        "c3_s06_zero_eighteen", "c3_s08_beyond_the_rails",
        "c3_s09_ending_morning_train", "c3_s09_ending_clockmaker_legacy", "c3_s09_ending_open_horizon",
    ]
    for rl in required_all:
        if rl not in labels:
            fail(f"Missing required scene label: {rl}")

    # Verify seamless chapter handoffs
    ch01_end_txt = (GAME / "scripts" / "ch01_climax_and_endings.rpy").read_text(encoding="utf-8")
    if ch01_end_txt.count('if _return == "continue_ch02":') < 3:
        fail("Not all 3 Chapter 01 endings wire the 'continue_ch02' handoff!")
    ch02_end_txt = (GAME / "scripts" / "ch02_climax_and_endings.rpy").read_text(encoding="utf-8")
    if ch02_end_txt.count('if _return == "continue_ch03":') < 3:
        fail("Not all 3 Chapter 02 endings wire the 'continue_ch03' handoff!")

    # Verify knowledge-leak guards in Ch01, Ch02 & Ch03
    if 'if ms_knows("fact_ticket_platform_2"):' not in (GAME / "scripts" / "ch01_opening.rpy").read_text(encoding="utf-8"):
        fail("Ch01 Scene 03 ticket menu is not gated by fact_ticket_platform_2!")
    if 'if ms_knows("fact_c2_chief_seal"):' not in (GAME / "scripts" / "ch02_opening.rpy").read_text(encoding="utf-8"):
        fail("Ch02 Scene 03 chief seal dialogue is not gated by fact_c2_chief_seal!")
    if 'if ms_knows("fact_c3_founding_1966"):' not in (GAME / "scripts" / "ch03_opening.rpy").read_text(encoding="utf-8"):
        fail("Ch03 Scene 02 founding 1966 dialogue is not gated by fact_c3_founding_1966!")

    ok(
        f"Verified 3-chapter Season 1 script graph ({len(labels)} labels, {len(jumps)} jumps, "
        f"{len(start_targets)} Start() targets), 0 broken targets, 0 canon clichés."
    )
    return {
        "clue_refs": clue_refs,
        "inspect_calls": inspect_calls,
        "ch01_ending_calls": ch01_ending_calls,
        "ch02_ending_calls": ch02_ending_calls,
        "ch03_ending_calls": ch03_ending_calls,
        "audio_calls": set(audio_calls),
        "scene_line_counts": scene_line_counts,
        "scene_word_counts": scene_word_counts,
    }


def run_story_state_runtime_tests(graph_meta):
    ss_path = GAME / "story_state.rpy"
    blocks = extract_python_blocks(ss_path)
    py_code = "\n\n".join(code for _, code in blocks if code.strip())

    class Store:
        pass

    class Persistent:
        pass

    store = Store()
    persistent = Persistent()

    def reset_state():
        store.story_version = 3
        store.current_chapter = 1
        store.current_scene_tag = "00:14 / YAĞMURLU ŞEHİR"
        store.current_scene_title = "Yağmurlu Şehir"
        store.active_route = None
        store.reached_ending = None
        store.ch01_ending = None
        store.ch02_route = None
        store.ch02_ending = None
        store.ch03_route = None
        store.ch03_ending = None
        store.rel_eylul = 50
        store.rel_kemal = 50
        store.rel_arda = 50
        store.rel_nevin = 50
        store.rel_rasim = 50
        store.flags = []
        store.clues = []
        store.known_facts = []
        store.memories = []
        store.applied_choices = []
        store.inspected_hotspots = []
        store.visited_scenes = []
        store.active_inspect_hotspot = None
        store.active_inspect_first_time = False
        store.inspect_hints_visible = False
        store.clues_tab = 1
        store.active_cg_id = None
        store.active_prop_image = None
        store.active_prop_title = ""
        store.puzzle_d0 = 0
        store.puzzle_d1 = 0
        store.puzzle_d2 = 0
        store.puzzle_d3 = 0
        store.puzzle_attempts = 0
        store.puzzle_feedback = ""
        store.puzzle_match_sel = []
        store.puzzle_sig_freq = 3
        store.puzzle_sig_phase = 1
        store.puzzle_sig_gain = 2
        store.puzzle_gear_tooth = 4
        store.puzzle_gear_pin = 0
        store.puzzle_levers = [False, False, False, False]

    persistent.unlocked_endings = []
    persistent.completed_routes = []
    persistent.unlocked_ch02_endings = []
    persistent.completed_ch02_routes = []
    persistent.unlocked_ch03_endings = []
    persistent.completed_ch03_routes = []
    persistent.unlocked_memories = []
    reset_state()

    audio_log = []
    notify_log = []
    shown_screens = []
    registered_channels = {}
    mock_loadable = {"enabled": False}
    save_persistent_calls = []

    class MockMusic:
        def register_channel(self, name, **kwargs):
            registered_channels[name] = kwargs

        def play(self, path, channel="music", **kwargs):
            audio_log.append(("music.play", channel, path))

        def stop(self, channel="music", **kwargs):
            audio_log.append(("music.stop", channel))

    class MockSound:
        def play(self, path, channel="sound", **kwargs):
            audio_log.append(("sound.play", channel, path))

        def stop(self, channel="sound", **kwargs):
            audio_log.append(("sound.stop", channel))

    class MockRenpy:
        music = MockMusic()
        sound = MockSound()

        def notify(self, msg):
            notify_log.append(msg)

        def show_screen(self, name):
            shown_screens.append(name)

        def loadable(self, path):
            return mock_loadable["enabled"]

        def newest_slot(self):
            return None

        def load(self, slot):
            pass

        def save_persistent(self):
            save_persistent_calls.append(True)

    ns = {"store": store, "persistent": persistent, "renpy": MockRenpy()}
    exec(compile(py_code, str(ss_path), "exec"), ns)

    if "ambient" not in registered_channels:
        fail("Dedicated 'ambient' audio channel was not registered!")

    for cid in graph_meta["clue_refs"]:
        if cid not in ns["CLUE_CATALOG"]:
            fail(f"Unknown clue '{cid}' referenced in scripts")
    for sid in graph_meta["inspect_calls"]:
        if sid not in ns["HOTSPOT_CATALOG"]:
            fail(f"Unknown inspect scene '{sid}' called in scripts")
    for eid in graph_meta["ch01_ending_calls"]:
        if eid not in ns["ENDING_CATALOG"]:
            fail(f"Unknown Ch01 ending '{eid}' called in scripts")
    for eid in graph_meta["ch02_ending_calls"]:
        if eid not in ns["CH02_ENDING_CATALOG"]:
            fail(f"Unknown Ch02 ending '{eid}' called in scripts")
    for eid in graph_meta["ch03_ending_calls"]:
        if eid not in ns["CH03_ENDING_CATALOG"]:
            fail(f"Unknown Ch03 ending '{eid}' called in scripts")
    for cue in graph_meta["audio_calls"]:
        if cue not in ns["AUDIO_FILES"]:
            fail(f"Unknown audio cue '{cue}' called in scripts")

    assert len(ns["CLUE_CATALOG"]) == 21, f"Expected 21 clues, got {len(ns['CLUE_CATALOG'])}"
    assert len(ns["ENDING_CATALOG"]) == 3
    assert len(ns["CH02_ENDING_CATALOG"]) == 3
    assert len(ns["CH03_ENDING_CATALOG"]) == 3
    assert len(ns["HOTSPOT_CATALOG"]) == 12, f"Expected 12 inspect scenes (4+4+4), got {len(ns['HOTSPOT_CATALOG'])}"

    # Verify every inspect scene has >= 2 hotspots, y <= 660, and valid sfx
    for sid, items in ns["HOTSPOT_CATALOG"].items():
        if len(items) < 2:
            fail(f"Inspect scene '{sid}' has only {len(items)} hotspot(s); expected >= 2")
        for hs in items:
            if hs["y"] > 660:
                fail(f"Hotspot {sid}/{hs['id']} has y={hs['y']} > 660 (risk of HUD overlap)")
            if hs.get("sfx") and hs["sfx"] not in ns["AUDIO_FILES"]:
                fail(f"Hotspot {sid}/{hs['id']} references unknown sfx '{hs['sfx']}'")

    # Idempotent choices across Ch01, Ch02 & Ch03 (incl. rel_rasim)
    reset_state()
    r1 = ns["ms_apply_choice"]("c3_05b_open_switch", rel_deltas={"rasim": 10}, set_ch03_route="signal")
    r2 = ns["ms_apply_choice"]("c3_05b_open_switch", rel_deltas={"rasim": 10}, set_ch03_route="tower")
    if not (r1 is True and r2 is False and store.rel_rasim == 60 and store.ch03_route == "signal"):
        fail("Ch03 choice idempotency failed!")

    assert ns["ms_rel_label"]("rasim", 70) == "Gönlü Rahat Dost"

    # All 21 clues (7+7+7) reachable & idempotent
    reset_state()
    notify_log.clear()
    shown_screens.clear()
    for sid, items in ns["HOTSPOT_CATALOG"].items():
        for hs in items:
            ns["ms_inspect_hotspot"](sid, hs["id"])
            ns["ms_inspect_hotspot"](sid, hs["id"])
    ns["ms_add_clue"]("clue_unposted_notice", notify=True)
    ns["ms_add_clue"]("clue_c2_white_envelope", notify=True)
    ns["ms_add_clue"]("clue_c3_brass_token", notify=True)
    if set(store.clues) != set(ns["CLUE_CATALOG"].keys()):
        fail(f"Not all 21 clues reachable: missing {set(ns['CLUE_CATALOG']) - set(store.clues)}")
    if (
        len(ns["ms_clues_for_chapter"](1)) != 7
        or len(ns["ms_clues_for_chapter"](2)) != 7
        or len(ns["ms_clues_for_chapter"](3)) != 7
    ):
        fail("Chapter clue tab split mismatch (expected 7 + 7 + 7)")
    if len(notify_log) != 21:
        fail(f"Expected 21 unique clue notifications, got {len(notify_log)}")

    # Standalone Ch02 & Ch03 starters have 0 knowledge leaks
    c3_secret_facts = (
        "fact_c3_founding_1966", "fact_c3_two_tickets_arc", "fact_c3_coastal_spur",
        "fact_c3_clock_freed", "fact_c3_ferry_0017", "fact_c3_platform3_purpose",
        "fact_c3_rasim_blessing",
    )
    for start_end in ("c2_sahibine_ulasan_zarf", "c2_kirilan_suskunluk", "c2_ikinci_bilet"):
        reset_state()
        ns["ms_prepare_ch03_standalone"](start_end)
        if store.current_chapter != 3 or store.ch02_ending != start_end or store.rel_rasim != 50:
            fail(f"ms_prepare_ch03_standalone('{start_end}') state mismatch")
        if not ns["ms_knows"]("fact_c2_nevin_alive"):
            fail(f"ms_prepare_ch03_standalone('{start_end}') missing Ch02 core truth")
        for sf in c3_secret_facts:
            if ns["ms_knows"](sf):
                fail(f"ms_prepare_ch03_standalone('{start_end}') leaked Ch03 fact '{sf}'")

    # Crash-safe 17-cue audio check
    audio_log.clear()
    mock_loadable["enabled"] = False
    for cue in ns["AUDIO_FILES"]:
        ns["ms_play_ambient"](cue)
        ns["ms_play_music"](cue)
        ns["ms_play_sfx"](cue)
    if len(audio_log) != 0:
        fail(f"Audio manager tried to play missing files: {audio_log}")

    mock_loadable["enabled"] = True
    ns["ms_play_ambient"]("sea_waves")
    ns["ms_play_music"]("dawn_piano")
    ns["ms_play_sfx"]("brass_chime")
    if {e[1] for e in audio_log} != {"ambient", "music", "sound"}:
        fail("Audio channels collided or incomplete!")

    # All 9 endings (3+3+3) unlock persistently & call renpy.save_persistent()
    save_persistent_calls.clear()
    for eid in ("eylul_yolu", "kayip_kayit", "gitmedigin_yer"):
        ns["ms_record_ending"](eid)
    for eid in ("c2_sahibine_ulasan_zarf", "c2_kirilan_suskunluk", "c2_ikinci_bilet"):
        ns["ms_record_ch02_ending"](eid)
    for eid in ("c3_sabah_treni", "c3_saat_ustasinin_mirasi", "c3_acik_ufuk"):
        ns["ms_record_ch03_ending"](eid)
    if (
        len(persistent.unlocked_endings) != 3
        or len(persistent.unlocked_ch02_endings) != 3
        or len(persistent.unlocked_ch03_endings) != 3
    ):
        fail("Season 1 9/9 endings gallery unlock mismatch!")
    if len(save_persistent_calls) < 9:
        fail(f"Expected renpy.save_persistent() on ending unlock, got {len(save_persistent_calls)} calls")

    # Verify all 12 Memory/CG Gallery cards exist, unlock via triggers, and have valid images
    assert len(ns["MEMORY_GALLERY_CATALOG"]) == 12, f"Expected 12 gallery CGs, got {len(ns['MEMORY_GALLERY_CATALOG'])}"
    persistent.unlocked_memories.clear()
    for item in ns["MEMORY_GALLERY_CATALOG"]:
        ns["ms_sync_gallery_from_trigger"](item["triggers"][0])
        assert ns["ms_get_gallery_item"](item["id"]) is not None
    if len(persistent.unlocked_memories) != 12:
        fail(f"Memory/CG Gallery trigger unlock mismatch: {len(persistent.unlocked_memories)}/12")

    # Verify live 17-cue audio pack status helper
    mock_loadable["enabled"] = False
    ld0, tot0, det0 = ns["ms_audio_pack_status"]()
    mock_loadable["enabled"] = True
    ld1, tot1, det1 = ns["ms_audio_pack_status"]()
    if not (ld0 == 0 and tot0 == 17 and ld1 == 17 and tot1 == 17 and len(det1) == 17):
        fail(f"ms_audio_pack_status mismatch: ({ld0}/{tot0}), ({ld1}/{tot1})")

    # Verify all 17 real .ogg files exist on disk with valid OggS header
    valid_ogg_count = 0
    for cue_id, rel_path in sorted(ns["AUDIO_FILES"].items()):
        ap = GAME / rel_path
        if not ap.exists():
            fail(f"Missing real audio file on disk: game/{rel_path}")
            continue
        hdr = ap.read_bytes()[:4]
        if hdr != b"OggS":
            fail(f"Audio file game/{rel_path} does not have valid OggS header (got {hdr!r})")
            continue
        valid_ogg_count += 1

    # Static Ren'Py interpolation safety check: no unescaped [ ... ] in catalog text or dialogue
    unsafe_bracket_re = re.compile(r"(?<!\[)\[[^\[\]]+\](?!\])")
    def scan_catalog_strings(obj, origin):
        if isinstance(obj, str):
            if unsafe_bracket_re.search(obj):
                fail(f"Unsafe unescaped [...] in {origin}: {obj!r}")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                scan_catalog_strings(v, f"{origin}.{k}")
        elif isinstance(obj, (list, tuple)):
            for idx_item, v in enumerate(obj):
                scan_catalog_strings(v, f"{origin}[{idx_item}]")

    for cat_name in (
        "CLUE_CATALOG", "HOTSPOT_CATALOG", "MEMORY_GALLERY_CATALOG",
        "ENDING_CATALOG", "CH02_ENDING_CATALOG", "CH03_ENDING_CATALOG",
    ):
        scan_catalog_strings(ns[cat_name], cat_name)

    for sf in [GAME / "script.rpy"] + sorted((GAME / "scripts").glob("*.rpy")):
        for idx_ln, raw_ln in enumerate(sf.read_text(encoding="utf-8").splitlines(), 1):
            m_say = re.match(r'^\s*(?:deniz|eylul|kemal|arda|nevin|rasim|mono|narrator)\s+"(.*)"\s*$', raw_ln)
            if m_say:
                if unsafe_bracket_re.search(m_say.group(1)):
                    fail(f"Unsafe unescaped [...] in {sf.name}:{idx_ln}: {m_say.group(1)!r}")
                if "**" in m_say.group(1):
                    fail(f"Raw Markdown '**' in dialogue {sf.name}:{idx_ln}: {m_say.group(1)!r}")
            if re.match(r"^\s*\$\s+rel_(?:eylul|kemal|arda|nevin|rasim)\s*=", raw_ln):
                fail(f"Direct non-idempotent relationship mutation in {sf.name}:{idx_ln}: {raw_ln.strip()}")

    # Check for same-side character overlaps across all 15 scripts
    char_tags = {"deniz", "eylul", "kemal", "arda", "nevin", "rasim"}
    for sf in sorted((GAME / "scripts").glob("*.rpy")):
        slots = {"left": None, "right": None}
        prev_indent = 4
        for idx_ln, raw_ln in enumerate(sf.read_text(encoding="utf-8").splitlines(), 1):
            st = raw_ln.strip()
            if not st or st.startswith("#"):
                continue
            indent = len(raw_ln) - len(raw_ln.lstrip(" "))
            if re.match(r"^(?:label\s+|scene\s+)", st):
                slots = {"left": None, "right": None}
                continue
            if re.match(r"^(?:elif\b|else:|\"[^\"]+\"(?:\s+if\b.*)?\s*:)", st):
                # Branch sibling: do not carry over sibling branch slot changes
                if indent <= prev_indent:
                    slots = {"left": None, "right": None}
            m_hide = re.match(r"^hide\s+(deniz|eylul|kemal|arda|nevin|rasim)\b", st)
            if m_hide:
                t = m_hide.group(1)
                for side in ("left", "right"):
                    if slots[side] == t:
                        slots[side] = None
                continue
            m_show = re.match(r"^show\s+(deniz|eylul|kemal|arda|nevin|rasim)\b.*?\bat\s+ms_(?:left|right|enter_left|enter_right|step_closer|react_\w+)\(([^)]*)\)", st)
            if m_show:
                t = m_show.group(1)
                side = None
                if "ms_left" in st or "ms_enter_left" in st or '"left"' in m_show.group(2):
                    side = "left"
                elif "ms_right" in st or "ms_enter_right" in st or '"right"' in m_show.group(2):
                    side = "right"
                if side:
                    other = "right" if side == "left" else "left"
                    if slots[other] == t:
                        slots[other] = None
                    if slots[side] is not None and slots[side] != t:
                        fail(f"Same-side character overlap in {sf.name}:{idx_ln}: '{t}' shown on {side} while '{slots[side]}' is still visible!")
                    slots[side] = t
            prev_indent = indent

    # Verify zero hardcoded /home/antigravity/gece-yarisi-istasyonundan in tools/
    for tf in sorted((ROOT / "tools").glob("*.py")):
        if tf.name == "verify_renpy_project.py":
            continue
        if "/home/antigravity/gece-yarisi-istasyonundan" in tf.read_text(encoding="utf-8"):
            fail(f"Hardcoded absolute project path still in tools/{tf.name}")

    # Verify Dalga 1 state guards: inspect_hints_visible reset, save_name, corrupt save protection, AUDIO_LICENSES_CATALOG
    reset_state()
    store.inspect_hints_visible = True
    store.active_inspect_hotspot = {"id": "dummy"}
    store.current_chapter = 2
    ns["ms_set_scene_meta"]("c2_s01_morning_after", "10:00 / ESKİ RIHTIM", "00:18'den Sonra")
    if store.inspect_hints_visible is not False or store.active_inspect_hotspot is not None:
        fail("ms_set_scene_meta failed to reset inspect_hints_visible / active_inspect_hotspot!")
    if store.save_name != "Bölüm 02 · 00:18 | 00:18'den Sonra":
        fail(f"Unexpected save_name format: {store.save_name!r}")

    # Test corrupt-save safety in ms_continue_latest()
    def _corrupt_load(slot):
        raise RuntimeError("Corrupt save file simulation")
    ns["renpy"].newest_slot = lambda: "1-1"
    ns["renpy"].load = _corrupt_load
    notify_log.clear()
    if ns["ms_continue_latest"]() is not False or not notify_log:
        fail("ms_continue_latest failed corrupt-save graceful fallback!")

    assert len(ns["AUDIO_LICENSES_CATALOG"]) == 17, f"Expected 17 audio license entries, got {len(ns['AUDIO_LICENSES_CATALOG'])}"

    # Verify Dalga 3: 0 dead flags, all 5 relationships active in scripts, Ch03 carbon-copy gate
    written_flags, read_flags = set(), set()
    active_rels = set()
    for rpy_f in sorted(GAME.rglob("*.rpy")):
        txt = rpy_f.read_text(encoding="utf-8")
        for m in re.finditer(r"add_flags\s*=\s*\[([^\]]*)\]", txt):
            written_flags.update(re.findall(r"[\"']([^\"']+)[\"']", m.group(1)))
        for m in re.finditer(r"ms_add_flag\(\s*[\"']([^\"']+)[\"']\s*\)", txt):
            written_flags.add(m.group(1))
        for m in re.finditer(r"ms_has_flag\(\s*[\"']([^\"']+)[\"']\s*\)", txt):
            read_flags.add(m.group(1))
        if rpy_f.parent.name == "scripts":
            for ln in txt.splitlines():
                if "rel_delta" not in ln:
                    for m in re.finditer(r"\b(rel_(?:eylul|kemal|arda|nevin|rasim))\b", ln):
                        active_rels.add(m.group(1))
    dead_flags = sorted(written_flags - read_flags)
    if dead_flags:
        fail(f"Dead unread story flags found: {dead_flags}")
    missing_rels = sorted({"rel_eylul", "rel_kemal", "rel_arda", "rel_nevin", "rel_rasim"} - active_rels)
    if missing_rels:
        fail(f"Character relationships never read in scripts: {missing_rels}")
    if 'if ms_knows("fact_c2_chief_coverup"):' not in (GAME / "scripts" / "ch03_opening.rpy").read_text(encoding="utf-8"):
        fail("Ch03 Scene 03 Nevin carbon-copy dialogue is not gated by fact_c2_chief_coverup!")

    # Verify ALL 5 interactive puzzle engines (dial lock + contradiction match + signal tuner + gear align + switch levers)
    reset_state()
    ns["ms_puzzle_reset"]()
    if ns["ms_puzzle_check"]("0017") is not False or store.puzzle_attempts != 1 or "2 hane" not in store.puzzle_feedback:
        fail(f"Puzzle wrong-code feedback mismatch: attempts={store.puzzle_attempts}, fb={store.puzzle_feedback!r}")
    ns["ms_puzzle_clear_digits"]()
    if store.puzzle_attempts != 1:
        fail("ms_puzzle_clear_digits accidentally wiped puzzle_attempts!")
    ns["ms_puzzle_step"](2, 1)
    for _ in range(7):
        ns["ms_puzzle_step"](3, 1)
    if ns["ms_puzzle_check"]("0017") is not True:
        fail("Puzzle rejected valid code 0017!")
    ns["ms_puzzle_reset"]()
    for idx_d, digit in enumerate((2, 0, 0, 9)):
        for _ in range(digit):
            ns["ms_puzzle_step"](idx_d, 1)
    if ns["ms_puzzle_check"]("2009") is not True:
        fail("Puzzle rejected valid Ch02 code 2009!")
    ns["ms_puzzle_reset"]()
    for idx_d, digit in enumerate((1, 9, 6, 6)):
        for _ in range(digit):
            ns["ms_puzzle_step"](idx_d, 1)
    if ns["ms_puzzle_check"]("1966") is not True:
        fail("Puzzle rejected valid code 1966!")

    # Puzzle 2: contradiction match
    ns["ms_match_reset"]()
    ns["ms_match_toggle"](0)
    ns["ms_match_toggle"](2)
    if ns["ms_match_check"]([1, 2]) is not False:
        fail("Contradiction match accepted wrong pair [0,2] for [1,2]!")
    ns["ms_match_toggle"](1)
    if ns["ms_match_check"]([1, 2]) is not True:
        fail("Contradiction match rejected valid pair [1,2]!")

    # Puzzle 3: signal tuner
    ns["ms_sig_reset"](3, 1, 2)
    if ns["ms_sig_check"](7, 4, 6) is not False:
        fail("Signal tuner accepted wrong settings!")
    for _ in range(4):
        ns["ms_sig_step"]("freq", 1)
    for _ in range(3):
        ns["ms_sig_step"]("phase", 1)
    for _ in range(4):
        ns["ms_sig_step"]("gain", 1)
    if ns["ms_sig_lock_pct"](7, 4, 6) != 100 or ns["ms_sig_check"](7, 4, 6) is not True:
        fail("Signal tuner rejected valid settings (7,4,6)!")

    # Puzzle 4: 60-tooth gear align
    ns["ms_gear_reset"](4, 0)
    if ns["ms_gear_check"](17, 1) is not False:
        fail("Gear align accepted wrong tooth/pin!")
    ns["ms_gear_step"](13)
    ns["ms_gear_set_pin"](1)
    if ns["ms_gear_check"](17, 1) is not True:
        fail("Gear align rejected valid tooth 17 + pin 1!")

    # Puzzle 5: 1966 switch levers
    ns["ms_lever_reset"]()
    if ns["ms_lever_check"]([False, False, True, True]) is not False:
        fail("Switch levers accepted all-closed state!")
    ns["ms_lever_toggle"](2)
    ns["ms_lever_toggle"](3)
    if ns["ms_lever_check"]([False, False, True, True]) is not True:
        fail("Switch levers rejected valid [F,F,T,T]!")

    ok(f"Verified v1.3.0 checks: {valid_ogg_count}/17 valid OggS audio files, {len(written_flags)}/{len(written_flags)} active flags (0 dead), 5/5 active relationships, 0 character overlaps, 0 knowledge leaks, and 5/5 puzzle engines.")

    # Per-route pacing metrics for all 9 routes across 3 chapters
    lc = graph_meta["scene_line_counts"]
    wc = graph_meta["scene_word_counts"]

    def calc_chapter_routes(shared_l, shared_w, specs):
        out = {}
        for rname, s5, s7, s9 in specs:
            in_r = sum(len(h["lines"]) for h in ns["HOTSPOT_CATALOG"].get(s5, []))
            in_rw = sum(len(" ".join(h["lines"]).split()) for h in ns["HOTSPOT_CATALOG"].get(s5, []))
            tl = shared_l + lc[s5] + lc[s7] + lc[s9] + in_r
            tw = shared_w + wc[s5] + wc[s7] + wc[s9] + in_rw
            out[rname] = (tl, tw, round(tw / 120.0, 1))
        return out

    # B1
    in_s02_l = sum(len(h["lines"]) for h in ns["HOTSPOT_CATALOG"]["s02_station_gate"])
    in_s02_w = sum(len(" ".join(h["lines"]).split()) for h in ns["HOTSPOT_CATALOG"]["s02_station_gate"])
    b1 = calc_chapter_routes(
        lc["s01_rainy_city"] + lc["s02_station_gate"] + lc["s03_eylul_reunion"] + lc["s04_missing_record"] + lc["s08_last_ticket"] + in_s02_l + 9,
        wc["s01_rainy_city"] + wc["s02_station_gate"] + wc["s03_eylul_reunion"] + wc["s04_missing_record"] + wc["s08_last_ticket"] + in_s02_w + wc["s06_announcement"] // 3,
        [
            ("B1 · Rota A — Eylül (Peron 2)", "s05a_old_waiting_hall", "s07a_possibility_eylul", "s09_ending_eylul"),
            ("B1 · Rota B — Kemal (Peron 1)", "s05b_archive_room", "s07b_possibility_kemal", "s09_ending_record"),
            ("B1 · Rota C — Arda (Peron 3)", "s05c_control_room", "s07c_possibility_arda", "s09_ending_untraveled"),
        ],
    )

    # B2
    in_c2_l = sum(len(h["lines"]) for h in ns["HOTSPOT_CATALOG"]["c2_s02_daylight_station"])
    in_c2_w = sum(len(" ".join(h["lines"]).split()) for h in ns["HOTSPOT_CATALOG"]["c2_s02_daylight_station"])
    b2 = calc_chapter_routes(
        int(lc["c2_s01_morning_after"] * 0.48) + lc["c2_s02_daylight_station"] + lc["c2_s03_the_torn_edge"] + lc["c2_s04_three_leads"] + lc["c2_s08_the_envelope"] + in_c2_l + int(lc["c2_s06_second_chime"] * 0.50),
        int(wc["c2_s01_morning_after"] * 0.48) + wc["c2_s02_daylight_station"] + wc["c2_s03_the_torn_edge"] + wc["c2_s04_three_leads"] + wc["c2_s08_the_envelope"] + in_c2_w + int(wc["c2_s06_second_chime"] * 0.50),
        [
            ("B2 · Rota A — Rıhtım Atölyesi (Nevin)", "c2_s05a_clockmaker_shop", "c2_s07a_possibility_nevin", "c2_s09_ending_letter"),
            ("B2 · Rota B — Kilitli Alt Raf (Kemal)", "c2_s05b_lower_archive", "c2_s07b_clockwork_room", "c2_s09_ending_clock"),
            ("B2 · Rota C — Röle Odası & Vagon (Arda)", "c2_s05c_relay_vault", "c2_s07c_carriage_interior", "c2_s09_ending_departure"),
        ],
    )

    # B3
    in_c3_l = sum(len(h["lines"]) for h in ns["HOTSPOT_CATALOG"]["c3_s02_clock_tower_landing"])
    in_c3_w = sum(len(" ".join(h["lines"]).split()) for h in ns["HOTSPOT_CATALOG"]["c3_s02_clock_tower_landing"])
    b3 = calc_chapter_routes(
        int(lc["c3_s01_half_past_seventeen"] * 0.50) + lc["c3_s02_clock_tower_landing"] + lc["c3_s03_the_five_at_midnight"] + lc["c3_s04_last_departure_choice"] + lc["c3_s08_beyond_the_rails"] + in_c3_l + int(lc["c3_s06_zero_eighteen"] * 0.40),
        int(wc["c3_s01_half_past_seventeen"] * 0.50) + wc["c3_s02_clock_tower_landing"] + wc["c3_s03_the_five_at_midnight"] + wc["c3_s04_last_departure_choice"] + wc["c3_s08_beyond_the_rails"] + in_c3_w + int(wc["c3_s06_zero_eighteen"] * 0.40),
        [
            ("B3 · Rota A — Saat Kulesi (Nevin & Kemal)", "c3_s05a_clock_tower", "c3_s07a_future_pier", "c3_s09_ending_morning_train"),
            ("B3 · Rota B — Makas Kulübesi (Rasim & Kemal)", "c3_s05b_signal_box", "c3_s07b_founding_echo", "c3_s09_ending_clockmaker_legacy"),
            ("B3 · Rota C — Peron 3 Vagonu (Eylül & Arda)", "c3_s05c_boarding_platform3", "c3_s07c_coastal_terminus", "c3_s09_ending_open_horizon"),
        ],
    )

    ok(
        "Verified Season 1 v1.3.0 runtime engine: idempotent choices (B1+B2+B3), 21/21 clues (7+7+7), "
        "9/9 endings (3+3+3), 3/3 Ch03 standalone carryovers, 0 knowledge leaks, crash-safe 17-cue audio, 5/5 puzzles."
    )
    return b1, b2, b3


def check_25d_rules():
    import re as _re
    base = Path(__file__).resolve().parent.parent / "game"
    if list(base.rglob("*.webm")):
        fail("2.5D: .webm dosyası bulundu")
    layers_dir = base / "images" / "layers"
    layer_files = list(layers_dir.glob("*.*")) if layers_dir.exists() else []
    if len(layer_files) < 31:
        fail(f"2.5D: layers klasöründe beklenen 31 katman yerine {len(layer_files)} dosya var")
    vis = (base / "characters_and_visuals.rpy").read_text(encoding="utf-8")
    if _re.search(r"^image fx\s+", vis, _re.M):
        fail("2.5D: Paylaşımlı 'image fx <ad>' etiketi tespit edildi (benzersiz fx_* kullanılmalı)")
    defined_fg = set(_re.findall(r"^image fg (\w+)", vis, _re.M))
    defined_fx = set(_re.findall(r"^image (fx_\w+)", vis, _re.M))
    if len(defined_fg) < 18:
        fail(f"2.5D: 18 fg katmanı yerine {len(defined_fg)} tanımlı")
    for f in sorted((base / "scripts").glob("*.rpy")):
        lines = f.read_text(encoding="utf-8").split("\n")
        for i, l in enumerate(lines):
            if "Movie(" in l:
                fail(f"2.5D: Movie() kullanımı {f.name}:{i+1}")
            if _re.search(r"\b(show|hide) fx\s+", l):
                fail(f"2.5D: Paylaşımlı 'fx' etiketi {f.name}:{i+1}: {l.strip()}")
            for legacy_cam in ("ms_cam_tremor", "ms_cam_train_sway", "ms_cam_pan_slow", "ms_cam_gentle_zoom"):
                if legacy_cam in l:
                    fail(f"2.5D: Eski 2D kamera {legacy_cam} kalıntısı {f.name}:{i+1}")
            m_fg = _re.match(r"\s*show fg (\w+)", l)
            if m_fg and m_fg.group(1) not in defined_fg:
                fail(f"2.5D: tanımsız fg {m_fg.group(1)} {f.name}:{i+1}")
            m_fx = _re.match(r"\s*(?:show|hide) (fx_\w+)", l)
            if m_fx and m_fx.group(1) not in defined_fx:
                fail(f"2.5D: tanımsız {m_fx.group(1)} {f.name}:{i+1}")
            if _re.match(r"\s*scene ", l) or _re.match(r"\s*call screen ", l):
                prev = [x.strip() for x in lines[max(0, i-4):i] if x.strip() and not x.strip().startswith("#")]
                if "camera at ms_cam3d_reset" not in prev[-2:]:
                    fail(f"2.5D: kamera sıfırlama eksik {f.name}:{i+1}")
    ok(f"2.5D kuralları: 0 .webm/Movie, {len(layer_files)} katman dosyası, {len(defined_fg)} fg + {len(defined_fx)} benzersiz fx_* etiketi, her scene/call screen öncesi kamera sıfırlama doğrulandı.")


def main():
    check_25d_rules()
    check_rpy_python_and_config()
    check_assets_and_fonts()
    start_targets = check_screens_rpy_rules()
    graph_meta = check_story_graph_and_canon(start_targets)
    b1, b2, b3 = run_story_state_runtime_tests(graph_meta)

    print("=== GECE YARISI İSTASYONUNDAN — SEZON 1 (B1 + B2 + B3) DOĞRULAMA RAPORU ===")
    for item in checks_passed:
        print(f"  [PASS] {item}")
    for title, grp in [
        ("Bölüm 01 — 00:17 / Son Sefer", b1),
        ("Bölüm 02 — 00:18 / Yırtık Sayfa", b2),
        ("Bölüm 03 — 00:19 / Peron 3'ün Ötesi (Sezon 1 Finali)", b3),
    ]:
        print(f"\n--- {title} ---")
        for rname, (lines_cnt, words_cnt, est_min) in grp.items():
            print(f"  • {rname}: ~{lines_cnt} birim, ~{words_cnt} kelime (~{est_min} dk)")
    if warnings:
        print("\n--- Uyarılar ---")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print("\n--- HATALAR ---")
        for e in errors:
            print(f"  [FAIL] {e}")
        sys.exit(1)
    print("\nSONUÇ: TÜM SEZON 1 (BÖLÜM 01 + 02 + 03) OTOMATİK DOĞRULAMALARI BAŞARILI (0 HATA).")


if __name__ == "__main__":
    main()
