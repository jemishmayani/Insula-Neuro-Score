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
SECTIONS = ["Clinical and dosing reference", "Weight-based helper", "Administration and compatibility", "Safety and organ adjustments", "Monitoring and pitfalls"]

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
            await pg.goto(U + "#/drugs"); await pg.wait_for_selector('#page-body a[href^="#/drugs/d/"]')
            n = await pg.locator('#page-body a[href^="#/drugs/d/"]').count()
            check("Drugs A–Z lists every drug", n == len(DATA["drugs"]), f"{n} vs {len(DATA['drugs'])}")
            check("high-alert drugs are tagged in the list", await pg.locator('a[href="#/drugs/d/midazolam"] .tag.is-alert').count() == 1)
            check("app bar says Drugs", "Drugs" in await pg.locator(".appbar, header").first.inner_text())
            # ---- search: by name, brand synonym and indication ----
            for q, want in [("mannitol", "mannitol"), ("keppra", "levetiracetam"), ("cerebyx", "fosphenytoin"), ("vasospasm", "nimodipine")]:
                await pg.goto(U + "#/drugs"); await pg.fill("#page-body input[type=search], #drug-search", q); await pg.wait_for_timeout(250)
                check(f"Drugs search '{q}' finds {want}", await pg.locator(f'a[href="#/drugs/d/{want}"]').count() >= 1)
            await pg.goto(U + "#/guide"); await pg.fill("#search", "tenecteplase"); await pg.wait_for_timeout(600)
            check("Guide search lists the drug page", await pg.locator('#results-meds a[href="#/drugs/d/tenecteplase"]').count() == 1)
            # ---- every full page ----
            for d in FULL:
                await pg.goto(U + "#/drugs/d/" + d["id"]); await pg.wait_for_selector(".drug-full")
                heads = [h.strip() for h in await pg.locator(".drug-sec-h").all_inner_texts()]
                ok = heads == SECTIONS
                ok &= (await pg.locator(".drug-head .status-badge").count()) == 1
                ok &= (await pg.locator(".drug-head .banner").count()) == (1 if d.get("alert") else 0)
                ok &= (await pg.locator(".drug-refs").count()) == 1 and not await pg.locator(".drug-refs").evaluate("e => e.open === true || e.classList.contains('is-open')")
                ok &= not await pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
                links = d["links"]["scores"] + d["links"]["consent"]
                ok &= (await pg.locator('.drug-full a[href^="#/calculate/s/"], .drug-full a[href^="#/consent/p/"]').count()) == len(links)
                check(f"{d['id']}: header, sections, banner, links, references, no overflow", ok, str(heads))
            # ---- banner wording ----
            await pg.goto(U + "#/drugs/d/hypertonic-saline"); await pg.wait_for_selector(".drug-full")
            check("High-Alert banner on concentrated saline", "High-alert" in await pg.locator(".drug-head .banner").inner_text())
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".drug-full")
            check("nimodipine warns against IV use of capsule contents", "intravenously" in await pg.locator(".drug-head .banner").inner_text())
            check("nimodipine shows that no weight-based dose applies", await pg.locator("#dose-kg").count() == 0)
            # ---- weight helper ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg")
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
            await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector("#dose-kg")
            check("helper: weight is cleared after leaving the page", await pg.input_value("#dose-kg") == "")
            await pg.reload(); await pg.wait_for_selector("#dose-kg")
            check("helper: weight is gone after reload", await pg.input_value("#dose-kg") == "")
            await pg.goto(U + "#/drugs/d/propofol"); await pg.wait_for_selector("#dose-kg"); await pg.fill("#dose-kg", "70"); await pg.wait_for_timeout(100)
            rate = await pg.locator('.dose-rule[data-rule="1"] .dose-res').inner_text()
            check("helper: propofol 30–200 mcg/kg/min at 70 kg → 12.6–84 mL/h", "12.6–84 mL/h" in rate, rate)
            await pg.goto(U + "#/drugs/d/alteplase"); await pg.wait_for_selector("#dose-kg"); await pg.fill("#dose-kg", "80"); await pg.wait_for_timeout(100)
            ap = await pg.locator('.dose-rule[data-rule="0"] .dose-res').inner_text()
            check("helper: alteplase 80 kg → 72 mg, bolus 7.2 mg, infusion 64.8 mg", all(x in ap for x in ["72 mg", "7.2 mg", "64.8 mg"]), ap)
            # ---- organ tables and references ----
            await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector(".drug-full")
            check("kidney dosing table rows (CrCl bands)", await pg.locator(".drug-full dt:has-text('CrCl')").count() >= 3)
            await pg.click(".drug-refs summary, .drug-refs .collapsible-head, .drug-refs button"); await pg.wait_for_timeout(300)
            check("references open on demand", await pg.locator(".drug-refs li").count() >= 3)
            # ---- cross-links work ----
            await pg.goto(U + "#/drugs/d/nimodipine"); await pg.wait_for_selector(".drug-full")
            await pg.click('a[href="#/calculate/s/hunthess"]'); await pg.wait_for_timeout(600)
            check("cross-link opens the linked score", await pg.evaluate("location.hash") == "#/calculate/s/hunthess")
            # ---- phone tables (the reported breakage) ----
            await pg.goto(U + "#/drugs/t/steroids"); await pg.wait_for_selector(".drug-table")
            st = await pg.evaluate("""() => { const t = document.querySelector('.drug-table.is-stack'); const td = t && t.querySelector('td');
                return [!!t, td ? getComputedStyle(td).display : '', document.documentElement.scrollWidth > innerWidth + 1] }""")
            check("4+ column tables become cards on phones (no squeezed headers)", st[0] and st[1] == "grid" and not st[2], str(st))
            await pg.goto(U + "#/drugs/t/reversal"); await pg.wait_for_selector(".drug-table")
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
