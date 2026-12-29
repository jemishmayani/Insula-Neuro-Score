"""Insula Neuro Score — Phase 1 shell tests (Playwright, Chromium).
Run: python3 tests/shell.test.py   (serves app/assets on localhost)"""
import asyncio, os, re, subprocess, sys, time, glob, json
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets")
SHOTS = os.path.join(os.path.dirname(__file__), "shots"); os.makedirs(SHOTS, exist_ok=True)
PORT = 8766; U = f"http://localhost:{PORT}/index.html"
results = []
def check(name, cond, info=""):
    results.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name + (f"  [{info}]" if info and not cond else ""))

# ---------- static checks ----------
def static_checks():
    hexre = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(")
    offenders = []
    for f in glob.glob(ROOT + "/js/*.js") + [ROOT + "/css/components.css", ROOT + "/index.html"]:
        for i, line in enumerate(open(f), 1):
            if hexre.search(line): offenders.append(f"{os.path.basename(f)}:{i}")
    check("no colour values outside tokens.css", not offenders, ", ".join(offenders))
    js = open(ROOT + "/js/app.js").read() + open(ROOT + "/js/ui.js").read()
    check("no network APIs besides the local JSON loader and the update check", js.count("fetch(") == 2 and js.count("fetch(url,") == 1 and "XMLHttpRequest" not in js and "WebSocket" not in js)
    check("the update check only reads the app's own GitHub release", 'REPO = "jemishmayani/Insula-Neuro-Score"' in js and js.count('"https://api.github.com/repos/" + REPO + "/releases/latest"') == 1)
    comps = ["AppBar","BottomNavigation","SearchBar","ScoreCard","CategoryCard","ResultCard","StatusBadge","SectionCard","PrimaryButton","SecondaryButton","Toggle","EmptyState","InfoBanner","WarningBanner","ErrorState","LoadingState"]
    ui = open(ROOT + "/js/ui.js").read()
    missing = [c for c in comps if ("function " + c + "(") not in ui]
    check("all 16 design-system components exist", not missing, ", ".join(missing))
    cat = json.load(open(ROOT + "/content/catalog.json"))
    check("catalogue entries carry no scoring rules", all("inputs" not in s and "inputDefinitions" not in s for s in cat["scores"]))
    impl = {s["id"] for s in cat["scores"] if s["status"] == "implemented"}
    check("implemented scores have content files", impl == {os.path.basename(f)[:-5] for f in glob.glob(ROOT + "/content/scores/*.json")}, str(impl))
    ui_src = {f: open(ROOT + "/js/" + f).read() for f in ["app.js", "ui.js", "calculator.js"]}
    leaks = [f for f, src in ui_src.items() if re.search(r"['\"](gcs|nihss|mrs|sins)['\"]", src, re.I)]
    check("UI layer references no specific score", not leaks, ", ".join(leaks))
    check("UI layer never evaluates scoring expressions", all("evaluate(" not in src and "scoringRules" not in src and "interpretationRules" not in src for src in ui_src.values()))

async def no_overflow(pg):
    return await pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")

async def main():
    static_checks()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()

            async def newpage(w, h, scheme="light", storage=None):
                ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2, color_scheme=scheme)
                pg = await ctx.new_page(); pg.errs = []; pg.reqs = []
                pg.on("pageerror", lambda e: pg.errs.append(str(e)))
                pg.on("console", lambda m: m.type == "error" and pg.errs.append(m.text))
                pg.on("request", lambda r: pg.reqs.append(r.url))
                if storage is not None:
                    await pg.goto(U); await pg.evaluate("s => { localStorage.clear(); for (const k in s) localStorage.setItem(k, s[k]); }", storage)
                await pg.goto(U); await pg.wait_for_selector(".bottomnav")
                return pg
            back = lambda pg: pg.evaluate("window.handleBack()")
            hashof = lambda pg: pg.evaluate("location.hash")

            # ============ Phone (large) ============
            pg = await newpage(412, 915, storage={})
            check("startup default = Home", await hashof(pg) == "#/home")
            await pg.screenshot(path=f"{SHOTS}/01_home_light.png")
            check("Home: urgent protocols, today's read, tools, then priority groups (an empty section stays hidden; favourites and recents have their own tiles)",
                  await pg.evaluate("[...document.querySelectorAll('#page-body > .section[id^=home-]')].map(e=>e.id)") == ["home-urgent", "home-read", "home-tools", "home-priorityGroups"] and await pg.locator(".home-tile").count() == 6)
            await pg.goto(U + "#/favorites"); await pg.wait_for_selector("#home-favorites")
            check("Favourites screen: favourite scores and guides", await pg.locator("#home-favoriteGuides").count() == 1)
            check("empty favourites shows EmptyState", await pg.locator("#home-favorites .empty-state").count() == 1)
            await pg.goto(U + "#/recents"); await pg.wait_for_selector("#home-recentCalc")
            check("Recents screen: calculators, guides and consents", await pg.locator("#home-recentGuide").count() == 1 and await pg.locator("#home-recentConsent").count() == 1)
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            check("settings in top-right app bar", await pg.locator(".appbar a[aria-label=Settings]").count() == 1)
            check("bottom nav has Home|Scores|Protocols|Drugs|Consent", [t.strip() for t in await pg.locator(".bottomnav a").all_inner_texts()] == ["Home", "Scores", "Protocols", "Drugs", "Consent"])

            # search
            await pg.fill("#search", "spastic"); await pg.wait_for_timeout(50)
            check("search by topic (spasticity→MAS)", await pg.locator("#search-results >> text=MAS").count() >= 1)
            await pg.fill("#search", "wfns"); check("search exact abbreviation first", (await pg.locator("#search-results .score-card .title").first.inner_text()).startswith("WFNS"))
            await pg.fill("#search", "qqqq"); check("search no-results EmptyState", await pg.locator("#search-results .empty-state").count() == 1)
            await pg.click("[data-act=clear-search]"); check("clear search restores page", await pg.locator("#page-body").is_visible())

            # ---- navigation & back stack ----
            await pg.click(".bottomnav >> text=Scores"); await pg.wait_for_selector(".category-grid")
            check("Calculate shows category cards", await pg.locator(".category-card").count() == 15)   # v0.29: 3 quick groups + 12 groups (Neuro anaesthesia added)
            await pg.screenshot(path=f"{SHOTS}/02_calculate.png")
            await pg.click(".category-card:has-text('Subarachnoid')"); await pg.wait_for_selector(".score-card")
            check("category → score list", await hashof(pg) == "#/calculate/c/sah" and await pg.locator(".score-card").count() == 7)   # v0.29: Ottawa SAH Rule, VASOGRADE, PHASES added
            await pg.click(".score-card a:has-text('WFNS')"); await pg.wait_for_selector(".ptabs")
            check("score detail (calculate tab)", await hashof(pg) == "#/calculate/s/wfns")
            await pg.wait_for_selector(".field")
            check("WFNS detail is now a live calculator (Phase 6)", await pg.locator(".field").count() == 2 and await pg.locator(".result-card.tone-incomplete").count() == 1)
            await pg.screenshot(path=f"{SHOTS}/03_detail_calc.png")
            await pg.click('.ptabs a:has-text("Guide")'); await pg.wait_for_selector("#g-sources", state="attached")
            check("Calculate→Guide toggle", await hashof(pg) == "#/guide/s/wfns" and await pg.locator(".guide-body details.acc").count() == 14)
            check("guide has the Calculate tab on top and 'Calculate this score' at the bottom", await pg.locator('.ptabs a:has-text("Calculate")').count() == 1 and await pg.locator("[data-block=guide-nav-bottom] >> text=Calculate this score").count() == 1)
            await pg.screenshot(path=f"{SHOTS}/04_detail_guide.png")
            await pg.click("a.btn-primary >> nth=0"); await pg.wait_for_selector(".result-card")
            check("Guide→Calculate navigation", await hashof(pg) == "#/calculate/s/wfns")
            r = await back(pg); await pg.wait_for_timeout(150)
            check("back from detail → category (toggle did not add history)", r is True and await hashof(pg) == "#/calculate/c/sah", await hashof(pg))
            r = await back(pg); await pg.wait_for_timeout(150)
            check("back → Calculate root", await hashof(pg) == "#/calculate")
            r = await back(pg); await pg.wait_for_timeout(150)
            check("back from tab root → startup tab (Home)", r is True and await hashof(pg) == "#/home")
            r = await back(pg)
            check("back at startup root exits app (returns false)", r is False)
            # deep link back: open detail directly, back goes to parent
            await pg.goto(U + "#/guide/s/gcs"); await pg.wait_for_selector("#g-sources", state="attached")
            await back(pg); await pg.wait_for_timeout(150)
            check("deep-linked detail back → its category", await hashof(pg) == "#/guide/c/consciousness")
            # app bar back button
            await pg.click(".appbar [data-act=back]"); await pg.wait_for_timeout(150)
            check("app bar back button", await hashof(pg) == "#/guide")
            # unknown route
            await pg.goto(U + "#/calculate/s/doesnotexist"); await pg.wait_for_selector(".error-state")
            check("unknown score → ErrorState", await pg.locator(".error-state").count() == 1)

            # ---- favourites ----
            await pg.goto(U + "#/calculate/c/stroke"); await pg.wait_for_selector(".score-card")
            star = pg.locator(".score-card:has-text('NIHSS') [data-act=toggle-favorite]")
            await star.click()
            check("favourite toggles aria-pressed", await star.get_attribute("aria-pressed") == "true")
            await pg.reload(); await pg.wait_for_selector(".score-card")
            check("favourite persists after reload", await pg.locator(".score-card:has-text('NIHSS') [data-act=toggle-favorite]").get_attribute("aria-pressed") == "true")
            await pg.goto(U + "#/calculate/s/nihss"); await pg.wait_for_selector(".appbar")
            check("detail star reflects favourite", await pg.locator(".appbar [data-act=toggle-favorite]").get_attribute("aria-pressed") == "true")
            await pg.click("[data-act=toggle-priority]")
            await pg.goto(U + "#/favorites"); await pg.wait_for_selector("#home-favorites")
            check("favourite shown in Favourites", await pg.locator("#home-favorites >> text=NIHSS").count() == 1)
            await pg.goto(U + "#/recents"); await pg.wait_for_selector("#home-recentCalc")
            check("opening a calculator without calculating does not record use", await pg.locator("#home-recentCalc >> text=NIHSS").count() == 0)
            check("recent guides recorded", await pg.locator("#home-recentGuide >> text=GCS").count() == 1)
            await pg.goto(U + "#/home"); await pg.wait_for_selector("#home-priorityScores")
            check("promote from detail adds NIHSS to priority", await pg.locator("#home-priorityScores >> text=NIHSS").count() == 1)

            # ---- settings: reordering ----
            await pg.evaluate("(() => { const s = JSON.parse(localStorage.getItem('ins.store.v3')); s.priorityScores = ['gcs','nihss','ich','wfns']; localStorage.setItem('ins.store.v3', JSON.stringify(s)); })()")
            await pg.goto(U + "#/settings/home"); await pg.reload(); await pg.wait_for_selector("#s-priority")
            await pg.screenshot(path=f"{SHOTS}/05_settings.png", full_page=True)
            before = await pg.evaluate("JSON.parse(localStorage.getItem('ins.store.v3')).priorityScores")
            await pg.click("#s-priority [data-act=move][data-index='0'][data-delta='1']")
            after = await pg.evaluate("JSON.parse(localStorage.getItem('ins.store.v3')).priorityScores")
            check("reorder priority scores", after == [before[1], before[0]] + before[2:], f"{before}→{after}")
            focused = await pg.evaluate("document.activeElement && document.activeElement.getAttribute('aria-label')")
            check("focus follows moved item", focused is not None and "Move" in focused, str(focused))
            await pg.reload(); await pg.wait_for_selector("#s-priority")
            check("reorder persists after reload", await pg.evaluate("JSON.parse(localStorage.getItem('ins.store.v3')).priorityScores") == after)
            await pg.goto(U + "#/home"); await pg.wait_for_selector("#home-priorityScores")
            firsts = await pg.locator("#home-priorityScores .score-card .title").all_inner_texts()
            check("Home reflects priority order", firsts[0].startswith(score_abbr := {"gcs":"GCS","ich":"ICH Score","wfns":"WFNS","nihss":"NIHSS"}[after[0]]), f"{firsts}")
            # home section reorder + visibility
            await pg.goto(U + "#/settings/home"); await pg.wait_for_selector("#s-home")
            await pg.click("#s-home [data-act=move][data-index='0'][data-delta='1']")
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".section")
            ids = await pg.evaluate("[...document.querySelectorAll('#page-body > .section[id^=home-priority]')].map(e=>e.id)")
            ok_order = ids == ["home-priorityScores", "home-priorityGroups"]
            await pg.goto(U + "#/settings/home"); await pg.wait_for_selector("#s-home"); await pg.click("#s-home input[data-id=priorityGroups]")
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            ids = await pg.evaluate("[...document.querySelectorAll('#page-body > .section[id^=home-priority]')].map(e=>e.id)")
            check("Home section order + visibility applied", ok_order and ids == ["home-priorityScores"], str(ids))
            await pg.goto(U + "#/settings/home"); await pg.wait_for_selector("#s-home"); await pg.click("#s-home input[data-id=priorityGroups]")
            # group order & hide
            await pg.goto(U + "#/settings/groups"); await pg.wait_for_selector("#s-groups")
            await pg.click("#s-groups [data-act=move][data-index='1'][data-delta='-1']")
            await pg.click("#s-groups input[data-id=oncology]")
            await pg.goto(U + "#/calculate"); await pg.wait_for_selector(".category-card")
            names = await pg.locator(".category-card .name").all_inner_texts()
            check("group order applied", names[0] == "Neurotrauma", str(names[:3]))
            check("hidden group removed from Calculate", "Neuro-oncology" not in names and await pg.locator("text=1 hidden group").count() == 1)
            await pg.goto(U + "#/guide"); await pg.wait_for_selector(".category-card")
            check("hidden group removed from Guide", "Neuro-oncology" not in await pg.locator(".category-card .name").all_inner_texts())
            # pickers
            await pg.goto(U + "#/settings/pick/priorityGroups"); await pg.wait_for_selector("input[data-act=pick]")
            await pg.click("#p-spine"); await pg.goto(U + "#/home"); await pg.wait_for_selector("#home-priorityGroups")
            check("priority group picker adds chip", await pg.locator("#home-priorityGroups >> text=Spine and spinal cord").count() == 1)
            await pg.goto(U + "#/settings/favourites"); await pg.wait_for_selector("#s-favorites")
            await pg.click("#s-favorites [data-act=remove]")
            check("remove favourite in Settings", await pg.evaluate("JSON.parse(localStorage.getItem('ins.store.v3')).favorites.length") == 0)

            # ---- themes ----
            await pg.goto(U + "#/settings/appearance"); await pg.wait_for_selector(".segmented")
            bg = lambda: pg.evaluate("getComputedStyle(document.body).backgroundColor")
            light_bg = await bg()
            await pg.click("[data-act=set-pref][data-key=theme][data-value=dark]")
            check("dark mode applied", await pg.evaluate("document.documentElement.dataset.theme") == "dark" and await bg() != light_bg)
            await pg.reload(); await pg.wait_for_selector(".segmented")
            check("dark mode persists", await pg.evaluate("document.documentElement.dataset.theme") == "dark")
            await pg.screenshot(path=f"{SHOTS}/06_settings_dark.png")
            for path, name in [("#/home", "07_home_dark"), ("#/calculate/s/gcs", "08_detail_dark"), ("#/guide/s/gcs", "09_guide_dark")]:
                await pg.goto(U + path); await pg.wait_for_selector(".bottomnav"); await pg.screenshot(path=f"{SHOTS}/{name}.png")
            await pg.goto(U + "#/settings/appearance"); await pg.wait_for_selector(".segmented")
            await pg.click("[data-act=set-pref][data-key=theme][data-value=light]")
            check("light mode applied", await pg.evaluate("document.documentElement.dataset.theme") == "light" and await bg() == light_bg)
            await pg.click("#hc"); check("high contrast applied", await pg.evaluate("document.documentElement.dataset.contrast") == "high")
            await pg.click("#hc")
            # ---- v0.27: About and the update check (the Android bridge is stubbed; nothing goes online in tests) ----
            await pg.goto(U + "#/settings/about"); await pg.wait_for_selector("#s-updates")
            ver = re.search(r'versionName="([^"]+)"', open(os.path.join(ROOT, "..", "AndroidManifest.xml")).read()).group(1)
            about_txt = await pg.locator("#s-about").inner_text()
            check("About shows the app name, maker and version", all(k in about_txt for k in ["Insula Neuro Score", "Insula Neurosciences", "Version " + ver]))
            check("About page has updates, contents, privacy and more sections", all([await pg.locator(f"#{x}").count() == 1 for x in ["s-updates", "s-contents", "s-privacy", "s-more"]]))
            await pg.wait_for_function("document.querySelector('#s-contents') && document.querySelector('#s-contents').innerText.includes('Drug monographs')")
            cont = await pg.locator("#s-contents").inner_text()
            check("What is inside counts scores, consent procedures and drugs from the data", "Scores and grades" in cont and "Consent guide" in cont and "procedures in" in cont and re.search(r"\d+ drugs in \d+ groups", cont) is not None, cont)
            check("privacy text says the app goes online only for the update check", "only when you tap Check for updates" in await pg.locator("#s-privacy").inner_text())
            stub = """window.__opened = []; window.Android = { appVersion: () => '%s', openUrl: (u) => window.__opened.push(u),
              checkUpdate: (u) => { window.__asked = u; setTimeout(() => window.__insUpdate(window.__reply[0], window.__reply[1]), 30); } }; 0""" % ver
            await pg.evaluate(stub)
            await pg.evaluate("""window.__reply = [JSON.stringify({ tag_name: 'v99.0.0', published_at: '2027-01-05T10:00:00Z', html_url: 'https://github.com/jemishmayani/Insula-Neuro-Score/releases/tag/v99.0.0',
              assets: [{ name: 'InsulaNeuroScore-v99.0.0.apk', browser_download_url: 'https://github.com/jemishmayani/Insula-Neuro-Score/releases/download/v99.0.0/InsulaNeuroScore-v99.0.0.apk' }] }), 200]; 0""")
            await pg.click('[data-act="check-update"]'); await pg.wait_for_selector('#s-updates .update-msg.is-new')
            upd = await pg.locator("#s-updates").inner_text()
            check("update check asks only for the latest-release address", await pg.evaluate("window.__asked") == "https://api.github.com/repos/jemishmayani/Insula-Neuro-Score/releases/latest")
            check("a newer release shows its version, date and a download button", "Version 99.0.0 is available" in upd and "5 Jan 2027" in upd and await pg.locator('[data-act="open-update"]').count() == 2, upd)
            await pg.click('[data-act="open-update"] >> nth=0')
            check("Download opens the release APK", (await pg.evaluate("window.__opened[0] || ''")).endswith(".apk"))
            await pg.reload(); await pg.wait_for_selector("#s-updates"); await pg.evaluate(stub)   # a fresh start clears the result shown
            await pg.evaluate("window.__reply = [JSON.stringify({ tag_name: 'v%s', html_url: 'https://github.com/x' }), 200]; 0" % ver)
            await pg.click('[data-act="check-update"]'); await pg.wait_for_selector('#s-updates .update-msg.is-ok')
            check("same version: says it is the latest", "You have the latest version" in await pg.locator("#s-updates").inner_text())
            await pg.evaluate("window.__reply = ['', 0]; 0")
            await pg.click('[data-act="check-update"]'); await pg.wait_for_selector('#s-updates .update-msg.is-error')
            check("no connection: a plain message and the button stays", "internet connection" in await pg.locator("#s-updates").inner_text() and await pg.locator('[data-act="check-update"]').count() == 1)
            await pg.evaluate("delete window.Android; 0")
            # ---- startup preference ----
            await pg.goto(U + "#/settings/home"); await pg.wait_for_selector(".segmented")
            await pg.click("[data-act=set-pref][data-key=startup][data-value=protocols]")
            await pg.goto(U); await pg.wait_for_timeout(400)
            check("startup preference = Protocols", await hashof(pg) == "#/drugs/protocols")
            check("back from startup root exits", await back(pg) is False)
            await pg.click(".bottomnav >> text=Home"); await pg.wait_for_timeout(100)
            await back(pg); await pg.wait_for_timeout(150)
            check("back from Home → startup tab (Protocols)", await hashof(pg) == "#/drugs/protocols")
            check("no network beyond app files", all(u.startswith(f"http://localhost:{PORT}/") for u in pg.reqs), [u for u in pg.reqs if "localhost" not in u][:3])
            check("no JS errors (phone)", not pg.errs, pg.errs[:3])

            # ---- system theme ----
            dp = await newpage(412, 915, scheme="dark", storage={})
            check("System theme follows device dark mode", await dp.evaluate("document.documentElement.dataset.theme") == "dark")
            await dp.emulate_media(color_scheme="light"); await dp.wait_for_timeout(100)
            check("System theme reacts to device change", await dp.evaluate("document.documentElement.dataset.theme") == "light")

            # ---- migration from v0.1.0 ----
            legacy = json.dumps({"theme": "dark", "startup": "calc", "pinned": ["mrs", "sofa"], "favGuides": ["gcs"], "homeGroups": ["sah"], "hiddenGroups": ["spine"]})
            mp = await newpage(412, 915, storage={"ins.prefs": legacy})
            st = await mp.evaluate("JSON.parse(localStorage.getItem('ins.store.v3'))")
            check("migrates v0.1.0 preferences", st["priorityScores"] == ["mrs", "sofa"] and st["favoriteGuides"] == ["gcs"] and st["favorites"] == [] and st["startup"] == "calculate" and st["theme"] == "dark" and st["hiddenGroups"] == ["spine"], str(st))
            check("legacy key removed after migration", await mp.evaluate("localStorage.getItem('ins.prefs')") is None)
            # corrupt storage resilience
            cp = await newpage(412, 915, storage={"ins.store.v3": "{not json"})
            check("corrupt storage falls back to defaults", await hashof(cp) == "#/home" and not cp.errs, cp.errs[:2])

            # ---- loading / error states ----
            ctx = await b.new_context(viewport={"width": 412, "height": 915}); ep = await ctx.new_page()
            await ep.route("**/content/catalog.json", lambda route: route.abort())
            await ep.goto(U); await ep.wait_for_selector(".error-state")
            check("catalogue failure → ErrorState with retry", await ep.locator("[data-act=retry]").count() == 1)
            await ep.screenshot(path=f"{SHOTS}/10_error.png")
            await ep.unroute("**/content/catalog.json"); await ep.click("[data-act=retry]"); await ep.wait_for_selector(".bottomnav")
            check("retry recovers", await ep.locator(".bottomnav").count() == 1)
            slow = await b.new_context(viewport={"width": 412, "height": 915}); sp = await slow.new_page()
            async def delay(route): await asyncio.sleep(1.2); await route.continue_()
            await sp.route("**/content/catalog.json", delay); await sp.goto(U); await sp.wait_for_timeout(300)
            check("LoadingState shown while loading", await sp.locator(".loading-state").count() == 1)
            await sp.screenshot(path=f"{SHOTS}/11_loading.png")

            # ---- responsive sweep ----
            screens = ["#/home", "#/calculate", "#/calculate/c/consciousness", "#/calculate/s/gcs", "#/calculate/s/nihss", "#/calculate/s/sins", "#/guide/s/gcs", "#/guide/s/nihss", "#/calculate/s/wfns", "#/settings", "#/settings/pick/favorites", "#/settings/gallery"]
            sizes = [("small phone 320x568", 320, 568), ("large phone 430x932", 430, 932), ("phone landscape 844x390", 844, 390),
                     ("tablet portrait 820x1180", 820, 1180), ("tablet landscape 1366x1024", 1366, 1024)]
            for label, w, h in sizes:
                rp = await newpage(w, h, storage={})
                over = []
                for sc in screens:
                    await rp.goto(U + sc); await rp.wait_for_selector(".bottomnav"); await rp.wait_for_timeout(150)
                    if not await no_overflow(rp): over.append(sc)
                check(f"{label}: no horizontal overflow", not over, ", ".join(over))
                rail = await rp.evaluate("getComputedStyle(document.querySelector('.bottomnav')).flexDirection") == "column"
                expect_rail = w >= 840 or (w > h and h <= 560 and w >= 560)
                check(f"{label}: {'navigation rail' if expect_rail else 'bottom navigation'}", rail == expect_rail)
                # touch targets on detail + settings
                small = []
                for sc in ["#/calculate/s/gcs", "#/calculate/s/nihss", "#/settings"]:
                    await rp.goto(U + sc); await rp.wait_for_selector(".bottomnav"); await rp.wait_for_timeout(150)
                    small += await rp.evaluate("""[...document.querySelectorAll('button, a.btn, .icon-button, .bottomnav a, .segmented > *, .score-card a.open, .category-card, .chip')]
                      .filter(e => e.offsetParent).map(e => [e.getBoundingClientRect(), e]).filter(([r]) => r.height < 40 || r.width < 40).map(([r, e]) => (e.getAttribute('aria-label')||e.textContent.trim()).slice(0,30) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height))""")
                check(f"{label}: touch targets ≥ 40px", not small, "; ".join(small[:4]))
                unnamed = await rp.evaluate("""[...document.querySelectorAll('button, a, input')].filter(e => e.offsetParent || e.type==='checkbox')
                   .filter(e => !(e.getAttribute('aria-label') || e.textContent.trim() || (e.id && document.querySelector('label[for="'+e.id+'"]')))).length""")
                check(f"{label}: all controls have accessible names", unnamed == 0, str(unnamed))
                if label.startswith("small"):
                    await rp.goto(U + "#/home"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/12_small_home.png")
                    await rp.goto(U + "#/calculate/s/gcs"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/13_small_detail.png")
                if label.startswith("phone landscape"):
                    await rp.goto(U + "#/calculate"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/14_phone_landscape.png")
                if label.startswith("tablet landscape"):
                    await rp.goto(U + "#/calculate/s/gcs"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/15_tablet_detail.png")
                    await rp.goto(U + "#/calculate"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/16_tablet_calculate.png")
                    await rp.goto(U + "#/settings/gallery"); await rp.wait_for_selector(".bottomnav"); await rp.screenshot(path=f"{SHOTS}/17_gallery.png", full_page=True)
                check(f"{label}: no JS errors", not rp.errs, rp.errs[:2])

            # ---- rotation ----
            rot = await newpage(412, 915, storage={})
            await rot.goto(U + "#/calculate/c/stroke"); await rot.wait_for_selector(".score-card")
            await rot.click(".score-card:has-text('ASPECTS') [data-act=toggle-favorite] >> nth=0")
            await rot.set_viewport_size({"width": 915, "height": 412}); await rot.wait_for_timeout(200)
            check("rotation keeps route and state", await hashof(rot) == "#/calculate/c/stroke" and await rot.locator("[data-act=toggle-favorite][aria-pressed=true]").count() == 1)
            check("rotation switches to navigation rail", await rot.evaluate("getComputedStyle(document.querySelector('.bottomnav')).flexDirection") == "column")
            check("rotation: no overflow", await no_overflow(rot))
            await rot.set_viewport_size({"width": 412, "height": 915}); await rot.wait_for_timeout(200)
            check("rotate back restores bottom navigation", await rot.evaluate("getComputedStyle(document.querySelector('.bottomnav')).flexDirection") == "row")
            await b.close()
    finally:
        srv.terminate()
    failed = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(failed)} passed, {len(failed)} failed" + (": " + "; ".join(failed) if failed else ""))
    sys.exit(1 if failed else 0)

asyncio.run(main())
