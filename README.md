# MOTO ATELIER

> 럭셔리 모터사이클 아카이브 — 클래식 레전드부터 최신 머신까지, 두 바퀴의 예술을 한 곳에.

공개 사이트: **https://bigad2007.github.io/moto-atelier/**

1973년 BMW R 90 S부터 2027년 Suzuki GSX-R1000R까지, **8개 메종 · 31대**의 모터사이클을 다크 럭셔리 쇼룸의 조명 아래 정리한 정적 사이트입니다. 빌드 도구 없이 HTML/CSS/JavaScript와 JSON 하나로 동작하며, GitHub Pages에서 바로 서빙됩니다.

---

## 무엇이 들어 있나

| 구분 | 내용 |
| --- | --- |
| 메종 (8) | Kawasaki · Honda · Yamaha · Ducati · BMW Motorrad · Suzuki · Triumph · Royal Enfield |
| 수록 대수 | 31대 (2020 Yamaha YZF-R6 포함) |
| 시대 구분 | 클래식 ~1999 (6) · 모던 2000–2020 (4) · 최신 2021+ (21) |
| 사진 | Wikimedia Commons의 CC / 퍼블릭 도메인 이미지 **82장** (레포 내 `assets/bikes/`) |
| 언어 | 한국어 · English · 日本語 · 中文 (UI + 모델 소개·하이라이트·제원 명칭) |
| 상세 정보 | 배기량, 최고출력, 최대토크, 최고속도, 공차중량, 엔진 형식, 연식, 카테고리, 공식 판매가, 하이라이트 4가지 |

### 기능

- **언어 자동 감지** — 저장된 선택(`localStorage`)이 있으면 그것을, 없으면 접속 IP의 국가(`ipapi.co`, 실패 시 `ipwho.is`, 2.6초 타임아웃)를, 그것도 없으면 `navigator.language`를 사용합니다. 헤더의 언어 선택기로 언제든 바꿀 수 있고, 선택은 저장됩니다.
- **다중 이미지 갤러리** — 모델마다 측면·전면·후면·계기반·엔진·디테일 등 실제 확보된 앵글을 모았습니다. 상세 화면에서 좌우 버튼, 썸네일, 스와이프, 키보드 화살표로 넘길 수 있고 앵글 이름이 함께 표시됩니다.
- **LATEST ARRIVALS 스포트라이트** — 연식이 가장 최신인 모델을 상단 레일에 표시합니다.
- **메종별 탐색** — 8개 메종 타일을 누르면 해당 메종의 컬렉션으로 필터링됩니다.
- **시대 필터 · 정렬 · 검색** — 클래식/모던/최신 탭, 연식·가격·메종 정렬, 4개 언어의 모델명·카테고리·소개문 통합 검색.
- **상세 모달** — 갤러리, 전체 제원, 국내 공식 판매가, 공식 안내 링크, 사진별 촬영자·라이선스 표기.
- **딥링크** — `#bike=kawasaki-ninja-h2r` 형태로 특정 모델 상세를 바로 열 수 있습니다.
- **반응형 · 접근성** — 375–430px 모바일(iOS Safari safe-area 대응), 태블릿, 데스크톱 레이아웃. 모바일에서는 상세 화면이 전체 화면 시트로 열리고 사진과 본문이 겹치지 않습니다. 키보드 조작(Enter/Space 열기, Esc 닫기, ←/→ 사진 이동), `prefers-reduced-motion` 대응.

## 구조

```
moto-atelier/
├── index.html              # 단일 페이지 (히어로 · 스포트라이트 · 메종 · 컬렉션 · 상세 모달)
├── CREDITS.md              # 사진 82장의 촬영자 · 라이선스 · 원본 링크
├── assets/
│   ├── css/style.css       # 다크 럭셔리 테마 (블랙 #09090B · 골드 #D4AF37)
│   ├── js/i18n.js          # 4개 언어 UI 사전
│   ├── js/app.js           # 언어 감지 · 렌더링 · 필터 · 검색 · 갤러리 · 모달
│   └── bikes/*.jpg         # 모터사이클 사진 82장 (Wikimedia Commons, CC)
├── data/bikes.json         # 모든 모델 데이터 (이 파일 하나만 고치면 사이트가 갱신됩니다)
└── tools/                  # 제작용 스크립트 (사이트 동작에는 영향 없음)
```

## 데이터 한 줄 추가하기

`data/bikes.json`은 배열이며, 항목 하나가 카드·스포트라이트·상세 갤러리를 모두 만듭니다.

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
  "summary": "…",
  "highlights": ["…", "…", "…", "…"],
  "officialUrl": "https://kawasakikorea.com/ninjah2r",
  "gallery": [
    { "src": "assets/bikes/kawasaki-ninja-h2r.jpg", "angle": "side",
      "author": "…", "license": "CC BY 2.0", "page": "https://commons.wikimedia.org/wiki/File:…" }
  ],
  "i18n": {
    "en": { "category": "Hyper Sport", "summary": "…", "highlights": ["…"], "engine": "…" },
    "ja": { "…": "…" },
    "zh": { "…": "…" }
  }
}
```

- `gallery[0]`이 카드와 히어로에 쓰이는 대표 사진입니다.
- `angle` 값: `side` · `front` · `front34` · `rear34` · `cockpit` · `engine` · `detail` · `action`
- `i18n`이 없는 모델은 한국어 원문이 그대로 표시됩니다.

## 사진과 라이선스

모든 사진은 Wikimedia Commons의 공개 라이선스 이미지이며, 촬영자·라이선스·원본 링크는 [`CREDITS.md`](CREDITS.md)와 각 상세 화면 하단에 표시됩니다. 서로 다른 앵글이 실제로 확보된 모델만 여러 장을 넣었고, 없는 앵글을 다른 모델 사진으로 채우지 않았습니다.

## 로컬에서 보기

```bash
python3 -m http.server 8000
# http://localhost:8000
```

`data/bikes.json`을 `fetch`로 읽으므로 `file://`이 아닌 로컬 서버로 열어야 합니다.
