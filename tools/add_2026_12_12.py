#!/usr/bin/env python3
"""Collect the 2026-12-12 additions from Wikimedia Commons.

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
    "norton-commando-961-sp": [
        ("front34", "norton-commando-961-sp.jpg", "File:Norton Commando 961 SP.jpg"),
        ("side", "norton-commando-961-sp-side.jpg", "File:Flickr - ronsaunders47 - NORTON COMMANDO 961 SPORT..jpg"),
        ("detail", "norton-commando-961-sp-detail.jpg", "File:Norton Commando 961 tank close up (19812975706).jpg"),
    ],
    "benelli-750-sei": [
        ("front34", "benelli-750-sei.jpg", "File:Benelli 750 Sei (1975).jpg"),
        ("side", "benelli-750-sei-side.jpg", "File:Benelli 750 SEI 1976 noBG.jpg"),
        ("engine", "benelli-750-sei-engine.jpg", "File:Benelli 750 Sei, Motor (2016-09-04).JPG"),
    ],
    "honda-nr750": [
        ("front34", "honda-nr750.jpg", "File:1992 Honda NR, front right (Greenwich 2024).jpg"),
        ("rear34", "honda-nr750-rear34.jpg", "File:1992 Honda NR, rear right (Greenwich 2024).jpg"),
        ("side", "honda-nr750-side.jpg", "File:Honda NR750 honda collection hall.JPG"),
    ],
    "suzuki-rg500-gamma": [
        ("front34", "suzuki-rg500-gamma.jpg", "File:Paris - Bonhams 2017 - Suzuki RG500 Gamma TT Formula 1 course - 1986 - 001.jpg"),
        ("side", "suzuki-rg500-gamma-side.jpg", "File:Paris - Bonhams 2017 - Suzuki RG500 Gamma TT Formula 1 course - 1986 - 002.jpg"),
        ("action", "suzuki-rg500-gamma-action.jpg", "File:Barry Sheene's Suzuki RG500 (14570409871).jpg"),
    ],
    "ducati-mh900e": [
        ("front34", "ducati-mh900e.jpg", "File:Ducati 900 MHe.jpg"),
        ("side", "ducati-mh900e-side.jpg", "File:Ducati 900 MHe expo.jpg"),
        ("cockpit", "ducati-mh900e-cockpit.jpg", "File:Dashboard Ducati MHe.jpg"),
    ],
    "ktm-1290-super-duke-r-evo": [
        ("front34", "ktm-1290-super-duke-r-evo.jpg", "File:KTM 1290 SUPER DUKE R EVO, 49th Tokyo Motorcycle Show (2022).png"),
        ("side", "ktm-1290-super-duke-r-evo-side.jpg", "File:KTM 1290 Super Duke R, right view.jpg"),
        ("engine", "ktm-1290-super-duke-r-evo-engine.jpg", "File:KTM 1290 Super Duke R - Engine.jpg"),
    ],
    "brough-superior-ss100": [
        ("front34", "brough-superior-ss100.jpg", "File:2021 Brough Superior SS100.CH 01.jpg"),
        ("side", "brough-superior-ss100-side.jpg", "File:2021 Brough Superior SS100.CH 02.jpg"),
        ("detail", "brough-superior-ss100-detail.jpg", "File:Paris Motorshow2018 Brough Superior SS100 noBG 02.jpg"),
    ],
}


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
            "size": ((page.get("imageinfo") or [{}])[0].get("width"), (page.get("imageinfo") or [{}])[0].get("height")),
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
    titles = sorted({t for items in PICKS.values() for _, _, t in items})
    credit = {}
    for i in range(0, len(titles), 8):
        credit.update(credits_for(titles[i:i + 8]))
        time.sleep(2)
    missing = [t for t in titles if t not in credit]
    if missing:
        raise SystemExit("missing on Commons: " + ", ".join(missing))
    manifest = {}
    for bid, items in PICKS.items():
        for angle, name, title in items:
            dest = os.path.join(OUT, name)
            if not os.path.exists(dest) or os.path.getsize(dest) < 30000:
                save(title, dest)
                time.sleep(2)
            c = credit[title]
            manifest.setdefault(bid, []).append({
                "src": "assets/bikes/" + name, "angle": angle,
                "author": c["author"], "license": c["license"], "page": c["page"],
                "sourceSize": c["size"],
            })
    json.dump(manifest, open(os.path.join(ROOT, "tools/new_credits.json"), "w"), ensure_ascii=False, indent=2)
    for bid, items in manifest.items():
        print(bid, len(items), [(i["src"].rsplit("/", 1)[-1], i["angle"], i["license"], i["sourceSize"]) for i in items])


if __name__ == "__main__":
    main()
