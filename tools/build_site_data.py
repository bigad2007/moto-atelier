#!/usr/bin/env python3
"""Merge gallery images + multilingual content into data/bikes.json"""
import json, os, sys
sys.path.insert(0, "/workspace/moto-atelier/tools")
from i18n_bikes import CAT, ENG, SPEC, C

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
MAN = os.path.join(ROOT, "tools/gallery_manifest.json")

R6 = dict(
    id="yamaha-yzf-r6", brand="yamaha", brandName="Yamaha", brandKo="야마하",
    model="YZF-R6", year=2020, category="슈퍼스포츠",
    displacement=599, power="118 ps", torque="61.7 Nm", topSpeed="262 km/h", weight=190,
    engine="수랭 직렬 4기통 DOHC", price=None,
    summary="600cc 슈퍼스포츠의 기준을 만든 이름. 2017년형에서 R1의 공기역학과 전자장비를 물려받아, 마지막까지 미들급 레이스 레플리카의 교과서로 남았다.",
    highlights=["599cc 4기통 · 118 ps", "13,500 rpm까지 뻗는 엔진", "6단 변속 · 슬리퍼 클러치", "2020년을 끝으로 생산 종료"],
    officialUrl="https://www.ysk.co.kr/", officialLabel="야마하 공식 사이트",
    imageCaption="YZF-R6 (2018년형)", addedAt="2026-12-03",
    keywords="와이제트알 식스 미들급 육백 R6", priceCurrency="KRW", era="modern",
)


def main():
    bikes = json.load(open(DATA))
    if not any(b["id"] == "yamaha-yzf-r6" for b in bikes):
        entry_r6 = dict(R6)
        entry_r6["image"] = "assets/bikes/yamaha-yzf-r6-side.jpg"
        bikes.append(entry_r6)
    man = json.load(open(MAN))

    for b in bikes:
        b["gallery"] = man.get(b["id"], [{"src": b.get("image", ""), "angle": "front34"}])
        if not b["gallery"]:
            b["gallery"] = [{"src": b["image"], "angle": "front34"}]
        b["image"] = b["gallery"][0]["src"]
        try:
            from PIL import Image
            with Image.open(os.path.join(ROOT, b["image"])) as im:
                b["imageW"], b["imageH"] = im.size
        except Exception:
            pass
        i18n = {}
        for lang in ("en", "ja", "zh"):
            idx = {"en": 0, "ja": 1, "zh": 2}[lang]
            cat = CAT.get(b["category"])
            eng = ENG.get(b["engine"])
            entry = {
                "category": cat[idx] if cat else b["category"],
                "summary": C[b["id"]][lang][0] if b["id"] in C else b["summary"],
                "highlights": C[b["id"]][lang][1] if b["id"] in C else b["highlights"],
                "engine": eng[idx] if eng else b["engine"],
                "power": SPEC[b["power"]][idx] if b.get("power") in SPEC else b.get("power"),
                "topSpeed": SPEC[b["topSpeed"]][idx] if b.get("topSpeed") in SPEC else b.get("topSpeed"),
            }
            i18n[lang] = entry
        b["i18n"] = i18n

    bikes.sort(key=lambda x: (x["brand"], -x["year"]))
    json.dump(bikes, open(DATA, "w"), ensure_ascii=False, indent=2)
    missing = [b["id"] for b in bikes if b["id"] not in C]
    print(len(bikes), "bikes;", sum(len(b["gallery"]) for b in bikes), "images; missing translations:", missing)
    print("brands:", len({b['brand'] for b in bikes}), "eras:",
          {e: sum(1 for b in bikes if b['era'] == e) for e in ('classic', 'modern', 'latest')})


if __name__ == "__main__":
    main()
