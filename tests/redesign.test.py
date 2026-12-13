"""v0.17 redesign: Island theme (light and dark), hero Home with tiles and zoom, Favourites, Case notes (memory only), fonts.
Run: python3 tests/redesign.test.py"""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8774; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
async def pick(pg, inp, val): await pg.click(f'.field[data-field="{inp}"] input[value="{val}"] >> xpath=..')

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 392, "height": 860}, device_scale_factor=2, color_scheme="light")
            await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
            pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            h = lambda: pg.evaluate("location.hash")
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            await pg.evaluate("document.fonts.ready")
            # ---- hero ----
            check("hero header: wordmark INSULA / NEURO SCORE, settings at top right", await pg.locator(".hero .wm-a").inner_text() == "INSULA" and await pg.locator(".hero .wm-b").inner_text() == "NEURO SCORE"
                  and await pg.locator(".hero .hero-top a[aria-label=Settings]").count() == 1)
            check("headline 'Your pocket neuro companion.' with 'neuro' highlighted", (await pg.locator(".hero-line").inner_text()).replace("\n", " ") == "Your pocket neuro companion." and await pg.locator(".hero-line .hl").inner_text() == "neuro")
            fam = await pg.evaluate("[getComputedStyle(document.querySelector('.wm-a')).fontFamily, getComputedStyle(document.querySelector('.hero-line')).fontFamily, getComputedStyle(document.body).fontFamily]")
            check("fonts: Bebas Neue wordmark, Poppins headings, Noto Sans body", fam[0].startswith('"Bebas Neue"') and fam[1].startswith("Poppins") and fam[2].startswith('"Noto Sans"'), str(fam))
            loaded = await pg.evaluate("[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/\"/g, ''))")
            check("bundled fonts load offline (Poppins, Noto Sans, Bebas Neue)", all(any(n == x for x in loaded) for n in ["Poppins", "Noto Sans", "Bebas Neue"]), str(sorted(set(loaded))))
            # ---- tiles ----
            labels = [t.strip() for t in await pg.locator(".home-tile .tile-label").all_inner_texts()]
            check("six tiles, headings only", labels == ["Calculate", "Guide", "Consent", "Quick exam", "Case notes", "Favourites"] and await pg.locator(".home-tile .sub, .home-tile p").count() == 0, str(labels))
            sizes = await pg.locator(".home-tile").evaluate_all("els => els.map(e => [Math.round(e.getBoundingClientRect().height), getComputedStyle(e).borderRadius])")
            check("all tiles share one design (same height and shape)", len(set(map(tuple, sizes))) == 1, str(sizes))
            check("tiles give press feedback (scale on :active)", "home-tile:active { transform: scale(0.96)" in open(os.path.join(ROOT, "css", "components.css")).read())
            await pg.screenshot(path=f"{SHOTS}/v17_home_light.png")
            await pg.click('.home-tile[data-tile="calculate"]'); await pg.wait_for_timeout(60)
            check("tapping a tile zooms (a veil grows out of the tile)", await pg.locator(".zoom-veil.is-open").count() == 1)
            await pg.wait_for_timeout(700)
            check("…then opens the section, and the veil is gone", await h() == "#/calculate" and await pg.locator(".zoom-veil").count() == 0)
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            await pg.click('.home-tile[data-tile="favorites"]'); await pg.wait_for_timeout(700)
            check("Favourites tile opens favourite scores and guides", await h() == "#/favorites" and await pg.locator("#home-favorites").count() == 1 and await pg.locator("#home-favoriteGuides").count() == 1)
            await pg.evaluate("window.handleBack()"); await pg.wait_for_timeout(200)
            check("Back from Favourites returns Home", await h() == "#/home")
            await pg.click('.home-tile[data-tile="quick"]'); await pg.wait_for_timeout(700)
            check("Quick exam tile opens the quick examination group", await h() == "#/calculate/c/quick-exam")
            # ---- capsule navigation ----
            nav = await pg.evaluate("(() => { const n = document.querySelector('.bottomnav'), r = n.getBoundingClientRect(), s = getComputedStyle(n); return [r.left > 0, innerWidth - r.right > 0, innerHeight - r.bottom > 4, s.borderRadius]; })()")
            check("bottom navigation is a floating capsule", nav[0] and nav[1] and nav[2] and nav[3].startswith("9"), str(nav))
            # ---- case notes ----
            await pg.goto(U + "#/calculate/s/gcs"); await pg.wait_for_selector(".field")
            check("Add to case notes is disabled until the score is complete", await pg.locator('[data-act="calc-case"]').is_disabled())
            for i, v in [("e", "2"), ("v", "3"), ("m", "4")]: await pick(pg, i, v)
            await pg.click('[data-act="calc-case"]'); await pg.wait_for_timeout(100)
            check("adding shows a toast with Open", "added to case notes (1)" in await pg.locator(".toast").inner_text())
            await pg.click('[data-act="calc-case"]'); await pg.wait_for_timeout(100)
            check("adding the same score again updates it (no duplicate)", "updated in case notes (1)" in await pg.locator(".toast").inner_text())
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            check("Case notes tile shows the count for this session", await pg.locator('.home-tile[data-tile="notes"] .tile-count').inner_text() == "1")
            await pg.goto(U + "#/notes"); await pg.wait_for_selector("#case-text")
            note = await pg.locator("#case-text").inner_text()
            check("note lists the score with its components", "GCS" in note and "9" in note and "E2" in note and note.startswith("Scores (") and "interpret in clinical context" in note, note)
            await pg.click('[data-act="case-copy"]'); await pg.wait_for_timeout(150)
            check("Copy note puts the note on the clipboard", (await pg.evaluate("navigator.clipboard.readText()")) == note)
            stored = await pg.evaluate("JSON.stringify(localStorage)")
            check("case notes are never written to device storage", "E2" not in stored and "Scores (" not in stored)
            await pg.click('[data-act="case-clear"]'); await pg.wait_for_timeout(100)
            check("Clear empties the case notes (with Undo)", await pg.locator("#case-text").count() == 0 and "Undo" in await pg.locator(".toast").inner_text())
            await pg.click(".toast-action"); await pg.wait_for_timeout(100)
            check("Undo restores them", await pg.locator("#case-text").count() == 1)
            await pg.reload(); await pg.wait_for_selector(".bottomnav")
            check("closing the app clears case notes", await pg.locator("#case-text").count() == 0 and await pg.locator(".empty-state").count() == 1)
            # ---- dark theme ----
            await pg.goto(U + "#/settings"); await pg.wait_for_selector(".segmented")
            await pg.click('[data-act="set-pref"][data-key="theme"][data-value="dark"]'); await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            cols = await pg.evaluate("[getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('.hero')).backgroundColor, getComputedStyle(document.querySelector('.home-tile')).backgroundColor]")
            check("dark theme: navy page, navy header, raised tiles", cols[0] == "rgb(10, 22, 38)" and cols[1] == "rgb(14, 37, 66)" and cols[2] == "rgb(16, 33, 58)", str(cols))
            await pg.screenshot(path=f"{SHOTS}/v17_home_dark.png")
            await pg.click('[data-act="set-pref"][data-key="theme"][data-value="light"]') if await pg.locator('[data-act="set-pref"]').count() else None
            await pg.goto(U + "#/settings"); await pg.click('[data-act="set-pref"][data-key="theme"][data-value="light"]')
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            cols = await pg.evaluate("[getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('.hero')).backgroundColor]")
            check("light theme: pale page, navy header", cols == ["rgb(243, 246, 250)", "rgb(18, 60, 105)"], str(cols))
            # ---- reduced motion: no zoom ----
            rm = await b.new_context(viewport={"width": 392, "height": 860}, reduced_motion="reduce"); q = await rm.new_page()
            await q.goto(U + "#/home"); await q.wait_for_selector(".home-tiles")
            await q.click('.home-tile[data-tile="guide"]'); await q.wait_for_timeout(80)
            check("reduced motion: tiles open at once without the zoom", await q.evaluate("location.hash") == "#/guide" and await q.locator(".zoom-veil").count() == 0)
            await rm.close()
            check("no JavaScript errors", not errs, str(errs[:3]))
            await b.close()
    finally:
        srv.kill()
    f = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(f)}/{len(results)} passed"); sys.exit(1 if f else 0)

asyncio.run(main())
