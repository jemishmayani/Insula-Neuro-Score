"""Settings backup (v0.32): Settings → History and data exports every setting to a JSON file and imports it back,
replacing the settings after a confirmation. Covers the browser path (download); on Android the same buttons use the
system Save to picker through Android.saveFile. Run: python3 tests/backup.test.py"""
import asyncio, json, os, subprocess, sys, tempfile, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); PORT = 8797; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    tmp = tempfile.mkdtemp()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 380, "height": 820}, accept_downloads=True)
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            await pg.evaluate("""() => Store.update(s => { s.theme = 'dark'; s.savedHospitals = ['City Hospital']; s.defaultHospital = 'City Hospital'; s.savedDoctors = ['Mehta']; s.favorites = ['gcs']; return s; })""")
            await pg.goto(U + "#/settings/data"); await pg.wait_for_selector("#s-backup")
            check("History and data has the backup section with Export and Import", await pg.locator('#s-backup [data-act="export-settings"]').count() == 1 and await pg.locator('#s-backup [data-act="import-settings"]').count() == 1)
            async with pg.expect_download() as dl:
                await pg.click('[data-act="export-settings"]')
            d = await dl.value; path = os.path.join(tmp, d.suggested_filename); await d.save_as(path)
            data = json.load(open(path, encoding="utf-8"))
            check("export downloads a named JSON backup", d.suggested_filename.startswith("insula-neuro-score-settings-") and d.suggested_filename.endswith(".json"), d.suggested_filename)
            check("the backup holds the settings and names", data.get("app") == "Insula Neuro Score" and data["settings"]["defaultHospital"] == "City Hospital" and data["settings"]["savedDoctors"] == ["Mehta"])
            # a fresh phone: reset, then import the file
            await pg.evaluate("() => Store.reset()"); await pg.goto(U + "#/settings/data"); await pg.wait_for_selector("#s-backup")
            pg.once("dialog", lambda dlg: asyncio.ensure_future(dlg.accept()))
            await pg.set_input_files("#import-file", path); await pg.wait_for_timeout(400)
            st = await pg.evaluate("() => Store.get()")
            check("import brings back theme, hospital, doctor and favourites", st["theme"] == "dark" and st["defaultHospital"] == "City Hospital" and st["savedDoctors"] == ["Mehta"] and st["favorites"] == ["gcs"], json.dumps({k: st[k] for k in ("theme", "defaultHospital", "savedDoctors", "favorites")}))
            # cancelling the confirmation changes nothing
            await pg.evaluate("() => Store.reset()"); await pg.goto(U + "#/settings/data"); await pg.wait_for_selector("#s-backup")
            pg.once("dialog", lambda dlg: asyncio.ensure_future(dlg.dismiss()))
            await pg.set_input_files("#import-file", path); await pg.wait_for_timeout(400)
            check("cancelling the confirmation keeps the current settings", await pg.evaluate("() => Store.get().theme") == "system")
            # a file that is not a backup
            bad = os.path.join(tmp, "notes.json"); open(bad, "w").write('{"hello": 1}')
            pg.once("dialog", lambda dlg: asyncio.ensure_future(dlg.accept()))
            await pg.set_input_files("#import-file", bad); await pg.wait_for_timeout(400)
            check("a file that is not a backup is refused with a message", "not an Insula Neuro Score settings backup" in await pg.inner_text("body") and await pg.evaluate("() => Store.get().theme") == "system")
            check("no script errors", not errs, str(errs[:3]))
            await b.close()
    finally:
        srv.terminate()
    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)}/{len(results)} passed"); sys.exit(1 if bad else 0)

asyncio.run(main())
