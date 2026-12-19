# MEMEBOX-SOUND-INDIA-SFX

An organized, **AI-ready database of 244 meme sound effects (MP3)** sourced from [Myinstants (`name=meme`)](https://www.myinstants.com/en/search/?name=meme), sorted by **duration (`short` / `long`)** and **10 categories**, complete with rich metadata for games, web apps, bots, and video editing.

## Start Here

| File | Purpose |
| --- | --- |
| **[`WHERE_TO_USE.md`](WHERE_TO_USE.md)** | Researched placement playbook & complete **244-sound "what to use where" map** (games, UI, Reels/Shorts, streams, cooldowns & safety flags) |
| **[`AI_GUIDE.md`](AI_GUIDE.md)** | Instructions for AI agents & developers: event-to-SFX recipes, volume/cooldown rules, and code snippets (JS, Python/Pygame, Godot, Unity) |
| **[`DATABASE_INDEX.md`](DATABASE_INDEX.md)** | Full Markdown table of all 244 sounds grouped by category and length |
| **[`catalog.json`](catalog.json)** | Machine-readable JSON database with durations, tags, use cases, energy, language hints, and recommended volumes |
| **[`catalog.csv`](catalog.csv)** | Spreadsheet-ready CSV version of the full catalog |
| **[`scripts/`](scripts/)** | Reproducible scripts used to organize files and build the docs/index |

## Quick Stats

- **Total sounds:** `244` MP3 files
- **Total size:** `29.63 MB` (`36.8` min of audio)
- **Short (`sounds/short/`):** `111` sounds (`≤ 5.0s` — crisp SFX, hits, UI, reactions)
- **Long (`sounds/long/`):** `133` sounds (`> 5.0s` — songs, dialogues, loops, outros)

## Folder Structure

```text
MEMEBOX-SOUND-INDIA-SFX/
├── README.md                 # Overview & quick start
├── AI_GUIDE.md               # AI agent guide + game engine recipes
├── DATABASE_INDEX.md         # Full 244-sound searchable Markdown index
├── catalog.json              # Enriched JSON database
├── catalog.csv               # Enriched CSV database
├── scripts/
│   ├── organize_sounds.py    # Sorts MP3s into short/long + categories
│   ├── build_docs_and_db.py
│   └── build_where_to_use.py  # Enriches metadata & regenerates docs
└── sounds/
    ├── short/                # <= 5.0 seconds (111 sounds)
    │   ├── alarms_notifications/
    │   ├── animals_cartoon/
    │   ├── gaming/
    │   ├── impacts_transitions/
    │   ├── indian_desi/
    │   ├── international_viral/
    │   ├── laughs_crying/
    │   ├── music_phonk_remix/
    │   ├── reactions_voices/
    │   └── screams_chaos/
    └── long/                 # > 5.0 seconds (133 sounds)
        └── (same 10 categories)
```

Each filename includes its exact measured duration: `<slug>__<duration>s.mp3`.

## Breakdown by Category

| Category | Short (≤ 5s) | Long (> 5s) | Total | Description |
| --- | ---: | ---: | ---: | --- |
| [`international_viral`](DATABASE_INDEX.md#international_viral) | 12 | 27 | 39 | Non-English global viral meme clips (Japanese, Russian, Portuguese, Spanish, Turkish, etc.). |
| [`reactions_voices`](DATABASE_INDEX.md#reactions_voices) | 20 | 17 | 37 | Classic reaction catchphrases (BRUH, OMG, Emotional Damage, Get Out, Rizz, etc.). |
| [`impacts_transitions`](DATABASE_INDEX.md#impacts_transitions) | 23 | 6 | 29 | Hits, booms, explosions, slaps, farts, bone cracks, risers, and dramatic stings. |
| [`music_phonk_remix`](DATABASE_INDEX.md#music_phonk_remix) | 3 | 25 | 28 | Phonk drops, viral songs, remixes, funk, outros, and meme background loops. |
| [`alarms_notifications`](DATABASE_INDEX.md#alarms_notifications) | 17 | 9 | 26 | Alerts, sirens, bells, app/OS notification pings, ringtones, and UI clicks. |
| [`indian_desi`](DATABASE_INDEX.md#indian_desi) | 7 | 11 | 18 | Indian, Hindi, and Desi viral meme dialogues, laughs, and music clips. |
| [`animals_cartoon`](DATABASE_INDEX.md#animals_cartoon) | 9 | 9 | 18 | Cat/dog/duck sounds, cartoon footsteps, SpongeBob/Peppa Pig, and goofy SFX. |
| [`laughs_crying`](DATABASE_INDEX.md#laughs_crying) | 5 | 13 | 18 | Laughter, giggles, crying, snoring, and sad violin/emotional meme tracks. |
| [`screams_chaos`](DATABASE_INDEX.md#screams_chaos) | 7 | 10 | 17 | Loud screams, bass-boosted chaos, earrape stingers, and high-energy panic clips. |
| [`gaming`](DATABASE_INDEX.md#gaming) | 8 | 6 | 14 | Video game sound effects, death sounds, ambushes, and iconic game themes. |
| **Total** | **111** | **133** | **244** | |

## Quick Use in Any AI Tool or Game

Paste this prompt into your AI coding assistant:

```text
Use the SFX library in MEMEBOX-SOUND-INDIA-SFX.
Read AI_GUIDE.md and catalog.json first.
Use sounds/short/ (<= 5s) for gameplay/UI SFX and sounds/long/ (> 5s) for cutscenes/outros.
Apply recommended_volume from catalog.json and add cooldowns.
```

## Regenerating Docs & Index

```bash
python3 scripts/build_docs_and_db.py
```

## Attribution

Sounds collected from [Myinstants (`name=meme`)](https://www.myinstants.com/en/search/?name=meme). All rights belong to their respective original creators; check licensing before commercial use.
