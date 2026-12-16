"""Screenshots of the design-proposal mock-ups in tools/mock (phone size). Run: python3 tools/mock_screens.py out-dir"""
import asyncio, glob, os, subprocess, sys, time
from playwright.async_api import async_playwright
REPO = os.path.join(os.path.dirname(__file__), ".."); OUT = sys.argv[1]; PORT = 8812
async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2); pg = await ctx.new_page()
            for f in sorted(glob.glob(os.path.join(REPO, "tools", "mock", "*.html"))):
                n = os.path.basename(f)[:-5]
                await pg.goto(f"http://localhost:{PORT}/tools/mock/{n}.html"); await pg.wait_for_timeout(600)
                await pg.screenshot(path=os.path.join(OUT, f"mock-{n}.png"))
                h = await pg.evaluate("document.documentElement.scrollHeight")
                await pg.set_viewport_size({"width": 390, "height": h}); await pg.wait_for_timeout(200)
                await pg.screenshot(path=os.path.join(OUT, f"mock-{n}-full.png")); await pg.set_viewport_size({"width": 390, "height": 844}); print("shot", n)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
