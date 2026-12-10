#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append the four machines added on 2026-12-10."""
import json, os

from PIL import Image

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
GAL = json.load(open(os.path.join(ROOT, "tools/new_credits.json")))


def gallery(bid):
    return [{"src": g["src"], "angle": g["angle"], "author": g["author"],
             "license": g["license"], "page": g["page"]} for g in GAL[bid]]


def dims(path):
    with Image.open(os.path.join(ROOT, path)) as im:
        return im.size


NEW = [
    {
        "id": "kawasaki-h2-mach-iv",
        "brand": "kawasaki",
        "model": "750 H2 Mach IV",
        "year": 1972,
        "category": "클래식",
        "displacement": 748,
        "power": "74 ps / 6,800 rpm",
        "torque": "77.4 Nm / 6,500 rpm",
        "topSpeed": "192 km/h (당시 테스트)",
        "weight": 192,
        "engine": "공랭 2스트로크 3기통 피스톤포트",
        "price": None,
        "summary": "1969년 H1 마하 III의 성공을 750cc로 키워낸 기계. 공랭 3기통 2스트로크에 미쿠니 30mm 카뷰레터 세 개를 달아 74마력을 냈고, 얇은 스틸 크레이들 프레임은 그 출력을 거의 붙잡지 못했다. 크롬 삼중 배기와 주황색 연료 탱크, 두 개의 스티어링 댐퍼가 이 모델의 표식이며, '위도우 메이커'라는 별명도 여기서 나왔다.",
        "highlights": [
            "748cc 공랭 2스트로크 3기통 · 74 ps / 6,800 rpm",
            "미쿠니 30mm 카뷰레터 3기 · CDI 점화 · 오일 인젝션",
            "건조 192 kg · 1/4마일 12.0초 · 192 km/h",
            "1972–75 · 앞 단일 디스크 · 스티어링 댐퍼 2기",
        ],
        "officialUrl": "https://www.kawasaki.eu/en/about-kawasaki/heritage.html",
        "officialLabel": "카와사키 헤리티지",
        "imageCaption": "750 H2 Mach IV",
        "addedAt": "2026-12-10",
        "brandName": "Kawasaki",
        "keywords": "카와사키 마하 포 칠백오십 H2 삼기통 투스트로크 위도우메이커",
        "brandKo": "카와사키",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic",
                "summary": "The H1 Mach III's success, scaled up to 750 cc. Three air-cooled two-stroke cylinders fed by three 30 mm Mikuni carburettors made 74 hp, and the thin steel cradle frame barely held it. Triple chrome exhausts, an orange tank and two steering dampers mark the model — and earned it the name Widow Maker.",
                "highlights": [
                    "748 cc air-cooled two-stroke triple · 74 ps / 6,800 rpm",
                    "Three 30 mm Mikuni carburettors · CDI ignition · oil injection",
                    "192 kg dry · 12.0 s quarter mile · 192 km/h",
                    "1972–75 · single front disc · two steering dampers",
                ],
                "engine": "Air-cooled two-stroke triple, piston port",
                "power": "74 ps / 6,800 rpm",
                "torque": "77.4 Nm / 6,500 rpm",
                "topSpeed": "192 km/h (period test)",
            },
            "ja": {
                "category": "クラシック",
                "summary": "H1マッハIIIの成功を750ccへ引き上げたマシン。空冷2ストローク3気筒にミクニ30mmキャブレターを3基組み合わせて74psを発生し、細いスチール製クレードルフレームはその出力を抑えきれなかった。クロームの3本出しマフラー、オレンジのタンク、2本のステアリングダンパーがこのモデルの印で、『ウィドウメイカー』の異名もここから生まれた。",
                "highlights": [
                    "748cc 空冷2ストローク3気筒・74 ps/6,800 rpm",
                    "ミクニ30mmキャブレター×3・CDI点火・オイル噴射",
                    "乾燥192 kg・1/4マイル12.0秒・192 km/h",
                    "1972–75・フロントシングルディスク・ダンパー2本",
                ],
                "engine": "空冷2ストローク3気筒 ピストンポート",
                "power": "74 ps/6,800 rpm",
                "torque": "77.4 Nm/6,500 rpm",
                "topSpeed": "192 km/h(当時テスト)",
            },
            "zh": {
                "category": "经典",
                "summary": "把 1969 年 H1 Mach III 的成功放大到 750 cc 的车型。风冷三缸两冲程配三只米库尼 30 mm 化油器，输出 74 ps，纤细的钢制摇篮车架几乎无法约束它，'寡妇制造者' 的名字由此而来。镀铬三出排气、橙色油箱与两根转向阻尼器是它的标记。",
                "highlights": [
                    "748 cc 风冷两冲程三缸 · 74 ps / 6,800 rpm",
                    "米库尼 30 mm 化油器 ×3 · CDI 点火 · 机油喷射",
                    "干重 192 kg · 1/4 英里 12.0 秒 · 192 km/h",
                    "1972–75 · 前单碟 · 两根转向阻尼器",
                ],
                "engine": "风冷两冲程三缸 活塞阀",
                "power": "74 ps / 6,800 rpm",
                "torque": "77.4 Nm / 6,500 rpm",
                "topSpeed": "192 km/h（当年实测）",
            },
        },
    },
    {
        "id": "honda-cbr900rr",
        "brand": "honda",
        "model": "CBR900RR Fireblade",
        "year": 1992,
        "category": "클래식 슈퍼스포츠",
        "displacement": 893,
        "power": "124 ps / 10,500 rpm",
        "torque": "88 Nm / 10,000 rpm",
        "topSpeed": "264 km/h (당시 테스트)",
        "weight": 185,
        "engine": "수랭 4스트로크 직렬 4기통 DOHC 16밸브",
        "price": None,
        "summary": "600cc급 무게에 893cc 엔진을 얹어 슈퍼스포츠의 공식을 다시 쓴 기계. 건조 185kg, 124마력, 16인치 앞바퀴와 짧은 휠베이스로 1,000cc 머신보다 거친 가속을 만들어냈고, 알루미늄 트윈스파 프레임은 이후 모든 리터 스포츠가 따라간 기준이 됐다. 이름은 소문자로 이어 붙인 'Fireblade'.",
        "highlights": [
            "893cc 수랭 직렬 4기통 DOHC · 124 ps / 10,500 rpm",
            "알루미늄 트윈스파 · 16인치 전륜 · 건조 185 kg",
            "최고속 264 km/h · 1/4마일 10.3초(당시 테스트)",
            "1992 · 슈퍼스포츠 경량화의 기준을 세운 해",
        ],
        "officialUrl": "https://global.honda/en/CBR/models/1992_cbr900rr/",
        "officialLabel": "혼다 글로벌 CBR 아카이브",
        "imageCaption": "CBR900RR Fireblade",
        "addedAt": "2026-12-10",
        "brandName": "Honda",
        "keywords": "혼다 파이어블레이드 시비알 구백 알알 1992",
        "brandKo": "혼다",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Supersport",
                "summary": "893 cc in a 600-class chassis, and the supersport formula was rewritten. At 185 kg dry with 124 hp, a 16-inch front wheel and a short wheelbase, it accelerated harder than a litre bike, and its aluminium twin-spar frame set the reference every big sport bike has followed since. The model name runs together in lower case: Fireblade.",
                "highlights": [
                    "893 cc liquid-cooled inline four · 124 ps / 10,500 rpm",
                    "Aluminium twin-spar · 16-inch front wheel · 185 kg dry",
                    "264 km/h top speed · 10.3 s quarter mile (period test)",
                    "1992 · the year supersport weight was reset",
                ],
                "engine": "Liquid-cooled four-stroke inline four, DOHC 16-valve",
                "power": "124 ps / 10,500 rpm",
                "torque": "88 Nm / 10,000 rpm",
                "topSpeed": "264 km/h (period test)",
            },
            "ja": {
                "category": "クラシックスーパースポーツ",
                "summary": "600ccクラスの車重に893ccエンジンを載せ、スーパースポーツの常識を書き換えたマシン。乾燥185kg、124ps、16インチのフロントホイールと短いホイールベースでリッター車以上の加速を生み、アルミツインスパーフレームは以後の大型スポーツの基準となった。車名は小文字で綴る『Fireblade』。",
                "highlights": [
                    "893cc 水冷並列4気筒 DOHC・124 ps/10,500 rpm",
                    "アルミツインスパー・16インチ前輪・乾燥185 kg",
                    "最高速264 km/h・1/4マイル10.3秒(当時テスト)",
                    "1992・スーパースポーツの軽量化基準となった年",
                ],
                "engine": "水冷4ストローク並列4気筒 DOHC 16バルブ",
                "power": "124 ps/10,500 rpm",
                "torque": "88 Nm/10,000 rpm",
                "topSpeed": "264 km/h(当時テスト)",
            },
            "zh": {
                "category": "经典超跑",
                "summary": "把 893 cc 发动机装进 600 cc 级车身，重写了超跑的定义。干重 185 kg、124 ps，16 英寸前轮与短轴距让它的加速胜过当时的公升级，铝合金双翼梁车架此后成为所有大型跑车的基准。车名以小写连写：Fireblade。",
                "highlights": [
                    "893 cc 水冷直列四缸 DOHC · 124 ps / 10,500 rpm",
                    "铝合金双翼梁 · 16 英寸前轮 · 干重 185 kg",
                    "极速 264 km/h · 1/4 英里 10.3 秒（当年实测）",
                    "1992 · 超跑轻量化标准的起点",
                ],
                "engine": "水冷四冲程直列四缸 DOHC 16 气门",
                "power": "124 ps / 10,500 rpm",
                "torque": "88 Nm / 10,000 rpm",
                "topSpeed": "264 km/h（当年实测）",
            },
        },
    },
    {
        "id": "aprilia-rsv4-factory",
        "brand": "aprilia",
        "model": "RSV4 Factory 1100",
        "year": 2026,
        "category": "슈퍼바이크",
        "displacement": 1099,
        "power": "220 ps / 13,000 rpm",
        "torque": "127 Nm / 10,800 rpm",
        "topSpeed": None,
        "weight": 204,
        "engine": "수랭 4스트로크 65° V4 DOHC 16밸브",
        "price": None,
        "summary": "MotoGP에서 내려온 일체형 윙렛과 65도 V4를 품은 아프릴리아의 기함. 2026년형은 스로틀 바디를 52mm로 넓히고 연료 압력과 배기를 다시 다듬어 유로5+를 통과하면서 220마력까지 올렸다. 외팔 스윙암, 오린스 전자 서스펜션, 6축 IMU 기반의 예측형 전자 제어가 이 차의 성격을 만든다.",
        "highlights": [
            "1,099cc 수랭 65° V4 · 220 ps / 13,000 rpm",
            "127 Nm / 10,800 rpm · 습중량 204 kg",
            "MotoGP 스타일 일체형 윙렛 · 오린스 스마트 EC 2.0",
            "2026년형 · 유로5+ · 6축 IMU 기반 APRC",
        ],
        "officialUrl": "https://prtimes.jp/main/html/rd/p/000000235.000041137.html",
        "officialLabel": "피아지오 그룹 공식 발표",
        "imageCaption": "RSV4 Factory 1100",
        "addedAt": "2026-12-10",
        "brandName": "Aprilia",
        "keywords": "아프릴리아 알에스브이포 팩토리 밀리백 V4",
        "brandKo": "아프릴리아",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Superbike",
                "summary": "Aprilia's flagship, with MotoGP-derived winglets and a 65-degree V4 at its centre. For 2026 the throttle bodies grew to 52 mm and the exhaust and fuel pressure were reworked, so it clears Euro5+ while making 220 hp. A single-sided swingarm, Öhlins electronic suspension and predictive electronics built on a six-axis IMU define how it behaves.",
                "highlights": [
                    "1,099 cc liquid-cooled 65° V4 · 220 ps / 13,000 rpm",
                    "127 Nm / 10,800 rpm · 204 kg wet",
                    "MotoGP-style integrated winglets · Öhlins Smart EC 2.0",
                    "2026 model · Euro5+ · six-axis IMU APRC",
                ],
                "engine": "Liquid-cooled four-stroke 65° V4, DOHC 16-valve",
                "power": "220 ps / 13,000 rpm",
                "torque": "127 Nm / 10,800 rpm",
                "topSpeed": None,
            },
            "ja": {
                "category": "スーパーバイク",
                "summary": "MotoGP由来の一体型ウィングレットと65度V4を収めたアプリリアの旗艦。2026年型はスロットルボディを52mmに拡大し、燃料圧と排気を改めてユーロ5+をクリアしながら220psまで引き上げた。片持ちスイングアーム、オーリンズの電子制御サスペンション、6軸IMUによる予測型電子制御がこのマシンの性格をつくる。",
                "highlights": [
                    "1,099cc 水冷65°V4・220 ps/13,000 rpm",
                    "127 Nm/10,800 rpm・車両重量204 kg",
                    "MotoGPスタイル一体型ウィングレット・オーリンズ スマートEC 2.0",
                    "2026年型・ユーロ5+・6軸IMU搭載APRC",
                ],
                "engine": "水冷4ストローク65°V4 DOHC 16バルブ",
                "power": "220 ps/13,000 rpm",
                "torque": "127 Nm/10,800 rpm",
                "topSpeed": None,
            },
            "zh": {
                "category": "超级跑车",
                "summary": "承载 MotoGP 一体式翼片与 65° V4 的阿普利亚旗舰。2026 年款把节气门口径扩大到 52 mm，并重新调校燃油压力与排气，在满足 Euro5+ 的同时输出提升到 220 ps。单摇臂、Öhlins 电子悬挂与基于六轴 IMU 的预测式电控，决定了它的性格。",
                "highlights": [
                    "1,099 cc 水冷 65° V4 · 220 ps / 13,000 rpm",
                    "127 Nm / 10,800 rpm · 整备质量 204 kg",
                    "MotoGP 风格一体式翼片 · Öhlins Smart EC 2.0",
                    "2026 年款 · Euro5+ · 六轴 IMU 的 APRC",
                ],
                "engine": "水冷四冲程 65° V4 DOHC 16 气门",
                "power": "220 ps / 13,000 rpm",
                "torque": "127 Nm / 10,800 rpm",
                "topSpeed": None,
            },
        },
    },
    {
        "id": "bimota-kb4",
        "brand": "bimota",
        "model": "KB4",
        "year": 2025,
        "category": "스포츠 투어러",
        "displacement": 1043,
        "power": "142 ps / 10,000 rpm",
        "torque": "111 Nm / 8,000 rpm",
        "topSpeed": None,
        "weight": 194,
        "engine": "수랭 4스트로크 직렬 4기통 DOHC 16밸브",
        "price": None,
        "summary": "가와사키의 1,043cc 직렬 4기통을 받아 비모타가 리미니 작업장에서 손으로 빚은 스포츠 투어러. 강철 트렐리스에 알루미늄 빌렛 플레이트를 붙인 프레임, 오린스 NIX30 포크와 TTX36 쇼크, 브렘보 스타일마 캘리퍼를 걸었고 완성차 무게는 194kg이다. 한 해 수백 대만 만들어지는 하이엔드 커스텀에 가까운 시리얼 모델.",
        "highlights": [
            "1,043cc 수랭 직렬 4기통 · 142 ps / 10,000 rpm",
            "111 Nm / 8,000 rpm · 차량 중량 194 kg",
            "강철 트렐리스 + 알루미늄 빌렛 플레이트 프레임",
            "오린스 NIX30·TTX36 · 브렘보 스타일마",
        ],
        "officialUrl": "https://www.bimota.com/uk/en/kb4",
        "officialLabel": "비모타 공식 KB4 페이지",
        "imageCaption": "KB4",
        "addedAt": "2026-12-10",
        "brandName": "Bimota",
        "keywords": "비모타 케이비포 리미니 카와사키 엔진",
        "brandKo": "비모타",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Sport Tourer",
                "summary": "A Kawasaki 1,043 cc inline four clothed by hand in Bimota's Rimini workshop. A steel trellis tied to aluminium billet plates carries Öhlins NIX30 forks, a TTX36 shock and Brembo Stylema calipers, and the finished machine weighs 194 kg. A serial model closer to high-end custom work, built in the hundreds each year.",
                "highlights": [
                    "1,043 cc liquid-cooled inline four · 142 ps / 10,000 rpm",
                    "111 Nm / 8,000 rpm · 194 kg curb mass",
                    "Steel trellis with aluminium billet plate frame",
                    "Öhlins NIX30 and TTX36 · Brembo Stylema",
                ],
                "engine": "Liquid-cooled four-stroke inline four, DOHC 16-valve",
                "power": "142 ps / 10,000 rpm",
                "torque": "111 Nm / 8,000 rpm",
                "topSpeed": None,
            },
            "ja": {
                "category": "スポーツツアラー",
                "summary": "カワサキの1,043cc並列4気筒を、ビモータがリミニの工房で手作業でまとったスポーツツアター。スチールトレリスにアルミビレットプレートを組み合わせたフレームに、オーリンズNIX30フォークとTTX36ショック、ブレンボ スタイルマを装着し、車両重量は194kg。年間数百台のみ造られる、ハイエンドカスタムに近いシリアルモデル。",
                "highlights": [
                    "1,043cc 水冷並列4気筒・142 ps/10,000 rpm",
                    "111 Nm/8,000 rpm・車両重量194 kg",
                    "スチールトレリス+アルミビレットプレートフレーム",
                    "オーリンズNIX30・TTX36・ブレンボ スタイルマ",
                ],
                "engine": "水冷4ストローク並列4気筒 DOHC 16バルブ",
                "power": "142 ps/10,000 rpm",
                "torque": "111 Nm/8,000 rpm",
                "topSpeed": None,
            },
            "zh": {
                "category": "运动旅行",
                "summary": "以川崎 1,043 cc 直列四缸为心，在 Bimota 里米尼工坊手工打造的运动旅行车。钢制桁架搭配铝制切削板车架，Öhlins NIX30 前叉、TTX36 后避震与 Brembo Stylema 卡钳，整备质量 194 kg。年产仅数百台，更接近高端定制的序列车型。",
                "highlights": [
                    "1,043 cc 水冷直列四缸 · 142 ps / 10,000 rpm",
                    "111 Nm / 8,000 rpm · 整备质量 194 kg",
                    "钢制桁架 + 铝制切削板车架",
                    "Öhlins NIX30、TTX36 · Brembo Stylema",
                ],
                "engine": "水冷四冲程直列四缸 DOHC 16 气门",
                "power": "142 ps / 10,000 rpm",
                "torque": "111 Nm / 8,000 rpm",
                "topSpeed": None,
            },
        },
    },
]


def main():
    data = json.load(open(DATA))
    existing = {b["id"] for b in data}
    for b in NEW:
        if b["id"] in existing:
            raise SystemExit("already present: " + b["id"])
        gallery_items = gallery(b["id"])
        hero = gallery_items[0]["src"]
        w, h = dims(hero)
        b["image"] = hero
        b["imageW"] = w
        b["imageH"] = h
        b["imageCredit"] = {k: gallery_items[0][k] for k in ("author", "license", "page")}
        b["gallery"] = gallery_items
        data.append(b)
    json.dump(data, open(DATA, "w"), ensure_ascii=False, indent=2)
    print("total", len(data), "brands", len({b["brand"] for b in data}))


if __name__ == "__main__":
    main()
