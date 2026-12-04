#!/usr/bin/env python3
"""Append the five machines added on 2026-12-04 to data/bikes.json and the gallery manifest."""
import json, os

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
MAN = os.path.join(ROOT, "tools/gallery_manifest.json")
CRED = os.path.join(ROOT, "tools/new_credits.json")

NEW = [
    dict(
        id="ducati-diavel-v4", brand="ducati", brandName="Ducati", brandKo="두카티",
        model="Diavel V4", year=2026, category="머슬 크루저", displacement=1158,
        power="168 ps", torque="126 Nm", topSpeed=None, weight=223,
        engine="수랭 V형 4기통 V4 그란투리스모", price=48200000,
        summary="크루저의 체형에 두카티의 V4를 얹은 머슬 로드스터. 1,158cc 그란투리스모에서 168마력을 끌어내면서도 신호 대기 중에는 뒤쪽 두 기통을 쉬게 해 조용히 서 있는, 빠르지만 예의 바른 기계다.",
        highlights=[
            "1,158cc V4 그란투리스모 · 168 ps",
            "실린더 휴지 기능 · 6단 두카티 퀵시프트",
            "4출구 머플러 · 240mm 리어 타이어",
            "48,200,000원부터",
        ],
        officialUrl="https://www.ducati.com/ww/en/bikes/diavel/diavel-v4",
        officialLabel="두카티 공식 다이아벨 V4 페이지",
        imageCaption="Diavel V4", addedAt="2026-12-04",
        keywords="디아벨 브이포 두카티 크루저 머슬 로드스터",
        priceCurrency="KRW", era="latest",
    ),
    dict(
        id="harley-sportster-s", brand="harley-davidson", brandName="Harley-Davidson", brandKo="할리데이비슨",
        model="Sportster S", year=2026, category="스포츠 크루저", displacement=1252,
        power="121 hp", torque="125 Nm", topSpeed=None, weight=228,
        engine="수랭 V형 2기통 레볼루션 맥스 1250T", price=26900000,
        summary="스포스터라는 이름은 남기고 공랭의 시대는 접었다. 레볼루션 맥스 1250T 수랭 엔진과 160mm 광폭 앞 타이어, 하이마운트 2-1-2 배기로 다시 태어난 현대의 스포스터는 765mm의 낮은 시트에 121마력을 숨겨 둔다.",
        highlights=[
            "1,252cc Revolution Max 1250T · 121 hp",
            "시트고 765mm · 작동 중량 228kg",
            "코너링 ABS · 트랙션 컨트롤 · 3가지 라이딩 모드",
            "26,900,000원부터",
        ],
        officialUrl="https://www.harley-davidson.com/kr/ko/motorcycles/2026/sportster-s.html",
        officialLabel="할리데이비슨 코리아 2026 Sportster S",
        imageCaption="Sportster S", addedAt="2026-12-04",
        keywords="스포스터 스포츠스터 할리 할리데이비슨 크루저 레볼루션",
        priceCurrency="KRW", era="latest",
    ),
    dict(
        id="royal-enfield-bear-650", brand="royal-enfield", brandName="Royal Enfield", brandKo="로얄엔필드",
        model="Bear 650", year=2026, category="스크램블러", displacement=648,
        power="47.4 ps", torque="56.5 Nm", topSpeed=None, weight=214,
        engine="공랭 병렬 2기통 SOHC", price=8750000,
        summary="1960년 캘리포니아 사막의 빅 베어 런에서 249번 번호판을 달고 결승선을 끊은 이야기에서 출발한 로드 스크램블러. 19인치 앞바퀴와 도립식 포크, 토크를 8% 끌어올린 투인원 배기가 사막의 감각을 지금의 도로로 옮긴다.",
        highlights=[
            "648cc 병렬 트윈 · 47.4 ps",
            "19인치 앞 · 17인치 뒤 듀얼 퍼포즈 타이어",
            "구글 맵 내비게이션 트리퍼 대시",
            "8,750,000원부터",
        ],
        officialUrl="https://www.royalenfield.com/kr/kr/motorcycles/bear-650/",
        officialLabel="로얄엔필드 코리아 베어 650",
        imageCaption="Bear 650", addedAt="2026-12-04",
        keywords="베어 육오공 스크램블러 로얄엔필드 빅베어",
        priceCurrency="KRW", era="latest",
    ),
    dict(
        id="honda-cbx-1000", brand="honda", brandName="Honda", brandKo="혼다",
        model="CBX 1000", year=1978, category="클래식", displacement=1047,
        power="105 ps", torque="83.4 Nm", topSpeed="225 km/h", weight=272,
        engine="공랭 직렬 6기통 DOHC 24밸브", price=None,
        summary="양산차 역사상 가장 넓은 어깨를 가진 직렬 6기통. 1,047cc에서 105마력을 뽑아 1978년 당시 세계에서 가장 빠른 양산차로 등판했고, 여섯 개의 배기관이 모여 내는 소리는 곧 이 기계의 이름이 되었다.",
        highlights=[
            "1,047cc 직렬 6기통 · 105 ps",
            "카뷰레터 6기 · 6-into-2 듀얼 머플러",
            "당시 최고속도 225 km/h",
            "1978–1982년 생산",
        ],
        officialUrl="https://www.hondakorea.co.kr/motorcycle/main/main.do",
        officialLabel="혼다코리아 공식 사이트",
        imageCaption="CBX 1000 (1978)", addedAt="2026-12-04",
        keywords="씨비엑스 육기통 식스 시리즈 혼다 클래식",
        priceCurrency="KRW", era="classic",
    ),
    dict(
        id="kawasaki-z1-900", brand="kawasaki", brandName="Kawasaki", brandKo="카와사키 가와사키",
        model="Z1 900", year=1972, category="클래식 슈퍼바이크", displacement=903,
        power="82 ps", torque="73.5 Nm", topSpeed="210 km/h", weight=246,
        engine="공랭 직렬 4기통 DOHC", price=None,
        summary="1972년, 가와사키가 '세계에서 가장 빠른 양산차'라는 한 문장으로 시장에 던진 903cc 직렬 4기통. Z1은 슈퍼바이크라는 단어가 쓰이기 전에 이미 그 자리를 만들어 둔 기계다.",
        highlights=[
            "903cc 직렬 4기통 · 82 ps",
            "당시 최고속도 210 km/h",
            "5단 변속 · 체인 드라이브",
            "1972–1975년 생산",
        ],
        officialUrl="https://www.kawasaki-motors.com/",
        officialLabel="가와사키 모터스 공식 사이트",
        imageCaption="Z1 900 (1972)", addedAt="2026-12-04",
        keywords="제트원 지 원 지원 900 슈퍼포 가와사키 클래식",
        priceCurrency="KRW", era="classic",
    ),
]


def main():
    bikes = json.load(open(DATA))
    man = json.load(open(MAN))
    cred = json.load(open(CRED))
    have = {b["id"] for b in bikes}
    added = 0
    for entry in NEW:
        if entry["id"] in have:
            continue
        bikes.append(dict(entry))
        added += 1
    for bid, gallery in cred.items():
        man[bid] = gallery
    json.dump(bikes, open(DATA, "w"), ensure_ascii=False, indent=2)
    json.dump(man, open(MAN, "w"), ensure_ascii=False, indent=1)
    print("added", added, "| total", len(bikes), "| manifest bikes", len(man))


if __name__ == "__main__":
    main()
