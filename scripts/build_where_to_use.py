#!/usr/bin/env python3
"""Build a comprehensive, researched 'What to Use Where' index across all 244 sounds.

Enriches catalog.json and catalog.csv with:
  - primary_placement
  - where_to_use (list of concrete placements)
  - editing_beat (ui | hook | buildup | impact | reaction | awkward_pause | chase | outro | background)
  - game_genres (list)
  - cooldown_ms (recommended trigger cooldown)
  - content_note ("safe" | "loud_boosted" | "mature_language")

Generates WHERE_TO_USE.md and updates cross-links in README.md and AI_GUIDE.md.
"""

import csv
import json
import os
import re
from collections import Counter, defaultdict

BASE_DIR = "/home/antigravity/dr-week/MEMEBOX-SOUND-INDIA-SFX"
CATALOG_JSON = os.path.join(BASE_DIR, "catalog.json")
CATALOG_CSV = os.path.join(BASE_DIR, "catalog.csv")
WHERE_MD = os.path.join(BASE_DIR, "WHERE_TO_USE.md")
README_MD = os.path.join(BASE_DIR, "README.md")
AI_GUIDE_MD = os.path.join(BASE_DIR, "AI_GUIDE.md")


def infer_content_note(entry):
    tl = (entry["title"] + " " + entry["slug"]).lower()
    mature_kws = [
        "cocaine", "n*ger", "m0an", "sexy", "tmkc", "chodu", "bc,", "oh shit",
        "branlette", "cracudo", "veados", "piemelneus", "butt", "fart", "пи###са",
    ]
    if any(k in tl for k in mature_kws):
        return "mature_language"
    if entry.get("energy") == "extreme" or any(k in tl for k in ["boosted", "estourado", "loud asf", "flashbang"]):
        return "loud_boosted"
    return "safe"


def infer_placement(entry):
    tl = (entry["title"] + " " + entry["slug"]).lower()
    cat = entry["category"]
    dur = float(entry["duration_sec"])
    short = entry["length_bucket"] == "short"

    # Very specific rules first (most precise mapping)
    rules = [
        (["mouse click", "meme click"], "UI / Button Click", ["Web/game button click", "Menu tap", "Video cursor pop-up"], "ui", ["Casual", "Puzzle", "UI/App", "Party"], 120),
        (["keyboard"], "UI / Typing Montage", ["Fast typing gag", "Hacker/coder edit", "Chat spam effect"], "ui", ["UI/App", "Comedy", "Simulation"], 500),
        (["fotoapparata", "фотоаппарата"], "UI / Screenshot & Freeze Frame", ["Photo capture", "Freeze-frame roast", "Caught-in-4K edit"], "impact", ["Party", "Comedy", "UI/App"], 300),
        (["discord", "snapchat", "iphone", "whatsapp", "ding", "notification", "nofication", "message"], "UI / Notification & Chat Ping", ["Incoming message/quest ping", "New follower alert", "Phone-check skit"], "ui", ["UI/App", "Simulation", "Party"], 400),
        (["windows error"], "UI / Error & Invalid Action", ["Wrong answer/invalid move", "App crash gag", "Brain-freeze moment"], "reaction", ["Puzzle", "Trivia", "UI/App", "Comedy"], 500),
        (["nokia", "hello moto", "samsung", "ringtone"], "App / Ringtone & Interruption", ["Phone-ring cutscene", "Stream wake-up alarm", "Loud ringtone gag"], "reaction", ["Comedy", "Simulation", "Party"], 2000),
        (["cash register"], "Economy / Purchase & Coin Gain", ["Shop buy/sell", "Money flex edit", "Donation/tip alert"], "ui", ["Tycoon", "Casual", "Arcade", "UI/App"], 250),
        (["taco bell", "church bell"], "Impact / Dramatic Bell Dong", ["Heavy roast punchline", "Elimination gong", "Dramatic stare"], "impact", ["Action", "Comedy", "Party", "Horror"], 1000),
        (["danger siren", "danger alarm", "social credit"], "Alert / Warning & Boss Siren", ["Low-health/danger state", "Stealth failure", "Raid/emergency edit"], "buildup", ["Action", "Horror", "Stealth", "Survival"], 2500),
        (["metal gear"], "Alert / Enemy Spotted", ["Stealth detection", "Sudden gaze/notice", "Surprise plot twist"], "impact", ["Stealth", "Action", "Platformer", "Comedy"], 800),
        (["dj stop"], "Transition / Record Scratch Halt", ["Freeze before mistake", "Wait-what cut", "Music stop for joke"], "impact", ["Comedy", "Party", "Trivia"], 600),
        (["punch"], "Combat / Melee Punch", ["Light/heavy melee hit", "Slapstick impact", "Knockback combo"], "impact", ["Action", "Fighting", "Platformer"], 180),
        (["slap"], "Combat / Slap & Roast", ["Slap attack", "Verbal roast hit", "Cartoon scolding"], "impact", ["Fighting", "Comedy", "Party"], 200),
        (["bonk"], "Combat / Goofy Bonk Hit", ["Comedy head-hit", "Wrong-move punishment", "Horny-jail meme"], "impact", ["Comedy", "Platformer", "Party", "Casual"], 200),
        (["bone crack"], "Combat / Critical Hit & Fall", ["Fall damage", "Ouch/cringe moment", "Hard wipeout"], "impact", ["Action", "Fighting", "Sports"], 350),
        (["glass breaking"], "Environment / Breakable Object", ["Window/shield shatter", "Reality-check moment", "Entry crash"], "impact", ["Action", "Arcade", "Horror"], 400),
        (["metal pipe"], "Comedy / Unexpected Drop", ["Random loud fail", "Object clatter", "Deadpan absurdist edit"], "impact", ["Comedy", "Platformer", "Party", "Sandbox"], 1200),
        (["vine boom", "instagram thud"], "Video & Game / Dramatic Zoom", ["Eyebrow-raise zoom", "Suspicious reveal", "Single-line punchline"], "impact", ["Comedy", "Party", "Trivia", "UI/App"], 700),
        (["explosion", "capcut explosion"], "Combat / Explosion & Wipeout", ["Bomb/grenade blast", "Big fail wipeout", "Transition cut"], "impact", ["Action", "Shooter", "Arcade", "Platformer"], 500),
        (["gunshot", "gun shot"], "Combat / Gunshot & Snap Cut", ["Weapon fire", "Instant elimination", "Hard beat cut"], "impact", ["Shooter", "Action", "Arcade"], 200),
        (["flashbang"], "Chaos / Blind & Flash Gag", ["Screen-white flash", "Stun grenade", "Loud surprise edit"], "impact", ["Shooter", "Horror", "Comedy"], 2000),
        (["fart", "mi bombo"], "Comedy / Slapstick Fail", ["Embarrassing miss", "Chair/sit gag", "Goofy prank"], "reaction", ["Comedy", "Party", "Sandbox"], 600),
        (["crickets", "awkward silence"], "Comedy / Awkward Silence", ["Bad joke dead-air", "No-response chat", "Awkward stare"], "awkward_pause", ["Comedy", "Trivia", "Party"], 2500),
        (["awkward moment"], "Comedy / Awkward Sting", ["Cringe pause", "Social fumble", "Awkward look"], "awkward_pause", ["Comedy", "Party", "Visual Novel"], 2000),
        (["shocked"], "Reaction / Sudden Shock", ["Plot twist reveal", "Jumpscare sting", "Unexpected drop"], "impact", ["Horror", "Mystery", "Comedy", "Trivia"], 1000),
        (["dun dun"], "Suspense / Dramatic Twist", ["Villain reveal", "Clue discovered", "Cliffhanger sting"], "buildup", ["Mystery", "Horror", "Drama", "Trivia"], 2500),
        (["suspense riser", "illuminati"], "Suspense / Tension Build-Up", ["Pre-reveal build", "Conspiracy zoom", "Before opening loot box"], "buildup", ["Mystery", "Horror", "Trivia", "Action"], 3000),
        (["violin screech"], "Horror / Jumpscare Sting", ["Enemy lunge", "Cringe reveal", "Horror cut"], "impact", ["Horror", "Thriller", "Mystery"], 1200),
        (["lobotomy"], "Chaos / Brainrot Glitch", ["Absurd fever-dream edit", "Overload screen", "Sanity-drop effect"], "background", ["Horror", "Comedy", "Sandbox"], 3500),
        (["fire in the hole"], "Action / Hype Launch", ["Ability/grenade throw", "Level start gag", "Lobbed projectile"], "reaction", ["Platformer", "Action", "Arcade"], 1200),
        (["among us"], "Game / Role Reveal & Start", ["Round/match start", "Secret role reveal", "Impostor suspicion"], "buildup", ["Social Deduction", "Party", "Mystery"], 2500),
        (["roblox", "oof"], "Game / Quick Death (Oof)", ["Player/enemy death", "Small bump fail", "Instant reset"], "reaction", ["Platformer", "Obby", "Arcade", "Action"], 300),
        (["fortnite"], "Game / Elimination & Death", ["Player eliminated", "KO screen", "Quick fail"], "reaction", ["Shooter", "Action", "Battle Royale"], 500),
        (["lego die"], "Game / Comedic Death Shatter", ["Crumble death", "Defeat gag", "Restart prompt"], "reaction", ["Platformer", "Casual", "Comedy"], 600),
        (["fnaf"], "Horror / Creepy Ambience", ["Dark hallway loop", "Waiting for scare", "Suspenseful pause"], "background", ["Horror", "Survival", "Mystery"], 4000),
        (["bad piggies"], "Music / Goofy Menu Loop", ["Loading/menu theme", "Craft/build montage", "Silly lobby"], "background", ["Casual", "Sandbox", "Puzzle", "Comedy"], 5000),
        (["subway surfers"], "Music / High-Energy Chase Loop", ["Endless runner chase", "Brainrot split-screen", "Fast montage"], "chase", ["Runner", "Arcade", "Comedy"], 4000),
        (["wide putin"], "Music / Boss Walk & Flex", ["Slow-mo strut", "Overpowered entry", "Victory walk"], "outro", ["Action", "Comedy", "Party"], 4000),
        (["sanctuary guardian", "'what' bottom text"], "Reaction / Confused Freeze Frame", ["Caption freeze-frame", "Wait-a-second twist", "Brain-broken gag"], "reaction", ["Comedy", "Mystery", "Party"], 3000),
        (["smash bros"], "Action / Trash-Talk Taunt", ["Pre-fight intro", "PvP taunt", "Hype challenge"], "reaction", ["Fighting", "Party", "Arcade"], 2500),
        (["squidward", "mr. krab", "bongo run"], "Movement / Cartoon Footsteps", ["Sneaky walk", "Fast scamper", "Tip-toe comedy"], "reaction", ["Platformer", "Comedy", "Casual"], 400),
        (["car horn"], "Vehicle / Goofy Honk", ["Obstacle dodge", "Traffic gag", "Funny arrival"], "impact", ["Racing", "Sandbox", "Comedy"], 500),
        (["duck"], "Comedy / Squeaky Quack", ["Cute/silly tap", "Mini fail", "Rubber-duck bonk"], "ui", ["Casual", "Kids", "Platformer", "Party"], 250),
        (["huh? cat", "huh cat"], "Reaction / Confused Huh?", ["Unexpected glitch", "Player confusion", "Dialogue misunderstanding"], "reaction", ["Comedy", "Party", "Puzzle"], 800),
        (["oiia", "mu hehehe", "meowrgh"], "Animal / Cat Meme Reaction", ["Cute/mischief event", "Pet interaction", "Loopable cat gag"], "reaction", ["Casual", "Comedy", "Party"], 1200),
        (["laughing dog", "cat laugh", "baby laughing", "haha funny", "indian guy meme laugh", "rizzbot laugh", "risadinha"], "Comedy / Mocking or Joyful Laugh", ["Taunt on player fail", "Trolling opponent", "Punchline tail"], "reaction", ["Comedy", "Party", "Trivia"], 2000),
        (["sad violin", "sad hamster", "sponge bob sad", "burning memory"], "Fail / Emotional Game Over", ["Sad defeat screen", "Missed goal/combo", "Melancholic flashback"], "outro", ["Drama", "Comedy", "RPG", "Casual"], 3000),
        (["crying"], "Fail / Dramatic Cry", ["Major loss", "Whiny defeat", "Sad comedy moment"], "reaction", ["Comedy", "Party"], 2500),
        (["snore", "sleep"], "Idle / Sleep & AFK", ["AFK/idle state", "Boring cutscene gag", "Tired character"], "background", ["Casual", "Simulation", "Comedy"], 3000),
        (["run vine", "run meme"], "Chase / Sudden Escape", ["Run-away cutscene", "Boss spawn chase", "Speed-boost sprint"], "chase", ["Runner", "Action", "Horror", "Platformer"], 3500),
        (["outro song"], "Ending / Victory & Credits", ["Episode/match outro", "Epic win screen", "End card"], "outro", ["Action", "Arcade", "Party", "Comedy"], 5000),
        (["phonk", "funk"], "Music / Hype Montage Drop", ["Killstreak edit", "Drift/racing hype", "Sigma slow-mo"], "outro", ["Racing", "Action", "Shooter"], 5000),
        (["aayein"], "Indian Desi / Confused What?", ["Silly mistake/answer", "Indian quiz fail", "Wait-what reaction"], "reaction", ["Comedy", "Trivia", "Party"], 1000),
        (["are baap re"], "Indian Desi / Sudden Realization", ["Forgot something gag", "Shocked discovery", "Oh-no moment"], "reaction", ["Comedy", "Mystery", "Party"], 1500),
        (["koun hai re"], "Indian Desi / Entry Confrontation", ["Stranger spotted", "Who-did-that moment", "PvP challenge"], "reaction", ["Action", "Comedy", "Party"], 1500),
        (["iss sajjan ko"], "Indian Desi / Roast Question", ["Confused teammate fail", "Why-are-you-like-this edit", "Roast card"], "reaction", ["Comedy", "Party", "Trivia"], 2000),
        (["beta rok re"], "Indian Desi / Warning / Hold Up", ["Stop-right-there gag", "Chasing runner", "Friend warning"], "reaction", ["Action", "Runner", "Comedy"], 2500),
        (["meri jung"], "Indian Desi / Emotional Flashback", ["Overdramatic loss", "Betrayal scene", "Emotional edit"], "outro", ["Drama", "Comedy", "RPG"], 3500),
        (["chappal"], "Indian Desi / Slapstick Attack", ["Flying-slipper weapon", "Mom-rage joke", "Melee attack"], "impact", ["Fighting", "Comedy", "Action"], 1500),
        (["cid", "chodu cid", "masti dekho"], "Indian Desi / Detective / Roast", ["Caught-in-the-act gag", "Mystery spoof", "Friend roast"], "reaction", ["Mystery", "Comedy", "Party"], 2500),
        (["tunak tunak"], "Indian Desi / Celebration Music", ["Festival/victory dance", "Desi meme hype", "Party lobby"], "outro", ["Party", "Rhythm", "Comedy"], 5000),
        (["attention customers", "shah rukh", "mistri man jao", "maatari", "cocaine", "tmkc"], "Indian Desi / Dialogue & Stream Redeem", ["Desi stream redeem", "Comedy skit cut", "Voice-line gag"], "reaction", ["Comedy", "Party"], 3000),
        (["emotional damage"], "Fail / Brutal Roast Hit", ["Critical defeat", "Heavy roast punchline", "Self-own fail"], "impact", ["Comedy", "Fighting", "Trivia", "Party"], 1800),
        (["bruh"], "Reaction / Deadpan Fail", ["Obvious blunder", "Teammate miss", "Dry humor beat"], "reaction", ["Comedy", "Party", "Casual", "Arcade"], 1200),
        (["oh my god", "omg bruh"], "Reaction / Disbelief", ["Crazy clutch/fail", "Plot surprise", "Wild drop"], "reaction", ["Comedy", "Action", "Party"], 1500),
        (["get out"], "Action / Kick, Ban & Eject", ["Player kicked/banned", "Boundary rejection", "Door-slam exit"], "impact", ["Party", "Action", "Social Deduction"], 2000),
        (["no no wait"], "Panic / Second-Thought Cut", ["About-to-die realization", "Trap sprung", "Abort mission"], "buildup", ["Horror", "Action", "Platformer", "Comedy"], 2000),
        (["what the hell", "whatmeme"], "Reaction / Confusion", ["Glitch/bug moment", "Impossible shot", "Absurd NPC behavior"], "reaction", ["Comedy", "Sandbox", "Party"], 1500),
        (["what da dog"], "Reaction / Random Animal Gag", ["Unexpected NPC action", "Casual goof", "Stream soundboard"], "reaction", ["Casual", "Sandbox", "Comedy"], 1500),
        (["blush", "rizz"], "Social / Charm & Smooth Move", ["Flirt/charisma check", "Stylish dodge", "Smooth win"], "reaction", ["Visual Novel", "Comedy", "Party"], 1500),
        (["eyebrow raise"], "Reaction / Suspicious Stare", ["Double-take zoom", "Sus dialogue", "Deadpan camera push"], "impact", ["Comedy", "Mystery", "Party"], 1200),
        (["faaah", "fahhh", "scream", "auugh", "nuaggh", "michael dont leave"], "Chaos / Panic & Scream", ["Fall-off-map scream", "Jumpscare panic", "Rage-quit clip"], "reaction", ["Horror", "Platformer", "Obby", "Action"], 1800),
        (["lets go", "okay let", "jackpot", "yaaayy"], "Reward / Win & Celebration", ["Level clear", "Loot/jackpot win", "Hype kickoff"], "outro", ["Arcade", "Casino", "Platformer", "Party"], 2000),
        (["wow", "anime"], "Reward / Admiration & Sparkle", ["Rare item unlock", "Cute animation", "Impressed reaction"], "reaction", ["Casual", "RPG", "Visual Novel"], 1200),
    ]

    for kws, primary, places, beat, genres, cd in rules:
        if any(kw in tl for kw in kws):
            return primary, places, beat, genres, cd

    # Category-based defaults for remaining entries (especially international_viral & music)
    defaults = {
        "indian_desi": ("Indian Desi / Dialogue Meme", ["Desi comedy edit", "Stream redeem", "Cultural Easter egg"], "reaction", ["Comedy", "Party"], 2500),
        "alarms_notifications": ("UI / Alert or Utility SFX", ["Menu alert", "Timer trigger", "Notification ping"], "ui", ["UI/App", "Casual", "Simulation"], 500),
        "gaming": ("Game / Meme Reference SFX", ["Easter egg trigger", "Bonus gag", "Retro game nod"], "reaction", ["Arcade", "Platformer", "Comedy"], 1500),
        "impacts_transitions": ("Impact / Cut & Transition", ["Scene cut", "Hit punchline", "Object impact"], "impact", ["Action", "Comedy", "Arcade"], 500),
        "screams_chaos": ("Chaos / Loud Reaction", ["Panic/rage moment", "Loud stream redeem", "Surprise fail"], "reaction", ["Horror", "Comedy", "Action"], 2200),
        "laughs_crying": ("Emotion / Laugh or Sad Beat", ["Comedic reaction", "Emotional tail", "Victory/fail mood"], "reaction", ["Comedy", "Party", "Drama"], 2000),
        "animals_cartoon": ("Cartoon / Goofy Gag", ["Silly movement", "Pet/NPC noise", "Slapstick beat"], "reaction", ["Casual", "Platformer", "Comedy"], 800),
        "music_phonk_remix": ("Music / Clip or Montage Bed", ["Short video bed", "Victory/outro loop", "Dance/hype clip"], "background", ["Racing", "Rhythm", "Party", "Action"], 5000),
        "reactions_voices": ("Reaction / Voice Punchline", ["Reaction overlay", "Fail/win commentary", "Dialogue gag"], "reaction", ["Comedy", "Party", "Trivia"], 1800),
        "international_viral": (
            "Global / Viral Meme Clip" if short else "Global / Viral Meme Scene",
            ["International stream redeem", "Multilingual meme edit", "Wildcard soundboard button"],
            "reaction" if short else "background",
            ["Party", "Comedy", "Sandbox"],
            1800 if short else 3500,
        ),
    }
    return defaults.get(cat, ("General / Meme SFX", ["General meme trigger"], "reaction", ["Comedy"], 1500))


def main():
    catalog = json.load(open(CATALOG_JSON, encoding="utf-8"))
    sounds = catalog["sounds"]

    by_beat = Counter()
    by_content = Counter()
    by_placement_group = defaultdict(list)

    enriched = []
    for s in sounds:
        e = dict(s)
        primary, places, beat, genres, cd = infer_placement(e)
        content_note = infer_content_note(e)
        e["primary_placement"] = primary
        e["where_to_use"] = places
        e["editing_beat"] = beat
        e["game_genres"] = genres
        e["cooldown_ms"] = cd
        e["content_note"] = content_note
        enriched.append(e)

        by_beat[beat] += 1
        by_content[content_note] += 1
        group_name = primary.split(" / ")[0]
        by_placement_group[group_name].append(e)

    # Save enriched catalog.json
    catalog["counts_by_editing_beat"] = dict(by_beat.most_common())
    catalog["counts_by_content_note"] = dict(by_content.most_common())
    catalog["sounds"] = enriched
    with open(CATALOG_JSON, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

    # Save enriched catalog.csv
    csv_fields = [
        "rank", "id", "title", "duration_sec", "length_bucket", "category",
        "primary_placement", "where_to_use", "editing_beat", "game_genres",
        "cooldown_ms", "energy", "recommended_volume", "content_note",
        "language_hint", "tags", "use_cases", "file_path", "file_size_bytes",
        "bitrate_kbps", "sample_rate_hz", "source_page_url", "source_mp3_url", "search_page",
    ]
    with open(CATALOG_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in enriched:
            out = {k: row.get(k) for k in csv_fields}
            out["where_to_use"] = "|".join(row["where_to_use"])
            out["game_genres"] = "|".join(row["game_genres"])
            out["tags"] = "|".join(row["tags"])
            out["use_cases"] = "|".join(row["use_cases"])
            writer.writerow(out)

    # Generate WHERE_TO_USE.md
    lines = [
        "# WHERE_TO_USE.md — Researched Placement Guide & Complete 244-Sound Map",
        "",
        "This guide answers **exactly which sound to use where** across **games, UI/UX, YouTube Shorts / Reels, Discord bots, and live streams** — backed by game-audio and short-form editing research, with every single one of the **244 MP3s** mapped to concrete placements.",
        "",
        "- Machine-readable version: [`catalog.json`](catalog.json) (`primary_placement`, `where_to_use`, `editing_beat`, `game_genres`, `cooldown_ms`, `content_note`)",
        "- Spreadsheet version: [`catalog.csv`](catalog.csv)",
        "- AI integration snippets & code: [`AI_GUIDE.md`](AI_GUIDE.md)",
        "- Technical specs & full category table: [`DATABASE_INDEX.md`](DATABASE_INDEX.md)",
        "",
        "---",
        "",
        "## 1. Research-Backed Rules (Why Placement Matters)",
        "",
        "These rules synthesize established game audio design (Audiokinetic loudness standards, SFX hierarchy) and short-form meme video editing patterns:",
        "",
        "1. **Match the Attention Hierarchy:**",
        "   - **Tier 1 — Micro-interactions (`100–500ms`, subtle vol `0.80–0.85`):** Button clicks, message pings, squeaks. Must be instant and never delay the player's next tap.",
        "   - **Tier 2 — Gameplay Feedback (`0.5–2.5s`, vol `0.65–0.80`):** Punches, slaps, bonks, gunshots, death cues (`oof`, Fortnite, LEGO). Rotate variants + add `±4%` pitch jitter to avoid ear fatigue.",
        "   - **Tier 3 — Punctuation / \"Audio Emojis\" (`1–4s`, spaced apart):** Vine Boom, Emotional Damage, Metal Pipe, Aayein, BRUH. **Use sparingly.** If every cut has a boom, none of them land.",
        "   - **Tier 4 — Cutscene / Music / Loops (`> 5s`, ducked under dialogue):** Outros, phonk drops, chase music (`run-vine`, `subway-surfers`), ambience (`fnaf2`). Duck background music when Tier 2–3 cues play.",
        "2. **Loudness Normalization (Critical for Meme Audio):**",
        "   - Standard game targets sit around **−16 dB RMS** (SFX/UI/Music) and **−12 dB RMS** (Dialogue). Many meme MP3s are deliberately *boosted/clipped*. Always multiply master volume by `recommended_volume` (`0.45` for `loud_boosted`, `0.65` for high-energy, `0.80–0.85` for normal/low).",
        "3. **Use Silence Before the Punchline:**",
        "   - Cut background music or insert **0.2–0.5s of dead air** right before a Vine Boom, Taco Bell gong, or `Aayein` / `Emotional Damage` hit. Contrast makes the joke hit twice as hard.",
        "4. **Land Impacts on the Exact Frame:**",
        "   - Sync hard-attack sounds (`vine-boom`, `slap`, `punch`, `glass-breaking`, `fotoapparata`) to the exact visual cut, freeze-frame, or zoom frame.",
        "5. **Prevent Audio Spam with Cooldowns:**",
        "   - Every entry now has a recommended `cooldown_ms` (`120–400ms` for UI/hits, `1500–3500ms` for voice reactions, `4000–5000ms` for music/loops).",
        "6. **Filter Content Intentionally (`content_note`):**",
        f"   - `safe`: **{by_content['safe']}** sounds — family-friendly & general audience.",
        f"   - `loud_boosted`: **{by_content['loud_boosted']}** sounds — bass-boosted/earrape/screaming (opt-in or lower volume!).",
        f"   - `mature_language`: **{by_content['mature_language']}** sounds — profanity, slang, or edgy references (filter out for kids/brands).",
        "",
        "---",
        "",
        "## 2. Short-Form Video / Reels / Shorts \"Sound Stack\" Blueprint",
        "",
        "High-retention edits layer sounds in sequence rather than dumping random clips:",
        "",
        "| Beat | Timing | Purpose | Best Picks from This Library |",
        "| --- | --- | --- | --- |",
        "| **`hook`** / Alert | `0.0–1.5s` | Stop the scroll immediately | `metal-gear-solid-alert`, `vine-boom-meme`, `danger-siren-alarm`, `aayein-meme`, `faaah` |",
        "| **`buildup`** | `1.5–4.0s` | Raise tension before reveal | `cinemaitc-suspense-riser`, `dun-dun-dunnnnnnnn`, `among-us-role-reveal-sound`, `illuminati-confirmed-meme` |",
        "| **`impact`** | Exact cut/zoom frame | Land the visual twist | `vine-boom-meme`, `taco-bell-boosted`, `metal-pipe-fall-meme`, `capcut-explosion-sound`, `slap-sound-effect-funny-memes`, `zvuk-fotoapparata` |",
        "| **`reaction`** | `+0.1–0.3s` after impact | Deliver the emotional punchline | `emotional-damage-meme`, `bruh-sound-effect`, `huh-cat-meme`, `are-baap-re-yaad-aya`, `iss-sajjan-ko-kya-takleef-hai-bhai`, `indian-guy-meme-laugh` |",
        "| **`awkward_pause`** | Hold silence `0.3s`, then play | Highlight cringe or bad jokes | `awkward-silence-crickets-chirping-meme`, `awkward-moment`, `dj-stop` |",
        "| **`chase`** | Action sequence (`5–15s`) | Speed/panic pacing | `run-vine`, `subway-surfers-bass-boosted`, `bongo-run-sfx` |",
        "| **`outro`** | Final `3–15s` | Memorable ending / loop | `outro-song`, `sad-hamster-violin-meme`, `meme-violin-sad-violin`, `wide-putin-meme`, `tunak-tunak-tun-indian-meme-song` |",
        "",
        "---",
        "",
        "## 3. Recommended Picks by Game Genre",
        "",
        "| Game Genre | Short Gameplay SFX (`sounds/short/`) | Long / Cutscene / Loop (`sounds/long/`) |",
        "| --- | --- | --- |",
        "| **Action / Fighting / Shooter** | `punch-effect`, `slap-sound-effect-funny-memes`, `bone-crack-meme`, `gunshot-meme`, `capcut-explosion-sound`, `glass-breaking-sound-effect`, `death-sound-fortnite`, `metal-gear-solid-alert-sound-effect` | `danger-siren-alarm`, `wide-putin-meme`, `huss-huss-huss-phonk`, `run-vine` |",
        "| **Platformer / Obby / Runner** | `og-roblox-death-sound-effect-uhh-oof`, `lego-die`, `bonk-meme`, `fire-in-the-hole-geometry-dash`, `squidward-walk-effect`, `bongo-run-sfx`, `metal-pipe-fall-meme` | `subway-surfers-bass-boosted`, `run-vine`, `fading-scream` |",
        "| **Horror / Stealth / Mystery** | `horror-scream-high-quality`, `violin-screech-meme`, `shocked-sound`, `metal-gear-solid-alert-sound-effect`, `faaah`, `nuagghhhh-scream` | `fnaf2-ambience`, `horrormememusic`, `michael-dont-leave-me-here`, `cinemaitc-suspense-riser`, `dun-dun-dunnnnnnnn` |",
        "| **Party / Trivia / Social Deduction** | `among-us-role-reveal-sound`, `windows-error-sound`, `mouse-click-meme-sound-effect`, `huh-cat-meme`, `bruh-sound-effect`, `emotional-damage-meme`, `dwayne-rock-johnson-eyebrow-raise-meme` | `get-out-meme`, `awkward-silence-crickets-chirping-meme`, `indian-guy-meme-laugh`, `outro-song`, `sad-hamster-violin-meme` |",
        "| **Casual / Puzzle / Clicker / UI** | `mouse-click-meme-sound-effect`, `discord-nofications`, `iphone-text-ding`, `cash-register-sound-effect-meme-mp3`, `duck-toy-sound`, `blush-rizz-sound-effect`, `wow-anime-meme` | `low-quality-bad-piggies-menu-music-theme`, `gmi2-piano`, `meme-violin-sad-violin` |",
        "| **Indian / Desi Comedy Game** | `aayein-meme`, `are-baap-re-yaad-aya`, `koun-hai-re`, `iss-sajjan-ko-kya-takleef-hai-bhai`, `indian-chappal-attack-scream-sound-byte`, `masti-dekho-bc-cid-dubbing` | `indian-guy-meme-laugh`, `beta-rok-re-meme`, `meri-jung-emotional`, `tunak-tunak-tun-indian-meme-song`, `chodu-cid-pakad-le` |",
        "",
        "---",
        "",
        "## 4. Distribution by Editing Beat",
        "",
        "| Editing Beat | Count | Best Used For |",
        "| --- | ---: | --- |",
    ]
    beat_desc = {
        "ui": "Instant feedback: clicks, pings, notifications, shop/coins",
        "buildup": "Tension & anticipation before a reveal or boss/round start",
        "impact": "Hard-attack hits, zooms, explosions, stings, frame-synced cuts",
        "reaction": "Emotional/comedic voice & meme commentary right after an event",
        "awkward_pause": "Cringe dead-air, failed jokes, uncomfortably silent beats",
        "chase": "High-energy escapes, sprints, runner sequences",
        "outro": "Win/loss endings, credits, slow-mo flexes, victory tracks",
        "background": "Ambience, menu loops, long viral clips, fever-dream beds",
    }
    for beat, cnt in by_beat.most_common():
        lines.append(f"| `{beat}` | {cnt} | {beat_desc.get(beat, '')} |")
    lines.extend(["", "---", "", "## 5. Complete 244-Sound \"What to Use Where\" Master Index", ""])

    # Sort groups for intuitive reading order
    group_order = [
        "UI", "Economy", "App", "Combat", "Environment", "Action", "Alert",
        "Transition", "Impact", "Suspense", "Horror", "Chaos", "Game",
        "Movement", "Vehicle", "Animal", "Comedy", "Fail", "Reaction",
        "Indian Desi", "Social", "Reward", "Chase", "Ending", "Music",
        "Idle", "Emotion", "Cartoon", "Global", "General",
    ]
    seen_groups = set()
    ordered_groups = [g for g in group_order if g in by_placement_group] + sorted(
        g for g in by_placement_group if g not in group_order
    )

    for grp in ordered_groups:
        items = sorted(by_placement_group[grp], key=lambda x: (0 if x["length_bucket"] == "short" else 1, x["duration_sec"]))
        lines.append(f"### {grp} ({len(items)})")
        lines.append("")
        lines.append("| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |")
        lines.append("| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |")
        for s in items:
            safe_title = s["title"].replace("|", "\\|").replace("\n", " ")
            uses = "; ".join(s["where_to_use"])
            flag = s["content_note"]
            lines.append(
                f"| {safe_title} | {s['duration_sec']:.2f}s | `{s['editing_beat']}` | {s['primary_placement']} | {uses} | {s['cooldown_ms']} | {s['recommended_volume']:.2f} | `{flag}` | [`{s['file_path']}`]({s['file_path']}) |"
            )
        lines.append("")

    with open(WHERE_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Cross-link WHERE_TO_USE.md in README.md and AI_GUIDE.md if not already present
    readme = open(README_MD, encoding="utf-8").read()
    if "WHERE_TO_USE.md" not in readme:
        target = "| **[`AI_GUIDE.md`](AI_GUIDE.md)** |"
        insert = "| **[`WHERE_TO_USE.md`](WHERE_TO_USE.md)** | Researched placement playbook & complete **244-sound \"what to use where\" map** (games, UI, Reels/Shorts, streams, cooldowns & safety flags) |\n"
        readme = readme.replace(target, insert + target, 1)
        readme = readme.replace("└── build_docs_and_db.py", "├── build_docs_and_db.py\n│   └── build_where_to_use.py")
        with open(README_MD, "w", encoding="utf-8") as f:
            f.write(readme)

    ai_guide = open(AI_GUIDE_MD, encoding="utf-8").read()
    if "WHERE_TO_USE.md" not in ai_guide:
        target = "- **Human / LLM browsing index:** [`DATABASE_INDEX.md`](DATABASE_INDEX.md)."
        insert = target + "\n- **Researched placement guide (what to use where):** [`WHERE_TO_USE.md`](WHERE_TO_USE.md) — covers game genres, Reels/Shorts Sound Stack, cooldowns, loudness, and all 244 sound mappings."
        ai_guide = ai_guide.replace(target, insert, 1)
        with open(AI_GUIDE_MD, "w", encoding="utf-8") as f:
            f.write(ai_guide)

    print(f"Enriched {len(enriched)} sounds and generated WHERE_TO_USE.md")
    print("By beat:", dict(by_beat.most_common()))
    print("By content_note:", dict(by_content.most_common()))


if __name__ == "__main__":
    main()
