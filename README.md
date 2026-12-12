<div align="center">

**English** · [한국어](README.ko.md) · [日本語](README.ja.md) · [中文](README.zh.md)

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&height=150&color=0:000000,50:0B0B0D,100:000000&text=MOTO%20ATELIER&fontSize=46&fontColor=D4AF37&desc=Luxury%20motorcycle%20archive%20%C2%B7%2017%20maisons%20%C2%B7%2063%20machines&descAlignY=73&descSize=15&stroke=8A6D1F&strokeWidth=1" alt="MOTO ATELIER" />

# MOTO ATELIER

**A dark showroom for two-wheeled art — classic legends to the newest machines.**

<a href="https://bigad2007.github.io/moto-atelier/"><img src="https://img.shields.io/badge/LIVE_SITE-D4AF37?style=for-the-badge&labelColor=000000&logo=githubpages&logoColor=000000" alt="Live site" /></a>
<img src="https://img.shields.io/badge/HTML5-D4AF37?style=for-the-badge&labelColor=000000&logo=html5&logoColor=000000" alt="HTML5" />
<img src="https://img.shields.io/badge/CSS3-D4AF37?style=for-the-badge&labelColor=000000&logo=css3&logoColor=000000" alt="CSS3" />
<img src="https://img.shields.io/badge/JavaScript-D4AF37?style=for-the-badge&labelColor=000000&logo=javascript&logoColor=000000" alt="JavaScript" />
<img src="https://img.shields.io/badge/NO_BUILD_STEP-B08D2E?style=for-the-badge&labelColor=000000" alt="No build step" />
<img src="https://img.shields.io/badge/4_LANGUAGES-B08D2E?style=for-the-badge&labelColor=000000" alt="4 languages" />

</div>

---

A static archive of **17 maisons and 63 motorcycles**, from the 1969 Honda CB750 Four to the 2027 Suzuki GSX-R1000R, arranged like a dark luxury showroom. There is no build step: HTML, CSS, JavaScript and one JSON file, served directly from GitHub Pages.

**Live site — <https://bigad2007.github.io/moto-atelier/>**

## What's inside

| | |
| --- | --- |
| Maisons (17) | Kawasaki · Honda · Yamaha · Ducati · MV Agusta · Aprilia · Bimota · BMW Motorrad · Suzuki · Triumph · Royal Enfield · Harley-Davidson · Moto Guzzi · Norton · Benelli · KTM · Brough Superior |
| Machines | 63 (including the 2020 Yamaha YZF-R6) |
| Eras | Classic ≤1999 (21) · Modern 2000–2020 (5) · Latest 2021+ (37) |
| Photographs | 167 openly licensed images from Wikimedia Commons (`assets/bikes/`) |
| Languages | 한국어 · English · 日本語 · 中文 — interface, model summaries, highlights and spec labels |
| Details | Displacement, power, torque, top speed, dry weight, engine type, year, category, official price, four highlights |

## Showcase

| | |
| :--: | :--: |
| <img src="assets/bikes/kawasaki-ninja-zx10r.jpg" width="400" alt="Kawasaki Ninja ZX-10R" /><br/>**Kawasaki Ninja ZX-10R**<br/><sub>2026 · Super Sport</sub> | <img src="assets/bikes/honda-fireblade-sp.jpg" width="400" alt="Honda CBR1000RR-R Fireblade SP" /><br/>**Honda CBR1000RR-R Fireblade SP**<br/><sub>2026 · Super Sport</sub> |
| <img src="assets/bikes/ducati-panigale-v4s.jpg" width="400" alt="Ducati Panigale V4 S" /><br/>**Ducati Panigale V4 S**<br/><sub>2026 · Superbike</sub> | <img src="assets/bikes/kawasaki-ninja-h2r.jpg" width="400" alt="Kawasaki Ninja H2 R" /><br/>**Kawasaki Ninja H2 R**<br/><sub>2026 · Hyper Sport</sub> |
| <img src="assets/bikes/yamaha-yzf-r9.jpg" width="400" alt="Yamaha YZF-R9" /><br/>**Yamaha YZF-R9**<br/><sub>2026 · Super Sport</sub> | <img src="assets/bikes/suzuki-hayabusa.jpg" width="400" alt="Suzuki Hayabusa" /><br/>**Suzuki Hayabusa**<br/><sub>2026 · Sport Tourer</sub> |
| <img src="assets/bikes/triumph-speed-triple.jpg" width="400" alt="Triumph Speed Triple 1200 RS" /><br/>**Triumph Speed Triple 1200 RS**<br/><sub>2026 · Roadster</sub> | <img src="assets/bikes/royal-enfield-gt650.jpg" width="400" alt="Royal Enfield Continental GT 650" /><br/>**Royal Enfield Continental GT 650**<br/><sub>2026 · Café Racer</sub> |
| <img src="assets/bikes/bmw-r90s.jpg" width="400" alt="BMW R 90 S" /><br/>**BMW R 90 S**<br/><sub>1973 · Classic</sub> | <img src="assets/bikes/honda-cb750-four.jpg" width="400" alt="Honda CB750 Four" /><br/>**Honda CB750 Four**<br/><sub>1969 · Classic</sub> |

The whole collection is in `data/bikes.json`; the photos and their credits are in `assets/bikes/` and [`CREDITS.md`](CREDITS.md).

## Features

- **Automatic language selection** — a saved choice (`localStorage`) wins. Otherwise the visitor's country (`ipapi.co`, falling back to `ipwho.is`, 2.6 s timeout) selects a language, and if neither answers, the browser's own language is used. The header selector overrides it at any time, and the choice is remembered.
- **Multi-angle galleries** — each model gathers the angles that actually exist for it: side, front, front 3/4, rear 3/4, cockpit, engine, detail, action. The detail view moves through them with arrows, thumbnails, swipe or the keyboard, and names the current angle.
- **LATEST ARRIVALS spotlight** — the newest model years sit on a rail at the top.
- **Browse by maison** — seventeen house tiles filter the collection to that maison.
- **Era and displacement filters, sorting and search** — classic / modern / latest tabs plus four displacement bands (up to 400 · 401–750 · 751–1,000 · 1,001 cc +); sort by year, price, maison or when it arrived; one search field across model names, categories and summaries in all four languages.
- **Specification comparison** — up to three machines are picked from the cards or the detail sheet, then read side by side in one table (displacement, power, torque, top speed, weight, year, category, price). The selection survives a reload and follows the language switch.
- **Saved machines** — a heart on every card and in the detail view keeps a machine in `localStorage`; the *Saved* toggle in the toolbar narrows the collection to those machines and shows how many are kept.
- **Surprise me** — one button in the toolbar opens a machine picked at random from whatever the current filters are showing, so a long afternoon of browsing always has somewhere to go next; the address bar picks up the machine so it can be shared straight away.
- **Detail modal** — gallery, full specifications, domestic official price (or *price to be announced* where the importer has not published one), a link to the maker's page, and the photographer and licence for every photo.
- **Same-maison rail** — the detail sheet lists up to three other machines from the same maison, so a maker's evolution can be read in one sitting.
- **Deep links and a copy button** — `#bike=kawasaki-ninja-h2r` opens that machine's detail view directly, and a button in the detail sheet puts that address on the clipboard, so one machine can be sent straight into a message or an announcement.
- **Responsive and accessible** — layouts for 375–430 px phones (including iOS Safari safe areas), tablets and desktop. On mobile the detail view opens as a full-screen sheet with photo and text kept apart. Keyboard control (Enter/Space to open, Esc to close, ←/→ to change photo) and `prefers-reduced-motion` are handled.

## How it fits together

```mermaid
flowchart TD
    subgraph SITE["GitHub Pages · bigad2007.github.io/moto-atelier"]
        HTML["index.html<br/>hero · spotlight · maisons · collection · detail modal"]
        CSS["assets/css/style.css<br/>dark theme: black #09090B · gold #D4AF37"]
        APP["assets/js/app.js<br/>boot · language · rendering · filters · gallery"]
        DICT["assets/js/i18n.js<br/>interface dictionary: ko · en · ja · zh"]
        JSON["data/bikes.json<br/>63 machines · specs · gallery · translations"]
        IMG["assets/bikes/*.jpg<br/>167 photographs"]
    end

    HTML --> CSS
    HTML --> APP
    APP --> DICT
    APP -->|"fetch()"| JSON
    JSON -->|"gallery src"| IMG
    APP -->|"renderHero · renderLatest<br/>renderBrands · renderCards"| HTML
```

`app.js` is the only script with behaviour. It boots, picks a language, loads `bikes.json` once, and builds every view from that single array.

## How the language is chosen

```mermaid
flowchart TD
    A["boot()"] --> B{"Saved language?<br/>localStorage · motoAtelier.lang"}
    B -->|"yes"| C["Use the saved language"]
    B -->|"no"| D["Start from navigator.languages<br/>first supported match"]
    D --> E["detectCountry()<br/>ipapi.co · 2.6 s timeout"]
    E -->|"no answer"| F["ipwho.is · 2.6 s timeout"]
    E -->|"country code"| H{"Country in GEO_MAP?"}
    F -->|"country code"| H
    F -->|"no answer"| G["Keep the browser language"]
    H -->|"yes"| I["Switch to the mapped language"]
    H -->|"no"| G
    C --> J["apply()<br/>texts · meta tags · html lang · re-render"]
    I --> J
    G --> J
    J --> K["Header selector<br/>manual choice is saved and wins from then on"]
```

The geo lookup never blocks the page: the site renders first, then switches language if the country maps to one of the four.

## One JSON entry, four places on the page

```mermaid
flowchart LR
    J["One object in data/bikes.json"] --> C["Collection card<br/>gallery[0] · model · year · price"]
    J --> S["LATEST ARRIVALS rail<br/>shown when the year is among the newest"]
    J --> M["Detail modal<br/>every angle · full specs · official price · credits"]
    J --> B["Maison filter<br/>counted under its brand"]
    M --> D["Deep link<br/>#bike=id"]
```

Adding a machine means adding one object. That object alone produces its card, its place in the spotlight, its detail page and its filter count.

## Structure

```text
moto-atelier/
├── index.html              # single page (hero · spotlight · maisons · collection · detail modal)
├── CREDITS.md              # photographer · licence · source link for all 167 photos
├── assets/
│   ├── css/style.css       # dark luxury theme (black #09090B · gold #D4AF37)
│   ├── js/i18n.js          # interface dictionary for the four languages
│   ├── js/app.js           # language detection · rendering · filters · search · gallery · modal
│   └── bikes/*.jpg         # 167 motorcycle photos (Wikimedia Commons, CC)
├── data/bikes.json         # every model — editing this file alone updates the site
└── tools/                  # build-time helper scripts (not loaded by the site)
```

## Adding a machine

`data/bikes.json` is an array; one entry builds the card, the spotlight slot and the detail gallery.

```json
{
  "id": "kawasaki-ninja-h2r",
  "brand": "kawasaki",
  "brandName": "Kawasaki",
  "model": "Ninja H2 R",
  "year": 2026,
  "category": "Hyper Sport",
  "displacement": 998,
  "power": "310 ps (326 ps with ram air)",
  "torque": "165.0 Nm",
  "topSpeed": "400 km/h and above (circuit)",
  "weight": 216,
  "engine": "998 cc liquid-cooled inline-four, supercharged",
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

- `gallery[0]` is the photo used on the card and in the hero.
- `angle` is one of `side` · `front` · `front34` · `rear34` · `cockpit` · `engine` · `detail` · `action`.
- A model without an `i18n` block is shown with its Korean text in every language.

## Photographs and licences

Every photo is an openly licensed image from Wikimedia Commons. The photographer, licence and original file are listed in [`CREDITS.md`](CREDITS.md) and at the bottom of each detail view. Multiple photos were added only where different angles genuinely exist; a missing angle is never filled with another model's photo.

## Running locally

```bash
python3 -m http.server 8000
# http://localhost:8000
```

`data/bikes.json` is loaded with `fetch`, so open the site through a local server rather than `file://`.
