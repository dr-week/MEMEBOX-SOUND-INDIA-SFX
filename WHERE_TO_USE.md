# WHERE_TO_USE.md — Researched Placement Guide & Complete 244-Sound Map

This guide answers **exactly which sound to use where** across **games, UI/UX, YouTube Shorts / Reels, Discord bots, and live streams** — backed by game-audio and short-form editing research, with every single one of the **244 MP3s** mapped to concrete placements.

- Machine-readable version: [`catalog.json`](catalog.json) (`primary_placement`, `where_to_use`, `editing_beat`, `game_genres`, `cooldown_ms`, `content_note`)
- Spreadsheet version: [`catalog.csv`](catalog.csv)
- AI integration snippets & code: [`AI_GUIDE.md`](AI_GUIDE.md)
- Technical specs & full category table: [`DATABASE_INDEX.md`](DATABASE_INDEX.md)

---

## 1. Research-Backed Rules (Why Placement Matters)

These rules synthesize established game audio design (Audiokinetic loudness standards, SFX hierarchy) and short-form meme video editing patterns:

1. **Match the Attention Hierarchy:**
   - **Tier 1 — Micro-interactions (`100–500ms`, subtle vol `0.80–0.85`):** Button clicks, message pings, squeaks. Must be instant and never delay the player's next tap.
   - **Tier 2 — Gameplay Feedback (`0.5–2.5s`, vol `0.65–0.80`):** Punches, slaps, bonks, gunshots, death cues (`oof`, Fortnite, LEGO). Rotate variants + add `±4%` pitch jitter to avoid ear fatigue.
   - **Tier 3 — Punctuation / "Audio Emojis" (`1–4s`, spaced apart):** Vine Boom, Emotional Damage, Metal Pipe, Aayein, BRUH. **Use sparingly.** If every cut has a boom, none of them land.
   - **Tier 4 — Cutscene / Music / Loops (`> 5s`, ducked under dialogue):** Outros, phonk drops, chase music (`run-vine`, `subway-surfers`), ambience (`fnaf2`). Duck background music when Tier 2–3 cues play.
2. **Loudness Normalization (Critical for Meme Audio):**
   - Standard game targets sit around **−16 dB RMS** (SFX/UI/Music) and **−12 dB RMS** (Dialogue). Many meme MP3s are deliberately *boosted/clipped*. Always multiply master volume by `recommended_volume` (`0.45` for `loud_boosted`, `0.65` for high-energy, `0.80–0.85` for normal/low).
3. **Use Silence Before the Punchline:**
   - Cut background music or insert **0.2–0.5s of dead air** right before a Vine Boom, Taco Bell gong, or `Aayein` / `Emotional Damage` hit. Contrast makes the joke hit twice as hard.
4. **Land Impacts on the Exact Frame:**
   - Sync hard-attack sounds (`vine-boom`, `slap`, `punch`, `glass-breaking`, `fotoapparata`) to the exact visual cut, freeze-frame, or zoom frame.
5. **Prevent Audio Spam with Cooldowns:**
   - Every entry now has a recommended `cooldown_ms` (`120–400ms` for UI/hits, `1500–3500ms` for voice reactions, `4000–5000ms` for music/loops).
6. **Filter Content Intentionally (`content_note`):**
   - `safe`: **206** sounds — family-friendly & general audience.
   - `loud_boosted`: **20** sounds — bass-boosted/earrape/screaming (opt-in or lower volume!).
   - `mature_language`: **18** sounds — profanity, slang, or edgy references (filter out for kids/brands).

---

## 2. Short-Form Video / Reels / Shorts "Sound Stack" Blueprint

High-retention edits layer sounds in sequence rather than dumping random clips:

| Beat | Timing | Purpose | Best Picks from This Library |
| --- | --- | --- | --- |
| **`hook`** / Alert | `0.0–1.5s` | Stop the scroll immediately | `metal-gear-solid-alert`, `vine-boom-meme`, `danger-siren-alarm`, `aayein-meme`, `faaah` |
| **`buildup`** | `1.5–4.0s` | Raise tension before reveal | `cinemaitc-suspense-riser`, `dun-dun-dunnnnnnnn`, `among-us-role-reveal-sound`, `illuminati-confirmed-meme` |
| **`impact`** | Exact cut/zoom frame | Land the visual twist | `vine-boom-meme`, `taco-bell-boosted`, `metal-pipe-fall-meme`, `capcut-explosion-sound`, `slap-sound-effect-funny-memes`, `zvuk-fotoapparata` |
| **`reaction`** | `+0.1–0.3s` after impact | Deliver the emotional punchline | `emotional-damage-meme`, `bruh-sound-effect`, `huh-cat-meme`, `are-baap-re-yaad-aya`, `iss-sajjan-ko-kya-takleef-hai-bhai`, `indian-guy-meme-laugh` |
| **`awkward_pause`** | Hold silence `0.3s`, then play | Highlight cringe or bad jokes | `awkward-silence-crickets-chirping-meme`, `awkward-moment`, `dj-stop` |
| **`chase`** | Action sequence (`5–15s`) | Speed/panic pacing | `run-vine`, `subway-surfers-bass-boosted`, `bongo-run-sfx` |
| **`outro`** | Final `3–15s` | Memorable ending / loop | `outro-song`, `sad-hamster-violin-meme`, `meme-violin-sad-violin`, `wide-putin-meme`, `tunak-tunak-tun-indian-meme-song` |

---

## 3. Recommended Picks by Game Genre

| Game Genre | Short Gameplay SFX (`sounds/short/`) | Long / Cutscene / Loop (`sounds/long/`) |
| --- | --- | --- |
| **Action / Fighting / Shooter** | `punch-effect`, `slap-sound-effect-funny-memes`, `bone-crack-meme`, `gunshot-meme`, `capcut-explosion-sound`, `glass-breaking-sound-effect`, `death-sound-fortnite`, `metal-gear-solid-alert-sound-effect` | `danger-siren-alarm`, `wide-putin-meme`, `huss-huss-huss-phonk`, `run-vine` |
| **Platformer / Obby / Runner** | `og-roblox-death-sound-effect-uhh-oof`, `lego-die`, `bonk-meme`, `fire-in-the-hole-geometry-dash`, `squidward-walk-effect`, `bongo-run-sfx`, `metal-pipe-fall-meme` | `subway-surfers-bass-boosted`, `run-vine`, `fading-scream` |
| **Horror / Stealth / Mystery** | `horror-scream-high-quality`, `violin-screech-meme`, `shocked-sound`, `metal-gear-solid-alert-sound-effect`, `faaah`, `nuagghhhh-scream` | `fnaf2-ambience`, `horrormememusic`, `michael-dont-leave-me-here`, `cinemaitc-suspense-riser`, `dun-dun-dunnnnnnnn` |
| **Party / Trivia / Social Deduction** | `among-us-role-reveal-sound`, `windows-error-sound`, `mouse-click-meme-sound-effect`, `huh-cat-meme`, `bruh-sound-effect`, `emotional-damage-meme`, `dwayne-rock-johnson-eyebrow-raise-meme` | `get-out-meme`, `awkward-silence-crickets-chirping-meme`, `indian-guy-meme-laugh`, `outro-song`, `sad-hamster-violin-meme` |
| **Casual / Puzzle / Clicker / UI** | `mouse-click-meme-sound-effect`, `discord-nofications`, `iphone-text-ding`, `cash-register-sound-effect-meme-mp3`, `duck-toy-sound`, `blush-rizz-sound-effect`, `wow-anime-meme` | `low-quality-bad-piggies-menu-music-theme`, `gmi2-piano`, `meme-violin-sad-violin` |
| **Indian / Desi Comedy Game** | `aayein-meme`, `are-baap-re-yaad-aya`, `koun-hai-re`, `iss-sajjan-ko-kya-takleef-hai-bhai`, `indian-chappal-attack-scream-sound-byte`, `masti-dekho-bc-cid-dubbing` | `indian-guy-meme-laugh`, `beta-rok-re-meme`, `meri-jung-emotional`, `tunak-tunak-tun-indian-meme-song`, `chodu-cid-pakad-le` |

---

## 4. Distribution by Editing Beat

| Editing Beat | Count | Best Used For |
| --- | ---: | --- |
| `reaction` | 113 | Emotional/comedic voice & meme commentary right after an event |
| `background` | 57 | Ambience, menu loops, long viral clips, fever-dream beds |
| `impact` | 32 | Hard-attack hits, zooms, explosions, stings, frame-synced cuts |
| `outro` | 15 | Win/loss endings, credits, slow-mo flexes, victory tracks |
| `ui` | 14 | Instant feedback: clicks, pings, notifications, shop/coins |
| `buildup` | 8 | Tension & anticipation before a reveal or boss/round start |
| `chase` | 3 | High-energy escapes, sprints, runner sequences |
| `awkward_pause` | 2 | Cringe dead-air, failed jokes, uncomfortably silent beats |

---

## 5. Complete 244-Sound "What to Use Where" Master Index

### UI (13)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| discord nofications | 0.50s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.85 | `safe` | [`sounds/short/alarms_notifications/discord-nofications-95780__0.50s.mp3`](sounds/short/alarms_notifications/discord-nofications-95780__0.50s.mp3) |
| Mouse Click Meme Sound effect | 0.55s | `ui` | UI / Button Click | Web/game button click; Menu tap; Video cursor pop-up | 120 | 0.85 | `safe` | [`sounds/short/alarms_notifications/mouse-click-meme-sound-effect-55192__0.55s.mp3`](sounds/short/alarms_notifications/mouse-click-meme-sound-effect-55192__0.55s.mp3) |
| Звук фотоаппарата | 0.73s | `impact` | UI / Screenshot & Freeze Frame | Photo capture; Freeze-frame roast; Caught-in-4K edit | 300 | 0.80 | `safe` | [`sounds/short/alarms_notifications/zvuk-fotoapparata-61186__0.73s.mp3`](sounds/short/alarms_notifications/zvuk-fotoapparata-61186__0.73s.mp3) |
| Windows Error Sound | 1.02s | `reaction` | UI / Error & Invalid Action | Wrong answer/invalid move; App crash gag; Brain-freeze moment | 500 | 0.80 | `safe` | [`sounds/short/alarms_notifications/windows-error-sound-33529__1.02s.mp3`](sounds/short/alarms_notifications/windows-error-sound-33529__1.02s.mp3) |
| myinstantplay.com | 1.25s | `ui` | UI / Alert or Utility SFX | Menu alert; Timer trigger; Notification ping | 500 | 0.80 | `safe` | [`sounds/short/alarms_notifications/myinstantplay-com-76266__1.25s.mp3`](sounds/short/alarms_notifications/myinstantplay-com-76266__1.25s.mp3) |
| Meme Click | 1.34s | `ui` | UI / Button Click | Web/game button click; Menu tap; Video cursor pop-up | 120 | 0.85 | `safe` | [`sounds/short/alarms_notifications/meme-click-4213__1.34s.mp3`](sounds/short/alarms_notifications/meme-click-4213__1.34s.mp3) |
| botao do whatsapp | 2.01s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.80 | `safe` | [`sounds/short/alarms_notifications/botao-do-whatsapp-97196__2.01s.mp3`](sounds/short/alarms_notifications/botao-do-whatsapp-97196__2.01s.mp3) |
| Snapchat message | 3.03s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.80 | `safe` | [`sounds/short/alarms_notifications/snapchat-message-4240__3.03s.mp3`](sounds/short/alarms_notifications/snapchat-message-4240__3.03s.mp3) |
| iPhone text ding | 4.41s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.85 | `safe` | [`sounds/short/alarms_notifications/iphone-text-ding-58724__4.41s.mp3`](sounds/short/alarms_notifications/iphone-text-ding-58724__4.41s.mp3) |
| Keyboard meme | 4.44s | `ui` | UI / Typing Montage | Fast typing gag; Hacker/coder edit; Chat spam effect | 500 | 0.80 | `safe` | [`sounds/short/alarms_notifications/keyboard-meme-13741__4.44s.mp3`](sounds/short/alarms_notifications/keyboard-meme-13741__4.44s.mp3) |
| iphone sound message | 4.68s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.80 | `safe` | [`sounds/short/alarms_notifications/iphone-sound-message-64029__4.68s.mp3`](sounds/short/alarms_notifications/iphone-sound-message-64029__4.68s.mp3) |
| Fading Scream | 5.04s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/fading-scream-39621__5.04s.mp3`](sounds/long/screams_chaos/fading-scream-39621__5.04s.mp3) |
| Dingle Bell MC teteu estourado | 19.10s | `ui` | UI / Notification & Chat Ping | Incoming message/quest ping; New follower alert; Phone-check skit | 400 | 0.45 | `loud_boosted` | [`sounds/long/alarms_notifications/dingle-bell-mc-teteu-estourado-79207__19.10s.mp3`](sounds/long/alarms_notifications/dingle-bell-mc-teteu-estourado-79207__19.10s.mp3) |

### Economy (1)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Cash register sound effect meme MP3 | 1.34s | `ui` | Economy / Purchase & Coin Gain | Shop buy/sell; Money flex edit; Donation/tip alert | 250 | 0.80 | `safe` | [`sounds/short/alarms_notifications/cash-register-sound-effect-meme-mp3-69881__1.34s.mp3`](sounds/short/alarms_notifications/cash-register-sound-effect-meme-mp3-69881__1.34s.mp3) |

### App (4)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| HELLO MOTO ESTOURADO | 8.65s | `reaction` | App / Ringtone & Interruption | Phone-ring cutscene; Stream wake-up alarm; Loud ringtone gag | 2000 | 0.45 | `loud_boosted` | [`sounds/long/alarms_notifications/hello-moto-estourado-73372__8.65s.mp3`](sounds/long/alarms_notifications/hello-moto-estourado-73372__8.65s.mp3) |
| best meme ringtone in history, free download. | 9.82s | `reaction` | App / Ringtone & Interruption | Phone-ring cutscene; Stream wake-up alarm; Loud ringtone gag | 2000 | 0.80 | `safe` | [`sounds/long/alarms_notifications/best-meme-ringtone-in-history-free-download-93642__9.82s.mp3`](sounds/long/alarms_notifications/best-meme-ringtone-in-history-free-download-93642__9.82s.mp3) |
| hmt02 - caprice_nokia | 12.23s | `reaction` | App / Ringtone & Interruption | Phone-ring cutscene; Stream wake-up alarm; Loud ringtone gag | 2000 | 0.80 | `safe` | [`sounds/long/alarms_notifications/hmt02-caprice-nokia-23009__12.23s.mp3`](sounds/long/alarms_notifications/hmt02-caprice-nokia-23009__12.23s.mp3) |
| Samsung alarm meme_ | 12.74s | `reaction` | App / Ringtone & Interruption | Phone-ring cutscene; Stream wake-up alarm; Loud ringtone gag | 2000 | 0.65 | `safe` | [`sounds/long/alarms_notifications/samsung-alarm-meme-50693__12.74s.mp3`](sounds/long/alarms_notifications/samsung-alarm-meme-50693__12.74s.mp3) |

### Combat (11)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Punch Effect | 0.39s | `impact` | Combat / Melee Punch | Light/heavy melee hit; Slapstick impact; Knockback combo | 180 | 0.65 | `safe` | [`sounds/short/impacts_transitions/punch-effect-75919__0.39s.mp3`](sounds/short/impacts_transitions/punch-effect-75919__0.39s.mp3) |
| bonk meme | 0.47s | `impact` | Combat / Goofy Bonk Hit | Comedy head-hit; Wrong-move punishment; Horny-jail meme | 200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/bonk-meme-44034__0.47s.mp3`](sounds/short/impacts_transitions/bonk-meme-44034__0.47s.mp3) |
| Bone crack meme | 1.10s | `impact` | Combat / Critical Hit & Fall | Fall damage; Ouch/cringe moment; Hard wipeout | 350 | 0.65 | `safe` | [`sounds/short/impacts_transitions/bone-crack-meme-29466__1.10s.mp3`](sounds/short/impacts_transitions/bone-crack-meme-29466__1.10s.mp3) |
| Slap Sound Effect No Copyright | 1.38s | `impact` | Combat / Slap & Roast | Slap attack; Verbal roast hit; Cartoon scolding | 200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/slap-sound-effect-no-copyright-97785__1.38s.mp3`](sounds/short/impacts_transitions/slap-sound-effect-no-copyright-97785__1.38s.mp3) |
| Explosion meme | 1.56s | `impact` | Combat / Explosion & Wipeout | Bomb/grenade blast; Big fail wipeout; Transition cut | 500 | 0.65 | `safe` | [`sounds/short/impacts_transitions/explosion-meme-33169__1.56s.mp3`](sounds/short/impacts_transitions/explosion-meme-33169__1.56s.mp3) |
| Punch Sound | 1.57s | `impact` | Combat / Melee Punch | Light/heavy melee hit; Slapstick impact; Knockback combo | 180 | 0.65 | `safe` | [`sounds/short/impacts_transitions/punch-sound-86161__1.57s.mp3`](sounds/short/impacts_transitions/punch-sound-86161__1.57s.mp3) |
| slap sound effect funny memes | 1.62s | `impact` | Combat / Slap & Roast | Slap attack; Verbal roast hit; Cartoon scolding | 200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/slap-sound-effect-funny-memes-29378__1.62s.mp3`](sounds/short/impacts_transitions/slap-sound-effect-funny-memes-29378__1.62s.mp3) |
| Gun shot meme | 1.73s | `impact` | Combat / Gunshot & Snap Cut | Weapon fire; Instant elimination; Hard beat cut | 200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/gun-shot-meme-22784__1.73s.mp3`](sounds/short/impacts_transitions/gun-shot-meme-22784__1.73s.mp3) |
| Minecraft Explosion Meme Sound Effect | 2.56s | `impact` | Combat / Explosion & Wipeout | Bomb/grenade blast; Big fail wipeout; Transition cut | 500 | 0.65 | `safe` | [`sounds/short/gaming/minecraft-explosion-meme-sound-effect-48123__2.56s.mp3`](sounds/short/gaming/minecraft-explosion-meme-sound-effect-48123__2.56s.mp3) |
| CapCut explosion sound | 3.24s | `impact` | Combat / Explosion & Wipeout | Bomb/grenade blast; Big fail wipeout; Transition cut | 500 | 0.65 | `safe` | [`sounds/short/impacts_transitions/capcut-explosion-sound-62266__3.24s.mp3`](sounds/short/impacts_transitions/capcut-explosion-sound-62266__3.24s.mp3) |
| Gunshot meme | 3.71s | `impact` | Combat / Gunshot & Snap Cut | Weapon fire; Instant elimination; Hard beat cut | 200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/gunshot-meme-85218__3.71s.mp3`](sounds/short/impacts_transitions/gunshot-meme-85218__3.71s.mp3) |

### Environment (1)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Glass breaking sound effect | 3.16s | `impact` | Environment / Breakable Object | Window/shield shatter; Reality-check moment; Entry crash | 400 | 0.65 | `safe` | [`sounds/short/impacts_transitions/glass-breaking-sound-effect-51129__3.16s.mp3`](sounds/short/impacts_transitions/glass-breaking-sound-effect-51129__3.16s.mp3) |

### Action (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| FIRE IN THE HOLE Geometry Dash | 1.92s | `reaction` | Action / Hype Launch | Ability/grenade throw; Level start gag; Lobbed projectile | 1200 | 0.80 | `safe` | [`sounds/short/gaming/fire-in-the-hole-geometry-dash-52280__1.92s.mp3`](sounds/short/gaming/fire-in-the-hole-geometry-dash-52280__1.92s.mp3) |
| Get Out Meme | 8.45s | `impact` | Action / Kick, Ban & Eject | Player kicked/banned; Boundary rejection; Door-slam exit | 2000 | 0.80 | `safe` | [`sounds/long/reactions_voices/get-out-meme-91882__8.45s.mp3`](sounds/long/reactions_voices/get-out-meme-91882__8.45s.mp3) |
| I'll kick your butt in Smash Bros! | 12.29s | `reaction` | Action / Trash-Talk Taunt | Pre-fight intro; PvP taunt; Hype challenge | 2500 | 0.80 | `mature_language` | [`sounds/long/gaming/ill-kick-your-butt-in-smash-bros-69237__12.29s.mp3`](sounds/long/gaming/ill-kick-your-butt-in-smash-bros-69237__12.29s.mp3) |

### Alert (5)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| metal gear alert sound effect | 1.93s | `impact` | Alert / Enemy Spotted | Stealth detection; Sudden gaze/notice; Surprise plot twist | 800 | 0.80 | `safe` | [`sounds/short/alarms_notifications/metal-gear-alert-sound-effect-82026__1.93s.mp3`](sounds/short/alarms_notifications/metal-gear-alert-sound-effect-82026__1.93s.mp3) |
| Metal Gear Solid Alert Sound Effect | 1.93s | `impact` | Alert / Enemy Spotted | Stealth detection; Sudden gaze/notice; Surprise plot twist | 800 | 0.80 | `safe` | [`sounds/short/alarms_notifications/metal-gear-solid-alert-sound-effect-44011__1.93s.mp3`](sounds/short/alarms_notifications/metal-gear-solid-alert-sound-effect-44011__1.93s.mp3) |
| -999 Social Credit Siren | 6.30s | `buildup` | Alert / Warning & Boss Siren | Low-health/danger state; Stealth failure; Raid/emergency edit | 2500 | 0.65 | `safe` | [`sounds/long/alarms_notifications/999-social-credit-siren-82729__6.30s.mp3`](sounds/long/alarms_notifications/999-social-credit-siren-82729__6.30s.mp3) |
| Danger Siren Alarm | 6.30s | `buildup` | Alert / Warning & Boss Siren | Low-health/danger state; Stealth failure; Raid/emergency edit | 2500 | 0.65 | `safe` | [`sounds/long/alarms_notifications/danger-siren-alarm-69457__6.30s.mp3`](sounds/long/alarms_notifications/danger-siren-alarm-69457__6.30s.mp3) |
| danger alarm sound effect meme | 15.22s | `buildup` | Alert / Warning & Boss Siren | Low-health/danger state; Stealth failure; Raid/emergency edit | 2500 | 0.65 | `safe` | [`sounds/long/alarms_notifications/danger-alarm-sound-effect-meme-98361__15.22s.mp3`](sounds/long/alarms_notifications/danger-alarm-sound-effect-meme-98361__15.22s.mp3) |

### Transition (1)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| DJ Stop | 1.28s | `impact` | Transition / Record Scratch Halt | Freeze before mistake; Wait-what cut; Music stop for joke | 600 | 0.80 | `safe` | [`sounds/short/alarms_notifications/dj-stop-24379__1.28s.mp3`](sounds/short/alarms_notifications/dj-stop-24379__1.28s.mp3) |

### Impact (4)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| bing bing bing | 1.12s | `impact` | Impact / Cut & Transition | Scene cut; Hit punchline; Object impact | 500 | 0.65 | `safe` | [`sounds/short/impacts_transitions/bing-bing-bing-41584__1.12s.mp3`](sounds/short/impacts_transitions/bing-bing-bing-41584__1.12s.mp3) |
| Taco Bell BOOSTED | 1.96s | `impact` | Impact / Dramatic Bell Dong | Heavy roast punchline; Elimination gong; Dramatic stare | 1000 | 0.45 | `loud_boosted` | [`sounds/short/alarms_notifications/taco-bell-boosted-31744__1.96s.mp3`](sounds/short/alarms_notifications/taco-bell-boosted-31744__1.96s.mp3) |
| Old Church Bell Meme | 3.84s | `impact` | Impact / Dramatic Bell Dong | Heavy roast punchline; Elimination gong; Dramatic stare | 1000 | 0.80 | `safe` | [`sounds/short/alarms_notifications/old-church-bell-meme-49205__3.84s.mp3`](sounds/short/alarms_notifications/old-church-bell-meme-49205__3.84s.mp3) |
| Church Bells Meme | 5.04s | `impact` | Impact / Dramatic Bell Dong | Heavy roast punchline; Elimination gong; Dramatic stare | 1000 | 0.80 | `safe` | [`sounds/long/alarms_notifications/church-bells-meme-77069__5.04s.mp3`](sounds/long/alarms_notifications/church-bells-meme-77069__5.04s.mp3) |

### Suspense (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| dun dun dunnnnnnnn | 5.15s | `buildup` | Suspense / Dramatic Twist | Villain reveal; Clue discovered; Cliffhanger sting | 2500 | 0.65 | `safe` | [`sounds/long/impacts_transitions/dun-dun-dunnnnnnnn-68584__5.15s.mp3`](sounds/long/impacts_transitions/dun-dun-dunnnnnnnn-68584__5.15s.mp3) |
| Illuminati Confirmed Meme | 7.89s | `buildup` | Suspense / Tension Build-Up | Pre-reveal build; Conspiracy zoom; Before opening loot box | 3000 | 0.80 | `safe` | [`sounds/long/reactions_voices/illuminati-confirmed-meme-99730__7.89s.mp3`](sounds/long/reactions_voices/illuminati-confirmed-meme-99730__7.89s.mp3) |
| Cinemaitc Suspense Riser | 10.11s | `buildup` | Suspense / Tension Build-Up | Pre-reveal build; Conspiracy zoom; Before opening loot box | 3000 | 0.65 | `safe` | [`sounds/long/impacts_transitions/cinemaitc-suspense-riser-85776__10.11s.mp3`](sounds/long/impacts_transitions/cinemaitc-suspense-riser-85776__10.11s.mp3) |

### Horror (2)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Violin screech meme | 4.00s | `impact` | Horror / Jumpscare Sting | Enemy lunge; Cringe reveal; Horror cut | 1200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/violin-screech-meme-67456__4.00s.mp3`](sounds/short/impacts_transitions/violin-screech-meme-67456__4.00s.mp3) |
| fnaf2 ambience | 5.93s | `background` | Horror / Creepy Ambience | Dark hallway loop; Waiting for scare; Suspenseful pause | 4000 | 0.85 | `safe` | [`sounds/long/gaming/fnaf2-ambience-77794__5.93s.mp3`](sounds/long/gaming/fnaf2-ambience-77794__5.93s.mp3) |

### Chaos (19)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| horror scream high quality | 1.36s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/short/screams_chaos/horror-scream-high-quality-64681__1.36s.mp3`](sounds/short/screams_chaos/horror-scream-high-quality-64681__1.36s.mp3) |
| FAAAH | 1.96s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.65 | `safe` | [`sounds/short/screams_chaos/faaah-63455__1.96s.mp3`](sounds/short/screams_chaos/faaah-63455__1.96s.mp3) |
| Kaiden Scream | 2.19s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/short/screams_chaos/kaiden-scream-33600__2.19s.mp3`](sounds/short/screams_chaos/kaiden-scream-33600__2.19s.mp3) |
| FAHHHH loud | 2.32s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/short/screams_chaos/fahhhh-loud-6325__2.32s.mp3`](sounds/short/screams_chaos/fahhhh-loud-6325__2.32s.mp3) |
| FAHHHHHHHHH!!! | 2.61s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.65 | `safe` | [`sounds/short/screams_chaos/fahhhhhhhhh-75211__2.61s.mp3`](sounds/short/screams_chaos/fahhhhhhhhh-75211__2.61s.mp3) |
| Loud m0an meme | 3.19s | `reaction` | Chaos / Loud Reaction | Panic/rage moment; Loud stream redeem; Surprise fail | 2200 | 0.45 | `mature_language` | [`sounds/short/screams_chaos/loud-m0an-meme-5453__3.19s.mp3`](sounds/short/screams_chaos/loud-m0an-meme-5453__3.19s.mp3) |
| nuagghhhh scream | 3.55s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/short/screams_chaos/nuagghhhh-scream-41566__3.55s.mp3`](sounds/short/screams_chaos/nuagghhhh-scream-41566__3.55s.mp3) |
| Man shut your- *FLASHBANG* | 5.30s | `impact` | Chaos / Blind & Flash Gag | Screen-white flash; Stun grenade; Loud surprise edit | 2000 | 0.45 | `loud_boosted` | [`sounds/long/impacts_transitions/man-shut-your-flashbang-80589__5.30s.mp3`](sounds/long/impacts_transitions/man-shut-your-flashbang-80589__5.30s.mp3) |
| PEGA O JACK ESTOURADO | 8.22s | `reaction` | Chaos / Loud Reaction | Panic/rage moment; Loud stream redeem; Surprise fail | 2200 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/pega-o-jack-estourado-81725__8.22s.mp3`](sounds/long/screams_chaos/pega-o-jack-estourado-81725__8.22s.mp3) |
| MICHAEL DONT LEAVE ME HERE | 8.46s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.65 | `safe` | [`sounds/long/screams_chaos/michael-dont-leave-me-here-42269__8.46s.mp3`](sounds/long/screams_chaos/michael-dont-leave-me-here-42269__8.46s.mp3) |
| AUUGHHH | 9.51s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.65 | `safe` | [`sounds/long/screams_chaos/auughhh-79002__9.51s.mp3`](sounds/long/screams_chaos/auughhh-79002__9.51s.mp3) |
| Lobotomy Sound Effect | 10.30s | `background` | Chaos / Brainrot Glitch | Absurd fever-dream edit; Overload screen; Sanity-drop effect | 3500 | 0.65 | `safe` | [`sounds/long/impacts_transitions/lobotomy-sound-effect-98475__10.30s.mp3`](sounds/long/impacts_transitions/lobotomy-sound-effect-98475__10.30s.mp3) |
| man screaming bass boosted | 10.79s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/man-screaming-bass-boosted-49117__10.79s.mp3`](sounds/long/screams_chaos/man-screaming-bass-boosted-49117__10.79s.mp3) |
| man screaming | 11.08s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/man-screaming-71960__11.08s.mp3`](sounds/long/screams_chaos/man-screaming-71960__11.08s.mp3) |
| Chicken tree scream | 12.04s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/chicken-tree-scream-26381__12.04s.mp3`](sounds/long/screams_chaos/chicken-tree-scream-26381__12.04s.mp3) |
| TIKI TIKI BOOSTED LOUD ASF | 13.14s | `reaction` | Chaos / Loud Reaction | Panic/rage moment; Loud stream redeem; Surprise fail | 2200 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/tiki-tiki-boosted-loud-asf-82300__13.14s.mp3`](sounds/long/screams_chaos/tiki-tiki-boosted-loud-asf-82300__13.14s.mp3) |
| peppa pig BOOSTED | 15.14s | `reaction` | Chaos / Loud Reaction | Panic/rage moment; Loud stream redeem; Surprise fail | 2200 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/peppa-pig-boosted-11061__15.14s.mp3`](sounds/long/screams_chaos/peppa-pig-boosted-11061__15.14s.mp3) |
| Ayyy ayyy ayyy scream | 17.27s | `reaction` | Chaos / Panic & Scream | Fall-off-map scream; Jumpscare panic; Rage-quit clip | 1800 | 0.45 | `loud_boosted` | [`sounds/long/screams_chaos/ayyy-ayyy-ayyy-scream-30969__17.27s.mp3`](sounds/long/screams_chaos/ayyy-ayyy-ayyy-scream-30969__17.27s.mp3) |
| Gah Dayum Flashbang (long) | 21.58s | `impact` | Chaos / Blind & Flash Gag | Screen-white flash; Stun grenade; Loud surprise edit | 2000 | 0.45 | `loud_boosted` | [`sounds/long/impacts_transitions/gah-dayum-flashbang-long-32975__21.58s.mp3`](sounds/long/impacts_transitions/gah-dayum-flashbang-long-32975__21.58s.mp3) |

### Game (7)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| OG Roblox Death sound effect (uhh, oof) | 0.58s | `reaction` | Game / Quick Death (Oof) | Player/enemy death; Small bump fail; Instant reset | 300 | 0.80 | `safe` | [`sounds/short/gaming/og-roblox-death-sound-effect-uhh-oof-78522__0.58s.mp3`](sounds/short/gaming/og-roblox-death-sound-effect-uhh-oof-78522__0.58s.mp3) |
| Death sound (Fortnite) | 1.01s | `reaction` | Game / Elimination & Death | Player eliminated; KO screen; Quick fail | 500 | 0.80 | `safe` | [`sounds/short/gaming/death-sound-fortnite-13941__1.01s.mp3`](sounds/short/gaming/death-sound-fortnite-13941__1.01s.mp3) |
| fortnite death sound BOOSTED | 1.01s | `reaction` | Game / Elimination & Death | Player eliminated; KO screen; Quick fail | 500 | 0.45 | `loud_boosted` | [`sounds/short/gaming/fortnite-death-sound-boosted-93857__1.01s.mp3`](sounds/short/gaming/fortnite-death-sound-boosted-93857__1.01s.mp3) |
| LEGO DIE | 1.70s | `reaction` | Game / Comedic Death Shatter | Crumble death; Defeat gag; Restart prompt | 600 | 0.80 | `safe` | [`sounds/short/gaming/lego-die-98200__1.70s.mp3`](sounds/short/gaming/lego-die-98200__1.70s.mp3) |
| Goofy Ahh Car Horn | 3.06s | `reaction` | Game / Quick Death (Oof) | Player/enemy death; Small bump fail; Instant reset | 300 | 0.65 | `safe` | [`sounds/short/impacts_transitions/goofy-ahh-car-horn-41395__3.06s.mp3`](sounds/short/impacts_transitions/goofy-ahh-car-horn-41395__3.06s.mp3) |
| Among Us role reveal sound | 4.62s | `buildup` | Game / Role Reveal & Start | Round/match start; Secret role reveal; Impostor suspicion | 2500 | 0.80 | `safe` | [`sounds/short/gaming/among-us-role-reveal-sound-34956__4.62s.mp3`](sounds/short/gaming/among-us-role-reveal-sound-34956__4.62s.mp3) |
| Divine steal an egg | 4.94s | `reaction` | Game / Meme Reference SFX | Easter egg trigger; Bonus gag; Retro game nod | 1500 | 0.80 | `safe` | [`sounds/short/gaming/divine-steal-an-egg-16737__4.94s.mp3`](sounds/short/gaming/divine-steal-an-egg-16737__4.94s.mp3) |

### Movement (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Bongo Run (SFX) | 1.70s | `reaction` | Movement / Cartoon Footsteps | Sneaky walk; Fast scamper; Tip-toe comedy | 400 | 0.80 | `safe` | [`sounds/short/animals_cartoon/bongo-run-sfx-43340__1.70s.mp3`](sounds/short/animals_cartoon/bongo-run-sfx-43340__1.70s.mp3) |
| Cartoon Mr. Krab Walking | 2.93s | `reaction` | Movement / Cartoon Footsteps | Sneaky walk; Fast scamper; Tip-toe comedy | 400 | 0.80 | `safe` | [`sounds/short/animals_cartoon/cartoon-mr-krab-walking-54475__2.93s.mp3`](sounds/short/animals_cartoon/cartoon-mr-krab-walking-54475__2.93s.mp3) |
| squidward walk effect | 3.53s | `reaction` | Movement / Cartoon Footsteps | Sneaky walk; Fast scamper; Tip-toe comedy | 400 | 0.80 | `safe` | [`sounds/short/animals_cartoon/squidward-walk-effect-39222__3.53s.mp3`](sounds/short/animals_cartoon/squidward-walk-effect-39222__3.53s.mp3) |

### Animal (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| meowrgh | 1.24s | `reaction` | Animal / Cat Meme Reaction | Cute/mischief event; Pet interaction; Loopable cat gag | 1200 | 0.80 | `safe` | [`sounds/short/animals_cartoon/meowrgh-89411__1.24s.mp3`](sounds/short/animals_cartoon/meowrgh-89411__1.24s.mp3) |
| oiia oiia Sound | 5.72s | `reaction` | Animal / Cat Meme Reaction | Cute/mischief event; Pet interaction; Loopable cat gag | 1200 | 0.80 | `safe` | [`sounds/long/animals_cartoon/oiia-oiia-sound-92058__5.72s.mp3`](sounds/long/animals_cartoon/oiia-oiia-sound-92058__5.72s.mp3) |
| Mu hehehe cat meme | 10.95s | `reaction` | Animal / Cat Meme Reaction | Cute/mischief event; Pet interaction; Loopable cat gag | 1200 | 0.80 | `safe` | [`sounds/long/laughs_crying/mu-hehehe-cat-meme-68900__10.95s.mp3`](sounds/long/laughs_crying/mu-hehehe-cat-meme-68900__10.95s.mp3) |

### Comedy (16)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Duck Sound Meme | 0.21s | `ui` | Comedy / Squeaky Quack | Cute/silly tap; Mini fail; Rubber-duck bonk | 250 | 0.80 | `safe` | [`sounds/short/animals_cartoon/duck-sound-meme-96975__0.21s.mp3`](sounds/short/animals_cartoon/duck-sound-meme-96975__0.21s.mp3) |
| Duck toy sound | 0.96s | `ui` | Comedy / Squeaky Quack | Cute/silly tap; Mini fail; Rubber-duck bonk | 250 | 0.80 | `safe` | [`sounds/short/animals_cartoon/duck-toy-sound-18073__0.96s.mp3`](sounds/short/animals_cartoon/duck-toy-sound-18073__0.96s.mp3) |
| bark&fart | 1.25s | `reaction` | Comedy / Slapstick Fail | Embarrassing miss; Chair/sit gag; Goofy prank | 600 | 0.65 | `mature_language` | [`sounds/short/impacts_transitions/bark-fart-38489__1.25s.mp3`](sounds/short/impacts_transitions/bark-fart-38489__1.25s.mp3) |
| Awkward Moment | 1.49s | `awkward_pause` | Comedy / Awkward Sting | Cringe pause; Social fumble; Awkward look | 2000 | 0.85 | `safe` | [`sounds/short/laughs_crying/awkward-moment-64361__1.49s.mp3`](sounds/short/laughs_crying/awkward-moment-64361__1.49s.mp3) |
| Risadinha de ladrão | 1.78s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.85 | `safe` | [`sounds/short/laughs_crying/risadinha-de-ladrao-8117__1.78s.mp3`](sounds/short/laughs_crying/risadinha-de-ladrao-8117__1.78s.mp3) |
| Fart Meme Sound | 1.96s | `reaction` | Comedy / Slapstick Fail | Embarrassing miss; Chair/sit gag; Goofy prank | 600 | 0.65 | `mature_language` | [`sounds/short/impacts_transitions/fart-meme-sound-46799__1.96s.mp3`](sounds/short/impacts_transitions/fart-meme-sound-46799__1.96s.mp3) |
| Rizzbot laugh | 2.40s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/short/laughs_crying/rizzbot-laugh-66507__2.40s.mp3`](sounds/short/laughs_crying/rizzbot-laugh-66507__2.40s.mp3) |
| metal pipe fall meme | 3.21s | `impact` | Comedy / Unexpected Drop | Random loud fail; Object clatter; Deadpan absurdist edit | 1200 | 0.65 | `safe` | [`sounds/short/impacts_transitions/metal-pipe-fall-meme-44856__3.21s.mp3`](sounds/short/impacts_transitions/metal-pipe-fall-meme-44856__3.21s.mp3) |
| Mi bombo with fart | 3.42s | `reaction` | Comedy / Slapstick Fail | Embarrassing miss; Chair/sit gag; Goofy prank | 600 | 0.65 | `mature_language` | [`sounds/short/impacts_transitions/mi-bombo-with-fart-17009__3.42s.mp3`](sounds/short/impacts_transitions/mi-bombo-with-fart-17009__3.42s.mp3) |
| cat laugh meme 1 | 3.63s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/short/laughs_crying/cat-laugh-meme-1-15761__3.63s.mp3`](sounds/short/laughs_crying/cat-laugh-meme-1-15761__3.63s.mp3) |
| Awkward silence crickets chirping meme | 4.23s | `awkward_pause` | Comedy / Awkward Silence | Bad joke dead-air; No-response chat; Awkward stare | 2500 | 0.65 | `safe` | [`sounds/short/impacts_transitions/awkward-silence-crickets-chirping-meme-64000__4.23s.mp3`](sounds/short/impacts_transitions/awkward-silence-crickets-chirping-meme-64000__4.23s.mp3) |
| HAha funny laugh | 5.59s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/haha-funny-laugh-93061__5.59s.mp3`](sounds/long/laughs_crying/haha-funny-laugh-93061__5.59s.mp3) |
| Indian Guy Meme Laugh | 5.59s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/long/indian_desi/indian-guy-meme-laugh-32271__5.59s.mp3`](sounds/long/indian_desi/indian-guy-meme-laugh-32271__5.59s.mp3) |
| baby laughing meme | 6.64s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/baby-laughing-meme-56428__6.64s.mp3`](sounds/long/laughs_crying/baby-laughing-meme-56428__6.64s.mp3) |
| Le fart de Simon | 7.86s | `reaction` | Comedy / Slapstick Fail | Embarrassing miss; Chair/sit gag; Goofy prank | 600 | 0.65 | `mature_language` | [`sounds/long/impacts_transitions/le-fart-de-simon-67307__7.86s.mp3`](sounds/long/impacts_transitions/le-fart-de-simon-67307__7.86s.mp3) |
| Laughing dog meme | 9.87s | `reaction` | Comedy / Mocking or Joyful Laugh | Taunt on player fail; Trolling opponent; Punchline tail | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/laughing-dog-meme-78821__9.87s.mp3`](sounds/long/laughs_crying/laughing-dog-meme-78821__9.87s.mp3) |

### Fail (6)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Emotional Damage Meme | 3.37s | `impact` | Fail / Brutal Roast Hit | Critical defeat; Heavy roast punchline; Self-own fail | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/emotional-damage-meme-74555__3.37s.mp3`](sounds/short/reactions_voices/emotional-damage-meme-74555__3.37s.mp3) |
| sponge bob sad | 3.41s | `outro` | Fail / Emotional Game Over | Sad defeat screen; Missed goal/combo; Melancholic flashback | 3000 | 0.85 | `safe` | [`sounds/short/animals_cartoon/sponge-bob-sad-22309__3.41s.mp3`](sounds/short/animals_cartoon/sponge-bob-sad-22309__3.41s.mp3) |
| meme violin (sad violin) | 4.60s | `outro` | Fail / Emotional Game Over | Sad defeat screen; Missed goal/combo; Melancholic flashback | 3000 | 0.85 | `safe` | [`sounds/short/laughs_crying/meme-violin-sad-violin-1460__4.60s.mp3`](sounds/short/laughs_crying/meme-violin-sad-violin-1460__4.60s.mp3) |
| crying meme | 7.39s | `reaction` | Fail / Dramatic Cry | Major loss; Whiny defeat; Sad comedy moment | 2500 | 0.80 | `safe` | [`sounds/long/laughs_crying/crying-meme-80148__7.39s.mp3`](sounds/long/laughs_crying/crying-meme-80148__7.39s.mp3) |
| ITS JUST A BURNING MEMORY | 16.51s | `outro` | Fail / Emotional Game Over | Sad defeat screen; Missed goal/combo; Melancholic flashback | 3000 | 0.85 | `safe` | [`sounds/long/laughs_crying/its-just-a-burning-memory-9475__16.51s.mp3`](sounds/long/laughs_crying/its-just-a-burning-memory-9475__16.51s.mp3) |
| Sad Hamster Violin Meme | 18.65s | `outro` | Fail / Emotional Game Over | Sad defeat screen; Missed goal/combo; Melancholic flashback | 3000 | 0.85 | `safe` | [`sounds/long/laughs_crying/sad-hamster-violin-meme-71037__18.65s.mp3`](sounds/long/laughs_crying/sad-hamster-violin-meme-71037__18.65s.mp3) |

### Reaction (26)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| HUH? Cat meme | 0.30s | `reaction` | Reaction / Confused Huh? | Unexpected glitch; Player confusion; Dialogue misunderstanding | 800 | 0.80 | `safe` | [`sounds/short/animals_cartoon/huh-cat-meme-88154__0.30s.mp3`](sounds/short/animals_cartoon/huh-cat-meme-88154__0.30s.mp3) |
| NO, Meme | 0.42s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/no-meme-85618__0.42s.mp3`](sounds/short/reactions_voices/no-meme-85618__0.42s.mp3) |
| asian meme huh? | 0.67s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/asian-meme-huh-49043__0.67s.mp3`](sounds/short/reactions_voices/asian-meme-huh-49043__0.67s.mp3) |
| Huss Huss Huss (prime quality) | 0.76s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/huss-huss-huss-prime-quality-4789__0.76s.mp3`](sounds/short/reactions_voices/huss-huss-huss-prime-quality-4789__0.76s.mp3) |
| BRUH sound effect! | 0.86s | `reaction` | Reaction / Deadpan Fail | Obvious blunder; Teammate miss; Dry humor beat | 1200 | 0.80 | `safe` | [`sounds/short/reactions_voices/bruh-sound-effect-26614__0.86s.mp3`](sounds/short/reactions_voices/bruh-sound-effect-26614__0.86s.mp3) |
| OK - Même | 0.99s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/ok-meme-79976__0.99s.mp3`](sounds/short/reactions_voices/ok-meme-79976__0.99s.mp3) |
| what da dog doin | 1.28s | `reaction` | Reaction / Random Animal Gag | Unexpected NPC action; Casual goof; Stream soundboard | 1500 | 0.80 | `safe` | [`sounds/short/animals_cartoon/what-da-dog-doin-35890__1.28s.mp3`](sounds/short/animals_cartoon/what-da-dog-doin-35890__1.28s.mp3) |
| Dwayne Rock Johnson Eyebrow raise meme | 1.31s | `impact` | Reaction / Suspicious Stare | Double-take zoom; Sus dialogue; Deadpan camera push | 1200 | 0.80 | `safe` | [`sounds/short/reactions_voices/dwayne-rock-johnson-eyebrow-raise-meme-42866__1.31s.mp3`](sounds/short/reactions_voices/dwayne-rock-johnson-eyebrow-raise-meme-42866__1.31s.mp3) |
| Shocked sound | 1.46s | `impact` | Reaction / Sudden Shock | Plot twist reveal; Jumpscare sting; Unexpected drop | 1000 | 0.65 | `safe` | [`sounds/short/impacts_transitions/shocked-sound-37548__1.46s.mp3`](sounds/short/impacts_transitions/shocked-sound-37548__1.46s.mp3) |
| Hush hush hush | 1.49s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.85 | `safe` | [`sounds/short/reactions_voices/hush-hush-hush-27022__1.49s.mp3`](sounds/short/reactions_voices/hush-hush-hush-27022__1.49s.mp3) |
| I got this meme sound | 1.57s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/i-got-this-meme-sound-6982__1.57s.mp3`](sounds/short/reactions_voices/i-got-this-meme-sound-6982__1.57s.mp3) |
| 'What'meme | 1.62s | `reaction` | Reaction / Confusion | Glitch/bug moment; Impossible shot; Absurd NPC behavior | 1500 | 0.80 | `safe` | [`sounds/short/reactions_voices/whatmeme-95954__1.62s.mp3`](sounds/short/reactions_voices/whatmeme-95954__1.62s.mp3) |
| Oh My God Meme | 1.67s | `reaction` | Reaction / Disbelief | Crazy clutch/fail; Plot surprise; Wild drop | 1500 | 0.80 | `safe` | [`sounds/short/reactions_voices/oh-my-god-meme-88573__1.67s.mp3`](sounds/short/reactions_voices/oh-my-god-meme-88573__1.67s.mp3) |
| Meme | 2.95s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/meme__2.95s.mp3`](sounds/short/reactions_voices/meme__2.95s.mp3) |
| Oh shit! Not good meme for using | 3.03s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `mature_language` | [`sounds/short/reactions_voices/oh-shit-not-good-meme-for-using-55654__3.03s.mp3`](sounds/short/reactions_voices/oh-shit-not-good-meme-for-using-55654__3.03s.mp3) |
| THE ROOOOOOOK | 3.34s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/the-roooooook-73333__3.34s.mp3`](sounds/short/reactions_voices/the-roooooook-73333__3.34s.mp3) |
| aww so cute ishowspeed | 3.84s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/aww-so-cute-ishowspeed-27771__3.84s.mp3`](sounds/short/reactions_voices/aww-so-cute-ishowspeed-27771__3.84s.mp3) |
| Arrogante Neymar | 4.83s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/short/reactions_voices/arrogante-neymar-13258__4.83s.mp3`](sounds/short/reactions_voices/arrogante-neymar-13258__4.83s.mp3) |
| What The Hell Meme Sound Effect | 7.68s | `reaction` | Reaction / Confusion | Glitch/bug moment; Impossible shot; Absurd NPC behavior | 1500 | 0.80 | `safe` | [`sounds/long/reactions_voices/what-the-hell-meme-sound-effect-95969__7.68s.mp3`](sounds/long/reactions_voices/what-the-hell-meme-sound-effect-95969__7.68s.mp3) |
| Ayooogima | 8.36s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/long/reactions_voices/ayooogima-91567__8.36s.mp3`](sounds/long/reactions_voices/ayooogima-91567__8.36s.mp3) |
| 'What' Bottom Text Meme (Sanctuary Guardian) - S | 9.04s | `reaction` | Reaction / Confused Freeze Frame | Caption freeze-frame; Wait-a-second twist; Brain-broken gag | 3000 | 0.80 | `safe` | [`sounds/long/gaming/what-bottom-text-meme-sanctuary-guardian-s-24591__9.04s.mp3`](sounds/long/gaming/what-bottom-text-meme-sanctuary-guardian-s-24591__9.04s.mp3) |
| Talking Speak Gibberish 00001 | 9.36s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/long/reactions_voices/talking-speak-gibberish-00001-64959__9.36s.mp3`](sounds/long/reactions_voices/talking-speak-gibberish-00001-64959__9.36s.mp3) |
| Meme mp3 | 10.22s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/long/reactions_voices/meme-mp3-37545__10.22s.mp3`](sounds/long/reactions_voices/meme-mp3-37545__10.22s.mp3) |
| omg bruh oh hell nah | 10.45s | `reaction` | Reaction / Deadpan Fail | Obvious blunder; Teammate miss; Dry humor beat | 1200 | 0.80 | `safe` | [`sounds/long/reactions_voices/omg-bruh-oh-hell-nah-1993__10.45s.mp3`](sounds/long/reactions_voices/omg-bruh-oh-hell-nah-1993__10.45s.mp3) |
| Dexter meme | 10.71s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/long/reactions_voices/dexter-meme-26140__10.71s.mp3`](sounds/long/reactions_voices/dexter-meme-26140__10.71s.mp3) |
| yohohoho niche | 11.99s | `reaction` | Reaction / Voice Punchline | Reaction overlay; Fail/win commentary; Dialogue gag | 1800 | 0.80 | `safe` | [`sounds/long/reactions_voices/yohohoho-niche-62610__11.99s.mp3`](sounds/long/reactions_voices/yohohoho-niche-62610__11.99s.mp3) |

### Indian Desi (17)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Aayein Meme | 0.65s | `reaction` | Indian Desi / Confused What? | Silly mistake/answer; Indian quiz fail; Wait-what reaction | 1000 | 0.80 | `safe` | [`sounds/short/indian_desi/aayein-meme-98363__0.65s.mp3`](sounds/short/indian_desi/aayein-meme-98363__0.65s.mp3) |
| Are baap re yaad aya | 1.75s | `reaction` | Indian Desi / Sudden Realization | Forgot something gag; Shocked discovery; Oh-no moment | 1500 | 0.80 | `safe` | [`sounds/short/indian_desi/are-baap-re-yaad-aya-20126__1.75s.mp3`](sounds/short/indian_desi/are-baap-re-yaad-aya-20126__1.75s.mp3) |
| Koun hai re | 1.75s | `reaction` | Indian Desi / Entry Confrontation | Stranger spotted; Who-did-that moment; PvP challenge | 1500 | 0.80 | `safe` | [`sounds/short/indian_desi/koun-hai-re-15505__1.75s.mp3`](sounds/short/indian_desi/koun-hai-re-15505__1.75s.mp3) |
| masti dekho bc, CID dubbing | 1.85s | `reaction` | Indian Desi / Detective / Roast | Caught-in-the-act gag; Mystery spoof; Friend roast | 2500 | 0.80 | `mature_language` | [`sounds/short/indian_desi/masti-dekho-bc-cid-dubbing-5688__1.85s.mp3`](sounds/short/indian_desi/masti-dekho-bc-cid-dubbing-5688__1.85s.mp3) |
| amanul | 2.62s | `reaction` | Indian Desi / Dialogue Meme | Desi comedy edit; Stream redeem; Cultural Easter egg | 2500 | 0.80 | `safe` | [`sounds/short/indian_desi/amanul-43094__2.62s.mp3`](sounds/short/indian_desi/amanul-43094__2.62s.mp3) |
| iss sajjan ko kya takleef hai bhai | 3.05s | `reaction` | Indian Desi / Roast Question | Confused teammate fail; Why-are-you-like-this edit; Roast card | 2000 | 0.80 | `safe` | [`sounds/short/indian_desi/iss-sajjan-ko-kya-takleef-hai-bhai-9548__3.05s.mp3`](sounds/short/indian_desi/iss-sajjan-ko-kya-takleef-hai-bhai-9548__3.05s.mp3) |
| Indian Chappal ATTACK SCREAM! Sound Byte | 4.62s | `impact` | Indian Desi / Slapstick Attack | Flying-slipper weapon; Mom-rage joke; Melee attack | 1500 | 0.45 | `loud_boosted` | [`sounds/short/indian_desi/indian-chappal-attack-scream-sound-byte-84039__4.62s.mp3`](sounds/short/indian_desi/indian-chappal-attack-scream-sound-byte-84039__4.62s.mp3) |
| Tmkc Mahavirwa wala | 5.56s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `mature_language` | [`sounds/long/indian_desi/tmkc-mahavirwa-wala-99742__5.56s.mp3`](sounds/long/indian_desi/tmkc-mahavirwa-wala-99742__5.56s.mp3) |
| Beta Rok Re Meme | 6.16s | `reaction` | Indian Desi / Warning / Hold Up | Stop-right-there gag; Chasing runner; Friend warning | 2500 | 0.80 | `safe` | [`sounds/long/indian_desi/beta-rok-re-meme-70895__6.16s.mp3`](sounds/long/indian_desi/beta-rok-re-meme-70895__6.16s.mp3) |
| Meri jung Emotional | 9.61s | `outro` | Indian Desi / Emotional Flashback | Overdramatic loss; Betrayal scene; Emotional edit | 3500 | 0.80 | `safe` | [`sounds/long/indian_desi/meri-jung-emotional-42250__9.61s.mp3`](sounds/long/indian_desi/meri-jung-emotional-42250__9.61s.mp3) |
| Maatari oo bhai | 9.98s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `safe` | [`sounds/long/indian_desi/maatari-oo-bhai-65853__9.98s.mp3`](sounds/long/indian_desi/maatari-oo-bhai-65853__9.98s.mp3) |
| Chalti Firti Cocaine ... | 10.53s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `mature_language` | [`sounds/long/indian_desi/chalti-firti-cocaine-88830__10.53s.mp3`](sounds/long/indian_desi/chalti-firti-cocaine-88830__10.53s.mp3) |
| Shah Rukh Khan | 12.46s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `safe` | [`sounds/long/indian_desi/shah-rukh-khan-7895__12.46s.mp3`](sounds/long/indian_desi/shah-rukh-khan-7895__12.46s.mp3) |
| Chodu CID (Pakad le) | 13.13s | `reaction` | Indian Desi / Detective / Roast | Caught-in-the-act gag; Mystery spoof; Friend roast | 2500 | 0.80 | `mature_language` | [`sounds/long/indian_desi/chodu-cid-pakad-le-38891__13.13s.mp3`](sounds/long/indian_desi/chodu-cid-pakad-le-38891__13.13s.mp3) |
| Mistri man jao | 16.92s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `safe` | [`sounds/long/indian_desi/mistri-man-jao-1202__16.92s.mp3`](sounds/long/indian_desi/mistri-man-jao-1202__16.92s.mp3) |
| ! tunak tunak tun indian meme song | 17.84s | `outro` | Indian Desi / Celebration Music | Festival/victory dance; Desi meme hype; Party lobby | 5000 | 0.80 | `safe` | [`sounds/long/indian_desi/tunak-tunak-tun-indian-meme-song-76025__17.84s.mp3`](sounds/long/indian_desi/tunak-tunak-tun-indian-meme-song-76025__17.84s.mp3) |
| Attention customers indian guy | 23.46s | `reaction` | Indian Desi / Dialogue & Stream Redeem | Desi stream redeem; Comedy skit cut; Voice-line gag | 3000 | 0.80 | `safe` | [`sounds/long/indian_desi/attention-customers-indian-guy-37932__23.46s.mp3`](sounds/long/indian_desi/attention-customers-indian-guy-37932__23.46s.mp3) |

### Social (2)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| blush (rizz) sound effect | 1.93s | `reaction` | Social / Charm & Smooth Move | Flirt/charisma check; Stylish dodge; Smooth win | 1500 | 0.80 | `safe` | [`sounds/short/reactions_voices/blush-rizz-sound-effect-74091__1.93s.mp3`](sounds/short/reactions_voices/blush-rizz-sound-effect-74091__1.93s.mp3) |
| 67 on a merry rizzmass!!! | 8.74s | `reaction` | Social / Charm & Smooth Move | Flirt/charisma check; Stylish dodge; Smooth win | 1500 | 0.80 | `safe` | [`sounds/long/reactions_voices/67-on-a-merry-rizzmass-19626__8.74s.mp3`](sounds/long/reactions_voices/67-on-a-merry-rizzmass-19626__8.74s.mp3) |

### Reward (7)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Lets Go Meme | 0.62s | `outro` | Reward / Win & Celebration | Level clear; Loot/jackpot win; Hype kickoff | 2000 | 0.80 | `safe` | [`sounds/short/reactions_voices/lets-go-meme-62068__0.62s.mp3`](sounds/short/reactions_voices/lets-go-meme-62068__0.62s.mp3) |
| "Wow!" (anime voice accent) | 2.37s | `reaction` | Reward / Admiration & Sparkle | Rare item unlock; Cute animation; Impressed reaction | 1200 | 0.80 | `safe` | [`sounds/short/reactions_voices/wow-anime-voice-accent-54170__2.37s.mp3`](sounds/short/reactions_voices/wow-anime-voice-accent-54170__2.37s.mp3) |
| Wow Anime meme | 4.23s | `reaction` | Reward / Admiration & Sparkle | Rare item unlock; Cute animation; Impressed reaction | 1200 | 0.80 | `safe` | [`sounds/short/reactions_voices/wow-anime-meme-55752__4.23s.mp3`](sounds/short/reactions_voices/wow-anime-meme-55752__4.23s.mp3) |
| YAAAYY CHILDREN!!!! | 7.13s | `outro` | Reward / Win & Celebration | Level clear; Loot/jackpot win; Hype kickoff | 2000 | 0.80 | `safe` | [`sounds/long/reactions_voices/yaaayy-children-34718__7.13s.mp3`](sounds/long/reactions_voices/yaaayy-children-34718__7.13s.mp3) |
| Okay let’s go | 7.97s | `outro` | Reward / Win & Celebration | Level clear; Loot/jackpot win; Hype kickoff | 2000 | 0.80 | `safe` | [`sounds/long/reactions_voices/okay-lets-go-99131__7.97s.mp3`](sounds/long/reactions_voices/okay-lets-go-99131__7.97s.mp3) |
| Anime ahh extended version | 15.31s | `reaction` | Reward / Admiration & Sparkle | Rare item unlock; Cute animation; Impressed reaction | 1200 | 0.80 | `safe` | [`sounds/long/reactions_voices/anime-ahh-extended-version-16007__15.31s.mp3`](sounds/long/reactions_voices/anime-ahh-extended-version-16007__15.31s.mp3) |
| I JUST HIT THE JACKPOT! | 16.98s | `outro` | Reward / Win & Celebration | Level clear; Loot/jackpot win; Hype kickoff | 2000 | 0.80 | `safe` | [`sounds/long/reactions_voices/i-just-hit-the-jackpot-95612__16.98s.mp3`](sounds/long/reactions_voices/i-just-hit-the-jackpot-95612__16.98s.mp3) |

### Chase (2)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| RUN vine | 8.28s | `chase` | Chase / Sudden Escape | Run-away cutscene; Boss spawn chase; Speed-boost sprint | 3500 | 0.80 | `safe` | [`sounds/long/reactions_voices/run-vine__8.28s.mp3`](sounds/long/reactions_voices/run-vine__8.28s.mp3) |
| Run Meme | 10.29s | `chase` | Chase / Sudden Escape | Run-away cutscene; Boss spawn chase; Speed-boost sprint | 3500 | 0.80 | `safe` | [`sounds/long/reactions_voices/run-meme-91960__10.29s.mp3`](sounds/long/reactions_voices/run-meme-91960__10.29s.mp3) |

### Ending (1)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| outro song | 18.70s | `outro` | Ending / Victory & Credits | Episode/match outro; Epic win screen; End card | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/outro-song-77850__18.70s.mp3`](sounds/long/music_phonk_remix/outro-song-77850__18.70s.mp3) |

### Music (31)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Bad to the Bone Meme | 2.56s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/short/music_phonk_remix/bad-to-the-bone-meme-22189__2.56s.mp3`](sounds/short/music_phonk_remix/bad-to-the-bone-meme-22189__2.56s.mp3) |
| I Lоve You Baby | 3.74s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/short/music_phonk_remix/i-love-you-baby-24338__3.74s.mp3`](sounds/short/music_phonk_remix/i-love-you-baby-24338__3.74s.mp3) |
| gmi2 piano | 3.87s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.85 | `safe` | [`sounds/short/music_phonk_remix/gmi2-piano-29583__3.87s.mp3`](sounds/short/music_phonk_remix/gmi2-piano-29583__3.87s.mp3) |
| oi oi oe oi a eye eye | 5.18s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/oi-oi-oe-oi-a-eye-eye-71473__5.18s.mp3`](sounds/long/music_phonk_remix/oi-oi-oe-oi-a-eye-eye-71473__5.18s.mp3) |
| Meme ah ah pt1 | 5.72s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/meme-ah-ah-pt1-76403__5.72s.mp3`](sounds/long/music_phonk_remix/meme-ah-ah-pt1-76403__5.72s.mp3) |
| BYE BYE! ~ Lumi Athena SFX | 7.32s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/bye-bye-lumi-athena-sfx-89756__7.32s.mp3`](sounds/long/music_phonk_remix/bye-bye-lumi-athena-sfx-89756__7.32s.mp3) |
| WIDE PUTIN MEME | 7.39s | `outro` | Music / Boss Walk & Flex | Slow-mo strut; Overpowered entry; Victory walk | 4000 | 0.80 | `safe` | [`sounds/long/gaming/wide-putin-meme-6467__7.39s.mp3`](sounds/long/gaming/wide-putin-meme-6467__7.39s.mp3) |
| Chinese Meme Song | 7.92s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/chinese-meme-song-47857__7.92s.mp3`](sounds/long/music_phonk_remix/chinese-meme-song-47857__7.92s.mp3) |
| Sexy meme song | 9.69s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `mature_language` | [`sounds/long/music_phonk_remix/sexy-meme-song-77051__9.69s.mp3`](sounds/long/music_phonk_remix/sexy-meme-song-77051__9.69s.mp3) |
| jojo - ayayay | 10.27s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/jojo-ayayay-40739__10.27s.mp3`](sounds/long/music_phonk_remix/jojo-ayayay-40739__10.27s.mp3) |
| Ocean meme | 10.95s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/ocean-meme-81622__10.95s.mp3`](sounds/long/music_phonk_remix/ocean-meme-81622__10.95s.mp3) |
| Ola ola pasa pasa Funk | 13.45s | `outro` | Music / Hype Montage Drop | Killstreak edit; Drift/racing hype; Sigma slow-mo | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/ola-ola-pasa-pasa-funk-30591__13.45s.mp3`](sounds/long/music_phonk_remix/ola-ola-pasa-pasa-funk-30591__13.45s.mp3) |
| French meme song | 14.60s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/french-meme-song-55813__14.60s.mp3`](sounds/long/music_phonk_remix/french-meme-song-55813__14.60s.mp3) |
| Gutenmorgen Sonnenschein | 14.69s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/gutenmorgen-sonnenschein-53596__14.69s.mp3`](sounds/long/music_phonk_remix/gutenmorgen-sonnenschein-53596__14.69s.mp3) |
| Эй приятель, ты что совсем тупой Ремикс | 14.86s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/ei-priiatel-ty-chto-sovsem-tupoi-remiks-99573__14.86s.mp3`](sounds/long/music_phonk_remix/ei-priiatel-ty-chto-sovsem-tupoi-remiks-99573__14.86s.mp3) |
| Baby laugh phonk jersey | 15.07s | `outro` | Music / Hype Montage Drop | Killstreak edit; Drift/racing hype; Sigma slow-mo | 5000 | 0.65 | `safe` | [`sounds/long/laughs_crying/baby-laugh-phonk-jersey-92466__15.07s.mp3`](sounds/long/laughs_crying/baby-laugh-phonk-jersey-92466__15.07s.mp3) |
| Мелстрой новый год | 15.48s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/melstroi-novyi-god-19817__15.48s.mp3`](sounds/long/music_phonk_remix/melstroi-novyi-god-19817__15.48s.mp3) |
| HUSS HUSS HUSS Phonk | 17.90s | `outro` | Music / Hype Montage Drop | Killstreak edit; Drift/racing hype; Sigma slow-mo | 5000 | 0.65 | `safe` | [`sounds/long/music_phonk_remix/huss-huss-huss-phonk-96368__17.90s.mp3`](sounds/long/music_phonk_remix/huss-huss-huss-phonk-96368__17.90s.mp3) |
| SUBWAY SURFERS BASS BOOSTED | 18.07s | `chase` | Music / High-Energy Chase Loop | Endless runner chase; Brainrot split-screen; Fast montage | 4000 | 0.45 | `loud_boosted` | [`sounds/long/gaming/subway-surfers-bass-boosted-43944__18.07s.mp3`](sounds/long/gaming/subway-surfers-bass-boosted-43944__18.07s.mp3) |
| Oh No No No Tik Tok Song Sound Effect | 18.29s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/oh-no-no-no-tik-tok-song-sound-effect-63466__18.29s.mp3`](sounds/long/music_phonk_remix/oh-no-no-no-tik-tok-song-sound-effect-63466__18.29s.mp3) |
| Pack de audios | 18.39s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/pack-de-audios-19695__18.39s.mp3`](sounds/long/music_phonk_remix/pack-de-audios-19695__18.39s.mp3) |
| aura of letter t | 18.42s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/aura-of-letter-t-25959__18.42s.mp3`](sounds/long/music_phonk_remix/aura-of-letter-t-25959__18.42s.mp3) |
| El señor de la noche - Don Omar | 18.83s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/el-senor-de-la-noche-don-omar-64853__18.83s.mp3`](sounds/long/music_phonk_remix/el-senor-de-la-noche-don-omar-64853__18.83s.mp3) |
| JOJO SONG | 18.96s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/jojo-song-11895__18.96s.mp3`](sounds/long/music_phonk_remix/jojo-song-11895__18.96s.mp3) |
| Кто пчелок уважает, кто к ним не пристает песня | 18.96s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/kto-pchelok-uvazhaet-kto-k-nim-ne-pristaet-pesnia-27449__18.96s.mp3`](sounds/long/music_phonk_remix/kto-pchelok-uvazhaet-kto-k-nim-ne-pristaet-pesnia-27449__18.96s.mp3) |
| Galaxy meme | 18.98s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/galaxy-meme-18643__18.98s.mp3`](sounds/long/music_phonk_remix/galaxy-meme-18643__18.98s.mp3) |
| manoel gomes parabens | 32.94s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/manoel-gomes-parabens-64235__32.94s.mp3`](sounds/long/music_phonk_remix/manoel-gomes-parabens-64235__32.94s.mp3) |
| Jew song meme | 47.50s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/jew-song-meme-94122__47.50s.mp3`](sounds/long/music_phonk_remix/jew-song-meme-94122__47.50s.mp3) |
| You're Beautiful HD | 59.42s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `safe` | [`sounds/long/music_phonk_remix/youre-beautiful-hd-50238__59.42s.mp3`](sounds/long/music_phonk_remix/youre-beautiful-hd-50238__59.42s.mp3) |
| Matadora remix n*ger | 72.97s | `background` | Music / Clip or Montage Bed | Short video bed; Victory/outro loop; Dance/hype clip | 5000 | 0.80 | `mature_language` | [`sounds/long/music_phonk_remix/matadora-remix-n-ger-60611__72.97s.mp3`](sounds/long/music_phonk_remix/matadora-remix-n-ger-60611__72.97s.mp3) |
| (LOW QUALITY) bad piggies menu music theme | 123.26s | `background` | Music / Goofy Menu Loop | Loading/menu theme; Craft/build montage; Silly lobby | 5000 | 0.80 | `safe` | [`sounds/long/gaming/low-quality-bad-piggies-menu-music-theme-64204__123.26s.mp3`](sounds/long/gaming/low-quality-bad-piggies-menu-music-theme-64204__123.26s.mp3) |

### Idle (2)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| *Snore* mimimimimimi | 5.69s | `background` | Idle / Sleep & AFK | AFK/idle state; Boring cutscene gag; Tired character | 3000 | 0.85 | `safe` | [`sounds/long/laughs_crying/snore-mimimimimimi-76562__5.69s.mp3`](sounds/long/laughs_crying/snore-mimimimimimi-76562__5.69s.mp3) |
| meme sleep | 7.34s | `background` | Idle / Sleep & AFK | AFK/idle state; Boring cutscene gag; Tired character | 3000 | 0.85 | `safe` | [`sounds/long/laughs_crying/meme-sleep-70579__7.34s.mp3`](sounds/long/laughs_crying/meme-sleep-70579__7.34s.mp3) |

### Emotion (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| va pleurerr ideecreuse | 9.25s | `reaction` | Emotion / Laugh or Sad Beat | Comedic reaction; Emotional tail; Victory/fail mood | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/va-pleurerr-ideecreuse-93552__9.25s.mp3`](sounds/long/laughs_crying/va-pleurerr-ideecreuse-93552__9.25s.mp3) |
| wee weee weee | 9.72s | `reaction` | Emotion / Laugh or Sad Beat | Comedic reaction; Emotional tail; Victory/fail mood | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/wee-weee-weee-1956__9.72s.mp3`](sounds/long/laughs_crying/wee-weee-weee-1956__9.72s.mp3) |
| Lаսghtеr | 10.40s | `reaction` | Emotion / Laugh or Sad Beat | Comedic reaction; Emotional tail; Victory/fail mood | 2000 | 0.80 | `safe` | [`sounds/long/laughs_crying/lasghter-14028__10.40s.mp3`](sounds/long/laughs_crying/lasghter-14028__10.40s.mp3) |

### Cartoon (8)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Petrik Rabbit Meme | 5.11s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/petrik-rabbit-meme-32724__5.11s.mp3`](sounds/long/animals_cartoon/petrik-rabbit-meme-32724__5.11s.mp3) |
| No Spider meme | 5.11s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/no-spider-meme-85368__5.11s.mp3`](sounds/long/animals_cartoon/no-spider-meme-85368__5.11s.mp3) |
| Si meme spiderman | 5.47s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/si-meme-spiderman-64747__5.47s.mp3`](sounds/long/animals_cartoon/si-meme-spiderman-64747__5.47s.mp3) |
| AAAAAAAA bird | 6.00s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/aaaaaaaa-bird-48893__6.00s.mp3`](sounds/long/animals_cartoon/aaaaaaaa-bird-48893__6.00s.mp3) |
| spiderman meme song 2.0 | 7.63s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/spiderman-meme-song-2-0-37980__7.63s.mp3`](sounds/long/animals_cartoon/spiderman-meme-song-2-0-37980__7.63s.mp3) |
| spiderman meme song | 12.43s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/spiderman-meme-song-37638__12.43s.mp3`](sounds/long/animals_cartoon/spiderman-meme-song-37638__12.43s.mp3) |
| DJ Chicken | 28.21s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/dj-chicken-68322__28.21s.mp3`](sounds/long/animals_cartoon/dj-chicken-68322__28.21s.mp3) |
| Hérisson meme song | 76.04s | `reaction` | Cartoon / Goofy Gag | Silly movement; Pet/NPC noise; Slapstick beat | 800 | 0.80 | `safe` | [`sounds/long/animals_cartoon/herisson-meme-song-76314__76.04s.mp3`](sounds/long/animals_cartoon/herisson-meme-song-76314__76.04s.mp3) |

### Global (39)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| うんち！ | 0.99s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/unchi-60941__0.99s.mp3`](sounds/short/international_viral/unchi-60941__0.99s.mp3) |
| 悔しくないの?(HIKAKIN) | 1.03s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/hui-shikunaino-hikakin-49298__1.03s.mp3`](sounds/short/international_viral/hui-shikunaino-hikakin-49298__1.03s.mp3) |
| うるさいわボケー | 1.03s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/urusaiwaboke-25444__1.03s.mp3`](sounds/short/international_viral/urusaiwaboke-25444__1.03s.mp3) |
| A syok | 1.65s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/a-syok-99148__1.65s.mp3`](sounds/short/international_viral/a-syok-99148__1.65s.mp3) |
| 大納言あずき | 1.66s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/da-na-yan-azuki-4695__1.66s.mp3`](sounds/short/international_viral/da-na-yan-azuki-4695__1.66s.mp3) |
| PATRICKK | 1.72s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/patrickk-89041__1.72s.mp3`](sounds/short/international_viral/patrickk-89041__1.72s.mp3) |
| hah apa apantat🙃🇮🇩 | 1.96s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/hah-apa-apantat-69427__1.96s.mp3`](sounds/short/international_viral/hah-apa-apantat-69427__1.96s.mp3) |
| Je propose une branlette collective | 2.14s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `mature_language` | [`sounds/short/international_viral/je-propose-une-branlette-collective-38952__2.14s.mp3`](sounds/short/international_viral/je-propose-une-branlette-collective-38952__2.14s.mp3) |
| нихуя себе | 3.76s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/nikhuia-sebe-27537__3.76s.mp3`](sounds/short/international_viral/nikhuia-sebe-27537__3.76s.mp3) |
| o que que cê arrumou fortin | 3.79s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/o-que-que-ce-arrumou-fortin-94137__3.79s.mp3`](sounds/short/international_viral/o-que-que-ce-arrumou-fortin-94137__3.79s.mp3) |
| Que dificil me la pusiste diablo | 4.35s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/que-dificil-me-la-pusiste-diablo-63730__4.35s.mp3`](sounds/short/international_viral/que-dificil-me-la-pusiste-diablo-63730__4.35s.mp3) |
| Un cafecito riquito riquito | 4.49s | `reaction` | Global / Viral Meme Clip | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 1800 | 0.80 | `safe` | [`sounds/short/international_viral/un-cafecito-riquito-riquito-76469__4.49s.mp3`](sounds/short/international_viral/un-cafecito-riquito-riquito-76469__4.49s.mp3) |
| 私に嘘はつかないで | 5.14s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/si-nixu-hatsukanaide-11149__5.14s.mp3`](sounds/long/international_viral/si-nixu-hatsukanaide-11149__5.14s.mp3) |
| Tezgah lan buuu | 6.35s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/tezgah-lan-buuu-12673__6.35s.mp3`](sounds/long/international_viral/tezgah-lan-buuu-12673__6.35s.mp3) |
| えっ、ちょっと待って！嘘でしょ？嘘でしょ！？嘘でしょ！？？ | 6.44s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/etsu-chiyotsutodai-tsute-xu-deshiyo-xu-deshiyo-xu-deshiyo-70306__6.44s.mp3`](sounds/long/international_viral/etsu-chiyotsutodai-tsute-xu-deshiyo-xu-deshiyo-xu-deshiyo-70306__6.44s.mp3) |
| AAAAAAAAAAAAAAAAAAAA é lutador | 6.48s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/aaaaaaaaaaaaaaaaaaaa-e-lutador-57357__6.48s.mp3`](sounds/long/international_viral/aaaaaaaaaaaaaaaaaaaa-e-lutador-57357__6.48s.mp3) |
| quer saber o que eu tenho pra falar | 6.53s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/quer-saber-o-que-eu-tenho-pra-falar-11386__6.53s.mp3`](sounds/long/international_viral/quer-saber-o-que-eu-tenho-pra-falar-11386__6.53s.mp3) |
| eu tenho probleminha fallen | 7.11s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/eu-tenho-probleminha-fallen-9996__7.11s.mp3`](sounds/long/international_viral/eu-tenho-probleminha-fallen-9996__7.11s.mp3) |
| Du bist gut genug | 7.34s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/du-bist-gut-genug-22336__7.34s.mp3`](sounds/long/international_viral/du-bist-gut-genug-22336__7.34s.mp3) |
| Ukrainian meme "Petryk, kapustochka!" | 8.28s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/ukrainian-meme-petryk-kapustochka-27583__8.28s.mp3`](sounds/long/international_viral/ukrainian-meme-petryk-kapustochka-27583__8.28s.mp3) |
| OLHA QUANTOS VEADOS | 10.19s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `mature_language` | [`sounds/long/international_viral/olha-quantos-veados-28068__10.19s.mp3`](sounds/long/international_viral/olha-quantos-veados-28068__10.19s.mp3) |
| Papoi crocs | 10.24s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/papoi-crocs-91468__10.24s.mp3`](sounds/long/international_viral/papoi-crocs-91468__10.24s.mp3) |
| Ik bestelde niet een Piemelneus burger! | 10.68s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `mature_language` | [`sounds/long/international_viral/ik-bestelde-niet-een-piemelneus-burger-14503__10.68s.mp3`](sounds/long/international_viral/ik-bestelde-niet-een-piemelneus-burger-14503__10.68s.mp3) |
| Duktur nerde | 11.23s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/duktur-nerde-98224__11.23s.mp3`](sounds/long/international_viral/duktur-nerde-98224__11.23s.mp3) |
| HorrorMemeMusic | 11.45s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/horrormememusic-44556__11.45s.mp3`](sounds/long/international_viral/horrormememusic-44556__11.45s.mp3) |
| memes | 12.49s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/memes__12.49s.mp3`](sounds/long/international_viral/memes__12.49s.mp3) |
| Sktirin gidin lan burdan | 12.90s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/sktirin-gidin-lan-burdan-62235__12.90s.mp3`](sounds/long/international_viral/sktirin-gidin-lan-burdan-62235__12.90s.mp3) |
| Стрелочки перевёл и всё | 13.58s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/strelochki-pereviol-i-vsio-74988__13.58s.mp3`](sounds/long/international_viral/strelochki-pereviol-i-vsio-74988__13.58s.mp3) |
| Ronquidos y silbidos | 14.21s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/ronquidos-y-silbidos-47861__14.21s.mp3`](sounds/long/international_viral/ronquidos-y-silbidos-47861__14.21s.mp3) |
| Un nepecito d | 14.47s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/un-nepecito-d-77327__14.47s.mp3`](sounds/long/international_viral/un-nepecito-d-77327__14.47s.mp3) |
| Система поиска пи###са | 15.00s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `mature_language` | [`sounds/long/international_viral/sistema-poiska-pi-sa-62168__15.00s.mp3`](sounds/long/international_viral/sistema-poiska-pi-sa-62168__15.00s.mp3) |
| Eskrim | 16.09s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/eskrim-92449__16.09s.mp3`](sounds/long/international_viral/eskrim-92449__16.09s.mp3) |
| iwak tempe😹 | 16.93s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/iwak-tempe-41392__16.93s.mp3`](sounds/long/international_viral/iwak-tempe-41392__16.93s.mp3) |
| Lula - O cracudo não arruma desculpas | 17.16s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `mature_language` | [`sounds/long/international_viral/lula-o-cracudo-nao-arruma-desculpas-27169__17.16s.mp3`](sounds/long/international_viral/lula-o-cracudo-nao-arruma-desculpas-27169__17.16s.mp3) |
| Tú quieres ser el 6 de mi 7 | 21.13s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/tu-quieres-ser-el-6-de-mi-7-98382__21.13s.mp3`](sounds/long/international_viral/tu-quieres-ser-el-6-de-mi-7-98382__21.13s.mp3) |
| Ogro Não Ciclope Meme | 24.40s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/ogro-nao-ciclope-meme-86080__24.40s.mp3`](sounds/long/international_viral/ogro-nao-ciclope-meme-86080__24.40s.mp3) |
| The Saxophones Getting Louder | 31.88s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/the-saxophones-getting-louder-61232__31.88s.mp3`](sounds/long/international_viral/the-saxophones-getting-louder-61232__31.88s.mp3) |
| Мишко уже крутил слоты | 41.64s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/mishko-uzhe-krutil-sloty-33114__41.64s.mp3`](sounds/long/international_viral/mishko-uzhe-krutil-sloty-33114__41.64s.mp3) |
| Bom dia a todos e todes *Meme* | 66.48s | `background` | Global / Viral Meme Scene | International stream redeem; Multilingual meme edit; Wildcard soundboard button | 3500 | 0.80 | `safe` | [`sounds/long/international_viral/bom-dia-a-todos-e-todes-meme-63851__66.48s.mp3`](sounds/long/international_viral/bom-dia-a-todos-e-todes-meme-63851__66.48s.mp3) |

### Panic (1)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| No no Wait Wait! | 5.46s | `buildup` | Panic / Second-Thought Cut | About-to-die realization; Trap sprung; Abort mission | 2000 | 0.80 | `safe` | [`sounds/long/reactions_voices/no-no-wait-wait-15822__5.46s.mp3`](sounds/long/reactions_voices/no-no-wait-wait-15822__5.46s.mp3) |

### Video & Game (3)

| Title | Len | Beat | Best Slot | Where to Use | CD (ms) | Vol | Flag | File |
| --- | ---: | --- | --- | --- | ---: | ---: | --- | --- |
| Vine Boom 💥 | 1.12s | `impact` | Video & Game / Dramatic Zoom | Eyebrow-raise zoom; Suspicious reveal; Single-line punchline | 700 | 0.65 | `safe` | [`sounds/short/impacts_transitions/vine-boom-62807__1.12s.mp3`](sounds/short/impacts_transitions/vine-boom-62807__1.12s.mp3) |
| instagram thud | 1.28s | `impact` | Video & Game / Dramatic Zoom | Eyebrow-raise zoom; Suspicious reveal; Single-line punchline | 700 | 0.65 | `safe` | [`sounds/short/impacts_transitions/instagram-thud-55328__1.28s.mp3`](sounds/short/impacts_transitions/instagram-thud-55328__1.28s.mp3) |
| Vine Boom (meme) | 1.31s | `impact` | Video & Game / Dramatic Zoom | Eyebrow-raise zoom; Suspicious reveal; Single-line punchline | 700 | 0.65 | `safe` | [`sounds/short/impacts_transitions/vine-boom-meme-7639__1.31s.mp3`](sounds/short/impacts_transitions/vine-boom-meme-7639__1.31s.mp3) |
