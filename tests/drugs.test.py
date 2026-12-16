"""v0.24 Drugs module: list and search, full drug pages (header, High-Alert / look-alike banner, sections),
the in-memory weight helper (never persisted), organ tables, cross-links, references, and phone table layout.
Run: python3 tests/drugs.test.py"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8793; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
DATA = json.load(open(os.path.join(ROOT, "content", "drugs.json"), encoding="utf-8"))
FULL = [d for d in DATA["drugs"] if d.get("moa")]
SECTIONS = ["ind", "dose", "safety", "inter", "monitor", "pharm", "admin", "related"]   # v0.28: Overview | Dosing | Safety | More tabs
TAB = lambda t: f'[data-ptabs] [data-ptab="{t}"]'

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 380, "height": 820}, device_scale_factor=1)
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            # ---- data ----
            check("10–15 high-yield drugs have full pages", 10 <= len(FULL) <= 15, str(len(FULL)))
            check("every full page has a review status and primary citations", all(d["status"] in ("pending_review", "verified") and d["cites"] for d in FULL))
            check("nothing is marked verified without a named reviewer", all(d["status"] != "verified" or d.get("reviewedBy") for d in DATA["drugs"] if "status" in d))
            # ---- list ----
            await pg.goto(U + "#/drugs"); await pg.wait_for_selector('#page-body a[href="#/drugs/protocols"]')
            check("hub offers the two sections", await pg.locator('#page-body a[href="#/drugs/protocols"]').count() == 1 and await pg.locator('#page-body a[href="#/drugs/monographs"]').count() == 1)
            check("app bar says Drugs", "Drugs" in await pg.locator(".appbar, header").first.inner_text())
            await pg.goto(U + "#/drugs/monographs"); await pg.wait_for_selector('#mono-families a[href^="#/drugs/f/"]')
            check("monographs open as a short index of families", await pg.locator('#mono-families a[href^="#/drugs/f/"]').count() == len(DATA["families"]) and await pg.locator('#page-body a[href^="#/drugs/d/"]').count() == 0)
            n = 0
            for f in DATA["families"]:
                await pg.goto(U + "#/drugs/f/" + f["id"]); await pg.wait_for_selector("#mono-list")
                n += await pg.locator('#mono-list a[href^="#/drugs/d/"]').count()
            check("family pages list every drug once", n == len(DATA["drugs"]), f"{n} vs {len(DATA['drugs'])}")
            await pg.goto(U + "#/drugs/f/sedation"); await pg.wait_for_selector("#mono-list")
            check("alerts show as a small mark in the list, not a coloured tag", await pg.locator('a[href="#/drugs/d/midazolam"] .alert-mark').count() == 1 and await pg.locator(".tag.is-alert").count() == 0)
            await pg.goto(U + "#/drugs/f/osmotic"); await pg.wait_for_selector("#mono-list")
            check("a family page lists only its own drugs", await pg.locator('#mono-list a[href^="#/drugs/d/"]').count() == 2)
            await pg.goto(U + "#/drugs/d/mannitol"); await pg.wait_for_selector(".mono-hero")
            check("back from a drug goes to its family", await pg.evaluate("window.handleBack()") and await pg.evaluate("location.hash") == "#/drugs/f/osmotic")
            await pg.goto(U + "#/drugs/protocols"); await pg.wait_for_selector('#page-body a[href^="#/drugs/t/"]')
            check("protocols list links protocols and calculators", await pg.locator('#page-body a[href^="#/drugs/t/"]').count() == len(DATA["topics"]) and await pg.locator('#page-body a[href^="#/drugs/c/"]').count() == 3)
            check("protocols list links across to monographs", await pg.locator('#page-body a[href="#/drugs/monographs"]').count() == 1)
            # ---- search: by name, brand synonym and indication ----
            for q, want in [("mannitol", "mannitol"), ("keppra", "levetiracetam"), ("cerebyx", "fosphenytoin"), ("vasospasm", "nimodipine")]:
                await pg.goto(U + "#/drugs"); await pg.fill("#drug-search", q); await pg.wait_for_timeout(250)
                check(f"Drugs search '{q}' finds {want}", await pg.locator(f'a[href="#/drugs/d/{want}"]').count() >= 1)
            await pg.goto(U + "#/guide"); await pg.fill("#search", "tenecteplase"); await pg.wait_for_timeout(600)
            check("Guide search lists the drug page", await pg.locator('#results-meds a[href="#/drugs/d/tenecteplase"]').count() == 1)
            # ---- every full page ----
            for d in DATA["drugs"]:
                full = bool(d.get("moa"))
                await pg.goto(U + "#/drugs/d/" + d["id"]); await pg.wait_for_selector(".mono-hero")
                secs = [x.replace("sec-", "") for x in await pg.locator(".mono-sec").evaluate_all("es => es.map(e => e.id)")]
                want = [x for x in SECTIONS if full or x != "admin"]
                if d.get("calc"): want.insert(2, "calc")
                ok = secs == want
                ok &= (await pg.locator(".mono-hero .status-pill").count()) == 1
                ok &= (await pg.locator(".mono-hero [data-ptab]").count()) == 4 and await pg.locator(".mono .ppanel:not([hidden])").count() == 1
                ok &= (await pg.locator(".mono-hero .alert-chip").count()) == len(d["alerts"])
                ok &= (await pg.locator(".mono .banner").count()) == 0
                ok &= (await pg.locator(".ind-group").count()) == len(d["indications"]) >= 1
                ok &= (await pg.locator(".drug-refs").count()) == 1 and not await pg.locator(".drug-refs").evaluate("e => e.classList.contains('is-open')")
                ok &= not await pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
                links = d.get("links", {}).get("scores", []) + d.get("links", {}).get("consent", [])
                ok &= (await pg.locator('.mono a[href^="#/calculate/s/"], .mono a[href^="#/consent/p/"]').count()) == len(links)
                ok &= (await pg.locator('.mono a[href^="#/drugs/t/"]').count()) >= len(d["topics"])
                check(f"{d['id']}: hero, sections, alert indicators, indications, links, references, no overflow", ok, str(secs))
            # ---- banner wording ----
            await pg.goto(U + "#/drugs/d/hypertonic-saline"); await pg.wait_for_selector(".mono-hero")
            check("High-alert indicator on concentrated saline", "High-alert" in await pg.locator(".mono-hero .alert-chip").first.inner_text())
            await pg.click(".mono-hero .alert-chip"); await pg.wait_for_timeout(200)
            check("tapping the indicator opens the alert detail", await pg.evaluate("document.getElementById('alert-dialog').open") and "double-check" in await pg.locator("#alert-dialog").inner_text())
            await pg.click("#alert-dialog [data-alert-close]"); await pg.wait_for_timeout(100)
            check("the alert detail closes", not await pg.evaluate("document.getElementById('alert-dialog').open"))
            await pg.click(".mono-hero .alert-chip"); await pg.wait_for_timeout(100)
            check("Android back closes the alert first", await pg.evaluate("window.handleBack()") and not await pg.evaluate("document.getElementById('alert-dialog').open") and "hypertonic-saline" in await pg.evaluate("location.hash"))
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".mono-hero")
            await pg.click(".mono-hero .alert-chip >> text=Wrong-route"); await pg.wait_for_timeout(200)
            check("nimodipine wrong-route alert explains the IV danger", "intravenously" in await pg.locator("#alert-dialog").inner_text())
            await pg.click("#alert-dialog [data-alert-close]")
            check("nimodipine shows that no weight-based dose applies", await pg.locator("#dose-kg").count() == 0)
            # ---- weight helper ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(TAB("dosing"))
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
            await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(TAB("dosing"))
            check("helper: weight is cleared after leaving the page", await pg.input_value("#dose-kg") == "")
            await pg.reload(); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(TAB("dosing"))
            check("helper: weight is gone after reload", await pg.input_value("#dose-kg") == "")
            await pg.goto(U + "#/drugs/d/propofol"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(TAB("dosing")); await pg.fill("#dose-kg", "70"); await pg.wait_for_timeout(100)
            rate = await pg.locator('.dose-rule[data-rule="1"] .dose-res').inner_text()
            check("helper: propofol 30–200 mcg/kg/min at 70 kg → 12.6–84 mL/h", "12.6–84 mL/h" in rate, rate)
            await pg.goto(U + "#/drugs/d/alteplase"); await pg.wait_for_selector("#dose-kg", state="attached"); await pg.click(TAB("dosing")); await pg.fill("#dose-kg", "80"); await pg.wait_for_timeout(100)
            ap = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: alteplase 80 kg → 72 mg, bolus 7.2 mg, infusion 64.8 mg", all(x in ap for x in ["72 mg", "7.2 mg", "64.8 mg"]), ap)
            # ---- organ tables and references ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector(".mono-hero")
            check("kidney dosing table rows (CrCl bands)", await pg.locator(".drug-full dt:has-text('CrCl')").count() >= 3)
            await pg.click(TAB("more")); await pg.click(".drug-refs .cl-btn"); await pg.wait_for_timeout(300)
            check("references open on demand", await pg.locator(".drug-refs li").count() >= 3)
            # ---- cross-links work (leave the page first: a same-hash goto does not reopen it) ----
            await pg.goto(U + "#/drugs"); await pg.wait_for_timeout(100)
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector(".mono-hero")
            ind = await pg.locator("#sec-ind .mono-label").all_inner_texts()
            check("indications are grouped by specialty, not only neuro", len(ind) >= 2, str(ind))
            check("the page opens on Overview with the other parts tucked away", await pg.locator("#sec-ind").is_visible() and not await pg.locator("#sec-safety").is_visible())
            await pg.click(TAB("safety")); await pg.wait_for_timeout(100)
            check("a tab shows its part and hides the rest", await pg.locator("#sec-safety").is_visible() and not await pg.locator("#sec-ind").is_visible()
                  and await pg.locator(TAB("safety")).get_attribute("aria-selected") == "true")
            await pg.focus(TAB("safety")); await pg.keyboard.press("ArrowRight"); await pg.wait_for_timeout(100)
            check("arrow keys move between tabs", await pg.locator("#sec-pharm").is_visible())
            await pg.goto(U + "#/drugs/d/valproate"); await pg.wait_for_selector(".mono-hero")
            check("monograph text links other drugs (valproate → phenytoin etc.)", await pg.locator('.mono a.xref[href^="#/drugs/d/"]').count() >= 1)
            check("a monograph never links to itself", await pg.locator('.mono a.xref[href="#/drugs/d/valproate"]').count() == 0)
            await pg.goto(U + "#/drugs/t/status"); await pg.wait_for_selector(".proto")
            check("protocol tables link drug names to monographs", await pg.locator('.drug-table a.xref[href="#/drugs/d/lorazepam"]').count() == 1)
            await pg.goto(U + "#/drugs/c/steroid"); await pg.wait_for_selector(".drug-tool")
            await pg.select_option("#st-from", "dex"); await pg.fill("#st-dose", "4"); await pg.wait_for_timeout(100)
            check("calculator page works on its own and links to its protocol", "21.3 mg" in await pg.inner_text(".drug-tool-out") and await pg.locator('a[href="#/drugs/t/steroids"]').count() == 1)
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".mono-hero")
            await pg.click(TAB("more")); await pg.click('a[href="#/calculate/s/hunthess"]'); await pg.wait_for_timeout(600)
            check("cross-link opens the linked score", await pg.evaluate("location.hash") == "#/calculate/s/hunthess")
            # ---- phone tables (the reported breakage) ----
            await pg.goto(U + "#/drugs/t/steroids"); await pg.wait_for_selector(".proto"); await pg.click(TAB("doses")); await pg.wait_for_selector(".drug-table")
            st = await pg.evaluate("""() => { const t = document.querySelector('.drug-table.is-stack'); const td = t && t.querySelector('td');
                return [!!t, td ? getComputedStyle(td).display : '', document.documentElement.scrollWidth > innerWidth + 1] }""")
            check("4+ column tables become cards on phones (no squeezed headers)", st[0] and st[1] == "grid" and not st[2], str(st))
            await pg.goto(U + "#/drugs/t/reversal"); await pg.wait_for_selector(".proto"); await pg.click(TAB("doses")); await pg.wait_for_selector(".drug-table")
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
