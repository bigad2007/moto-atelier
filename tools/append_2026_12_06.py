#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append the five machines added on 2026-12-06 and fix the W800 brand spelling."""
import json, os

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
GAL = json.load(open(os.path.join(ROOT, "tools/new_credits.json")))


def gallery(bid):
    out = []
    for g in GAL[bid]:
        out.append({"src": g["src"], "angle": g["angle"], "author": g["author"],
                    "license": g["license"], "page": g["page"]})
    return out


NEW = [
    {
        "id": "ducati-streetfighter-v4s",
        "brand": "ducati",
        "model": "Streetfighter V4 S",
        "year": 2026,
        "category": "하이퍼 네이키드",
        "displacement": 1103,
        "power": "213.9 ps / 13,500 rpm",
        "torque": "120 Nm / 11,250 rpm",
        "topSpeed": None,
        "weight": 189,
        "engine": "수랭 V형 4기통 데스모세디치 스트라달레",
        "price": 48000000,
        "summary": "파니갈레 V4의 껍데기를 벗겨 낸 Fight Formula의 최신판. 1,103cc 데스모세디치 스트라달레가 213.9 ps를 토해내고, 189 kg의 차체가 1.13이라는 마력 대비 중량비를 만든다. 새 윙렛과 Öhlins 스마트 EC 3.0이 거친 노면까지 매끄럽게 다룬다.",
        "highlights": [
            "1,103cc 데스모세디치 스트라달레 V4 · 213.9 ps / 13,500 rpm",
            "Öhlins NIX30·TTX36 S-EC 3.0 전자 서스펜션",
            "189 kg · 마력 대비 중량비 1.13 · 포지드 휠",
            "48,000,000원부터",
        ],
        "officialUrl": "https://www.ducati-korea.com/bikes/index.php?idx=39",
        "officialLabel": "두카티 코리아 공식 모델 페이지",
        "imageCaption": "Streetfighter V4 S",
        "addedAt": "2026-12-06",
        "brandName": "Ducati",
        "keywords": "스트리트파이터 브이포에스 파이터 하이퍼네이키드",
        "brandKo": "두카티",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Hyper Naked",
                "summary": "The Fight Formula at its newest: a Panigale V4 stripped of its bodywork. The 1,103 cc Desmosedici Stradale makes 213.9 ps, and 189 kg gives a power-to-weight ratio of 1.13. New winglets and Öhlins Smart EC 3.0 suspension keep even a rough surface composed.",
                "highlights": [
                    "1,103 cc Desmosedici Stradale V4 · 213.9 ps / 13,500 rpm",
                    "Öhlins NIX30 and TTX36 S-EC 3.0 electronic suspension",
                    "189 kg · power-to-weight 1.13 · forged wheels",
                    "From KRW 48,000,000",
                ],
                "engine": "Liquid-cooled V4 Desmosedici Stradale",
                "power": "213.9 ps / 13,500 rpm",
            },
            "ja": {
                "category": "ハイパーネイキッド",
                "summary": "パニガーレV4の外装を剥いだファイト・フォーミュラの最新形。1,103ccデスモセディチ・ストラダーレが213.9 psを放ち、189 kgの車体が1.13というパワーウェイトレシオを生む。新しいウィングレットとオーリンズSmart EC 3.0が荒れた路面までまとめる。",
                "highlights": [
                    "1,103cc デスモセディチ・ストラダーレ V4・213.9 ps / 13,500 rpm",
                    "オーリンズ NIX30・TTX36 S-EC 3.0 電子制御サスペンション",
                    "189 kg・パワーウェイトレシオ1.13・鍛造ホイール",
                    "48,000,000ウォンから",
                ],
                "engine": "水冷 V型4気筒 デスモセディチ・ストラダーレ",
                "power": "213.9 ps / 13,500 rpm",
            },
            "zh": {
                "category": "超级街车",
                "summary": "脱去 Panigale V4 外衣的 Fight Formula 最新形态。1,103 cc Desmosedici Stradale 输出 213.9 ps，189 kg 的车身构成 1.13 的推重比；新定风翼与 Öhlins Smart EC 3.0 电子避震把粗糙路面也收拾得服帖。",
                "highlights": [
                    "1,103 cc Desmosedici Stradale V4 · 213.9 ps / 13,500 rpm",
                    "Öhlins NIX30·TTX36 S-EC 3.0 电子避震",
                    "189 kg · 推重比 1.13 · 锻造轮圈",
                    "4800 万韩元起",
                ],
                "engine": "液冷 V 型四缸 Desmosedici Stradale",
                "power": "213.9 ps / 13,500 rpm",
            },
        },
    },
    {
        "id": "yamaha-mt-07",
        "brand": "yamaha",
        "model": "MT-07 Y-AMT",
        "year": 2026,
        "category": "네이키드",
        "displacement": 689,
        "power": "73.4 ps / 8,750 rpm",
        "torque": "68 Nm / 6,500 rpm",
        "topSpeed": None,
        "weight": 186,
        "engine": "수랭 병렬 2기통 DOHC 270° 크랭크 CP2",
        "price": 12800000,
        "summary": "4세대 MT-07에 야마하의 자동변속 Y-AMT를 얹은 모델. 클러치 레버와 변속 페달 없이 달리면서도 왼손 시소 스위치로 직접 기어를 바꿀 수 있고, 크루즈 컨트롤과 5인치 TFT가 장거리를 편하게 만든다. 689cc CP2 트윈의 73.4 ps는 그대로다.",
        "highlights": [
            "689cc CP2 병렬 2기통 · 73.4 ps / 8,750 rpm",
            "Y-AMT 자동변속 · 크루즈 컨트롤",
            "인버티드 포크 · 레이디얼 캘리퍼 · 5인치 TFT",
            "12,800,000원",
        ],
        "officialUrl": "https://www.ysk.co.kr/model/goods.php?idx=18&cat_no=2",
        "officialLabel": "야마하 공식 모델 페이지",
        "imageCaption": "MT-07 Y-AMT",
        "addedAt": "2026-12-06",
        "brandName": "Yamaha",
        "keywords": "엠티영공칠 와이에이엠티 오토매틱 자동변속 네이키드",
        "brandKo": "야마하",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Naked",
                "summary": "The fourth-generation MT-07 with Yamaha's Y-AMT. Ride without a clutch lever or shift pedal, or work the left-hand see-saw switch yourself; cruise control and a 5-inch TFT make distance easy. The 689 cc CP2 twin still makes 73.4 ps.",
                "highlights": [
                    "689 cc CP2 parallel twin · 73.4 ps / 8,750 rpm",
                    "Y-AMT automated shifting · cruise control",
                    "Upside-down fork · radial calipers · 5-inch TFT",
                    "KRW 12,800,000",
                ],
                "engine": "Liquid-cooled parallel-twin DOHC CP2, 270° crank",
                "power": "73.4 ps / 8,750 rpm",
            },
            "ja": {
                "category": "ネイキッド",
                "summary": "4代目MT-07にヤマハの自動変速Y-AMTを載せたモデル。クラッチレバーと変速ペダルなしで走れ、左のシーソースイッチで自分で変速することもできる。クルーズコントロールと5インチTFTが長距離を楽にする。689cc CP2ツインの73.4 psはそのまま。",
                "highlights": [
                    "689cc CP2 並列2気筒・73.4 ps / 8,750 rpm",
                    "Y-AMT 自動変速・クルーズコントロール",
                    "倒立フォーク・ラジアルキャリパー・5インチTFT",
                    "12,800,000ウォン",
                ],
                "engine": "水冷 並列2気筒 DOHC CP2 270°クランク",
                "power": "73.4 ps / 8,750 rpm",
            },
            "zh": {
                "category": "街车",
                "summary": "第四代 MT-07 配上 Yamaha 的 Y-AMT 自动变速。没有离合拉杆与换挡脚踏也能骑行，左手跷板开关还能自己换挡；定速巡航与 5 英寸 TFT 让长途变轻松。689 cc CP2 双缸的 73.4 ps 原样保留。",
                "highlights": [
                    "689 cc CP2 并列双缸 · 73.4 ps / 8,750 rpm",
                    "Y-AMT 自动变速 · 定速巡航",
                    "倒立式前叉 · 辐射卡钳 · 5 英寸 TFT",
                    "1280 万韩元",
                ],
                "engine": "液冷 并列双缸 DOHC CP2 270° 曲轴",
                "power": "73.4 ps / 8,750 rpm",
            },
        },
    },
    {
        "id": "royal-enfield-classic-350",
        "brand": "royal-enfield",
        "model": "Classic 350",
        "year": 2026,
        "category": "모던 클래식",
        "displacement": 349,
        "power": "20.2 ps / 6,100 rpm",
        "torque": "27 Nm / 4,000 rpm",
        "topSpeed": None,
        "weight": 195,
        "engine": "공랭·유냉 단기통 SOHC J시리즈",
        "price": 5830000,
        "summary": "1950년형 G2의 실루엣을 오늘의 J 플랫폼에 옮긴 로열엔필드의 주력. 349cc 단기통이 20.2 ps와 27 Nm를 낮은 회전에서 조용히 내놓고, 5단 변속과 805 mm 시트가 도심과 시골길을 같은 속도로 지나게 한다.",
        "highlights": [
            "349cc 공랭·유냉 단기통 · 20.2 ps / 6,100 rpm",
            "1950년 G2에서 이어진 실루엣 · 7가지 컬러",
            "어시스트 & 슬리퍼 클러치 · USB 타입C · 듀얼 ABS",
            "5,830,000원부터",
        ],
        "officialUrl": "https://www.royalenfield.com/kr/kr/motorcycles/classic-350/",
        "officialLabel": "로열엔필드 코리아 공식 모델 페이지",
        "imageCaption": "Classic 350",
        "addedAt": "2026-12-06",
        "brandName": "Royal Enfield",
        "keywords": "클래식쓰리백오십 클래식350 모던클래식 로얄엔필드",
        "brandKo": "로얄엔필드",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Modern Classic",
                "summary": "The mainstay of Royal Enfield, carrying the 1950 G2 silhouette onto today's J platform. A 349 cc single delivers 20.2 ps and 27 Nm low in the rev range, while a five-speed box and an 805 mm seat let the city and the back road pass at the same pace.",
                "highlights": [
                    "349 cc air-oil cooled single · 20.2 ps / 6,100 rpm",
                    "A silhouette inherited from the 1950 G2 · seven colours",
                    "Assist & slipper clutch · USB Type-C · dual-channel ABS",
                    "From KRW 5,830,000",
                ],
                "engine": "Air-oil cooled single SOHC, J series",
                "power": "20.2 ps / 6,100 rpm",
            },
            "ja": {
                "category": "モダンクラシック",
                "summary": "1950年型G2のシルエットを現在のJプラットフォームに移したロイヤルエンフィールドの主力。349cc単気筒が20.2 psと27 Nmを低回転から静かに出し、5速と805 mmのシートが街と田舎道を同じ速度で通過させる。",
                "highlights": [
                    "349cc 空冷・油冷 単気筒・20.2 ps / 6,100 rpm",
                    "1950年G2から続くシルエット・7色",
                    "アシスト&スリッパークラッチ・USB Type-C・デュアルABS",
                    "5,830,000ウォンから",
                ],
                "engine": "空冷・油冷 単気筒 SOHC Jシリーズ",
                "power": "20.2 ps / 6,100 rpm",
            },
            "zh": {
                "category": "现代经典",
                "summary": "把 1950 年 G2 的轮廓搬到今日 J 平台的 Royal Enfield 主力。349 cc 单缸在低转就安静地给出 20.2 ps 与 27 Nm，五挡变速箱与 805 mm 座高让市区与乡道以同样的节奏流过。",
                "highlights": [
                    "349 cc 风冷·油冷 单缸 · 20.2 ps / 6,100 rpm",
                    "承自 1950 年 G2 的轮廓 · 七种配色",
                    "辅助滑动离合 · USB Type-C · 双通道 ABS",
                    "583 万韩元起",
                ],
                "engine": "风冷·油冷 单缸 SOHC J 系列",
                "power": "20.2 ps / 6,100 rpm",
            },
        },
    },
    {
        "id": "kawasaki-z1300",
        "brand": "kawasaki",
        "model": "Z1300",
        "year": 1979,
        "category": "클래식",
        "displacement": 1286,
        "power": "120 ps / 8,000 rpm",
        "torque": "115 Nm / 6,000 rpm",
        "topSpeed": "222 km/h",
        "weight": 314,
        "engine": "수랭 직렬 6기통 DOHC 24밸브",
        "price": None,
        "summary": "1979년, 가와사키는 1,286cc 직렬 6기통을 물린 당대 가장 큰 양산차를 내놓았다. 여섯 기통이 만드는 물결 같은 토크와 샤프트 드라이브, 21리터 탱크가 장거리 투어러의 원형을 만들었다. 10년 동안 2만 대 남짓 만들어지고 1989년에 자취를 감췄다.",
        "highlights": [
            "1,286cc 수랭 직렬 6기통 · 120 ps / 8,000 rpm",
            "샤프트 드라이브 · 21L 탱크 · 810 mm 시트",
            "단종 (1979–1989) · 약 2만 대 생산",
            "314 kg (연료 절반 기준 습중량)",
        ],
        "officialUrl": "https://www.kawasaki-motors.com/",
        "officialLabel": "가와사키 모터스 공식 사이트",
        "imageCaption": "Z1300",
        "addedAt": "2026-12-06",
        "brandName": "Kawasaki",
        "keywords": "제트천삼백 케이제트 식스 식스클린더 클래식",
        "brandKo": "카와사키",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic",
                "summary": "In 1979 Kawasaki answered with the largest production motorcycle of its day: a 1,286 cc inline-six. Six cylinders lay down a tide of torque, a shaft carries it to the rear wheel, and a 21-litre tank made it the template for the long-distance tourer. Some 20,000 were built over ten years before it disappeared in 1989.",
                "highlights": [
                    "1,286 cc liquid-cooled inline-six · 120 ps / 8,000 rpm",
                    "Shaft drive · 21 L tank · 810 mm seat",
                    "Discontinued (1979–1989) · around 20,000 built",
                    "314 kg wet, tank half full",
                ],
                "engine": "Liquid-cooled inline-six DOHC 24-valve",
                "power": "120 ps / 8,000 rpm",
            },
            "ja": {
                "category": "クラシック",
                "summary": "1979年、カワサキは1,286cc直列6気筒を積んだ当時最大の量産車を送り出した。6気筒が波のようなトルクを描き、シャフトドライブが後輪へ伝え、21リットルのタンクが長距離ツアラーの原型をつくった。10年間で約2万台がつくられ、1989年に姿を消した。",
                "highlights": [
                    "1,286cc 水冷 直列6気筒・120 ps / 8,000 rpm",
                    "シャフトドライブ・21Lタンク・810 mmシート",
                    "生産終了（1979–1989）・約2万台",
                    "314 kg（燃料半分の装備重量）",
                ],
                "engine": "水冷 直列6気筒 DOHC 24バルブ",
                "power": "120 ps / 8,000 rpm",
            },
            "zh": {
                "category": "经典",
                "summary": "1979 年，川崎拿出当时最大的量产车：1,286 cc 直列六缸。六个气缸铺开潮水般的扭矩，轴传动把它送到后轮，21 升油箱成就了长途旅行车的原型。十年间生产约两万台，1989 年悄然退场。",
                "highlights": [
                    "1,286 cc 液冷 直列六缸 · 120 ps / 8,000 rpm",
                    "轴传动 · 21 L 油箱 · 810 mm 座高",
                    "已停产（1979–1989）· 约两万台",
                    "314 kg（半箱油湿重）",
                ],
                "engine": "液冷 直列六缸 DOHC 24 气门",
                "power": "120 ps / 8,000 rpm",
            },
        },
    },
    {
        "id": "honda-cb1100r",
        "brand": "honda",
        "model": "CB1100R",
        "year": 1981,
        "category": "클래식 슈퍼바이크",
        "displacement": 1062,
        "power": "115 ps / 9,000 rpm",
        "torque": "98 Nm / 7,500 rpm",
        "topSpeed": "229 km/h",
        "weight": 235,
        "engine": "공랭 직렬 4기통 DOHC 16밸브",
        "price": None,
        "summary": "내구 레이스 머신 RS1000의 공도판으로 태어난 혼다 최초의 호몰로게이션 스페셜. CB900F의 엔진을 1,062cc로 키우고 알루미늄 탱크와 단좌 카울, 하프 페어링을 얹었다. 1981년 1,050대 한정으로 시작해 1983년까지 이어진 레드·화이트 투톤은 이후 CB 시리즈의 상징이 됐다.",
        "highlights": [
            "1,062cc 공랭 직렬 4기통 · 115 ps / 9,000 rpm",
            "RS1000 계보 · 혼다 첫 호몰로게이션 스페셜",
            "알루미늄 26L 탱크 · 단좌 카울 · 하프 페어링",
            "단종 (1980–1983) · 1981년 1,050대 한정",
        ],
        "officialUrl": "https://global.honda/en/CB/models/1981_cb1100r/",
        "officialLabel": "혼다 글로벌 공식 모델 페이지",
        "imageCaption": "CB1100R",
        "addedAt": "2026-12-06",
        "brandName": "Honda",
        "keywords": "씨비천백알 알 내구레이스 호몰로게이션 클래식",
        "brandKo": "혼다",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Superbike",
                "summary": "Honda's first homologation special, built as the road-going face of the RS1000 endurance racer. The CB900F engine grew to 1,062 cc and wore an aluminium tank, a single-seat cowl and a half fairing. From 1,050 units in 1981 to the end in 1983, its red-and-white two-tone became the sign of the CB line.",
                "highlights": [
                    "1,062 cc air-cooled inline-four · 115 ps / 9,000 rpm",
                    "RS1000 lineage · Honda's first homologation special",
                    "Aluminium 26 L tank · single-seat cowl · half fairing",
                    "Discontinued (1980–1983) · 1,050 built in 1981",
                ],
                "engine": "Air-cooled inline-four DOHC 16-valve",
                "power": "115 ps / 9,000 rpm",
            },
            "ja": {
                "category": "クラシック スーパーバイク",
                "summary": "耐久レースマシンRS1000の公道版として生まれたホンダ初のホモロゲーションスペシャル。CB900Fのエンジンを1,062ccに拡大し、アルミタンク、シングルシートカウル、ハーフフェアリングをまとった。1981年の1,050台に始まり1983年まで続いた赤と白のツートンは、その後のCBシリーズの象徴となった。",
                "highlights": [
                    "1,062cc 空冷 直列4気筒・115 ps / 9,000 rpm",
                    "RS1000の血統・ホンダ初のホモロゲーションスペシャル",
                    "アルミ26Lタンク・シングルシートカウル・ハーフフェアリング",
                    "生産終了（1980–1983）・1981年は1,050台限定",
                ],
                "engine": "空冷 直列4気筒 DOHC 16バルブ",
                "power": "115 ps / 9,000 rpm",
            },
            "zh": {
                "category": "经典超级跑车",
                "summary": "作为耐力赛车 RS1000 的公路版诞生，Honda 首款同质化特制车。CB900F 的引擎扩至 1,062 cc，配上铝制油箱、单座尾罩与半整流罩。1981 年以 1,050 台起步，延续到 1983 年；红白双色从此成为 CB 车系的标志。",
                "highlights": [
                    "1,062 cc 风冷 直列四缸 · 115 ps / 9,000 rpm",
                    "RS1000 血统 · Honda 首款同质化特制车",
                    "铝制 26 L 油箱 · 单座尾罩 · 半整流罩",
                    "已停产（1980–1983）· 1981 年限量 1,050 台",
                ],
                "engine": "风冷 直列四缸 DOHC 16 气门",
                "power": "115 ps / 9,000 rpm",
            },
        },
    },
]


def main():
    bikes = json.load(open(DATA))
    have = {b["id"] for b in bikes}
    for b in bikes:
        if b["id"] == "kawasaki-w800" and b.get("brandKo") == "가와사키":
            b["brandKo"] = "카와사키"
            print("fixed brandKo for kawasaki-w800")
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
