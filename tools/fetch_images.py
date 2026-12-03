import urllib.request, urllib.parse, json, time, os, sys, math

PICKS = {
    "kawasaki-ninja-h2": "Kawasaki Ninja H2 (1).jpg",
    "kawasaki-ninja-zx10r": "Kawasaki Ninja ZX-10 R Modelljahr 2024.jpg",
    "kawasaki-ninja-500": "Kawasaki Ninja 500.jpg",
    "kawasaki-z900rs": "Kawasaki Z900RS 2026.jpg",
    "kawasaki-gpz900r": 'The frontview of Kawasaki GPz900R"Ninja" mid-year 1984.jpg',
    "honda-fireblade-sp": "2024 Honda CBR1000RR-R Fireblade SP.jpg",
    "honda-cb1000-hornet": "2025 Honda CB1000 Hornet SP.jpg",
    "honda-gold-wing": "Honda Goldwing - EICMA 2024.jpg",
    "honda-monkey": "2026 Honda Monkey 125 ABS.jpg",
    "honda-cb750-four": "Flickr - ronsaunders47 - HONDA CB750. 1969-2003. 750cc FOUR CYLINDER..jpg",
    "yamaha-yzf-r9": "2025 Yamaha YZF-R9.jpg",
    "yamaha-mt-09": "2024 Yamaha MT-09 Y-AMT.jpg",
    "yamaha-xsr900": "2022 Yamaha XSR900.png",
    "yamaha-vmax": "Yamaha Vmax 1200.jpg",
    "ducati-panigale-v4s": "Ducati Panigale V4 SP.jpg",
    "ducati-monster": "Monster+ 937 a.jpg",
    "ducati-916": "Ducati 916.jpg",
    "bmw-s1000rr": "BMW MOTORRAD S1000RR at 50th Tokyo Motorcycle Show (2023).jpg",
    "bmw-r1300gs": "3 BMW R1300GS 2024-06-07 v2.jpg",
    "bmw-r90s": "BMW R 90-S 1973 Würgau-20190922-RM-110754.jpg",
    "suzuki-hayabusa": "HAYABUSA 2021 limited.jpg",
    "suzuki-gsxr1000r": "Suzuki GSX-R1000R 40th.jpg",
    "suzuki-katana": "Suzuki GSX-1100S Katana.JPG",
    "triumph-speed-triple": "Triumph Speed Triple 1200 RX.jpg",
    "triumph-bonneville-t120": "2017 Bonneville T120 CSNDCC1.jpg",
    "royal-enfield-gt650": "Royal Enfield Continental GT 650.jpg",
    "royal-enfield-himalayan": "Royal-Enfield-Himalayan-450.jpg",
}

OUT = "assets/bikes"
os.makedirs(OUT, exist_ok=True)
UA = "MotoAtelierBot/1.0 (showcase build; contact bigad2007)"
credits = {}

def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:
            print("retry", i, e)
            time.sleep(5 * (i + 1))
    return {}

for slug, title in PICKS.items():
    dest = os.path.join(OUT, slug + ".jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 30000:
        print("skip", slug)
        continue
    d = api({"action": "query", "format": "json", "titles": "File:" + title,
             "prop": "imageinfo", "iiprop": "url|size|extmetadata|user",
             "iiurlwidth": "1800"})
    pages = d.get("query", {}).get("pages", {})
    page = next(iter(pages.values()), {})
    ii = (page.get("imageinfo") or [None])[0]
    if not ii:
        print("MISS", slug, title)
        continue
    url = ii.get("thumburl") or ii["url"]
    meta = ii.get("extmetadata", {})
    def field(k):
        return meta.get(k, {}).get("value", "")
    credits[slug] = {
        "file": title,
        "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(title.replace(" ", "_")),
        "license": field("LicenseShortName"),
        "author": field("Artist"),
        "width": ii.get("thumbwidth"),
        "height": ii.get("thumbheight"),
    }
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            with open(dest, "wb") as f:
                f.write(data)
            print("ok", slug, len(data), credits[slug]["license"])
            break
        except Exception as e:
            print("dl retry", slug, e)
            time.sleep(4 * (attempt + 1))
    time.sleep(1.5)

with open("tools/credits.json", "w") as f:
    json.dump(credits, f, ensure_ascii=False, indent=2)
print("done", len(credits))
