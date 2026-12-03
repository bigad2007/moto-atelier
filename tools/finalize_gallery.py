#!/usr/bin/env python3
"""Final gallery assembly: writes assets/bikes/*.jpg and tools/gallery_manifest.json"""
import json, os, subprocess, sys, time, urllib.parse
sys.path.insert(0, "/workspace/moto-atelier/tools")
from gallery_fetch import CACHE, UA

ROOT = "/workspace/moto-atelier"
OUT = os.path.join(ROOT, "assets/bikes")

# (bike id, angle, source)
#   source: ("cur",) | ("cand", <json key>, <index>) | ("file", <path>, <credit dict>)
P = [
 ("bmw-s1000rr", "front34", ("cur",)),
 ("bmw-s1000rr", "side",    ("cand", "bmw-s1000rr", 10)),
 ("bmw-s1000rr", "rear34",  ("cand", "bmw-s1000rr", 2)),

 ("bmw-r1300gs", "front34", ("cur",)),
 ("bmw-r1300gs", "side",    ("cand", "bmw-r1300gs", 15)),
 ("bmw-r1300gs", "rear34",  ("cand", "bmw-r1300gs", 7)),
 ("bmw-r1300gs", "cockpit", ("cand", "bmw-r1300gs", 2)),

 ("bmw-r90s", "action",  ("cur",)),
 ("bmw-r90s", "front34", ("cand", "bmw-r90s", 13)),
 ("bmw-r90s", "rear34",  ("cand", "bmw-r90s", 5)),

 ("ducati-panigale-v4s", "front34", ("cur",)),
 ("ducati-panigale-v4s", "side",    ("cand", "ducati-panigale-v4s", 1)),
 ("ducati-panigale-v4s", "front",   ("cand", "ducati-panigale-v4s", 6)),

 ("ducati-monster", "side",    ("cur",)),
 ("ducati-monster", "rear34",  ("cand", "ducati-monster", 1)),

 ("ducati-1199-panigale", "front34", ("cur",)),
 ("ducati-1199-panigale", "side",    ("cand", "ducati-1199-panigale", 9)),
 ("ducati-1199-panigale", "rear34",  ("cand", "ducati-1199-panigale", 11)),

 ("ducati-916", "front34", ("cur",)),
 ("ducati-916", "cockpit", ("cand", "ducati-916", 7)),
 ("ducati-916", "detail",  ("cand", "ducati-916", 9)),

 ("honda-fireblade-sp", "front34", ("cur",)),
 ("honda-fireblade-sp", "front",   ("file", "tools/.cache/fb/f2.jpg",
     {"author": "Chanokchon", "license": "CC BY-SA 4.0",
      "page": "https://commons.wikimedia.org/wiki/File:2023_Honda_CBR1000RR-R_Fireblade_SP_30th_Anniversary_Edition_(20251019).jpg",
      "title": "File:2023 Honda CBR1000RR-R Fireblade SP 30th Anniversary Edition (20251019).jpg"})),
 ("honda-fireblade-sp", "front34:2", ("file", "tools/.cache/fb/f0.jpg",
     {"author": "Chanokchon", "license": "CC BY-SA 4.0",
      "page": "https://commons.wikimedia.org/wiki/File:2023_Honda_CBR1000RR-R_Fireblade_SP_30th_Anniversary_Edition_(20241102).jpg",
      "title": "File:2023 Honda CBR1000RR-R Fireblade SP 30th Anniversary Edition (20241102).jpg"})),

 ("honda-cb1000-hornet", "front34", ("cur",)),

 ("honda-gold-wing", "front34", ("cur",)),
 ("honda-gold-wing", "side",    ("cand", "alt-honda-gold-wing", 10)),

 ("honda-monkey", "front34", ("cur",)),
 ("honda-monkey", "front",   ("cand", "honda-monkey", 9)),

 ("honda-cb750-four", "front34", ("cur",)),
 ("honda-cb750-four", "side",    ("cand", "honda-cb750-four", 1)),
 ("honda-cb750-four", "cockpit", ("cand", "honda-cb750-four", 13)),
 ("honda-cb750-four", "engine",  ("cand", "honda-cb750-four", 12)),

 ("kawasaki-ninja-h2r", "side",    ("cur",)),
 ("kawasaki-ninja-h2r", "front34", ("cand", "kawasaki-ninja-h2r", 13)),
 ("kawasaki-ninja-h2r", "engine",  ("cand", "kawasaki-ninja-h2r", 15)),

 ("kawasaki-ninja-zx10r", "side",   ("cur",)),
 ("kawasaki-ninja-zx10r", "rear34", ("cand", "kawasaki-ninja-zx10r", 7)),
 ("kawasaki-ninja-zx10r", "detail", ("cand", "kawasaki-ninja-zx10r", 9)),

 ("kawasaki-ninja-500", "front34", ("cur",)),
 ("kawasaki-ninja-500", "action",  ("cand", "x-ninja500", 1)),
 ("kawasaki-ninja-500", "front",   ("cand", "x-ninja500", 2)),

 ("kawasaki-z900rs", "side",    ("cur",)),
 ("kawasaki-z900rs", "front34", ("cand", "kawasaki-z900rs", 14)),
 ("kawasaki-z900rs", "cockpit", ("cand", "kawasaki-z900rs", 12)),

 ("kawasaki-ninja-h2-2015", "side",    ("cur",)),
 ("kawasaki-ninja-h2-2015", "front34", ("cand", "kawasaki-ninja-h2-2015", 4)),
 ("kawasaki-ninja-h2-2015", "rear34",  ("cand", "kawasaki-ninja-h2-2015", 12)),

 ("kawasaki-gpz900r", "front34", ("cur",)),
 ("kawasaki-gpz900r", "side",    ("cand", "kawasaki-gpz900r", 13)),
 ("kawasaki-gpz900r", "rear34",  ("cand", "kawasaki-gpz900r", 15)),

 ("royal-enfield-gt650", "front34", ("cur",)),
 ("royal-enfield-gt650", "front",   ("cand", "royal-enfield-gt650", 1)),

 ("royal-enfield-himalayan", "front34", ("cur",)),
 ("royal-enfield-himalayan", "side",    ("cand", "royal-enfield-himalayan", 1)),

 ("suzuki-gsxr1000r", "side",    ("cur",)),
 ("suzuki-gsxr1000r", "front34", ("cand", "suzuki-gsxr1000r", 0)),
 ("suzuki-gsxr1000r", "front",   ("cand", "suzuki-gsxr1000r", 12)),

 ("suzuki-hayabusa", "side",    ("cur",)),
 ("suzuki-hayabusa", "front34", ("cand", "suzuki-hayabusa", 12)),
 ("suzuki-hayabusa", "rear34",  ("cand", "suzuki-hayabusa", 4)),

 ("suzuki-katana", "front34", ("cur",)),
 ("suzuki-katana", "side",    ("cand", "suzuki-katana", 1)),
 ("suzuki-katana", "detail",  ("cand", "suzuki-katana", 10)),

 ("triumph-speed-triple", "side", ("cur",)),

 ("triumph-bonneville-t120", "side",    ("cur",)),
 ("triumph-bonneville-t120", "front34", ("cand", "alt-triumph-bonneville-t120", 7)),

 ("yamaha-yzf-r9", "front34", ("cur",)),
 ("yamaha-yzf-r9", "rear34",  ("cand", "yamaha-yzf-r9", 2)),

 ("yamaha-mt-09", "front34", ("cur",)),
 ("yamaha-mt-09", "side",    ("cand", "yamaha-mt-09", 13)),

 ("yamaha-xsr900", "front34", ("cur",)),
 ("yamaha-xsr900", "front",   ("cand", "yamaha-xsr900", 6)),
 ("yamaha-xsr900", "rear34",  ("cand", "yamaha-xsr900", 3)),

 ("yamaha-yzf-r1-2015", "front34", ("cur",)),
 ("yamaha-yzf-r1-2015", "rear34",  ("cand", "yamaha-yzf-r1-2015", 11)),
 ("yamaha-yzf-r1-2015", "front",   ("cand", "yamaha-yzf-r1-2015", 13)),

 ("yamaha-vmax", "front34", ("cur",)),
 ("yamaha-vmax", "front",   ("cand", "yamaha-vmax", 10)),

 ("yamaha-yzf-r6", "side",    ("file", "tools/.cache/r6/2018_Yamaha_YZF-R6-0.jpg",
     {"author": "Kuro202", "license": "CC BY-SA 4.0",
      "page": "https://commons.wikimedia.org/wiki/File:2018_Yamaha_YZF-R6-0.jpg",
      "title": "File:2018 Yamaha YZF-R6-0.jpg"})),
 ("yamaha-yzf-r6", "front34", ("file", "tools/.cache/r6/2018_Yamaha_R6_white_ver2.jpg",
     {"author": "Kuro202", "license": "CC BY-SA 4.0",
      "page": "https://commons.wikimedia.org/wiki/File:2018_Yamaha_R6_white_ver2.jpg",
      "title": "File:2018 Yamaha R6 white ver2.jpg"})),
 ("yamaha-yzf-r6", "rear34",  ("file", "tools/.cache/r6/2018_YZF-R6_white.jpg",
     {"author": "Kuro202", "license": "CC BY-SA 4.0",
      "page": "https://commons.wikimedia.org/wiki/File:2018_YZF-R6_white.jpg",
      "title": "File:2018 YZF-R6 white.jpg"})),
]


def process(src, dest, maxw=1600):
    from PIL import Image, ImageOps
    im = Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dest, "JPEG", quality=82, optimize=True, progressive=True)


def fetch_cand(c, dest):
    fname = c["title"].replace("File:", "")
    widths = [w for w in (1280, 1024, 960, 800, 640, 320) if w <= c["w"]] or [320]
    base = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fname)
    tmp = os.path.join(CACHE, "fin-" + str(abs(hash(fname))) + ".orig")
    for w in widths:
        subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA["User-Agent"],
                        "-o", tmp, base + f"?width={w}"], check=False)
        if os.path.exists(tmp) and os.path.getsize(tmp) > 30000:
            process(tmp, dest)
            time.sleep(2)
            return True
        time.sleep(6)
    return False


def main():
    old = json.load(open(os.path.join(ROOT, "tools/credits.json")))
    man = {}
    for bid, angle, src in P:
        base_angle = angle.split(":")[0]
        fname = f"{bid}-{base_angle}"
        if src[0] == "cur":
            entry = {"src": f"assets/bikes/{bid}.jpg", "angle": base_angle,
                     "author": old.get(bid, {}).get("author", ""),
                     "license": old.get(bid, {}).get("license", ""),
                     "page": old.get(bid, {}).get("page", "")}
        elif src[0] == "cand":
            jf = os.path.join(CACHE, f"cand-{src[1]}.json")
            if not os.path.exists(jf):
                jf = os.path.join(CACHE, f"{src[1]}.json")
            cands = json.load(open(jf))
            c = cands[src[2]]
            dest = os.path.join(OUT, fname + ".jpg")
            if not os.path.exists(dest) and not fetch_cand(c, dest):
                raise SystemExit(f"could not download {c['title']}")
            entry = {"src": f"assets/bikes/{fname}.jpg", "angle": base_angle,
                     "author": c["author"], "license": c["license"], "page": c["page"]}
        else:
            path, credit = src[1], src[2]
            dest = os.path.join(OUT, fname + ".jpg")
            if not os.path.exists(dest):
                process(path, dest)
            entry = {"src": f"assets/bikes/{fname}.jpg", "angle": base_angle, **credit}
        man.setdefault(bid, []).append(entry)
    json.dump(man, open(os.path.join(ROOT, "tools/gallery_manifest.json"), "w"), ensure_ascii=False, indent=1)
    print("bikes:", len(man), "images:", sum(len(v) for v in man.values()))
    for k, v in man.items():
        print(f"  {k}: {len(v)} {[e['angle'] for e in v]}")


if __name__ == "__main__":
    main()
