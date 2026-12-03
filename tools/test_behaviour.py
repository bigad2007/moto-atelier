#!/usr/bin/env python3
"""Behaviour checks: search, filters, deep link, IP-based language detection."""
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = "/workspace/moto-atelier"
PORT = 8781
out = {}


def run():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--no-sandbox"])

            # 1. IP detection (mocked) — no saved language, browser locale en-US
            for cc, expect in [("JP", "ja"), ("CN", "zh"), ("FR", "en"), ("KR", "ko")]:
                ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="en-US", is_mobile=True, has_touch=True)
                pg = ctx.new_page()
                pg.route("https://ipapi.co/json/", lambda route, _req=None, cc=cc: route.fulfill(
                    status=200, content_type="application/json", body=json.dumps({"country_code": cc})))
                pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="domcontentloaded")
                pg.wait_for_selector(".card", timeout=15000)
                pg.wait_for_timeout(1200)
                lang = pg.evaluate("document.documentElement.lang")
                out[f"geo-{cc}"] = {"expected": expect, "got": lang, "ok": lang.startswith(expect)}
                ctx.close()

            # 2. ipapi failure -> ipwho.is fallback
            ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="en-US", is_mobile=True)
            pg = ctx.new_page()
            pg.route("https://ipapi.co/json/", lambda route, _req=None: route.abort())
            pg.route("https://ipwho.is/", lambda route, _req=None: route.fulfill(
                status=200, content_type="application/json", body=json.dumps({"success": True, "country_code": "JP"})))
            pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="domcontentloaded")
            pg.wait_for_selector(".card", timeout=15000)
            pg.wait_for_timeout(1400)
            out["geo-fallback"] = {"expected": "ja", "got": pg.evaluate("document.documentElement.lang")}
            ctx.close()

            # 3. manual choice wins over IP and persists
            ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="ko-KR", is_mobile=True)
            pg = ctx.new_page()
            pg.route("https://ipapi.co/json/", lambda route, _req=None: route.fulfill(
                status=200, content_type="application/json", body=json.dumps({"country_code": "JP"})))
            pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="domcontentloaded")
            pg.wait_for_selector(".card", timeout=15000)
            pg.wait_for_timeout(1000)
            pg.click("#langBtn")
            pg.click('#langMenu li[data-lang="zh"]')
            pg.wait_for_timeout(500)
            first = pg.evaluate("document.documentElement.lang")
            pg.reload(wait_until="domcontentloaded")
            pg.wait_for_selector(".card", timeout=15000)
            pg.wait_for_timeout(1200)
            out["manual"] = {"afterPick": first, "afterReload": pg.evaluate("document.documentElement.lang"),
                             "saved": pg.evaluate("localStorage.getItem('motoAtelier.lang')")}

            # 4. search / brand / era / deep link
            pg.click("#langBtn"); pg.click('#langMenu li[data-lang="ko"]'); pg.wait_for_timeout(400)
            pg.fill("#searchInput", "파니갈레")
            pg.wait_for_timeout(600)
            out["search-ko"] = pg.eval_on_selector_all(".card", "els => els.map(e => e.dataset.id)")
            pg.fill("#searchInput", "hayabusa")
            pg.wait_for_timeout(600)
            out["search-en"] = pg.eval_on_selector_all(".card", "els => els.map(e => e.dataset.id)")
            pg.fill("#searchInput", "")
            pg.wait_for_timeout(500)
            pg.evaluate("document.querySelector('.brand-tile[data-brand=\"ducati\"]').click()")
            pg.wait_for_timeout(900)
            out["brand"] = {"cards": pg.eval_on_selector_all(".card", "els => els.length"),
                            "count": pg.inner_text("#resultCount")}
            pg.evaluate("document.querySelector('#resetFilters').click()")
            pg.wait_for_timeout(400)
            pg.evaluate("document.querySelector('.era-tab[data-era=\"classic\"]').click()")
            pg.wait_for_timeout(600)
            out["era-classic"] = pg.eval_on_selector_all(".card", "els => els.map(e => e.dataset.id)")

            # deep link
            pg.goto(f"http://127.0.0.1:{PORT}/#bike=yamaha-yzf-r6", wait_until="domcontentloaded")
            pg.wait_for_selector("#bikeModal:not([hidden])", timeout=15000)
            pg.wait_for_timeout(900)
            out["deeplink"] = {"title": pg.inner_text("#modalTitle"), "count": pg.inner_text("#galleryCount"),
                               "thumbs": pg.eval_on_selector_all(".gallery-thumb", "e => e.length"),
                               "imgOK": pg.evaluate("document.querySelector('.gallery-slide img').naturalWidth > 0")}
            pg.screenshot(path="/workspace/moto-atelier-screenshots/mobile-390-r6-modal.png")
            ctx.close()
            b.close()
    finally:
        srv.terminate()


try:
    run()
except Exception as e:
    out['error'] = repr(e)
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open("/workspace/moto-atelier-screenshots/behaviour.json", "w"), ensure_ascii=False, indent=1)
