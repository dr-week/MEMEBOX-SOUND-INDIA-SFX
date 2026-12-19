#!/usr/bin/env python3
"""Enrich catalog.json/catalog.csv with AI-ready metadata and generate README.md,
DATABASE_INDEX.md, and AI_GUIDE.md using verified repository file paths.
"""

import csv
import json
import os
import re
from collections import Counter, defaultdict

BASE_DIR = "/home/antigravity/dr-week/MEMEBOX-SOUND-INDIA-SFX"
CATALOG_JSON = os.path.join(BASE_DIR, "catalog.json")
CATALOG_CSV = os.path.join(BASE_DIR, "catalog.csv")
README_MD = os.path.join(BASE_DIR, "README.md")
DB_INDEX_MD = os.path.join(BASE_DIR, "DATABASE_INDEX.md")
AI_GUIDE_MD = os.path.join(BASE_DIR, "AI_GUIDE.md")

CATEGORY_DESCRIPTIONS = {
    "indian_desi": "Indian, Hindi, and Desi viral meme dialogues, laughs, and music clips.",
    "alarms_notifications": "Alerts, sirens, bells, app/OS notification pings, ringtones, and UI clicks.",
    "gaming": "Video game sound effects, death sounds, ambushes, and iconic game themes.",
    "impacts_transitions": "Hits, booms, explosions, slaps, farts, bone cracks, risers, and dramatic stings.",
    "screams_chaos": "Loud screams, bass-boosted chaos, earrape stingers, and high-energy panic clips.",
    "laughs_crying": "Laughter, giggles, crying, snoring, and sad violin/emotional meme tracks.",
    "animals_cartoon": "Cat/dog/duck sounds, cartoon footsteps, SpongeBob/Peppa Pig, and goofy SFX.",
    "music_phonk_remix": "Phonk drops, viral songs, remixes, funk, outros, and meme background loops.",
    "reactions_voices": "Classic reaction catchphrases (BRUH, OMG, Emotional Damage, Get Out, Rizz, etc.).",
    "international_viral": "Non-English global viral meme clips (Japanese, Russian, Portuguese, Spanish, Turkish, etc.).",
}

CATEGORY_DEFAULT_USE_CASES = {
    "indian_desi": ["comedy_moment", "roast", "desi_reaction", "stream_redeem"],
    "alarms_notifications": ["notification", "alert", "ui_click", "timer_end"],
    "gaming": ["game_event", "death", "spawn", "retro_gag"],
    "impacts_transitions": ["hit", "impact", "scene_transition", "plot_twist"],
    "screams_chaos": ["jumpscare", "rage_quit", "chaos", "fail_loud"],
    "laughs_crying": ["mocking_fail", "sad_ending", "comedy_laugh", "sleep_idle"],
    "animals_cartoon": ["goofy_action", "footsteps", "pet_sfx", "silly_fail"],
    "music_phonk_remix": ["background_loop", "edit_montage", "victory_outro", "boss_intro"],
    "reactions_voices": ["player_reaction", "dialog_gag", "miss", "surprise"],
    "international_viral": ["wildcard_meme", "stream_redeem", "international_gag"],
}


def detect_language(entry):
    title = entry["title"]
    cat = entry["category"]
    if cat == "indian_desi":
        return "hi/indian"
    if re.search(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]", title):
        return "ja/zh"
    if re.search(r"[\u0400-\u04ff]", title):
        return "ru/uk"
    tl = (title + " " + entry["slug"]).lower()
    if any(k in tl for k in ["french", "pleurerr", "branlette", "herisson", "hérisson"]):
        return "fr"
    if any(k in tl for k in ["cafecito", "nepecito", "lula", "bom dia", "olha quantos", "lutador", "parabens", "arrogante", "estourado", "fortin", "probleminha", "dificil", "senor", "señor", "ronquidos", "quiere", "pack de audios", "matadora", "risadinha"]):
        return "pt/es"
    if any(k in tl for k in ["duktur", "sktirin", "tezgah"]):
        return "tr"
    if any(k in tl for k in ["du bist", "gutenmorgen"]):
        return "de"
    if any(k in tl for k in ["apantat", "iwak tempe", "syok", "eskrim"]):
        return "id/ms"
    if any(k in tl for k in ["piemelneus"]):
        return "nl"
    if cat in ("alarms_notifications", "impacts_transitions"):
        return "sfx"
    return "en"


def detect_energy_and_volume(entry):
    tl = (entry["title"] + " " + entry["slug"]).lower()
    cat = entry["category"]
    if any(k in tl for k in ["boosted", "estourado", "loud asf", "earrape", "flashbang", "loud m0an", "fahhhh loud", "scream"]):
        return "extreme", 0.45
    if cat in ("screams_chaos", "impacts_transitions") or any(k in tl for k in ["phonk", "siren", "alarm", "explosion", "gun", "attack", "faaa", "fahhh", "auugh", "danger", "metal pipe"]):
        return "high", 0.65
    if cat in ("laughs_crying",) and any(k in tl for k in ["sad", "burning memory", "snore", "sleep", "awkward", "crickets"]):
        return "low", 0.85
    if any(k in tl for k in ["ambience", "sad", "piano", "click", "notification", "nofication", "ding", "whisper", "hush", "mouse"]):
        return "low", 0.85
    return "medium", 0.8


def extract_tags(entry):
    tl = (entry["title"] + " " + entry["slug"]).lower()
    tags = {entry["length_bucket"], entry["category"]}
    keyword_map = {
        "boom": ["vine boom", "boom", "thud"],
        "explosion": ["explosion"],
        "punch": ["punch"],
        "slap": ["slap"],
        "fart": ["fart"],
        "gunshot": ["gunshot", "gun shot"],
        "bonk": ["bonk"],
        "scream": ["scream", "auugh", "faaah", "fahhh"],
        "laugh": ["laugh", "haha", "risadinha", "hehehe"],
        "sad": ["sad", "crying", "burning memory", "emotional"],
        "alert": ["alert", "alarm", "siren", "danger"],
        "notification": ["notification", "nofication", "message", "ding", "whatsapp", "discord", "snapchat", "iphone"],
        "bell": ["bell"],
        "click": ["click", "keyboard"],
        "phone": ["nokia", "hello moto", "samsung", "iphone", "ringtone"],
        "death": ["death", "die", "oof"],
        "cat": ["cat", "meow", "oiia"],
        "dog": ["dog", "bark"],
        "duck": ["duck"],
        "spongebob": ["sponge", "squidward", "krab", "patrick"],
        "phonk": ["phonk"],
        "remix": ["remix", "remiks", "funk"],
        "bass_boosted": ["boosted", "estourado", "loud"],
        "suspense": ["dun dun", "suspense", "riser", "illuminati", "shocked"],
        "awkward": ["awkward", "crickets"],
        "run": ["run vine", "run meme", "bongo run"],
        "anime": ["anime", "jojo", "wow"],
        "cartoon": ["cartoon", "peppa", "sponge", "squidward"],
        "music": ["song", "music", "theme", "outro", "piano", "saxophone"],
        "rizz": ["rizz", "blush"],
        "bruh": ["bruh"],
        "what": ["what", "huh"],
        "horror": ["horror", "fnaf", "lobotomy"],
        "metal_pipe": ["metal pipe"],
        "glass": ["glass"],
        "bone_crack": ["bone crack"],
    }
    for tag, kws in keyword_map.items():
        if any(kw in tl for kw in kws):
            tags.add(tag)
    if entry["duration_sec"] <= 1.5:
        tags.add("ultra_short")
    elif entry["duration_sec"] >= 20.0:
        tags.add("extended")
    return sorted(tags)


def infer_use_cases(entry, tags):
    cases = list(CATEGORY_DEFAULT_USE_CASES.get(entry["category"], ["general_meme"]))
    tag_to_case = {
        "explosion": "explosion",
        "punch": "melee_hit",
        "slap": "melee_hit",
        "boom": "dramatic_zoom",
        "death": "player_death",
        "notification": "ui_notification",
        "click": "ui_click",
        "alert": "enemy_alert",
        "bell": "checkpoint_or_fail",
        "sad": "game_over_sad",
        "laugh": "taunt_or_fail",
        "suspense": "boss_reveal",
        "awkward": "awkward_silence",
        "run": "chase_sequence",
        "scream": "jumpscare",
        "bonk": "bonk_hit",
        "metal_pipe": "comedy_drop",
        "glass": "break_object",
        "bass_boosted": "earrape_gag",
        "phonk": "montage_edit",
    }
    for t, c in tag_to_case.items():
        if t in tags and c not in cases:
            cases.append(c)
    return cases[:6]


def pick_path(sounds, **criteria):
    """Find the best matching sound path from catalog by exact id, slug substr, or title substr."""
    for s in sounds:
        if "id" in criteria and str(s["id"]) == str(criteria["id"]):
            return s["file_path"], s["title"], s["duration_sec"], s["recommended_volume"]
    for s in sounds:
        if "slug" in criteria and criteria["slug"] in s["slug"].lower():
            return s["file_path"], s["title"], s["duration_sec"], s["recommended_volume"]
    for s in sounds:
        if "title" in criteria and criteria["title"].lower() in s["title"].lower():
            return s["file_path"], s["title"], s["duration_sec"], s["recommended_volume"]
    return None


def main():
    raw = json.load(open(CATALOG_JSON, encoding="utf-8"))
    sounds = raw["sounds"]

    # Verify every file exists
    missing = [s["file_path"] for s in sounds if not os.path.exists(os.path.join(BASE_DIR, s["file_path"]))]
    if missing:
        raise FileNotFoundError(f"Missing MP3 files: {missing[:5]}")

    by_len = Counter()
    by_cat = Counter()
    by_len_cat = defaultdict(Counter)
    by_energy = Counter()
    by_lang = Counter()

    enriched = []
    for s in sounds:
        entry = dict(s)
        lang = detect_language(entry)
        energy, rec_vol = detect_energy_and_volume(entry)
        tags = extract_tags(entry)
        use_cases = infer_use_cases(entry, tags)
        entry["language_hint"] = lang
        entry["energy"] = energy
        entry["recommended_volume"] = rec_vol
        entry["tags"] = tags
        entry["use_cases"] = use_cases
        enriched.append(entry)

        by_len[entry["length_bucket"]] += 1
        by_cat[entry["category"]] += 1
        by_len_cat[entry["category"]][entry["length_bucket"]] += 1
        by_energy[energy] += 1
        by_lang[lang] += 1

    total_bytes = sum(s["file_size_bytes"] for s in enriched)
    total_mb = total_bytes / (1024 * 1024)
    total_dur_sec = sum(s["duration_sec"] for s in enriched)

    # 1. Save enriched catalog.json
    new_catalog = {
        "name": "MEMEBOX-SOUND-INDIA-SFX",
        "version": "1.0.0",
        "source_url": "https://www.myinstants.com/en/search/?name=meme",
        "short_threshold_sec": raw.get("short_threshold_sec", 5.0),
        "total_sounds": len(enriched),
        "total_size_mb": round(total_mb, 2),
        "total_duration_min": round(total_dur_sec / 60.0, 2),
        "counts_by_length": dict(by_len),
        "counts_by_category": dict(by_cat.most_common()),
        "counts_by_energy": dict(by_energy.most_common()),
        "counts_by_language": dict(by_lang.most_common()),
        "categories": CATEGORY_DESCRIPTIONS,
        "sounds": enriched,
    }
    with open(CATALOG_JSON, "w", encoding="utf-8") as f:
        json.dump(new_catalog, f, indent=2, ensure_ascii=False)

    # 2. Save enriched catalog.csv
    csv_fields = [
        "rank", "id", "title", "duration_sec", "length_bucket", "category",
        "energy", "recommended_volume", "language_hint", "tags", "use_cases",
        "file_path", "file_size_bytes", "bitrate_kbps", "sample_rate_hz",
        "source_page_url", "source_mp3_url", "search_page",
    ]
    with open(CATALOG_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in enriched:
            out = {k: row.get(k) for k in csv_fields}
            out["tags"] = "|".join(row["tags"])
            out["use_cases"] = "|".join(row["use_cases"])
            writer.writerow(out)

    # 3. Generate DATABASE_INDEX.md
    idx_lines = [
        "# DATABASE_INDEX.md — Complete Sound Library Index",
        "",
        "Complete searchable Markdown database of all **244 meme SFX MP3s** in this repository.",
        "For programmatic integration, prefer [`catalog.json`](catalog.json) or [`catalog.csv`](catalog.csv).",
        "For AI agent usage rules, event-to-SFX mappings, and game engine code snippets, read [`AI_GUIDE.md`](AI_GUIDE.md).",
        "",
        "## Snapshot",
        "",
        f"- **Total sounds:** `{len(enriched)}` MP3 files (`{total_mb:.2f} MB`, `{total_dur_sec/60:.1f}` minutes total audio)",
        f"- **Short (`sounds/short/`, ≤ 5.0s):** `{by_len['short']}` files",
        f"- **Long (`sounds/long/`, > 5.0s):** `{by_len['long']}` files",
        f"- **Energy distribution:** " + ", ".join(f"`{k}`: {v}" for k, v in by_energy.most_common()),
        f"- **Language distribution:** " + ", ".join(f"`{k}`: {v}" for k, v in by_lang.most_common()),
        "",
        "## Table of Contents",
        "",
        "| Category | Short (≤ 5s) | Long (> 5s) | Total | Description |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for cat, total in by_cat.most_common():
        idx_lines.append(
            f"| [`{cat}`](#{cat}) | {by_len_cat[cat]['short']} | {by_len_cat[cat]['long']} | {total} | {CATEGORY_DESCRIPTIONS[cat]} |"
        )
    idx_lines.append("")

    for cat, total in by_cat.most_common():
        idx_lines.append(f"## {cat}")
        idx_lines.append("")
        idx_lines.append(f"{CATEGORY_DESCRIPTIONS[cat]}")
        idx_lines.append("")
        for bucket, label in [("short", "Short (≤ 5.0s)"), ("long", "Long (> 5.0s)")]:
            items = [s for s in enriched if s["category"] == cat and s["length_bucket"] == bucket]
            if not items:
                continue
            items.sort(key=lambda x: x["duration_sec"])
            idx_lines.append(f"### `{cat}` — {label} ({len(items)})")
            idx_lines.append("")
            idx_lines.append("| ID | Title | Duration | Energy | Vol | Lang | Path |")
            idx_lines.append("| --- | --- | ---: | --- | ---: | --- | --- |")
            for s in items:
                safe_title = s["title"].replace("|", "\\|").replace("\n", " ")
                idx_lines.append(
                    f"| `{s['id']}` | {safe_title} | {s['duration_sec']:.2f}s | `{s['energy']}` | {s['recommended_volume']:.2f} | `{s['language_hint']}` | [`{s['file_path']}`]({s['file_path']}) |"
                )
            idx_lines.append("")

    with open(DB_INDEX_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(idx_lines))

    # 4. Generate AI_GUIDE.md with verified real paths
    recipes = [
        ("UI Button Click", "ui_click", dict(slug="mouse-click")),
        ("Notification / Chat Ping", "notification", dict(slug="discord-nofications")),
        ("iPhone Text / Message Ding", "notification", dict(slug="iphone-text-ding")),
        ("Windows / App Error", "error", dict(slug="windows-error-sound")),
        ("Melee Hit / Punch", "hit", dict(slug="punch-effect")),
        ("Slap / Roast Hit", "hit", dict(slug="slap-sound-effect-funny-memes")),
        ("Bonk (Goofy Hit)", "hit", dict(slug="bonk-meme")),
        ("Dramatic Zoom / Plot Twist", "impact", dict(slug="vine-boom-meme")),
        ("Metal Pipe Comedy Drop", "impact", dict(slug="metal-pipe-fall-meme")),
        ("Explosion / Bomb", "explosion", dict(slug="capcut-explosion-sound")),
        ("Minecraft Explosion", "explosion", dict(slug="minecraft-explosion")),
        ("Glass Break", "impact", dict(slug="glass-breaking")),
        ("Gunshot", "combat", dict(slug="gunshot-meme")),
        ("Enemy Alert / Spotted", "alert", dict(slug="metal-gear-solid-alert")),
        ("Player Death (Roblox Oof)", "death", dict(slug="og-roblox-death")),
        ("Player Death (Fortnite)", "death", dict(slug="death-sound-fortnite")),
        ("Player Death (LEGO)", "death", dict(slug="lego-die")),
        ("Round Start / Role Reveal", "spawn", dict(slug="among-us-role-reveal")),
        ("Mission Start (Fire in the Hole)", "action", dict(slug="fire-in-the-hole")),
        ("Emotional Fail / Damage", "fail", dict(slug="emotional-damage-meme")),
        ("BRUH / Dumb Move", "fail", dict(slug="bruh-sound-effect")),
        ("Confused / What?", "reaction", dict(slug="huh-cat-meme")),
        ("Awkward Silence", "reaction", dict(slug="awkward-silence-crickets")),
        ("Sad Game Over (Violin)", "sad_end", dict(slug="meme-violin-sad-violin")),
        ("Sad Game Over (Hamster, Long)", "sad_end", dict(slug="sad-hamster-violin")),
        ("Suspense / Twist (Dun Dun Dun)", "suspense", dict(slug="dun-dun-dunnnnnnnn")),
        ("Danger Alarm / Boss Siren", "alarm", dict(slug="danger-siren-alarm")),
        ("Victory / Outro Song (Long)", "victory", dict(slug="outro-song")),
        ("Chase / Run Sequence (Long)", "chase", dict(slug="run-vine")),
        ("Indian Desi Reaction (Aayein)", "indian_desi", dict(slug="aayein-meme")),
        ("Indian Desi Shock (Are Baap Re)", "indian_desi", dict(slug="are-baap-re-yaad-aya")),
        ("Indian Desi (Koun Hai Re)", "indian_desi", dict(slug="koun-hai-re")),
        ("Indian Desi (Iss Sajjan Ko)", "indian_desi", dict(slug="iss-sajjan-ko")),
        ("Indian Desi Laugh", "indian_desi", dict(slug="indian-guy-meme-laugh")),
        ("Indian Desi Music (Tunak Tunak)", "indian_desi", dict(slug="tunak-tunak-tun")),
        ("Goofy Walk (Squidward)", "movement", dict(slug="squidward-walk-effect")),
        ("Rizz / Blush / Charm", "social", dict(slug="blush-rizz-sound-effect")),
        ("Get Out / Ban / Kick", "action", dict(slug="get-out-meme")),
        ("Screaming Panic (FAAAH)", "scream", dict(slug="faaah-63455")),
    ]

    recipe_rows = []
    for label, event_key, crit in recipes:
        match = pick_path(enriched, **crit)
        if not match:
            continue
        path, title, dur, vol = match
        recipe_rows.append(f"| {label} | `{event_key}` | {dur:.2f}s | {vol:.2f} | `{path}` |")

    ai_lines = [
        "# AI_GUIDE.md — Instructions for AI Agents & Game Integrations",
        "",
        "Use this guide when an AI coding agent or developer wants to integrate sounds from **MEMEBOX-SOUND-INDIA-SFX** into a game, web app, video editor, Discord bot, or soundboard.",
        "",
        "## 1. Quick Mental Model",
        "",
        "- **Total assets:** `244` verified MP3 files (`sounds/short/` + `sounds/long/`).",
        "- **Primary machine-readable index:** [`catalog.json`](catalog.json) — always read this first instead of scanning the filesystem blindly.",
        "- **Spreadsheet / tabular index:** [`catalog.csv`](catalog.csv).",
        "- **Human / LLM browsing index:** [`DATABASE_INDEX.md`](DATABASE_INDEX.md).",
        "- **Duration split:**",
        "  - `sounds/short/<category>/` — `111` sounds (`≤ 5.0s`). **Use these for real-time gameplay SFX, UI, hits, jumps, deaths, alerts, and reactions.**",
        "  - `sounds/long/<category>/` — `133` sounds (`> 5.0s`). **Use these for cutscenes, victory/outro screens, boss intros, chase loops, or stream redeems.**",
        "- **Filename pattern:** `<slug>__<duration>s.mp3` (e.g., `vine-boom-meme__1.31s.mp3`).",
        "",
        "## 2. `catalog.json` Schema",
        "",
        "Each item inside `catalog.sounds[]` has:",
        "",
        "```json",
        "{",
        '  "rank": 29,',
        '  "id": "7639",',
        '  "title": "Vine Boom (meme)",',
        '  "slug": "vine-boom-meme-7639",',
        '  "duration_sec": 1.31,',
        '  "length_bucket": "short",',
        '  "category": "impacts_transitions",',
        '  "energy": "high",',
        '  "recommended_volume": 0.65,',
        '  "language_hint": "sfx",',
        '  "tags": ["boom", "impacts_transitions", "short", "ultra_short"],',
        '  "use_cases": ["hit", "impact", "scene_transition", "plot_twist", "dramatic_zoom"],',
        '  "file_path": "sounds/short/impacts_transitions/vine-boom-meme-7639__1.31s.mp3",',
        '  "file_size_bytes": 21107,',
        '  "bitrate_kbps": 128,',
        '  "sample_rate_hz": 44100,',
        '  "source_page_url": "https://www.myinstants.com/en/instant/vine-boom-meme-7639/",',
        '  "source_mp3_url": "https://www.myinstants.com/media/sounds/vine-boom-sound-effect_longer_verison.mp3",',
        '  "search_page": 1',
        "}",
        "```",
        "",
        "## 3. Verified Game & App Event → SFX Recipes",
        "",
        "Every path below is verified to exist in this repository.",
        "",
        "| Event / Use Case | Key | Duration | Rec. Vol | Verified File Path |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    ai_lines.extend(recipe_rows)
    ai_lines.extend([
        "",
        "## 4. Rules for AI Agents (Best Practices)",
        "",
        "1. **Match duration to event speed:** Never trigger a `> 5s` clip from `sounds/long/` on rapid actions like footsteps, clicks, or attacks. Pick `sounds/short/` (`≤ 5.0s`, ideally `≤ 2.0s` for UI/hits).",
        "2. **Apply `recommended_volume`:** Some meme clips are intentionally bass-boosted/loud (`energy: \"extreme\"`). Multiply your master SFX volume by `entry.recommended_volume` (typically `0.45` for loud clips, `0.65` for high-energy, `0.80–0.85` for normal/low).",
        "3. **Add cooldowns / throttling:** Enforce a minimum cooldown (e.g., `150–400ms` for hits, `2000ms` for voice reactions) so overlapping triggers don't clip or become annoying.",
        "4. **Filter safely for audience & locale:**",
        "   - Use `language_hint === \"sfx\"` or `\"en\"` for universal English/non-verbal games.",
        "   - Use `category === \"indian_desi\"` (or `language_hint === \"hi/indian\"`) for Indian/Desi themed games, roasts, or streams.",
        "   - Avoid randomly playing `energy === \"extreme\"` or explicit titles without user opt-in.",
        "5. **Avoid repetitive loops:** When a category has multiple options, randomly pick from the top 3–5 matching entries and avoid repeating the exact last-played `id`.",
        "6. **Use `catalog.json` programmatically:** Don't hardcode guessed paths; look up `file_path` from `catalog.json` by `category`, `length_bucket`, `tags`, or `use_cases`.",
        "7. **Raw GitHub URL pattern (if streaming remotely instead of bundling):**",
        "   `https://raw.githubusercontent.com/dr-week/MEMEBOX-SOUND-INDIA-SFX/main/<file_path>`",
        "",
        "## 5. Ready-to-Use Code Snippets",
        "",
        "### JavaScript / Web (HTML5 Audio)",
        "```js",
        "class MemeSfxPlayer {",
        "  constructor(catalogUrl = './catalog.json', baseUrl = './') {",
        "    this.catalogUrl = catalogUrl;",
        "    this.baseUrl = baseUrl;",
        "    this.sounds = [];",
        "    this.lastPlayed = new Map();",
        "  }",
        "",
        "  async init() {",
        "    const res = await fetch(this.catalogUrl);",
        "    const data = await res.json();",
        "    this.sounds = data.sounds;",
        "  }",
        "",
        "  playRandom({ category, lengthBucket = 'short', tag, maxDuration, volume = 1.0, cooldownMs = 300 } = {}) {",
        "    const pool = this.sounds.filter((s) =>",
        "      (!category || s.category === category) &&",
        "      (!lengthBucket || s.length_bucket === lengthBucket) &&",
        "      (!tag || s.tags.includes(tag)) &&",
        "      (!maxDuration || s.duration_sec <= maxDuration)",
        "    );",
        "    if (!pool.length) return null;",
        "    const key = `${category}|${lengthBucket}|${tag}`;",
        "    const now = Date.now();",
        "    if (now - (this.lastPlayed.get(key) || 0) < cooldownMs) return null;",
        "    this.lastPlayed.set(key, now);",
        "    const pick = pool[Math.floor(Math.random() * pool.length)];",
        "    const audio = new Audio(this.baseUrl + pick.file_path);",
        "    audio.volume = Math.min(1, Math.max(0, volume * pick.recommended_volume));",
        "    audio.play();",
        "    return pick;",
        "  }",
        "}",
        "```",
        "",
        "### Python (Pygame)",
        "```python",
        "import json, random, pygame",
        "",
        "pygame.mixer.init()",
        "CATALOG = json.load(open('catalog.json', encoding='utf-8'))['sounds']",
        "",
        "def play_meme_sfx(category=None, length_bucket='short', tag=None, master_vol=0.8):",
        "    pool = [",
        "        s for s in CATALOG",
        "        if (not category or s['category'] == category)",
        "        and (not length_bucket or s['length_bucket'] == length_bucket)",
        "        and (not tag or tag in s['tags'])",
        "    ]",
        "    if not pool:",
        "        return None",
        "    pick = random.choice(pool)",
        "    snd = pygame.mixer.Sound(pick['file_path'])",
        "    snd.set_volume(master_vol * pick['recommended_volume'])",
        "    snd.play()",
        "    return pick",
        "",
        "# Example:",
        "# play_meme_sfx(category='impacts_transitions', tag='boom')",
        "# play_meme_sfx(category='indian_desi', length_bucket='short')",
        "```",
        "",
        "### Godot 4 (GDScript)",
        "```gdscript",
        "extends Node",
        "",
        "var catalog: Array = []",
        "@onready var player: AudioStreamPlayer = $AudioStreamPlayer",
        "",
        "func _ready() -> void:",
        "\tvar text := FileAccess.get_file_as_string('res://MEMEBOX-SOUND-INDIA-SFX/catalog.json')",
        "\tvar data: Dictionary = JSON.parse_string(text)",
        "\tcatalog = data['sounds']",
        "",
        "func play_category(cat: String, length_bucket: String = 'short') -> void:",
        "\tvar pool := catalog.filter(func(s): return s['category'] == cat and s['length_bucket'] == length_bucket)",
        "\tif pool.is_empty():",
        "\t\treturn",
        "\tvar pick: Dictionary = pool.pick_random()",
        "\tvar stream := load('res://MEMEBOX-SOUND-INDIA-SFX/' + pick['file_path'])",
        "\tplayer.stream = stream",
        "\tplayer.volume_db = linear_to_db(float(pick['recommended_volume']))",
        "\tplayer.play()",
        "```",
        "",
        "### Unity (C#)",
        "```csharp",
        "// Load catalog.json via Newtonsoft.Json or JsonUtility, then load the MP3",
        "// from Resources/ or StreamingAssets/ using UnityWebRequestMultimedia.GetAudioClip.",
        "// Multiply your AudioSource.volume by entry.recommended_volume.",
        "```",
        "",
        "## 6. Prompt Snippet You Can Paste to Any AI",
        "",
        "```text",
        "Use the sound library in MEMEBOX-SOUND-INDIA-SFX.",
        "Read AI_GUIDE.md and catalog.json first.",
        "Choose sounds from sounds/short/ (<= 5s) for rapid SFX/UI/hits and sounds/long/ (> 5s) for cutscenes/outros.",
        "Respect each sound's recommended_volume, add cooldowns to prevent spam, and verify every file_path exists in catalog.json.",
        "```",
        "",
        "## 7. Attribution & Usage Note",
        "",
        "All audio clips originate from user-submitted buttons on [Myinstants](https://www.myinstants.com/en/search/?name=meme). Verify copyright/licensing suitability before shipping specific clips in commercial games or public apps.",
        "",
    ])

    with open(AI_GUIDE_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(ai_lines))

    # 5. Upgrade README.md
    readme_lines = [
        "# MEMEBOX-SOUND-INDIA-SFX",
        "",
        "An organized, **AI-ready database of 244 meme sound effects (MP3)** sourced from [Myinstants (`name=meme`)](https://www.myinstants.com/en/search/?name=meme), sorted by **duration (`short` / `long`)** and **10 categories**, complete with rich metadata for games, web apps, bots, and video editing.",
        "",
        "## Start Here",
        "",
        "| File | Purpose |",
        "| --- | --- |",
        "| **[`AI_GUIDE.md`](AI_GUIDE.md)** | Instructions for AI agents & developers: event-to-SFX recipes, volume/cooldown rules, and code snippets (JS, Python/Pygame, Godot, Unity) |",
        "| **[`DATABASE_INDEX.md`](DATABASE_INDEX.md)** | Full Markdown table of all 244 sounds grouped by category and length |",
        "| **[`catalog.json`](catalog.json)** | Machine-readable JSON database with durations, tags, use cases, energy, language hints, and recommended volumes |",
        "| **[`catalog.csv`](catalog.csv)** | Spreadsheet-ready CSV version of the full catalog |",
        "| **[`scripts/`](scripts/)** | Reproducible scripts used to organize files and build the docs/index |",
        "",
        "## Quick Stats",
        "",
        f"- **Total sounds:** `{len(enriched)}` MP3 files",
        f"- **Total size:** `{total_mb:.2f} MB` (`{total_dur_sec/60:.1f}` min of audio)",
        f"- **Short (`sounds/short/`):** `{by_len['short']}` sounds (`≤ 5.0s` — crisp SFX, hits, UI, reactions)",
        f"- **Long (`sounds/long/`):** `{by_len['long']}` sounds (`> 5.0s` — songs, dialogues, loops, outros)",
        "",
        "## Folder Structure",
        "",
        "```text",
        "MEMEBOX-SOUND-INDIA-SFX/",
        "├── README.md                 # Overview & quick start",
        "├── AI_GUIDE.md               # AI agent guide + game engine recipes",
        "├── DATABASE_INDEX.md         # Full 244-sound searchable Markdown index",
        "├── catalog.json              # Enriched JSON database",
        "├── catalog.csv               # Enriched CSV database",
        "├── scripts/",
        "│   ├── organize_sounds.py    # Sorts MP3s into short/long + categories",
        "│   └── build_docs_and_db.py  # Enriches metadata & regenerates docs",
        "└── sounds/",
        "    ├── short/                # <= 5.0 seconds (111 sounds)",
        "    │   ├── alarms_notifications/",
        "    │   ├── animals_cartoon/",
        "    │   ├── gaming/",
        "    │   ├── impacts_transitions/",
        "    │   ├── indian_desi/",
        "    │   ├── international_viral/",
        "    │   ├── laughs_crying/",
        "    │   ├── music_phonk_remix/",
        "    │   ├── reactions_voices/",
        "    │   └── screams_chaos/",
        "    └── long/                 # > 5.0 seconds (133 sounds)",
        "        └── (same 10 categories)",
        "```",
        "",
        "Each filename includes its exact measured duration: `<slug>__<duration>s.mp3`.",
        "",
        "## Breakdown by Category",
        "",
        "| Category | Short (≤ 5s) | Long (> 5s) | Total | Description |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for cat, total in by_cat.most_common():
        readme_lines.append(
            f"| [`{cat}`](DATABASE_INDEX.md#{cat}) | {by_len_cat[cat]['short']} | {by_len_cat[cat]['long']} | {total} | {CATEGORY_DESCRIPTIONS[cat]} |"
        )
    readme_lines.append(f"| **Total** | **{by_len['short']}** | **{by_len['long']}** | **{len(enriched)}** | |")
    readme_lines.extend([
        "",
        "## Quick Use in Any AI Tool or Game",
        "",
        "Paste this prompt into your AI coding assistant:",
        "",
        "```text",
        "Use the SFX library in MEMEBOX-SOUND-INDIA-SFX.",
        "Read AI_GUIDE.md and catalog.json first.",
        "Use sounds/short/ (<= 5s) for gameplay/UI SFX and sounds/long/ (> 5s) for cutscenes/outros.",
        "Apply recommended_volume from catalog.json and add cooldowns.",
        "```",
        "",
        "## Regenerating Docs & Index",
        "",
        "```bash",
        "python3 scripts/build_docs_and_db.py",
        "```",
        "",
        "## Attribution",
        "",
        "Sounds collected from [Myinstants (`name=meme`)](https://www.myinstants.com/en/search/?name=meme). All rights belong to their respective original creators; check licensing before commercial use.",
        "",
    ])

    with open(README_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines))

    print(f"Generated README.md, DATABASE_INDEX.md, AI_GUIDE.md, enriched catalog.json & catalog.csv")
    print(f"Verified {len(enriched)} sounds, {len(recipe_rows)} AI recipe paths, 0 missing files.")


if __name__ == "__main__":
    main()
