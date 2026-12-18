"""Captures phone-sized, full-page screenshots of the main screens in light and dark, for design review.
Run: python3 tools/screens.py [out-dir]   (needs Playwright + Chromium). Not a test: it never fails on content."""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "screens")
PORT = 8811; U = f"http://localhost:{PORT}/index.html"
PAGES = [("calculate", "#/calculate"), ("calc-group", "#/calculate/c/stroke"), ("calc-gcs", "#/calculate/s/gcs"), ("calc-nihss", "#/calculate/s/nihss"),
         ("calc-ich", "#/calculate/s/ich"), ("guide", "#/guide"), ("guide-gcs", "#/guide/s/gcs"), ("guide-hunthess", "#/guide/s/hunthess"),
         ("drugs", "#/drugs"), ("drugs-protocols", "#/drugs/protocols"), ("drugs-monographs", "#/drugs/monographs"),
         ("drug-mannitol", "#/drugs/d/mannitol"), ("drug-ceftriaxone", "#/drugs/d/ceftriaxone"), ("protocol-status", "#/drugs/t/status"), ("protocol-bp", "#/drugs/t/bp-targets"), ("protocol-disiadh", "#/drugs/t/di-siadh"), ("family-opioid", "#/drugs/f/opioid"),
         ("tool-steroid", "#/drugs/c/steroid"), ("consent", "#/consent"), ("consent-group", "#/consent/c/trauma"), ("consent-evd", "#/consent/p/evd"),
         ("settings", "#/settings"), ("settings-about", "#/settings/about"), ("recents", "#/recents"), ("notes", "#/notes"), ("home", "#/home"),
         ("exam", "#/exam"), ("exam-neurosurgery", "#/exam/s/neurosurgery"), ("exam-topic", "#/exam/t/nc-monro-kellie-icp-waveform"), ("drugs-protocols-new", "#/drugs/t/icp-tiers"),
         ("calc-apfel", "#/calculate/s/apfel"), ("calc-anaesthesia", "#/calculate/c/anaesthesia"),
         ("drug-diclofenac", "#/drugs/d/diclofenac"), ("drug-levetiracetam", "#/drugs/d/levetiracetam"), ("drug-temozolomide", "#/drugs/d/temozolomide"),
         ("protocol-sah", "#/drugs/t/sah-management"), ("protocol-craniotomy", "#/drugs/t/craniotomy-anaes"), ("exam-neurology", "#/exam/s/neurology"), ("exam-neurocritical", "#/exam/s/neurocritical"), ("consent-pf-tumour", "#/consent/p/pf-tumour"), ("guide-nihss", "#/guide/s/nihss")]
# pages also shot with every folding section open (Expand all)
EXPANDED = [("drug-diclofenac", "#/drugs/d/diclofenac"), ("drug-levetiracetam", "#/drugs/d/levetiracetam"), ("protocol-sah", "#/drugs/t/sah-management"),
            ("guide-gcs", "#/guide/s/gcs"), ("guide-hunthess", "#/guide/s/hunthess"), ("consent-evd", "#/consent/p/evd"), ("consent-pf-tumour", "#/consent/p/pf-tumour")]
SEARCHES = [("search-mannitol", "#/home", "mannitol"), ("search-evd", "#/home", "evd"), ("search-gcs", "#/home", "gcs"), ("search-tb", "#/home", "tb meningitis")]

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            for theme in ("light", "dark"):
                ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, color_scheme=theme)
                pg = await ctx.new_page()
                await pg.goto(U); await pg.wait_for_timeout(800)
                await pg.evaluate("t => { try { var s = JSON.parse(localStorage.getItem('insula.settings') || '{}'); } catch (e) {} document.documentElement.setAttribute('data-theme', t); }", theme)
                for name, h in PAGES:
                    await pg.goto(U + h); await pg.wait_for_timeout(900)
                    await pg.evaluate(f"document.documentElement.setAttribute('data-theme', '{theme}')"); await pg.wait_for_timeout(150)
                    await pg.screenshot(path=os.path.join(OUT, f"{theme}-{name}-top.png"))
                    if theme == "light": await pg.screenshot(path=os.path.join(OUT, f"{theme}-{name}-full.png"), full_page=True)
                    print("shot", theme, name)
                if theme == "light":
                    for name, h in EXPANDED:
                        await pg.goto(U + "#/home"); await pg.wait_for_timeout(300); await pg.goto(U + h); await pg.wait_for_timeout(1200)
                        if await pg.locator("[data-act=acc-all]").count():
                            await pg.click("[data-act=acc-all]"); await pg.wait_for_timeout(300)
                        await pg.screenshot(path=os.path.join(OUT, f"{theme}-{name}-expanded.png"), full_page=True)
                        print("shot expanded", name)
                for name, h, q in SEARCHES:
                    await pg.goto(U + h); await pg.wait_for_timeout(700)
                    await pg.fill("#search", q); await pg.wait_for_timeout(1200)
                    await pg.evaluate(f"document.documentElement.setAttribute('data-theme', '{theme}')"); await pg.wait_for_timeout(150)
                    await pg.screenshot(path=os.path.join(OUT, f"{theme}-{name}-top.png"))
                    if theme == "light": await pg.screenshot(path=os.path.join(OUT, f"{theme}-{name}-full.png"), full_page=True)
                await ctx.close()
            await b.close()
    finally:
        srv.terminate()
asyncio.run(main())
