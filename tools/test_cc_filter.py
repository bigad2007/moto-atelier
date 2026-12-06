#!/usr/bin/env python3
"""Check the displacement filter chips on desktop and mobile."""
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = "/workspace/moto-atelier"
SHOTS = "/workspace/moto-atelier-screenshots"
PORT = 8791
out = {}

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                       cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"])
        for name, vw, vh, mobile in [("cc-desktop", 1440, 900, False), ("cc-mobile", 390, 844, True)]:
            ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mobile, has_touch=mobile,
                                device_scale_factor=2 if mobile else 1, locale="ko-KR")
            pg = ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(f"{m.type}:{m.text}") if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(f"pageerror:{e}"))
            pg.add_init_script("try{localStorage.setItem('motoAtelier.lang','ko')}catch(e){}")
            pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="networkidle")
            pg.wait_for_selector(".card", timeout=15000)
            pg.wait_for_timeout(700)
            info = {"errors": errs}
            tabs = pg.eval_on_selector_all(".cc-tab", "els => els.map(e => [e.dataset.cc, e.innerText.trim()])")
            info["tabs"] = tabs
            info["total"] = pg.eval_on_selector_all(".card", "e => e.length")
            pg.eval_on_selector(".cc-tabs", "e => e.scrollIntoView({block:'center'})")
            pg.wait_for_timeout(400)
            pg.locator(".cc-tabs").screenshot(path=f"{SHOTS}/{name}-tabs.png")
            res = {}
            for key in ["small", "mid", "litre", "open"]:
                pg.click(f'.cc-tab[data-cc="{key}"]')
                pg.wait_for_timeout(450)
                res[key] = {
                    "ids": pg.eval_on_selector_all(".card", "els => els.map(e => e.dataset.id)"),
                    "count": pg.inner_text("#resultCount"),
                    "chip": pg.eval_on_selector("#activeCcChip", "e => [e.hidden, e.innerText]"),
                }
                if key == "litre":
                    pg.locator("#collection .toolbar").screenshot(path=f"{SHOTS}/{name}-filtered.png")
            info["bands"] = res
            # combine with era filter and reset
            pg.click('.cc-tab[data-cc="open"]')
            pg.click('.era-tab[data-era="classic"]')
            pg.wait_for_timeout(400)
            info["open+classic"] = pg.eval_on_selector_all(".card", "els => els.map(e => e.dataset.id)")
            pg.click("#activeCcChip")
            pg.wait_for_timeout(400)
            info["chip_cleared"] = {"count": pg.inner_text("#resultCount"),
                                    "active": pg.eval_on_selector(".cc-tab.is-active", "e => e.dataset.cc")}
            pg.click("#resetFilters")
            pg.wait_for_timeout(400)
            info["reset"] = {"count": pg.inner_text("#resultCount"),
                             "active": pg.eval_on_selector(".cc-tab.is-active", "e => e.dataset.cc")}
            # language labels
            pg.click("#langBtn"); pg.click('#langMenu li[data-lang="en"]'); pg.wait_for_timeout(500)
            info["en_tabs"] = pg.eval_on_selector_all(".cc-tab", "els => els.map(e => e.innerText.trim())")
            info["en_count"] = pg.inner_text("#resultCount")
            pg.locator(".cc-tabs").screenshot(path=f"{SHOTS}/{name}-tabs-en.png")
            out[name] = info
            ctx.close()
        b.close()
finally:
    srv.terminate()

print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open(f"{SHOTS}/cc-report.json", "w"), ensure_ascii=False, indent=1)
