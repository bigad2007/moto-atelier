import urllib.request, urllib.parse, json, sys, time

def fetch(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "MotoAtelierBot/1.0 (educational showcase; contact bigad2007)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if i == tries - 1:
                print("  !! failed:", e)
                return {}
            time.sleep(5 * (i + 1))
    return {}

def search(q, n=6):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"filetype:bitmap {q}", "gsrnamespace": "6", "gsrlimit": n,
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1600"})
    d = fetch(url)
    out = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]
        lic = ii["extmetadata"].get("LicenseShortName", {}).get("value", "?")
        out.append((p["title"].replace("File:", ""), f'{ii["width"]}x{ii["height"]}', lic))
    return out

for q in sys.argv[1:]:
    print("==" + q)
    for t in search(q):
        print("  |", " | ".join(map(str, t)))
    time.sleep(3)
