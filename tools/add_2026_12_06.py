#!/usr/bin/env python3
"""Fetch the five machines added on 2026-12-06 from Wikimedia Commons.

Writes assets/bikes/*.jpg and tools/new_credits.json (author, licence, source page).
"""
import json, os, re, subprocess, sys, time, urllib.parse

ROOT = "/workspace/moto-atelier"
OUT = os.path.join(ROOT, "assets/bikes")
CACHE = os.path.join(ROOT, "tools/.cache")
os.makedirs(CACHE, exist_ok=True)

UA = "MotoAtelierArchive/1.0 (https://github.com/bigad2007/moto-atelier; bigad2007@users.noreply.github.com)"

PICKS = [
    ("ducati-streetfighter-v4s", "front34", "File:Ducati Streetfighter V4S.jpg"),
    ("ducati-streetfighter-v4s", "engine", "File:NZ7 2601 (51359481531).jpg"),
    ("ducati-streetfighter-v4s", "front", "File:Ducati Streetfighter V4 SP 2027.jpg"),

    ("yamaha-mt-07", "front34", "File:Yamaha MT-07 2025 EICMA 2024.jpg"),
    ("yamaha-mt-07", "rear34", "File:2025 Yamaha MT-07 Y-AMT.jpg"),
    ("yamaha-mt-07", "side", "File:Yamaha MT-07 2025.jpg"),

    ("royal-enfield-classic-350", "side", "File:2022Classic350.jpg"),
    ("royal-enfield-classic-350", "front34", "File:2022HBClassic350.jpg"),
    ("royal-enfield-classic-350", "action", "File:Royal Enfield Classic 350 - Gran Via - Madrid 01.jpg"),

    ("kawasaki-z1300", "side", "File:Kawasaki Z1300 (KZ1300 US).jpg"),
    ("kawasaki-z1300", "action", "File:Kawasaki Z1300 mod.jpg"),
    ("kawasaki-z1300", "engine", "File:Kawasaki Z1300 009.jpg"),

    ("honda-cb1100r", "front34", "File:CB1100R - Flickr - yuichirock.jpg"),
    ("honda-cb1100r", "rear34", "File:Honda CB 1100R (1).jpg"),
    ("honda-cb1100r", "front", "File:Honda CB1100R in the Honda Collection Hall.JPG"),
]


def strip(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = s.replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " ")
    return " ".join(s.split())


def imageinfo(titles):
    params = {
        "action": "query", "titles": "|".join(titles), "prop": "imageinfo",
        "iiprop": "url|size|extmetadata|mime", "iiurlwidth": "1280",
        "format": "json", "formatversion": "2",
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    r = subprocess.run(["curl", "-sS", "--max-time", "90", "-A", UA, url], capture_output=True, text=True)
    data = json.loads(r.stdout)
    out = {}
    for p in (data.get("query") or {}).get("pages") or []:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata") or {}
        out[p["title"]] = {
            "w": ii.get("width"), "h": ii.get("height"),
            "author": strip((meta.get("Artist") or {}).get("value", "")) or "Wikimedia Commons",
            "license": strip((meta.get("LicenseShortName") or {}).get("value", "")),
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p["title"].replace(" ", "_")),
        }
    return out


def download(title, dest, maxw=1600):
    from PIL import Image, ImageOps
    fname = title.replace("File:", "")
    base = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fname)
    tmp = os.path.join(CACHE, "new-" + str(abs(hash(fname))) + ".orig")
    for w in (1280, 1024, 960, 800, 640):
        subprocess.run(["curl", "-sL", "--max-time", "150", "-A", UA, "-o", tmp, base + f"?width={w}"], check=False)
        if os.path.exists(tmp) and os.path.getsize(tmp) > 30000:
            im = Image.open(tmp)
            im = ImageOps.exif_transpose(im).convert("RGB")
            if im.width > maxw:
                im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
            im.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
            print(" saved", os.path.basename(dest), im.size, flush=True)
            return True
        time.sleep(4)
    return False


def main():
    titles = sorted({t for _, _, t in PICKS})
    info = {}
    for i in range(0, len(titles), 8):
        chunk = titles[i:i + 8]
        info.update(imageinfo(chunk))
        time.sleep(3)
    missing = [t for t in titles if t not in info]
    if missing:
        raise SystemExit(f"no imageinfo for: {missing}")
    credits = {}
    for bid, angle, title in PICKS:
        dest = os.path.join(OUT, f"{bid}-{angle}.jpg")
        if not os.path.exists(dest):
            if not download(title, dest):
                raise SystemExit(f"download failed: {title}")
            time.sleep(3)
        credits.setdefault(bid, []).append(
            {"src": f"assets/bikes/{bid}-{angle}.jpg", "angle": angle,
             "author": info[title]["author"], "license": info[title]["license"],
             "page": info[title]["page"], "size": [info[title]["w"], info[title]["h"]]}
        )
    json.dump(credits, open(os.path.join(ROOT, "tools/new_credits.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in credits.items():
        print(k, len(v), [(c["angle"], c["license"]) for c in v])


if __name__ == "__main__":
    main()
