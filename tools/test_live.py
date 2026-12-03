#!/usr/bin/env python3
"""Verify the deployed GitHub Pages site."""
import json
from playwright.sync_api import sync_playwright

URL = "https://bigad2007.github.io/moto-atelier/"
SHOTS = "/workspace/moto-atelier-screenshots"
out = {}


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"])
        for name, vw, vh, mobile in [("live-mobile-390", 390, 844, True), ("live-desktop-1440", 1440, 900, False)]:
            ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mobile, has_touch=mobile,
                                device_scale_factor=2 if mobile else 1, locale="ko-KR")
            pg = ctx.new_page()
            errors = []
            pg.on("console", lambda m: errors.append(f"{m.type}:{m.text}") if m.type == "error" else None)
            pg.on("pageerror", lambda e: errors.append(f"pageerror:{e}"))
            pg.add_init_script("try{localStorage.setItem('motoAtelier.lang','ko')}catch(e){}")
            pg.goto(URL, wait_until="networkidle")
            pg.wait_for_selector(".card", timeout=30000)
            pg.wait_for_timeout(1200)
            info = {"errors": errors,
                    "cards": pg.eval_on_selector_all(".card", "e => e.length"),
                    "overflow": pg.evaluate("document.documentElement.scrollWidth - window.innerWidth"),
                    "ai": pg.evaluate("/(^|[^a-zA-Z])AI([^a-zA-Z]|$)|인공지능|자동 큐레이션/.test(document.body.innerText)")}
            pg.screenshot(path=f"{SHOTS}/{name}-home.png")

            # gallery: R6 (3 photos) and a cockpit shot
            pg.evaluate("document.querySelector('[data-id=\"yamaha-yzf-r6\"]').click()")
            pg.wait_for_selector("#bikeModal:not([hidden])")
            pg.wait_for_timeout(1200)
            info["r6"] = pg.evaluate("""() => {
              const imgs=[...document.querySelectorAll('.gallery-slide img')];
              return {count: document.querySelector('#galleryCount').textContent,
                      thumbs: document.querySelectorAll('.gallery-thumb').length,
                      angles: [...document.querySelectorAll('.gallery-thumb')].map(t=>t.getAttribute('aria-label')),
                      loaded: imgs.map(i=>[i.naturalWidth,i.naturalHeight]),
                      title: document.querySelector('#modalTitle').textContent};
            }""")
            pg.screenshot(path=f"{SHOTS}/{name}-r6.png")
            pg.evaluate("document.querySelectorAll('.gallery-thumb')[2].click()")
            pg.wait_for_timeout(900)
            info["r6_after"] = pg.evaluate("""() => ({count: document.querySelector('#galleryCount').textContent,
                 angle: document.querySelector('#galleryAngle').textContent,
                 ok: document.querySelectorAll('.gallery-slide img')[2].naturalWidth>0,
                 credit: document.querySelector('#modalCredit').innerText.slice(0,60)})""")
            pg.screenshot(path=f"{SHOTS}/{name}-r6-3.png")
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(400)

            # every gallery image on the page must load
            if name.startswith("live-desktop"):
                info["all_images"] = pg.evaluate("""async () => {
                  const res = await fetch('data/bikes.json'); const d = await res.json();
                  const srcs = [...new Set(d.flatMap(b => b.gallery.map(g => g.src)))];
                  const results = await Promise.all(srcs.map(src => new Promise(r => {
                    const im = new Image(); im.onload = () => r([src, im.naturalWidth]); im.onerror = () => r([src, 0]); im.src = src;
                  })));
                  return {total: results.length, broken: results.filter(([s,w]) => !w).map(([s]) => s)};
                }""")

            # languages
            langs = {}
            for lg in ["en", "ja", "zh"]:
                pg.click("#langBtn")
                pg.click(f'#langMenu li[data-lang="{lg}"]')
                pg.wait_for_timeout(700)
                langs[lg] = pg.evaluate("""() => ({lang: document.documentElement.lang,
                    hero: document.querySelector('.hero-title').innerText.replace(/\\n/g,' '),
                    card: document.querySelector('.card-name').textContent,
                    cat: document.querySelector('.card-specs span:last-child').textContent,
                    overflow: document.documentElement.scrollWidth - window.innerWidth})""")
                pg.screenshot(path=f"{SHOTS}/{name}-lang-{lg}.png")
            info["langs"] = langs
            out[name] = info
            ctx.close()
        b.close()


main()
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open(f"{SHOTS}/live-report.json", "w"), ensure_ascii=False, indent=1)
