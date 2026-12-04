#!/usr/bin/env python3
"""Behaviour check for the new specification-comparison feature."""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = "/workspace/moto-atelier"
SHOTS = "/workspace/moto-atelier-screenshots"
PORT = 8791
os.makedirs(SHOTS, exist_ok=True)
out = {}


def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
            for name, vw, vh, mobile in [("cmp-mobile-390", 390, 844, True), ("cmp-desktop-1440", 1440, 900, False)]:
                ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mobile, has_touch=mobile,
                                    device_scale_factor=2 if mobile else 1, locale="ko-KR")
                pg = ctx.new_page()
                errors = []
                pg.on("console", lambda m: errors.append(f"{m.type}:{m.text}") if m.type == "error" else None)
                pg.on("pageerror", lambda e: errors.append(f"pageerror:{e}"))
                pg.add_init_script("try{localStorage.setItem('motoAtelier.lang','ko');localStorage.removeItem('motoAtelier.compare')}catch(e){}")
                pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="networkidle")
                pg.wait_for_selector(".card", timeout=15000)
                pg.wait_for_timeout(800)

                info = {"errors": errors}
                info["overflow"] = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                info["compareButtons"] = pg.eval_on_selector_all(".card-compare", "els => els.length")
                info["trayHidden"] = pg.evaluate("document.querySelector('#compareTray').hidden")

                # every image referenced by the data (cards + galleries) loads
                info["images"] = pg.evaluate("""async () => {
                  const res = await fetch('data/bikes.json'); const d = await res.json();
                  const srcs = [...new Set(d.flatMap(b => b.gallery.map(g => g.src)))];
                  const r = await Promise.all(srcs.map(s => new Promise(ok => {
                    const im = new Image(); im.onload = () => ok([s, im.naturalWidth]); im.onerror = () => ok([s, 0]); im.src = s;
                  })));
                  return {total: r.length, broken: r.filter(([, w]) => !w).map(([s]) => s)};
                }""")

                # new models present
                info["newModels"] = pg.eval_on_selector_all(
                    ".card", "els => els.map(e => e.dataset.id).filter(id => ['ducati-diavel-v4','harley-sportster-s','royal-enfield-bear-650','honda-cbx-1000','kawasaki-z1-900'].includes(id))")

                # select three machines for comparison
                for bid in ["ducati-diavel-v4", "kawasaki-z1-900", "harley-sportster-s"]:
                    pg.evaluate(f"document.querySelector('.card[data-id=\"{bid}\"] .card-compare').click()")
                    pg.wait_for_timeout(200)
                info["afterPick"] = pg.evaluate("""() => ({
                    trayHidden: document.querySelector('#compareTray').hidden,
                    count: document.querySelector('#compareCount').textContent,
                    slots: [...document.querySelectorAll('.compare-slot span')].map(e => e.textContent),
                    openDisabled: document.querySelector('#compareOpen').disabled,
                    bodyPad: getComputedStyle(document.body).paddingBottom,
                    overflow: document.documentElement.scrollWidth - window.innerWidth
                })""")
                pg.screenshot(path=f"{SHOTS}/{name}-tray.png")

                # a fourth pick must be ignored (3 max)
                pg.evaluate("document.querySelector('.card[data-id=\"honda-cbx-1000\"] .card-compare').click()")
                pg.wait_for_timeout(200)
                info["maxThree"] = pg.evaluate("document.querySelectorAll('.compare-slot').length")

                # open the comparison table
                pg.evaluate("document.querySelector('#compareOpen').click()")
                pg.wait_for_selector("#compareModal:not([hidden])")
                pg.wait_for_timeout(500)
                info["table"] = pg.evaluate("""() => {
                  const t = document.querySelector('#compareTable');
                  const sc = document.querySelector('.compare-scroll');
                  return {cols: t.tHead.rows[0].cells.length, rows: t.tBodies[0].rows.length,
                          labels: [...t.tBodies[0].rows].map(r => r.cells[0].textContent),
                          models: [...t.tHead.rows[0].cells].slice(1).map(c => c.querySelector('.compare-model').textContent),
                          firstRow: [...t.tBodies[0].rows[0].cells].map(c => c.textContent),
                          scrollW: sc.scrollWidth, clientW: sc.clientWidth,
                          pageOverflow: document.documentElement.scrollWidth - window.innerWidth};
                }""")
                pg.screenshot(path=f"{SHOTS}/{name}-table.png")

                # language switch while the table is open
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(300)
                pg.click("#langBtn")
                pg.click('#langMenu li[data-lang="en"]')
                pg.wait_for_timeout(700)
                info["en"] = pg.evaluate("""() => ({
                    count: document.querySelector('#compareCount').textContent,
                    open: document.querySelector('#compareOpen').textContent,
                    clear: document.querySelector('#compareClear').textContent,
                    cardBtn: document.querySelector('.card-compare-label').textContent,
                    overflow: document.documentElement.scrollWidth - window.innerWidth
                })""")
                pg.screenshot(path=f"{SHOTS}/{name}-tray-en.png")

                # persistence across reload
                pg.reload(wait_until="domcontentloaded")
                pg.wait_for_selector(".card", timeout=15000)
                pg.wait_for_timeout(900)
                info["persisted"] = pg.evaluate("() => ({slots: document.querySelectorAll('.compare-slot').length, hidden: document.querySelector('#compareTray').hidden})")

                # clear
                pg.evaluate("document.querySelector('#compareClear').click()")
                pg.wait_for_timeout(300)
                info["cleared"] = pg.evaluate("() => ({hidden: document.querySelector('#compareTray').hidden, bodyPad: getComputedStyle(document.body).paddingBottom})")

                # new model modal (detail sheet) in English
                pg.evaluate("document.querySelector('.card[data-id=\"ducati-diavel-v4\"]').click()")
                pg.wait_for_selector("#bikeModal:not([hidden])")
                pg.wait_for_timeout(600)
                info["diavel"] = pg.evaluate("""() => ({
                    title: document.querySelector('#modalTitle').textContent,
                    summary: document.querySelector('#modalSummary').textContent.slice(0, 60),
                    specs: [...document.querySelectorAll('.spec dd')].map(e => e.textContent),
                    labels: [...document.querySelectorAll('.spec dt')].map(e => e.textContent),
                    price: document.querySelector('#modalPrice').textContent,
                    credit: document.querySelector('#modalCredit').textContent.slice(0, 50),
                    compareBtn: document.querySelector('#modalCompare').textContent,
                    imgOK: document.querySelector('.gallery-slide img').naturalWidth > 0
                })""")
                pg.screenshot(path=f"{SHOTS}/{name}-diavel.png")
                pg.evaluate("document.querySelector('#modalCompare').click()")
                pg.wait_for_timeout(300)
                info["modalCompareAdds"] = pg.evaluate("() => ({btn: document.querySelector('#modalCompare').textContent, slots: document.querySelectorAll('.compare-slot').length})")
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(300)
                info["errors"] = errors
                out[name] = info
                ctx.close()
            b.close()
    finally:
        srv.terminate()
    print(json.dumps(out, ensure_ascii=False, indent=1)[:7000])
    json.dump(out, open(f"{SHOTS}/compare-report.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
