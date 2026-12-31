import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright
root, out, port = sys.argv[1], sys.argv[2], int(sys.argv[3]); U = f"http://localhost:{port}/index.html"; new = "after" in out
async def main():
    os.makedirs(out, exist_ok=True); srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "-d", root], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, theme in (("light", 390, "light"), ("dark", 390, "dark"), ("small", 320, "light")):
            c = await b.new_context(viewport={"width": w, "height": 844 if w > 330 else 568}, device_scale_factor=2, color_scheme=theme); g = await c.new_page(); g.set_default_timeout(8000)
            async def shot(k):
                await g.wait_for_timeout(700); await g.screenshot(path=f"{out}/{name}-{k}.jpg", type="jpeg", quality=80)
                if await g.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): print("WIDE", name, k)
            async def go(h): await g.goto("about:blank"); await g.goto(U + h); await g.wait_for_timeout(900)
            async def run(k, f):
                try: await f(); await shot(k)
                except Exception as e: print("ERR", out, name, k, str(e)[:200])
            async def dose():
                await go("#/drugs/d/heparin"); await g.click("[data-dose-open]"); await g.fill("#ds-kg", "70"); await g.select_option("#ds-sS", "x"); await g.fill("#ds-sA", "25,000"); await g.select_option("#ds-sU", "units"); await g.fill("#ds-sV", "5")
            async def load():
                await go("#/infusion"); await g.click('[data-inf=view][data-v=load]')
                for k, v in (("amount", "1000"), ("volume", "100"), ("kg", "100"), ("ld", "20"), ("ldMin", "40"), ("ldMax", "1,500")): await g.fill(f"#inf-{k}", v)
                if await g.locator("[data-act=inf-confirm]").count(): await g.click("[data-act=inf-confirm]")
                await g.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            async def phen(): await go("#/drugs/c/phenytoin"); await g.fill("#ph-level", "8"); await g.fill("#ph-alb", "10")
            async def stale():
                await go("#/calculate/s/gcs"); await g.locator('input[name=e]').nth(1).evaluate("e => e.click()"); await g.evaluate("(() => { const n = Date.now; Date.now = () => n() + 42 * 60000; location.hash = '#/home'; })()"); await g.wait_for_timeout(500); await g.evaluate("location.hash = '#/calculate/s/gcs'")
            async def cons():
                await go("#/consent/p/burr-hole-sdh"); await g.evaluate("document.querySelectorAll('.cs-page details').forEach(d => d.open = true)"); await g.locator(".cs-paper-sec > .cl-h .cl-btn").click(); await g.fill("#csf-patient", "Test Name"); await g.wait_for_timeout(400); await g.locator("[data-act=consent-print]").first.evaluate("e => e.scrollIntoView({block: 'center'})")
            async def find(): await go("#/home"); await g.fill("#search", "discharge"); await g.wait_for_timeout(1500)
            async def hist(): await go("#/drugs/d/mannitol"); await go("#/settings/data"); await g.evaluate("document.getElementById('s-history').scrollIntoView()")
            for k, f in (("dose", dose), ("load", load), ("phenytoin", phen), ("stale", stale), ("consent", cons), ("search", find), ("history", hist)): await run(k, f)
        await b.close()
    srv.terminate()
asyncio.run(main())
