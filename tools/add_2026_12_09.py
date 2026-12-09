#!/usr/bin/env python3
"""Collect the 2026-12-09 additions from Wikimedia Commons.

Each entry names the destination file, the Commons file it comes from and the
gallery angle it fills; the script fetches the credit line (author, licence,
source page) from the API, saves the photograph beside the rest of the
collection, and writes tools/new_credits.json for the data file.
"""
import io, json, os, re, time, urllib.parse, urllib.request

UA = {"User-Agent": "MotoAtelierArchive/1.0 (https://github.com/bigad2007/moto-atelier; bigad2007@users.noreply.github.com)"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/bikes")
API = "https://commons.wikimedia.org/w/api.php"

# bike id -> [(angle, destination file, Commons file title)]
PICKS = {
    "kawasaki-zx-4rr": [
        ("front34", "kawasaki-zx-4rr.jpg", "File:2024 Kawasaki Ninja ZX-4RR 400 (20240612).jpg"),
        ("side", "kawasaki-zx-4rr-side.jpg", "File:Kawasaki Ninja ZX-4RR Performance EICMA 2024.jpg"),
        ("front", "kawasaki-zx-4rr-front.jpg", "File:Kawasaki Ninja ZX-4RR 2027.jpg"),
    ],
    "mv-agusta-f4-750-serie-oro": [
        ("side", "mv-agusta-f4-750-serie-oro.jpg", "File:MV-F4-Oro-left.JPG"),
        ("rear34", "mv-agusta-f4-750-serie-oro-rear34.jpg", "File:MV Agusta F4 Serie Oro.jpg"),
    ],
    "honda-rc45": [
        ("front34", "honda-rc45.jpg", "File:1995 Honda RVF750R RC45.jpg"),
        ("rear34", "honda-rc45-rear34.jpg", "File:RC45.jpg"),
        ("action", "honda-rc45-action.jpg", "File:Honda RVF RC45 1998.jpg"),
    ],
    "yamaha-rd500lc": [
        ("front34", "yamaha-rd500lc.jpg", "File:Yamaha RD500LC (1985).jpg"),
        ("side", "yamaha-rd500lc-side.jpg", "File:Yamaha 500 RDLC.jpg"),
        ("cockpit", "yamaha-rd500lc-cockpit.jpg", "File:Yamaha RD500LC instruments.JPG"),
    ],
    "ducati-750-ss": [
        ("front34", "ducati-750-ss.jpg", "File:1974 Ducati 750 Super Sport \u2018Green Frame\u2019.jpg"),
        ("side", "ducati-750-ss-side.jpg", "File:Ducati 750 Super Sport, Berlin (1X7A3952).jpg"),
        ("front", "ducati-750-ss-front.jpg", "File:1975 Ducati 750 Super Sport Desmo.jpg"),
    ],
}

STALE = ["honda-rc45-side.jpg", "honda-rc45-engine.jpg", "kawasaki-zx-4rr-rear34.jpg", "ducati-750-ss-rear34.jpg"]


def plain(value):
    value = re.sub(r"<[^>]+>", "", value or "")
    for a, b in (("&amp;", "&"), ("&quot;", '"'), ("&#39;", "'"), ("&nbsp;", " ")):
        value = value.replace(a, b)
    return " ".join(value.split())


def credits_for(titles):
    params = {"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
              "iiprop": "url|size|extmetadata", "format": "json", "formatversion": "2"}
    body = urllib.request.urlopen(urllib.request.Request(
        API + "?" + urllib.parse.urlencode(params), headers=UA), timeout=60).read()
    out = {}
    for page in (json.loads(body).get("query") or {}).get("pages") or []:
        meta = (page.get("imageinfo") or [{}])[0].get("extmetadata") or {}
        out[page["title"]] = {
            "author": plain((meta.get("Artist") or {}).get("value", "")) or "Wikimedia Commons",
            "license": plain((meta.get("LicenseShortName") or {}).get("value", "")),
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(page["title"].replace(" ", "_")),
        }
    return out


def save(title, dest):
    from PIL import Image, ImageOps
    base = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(title.replace("File:", ""))
    for width in (1600, 1280, 1024, 960, 800):
        with urllib.request.urlopen(urllib.request.Request(
                base + f"?width={width}", headers=UA), timeout=120) as resp:
            raw = resp.read()
        if len(raw) < 30000:
            time.sleep(4)
            continue
        image = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
        if image.width > 1600:
            image = image.resize((1600, round(image.height * 1600 / image.width)), Image.LANCZOS)
        image.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
        print(" saved", os.path.basename(dest), image.size, flush=True)
        return
    raise SystemExit(f"no usable file for {title}")


def main():
    for name in STALE:
        path = os.path.join(OUT, name)
        if os.path.exists(path):
            os.remove(path)
            print(" removed stale", name)
    titles = sorted({t for items in PICKS.values() for _, _, t in items})
    credit = {}
    for i in range(0, len(titles), 8):
        credit.update(credits_for(titles[i:i + 8]))
        time.sleep(2)
    manifest = {}
    for bid, items in PICKS.items():
        for angle, name, title in items:
            if title not in credit:
                raise SystemExit(f"missing credit for {title}")
            dest = os.path.join(OUT, name)
            if not os.path.exists(dest) or os.path.getsize(dest) < 30000:
                save(title, dest)
                time.sleep(2)
            c = credit[title]
            manifest.setdefault(bid, []).append({
                "src": "assets/bikes/" + name, "angle": angle,
                "author": c["author"], "license": c["license"], "page": c["page"],
            })
    json.dump(manifest, open(os.path.join(ROOT, "tools/new_credits.json"), "w"), ensure_ascii=False, indent=2)
    for bid, items in manifest.items():
        print(bid, len(items), [(i["src"].rsplit("/", 1)[-1], i["angle"], i["license"]) for i in items])


if __name__ == "__main__":
    main()
