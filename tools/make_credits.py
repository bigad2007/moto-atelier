#!/usr/bin/env python3
"""Regenerate CREDITS.md from the gallery data."""
import json, os

ROOT = "/workspace/moto-atelier"
bikes = json.load(open(os.path.join(ROOT, "data/bikes.json")))
bikes.sort(key=lambda b: (b["brandName"], -b["year"], b["model"]))

L = ["# 이미지 크레딧 · Image Credits", "",
     "`assets/bikes/`의 사진은 모두 [Wikimedia Commons](https://commons.wikimedia.org)에서 가져온 공개 라이선스 이미지입니다.",
     "CC BY / CC BY-SA 이미지는 아래와 같이 저작자를 표시합니다. 같은 정보가 사이트 상세 화면의 사진 하단에도 표시됩니다.", "",
     "All photographs are openly licensed images from Wikimedia Commons. Attribution for CC BY / CC BY-SA appears below and in each detail view.", "",
     "| 모델 · Model | 파일 · File | 각도 | 촬영자 · Author | 라이선스 | 원본 · Source |",
     "| --- | --- | --- | --- | --- | --- |"]

ANGLE = {"side": "측면", "front": "전면", "front34": "전면 3/4", "rear34": "후면 3/4",
         "cockpit": "계기반", "engine": "엔진", "detail": "디테일", "action": "주행"}

n = 0
for b in bikes:
    for im in b["gallery"]:
        n += 1
        name = f'{b["brandName"]} {b["model"]} ({b["year"]})'
        page = im.get("page", "")
        src = f"[Commons]({page})" if page else ""
        L.append(f'| {name} | `{im["src"]}` | {ANGLE.get(im.get("angle"), "")} | {im.get("author","").replace("|","/")} | {im.get("license","")} | {src} |')

L += ["", "라이선스 전문은 각 원본 파일 페이지에서 확인할 수 있습니다. · Full licence texts are on each source page.", ""]
open(os.path.join(ROOT, "CREDITS.md"), "w").write("\n".join(L))
print("credits written:", n, "images")
