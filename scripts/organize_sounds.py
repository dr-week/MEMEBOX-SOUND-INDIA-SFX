#!/usr/bin/env python3
"""Organize downloaded Myinstants meme sounds by duration (short/long) and category.

Reads metadata from /tmp/sounds_measured.json and raw MP3s from /tmp/myinstants_raw/,
copies each file into sounds/<short|long>/<category>/<slug>__<dur>s.mp3, and writes
catalog.json, catalog.csv, and README.md.
"""

import csv
import json
import os
import re
import shutil
from collections import Counter, defaultdict

SHORT_THRESHOLD_SEC = 5.0
BASE_DIR = "/home/antigravity/dr-week/MEMEBOX-SOUND-INDIA-SFX"
RAW_DIR = "/tmp/myinstants_raw"
META_PATH = "/tmp/sounds_measured.json"


# Explicit ID overrides for titles that are ambiguous or non-ASCII
ID_CATEGORY_OVERRIDES = {
    # Indian / Desi
    "575235": "indian_desi",  # Are baap re yaad aya
    "243272": "indian_desi",  # Aayein Meme (will verify by title/regex too)
    # Alarms / Notifications
    "453324": "alarms_notifications",  # Звук фотоаппарата (camera shutter)
    # Music / Phonk / Remix
    "663378": "music_phonk_remix",  # HUSS HUSS HUSS Phonk
    "49192": "reactions_voices",    # Meme (are you out of your mind)
    "515172": "reactions_voices",   # Dexter meme
    "31819": "reactions_voices",    # memes
    "218471": "music_phonk_remix",  # Meme mp3
}


CATEGORY_RULES = [
    ("indian_desi", [
        r"\bindian\b", r"\baayein\b", r"\bare baap re\b", r"\bkoun hai re\b",
        r"\bbeta rok re\b", r"\bmeri jung\b", r"\bchappal\b", r"\bcid\b",
        r"\bmasti dekho\b", r"\bmaatari\b", r"\bchalti firti cocaine\b",
        r"\bmistri man jao\b", r"\bshah rukh\b", r"\biss sajjan\b",
        r"\btunak tunak\b", r"\btmkc\b", r"\bchodu\b", r"\bbhai\b",
        r"\bamnaul\b", r"\bamanul\b",
    ]),
    ("alarms_notifications", [
        r"\balarm\b", r"\bsiren\b", r"\balert\b", r"\bbell(s)?\b",
        r"\bnotification\b", r"\bnofication\b", r"\bmessage\b", r"\bding\b",
        r"\bringtone\b", r"\bnokia\b", r"\bhello moto\b", r"\bwindows error\b",
        r"\bsnapchat\b", r"\bdiscord\b", r"\biphone\b", r"\bwhatsapp\b",
        r"\bsamsung\b", r"\bcash register\b", r"\bkeyboard\b", r"\bmouse click\b",
        r"\bmeme click\b", r"\btaco bell\b", r"\bdj stop\b", r"\bfotoapparata\b",
        r"фотоаппарата", r"\bmyinstantplay\b",
    ]),
    ("gaming", [
        r"\bamong us\b", r"\bfortnite\b", r"\broblox\b", r"\bminecraft\b",
        r"\bmetal gear\b", r"\blego die\b", r"\bgeometry dash\b", r"\bfnaf",
        r"\bsmash bros\b", r"\bbad piggies\b", r"\bsubway surfers\b",
        r"\bsanctuary guardian\b", r"\bwide putin\b", r"\bdivine steal an egg\b",
    ]),
    ("impacts_transitions", [
        r"\bvine boom\b", r"\bpunch\b", r"\bslap\b", r"\bexplosion\b",
        r"\bgun\s*shot\b", r"\bbonk\b", r"\bbone crack\b", r"\bmetal pipe\b",
        r"\bglass breaking\b", r"\bflashbang\b", r"\bfart\b", r"\bthud\b",
        r"\bshocked\b", r"\bdun dun dun", r"\bawkward silence\b", r"\bcrickets\b",
        r"\bsuspense riser\b", r"\bviolin screech\b", r"\blobotomy\b",
        r"\bbingo\b", r"\bbing bing\b", r"\bcar horn\b",
    ]),
    ("screams_chaos", [
        r"\bscream", r"\bfaa+h+\b", r"\bfah+\b", r"\bau+gh+", r"\bnuaggh+",
        r"\bm0an\b", r"\bmoan\b", r"\bmichael dont leave\b", r"\bestourado\b",
        r"\bboosted\b", r"\bshout\b", r"\bearrape\b",
    ]),
    ("laughs_crying", [
        r"\blaugh", r"\bhaha\b", r"\bgiggle\b", r"\bcry(ing)?\b", r"\bpleurerr\b",
        r"\bsnoring\b", r"\bsnore\b", r"\bsleep\b", r"\bsad violin\b",
        r"\bsad hamster\b", r"\bburning memory\b", r"\bawkward moment\b",
        r"\blаսghtеr\b", r"\bmu hehehe\b", r"\brisadinha\b", r"\bwee weee\b",
    ]),
    ("animals_cartoon", [
        r"\bcat\b", r"\bduck\b", r"\bdog\b", r"\bbird\b", r"\bmeow",
        r"\bchicken\b", r"\bsponge\s*bob\b", r"\bsquidward\b", r"\bmr\.?\s*krab",
        r"\bpatrick\b", r"\bpeppa pig\b", r"\bbark\b", r"\bbongo\b",
        r"\bspiderman\b", r"\bspider\b", r"\boiia\b", r"\bpetrik rabbit\b",
        r"\bherisson\b", r"\bhérisson\b",
    ]),
    ("music_phonk_remix", [
        r"\bphonk\b", r"\bsong\b", r"\bmusic\b", r"\bremix\b", r"\bremiks\b",
        r"\bfunk\b", r"\bjojo\b", r"\boutro\b", r"\btheme\b", r"\bpiano\b",
        r"\bsaxophone\b", r"\bbad to the bone\b", r"\bdj chicken\b", r"\bgalaxy\b",
        r"\bi lоve you baby\b", r"\bi love you baby\b", r"\byou're beautiful\b",
        r"\bdingle bell\b", r"\bmatadora\b", r"\blumi athena\b", r"\bjew song\b",
        r"\bgutenmorgen\b", r"\bparabens\b", r"\bpack de audios\b", r"\bocean meme\b",
        r"\bmeme ah ah\b", r"\boi oi oe\b", r"\bpega o jack\b",
        r"\bкто пчелок\b", r"\bmelstroi\b", r"\bмелстрой\b", r"\bаura of letter\b",
        r"\baura of letter\b", r"\bbye bye\b", r"\bdesert\b", r"\bdon omar\b",
    ]),
    ("reactions_voices", [
        r"\bbruh\b", r"\boh my god\b", r"\bomg\b", r"\bemotional damage\b",
        r"\bget out\b", r"\bno no wait\b", r"\bwhat the hell\b", r"\bwhat da dog\b",
        r"\blets go\b", r"\bokay let", r"\billuminati\b", r"\brizz\b", r"\bblush\b",
        r"\brun vine\b", r"\brun meme\b", r"\bi got this\b", r"\bjackpot\b",
        r"\bwow\b", r"\banime\b", r"\bwhat'?\s*meme\b", r"\bwhat bottom text\b",
        r"\bno, meme\b", r"\bok - même\b", r"\bthe ro+o+k\b", r"\beyebrow raise\b",
        r"\boh shit\b", r"\bya+y+\b", r"\bhush\b", r"\bayooogima\b", r"\bishowspeed\b",
        r"\bdexter meme\b", r"\bmeme\b", r"\bgibberish\b", r"\b67 on a merry\b",
        r"\byohohoho\b", r"\barrogante\b", r"\bsi meme\b", r"\bmeme mp3\b",
        r"\bhuss huss\b",
    ]),
]


def classify(sound):
    sid = str(sound["id"])
    if sid in ID_CATEGORY_OVERRIDES:
        return ID_CATEGORY_OVERRIDES[sid]

    title_l = sound["title"].lower()
    slug_l = sound["slug"].lower().replace("-", " ")
    text = f"{title_l} {slug_l}"

    # Strong non-English script / language checks for international_viral first
    # only if they don't match explicit sound categories above.
    # So run specific categories first, but keep generic "meme" fallback last.
    for cat, patterns in CATEGORY_RULES:
        if cat == "reactions_voices":
            continue
        for pat in patterns:
            if re.search(pat, text, re.I):
                return cat

    # Check non-English viral clips before generic "meme" catch-all
    has_cjk = bool(re.search(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]", sound["title"]))
    has_cyrillic = bool(re.search(r"[\u0400-\u04ff]", sound["title"]))
    intl_keywords = [
        r"\bcafecito\b", r"\bnepecito\b", r"\bdu bist\b", r"\blutador\b",
        r"\bogro não\b", r"\bduktur\b", r"\bapantat\b", r"\biwak tempe\b",
        r"\bquiere?s? ser\b", r"\bbom dia\b", r"\bolha quantos\b",
        r"\bsktirin\b", r"\ba syok\b", r"\bquer saber\b", r"\bpapoi\b",
        r"\bque dificil\b", r"\blula\b", r"\bo que que cê\b", r"\bpetryk\b",
        r"\bronquidos\b", r"\btezgah\b", r"\beskrim\b", r"\bprobleminha\b",
        r"\bbranlette\b", r"\bpiemelneus\b", r"\bmishko\b", r"\bsistema\b",
        r"\bukrainian\b", r"\bchinese\b", r"\bfrench\b",
    ]
    if has_cjk or has_cyrillic or any(re.search(p, text, re.I) for p in intl_keywords):
        return "international_viral"

    for pat in dict(CATEGORY_RULES)["reactions_voices"]:
        if re.search(pat, text, re.I):
            return "reactions_voices"

    return "international_viral"


def clean_filename(slug, duration_sec):
    safe = re.sub(r"[^a-zA-Z0-9_-]+", "-", slug).strip("-").lower()
    if not safe:
        safe = "sound"
    safe = safe[:72]
    dur_str = f"{duration_sec:.2f}s"
    return f"{safe}__{dur_str}.mp3"


def main():
    sounds = json.load(open(META_PATH, encoding="utf-8"))
    sounds_root = os.path.join(BASE_DIR, "sounds")
    if os.path.exists(sounds_root):
        shutil.rmtree(sounds_root)

    catalog = []
    used_paths = set()
    by_len = Counter()
    by_cat = Counter()
    by_len_cat = defaultdict(Counter)

    for s in sounds:
        dur = float(s["duration_sec"])
        length_bucket = "short" if dur <= SHORT_THRESHOLD_SEC else "long"
        category = classify(s)

        dest_dir = os.path.join(sounds_root, length_bucket, category)
        os.makedirs(dest_dir, exist_ok=True)

        fname = clean_filename(s["slug"], dur)
        rel_path = os.path.join("sounds", length_bucket, category, fname)
        if rel_path in used_paths:
            stem, ext = os.path.splitext(fname)
            fname = f"{stem}-{s['id']}{ext}"
            rel_path = os.path.join("sounds", length_bucket, category, fname)
        used_paths.add(rel_path)

        src = os.path.join(RAW_DIR, f"{s['id']}.mp3")
        dst = os.path.join(BASE_DIR, rel_path)
        shutil.copy2(src, dst)

        entry = {
            "rank": s["rank"],
            "id": s["id"],
            "title": s["title"],
            "slug": s["slug"],
            "duration_sec": dur,
            "length_bucket": length_bucket,
            "category": category,
            "file_path": rel_path,
            "file_size_bytes": s["file_size_bytes"],
            "bitrate_kbps": s.get("bitrate_kbps"),
            "sample_rate_hz": s.get("sample_rate_hz"),
            "source_page_url": s["page_url"],
            "source_mp3_url": s["mp3_url"],
            "search_page": s["page"],
        }
        catalog.append(entry)
        by_len[length_bucket] += 1
        by_cat[category] += 1
        by_len_cat[category][length_bucket] += 1

    # Write catalog.json
    with open(os.path.join(BASE_DIR, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "source_url": "https://www.myinstants.com/en/search/?name=meme",
                "short_threshold_sec": SHORT_THRESHOLD_SEC,
                "total_sounds": len(catalog),
                "counts_by_length": dict(by_len),
                "counts_by_category": dict(by_cat.most_common()),
                "sounds": catalog,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )

    # Write catalog.csv
    csv_fields = [
        "rank", "id", "title", "duration_sec", "length_bucket", "category",
        "file_path", "file_size_bytes", "bitrate_kbps", "sample_rate_hz",
        "source_page_url", "source_mp3_url", "search_page",
    ]
    with open(os.path.join(BASE_DIR, "catalog.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in catalog:
            writer.writerow({k: row.get(k) for k in csv_fields})

    # Write README.md
    total_mb = sum(c["file_size_bytes"] for c in catalog) / (1024 * 1024)
    lines = [
        "# MEMEBOX Sound Library (Myinstants Meme Search)",
        "",
        f"Complete organized collection of **{len(catalog)} meme sounds** downloaded from [Myinstants (`name=meme`)](https://www.myinstants.com/en/search/?name=meme).",
        "",
        f"- **Total files:** {len(catalog)} MP3s ({total_mb:.2f} MB)",
        f"- **Short (`sounds/short/`):** {by_len['short']} sounds (≤ {SHORT_THRESHOLD_SEC:.1f}s)",
        f"- **Long (`sounds/long/`):** {by_len['long']} sounds (> {SHORT_THRESHOLD_SEC:.1f}s)",
        f"- **Metadata indexes:** [`catalog.json`](catalog.json) and [`catalog.csv`](catalog.csv)",
        "",
        "## Folder Structure",
        "",
        "```text",
        "sounds/",
        "├── short/   # <= 5.0 seconds",
        "│   ├── alarms_notifications/",
        "│   ├── animals_cartoon/",
        "│   ├── gaming/",
        "│   ├── impacts_transitions/",
        "│   ├── indian_desi/",
        "│   ├── international_viral/",
        "│   ├── laughs_crying/",
        "│   ├── music_phonk_remix/",
        "│   ├── reactions_voices/",
        "│   └── screams_chaos/",
        "└── long/    # > 5.0 seconds",
        "    └── (same 10 categories)",
        "```",
        "",
        "Each filename includes its exact measured duration: `<slug>__<duration>s.mp3`.",
        "",
        "## Breakdown by Category",
        "",
        "| Category | Short (≤ 5s) | Long (> 5s) | Total |",
        "| --- | ---: | ---: | ---: |",
    ]
    for cat, total in by_cat.most_common():
        lines.append(f"| `{cat}` | {by_len_cat[cat]['short']} | {by_len_cat[cat]['long']} | {total} |")
    lines.append(f"| **Total** | **{by_len['short']}** | **{by_len['long']}** | **{len(catalog)}** |")
    lines.append("")
    with open(os.path.join(BASE_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print("Organized successfully!")
    print("By length:", dict(by_len))
    print("By category:")
    for cat, total in by_cat.most_common():
        print(f"  {cat:22s}: short={by_len_cat[cat]['short']:3d}, long={by_len_cat[cat]['long']:3d}, total={total:3d}")


if __name__ == "__main__":
    main()
