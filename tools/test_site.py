#!/usr/bin/env python3
"""Local visual + behaviour check for MOTO ATELIER."""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = "/workspace/moto-atelier"
SHOTS = "/workspace/moto-atelier-screenshots"
PORT = 8777
os.makedirs(SHOTS, exist_ok=True)


def main():
    server = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                              cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    results = {}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
            only = os.environ.get("ONLY")
            sizes = [("mobile-390", 390, 844, True), ("mobile-430", 430, 932, True),
                     ("tablet-768", 768, 1024, True), ("desktop-1440", 1440, 900, False)]
            if only:
                sizes = [s for s in sizes if s[0] == only]
            for name, vw, vh, mobile in sizes:
                ctx = browser.new_context(viewport={"width": vw, "height": vh},
                                          device_scale_factor=2 if mobile else 1,
                                          is_mobile=mobile, has_touch=mobile,
                                          locale="ko-KR",
                                          user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1" if mobile else None))
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m: errors.append(f"console:{m.type}:{m.text}") if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(f"pageerror:{e}"))
                page.add_init_script("try{localStorage.setItem('motoAtelier.lang','ko')}catch(e){}")
                page.goto(f"http://127.0.0.1:{PORT}/", wait_until="networkidle")
                page.wait_for_selector(".card", timeout=15000)
                page.wait_for_timeout(900)

                info = {"errors": errors}
                info["overflow"] = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                info["cards"] = page.eval_on_selector_all(".card", "els => els.length")
                info["bodyAI"] = page.evaluate("/(^|[^a-zA-Z])AI([^a-zA-Z]|$)|인공지능|자동 큐레이션/.test(document.body.innerText)")
                page.screenshot(path=f"{SHOTS}/{name}-home.png", full_page=False)

                # open a card with a multi-image gallery (kawasaki-ninja-h2r)
                page.evaluate("document.querySelector('[data-id=\"kawasaki-ninja-h2r\"]').click()")
                page.wait_for_selector("#bikeModal:not([hidden])")
                page.wait_for_timeout(700)
                info["modal"] = page.evaluate("""() => {
                  const panel = document.querySelector('.modal-panel').getBoundingClientRect();
                  const stage = document.querySelector('.gallery-stage').getBoundingClientRect();
                  const body = document.querySelector('.modal-body').getBoundingClientRect();
                  const close = document.querySelector('.modal-close').getBoundingClientRect();
                  const thumbCount = document.querySelectorAll('.gallery-thumb').length;
                  const img = document.querySelector('.gallery-slide img');
                  return {panel:{x:panel.x,y:panel.y,w:panel.width,h:panel.height},
                          stage:{y:stage.y,h:stage.height,b:stage.bottom},
                          body:{y:body.y,h:body.height},
                          close:{x:close.x,y:close.y,w:close.width,h:close.height},
                          thumbCount, count: document.querySelector('#galleryCount').textContent,
                          angle: document.querySelector('#galleryAngle').textContent,
                          natural: img.naturalWidth, scrollW: document.querySelector('.modal-body').scrollWidth,
                          clientW: document.querySelector('.modal-body').clientWidth,
                          title: document.querySelector('#modalTitle').textContent};
                }""")
                page.screenshot(path=f"{SHOTS}/{name}-modal.png")
                # next slide via thumbnail 3
                if info["modal"]["thumbCount"] > 2:
                    page.evaluate("document.querySelectorAll('.gallery-thumb')[2].click()")
                    page.wait_for_timeout(700)
                    info["afterThumb"] = page.evaluate("""() => ({
                      count: document.querySelector('#galleryCount').textContent,
                      angle: document.querySelector('#galleryAngle').textContent,
                      natural: document.querySelectorAll('.gallery-slide img')[2].naturalWidth,
                      shift: document.querySelector('#galleryTrack').style.transform
                    })""")
                    page.screenshot(path=f"{SHOTS}/{name}-modal-3.png")
                page.keyboard.press("Escape")
                page.wait_for_timeout(400)

                # language switch
                langs = {}
                for lg in ["en", "ja", "zh"]:
                    page.click("#langBtn")
                    page.click(f'#langMenu li[data-lang="{lg}"]')
                    page.wait_for_timeout(600)
                    langs[lg] = page.evaluate("""() => ({
                        lang: document.documentElement.lang,
                        hero: document.querySelector('.hero-title').innerText.replace(/\\n/g,' '),
                        firstCard: document.querySelector('.card-name').textContent,
                        cat: document.querySelector('.card-specs span:last-child').textContent,
                        price: document.querySelector('.card-price').textContent,
                        count: document.querySelector('#resultCount').textContent,
                        overflow: document.documentElement.scrollWidth - window.innerWidth,
                        aiText: /(^|[^a-zA-Z])AI([^a-zA-Z]|$)|인공지능|人工知能|人工智能/.test(document.body.innerText)
                    })""")
                    page.screenshot(path=f"{SHOTS}/{name}-lang-{lg}.png")
                info["langs"] = langs
                results[name] = info
                ctx.close()
            browser.close()
    finally:
        server.terminate()

    print(json.dumps(results, ensure_ascii=False, indent=1)[:6000])
    json.dump(results, open("/workspace/moto-atelier-screenshots/report.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
