<div align="center">

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · **中文**

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&height=150&color=0:000000,50:0B0B0D,100:000000&text=MOTO%20ATELIER&fontSize=46&fontColor=D4AF37&desc=%E8%B1%AA%E5%8D%8E%E6%91%A9%E6%89%98%E8%BD%A6%E6%A1%A3%E6%A1%88%20%C2%B7%2017%20%E4%B8%AA%E5%93%81%E7%89%8C%20%C2%B7%2063%20%E5%8F%B0&descAlignY=73&descSize=15&stroke=8A6D1F&strokeWidth=1" alt="MOTO ATELIER" />

# MOTO ATELIER

**为两轮艺术而设的暗色展厅 —— 从经典传奇到最新机器。**

<a href="https://bigad2007.github.io/moto-atelier/"><img src="https://img.shields.io/badge/LIVE_SITE-D4AF37?style=for-the-badge&labelColor=000000&logo=githubpages&logoColor=000000" alt="Live site" /></a>
<img src="https://img.shields.io/badge/HTML5-D4AF37?style=for-the-badge&labelColor=000000&logo=html5&logoColor=000000" alt="HTML5" />
<img src="https://img.shields.io/badge/CSS3-D4AF37?style=for-the-badge&labelColor=000000&logo=css3&logoColor=000000" alt="CSS3" />
<img src="https://img.shields.io/badge/JavaScript-D4AF37?style=for-the-badge&labelColor=000000&logo=javascript&logoColor=000000" alt="JavaScript" />
<img src="https://img.shields.io/badge/NO_BUILD_STEP-B08D2E?style=for-the-badge&labelColor=000000" alt="No build step" />
<img src="https://img.shields.io/badge/4_LANGUAGES-B08D2E?style=for-the-badge&labelColor=000000" alt="4 languages" />

</div>

---

这是一个静态档案：在暗色奢华展厅的灯光下陈列 **17 个品牌、63 台**摩托车，从 1969 年的 Honda CB750 Four 一直到 2027 年的 Suzuki GSX-R1000R。没有构建步骤，只用 HTML/CSS/JavaScript 和一个 JSON 文件，直接由 GitHub Pages 提供服务。

**在线站点 — <https://bigad2007.github.io/moto-atelier/>**

## 收录内容

| | |
| --- | --- |
| 品牌 (17) | Kawasaki · Honda · Yamaha · Ducati · MV Agusta · Aprilia · Bimota · BMW Motorrad · Suzuki · Triumph · Royal Enfield · Harley-Davidson · Moto Guzzi · Norton · Benelli · KTM · Brough Superior |
| 数量 | 63 台（含 2020 Yamaha YZF-R6） |
| 年代 | 经典 ~1999 (18) · 现代 2000–2020 (4) · 最新 2021+ (34) |
| 照片 | 来自 Wikimedia Commons 的 CC / 公有领域图片 **167 张**（`assets/bikes/`） |
| 语言 | 한국어 · English · 日本語 · 中文 —— 界面、车型介绍、亮点、参数名称 |
| 详情 | 排量、最大功率、最大扭矩、极速、干重、发动机形式、年份、类别、官方售价、四条亮点 |

## 展示

| | |
| :--: | :--: |
| <img src="assets/bikes/kawasaki-ninja-zx10r.jpg" width="400" alt="Kawasaki Ninja ZX-10R" /><br/>**Kawasaki Ninja ZX-10R**<br/><sub>2026 · 超级运动</sub> | <img src="assets/bikes/honda-fireblade-sp.jpg" width="400" alt="Honda CBR1000RR-R Fireblade SP" /><br/>**Honda CBR1000RR-R Fireblade SP**<br/><sub>2026 · 超级运动</sub> |
| <img src="assets/bikes/ducati-panigale-v4s.jpg" width="400" alt="Ducati Panigale V4 S" /><br/>**Ducati Panigale V4 S**<br/><sub>2026 · 超级跑车</sub> | <img src="assets/bikes/kawasaki-ninja-h2r.jpg" width="400" alt="Kawasaki Ninja H2 R" /><br/>**Kawasaki Ninja H2 R**<br/><sub>2026 · 超级运动</sub> |
| <img src="assets/bikes/yamaha-yzf-r9.jpg" width="400" alt="Yamaha YZF-R9" /><br/>**Yamaha YZF-R9**<br/><sub>2026 · 超级运动</sub> | <img src="assets/bikes/suzuki-hayabusa.jpg" width="400" alt="Suzuki Hayabusa" /><br/>**Suzuki Hayabusa**<br/><sub>2026 · 运动旅行</sub> |
| <img src="assets/bikes/triumph-speed-triple.jpg" width="400" alt="Triumph Speed Triple 1200 RS" /><br/>**Triumph Speed Triple 1200 RS**<br/><sub>2026 · 街车</sub> | <img src="assets/bikes/royal-enfield-gt650.jpg" width="400" alt="Royal Enfield Continental GT 650" /><br/>**Royal Enfield Continental GT 650**<br/><sub>2026 · 咖啡骑士</sub> |
| <img src="assets/bikes/bmw-r90s.jpg" width="400" alt="BMW R 90 S" /><br/>**BMW R 90 S**<br/><sub>1973 · 经典</sub> | <img src="assets/bikes/honda-cb750-four.jpg" width="400" alt="Honda CB750 Four" /><br/>**Honda CB750 Four**<br/><sub>1969 · 经典</sub> |

全部车型在 `data/bikes.json`，照片与出处见 `assets/bikes/` 和 [`CREDITS.md`](CREDITS.md)。

## 功能

- **自动识别语言** — 有保存的选择（`localStorage`）时优先使用；没有则根据访问 IP 的国家（`ipapi.co`，失败时用 `ipwho.is`，2.6 秒超时）决定，两者都无响应时遵循 `navigator.language`。页头的选择器可随时切换，选择会被记住。
- **多角度图库** — 每款车只收录实际拥有的角度（侧面、正面、前 3/4、后 3/4、仪表、发动机、细节、行驶）。详情页可用左右按钮、缩略图、滑动和键盘方向键切换，并显示当前角度名称。
- **LATEST ARRIVALS 聚焦** — 把年份最新的车型放在顶部轨道。
- **按品牌浏览** — 点击 17 个品牌图块，即可筛选出该品牌的收藏。
- **年代与排气量筛选、排序、搜索** — 经典/现代/最新标签页，另加四段排气量（400 cc 以下 · 401–750 · 751–1,000 · 1,001 cc 以上），按年份、价格、品牌或收录时间排序，一个搜索框覆盖四种语言的车型名、类别和介绍。
- **参数对比** — 在卡片或详情页中选择最多 3 款车，把排量、最大功率、扭矩、极速、重量、年款、类别与价格放在一张表里并排查看。选择在刷新后保留，切换语言时随之切换。
- **收藏的车型** — 卡片与详情页上的爱心会把心仪的车型存进 `localStorage`，工具栏的*已收藏*开关可以将典藏收窄到这些车型，并显示已收藏的数量。
- **随机一台** — 工具栏上的一个按钮会从当前筛选结果里随机打开一台车，63 台不必逐个翻也能一直走下去；地址栏会立刻带上这台车的深链，可以直接分享。
- **同一品牌的其它车型** — 详情页下方列出同一品牌最多 3 台其它车型，可以顺着一个品牌的演变一路看下去。
- **详情弹窗** — 图库、完整参数、国内官方售价、厂商官方链接，以及每张照片的摄影师与许可。
- **深链接与复制链接** — `#bike=kawasaki-ninja-h2r` 可直接打开该车型详情；详情页下方的“复制这台车的链接”按钮会把该地址放进剪贴板，发通知或消息时能直接把一台车贴过去。
- **响应式与无障碍** — 375–430px 手机（适配 iOS Safari 安全区）、平板、桌面布局。手机上详情页以全屏面板打开，图片与正文不重叠。支持键盘操作（Enter/Space 打开、Esc 关闭、←/→ 切换照片）和 `prefers-reduced-motion`。

## 整体结构

```mermaid
flowchart TD
    subgraph SITE["GitHub Pages · bigad2007.github.io/moto-atelier"]
        HTML["index.html<br/>首屏 · 聚焦 · 品牌 · 收藏 · 详情弹窗"]
        CSS["assets/css/style.css<br/>暗色主题: 黑 #09090B · 金 #D4AF37"]
        APP["assets/js/app.js<br/>启动 · 语言 · 渲染 · 筛选 · 图库"]
        DICT["assets/js/i18n.js<br/>界面词典: ko · en · ja · zh"]
        JSON["data/bikes.json<br/>63 台 · 参数 · 图库 · 翻译"]
        IMG["assets/bikes/*.jpg<br/>167 张照片"]
    end

    HTML --> CSS
    HTML --> APP
    APP --> DICT
    APP -->|"fetch()"| JSON
    JSON -->|"gallery src"| IMG
    APP -->|"renderHero · renderLatest<br/>renderBrands · renderCards"| HTML
```

负责行为的脚本只有一个 `app.js`：启动、选择语言、读取一次 `bikes.json`，然后用这一个数组构建所有视图。

## 语言的判定

```mermaid
flowchart TD
    A["boot()"] --> B{"有已保存的语言?<br/>localStorage · motoAtelier.lang"}
    B -->|"有"| C["使用已保存的语言"]
    B -->|"没有"| D["从 navigator.languages 中<br/>取第一个支持的语言开始"]
    D --> E["detectCountry()<br/>ipapi.co · 2.6 秒超时"]
    E -->|"无响应"| F["ipwho.is · 2.6 秒超时"]
    E -->|"国家代码"| H{"该国家在 GEO_MAP 中?"}
    F -->|"国家代码"| H
    F -->|"无响应"| G["保持浏览器语言"]
    H -->|"是"| I["切换到对应语言"]
    H -->|"否"| G
    C --> J["apply()<br/>文案 · 元标签 · html lang · 重新渲染"]
    I --> J
    G --> J
    J --> K["页头选择器的手动切换会保存<br/>并在此后一直优先"]
```

国家查询不会阻塞页面：先渲染，当国家映射到四种语言之一时再切换。

## 一条 JSON 生成的四个位置

```mermaid
flowchart LR
    J["data/bikes.json 中的一个对象"] --> C["收藏卡片<br/>gallery[0] · 车型名 · 年份 · 价格"]
    J --> S["LATEST ARRIVALS 轨道<br/>年份属于最新一批时显示"]
    J --> M["详情弹窗<br/>全部角度 · 完整参数 · 官方价 · 出处"]
    J --> B["品牌筛选<br/>计入该品牌的车辆数"]
    M --> D["深链接<br/>#bike=id"]
```

添加一台车就是添加一个对象。这一个对象同时产出它的卡片、聚焦位置、详情页和筛选计数。

## 目录结构

```text
moto-atelier/
├── index.html              # 单页 (首屏 · 聚焦 · 品牌 · 收藏 · 详情弹窗)
├── CREDITS.md              # 167 张照片的摄影师 · 许可 · 原始链接
├── assets/
│   ├── css/style.css       # 暗色奢华主题 (黑 #09090B · 金 #D4AF37)
│   ├── js/i18n.js          # 四种语言的界面词典
│   ├── js/app.js           # 语言识别 · 渲染 · 筛选 · 搜索 · 图库 · 弹窗
│   └── bikes/*.jpg         # 167 张摩托车照片 (Wikimedia Commons, CC)
├── data/bikes.json         # 全部车型数据 (只改这一个文件，站点就会更新)
└── tools/                  # 制作阶段的脚本 (不影响站点运行)
```

## 添加一台车

`data/bikes.json` 是一个数组，一个对象即可生成卡片、聚焦位置和详情图库。

```json
{
  "id": "kawasaki-ninja-h2r",
  "brand": "kawasaki",
  "brandName": "Kawasaki",
  "model": "Ninja H2 R",
  "year": 2026,
  "category": "超级运动",
  "displacement": 998,
  "power": "310 ps (冲压进气 326 ps)",
  "torque": "165.0 Nm",
  "topSpeed": "400 km/h 以上 (赛道)",
  "weight": 216,
  "engine": "水冷直列四缸 DOHC 机械增压",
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

- `gallery[0]` 是卡片和首屏使用的代表照片。
- `angle` 取值：`side` · `front` · `front34` · `rear34` · `cockpit` · `engine` · `detail` · `action`
- 没有 `i18n` 的车型会直接显示韩语原文。

## 照片与许可

所有照片都是 Wikimedia Commons 的公开许可图片，摄影师、许可和原始链接列在 [`CREDITS.md`](CREDITS.md) 以及每个详情页底部。只有确实拥有不同角度的车型才放多张照片，缺失的角度不会用其他车型的照片填补。

## 本地预览

```bash
python3 -m http.server 8000
# http://localhost:8000
```

`data/bikes.json` 通过 `fetch` 读取，因此请用本地服务器打开，而不是 `file://`。
