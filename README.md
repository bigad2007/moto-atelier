# MOTO ATELIER

> 럭셔리 모터사이클 아카이브 — 클래식 레전드부터 최신 머신까지, 두 바퀴의 예술을 한 곳에.

공개 사이트: **https://bigad2007.github.io/moto-atelier/**

1973년 BMW R 90 S부터 2027년 Suzuki GSX-R1000R까지, **8개 브랜드 · 30대**의 모터사이클을 다크 럭셔리 쇼룸의 조명 아래 정리한 정적 사이트입니다. 빌드 도구 없이 HTML/CSS/JavaScript와 JSON 하나로 동작하며, GitHub Pages에서 바로 서빙됩니다.

---

## 무엇이 들어 있나

| 구분 | 내용 |
| --- | --- |
| 브랜드 (8) | Kawasaki · Honda · Yamaha · Ducati · BMW Motorrad · Suzuki · Triumph · Royal Enfield |
| 수록 대수 | 30대 (카와사키 닌자 계열 6대 포함) |
| 시대 구분 | 클래식 ~1999 (6) · 모던 2000–2020 (3) · 최신 2021+ (21) |
| 상세 정보 | 배기량, 최고출력, 최대토크, 최고속도, 공차중량, 엔진 형식, 연식, 카테고리, 공식 판매가, 하이라이트 4가지 |
| 사진 | Wikimedia Commons의 CC / 퍼블릭 도메인 이미지 30장 (레포 내 `assets/bikes/`) |

### 기능

- **LATEST ARRIVALS 스포트라이트** — `data/bikes.json`에서 연식이 가장 최신인 모델을 자동으로 뽑아 상단 레일에 표시합니다. 새 모델을 추가하면 자동 반영됩니다.
- **브랜드별 탐색** — 8개 브랜드 타일을 누르면 해당 브랜드 컬렉션으로 필터링되고 컬렉션 섹션으로 이동합니다.
- **시대 필터 · 정렬 · 검색** — 클래식/모던/최신 탭, 연식·가격·브랜드 정렬, 모델명·카테고리·엔진 검색.
- **상세 모달** — 큰 사진, 전체 제원, 국내 공식 판매가, 공식 구매·상세 안내 링크, 사진 촬영자·라이선스 표기.
- **딥링크** — `#bike=kawasaki-ninja-h2r` 형태로 특정 모델 상세를 바로 열 수 있습니다.
- **반응형 · 접근성** — 모바일 햄버거 내비게이션, 키보드 조작(Enter/Space로 상세 열기, Esc로 닫기), `prefers-reduced-motion` 대응.

## 구조

```
moto-atelier/
├── index.html              # 단일 페이지 (히어로 · 스포트라이트 · 브랜드 · 컬렉션 · 상세 모달)
├── assets/
│   ├── css/style.css       # 다크 럭셔리 테마 (블랙 #09090B · 샴페인 골드 #D4AF37)
│   ├── js/app.js           # 데이터 로딩 · 필터 · 검색 · 정렬 · 모달
│   └── bikes/*.jpg         # 모터사이클 사진 30장 (Wikimedia Commons, CC)
├── data/bikes.json         # 모든 모델 데이터 (이 파일 하나만 고치면 사이트가 갱신됩니다)
└── tools/                  # 제작용 스크립트 (사이트 동작에는 영향 없음)
```

## 데이터 한 줄 추가하기

`data/bikes.json`은 배열이며, 항목 하나가 카드·스포트라이트·상세 모달을 모두 만듭니다.

```json
{
  "id": "kawasaki-ninja-h2r",
  "brand": "kawasaki",
  "brandName": "Kawasaki",
  "model": "Ninja H2 R",
  "year": 2026,
  "category": "하이퍼스포츠",
  "displacement": 998,
  "power": "310 ps (램에어 326 ps)",
  "torque": "165.0 Nm",
  "topSpeed": "400 km/h 이상 (서킷)",
  "weight": 216,
  "engine": "수랭 직렬 4기통 DOHC 슈퍼차저",
  "price": 143000000,
  "priceCurrency": "KRW",
  "summary": "가와사키 그룹의 항공·가스터빈 기술이 만든 세계 유일의 양산형 슈퍼차저 머신…",
  "highlights": ["998cc 슈퍼차저 엔진", "브렘보 스틸레마 캘리퍼"],
  "image": "assets/bikes/kawasaki-ninja-h2r.jpg",
  "imageCaption": "Ninja H2R — 서울 모터사이클쇼",
  "imageCredit": { "author": "촬영자", "license": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:…" },
  "officialUrl": "https://kawasakikorea.com/ninjah2r",
  "officialLabel": "가와사키코리아 공식 안내",
  "era": "latest",
  "addedAt": "2026-12-03"
}
```

- `era`는 `year`로 자동 계산됩니다 (`~1999` classic, `2000–2020` modern, `2021+` latest).
- `price`가 `null`이면 "클래식 · 단종"으로 표시됩니다.
- `officialUrl`은 실제로 열리는 제조사 공식 페이지를 넣습니다.
- 새 모델은 `year`가 가장 높으면 스포트라이트 맨 앞에 자동으로 나타납니다.
- `"hero": true`를 넣은 모델은 상단 히어로 배경으로 순환합니다(없으면 최신 모델 중 가로형 사진을 자동 선택).

정기 작업으로 신차를 추가할 때는 `data/bikes.json`에 항목과 `assets/bikes/` 사진 한 장만 더하면 됩니다.

## 가격과 제원의 출처

- **Kawasaki** — 가와사키코리아(kawasakikorea.com) 권장소비자가격: Ninja H2 R 143,000,000원, Ninja ZX-10R 32,890,000원, Ninja 500 9,350,000원, Z900RS 22,990,000원.
- **Honda** — 혼다코리아 2026 라인업: CBR1000RR-R SP 29,400,000원, CB1000 Hornet SP 17,600,000원, Gold Wing Tour DCT Airbag 43,600,000원, Monkey 125 4,780,000원.
- **Yamaha** — 야마하 공식 판매 사이트(ysk.co.kr): YZF-R9 18,800,000원, MT-09 SP 16,980,000원, XSR900 15,700,000원.
- **Ducati** — 두카티코리아 2026 가격표: Panigale V4 S 61,000,000원, Monster 19,990,000원.
- **BMW Motorrad** — BMW 모토라드 코리아: S 1000 RR 30,700,000원부터, R 1300 GS 35,700,000원부터.
- **Suzuki** — 스즈키코리아: Hayabusa 25,190,000원, GSX-R1000R 27년형 25,990,000원.
- **Triumph** — 트라이엄프 코리아: Speed Triple 1200 RS 26,350,000원, Bonneville T120 21,790,000원.
- **Royal Enfield** — 로얄엔필드 코리아: Continental GT 650 8,810,000원부터, Himalayan 450 6,690,000원부터.
- 클래식 모델(GPZ900R · CB750 Four · VMAX 1200 · 916 · R 90 S · GSX1100S Katana)은 단종 모델이라 가격 대신 "Classic · 단종"으로 표시합니다.

가격은 부가세 포함 국내 권장소비자가격 기준이며, 프로모션·환율·재고에 따라 달라질 수 있습니다. 제원은 각 제조사 공식 사양을 기준으로 정리했습니다.

## 이미지 라이선스

`assets/bikes/`의 모든 사진은 [Wikimedia Commons](https://commons.wikimedia.org)에서 가져온 공개 라이선스(CC0 / Public Domain / CC BY / CC BY-SA) 이미지입니다. 촬영자와 라이선스, 원본 파일 링크는 각 모델의 상세 화면 하단과 `tools/credits.json`에 기록되어 있습니다.

CC BY / CC BY-SA 이미지는 저작자 표시 조건을 따르며, 이 사이트는 상세 화면에서 촬영자·라이선스·원본 링크를 표시합니다. 사이트를 재배포할 경우 이 표기를 유지해 주세요.

## 로컬에서 보기

```bash
# 저장소 루트에서
python3 -m http.server 8080
# http://localhost:8080
```

`index.html`을 파일로 직접 열면 `fetch('data/bikes.json')`이 막히므로 반드시 로컬 서버로 열어 주세요.

## 배포

`main` 브랜치 루트를 GitHub Pages 소스로 사용합니다. 별도 빌드 단계가 없으며, 커밋·푸시 후 Pages가 자동으로 다시 게시합니다.

---

© 2026 MOTO ATELIER · Seoul · Built by [@bigad2007](https://github.com/bigad2007)
