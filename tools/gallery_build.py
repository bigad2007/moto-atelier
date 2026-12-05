#!/usr/bin/env python3
"""Download the chosen gallery photos, process them, and emit tools/gallery_manifest.json"""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request, hashlib
sys.path.insert(0, "/workspace/moto-atelier/tools")
from gallery_fetch import dl, UA, CACHE

ROOT = "/workspace/moto-atelier"
OUT = os.path.join(ROOT, "assets/bikes")

# id -> list of (source, angle)
#   source: "cur" (existing assets/bikes/<id>.jpg) or "<sheet-key>:<index>" (default key = id)
SEL = {
 "bmw-s1000rr": [("cur", "front34"), ("2", "rear34"), ("3", "cockpit")],
 "bmw-r1300gs": [("cur", "front34"), ("13", "side"), ("7", "rear34"), ("2", "cockpit")],
 "bmw-r90s": [("cur", "action"), ("13", "front34"), ("5", "rear34"), ("14", "cockpit")],
 "ducati-panigale-v4s": [("cur", "front34"), ("1", "side"), ("6", "front34")],
 "ducati-monster": [("cur", "side"), ("0", "front34"), ("1", "rear34")],
 "ducati-1199-panigale": [("cur", "front34"), ("9", "side"), ("11", "rear34")],
 "ducati-916": [("cur", "front34"), ("7", "cockpit"), ("9", "detail")],
 "honda-fireblade-sp": [("cur", "front34"), ("9", "side"), ("1", "front34")],
 "honda-cb1000-hornet": [("cur", "front34")],
 "honda-gold-wing": [("cur", "front34"), ("alt-honda-gold-wing:10", "side"), ("alt-honda-gold-wing:13", "front")],
 "honda-monkey": [("cur", "front34"), ("2", "side"), ("9", "front")],
 "honda-cb750-four": [("cur", "front34"), ("1", "side"), ("13", "cockpit"), ("12", "engine")],
 "kawasaki-ninja-h2r": [("cur", "side"), ("13", "front34"), ("15", "engine")],
 "kawasaki-ninja-zx10r": [("cur", "side"), ("5", "front34"), ("9", "detail")],
 "kawasaki-ninja-500": [("cur", "front34"), ("x-ninja500:1", "action"), ("x-ninja500:2", "side")],
 "kawasaki-z900rs": [("cur", "side"), ("14", "front34"), ("12", "cockpit")],
 "kawasaki-ninja-h2-2015": [("cur", "side"), ("4", "front34"), ("12", "rear34")],
 "kawasaki-gpz900r": [("cur", "front34"), ("13", "side"), ("15", "rear34")],
 "royal-enfield-gt650": [("cur", "front34"), ("0", "rear34"), ("1", "front34")],
 "royal-enfield-himalayan": [("cur", "front34"), ("1", "side")],
 "suzuki-gsxr1000r": [("cur", "side"), ("0", "front34"), ("12", "front")],
 "suzuki-hayabusa": [("cur", "side"), ("12", "front34"), ("4", "rear34")],
 "suzuki-katana": [("cur", "front34"), ("1", "side"), ("10", "detail")],
 "triumph-speed-triple": [("cur", "side"), ("3", "front34")],
 "triumph-bonneville-t120": [("cur", "side"), ("alt-triumph-bonneville-t120:7", "front34")],
 "yamaha-yzf-r9": [("cur", "front34"), ("1", "front34")],
 "yamaha-mt-09": [("cur", "front34"), ("13", "side"), ("4", "front34")],
 "yamaha-xsr900": [("cur", "side"), ("6", "front34"), ("3", "rear34")],
 "yamaha-yzf-r1-2015": [("cur", "front34"), ("11", "side"), ("13", "front")],
 "yamaha-vmax": [("cur", "front34"), ("5", "side"), ("10", "front34")],
 "yamaha-yzf-r6": [("3", "front34"), ("2", "side"), ("9", "rear34")],
}


def load_cands(key):
    if key.startswith(("alt-", "x-")):
        p = os.path.join(CACHE, key + ".json")
        if not os.path.exists(p):
            p = os.path.join(CACHE, f"cand-{key}.json")
    else:
        p = os.path.join(CACHE, f"cand-{key}.json")
    if not os.path.exists(p):
        raise SystemExit(f"missing candidate list {p}")
    return json.load(open(p))


def fetch(url, path, tries=4):
    import time, urllib.error
    if os.path.exists(path) and os.path.getsize(path) > 20000:
        return path
    for i in range(tries):
        try:
            r = subprocess.run(["curl", "-sL", "--max-time", "120", "-w", "%{http_code}",
                                "-A", UA["User-Agent"], "-o", path, url], capture_output=True, text=True)
            code = (r.stdout or "").strip()[-3:]
            size = os.path.getsize(path) if os.path.exists(path) else 0
            if code == "200" and size > 20000:
                return path
            if code == "404":
                return False
            print(f"   HTTP {code} size={size} ({url[-60:]})", flush=True)
            time.sleep(25 * (i + 1))
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                wait = 8 * (i + 1)
                print(f"   {e.code} -> waiting {wait}s")
                time.sleep(wait)
                continue
            raise
    return False


def process(path, dest, maxw=1600):
    from PIL import Image, ImageOps
    im = Image.open(path)
    im = ImageOps.exif_transpose(im).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
    return im.size


def main():
    credits_old = json.load(open(os.path.join(ROOT, "tools/credits.json")))
    manifest = {}
    for bid, items in SEL.items():
        entries = []
        used = set()
        for src, angle in items:
            if src == "cur":
                p = os.path.join(OUT, f"{bid}.jpg")
                c = credits_old.get(bid, {})
                entries.append({
                    "src": f"assets/bikes/{bid}.jpg", "angle": angle,
                    "author": c.get("author", ""), "license": c.get("license", ""), "page": c.get("page", ""),
                })
                continue
            if ":" in src:
                key, idx = src.split(":")
                cands = load_cands(key)
                idx = int(idx)
            else:
                cands = load_cands(bid)
                idx = int(src)
            c = cands[idx]
            name = f"{bid}-{angle}" + ("" if angle not in used else f"-{len(used)}")
            used.add(angle)
            dest = os.path.join(OUT, name + ".jpg")
            if not os.path.exists(dest):
                fname = c["title"].replace("File:", "")
                widths = [w for w in (1280, 1024, 960, 800, 640, 320) if w <= c["w"]] or [320]
                base = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fname)
                src_url = base + f"?width={widths[0]}"
                alt_urls = [base + f"?width={w}" for w in widths[1:]]
                tmp = os.path.join(CACHE, hashlib.sha256(src_url.encode()).hexdigest() + ".orig")
                for i_u, u in enumerate([src_url] + alt_urls):
                    if i_u:
                        time.sleep(3)
                    if fetch(u, tmp, tries=2):
                        break
                else:
                    raise SystemExit("no downloadable thumbnail for " + fname)
                process(tmp, dest)
                time.sleep(5)
            entries.append({
                "src": f"assets/bikes/{name}.jpg", "angle": angle,
                "author": c["author"], "license": c["license"], "page": c["page"],
                "title": c["title"],
            })
        manifest[bid] = entries
        print(bid, len(entries), [e["angle"] for e in entries])
    json.dump(manifest, open(os.path.join(ROOT, "tools/gallery_manifest.json"), "w"), ensure_ascii=False, indent=1)
    print("total images:", sum(len(v) for v in manifest.values()))


if __name__ == "__main__":
    main()
