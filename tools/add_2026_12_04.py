#!/usr/bin/env python3
"""Fetch the five machines added on 2026-12-04 from Wikimedia Commons.

Writes assets/bikes/*.jpg and tools/new_credits.json (author, licence, source page).
"""
import json, os, re, subprocess, sys, time, urllib.parse

ROOT = "/workspace/moto-atelier"
OUT = os.path.join(ROOT, "assets/bikes")
CACHE = os.path.join(ROOT, "tools/.cache")
os.makedirs(CACHE, exist_ok=True)

UA = "MotoAtelierArchive/1.0 (https://github.com/bigad2007/moto-atelier; bigad2007@users.noreply.github.com)"

PICKS = [
    ("ducati-diavel-v4", "rear34", "File:Ducati Diavel V4.jpg"),
    ("ducati-diavel-v4", "side", "File:Ducati Diavel V4 EICMA 2026.jpg"),
    ("ducati-diavel-v4", "front34", "File:Ducati Diavel V4 2026.jpg"),

    ("harley-sportster-s", "side", "File:NZ7 0026 (52366690383).jpg"),
    ("harley-sportster-s", "detail", "File:Harley-Davidson in The 43rd Bangkok International Motor Show by TrisT 34.jpg"),

    ("royal-enfield-bear-650", "front34", "File:Royal Enfield Bear 650 2026.jpg"),
    ("royal-enfield-bear-650", "side", "File:Royal Enfield Bear 650.jpg"),

    ("honda-cbx-1000", "front34", "File:Honda CBX.jpg"),
    ("honda-cbx-1000", "side", "File:Honda CBX (CB1).jpeg"),
    ("honda-cbx-1000", "engine", "File:Honda CBX 6 Cylinder Engine (40451939045).jpg"),

    ("kawasaki-z1-900", "side", "File:Kawasaki 900 Super Four mid-year 1972.jpg"),
    ("kawasaki-z1-900", "front34", "File:Kawasaki 900 Z1, pic3.jpg"),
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
            print(" saved", os.path.basename(dest), im.size)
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
             "page": info[title]["page"]}
        )
    json.dump(credits, open(os.path.join(ROOT, "tools/new_credits.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in credits.items():
        print(k, len(v), [(c["angle"], c["license"]) for c in v])


if __name__ == "__main__":
    main()
