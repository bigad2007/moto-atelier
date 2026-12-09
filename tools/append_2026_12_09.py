#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Append the five machines added on 2026-12-09."""
import json, os

ROOT = "/workspace/moto-atelier"
DATA = os.path.join(ROOT, "data/bikes.json")
GAL = json.load(open(os.path.join(ROOT, "tools/new_credits.json")))


def gallery(bid):
    return [{"src": g["src"], "angle": g["angle"], "author": g["author"],
             "license": g["license"], "page": g["page"]} for g in GAL[bid]]


NEW = [
    {
        "id": "kawasaki-zx-4rr",
        "brand": "kawasaki",
        "model": "Ninja ZX-4RR",
        "year": 2026,
        "category": "스포츠",
        "displacement": 399,
        "power": "77.5 ps / 14,500 rpm (램에어 80 ps)",
        "torque": "39 Nm / 13,000 rpm",
        "topSpeed": None,
        "weight": 189,
        "engine": "수랭 직렬 4기통 DOHC 16밸브",
        "price": 14960000,
        "summary": "400cc 네 기통이 사라진 자리에 가와사키가 다시 세운 399cc 직렬 4기통. 14,500rpm까지 숨을 쉬는 엔진은 램에어가 차면 80ps를 내고, 189kg의 차체에 37mm 쇼와 도립 포크와 BFRC-lite 리어 쇼크를 걸었다. 2026년형은 리어 타이어가 160/60으로 넓어지고 그래픽이 새로워졌다.",
        "highlights": [
            "399cc 수랭 직렬 4기통 · 77.5 ps(램에어 80 ps) / 14,500 rpm",
            "39 Nm / 13,000 rpm · 6단 · KQS 퀵시프터",
            "쇼와 37mm 도립 포크 · BFRC-lite 리어 쇽 · 차량중량 189 kg",
            "14,960,000원부터",
        ],
        "officialUrl": "https://kawasakikorea.com/ninjazx-4rr",
        "officialLabel": "가와사키 코리아 공식 모델 페이지",
        "imageCaption": "Ninja ZX-4RR",
        "addedAt": "2026-12-09",
        "brandName": "Kawasaki",
        "keywords": "닌자 지엑스 포알알 쿼터 400cc 직렬4기통 스포츠",
        "brandKo": "카와사키",
        "priceCurrency": "KRW",
        "era": "latest",
        "i18n": {
            "en": {
                "category": "Sport",
                "summary": "Where the 400 cc four had gone quiet, Kawasaki put a 399 cc inline-four back on the road. The engine breathes to 14,500 rpm and makes 80 ps once ram air fills, carried in a 189 kg chassis with a 37 mm Showa upside-down fork and a BFRC-lite rear shock. For 2026 the rear tyre widened to 160/60 and the graphics were redrawn.",
                "highlights": [
                    "399 cc liquid-cooled inline-four · 77.5 ps (80 ps with ram air) / 14,500 rpm",
                    "39 Nm / 13,000 rpm · six speeds · KQS quickshifter",
                    "Showa 37 mm USD fork · BFRC-lite rear shock · 189 kg",
                    "From KRW 14,960,000",
                ],
                "engine": "Liquid-cooled inline-four DOHC 16-valve",
                "power": "77.5 ps / 14,500 rpm (80 ps with ram air)",
                "torque": "39 Nm / 13,000 rpm",
            },
            "ja": {
                "category": "スポーツ",
                "summary": "400ccの4気筒が消えた場所に、カワサキは399ccの並列4気筒を戻した。14,500回転まで回るエンジンはラムエア加圧時に80psを発生し、37mmショーワ倒立フォークとBFRC-liteリヤショックを備えた189kgの車体に載る。2026年モデルはリヤタイヤを160/60に広げ、グラフィックも新しくなった。",
                "highlights": [
                    "399cc 水冷 並列4気筒・77.5 ps(ラムエア80 ps)/14,500 rpm",
                    "39 Nm/13,000 rpm・6速・KQSクイックシフター",
                    "ショーワ37mm倒立フォーク・BFRC-liteリヤショック・車両重量189 kg",
                    "14,960,000ウォンから",
                ],
                "engine": "水冷 並列4気筒 DOHC 16バルブ",
                "power": "77.5 ps/14,500 rpm(ラムエア80 ps)",
                "torque": "39 Nm/13,000 rpm",
            },
            "zh": {
                "category": "运动",
                "summary": "在 400 cc 四缸消失的位置，川崎把 399 cc 并列四缸重新推回公路。这台引擎能拉到 14,500 rpm，冲压进气时输出 80 ps，装在 189 kg 的车体上，配 37 mm Showa 倒立式前叉与 BFRC-lite 后减震。2026 年款后胎加宽至 160/60，涂装也重新设计。",
                "highlights": [
                    "399 cc 液冷 并列四缸 · 77.5 ps（冲压进气 80 ps）/ 14,500 rpm",
                    "39 Nm / 13,000 rpm · 六速 · KQS 快排",
                    "Showa 37 mm 倒立式前叉 · BFRC-lite 后减震 · 车重 189 kg",
                    "1496 万韩元起",
                ],
                "engine": "液冷 并列四缸 DOHC 16 气门",
                "power": "77.5 ps / 14,500 rpm（冲压进气 80 ps）",
                "torque": "39 Nm / 13,000 rpm",
            },
        },
    },
    {
        "id": "mv-agusta-f4-750-serie-oro",
        "brand": "mv-agusta",
        "model": "F4 750 Serie Oro",
        "year": 1999,
        "category": "슈퍼바이크",
        "displacement": 749,
        "power": "126 ps / 12,500 rpm",
        "torque": "74 Nm / 10,500 rpm",
        "topSpeed": "265 km/h",
        "weight": 180,
        "engine": "수랭 직렬 4기통 DOHC 16밸브",
        "price": None,
        "summary": "1997년 밀라노 쇼에서 모습을 드러내고 1999년 300대만 만들어진, MV 아구스타 부활의 첫 모델. 마시모 탐부리니가 916을 그린 솜씨로 다시 그린 차체는 마그네슘 프레임 플레이트와 스윙암, 휠을 금색으로 아노다이징하고 페어링과 탱크를 탄소섬유로 덮었다. 749.4cc 직렬 4기통은 12,500rpm에서 126ps를 낸다.",
        "highlights": [
            "749.4cc 직렬 4기통 · 126 ps / 12,500 rpm",
            "마그네슘 프레임 플레이트·스윙암·휠 · 탄소섬유 차체",
            "니신 6피스톤 앞 브레이크 · 쇼와 포크 · 카세트 6단",
            "1999년 300대 한정 · 건조중량 180 kg · 265 km/h",
        ],
        "officialUrl": "https://www.mvagusta.com/",
        "officialLabel": "MV 아구스타 공식 사이트",
        "imageCaption": "F4 750 Serie Oro",
        "addedAt": "2026-12-09",
        "brandName": "MV Agusta",
        "keywords": "엠브이 아구스타 에프포 세리에 오로 탐부리니 750",
        "brandKo": "MV 아구스타",
        "priceCurrency": "KRW",
        "era": "modern",
        "i18n": {
            "en": {
                "category": "Superbike",
                "summary": "Shown at the 1997 Milan show and built in 1999 in just 300 examples, the first model of MV Agusta's rebirth. Massimo Tamburini drew the bodywork with the hand that had shaped the 916, anodising the magnesium frame plates, swingarm and wheels gold and covering the fairing and tank in carbon fibre. Its 749.4 cc inline-four makes 126 ps at 12,500 rpm.",
                "highlights": [
                    "749.4 cc inline-four · 126 ps / 12,500 rpm",
                    "Magnesium frame plates, swingarm and wheels · carbon-fibre bodywork",
                    "Nissin six-piston front brakes · Showa fork · cassette six-speed",
                    "300 built in 1999 · 180 kg dry · 265 km/h",
                ],
                "engine": "Liquid-cooled inline-four DOHC 16-valve",
                "power": "126 ps / 12,500 rpm",
                "torque": "74 Nm / 10,500 rpm",
                "topSpeed": "265 km/h",
            },
            "ja": {
                "category": "スーパーバイク",
                "summary": "1997年のミラノショーに現れ、1999年に300台だけ造られたMVアグスタ復活の第一作。916を描いたマッシモ・タンブリーニの手による車体は、マグネシウムのフレームプレートとスイングアーム、ホイールを金色にアルマイトし、カウルとタンクをカーボンで覆った。749.4ccの並列4気筒は12,500回転で126psを発する。",
                "highlights": [
                    "749.4cc 並列4気筒・126 ps/12,500 rpm",
                    "マグネシウム製フレームプレート・スイングアーム・ホイール・カーボン車体",
                    "ニッシン6ポット前ブレーキ・ショーワフォーク・カセット6速",
                    "1999年300台限定・乾燥重量180 kg・265 km/h",
                ],
                "engine": "水冷 並列4気筒 DOHC 16バルブ",
                "power": "126 ps/12,500 rpm",
                "torque": "74 Nm/10,500 rpm",
                "topSpeed": "265 km/h",
            },
            "zh": {
                "category": "超级跑车",
                "summary": "1997 年米兰车展亮相、1999 年仅制造 300 台的 MV Agusta 复活之作。车体出自画出 916 的马西莫·坦布里尼之手，镁合金车架侧板、摇臂与轮圈阳极成金色，整流罩与油箱覆以碳纤维。749.4 cc 并列四缸在 12,500 rpm 输出 126 ps。",
                "highlights": [
                    "749.4 cc 并列四缸 · 126 ps / 12,500 rpm",
                    "镁合金车架侧板、摇臂与轮圈 · 碳纤维车体",
                    "Nissin 六活塞前制动 · Showa 前叉 · 卡式六速",
                    "1999 年限量 300 台 · 干重 180 kg · 265 km/h",
                ],
                "engine": "液冷 并列四缸 DOHC 16 气门",
                "power": "126 ps / 12,500 rpm",
                "torque": "74 Nm / 10,500 rpm",
                "topSpeed": "265 km/h",
            },
        },
    },
    {
        "id": "honda-rc45",
        "brand": "honda",
        "model": "RVF750R (RC45)",
        "year": 1994,
        "category": "클래식 슈퍼바이크",
        "displacement": 749,
        "power": "77 ps / 11,500 rpm",
        "torque": "55.9 Nm / 7,000 rpm",
        "topSpeed": "259 km/h",
        "weight": 189,
        "engine": "수랭 90° V4 DOHC 16밸브 기어 구동 캠",
        "price": None,
        "summary": "VFR750R(RC30)의 뒤를 이어 슈퍼바이크 호모로게이션을 위해 500대 한정으로 만들어진 V4 레플리카. 카무기어 구동을 엔진 오른쪽 끝으로 옮겨 캠축을 짧게 하고, PGM-FI와 티타늄 커넥팅 로드, 램에어를 넣었다. 1994년 당시 값은 200만 엔이었다.",
        "highlights": [
            "749cc 90° V4 · 77 ps / 11,500 rpm (일본 내수)",
            "PGM-FI · 티타늄 커넥팅 로드 · 기어 구동 캠",
            "41mm 도립 포크 · 프로암 스윙암 · 건조 189 kg",
            "1994년 500대 한정 · 당시 200만 엔",
        ],
        "officialUrl": "https://global.honda/jp/news/1994/2940107.html",
        "officialLabel": "혼다 1994년 보도자료",
        "imageCaption": "RVF750R (RC45)",
        "addedAt": "2026-12-09",
        "brandName": "Honda",
        "keywords": "혼다 알브이에프 알씨사오 사십오 브이포 레플리카",
        "brandKo": "혼다",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Superbike",
                "summary": "Successor to the VFR750R (RC30) and built in 500 examples to homologate Honda's Superbike: a V4 replica with the cam gear train moved to the right end of the engine to shorten the camshafts, plus PGM-FI, titanium con rods and ram air. It cost two million yen in 1994.",
                "highlights": [
                    "749 cc 90° V4 · 77 ps / 11,500 rpm (Japanese spec)",
                    "PGM-FI · titanium con rods · gear-driven cams",
                    "41 mm upside-down fork · Pro-Arm swingarm · 189 kg dry",
                    "500 built in 1994 · two million yen at the time",
                ],
                "engine": "Liquid-cooled 90° V4 DOHC 16-valve, gear-driven cams",
                "power": "77 ps / 11,500 rpm",
                "torque": "55.9 Nm / 7,000 rpm",
                "topSpeed": "259 km/h",
            },
            "ja": {
                "category": "クラシックスーパーバイク",
                "summary": "VFR750R(RC30)の後を継ぎ、スーパーバイクのホモロゲーションのために500台限定で造られたV4レプリカ。カムギアトレーンをエンジン右端へ移してカムシャフトを短くし、PGM-FIとチタンコンロッド、ラムエアを備えた。1994年当時の価格は200万円。",
                "highlights": [
                    "749cc 90°V4・77 ps/11,500 rpm(国内仕様)",
                    "PGM-FI・チタンコンロッド・ギア駆動カム",
                    "41mm倒立フォーク・プロアーム・乾燥189 kg",
                    "1994年500台限定・当時200万円",
                ],
                "engine": "水冷 90°V4 DOHC 16バルブ ギア駆動カム",
                "power": "77 ps/11,500 rpm",
                "torque": "55.9 Nm/7,000 rpm",
                "topSpeed": "259 km/h",
            },
            "zh": {
                "category": "经典超级跑车",
                "summary": "接替 VFR750R（RC30），为满足超级摩托赛事认证而限量 500 台的 V4 复刻车。齿轮驱动凸轮轴移至引擎右端以缩短凸轮轴，并配有 PGM-FI、钛合金连杆与冲压进气。1994 年售价 200 万日元。",
                "highlights": [
                    "749 cc 90° V4 · 77 ps / 11,500 rpm（日本规格）",
                    "PGM-FI · 钛合金连杆 · 齿轮驱动凸轮",
                    "41 mm 倒立式前叉 · Pro-Arm 摇臂 · 干重 189 kg",
                    "1994 年限量 500 台 · 当时 200 万日元",
                ],
                "engine": "液冷 90° V4 DOHC 16 气门 齿轮驱动凸轮",
                "power": "77 ps / 11,500 rpm",
                "torque": "55.9 Nm / 7,000 rpm",
                "topSpeed": "259 km/h",
            },
        },
    },
    {
        "id": "yamaha-rd500lc",
        "brand": "yamaha",
        "model": "RD500LC",
        "year": 1984,
        "category": "클래식 스포츠",
        "displacement": 499,
        "power": "88 ps / 9,500 rpm",
        "torque": "65.4 Nm / 8,500 rpm",
        "topSpeed": "223 km/h",
        "weight": 205,
        "engine": "수랭 2행정 V4 YPVS",
        "price": None,
        "summary": "케니 로버츠가 몰던 YZR500(OW61)을 길로 내려놓은 2행정 V4 레플리카. 크랭크축을 둘로 나눈 499cc 엔진은 9,500rpm에서 88ps를 뽑고, 22L 탱크와 1,375mm 축간거리 위에 네 개의 챔버를 매달았다. 1984년부터 1986년까지 3년만 만들어진 2행정 황금기의 마지막 주력.",
        "highlights": [
            "499cc 수랭 2행정 V4 · 88 ps / 9,500 rpm",
            "2축 크랭크 · YPVS · 미쿠니 VM26SS 4기 카뷰레터",
            "건조 205 kg · 22 L 탱크 · 223 km/h",
            "1984–1986 한정 생산",
        ],
        "officialUrl": "https://global.yamaha-motor.com/jp/showroom/cp/collection/rzv500r/story/",
        "officialLabel": "야마하 커뮤니케이션 플라자 개발 스토리",
        "imageCaption": "RD500LC",
        "addedAt": "2026-12-09",
        "brandName": "Yamaha",
        "keywords": "야마하 알디 오백 엘씨 이스트로크 브이포 레플리카",
        "brandKo": "야마하",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Sport",
                "summary": "A two-stroke V4 replica of the YZR500 (OW61) that Kenny Roberts raced, brought down to the road. The 499 cc engine with its crank split in two makes 88 ps at 9,500 rpm, hanging four chambers over a 22-litre tank and a 1,375 mm wheelbase frame. Built for only three years, 1984 to 1986, it was the last flagship of the two-stroke golden age.",
                "highlights": [
                    "499 cc liquid-cooled two-stroke V4 · 88 ps / 9,500 rpm",
                    "Twin crankshafts · YPVS · four Mikuni VM26SS carburettors",
                    "205 kg dry · 22 L tank · 223 km/h",
                    "Built 1984–1986 only",
                ],
                "engine": "Liquid-cooled two-stroke V4 with YPVS",
                "power": "88 ps / 9,500 rpm",
                "torque": "65.4 Nm / 8,500 rpm",
                "topSpeed": "223 km/h",
            },
            "ja": {
                "category": "クラシックスポーツ",
                "summary": "ケニー・ロバーツが駆ったYZR500(OW61)を公道へ下ろした2ストロークV4レプリカ。クランクシャフトを2本に分けた499ccエンジンは9,500回転で88psを出し、22Lタンクと1,375mmのホイールベースに4本のチャンバーを吊るした。1984年から1986年までの3年間だけ造られた、2ストローク黄金期の最後の旗艦。",
                "highlights": [
                    "499cc 水冷2ストロークV4・88 ps/9,500 rpm",
                    "2軸クランク・YPVS・ミクニVM26SS 4連キャブ",
                    "乾燥205 kg・22 Lタンク・223 km/h",
                    "1984–1986年限定生産",
                ],
                "engine": "水冷 2ストローク V4 YPVS",
                "power": "88 ps/9,500 rpm",
                "torque": "65.4 Nm/8,500 rpm",
                "topSpeed": "223 km/h",
            },
            "zh": {
                "category": "经典运动",
                "summary": "把肯尼·罗伯茨的 YZR500（OW61）放上公路的 2 冲程 V4 复刻车。曲轴一分为二的 499 cc 引擎在 9,500 rpm 输出 88 ps，22 L 油箱与 1,375 mm 轴距之间挂着四根膨胀室。仅 1984 至 1986 年生产三年，是 2 冲程黄金年代最后的旗舰。",
                "highlights": [
                    "499 cc 液冷 2 冲程 V4 · 88 ps / 9,500 rpm",
                    "双曲轴 · YPVS · 四具 Mikuni VM26SS 化油器",
                    "干重 205 kg · 22 L 油箱 · 223 km/h",
                    "仅 1984–1986 年生产",
                ],
                "engine": "液冷 2 冲程 V4 YPVS",
                "power": "88 ps / 9,500 rpm",
                "torque": "65.4 Nm / 8,500 rpm",
                "topSpeed": "223 km/h",
            },
        },
    },
    {
        "id": "ducati-750-ss",
        "brand": "ducati",
        "model": "750 Super Sport Desmo",
        "year": 1973,
        "category": "클래식 스포츠",
        "displacement": 748,
        "power": "72 ps / 9,500 rpm",
        "torque": "71.6 Nm / 5,500 rpm",
        "topSpeed": "220 km/h",
        "weight": 187,
        "engine": "공랭 90° L트윈 SOHC 데스모드로믹",
        "price": None,
        "summary": "1972년 이몰라 200에서 우승한 레이서를 그대로 도로로 옮긴, 손으로 조립한 레이스 레플리카. 1973년 밀라노 쇼에 나왔고, 라운드 케이스에 데스모드로믹 밸브를 단 유일한 도로용 L트윈이었다. 청록빛 프레임과 은색 상반신, 비쳐 보이는 연료 게이지가 이 모델의 표식이다.",
        "highlights": [
            "748cc 90° L트윈 데스모드로믹 SOHC · 72 ps / 9,500 rpm",
            "라운드 케이스 · 델로르토 PHM 40mm 카뷰레터",
            "스카랩 앞 듀얼 디스크 · 건조 187 kg · 220 km/h",
            "1973–74 · 401대 제작",
        ],
        "officialUrl": "https://www.ducati.com/us/en/heritage/bikes/750-super-sport-desmo",
        "officialLabel": "두카티 헤리티지 모델 페이지",
        "imageCaption": "750 Super Sport Desmo",
        "addedAt": "2026-12-09",
        "brandName": "Ducati",
        "keywords": "두카티 칠백오십 수퍼스포트 데스모 그린프레임",
        "brandKo": "두카티",
        "priceCurrency": "KRW",
        "era": "classic",
        "i18n": {
            "en": {
                "category": "Classic Sport",
                "summary": "The Imola 200 winner of 1972 carried straight onto the road as a hand-assembled race replica. Launched at the Milan show in 1973, it was the only road-going L-twin to combine round crankcases with desmodromic valves. A teal frame under silver bodywork, and a fuel strip you can see through, mark the model.",
                "highlights": [
                    "748 cc 90° L-twin desmodromic SOHC · 72 ps / 9,500 rpm",
                    "Round crankcases · Dell'Orto PHM 40 mm carburettors",
                    "Scarab twin front discs · 187 kg dry · 220 km/h",
                    "1973–74 · 401 built",
                ],
                "engine": "Air-cooled 90° L-twin SOHC desmodromic",
                "power": "72 ps / 9,500 rpm",
                "torque": "71.6 Nm / 5,500 rpm",
                "topSpeed": "220 km/h",
            },
            "ja": {
                "category": "クラシックスポーツ",
                "summary": "1972年のイモラ200を制したレーサーをそのまま公道へ下ろし、手作業で組み上げたレースレプリカ。1973年のミラノショーに登場し、ラウンドケースにデスモドロミックバルブを組み合わせた唯一の公道用Lツインだった。青緑のフレームと銀の上半身、透けて見える燃料ゲージがこのモデルの印。",
                "highlights": [
                    "748cc 90°Lツイン デスモドロミックSOHC・72 ps/9,500 rpm",
                    "ラウンドケース・デロルトPHM 40mmキャブレター",
                    "スカラブ製前デュアルディスク・乾燥187 kg・220 km/h",
                    "1973–74・401台製作",
                ],
                "engine": "空冷 90°Lツイン SOHC デスモドロミック",
                "power": "72 ps/9,500 rpm",
                "torque": "71.6 Nm/5,500 rpm",
                "topSpeed": "220 km/h",
            },
            "zh": {
                "category": "经典运动",
                "summary": "把 1972 年伊莫拉 200 的冠军赛车直接放上公路、手工组装的赛车复刻版。1973 年米兰车展登场，是唯一把圆曲轴箱与连控气门结合的公路 L 型双缸。青绿色车架配银色上半身，以及能看见油量的油表条，是这款车的标志。",
                "highlights": [
                    "748 cc 90° L 型双缸 连控 SOHC · 72 ps / 9,500 rpm",
                    "圆曲轴箱 · Dell'Orto PHM 40 mm 化油器",
                    "Scarab 前双碟 · 干重 187 kg · 220 km/h",
                    "1973–74 · 共制造 401 台",
                ],
                "engine": "风冷 90° L 型双缸 SOHC 连控",
                "power": "72 ps / 9,500 rpm",
                "torque": "71.6 Nm / 5,500 rpm",
                "topSpeed": "220 km/h",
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
        with Image.open(os.path.join(ROOT, entry["image"])) as im:
            entry["imageW"], entry["imageH"] = im.size
        entry["imageCredit"] = {"author": gal[0]["author"], "license": gal[0]["license"], "page": gal[0]["page"]}
        entry["gallery"] = gal
        bikes.append(entry)
        print("added", entry["id"], entry["image"], entry["imageW"], entry["imageH"])
    json.dump(bikes, open(DATA, "w"), ensure_ascii=False, indent=2)
    print("total", len(bikes), "brands", len({b['brand'] for b in bikes}),
          "years", min(b['year'] for b in bikes), max(b['year'] for b in bikes),
          "photos", sum(len(b.get('gallery', [])) for b in bikes))


if __name__ == "__main__":
    main()
