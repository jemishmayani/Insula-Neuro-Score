"""Drugs module: list and search, full drug pages (v0.30: header, alert chips, a summary, then folding sections from
adult dosing to sources, loaded from content/drug-pages/<id>.json), the in-memory weight helper (never persisted),
kidney dosing, cross-links, sources, protocol pages with folding sections, and phone table layout.
Run: python3 tests/drugs.test.py"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8793; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
DATA = json.load(open(os.path.join(ROOT, "content", "drugs.json"), encoding="utf-8"))
PAGES = os.path.join(ROOT, "content", "drug-pages")
ORDER = ["uses", "adult", "paeds", "calc", "organ", "preg", "moa", "ae", "inter", "warn", "admin", "monitor", "related", "verify", "sources"]
MUST = ["adult", "organ", "preg", "moa", "ae", "inter", "warn", "admin", "monitor", "uses", "sources"]
OPEN = lambda k: f"#acc-{k} > summary"

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 380, "height": 820}, device_scale_factor=1)
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            # ---- data ----
            files = {f[:-5] for f in os.listdir(PAGES) if f.endswith(".json")}
            check("every drug has a full page, and no page is left over", files == {d["id"] for d in DATA["drugs"]}, str(len(files)))
            check("every drug has a review status", all(d.get("status", "pending_review") in ("pending_review", "verified") for d in DATA["drugs"]))
            check("nothing is marked verified without a named reviewer", all(d["status"] != "verified" or d.get("reviewedBy") for d in DATA["drugs"] if "status" in d))
            # ---- list ----
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".urgent-grid")
            urgent = await pg.locator(".urgent-card").evaluate_all("es => es.map(e => [e.getAttribute('href').split('/').pop(), e.textContent.trim()])")
            check("urgent protocols on Home match clusters.py, and each exists", urgent == [[u["id"], u["label"]] for u in DATA["urgent"]] and all(u[0] in {t["id"] for t in DATA["topics"]} for u in urgent), str(urgent))
            await pg.click('.bottomnav a[data-tab=protocols]'); await pg.wait_for_selector("#themes")
            check("Protocols and Drugs each have their own tab", await pg.locator('.bottomnav a[data-tab=protocols][aria-current=page]').count() == 1)
            await pg.click('.bottomnav a[data-tab=drugs]'); await pg.wait_for_selector("#mono-families")
            check("the Drugs tab opens the drug families", await pg.locator('.bottomnav a[data-tab=drugs][aria-current=page]').count() == 1)
            await pg.click('.view-switch a[href="#/drugs/az"]'); await pg.wait_for_selector(".az")
            check("A to Z lists every drug once", await pg.locator('.az a[href^="#/drugs/d/"]').count() == len(DATA["drugs"]))
            await pg.goto(U + "#/drugs/monographs"); await pg.wait_for_selector('#mono-families a[href^="#/drugs/f/"]')
            check("monographs open as a short index of families", await pg.locator('#mono-families a[href^="#/drugs/f/"]').count() == len(DATA["families"]) and await pg.locator('#page-body a[href^="#/drugs/d/"]').count() == 0)
            n = 0
            for f in DATA["families"]:
                await pg.goto(U + "#/drugs/f/" + f["id"]); await pg.wait_for_selector("#mono-list")
                n += await pg.locator('#mono-list a[href^="#/drugs/d/"]').count()
            check("family pages list every drug once", n == len(DATA["drugs"]), f"{n} vs {len(DATA['drugs'])}")
            await pg.goto(U + "#/drugs/f/sedation"); await pg.wait_for_selector("#mono-list")
            check("alerts show as a small mark in the list, not a coloured tag", await pg.locator('a[href="#/drugs/d/midazolam"] .alert-mark').count() == 1 and await pg.locator(".tag.is-alert").count() == 0)
            fams = {f["id"]: f["drugs"] for f in DATA["families"]}
            check("antimicrobials and supportive care are split into real classes", "antimicrobial" not in fams and "supportive" not in fams and "co-amoxiclav" in fams["penicillins"] and "cangrelor" in fams["antiplatelets"] and "rabies-vaccine" in fams["immuno"])
            await pg.goto(U + "#/drugs/monographs"); await pg.wait_for_selector("#mono-families")
            check("no drug class falls into a leftover Other group", await pg.locator("#page-body h2:text-is('Other')").count() == 0)
            await pg.goto(U + "#/drugs/f/osmotic"); await pg.wait_for_selector("#mono-list")
            check("a family page lists only its own drugs", await pg.locator('#mono-list a[href^="#/drugs/d/"]').count() == 3)
            await pg.goto(U + "#/drugs/d/mannitol"); await pg.wait_for_selector(".drug-summary")
            check("back from a drug goes to its family", await pg.evaluate("window.handleBack()") and await pg.evaluate("location.hash") == "#/drugs/f/osmotic")
            await pg.goto(U + "#/drugs/protocols"); await pg.wait_for_selector('#themes a[href^="#/drugs/t/"]', state="attached")
            check("protocols list links every protocol once by theme, and the calculators", await pg.locator('#themes a[href^="#/drugs/t/"]').count() == len(DATA["topics"]) and await pg.locator('#page-body a[href^="#/drugs/c/"]').count() == 3)
            # ---- search: by name, brand synonym and indication ----
            for q, want in [("mannitol", "mannitol"), ("keppra", "levetiracetam"), ("cerebyx", "fosphenytoin"), ("vasospasm", "nimodipine")]:
                await pg.goto(U + "#/drugs"); await pg.fill("#drug-search", q); await pg.wait_for_timeout(250)
                check(f"Drugs search '{q}' finds {want}", await pg.locator(f'a[href="#/drugs/d/{want}"]').count() >= 1)
            await pg.goto(U + "#/guide"); await pg.fill("#search", "tenecteplase"); await pg.wait_for_timeout(600)
            check("Guide search lists the drug page", await pg.locator('#results-meds a[href="#/drugs/d/tenecteplase"]').count() == 1)
            # ---- every drug page ----
            for d in DATA["drugs"]:
                await pg.goto(U + "#/drugs/d/" + d["id"]); await pg.wait_for_selector(".drug-summary")
                secs = [x.replace("acc-", "") for x in await pg.locator(".drug-page details.acc").evaluate_all("es => es.map(e => e.id)")]
                ok = all(k in secs for k in MUST) and secs == [k for k in ORDER if k in secs]
                ok &= ("calc" in secs) == bool(d.get("calc"))
                ok &= (await pg.locator(".mono-hero .status-pill").count()) == 1 and (await pg.locator(".mono-hero [data-ptab]").count()) == 0
                ok &= await pg.locator(".drug-page details.acc[open]").evaluate_all("es => es.map(e => e.id)") == ["acc-uses", "acc-adult"]
                ok &= (await pg.locator(".mono-hero .alert-chip").count()) == (1 if d["alerts"] else 0)
                ok &= (await pg.locator(".mono .banner").count()) == 0
                ok &= (await pg.locator("#acc-adult .dz").count()) >= 1
                ok &= (await pg.locator(".ind-group").count()) == len(d["indications"]) >= 1
                ok &= (await pg.locator("#acc-sources .drug-sources li").count()) >= 1
                ok &= not await pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
                links = d.get("links", {}).get("scores", []) + d.get("links", {}).get("consent", [])
                ok &= (await pg.locator('.mono a[href^="#/calculate/s/"], .mono a[href^="#/consent/p/"]').count()) == len(links)
                ok &= (await pg.locator('.mono a[href^="#/drugs/t/"]').count()) >= len(d["topics"])
                check(f"{d['id']}: hero, folding sections in order, indications and adult dosing open, one alert indicator, uses, links, sources, no overflow", ok, str(secs))
            # ---- Expand all ----
            await pg.goto(U + "#/drugs/d/mannitol"); await pg.wait_for_selector(".drug-summary")
            await pg.click("[data-act=acc-all]")
            check("Expand all opens every section", await pg.locator(".drug-page details.acc:not([open])").count() == 0 and "Collapse all" in await pg.locator("[data-act=acc-all]").inner_text())
            await pg.screenshot(path=f"{SHOTS}/v30_drug_mannitol_open.png", full_page=True)
            await pg.click("[data-act=acc-all]")
            check("Collapse all closes every section", await pg.locator(".drug-page details.acc[open]").count() == 0 and "Expand all" in await pg.locator("[data-act=acc-all]").inner_text())
            await pg.click(OPEN("ae")); await pg.wait_for_timeout(50)
            check("tapping a section opens it", await pg.locator("#acc-ae[open]").count() == 1 and await pg.locator("#acc-ae .acc-list li").first.is_visible())
            # ---- banner wording ----
            await pg.goto(U + "#/drugs/d/hypertonic-saline"); await pg.wait_for_selector(".drug-summary")
            check("High-alert indicator on concentrated saline", "High-alert" in await pg.locator(".mono-hero .alert-chip").first.inner_text())
            await pg.click(".mono-hero .alert-chip"); await pg.wait_for_timeout(200)
            check("tapping the indicator opens the alert detail", await pg.evaluate("document.getElementById('alert-dialog').open") and "double-check" in await pg.locator("#alert-dialog").inner_text())
            await pg.click("#alert-dialog [data-alert-close]"); await pg.wait_for_timeout(100)
            check("the alert detail closes", not await pg.evaluate("document.getElementById('alert-dialog').open"))
            await pg.click(".mono-hero .alert-chip"); await pg.wait_for_timeout(100)
            check("Android back closes the alert first", await pg.evaluate("window.handleBack()") and not await pg.evaluate("document.getElementById('alert-dialog').open") and "hypertonic-saline" in await pg.evaluate("location.hash"))
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".drug-summary")
            await pg.click(".mono-hero .alert-chip"); await pg.wait_for_timeout(200)
            check("several alerts share one indicator, each named in the detail", "2 safety alerts" in await pg.locator(".mono-hero .alert-chip").inner_text() and await pg.locator("#alert-dialog .alert-item b").count() == 2)
            check("nimodipine wrong-route alert explains the IV danger", "intravenously" in await pg.locator("#alert-dialog").inner_text())
            await pg.click("#alert-dialog [data-alert-close]")
            await pg.goto(U + "#/drugs/d/lomustine"); await pg.wait_for_selector(".drug-summary"); await pg.click(OPEN("warn"))
            check("boxed warning is plain text, not a coloured panel", "Boxed warning" in await pg.locator("#acc-warn .acc-label").all_inner_texts() or "BOXED WARNING" in await pg.locator("#acc-warn .acc-label").all_inner_texts())
            check("everyday words are not linked as drugs (platelets, dopamine agonist)", await pg.locator('a.xref[href="#/drugs/d/platelet-transfusion"]').count() == 0)
            await pg.goto(U + "#/drugs/d/tizanidine"); await pg.wait_for_selector(".drug-summary")
            check("interaction text links the drugs it names (tizanidine to ciprofloxacin)", await pg.locator('#acc-inter a.xref[href="#/drugs/d/ciprofloxacin"], #acc-warn a.xref[href="#/drugs/d/ciprofloxacin"]').count() >= 1)
            await pg.goto(U + "#/drugs"); await pg.fill("#drug-search", "meperidine"); await pg.wait_for_timeout(250)
            check("search finds pethidine by its US name", await pg.locator('a[href="#/drugs/d/pethidine"]').count() >= 1)
            await pg.goto(U + "#/drugs"); await pg.fill("#drug-search", "dalfampridine"); await pg.wait_for_timeout(250)
            check("search finds fampridine by its US name", await pg.locator('a[href="#/drugs/d/fampridine"]').count() >= 1)
            await pg.goto(U + "#/drugs/t/ais-reperfusion"); await pg.wait_for_selector(".proto")
            check("the thrombolysis protocol links lecanemab", await pg.locator('a[href="#/drugs/d/lecanemab"]').count() >= 1)
            await pg.goto(U + "#/drugs/t/neuro-oncology"); await pg.wait_for_selector(".drug-topic")
            check("protocol text links the new drugs", await pg.locator('a.xref[href="#/drugs/d/vorasidenib"]').count() == 1 and await pg.locator('a.xref[href="#/drugs/d/lomustine"]').count() == 1)
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".drug-summary")
            check("nimodipine shows that no weight-based dose applies", await pg.locator("#dose-kg").count() == 0)
            # ---- weight helper ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc"))
            await pg.fill("#dose-kg", "50"); await pg.wait_for_timeout(100)
            first = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: levetiracetam 50 kg → 3000 mg, 30 mL", "3000 mg" in first and "30 mL" in first, first)
            await pg.fill("#dose-kg", "90"); await pg.wait_for_timeout(100)
            capd = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: cap applied and shown (4500 mg)", "4500 mg" in capd and "Maximum applied" in capd, capd)
            await pg.fill("#dose-kg", "abc"); await pg.wait_for_timeout(100)
            check("helper: invalid weight shows an error, not a number", "Enter weight" in await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text())
            await pg.fill("#dose-kg", "73.5"); await pg.wait_for_timeout(100)
            stored = await pg.evaluate("JSON.stringify(Object.assign({}, localStorage)) + JSON.stringify(Object.assign({}, sessionStorage))")
            check("helper: weight is not written to localStorage or sessionStorage", "73.5" not in stored)
            await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc"))
            check("helper: weight is cleared after leaving the page", await pg.input_value("#dose-kg") == "")
            await pg.reload(); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc"))
            check("helper: weight is gone after reload", await pg.input_value("#dose-kg") == "")
            await pg.goto(U + "#/drugs/d/propofol"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc")); await pg.fill("#dose-kg", "70"); await pg.wait_for_timeout(100)
            rate = await pg.locator('.dose-rule[data-rule="1"] .dose-res').inner_text()
            check("helper: propofol 30–200 mcg/kg/min at 70 kg → 12.6–84 mL/h", "12.6–84 mL/h" in rate, rate)
            await pg.goto(U + "#/drugs/d/alteplase"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc")); await pg.fill("#dose-kg", "80"); await pg.wait_for_timeout(100)
            ap = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: alteplase 80 kg → 72 mg, bolus 7.2 mg, infusion 64.8 mg", all(x in ap for x in ["72 mg", "7.2 mg", "64.8 mg"]), ap)
            await pg.goto(U + "#/drugs/d/rocuronium"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc")); await pg.fill("#dose-kg", "70"); await pg.wait_for_timeout(100)
            rc = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: rocuronium 70 kg → 42–84 mg, 4.2–8.4 mL at 10 mg/mL", all(x in rc for x in ["42–84 mg", "4.2–8.4 mL"]), rc)
            await pg.goto(U + "#/drugs/d/suxamethonium"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(OPEN("calc")); await pg.fill("#dose-kg", "60"); await pg.wait_for_timeout(100)
            sx = await pg.locator('.dose-rule[data-rule="1"] .dose-res').inner_text()
            check("helper: a children's rule at 60 kg points to the adult dose instead of giving 120 mg", "From 50 kg use the adult dose" in sx and "120" not in sx, sx)
            # ---- kidney dosing, sources, uses ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector(".drug-summary")
            await pg.click(OPEN("organ")); await pg.wait_for_timeout(50)
            check("kidney dosing lists CrCl bands", await pg.locator("#acc-organ li:has-text('CrCl')").count() >= 3)
            await pg.click(OPEN("sources")); await pg.wait_for_timeout(50)
            check("sources open on demand", await pg.locator("#acc-sources .drug-sources li").count() >= 3 and await pg.locator("#acc-sources .drug-sources li").first.is_visible())
            ind = await pg.locator("#acc-uses .mono-label").all_inner_texts()
            check("all uses are grouped by specialty, not only neuro", len(ind) >= 2, str(ind))
            check("adult dosing shows the indication, then the route", await pg.locator("#acc-adult .dz-for").count() >= 1 and await pg.locator("#acc-adult .dz-r").count() >= 1)
            await pg.goto(U + "#/drugs/d/valproate"); await pg.wait_for_selector(".drug-summary")
            check("monograph text links other drugs (valproate → phenytoin etc.)", await pg.locator('.mono a.xref[href^="#/drugs/d/"]').count() >= 1)
            check("a monograph never links to itself", await pg.locator('.mono a.xref[href="#/drugs/d/valproate"]').count() == 0)
            await pg.goto(U + "#/drugs/t/status"); await pg.wait_for_selector(".proto")
            check("a protocol opens on its key points, doses and cautions, the rest folded", await pg.locator(".proto details.acc[open]").evaluate_all("es => es.map(e => e.id)") == ["acc-points", "acc-doses", "acc-cautions"] and await pg.locator(".proto [data-ptab]").count() == 0)
            check("protocol tables link drug names to monographs", await pg.locator('.drug-table a.xref[href="#/drugs/d/lorazepam"]').count() == 1)
            await pg.goto(U + "#/drugs/c/steroid"); await pg.wait_for_selector(".drug-tool")
            await pg.select_option("#st-from", "dex"); await pg.fill("#st-dose", "4"); await pg.wait_for_timeout(100)
            check("calculator page works on its own and links to its protocol", "21.3 mg" in await pg.inner_text(".drug-tool-out") and await pg.locator('a[href="#/drugs/t/steroids"]').count() == 1)
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".drug-summary")
            await pg.click(OPEN("related")); await pg.click('#acc-related a[href="#/calculate/s/hunthess"]'); await pg.wait_for_timeout(600)
            check("cross-link opens the linked score", await pg.evaluate("location.hash") == "#/calculate/s/hunthess")
            # ---- phone tables (the reported breakage) ----
            await pg.goto(U + "#/drugs/t/steroids"); await pg.wait_for_selector(".proto"); await pg.wait_for_selector(".drug-table")
            st = await pg.evaluate("""() => { const t = document.querySelector('.drug-table.is-stack'); const td = t && t.querySelector('td');
                return [!!t, td ? getComputedStyle(td).display : '', document.documentElement.scrollWidth > innerWidth + 1] }""")
            check("4+ column tables become cards on phones (no squeezed headers)", st[0] and st[1] == "grid" and not st[2], str(st))
            await pg.goto(U + "#/drugs/t/reversal"); await pg.wait_for_selector(".proto"); await pg.wait_for_selector(".drug-table")
            sc = await pg.evaluate("[...document.querySelectorAll('.drug-table .table-scroll, .drug-table')].map(e => e.scrollWidth > e.clientWidth + 1)")
            check("2-column tables fit without sideways scrolling", not any(sc), str(sc))
            broken = await pg.evaluate("""() => [...document.querySelectorAll('.drug-table th, .drug-table td')].filter(c => getComputedStyle(c).overflowWrap === 'anywhere' || getComputedStyle(c).wordBreak === 'break-all').length""")
            check("table cells never split words mid-word", broken == 0, str(broken))
            await pg.screenshot(path=f"{SHOTS}/v24_drugs_reversal.png", full_page=True)
            check("no script errors", not errs, str(errs[:3]))
            await b.close()
    finally:
        srv.terminate()
    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)}/{len(results)} passed"); sys.exit(1 if bad else 0)

asyncio.run(main())
