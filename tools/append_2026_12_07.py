#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append the three machines added on 2026-12-07."""
import json, os

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
GAL = json.load(open(os.path.join(ROOT, "tools/new_credits.json")))


def gallery(bid):
    return [{"src": g["src"], "angle": g["angle"], "author": g["author"],
             "license": g["license"], "page": g["page"]} for g in GAL[bid]]


NEW = [
    {
        "id": "moto-guzzi-850-le-mans",
        "brand": "moto-guzzi",
        "model": "850 Le Mans",
        "year": 1976,
        "category": "클래식 스포츠",
        "displacement": 844,
        "power": "71 ps / 7,300 rpm",
        "torque": "79 Nm / 6,000 rpm",
        "topSpeed": "209 km/h",
        "weight": 198,
        "engine": "공랭 90° V형 2기통 OHV 푸시로드",
        "price": None,
        "summary": "1975년 밀라노 쇼에서 모습을 드러내고 이듬해부터 팔린, 만델로 델 라리오의 첫 카페 레이서. 리노 톤티가 세운 강철 크레이들 프레임에 844cc 90도 V트윈을 크랭크축이 진행 방향을 향하도록 앉혔고, 앞뒤 브레이크를 이어 붙인 통합 제동은 그해 이탈리아 스포츠바이크의 기준이었다. 오렌지빛 바이키니 페어링과 낮게 깔린 클립온, 209 km/h.",
        "highlights": [
            "844cc 90° V트윈 · 71 ps / 7,300 rpm",
            "리노 톤티 크레이들 프레임 · 카르단 드라이브",
            "브렘보 통합 제동 · 건조중량 198 kg",
            "1976–78 1세대 · 최고속도 209 km/h",
        ],
        "officialUrl": "https://www.motoguzzi.com/en_EN/",
        "officialLabel": "모토구찌 공식 사이트",
        "imageCaption": "850 Le Mans",
        "addedAt": "2026-12-07",
        "brandName": "Moto Guzzi",
        "keywords": "모토구찌 르망 팔백오십 레만 톤티 카페레이서",
        "brandKo": "모토구찌",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Sport",
                "summary": "Shown at the Milan show in 1975 and sold from the following year, Mandello del Lario's first café racer. Lino Tonti's steel cradle frame carries the 844 cc 90° V-twin with its crank set lengthwise, and the linked Brembo brakes were the Italian standard of their day. An orange-tipped bikini fairing, clip-ons low over the tank, 209 km/h.",
                "highlights": [
                    "844 cc 90° V-twin · 71 ps / 7,300 rpm",
                    "Lino Tonti cradle frame · shaft drive",
                    "Linked Brembo brakes · 198 kg dry",
                    "First series, 1976–78 · 209 km/h",
                ],
                "engine": "Air-cooled 90° V-twin OHV, pushrods",
                "power": "71 ps / 7,300 rpm",
                "torque": "79 Nm / 6,000 rpm",
            },
            "ja": {
                "category": "クラシックスポーツ",
                "summary": "1975年のミラノショーに現れ、翌年から売られたマンデッロ・デル・ラリオ初のカフェレーサー。リノ・トンティの鋼管クレードルフレームに844ccの90度Vツインをクランク軸が進行方向を向くように載せ、前後を連動させたブレンボのブレーキは当時のイタリア製スポーツの基準だった。オレンジのバイキニフェアリング、低いクリップオン、209 km/h。",
                "highlights": [
                    "844cc 90° Vツイン・71 ps / 7,300 rpm",
                    "リノ・トンティ クレードルフレーム・シャフトドライブ",
                    "ブレンボ連動ブレーキ・乾燥重量198 kg",
                    "1976–78 前期型・最高速度209 km/h",
                ],
                "engine": "空冷 90° V型2気筒 OHV プッシュロッド",
                "power": "71 ps / 7,300 rpm",
                "torque": "79 Nm / 6,000 rpm",
            },
            "zh": {
                "category": "经典跑车",
                "summary": "1975 年米兰车展亮相、次年开始销售的 Mandello del Lario 首款咖啡骑士。Lino Tonti 的钢制摇篮车架把 844 cc 90° V 双缸以曲轴纵置的方式安放，前后联动的 Brembo 制动是当年意大利跑车的标准。橙色比基尼整流罩、低垂的分离把，209 km/h。",
                "highlights": [
                    "844 cc 90° V 双缸 · 71 ps / 7,300 rpm",
                    "Lino Tonti 摇篮车架 · 轴传动",
                    "Brembo 联动制动 · 干重 198 kg",
                    "1976–78 前期型 · 极速 209 km/h",
                ],
                "engine": "风冷 90° V 型双缸 OHV 推杆",
                "power": "71 ps / 7,300 rpm",
                "torque": "79 Nm / 6,000 rpm",
            },
        },
    },
    {
        "id": "harley-fat-boy",
        "brand": "harley-davidson",
        "model": "Fat Boy",
        "year": 2026,
        "category": "크루저",
        "displacement": 1923,
        "power": "103 hp / 5,020 rpm",
        "torque": "168 Nm / 3,000 rpm",
        "topSpeed": None,
        "weight": 315,
        "engine": "공랭 45° V형 2기통 밀워키에이트 117",
        "price": 45900000,
        "summary": "1989년 처음 나온 팻보이가 2026년형으로 밀워키에이트 117을 얻었다. 1,923cc V트윈이 168 Nm를 3,000rpm에서 쏟아내고, 160mm 앞타이어와 240mm 뒷타이어, 레이크스터 주조 휠이 스팀롤러 실루엣을 만든다. 앞뒤 LED와 라이더 안전 보조는 기본, 시트고는 675mm다.",
        "highlights": [
            "밀워키에이트 117 · 1,923cc · 168 Nm / 3,000 rpm",
            "160mm 앞 · 240mm 뒤 타이어, 레이크스터 휠",
            "공차중량 315 kg · 시트고 675 mm · 19L 탱크",
            "2026년형 45,900,000원부터",
        ],
        "officialUrl": "https://www.harley-davidson.com/kr/ko/motorcycles/fat-boy.html",
        "officialLabel": "할리데이비슨 코리아 공식 모델 페이지",
        "imageCaption": "Fat Boy",
        "addedAt": "2026-12-07",
        "brandName": "Harley-Davidson",
        "keywords": "팻보이 팻보이백십칠 할리데이비슨 크루저 밀워키에이트",
        "brandKo": "할리데이비슨",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Cruiser",
                "summary": "The Fat Boy that arrived in 1989 now carries the Milwaukee-Eight 117. The 1,923 cc V-twin lays down 168 Nm at 3,000 rpm, and a 160 mm front tyre, a 240 mm rear and Lakester cast wheels build the steamroller silhouette. Full LED lighting and rider-safety aids are standard; the seat sits at 675 mm.",
                "highlights": [
                    "Milwaukee-Eight 117 · 1,923 cc · 168 Nm / 3,000 rpm",
                    "160 mm front and 240 mm rear tyres · Lakester wheels",
                    "315 kg in running order · 675 mm seat · 19 L tank",
                    "From KRW 45,900,000 for 2026",
                ],
                "engine": "Air-cooled 45° V-twin Milwaukee-Eight 117",
                "power": "103 hp / 5,020 rpm",
                "torque": "168 Nm / 3,000 rpm",
            },
            "ja": {
                "category": "クルーザー",
                "summary": "1989年に登場したファットボーイが2026年型でミルウォーキーエイト117を得た。1,923ccのVツインが3,000rpmで168 Nmを吐き出し、160mmのフロントタイヤ、240mmのリア、レイクスターの鋳造ホイールがスチームローラーのシルエットを作る。前後LEDとライダー支援は標準、シート高675mm。",
                "highlights": [
                    "ミルウォーキーエイト117・1,923cc・168 Nm / 3,000 rpm",
                    "前160mm・後240mmタイヤ、レイクスター鋳造ホイール",
                    "装備重量315 kg・シート高675 mm・19Lタンク",
                    "2026年型 45,900,000ウォンから",
                ],
                "engine": "空冷 45° V型2気筒 ミルウォーキーエイト117",
                "power": "103 hp / 5,020 rpm",
                "torque": "168 Nm / 3,000 rpm",
            },
            "zh": {
                "category": "巡航车",
                "summary": "1989 年登场的 Fat Boy 在 2026 年款换上 Milwaukee-Eight 117。1,923 cc V 双缸在 3,000 rpm 输出 168 Nm，160 mm 前胎、240 mm 后胎与 Lakester 铸铝轮圈构成压路机般的轮廓。前后 LED 与骑手辅助为标配，座高 675 mm。",
                "highlights": [
                    "Milwaukee-Eight 117 · 1,923 cc · 168 Nm / 3,000 rpm",
                    "前 160 mm、后 240 mm 宽胎 · Lakester 轮圈",
                    "整备质量 315 kg · 座高 675 mm · 19 L 油箱",
                    "2026 年款 4590 万韩元起",
                ],
                "engine": "风冷 45° V 型双缸 Milwaukee-Eight 117",
                "power": "103 hp / 5,020 rpm",
                "torque": "168 Nm / 3,000 rpm",
            },
        },
    },
    {
        "id": "royal-enfield-shotgun-650",
        "brand": "royal-enfield",
        "model": "Shotgun 650",
        "year": 2026,
        "category": "커스텀 크루저",
        "displacement": 648,
        "power": "47 ps / 7,250 rpm",
        "torque": "52.3 Nm / 5,650 rpm",
        "topSpeed": None,
        "weight": 240,
        "engine": "공랭·오일쿨링 SOHC 병렬 2기통",
        "price": 8840000,
        "summary": "커스텀 빌더의 손맛을 공장에서 미리 흉내 낸 미들급. 648cc 병렬 트윈은 47 ps로 요란하지 않지만 5,650rpm에서 52.3 Nm를 밀어내고, 시트와 풋페그를 옮겨 1인승·2인승·투어러로 모습을 바꾼다. 18인치 앞바퀴, 795mm 시트, 240kg의 차체가 낮게 깔린다.",
        "highlights": [
            "648cc 공랭·오일쿨링 병렬 트윈 · 47 ps / 7,250 rpm",
            "솔로·듀오·투어 3가지 모듈 구성",
            "쇼와 USD 포크 · 18인치 앞 / 17인치 뒤 튜브리스",
            "8,840,000원부터",
        ],
        "officialUrl": "https://www.royalenfield.com/kr/kr/motorcycles/shotgun-650/",
        "officialLabel": "로얄엔필드 코리아 공식 모델 페이지",
        "imageCaption": "Shotgun 650",
        "addedAt": "2026-12-07",
        "brandName": "Royal Enfield",
        "keywords": "샷건 육백오십 로얄엔필드 커스텀크루저",
        "brandKo": "로얄엔필드",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Custom Cruiser",
                "summary": "A middleweight that imitates the custom builder's hand at the factory. The 648 cc parallel twin is unhurried at 47 ps but pushes 52.3 Nm at 5,650 rpm, and the seat and footpegs move to make it a solo, a two-up or a tourer. An 18-inch front wheel, a 795 mm seat and 240 kg sit low.",
                "highlights": [
                    "648 cc air-oil cooled parallel twin · 47 ps / 7,250 rpm",
                    "Three module set-ups: solo, duo, tourer",
                    "Showa USD fork · 18-inch front, 17-inch rear, tubeless",
                    "From KRW 8,840,000",
                ],
                "engine": "Air-oil cooled SOHC parallel twin",
                "power": "47 ps / 7,250 rpm",
                "torque": "52.3 Nm / 5,650 rpm",
            },
            "ja": {
                "category": "カスタムクルーザー",
                "summary": "カスタムビルダーの手つきを工場で先回りしたミドル級。648ccの並列2気筒は47 psと控えめだが5,650rpmで52.3 Nmを押し出し、シートとフットペグを移してソロ・2人乗り・ツアラーに姿を変える。18インチのフロントホイール、795mmのシート、240kgの車体が低く構える。",
                "highlights": [
                    "648cc 空冷・油冷 並列2気筒・47 ps / 7,250 rpm",
                    "ソロ・デュオ・ツアラーの3構成",
                    "ショーワUSDフォーク・前18インチ/後17インチ チューブレス",
                    "8,840,000ウォンから",
                ],
                "engine": "空冷・油冷 SOHC 並列2気筒",
                "power": "47 ps / 7,250 rpm",
                "torque": "52.3 Nm / 5,650 rpm",
            },
            "zh": {
                "category": "定制巡航",
                "summary": "把定制车匠的手感先在工厂里做出来的中量级。648 cc 并列双缸 47 ps 并不喧闹，却在 5,650 rpm 推出 52.3 Nm，座垫与脚踏可挪成单人、双人或旅行形态。18 英寸前轮、795 mm 座高与 240 kg 车身压得很低。",
                "highlights": [
                    "648 cc 风冷·油冷 并列双缸 · 47 ps / 7,250 rpm",
                    "单人、双人、旅行三种组合",
                    "Showa 倒立式前叉 · 前 18 英寸 / 后 17 英寸 真空胎",
                    "884 万韩元起",
                ],
                "engine": "风冷·油冷 SOHC 并列双缸",
                "power": "47 ps / 7,250 rpm",
                "torque": "52.3 Nm / 5,650 rpm",
            },
        },
    },
]


def main():
    bikes = json.load(open(DATA))
    have = {b["id"] for b in bikes}
    for entry in NEW:
        if entry["id"] in have:
            print("skip existing", entry["id"])
            continue
        entry = dict(entry)
        gal = gallery(entry["id"])
        entry["image"] = gal[0]["src"]
        from PIL import Image
        im = Image.open(os.path.join(ROOT, entry["image"]))
        entry["imageW"], entry["imageH"] = im.size
        entry["imageCredit"] = {"author": gal[0]["author"], "license": gal[0]["license"], "page": gal[0]["page"]}
        entry["gallery"] = gal
        bikes.append(entry)
        print("added", entry["id"], entry["image"], im.size)
    json.dump(bikes, open(DATA, "w"), ensure_ascii=False, indent=2)
    print("total", len(bikes), "brands", len({b['brand'] for b in bikes}),
          "years", min(b['year'] for b in bikes), max(b['year'] for b in bikes))


if __name__ == "__main__":
    main()
