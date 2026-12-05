#!/usr/bin/env python3
"""Fetch candidate photos for each motorcycle from Wikimedia Commons.

Usage:
  python3 tools/gallery_fetch.py probe <search term> [--limit 24]
  python3 tools/gallery_fetch.py sheet <id> "<search term>" [n]
"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, hashlib

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
CACHE = "/workspace/moto-atelier/tools/.cache"
os.makedirs(CACHE, exist_ok=True)

ALLOWED = re.compile(r"(cc0|cc[- ]?by|public domain|pd-|no restrictions|attribution)", re.I)
BAD = re.compile(r"(logo|badge|emblem|map|diagram|drawing|patent|poster|stamp|interior only)", re.I)
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*")


def safe_id(value):
    """Accept only a plain bike id, so it can never point outside the cache dir."""
    if not value or not SLUG.fullmatch(value):
        raise SystemExit(f"invalid bike id: {value!r}")
    return value


def http_get(url, tries=3):
    """GET a Commons API url as a browser would, backing off if rate limited."""
    req = urllib.request.Request(url, headers={
        "User-Agent": UA["User-Agent"],
        "Accept": "application/json",
        "Accept-Language": "en-US,en;q=0.9",
    })
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))
    return ""


def api(params):
    params = dict(params)
    params.setdefault("format", "json")
    params.setdefault("formatversion", "2")
    url = API + "?" + urllib.parse.urlencode(params)
    if urllib.parse.urlsplit(url).netloc != urllib.parse.urlsplit(API).netloc:
        raise SystemExit(f"refusing to call a host other than Commons: {url}")
    key = os.path.join(CACHE, hashlib.sha256(url.encode()).hexdigest() + ".json")
    if os.path.exists(key):
        return json.load(open(key))
    body = http_get(url)
    if not body:
        raise RuntimeError("empty api response")
    data = json.loads(body)
    json.dump(data, open(key, "w"))
    return data


def strip(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = s.replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " ")
    return " ".join(s.split())


def search(term, limit=40):
    d = api({
        "action": "query", "generator": "search",
        "gsrsearch": f"{term} filetype:bitmap", "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": "640",
    })
    pages = (d.get("query") or {}).get("pages") or []
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii:
            continue
        meta = ii.get("extmetadata") or {}
        lic = strip((meta.get("LicenseShortName") or {}).get("value", ""))
        if ii.get("mime") not in ("image/jpeg", "image/png"):
            continue
        if (ii.get("width") or 0) < 1000 or (ii.get("height") or 0) < 600:
            continue
        if not ALLOWED.search(lic) or BAD.search(p.get("title", "")):
            continue
        out.append({
            "title": p.get("title", ""),
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p.get("title", "").replace(" ", "_")),
            "url": ii.get("url"),
            "thumb": ii.get("thumburl") or ii.get("url"),
            "w": ii.get("width"), "h": ii.get("height"),
            "author": strip((meta.get("Artist") or {}).get("value", "")),
            "license": lic,
            "date": strip((meta.get("DateTimeOriginal") or {}).get("value", ""))[:10],
        })
    # rank: landscape/portrait plausibility, larger files first
    out.sort(key=lambda x: (-(x["w"] * x["h"]), x["title"]))
    return out


def dl(url, path):
    if os.path.exists(path):
        return path
    import subprocess
    subprocess.run(["curl", "-sL", "--max-time", "90", "-A", UA["User-Agent"], "-o", path, url], check=False)
    return path


def sheet(cands, path, cols=4, tile=(320, 240)):
    from PIL import Image, ImageDraw, ImageFont
    rows = (len(cands) + cols - 1) // cols
    W, H = cols * tile[0], rows * tile[1]
    canvas = Image.new("RGB", (W, H), (18, 18, 20))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.load_default(size=26)
    except TypeError:
        font = ImageFont.load_default()
    for i, c in enumerate(cands):
        cx, cy = (i % cols) * tile[0], (i // cols) * tile[1]
        try:
            tmp = os.path.join(CACHE, hashlib.sha256(c["thumb"].encode()).hexdigest() + ".jpg")
            dl(c["thumb"], tmp)
            im = Image.open(tmp).convert("RGB")
            im.thumbnail((tile[0] - 6, tile[1] - 6))
            canvas.paste(im, (cx + (tile[0] - im.width) // 2, cy + (tile[1] - im.height) // 2))
        except Exception as e:
            draw.text((cx + 8, cy + 40), f"ERR {e}"[:30], fill=(255, 120, 120), font=font)
        draw.rectangle([cx + 2, cy + 2, cx + 62, cy + 34], fill=(0, 0, 0))
        draw.text((cx + 8, cy + 4), f"{i}", fill=(255, 210, 90), font=font)
    canvas.save(path, quality=88)
    return path


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "probe":
        term = sys.argv[2]
        lim = 24
        if "--limit" in sys.argv:
            lim = int(sys.argv[sys.argv.index("--limit") + 1])
        cands = search(term, lim)
        print(len(cands), "candidates")
        for i, c in enumerate(cands):
            print(f"[{i}] {c['w']}x{c['h']} {c['license'][:18]:18s} {c['author'][:24]:24s} {c['title']}")
    elif cmd == "sheet":
        bid, term = safe_id(sys.argv[2]), sys.argv[3]
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 16
        cands = search(term, 60)[:n]
        json.dump(cands, open(os.path.join(CACHE, f"cand-{bid}.json"), "w"), ensure_ascii=False, indent=1)
        print(len(cands), "candidates ->", sheet(cands, f"/workspace/moto-atelier/tools/.cache/sheet-{bid}.jpg"))
