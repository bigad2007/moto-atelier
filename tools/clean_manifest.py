#!/usr/bin/env python3
"""Normalise gallery credits and drop entries whose file is missing."""
import html, json, os, re

ROOT = "/workspace/moto-atelier"
MAN = os.path.join(ROOT, "tools/gallery_manifest.json")


def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = html.unescape(s)
    s = re.sub(r"^\s*User:", "", s)
    return " ".join(s.split())


def main():
    man = json.load(open(MAN))
    dropped, fixed = [], 0
    for bid, gallery in list(man.items()):
        keep = []
        for e in gallery:
            src = e.get("src", "")
            if not os.path.exists(os.path.join(ROOT, src)):
                dropped.append(src)
                continue
            author = clean(e.get("author"))
            if author != (e.get("author") or ""):
                fixed += 1
            e["author"] = author or "Wikimedia Commons"
            e["license"] = clean(e.get("license"))
            e["page"] = clean(e.get("page"))
            keep.append(e)
        if keep:
            man[bid] = keep
        else:
            man.pop(bid)
    json.dump(man, open(MAN, "w"), ensure_ascii=False, indent=1)
    print("authors normalised:", fixed, "| dropped:", dropped)


if __name__ == "__main__":
    main()
