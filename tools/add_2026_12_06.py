#!/usr/bin/env python3
"""Collect the 2026-12-06 additions from Wikimedia Commons.

Each entry names the Commons file and the gallery angle it fills; the script
fetches the credit line (author, licence, source page) from the API, saves the
photograph at 1600 px wide beside the rest of the collection, and writes
tools/new_credits.json for the data file.
"""
import json, os, time, urllib.parse, urllib.request

UA = {"User-Agent": "MotoAtelierArchive/1.0 (https://github.com/bigad2007/moto-atelier; bigad2007@users.noreply.github.com)"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/bikes")
API = "https://commons.wikimedia.org/w/api.php"

PICKS = {
    "ducati-streetfighter-v4s": [("front34", "File:Ducati Streetfighter V4S.jpg"),
                                 ("engine", "File:NZ7 2601 (51359481531).jpg"),
                                 ("front", "File:Ducati Streetfighter V4 SP 2027.jpg")],
    "yamaha-mt-07": [("front34", "File:Yamaha MT-07 2025 EICMA 2024.jpg"),
                     ("rear34", "File:2025 Yamaha MT-07 Y-AMT.jpg"),
                     ("side", "File:Yamaha MT-07 2025.jpg")],
    "royal-enfield-classic-350": [("side", "File:2022Classic350.jpg"),
                                  ("action", "File:Royal Enfield Classic 350 - Gran Via - Madrid 01.jpg")],
    "kawasaki-z1300": [("side", "File:Kawasaki Z1300 (KZ1300 US).jpg"),
                       ("action", "File:Kawasaki Z1300 mod.jpg"),
                       ("engine", "File:Kawasaki Z1300 009.jpg")],
    "honda-cb1100r": [("front34", "File:CB1100R - Flickr - yuichirock.jpg"),
                      ("rear34", "File:Honda CB 1100R (1).jpg"),
                      ("front", "File:Honda CB1100R in the Honda Collection Hall.JPG")],
}


def plain(value):
    import re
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
    for width in (1280, 1024, 960, 800):
        with urllib.request.urlopen(urllib.request.Request(
                base + f"?width={width}", headers=UA), timeout=120) as resp:
            raw = resp.read()
        if len(raw) < 30000:
            time.sleep(4)
            continue
        import io
        image = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
        if image.width > 1600:
            image = image.resize((1600, round(image.height * 1600 / image.width)), Image.LANCZOS)
        image.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
        print(" saved", os.path.basename(dest), image.size, flush=True)
        return
    raise SystemExit(f"no usable file for {title}")


def main():
    titles = sorted({t for items in PICKS.values() for _, t in items})
    credit = {}
    for i in range(0, len(titles), 8):
        credit.update(credits_for(titles[i:i + 8]))
        time.sleep(2)
    manifest = {}
    for bid, items in PICKS.items():
        for angle, title in items:
            path = os.path.join(OUT, f"{bid}-{angle}.jpg")
            if not os.path.exists(path):
                save(title, path)
                time.sleep(3)
            manifest.setdefault(bid, []).append(
                {"src": f"assets/bikes/{bid}-{angle}.jpg", "angle": angle, **credit[title]})
    json.dump(manifest, open(os.path.join(ROOT, "tools/new_credits.json"), "w"), ensure_ascii=False, indent=1)
    print("models:", len(manifest), "photos:", sum(len(v) for v in manifest.values()))


if __name__ == "__main__":
    main()
