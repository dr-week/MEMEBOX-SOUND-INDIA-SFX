# AI_GUIDE.md — Instructions for AI Agents & Game Integrations

Use this guide when an AI coding agent or developer wants to integrate sounds from **MEMEBOX-SOUND-INDIA-SFX** into a game, web app, video editor, Discord bot, or soundboard.

## 1. Quick Mental Model

- **Total assets:** `244` verified MP3 files (`sounds/short/` + `sounds/long/`).
- **Primary machine-readable index:** [`catalog.json`](catalog.json) — always read this first instead of scanning the filesystem blindly.
- **Spreadsheet / tabular index:** [`catalog.csv`](catalog.csv).
- **Human / LLM browsing index:** [`DATABASE_INDEX.md`](DATABASE_INDEX.md).
- **Researched placement guide (what to use where):** [`WHERE_TO_USE.md`](WHERE_TO_USE.md) — covers game genres, Reels/Shorts Sound Stack, cooldowns, loudness, and all 244 sound mappings.
- **Duration split:**
  - `sounds/short/<category>/` — `111` sounds (`≤ 5.0s`). **Use these for real-time gameplay SFX, UI, hits, jumps, deaths, alerts, and reactions.**
  - `sounds/long/<category>/` — `133` sounds (`> 5.0s`). **Use these for cutscenes, victory/outro screens, boss intros, chase loops, or stream redeems.**
- **Filename pattern:** `<slug>__<duration>s.mp3` (e.g., `vine-boom-meme__1.31s.mp3`).

## 2. `catalog.json` Schema

Each item inside `catalog.sounds[]` has:

```json
{
  "rank": 29,
  "id": "7639",
  "title": "Vine Boom (meme)",
  "slug": "vine-boom-meme-7639",
  "duration_sec": 1.31,
  "length_bucket": "short",
  "category": "impacts_transitions",
  "energy": "high",
  "recommended_volume": 0.65,
  "language_hint": "sfx",
  "tags": ["boom", "impacts_transitions", "short", "ultra_short"],
  "use_cases": ["hit", "impact", "scene_transition", "plot_twist", "dramatic_zoom"],
  "file_path": "sounds/short/impacts_transitions/vine-boom-meme-7639__1.31s.mp3",
  "file_size_bytes": 21107,
  "bitrate_kbps": 128,
  "sample_rate_hz": 44100,
  "source_page_url": "https://www.myinstants.com/en/instant/vine-boom-meme-7639/",
  "source_mp3_url": "https://www.myinstants.com/media/sounds/vine-boom-sound-effect_longer_verison.mp3",
  "search_page": 1
}
```

## 3. Verified Game & App Event → SFX Recipes

Every path below is verified to exist in this repository.

| Event / Use Case | Key | Duration | Rec. Vol | Verified File Path |
| --- | --- | ---: | ---: | --- |
| UI Button Click | `ui_click` | 0.55s | 0.85 | `sounds/short/alarms_notifications/mouse-click-meme-sound-effect-55192__0.55s.mp3` |
| Notification / Chat Ping | `notification` | 0.50s | 0.85 | `sounds/short/alarms_notifications/discord-nofications-95780__0.50s.mp3` |
| iPhone Text / Message Ding | `notification` | 4.41s | 0.85 | `sounds/short/alarms_notifications/iphone-text-ding-58724__4.41s.mp3` |
| Windows / App Error | `error` | 1.02s | 0.80 | `sounds/short/alarms_notifications/windows-error-sound-33529__1.02s.mp3` |
| Melee Hit / Punch | `hit` | 0.39s | 0.65 | `sounds/short/impacts_transitions/punch-effect-75919__0.39s.mp3` |
| Slap / Roast Hit | `hit` | 1.62s | 0.65 | `sounds/short/impacts_transitions/slap-sound-effect-funny-memes-29378__1.62s.mp3` |
| Bonk (Goofy Hit) | `hit` | 0.47s | 0.65 | `sounds/short/impacts_transitions/bonk-meme-44034__0.47s.mp3` |
| Dramatic Zoom / Plot Twist | `impact` | 1.31s | 0.65 | `sounds/short/impacts_transitions/vine-boom-meme-7639__1.31s.mp3` |
| Metal Pipe Comedy Drop | `impact` | 3.21s | 0.65 | `sounds/short/impacts_transitions/metal-pipe-fall-meme-44856__3.21s.mp3` |
| Explosion / Bomb | `explosion` | 3.24s | 0.65 | `sounds/short/impacts_transitions/capcut-explosion-sound-62266__3.24s.mp3` |
| Minecraft Explosion | `explosion` | 2.56s | 0.65 | `sounds/short/gaming/minecraft-explosion-meme-sound-effect-48123__2.56s.mp3` |
| Glass Break | `impact` | 3.16s | 0.65 | `sounds/short/impacts_transitions/glass-breaking-sound-effect-51129__3.16s.mp3` |
| Gunshot | `combat` | 3.71s | 0.65 | `sounds/short/impacts_transitions/gunshot-meme-85218__3.71s.mp3` |
| Enemy Alert / Spotted | `alert` | 1.93s | 0.80 | `sounds/short/alarms_notifications/metal-gear-solid-alert-sound-effect-44011__1.93s.mp3` |
| Player Death (Roblox Oof) | `death` | 0.58s | 0.80 | `sounds/short/gaming/og-roblox-death-sound-effect-uhh-oof-78522__0.58s.mp3` |
| Player Death (Fortnite) | `death` | 1.01s | 0.80 | `sounds/short/gaming/death-sound-fortnite-13941__1.01s.mp3` |
| Player Death (LEGO) | `death` | 1.70s | 0.80 | `sounds/short/gaming/lego-die-98200__1.70s.mp3` |
| Round Start / Role Reveal | `spawn` | 4.62s | 0.80 | `sounds/short/gaming/among-us-role-reveal-sound-34956__4.62s.mp3` |
| Mission Start (Fire in the Hole) | `action` | 1.92s | 0.80 | `sounds/short/gaming/fire-in-the-hole-geometry-dash-52280__1.92s.mp3` |
| Emotional Fail / Damage | `fail` | 3.37s | 0.80 | `sounds/short/reactions_voices/emotional-damage-meme-74555__3.37s.mp3` |
| BRUH / Dumb Move | `fail` | 0.86s | 0.80 | `sounds/short/reactions_voices/bruh-sound-effect-26614__0.86s.mp3` |
| Confused / What? | `reaction` | 0.30s | 0.80 | `sounds/short/animals_cartoon/huh-cat-meme-88154__0.30s.mp3` |
| Awkward Silence | `reaction` | 4.23s | 0.65 | `sounds/short/impacts_transitions/awkward-silence-crickets-chirping-meme-64000__4.23s.mp3` |
| Sad Game Over (Violin) | `sad_end` | 4.60s | 0.85 | `sounds/short/laughs_crying/meme-violin-sad-violin-1460__4.60s.mp3` |
| Sad Game Over (Hamster, Long) | `sad_end` | 18.65s | 0.85 | `sounds/long/laughs_crying/sad-hamster-violin-meme-71037__18.65s.mp3` |
| Suspense / Twist (Dun Dun Dun) | `suspense` | 5.15s | 0.65 | `sounds/long/impacts_transitions/dun-dun-dunnnnnnnn-68584__5.15s.mp3` |
| Danger Alarm / Boss Siren | `alarm` | 6.30s | 0.65 | `sounds/long/alarms_notifications/danger-siren-alarm-69457__6.30s.mp3` |
| Victory / Outro Song (Long) | `victory` | 18.70s | 0.80 | `sounds/long/music_phonk_remix/outro-song-77850__18.70s.mp3` |
| Chase / Run Sequence (Long) | `chase` | 8.28s | 0.80 | `sounds/long/reactions_voices/run-vine__8.28s.mp3` |
| Indian Desi Reaction (Aayein) | `indian_desi` | 0.65s | 0.80 | `sounds/short/indian_desi/aayein-meme-98363__0.65s.mp3` |
| Indian Desi Shock (Are Baap Re) | `indian_desi` | 1.75s | 0.80 | `sounds/short/indian_desi/are-baap-re-yaad-aya-20126__1.75s.mp3` |
| Indian Desi (Koun Hai Re) | `indian_desi` | 1.75s | 0.80 | `sounds/short/indian_desi/koun-hai-re-15505__1.75s.mp3` |
| Indian Desi (Iss Sajjan Ko) | `indian_desi` | 3.05s | 0.80 | `sounds/short/indian_desi/iss-sajjan-ko-kya-takleef-hai-bhai-9548__3.05s.mp3` |
| Indian Desi Laugh | `indian_desi` | 5.59s | 0.80 | `sounds/long/indian_desi/indian-guy-meme-laugh-32271__5.59s.mp3` |
| Indian Desi Music (Tunak Tunak) | `indian_desi` | 17.84s | 0.80 | `sounds/long/indian_desi/tunak-tunak-tun-indian-meme-song-76025__17.84s.mp3` |
| Goofy Walk (Squidward) | `movement` | 3.53s | 0.80 | `sounds/short/animals_cartoon/squidward-walk-effect-39222__3.53s.mp3` |
| Rizz / Blush / Charm | `social` | 1.93s | 0.80 | `sounds/short/reactions_voices/blush-rizz-sound-effect-74091__1.93s.mp3` |
| Get Out / Ban / Kick | `action` | 8.45s | 0.80 | `sounds/long/reactions_voices/get-out-meme-91882__8.45s.mp3` |
| Screaming Panic (FAAAH) | `scream` | 1.96s | 0.65 | `sounds/short/screams_chaos/faaah-63455__1.96s.mp3` |

## 4. Rules for AI Agents (Best Practices)

1. **Match duration to event speed:** Never trigger a `> 5s` clip from `sounds/long/` on rapid actions like footsteps, clicks, or attacks. Pick `sounds/short/` (`≤ 5.0s`, ideally `≤ 2.0s` for UI/hits).
2. **Apply `recommended_volume`:** Some meme clips are intentionally bass-boosted/loud (`energy: "extreme"`). Multiply your master SFX volume by `entry.recommended_volume` (typically `0.45` for loud clips, `0.65` for high-energy, `0.80–0.85` for normal/low).
3. **Add cooldowns / throttling:** Enforce a minimum cooldown (e.g., `150–400ms` for hits, `2000ms` for voice reactions) so overlapping triggers don't clip or become annoying.
4. **Filter safely for audience & locale:**
   - Use `language_hint === "sfx"` or `"en"` for universal English/non-verbal games.
   - Use `category === "indian_desi"` (or `language_hint === "hi/indian"`) for Indian/Desi themed games, roasts, or streams.
   - Avoid randomly playing `energy === "extreme"` or explicit titles without user opt-in.
5. **Avoid repetitive loops:** When a category has multiple options, randomly pick from the top 3–5 matching entries and avoid repeating the exact last-played `id`.
6. **Use `catalog.json` programmatically:** Don't hardcode guessed paths; look up `file_path` from `catalog.json` by `category`, `length_bucket`, `tags`, or `use_cases`.
7. **Raw GitHub URL pattern (if streaming remotely instead of bundling):**
   `https://raw.githubusercontent.com/dr-week/MEMEBOX-SOUND-INDIA-SFX/main/<file_path>`

## 5. Ready-to-Use Code Snippets

### JavaScript / Web (HTML5 Audio)
```js
class MemeSfxPlayer {
  constructor(catalogUrl = './catalog.json', baseUrl = './') {
    this.catalogUrl = catalogUrl;
    this.baseUrl = baseUrl;
    this.sounds = [];
    this.lastPlayed = new Map();
  }

  async init() {
    const res = await fetch(this.catalogUrl);
    const data = await res.json();
    this.sounds = data.sounds;
  }

  playRandom({ category, lengthBucket = 'short', tag, maxDuration, volume = 1.0, cooldownMs = 300 } = {}) {
    const pool = this.sounds.filter((s) =>
      (!category || s.category === category) &&
      (!lengthBucket || s.length_bucket === lengthBucket) &&
      (!tag || s.tags.includes(tag)) &&
      (!maxDuration || s.duration_sec <= maxDuration)
    );
    if (!pool.length) return null;
    const key = `${category}|${lengthBucket}|${tag}`;
    const now = Date.now();
    if (now - (this.lastPlayed.get(key) || 0) < cooldownMs) return null;
    this.lastPlayed.set(key, now);
    const pick = pool[Math.floor(Math.random() * pool.length)];
    const audio = new Audio(this.baseUrl + pick.file_path);
    audio.volume = Math.min(1, Math.max(0, volume * pick.recommended_volume));
    audio.play();
    return pick;
  }
}
```

### Python (Pygame)
```python
import json, random, pygame

pygame.mixer.init()
CATALOG = json.load(open('catalog.json', encoding='utf-8'))['sounds']

def play_meme_sfx(category=None, length_bucket='short', tag=None, master_vol=0.8):
    pool = [
        s for s in CATALOG
        if (not category or s['category'] == category)
        and (not length_bucket or s['length_bucket'] == length_bucket)
        and (not tag or tag in s['tags'])
    ]
    if not pool:
        return None
    pick = random.choice(pool)
    snd = pygame.mixer.Sound(pick['file_path'])
    snd.set_volume(master_vol * pick['recommended_volume'])
    snd.play()
    return pick

# Example:
# play_meme_sfx(category='impacts_transitions', tag='boom')
# play_meme_sfx(category='indian_desi', length_bucket='short')
```

### Godot 4 (GDScript)
```gdscript
extends Node

var catalog: Array = []
@onready var player: AudioStreamPlayer = $AudioStreamPlayer

func _ready() -> void:
	var text := FileAccess.get_file_as_string('res://MEMEBOX-SOUND-INDIA-SFX/catalog.json')
	var data: Dictionary = JSON.parse_string(text)
	catalog = data['sounds']

func play_category(cat: String, length_bucket: String = 'short') -> void:
	var pool := catalog.filter(func(s): return s['category'] == cat and s['length_bucket'] == length_bucket)
	if pool.is_empty():
		return
	var pick: Dictionary = pool.pick_random()
	var stream := load('res://MEMEBOX-SOUND-INDIA-SFX/' + pick['file_path'])
	player.stream = stream
	player.volume_db = linear_to_db(float(pick['recommended_volume']))
	player.play()
```

### Unity (C#)
```csharp
// Load catalog.json via Newtonsoft.Json or JsonUtility, then load the MP3
// from Resources/ or StreamingAssets/ using UnityWebRequestMultimedia.GetAudioClip.
// Multiply your AudioSource.volume by entry.recommended_volume.
```

## 6. Prompt Snippet You Can Paste to Any AI

```text
Use the sound library in MEMEBOX-SOUND-INDIA-SFX.
Read AI_GUIDE.md and catalog.json first.
Choose sounds from sounds/short/ (<= 5s) for rapid SFX/UI/hits and sounds/long/ (> 5s) for cutscenes/outros.
Respect each sound's recommended_volume, add cooldowns to prevent spam, and verify every file_path exists in catalog.json.
```

## 7. Attribution & Usage Note

All audio clips originate from user-submitted buttons on [Myinstants](https://www.myinstants.com/en/search/?name=meme). Verify copyright/licensing suitability before shipping specific clips in commercial games or public apps.
