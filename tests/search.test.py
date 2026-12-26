"""v0.30 app-wide search: Home and Guide search find scores, drug monographs, protocols and calculators, consent
procedures and exam topics, in groups with the best match first, 5 rows per group until "Show all", and filter chips.
The Calculate tab still searches scores only. exam.json is stubbed so the test does not depend on its content.
Run: python3 tests/search.test.py"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8795; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))

EXAM = {"version": "test", "disclaimer": "Revision notes for testing only.", "sources": {"s1": "Test source one, a textbook chapter."},
        "specialties": [{"id": "neurocritical", "name": "Neuro critical care", "blurb": "ICU topics.", "areas": ["Raised ICP"]}],
        "topics": [{"id": "raised-icp", "specialty": "neurocritical", "area": "Raised ICP", "title": "Raised intracranial pressure",
                    "summary": "Recognise and treat raised ICP step by step.", "keywords": ["icp", "mannitol", "hypertonic saline"],
                    "points": [{"text": "Cerebral perfusion pressure is mean arterial pressure minus ICP.", "src": ["s1"]}] * 3,
                    "viva": [{"q": "How do you treat raised ICP?", "a": "A tiered approach.", "src": ["s1"]}] * 2, "src": ["s1"]}]}

SEC = {"scores": "#results", "drugs": "#results-meds", "protocols": "#results-protocols", "consent": "#results-consent", "exam": "#results-exam"}

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 380, "height": 820}, device_scale_factor=1)
            await ctx.route("**/content/exam.json", lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(EXAM)))
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))

            async def home_search(q, tab="home"):
                await pg.goto(U + "#/" + tab); await pg.wait_for_selector("#search"); await pg.fill("#search", q)
                # drugs, consent and exam data load on the first search; wait until the "Searching…" state is gone
                await pg.wait_for_timeout(400)
                return await pg.evaluate("[...document.querySelectorAll('#search-results > .section')].map(s => s.id)")

            await pg.goto(U + "#/home"); await pg.wait_for_selector("#search")
            ph = await pg.inner_text("label[for=search]")
            check("Home search label names drugs and consent (the visible hint is short, so it is never cut off)", "drugs" in ph and "consent" in ph, ph)

            # ---- each kind is found from Home, the exact match leading ----
            order = await home_search("mannitol")
            check("'mannitol': the drug group comes first", order[:1] == ["results-meds"], str(order))
            check("'mannitol': the mannitol monograph leads the drug group", (await pg.locator("#results-meds .card-list > li a").first.get_attribute("href")) == "#/drugs/d/mannitol")
            check("'mannitol': the osmotherapy protocol is listed", await pg.locator('#results-protocols a[href="#/drugs/t/osmotherapy"]').count() == 1)
            check("'mannitol': the exam topic is listed", await pg.locator('#results-exam a[href="#/exam/t/raised-icp"]').count() == 1)
            await pg.screenshot(path=f"{SHOTS}/v30_search_mannitol.png")
            order = await home_search("evd")
            check("'evd': the consent group comes first", order[:1] == ["results-consent"], str(order))
            check("'evd': EVD insertion leads the consent group", (await pg.locator("#results-consent .card-list > li a").first.get_attribute("href")) == "#/consent/p/evd")
            order = await home_search("gcs")
            check("'gcs': the score group comes first", order[:1] == ["results"], str(order))
            check("'gcs': GCS leads the scores", (await pg.locator("#results .home-row .title").first.inner_text()).split("\n")[0].strip().startswith("GCS"))
            await home_search("status epilepticus")
            check("'status epilepticus': the protocol is listed", await pg.locator('#results-protocols a[href="#/drugs/t/status"]').count() == 1)
            await home_search("keppra")
            check("brand name 'keppra' finds levetiracetam", await pg.locator('#results-meds a[href="#/drugs/d/levetiracetam"]').count() == 1)
            await home_search("burr hole")
            check("'burr hole' finds the consent procedure", await pg.locator('#results-consent a[href="#/consent/p/burr-hole-sdh"]').count() == 1)
            await home_search("ev")
            check("two letters already search drugs, protocols and consent", await pg.locator("#search-results .section").count() >= 1)
            await home_search("qqqq")
            check("no match: one empty state", await pg.locator("#search-results .empty-state").count() == 1 and await pg.locator("#search-results .search-filter").count() == 0)

            # ---- 5 per group, Show all ----
            await home_search("dose")
            secs = await pg.evaluate("[...document.querySelectorAll('#search-results > .section')].map(s => [s.id, s.querySelectorAll('.card-list > li').length, +s.querySelector('.result-n').textContent])")
            check("each group shows at most 5 rows", all(n <= 5 for _, n, _ in secs), str(secs))
            big = [s for s in secs if s[2] > 5]
            check("a broad word fills at least one group past 5", bool(big), str(secs))
            if big:
                sid, _, total = big[0]
                await pg.locator(f"#{sid} [data-act=search-more]").click(); await pg.wait_for_timeout(50)
                check("Show all lists the whole group", await pg.locator(f"#{sid} .card-list > li").count() == total)
                check("Show all moves focus to the first new row", await pg.evaluate(f"document.activeElement === document.querySelectorAll('#{sid} .card-list > li a.open')[5]"))

            # ---- filter chips ----
            await home_search("mannitol")
            chips = await pg.evaluate("[...document.querySelectorAll('[data-act=search-filter]')].map(c => c.dataset.value)")
            check("chips: All first, then only kinds that matched", chips[:1] == ["all"] and "drugs" in chips and "consent" not in chips, str(chips))
            check("All is pressed at first", await pg.locator('[data-act=search-filter][data-value=all][aria-pressed=true]').count() == 1)
            await pg.click('[data-act=search-filter][data-value=drugs]'); await pg.wait_for_timeout(50)
            ids = await pg.evaluate("[...document.querySelectorAll('#search-results > .section')].map(s => s.id)")
            check("the Drugs chip shows drugs only", ids == ["results-meds"], str(ids))
            check("the pressed chip keeps focus", await pg.evaluate("document.activeElement.dataset.value") == "drugs")
            await pg.click('[data-act=search-filter][data-value=all]'); await pg.wait_for_timeout(50)
            check("All brings the other groups back", await pg.locator("#search-results > .section").count() >= 3)
            await pg.click('[data-act=search-filter][data-value=protocols]'); await pg.fill("#search", "evd"); await pg.wait_for_timeout(100)
            check("a chip stays pressed while typing", await pg.locator('[data-act=search-filter][data-value=protocols][aria-pressed=true]').count() == 1)
            await pg.goto(U + "#/calculate"); await pg.goto(U + "#/home"); await pg.wait_for_selector("#search"); await pg.fill("#search", "evd"); await pg.wait_for_timeout(300)
            check("leaving the page resets the filter to All", await pg.locator('[data-act=search-filter][data-value=all][aria-pressed=true]').count() == 1)

            # ---- Guide searches every kind; Calculate scores only ----
            await pg.goto(U + "#/guide"); await pg.wait_for_selector("#search")
            check("Score guides also search everything", "everything" in (await pg.get_attribute("#search", "placeholder")))
            check("Score guides switch back to the calculators", await pg.locator('.view-switch a[href="#/calculate"]').count() == 1)
            await home_search("evd", "guide")
            check("Guide search finds consent", await pg.locator('#results-consent a[href="#/consent/p/evd"]').count() == 1)
            await home_search("mannitol", "calculate")
            check("Calculate search lists no drugs, consent or exam", await pg.locator("#results-meds, #results-consent, #results-exam, #results-protocols, .search-filter").count() == 0)
            await home_search("gcs", "calculate")
            check("Calculate search still finds scores", (await pg.locator("#results .score-card .title").first.inner_text()).startswith("GCS"))

            # ---- results open the right pages and Back returns ----
            await home_search("evd")
            await pg.locator('#results-consent a[href="#/consent/p/evd"]').click(); await pg.wait_for_timeout(300)
            check("a consent result opens the procedure", await pg.evaluate("location.hash") == "#/consent/p/evd")
            await home_search("mannitol")
            await pg.locator('#results-exam a[href="#/exam/t/raised-icp"]').click(); await pg.wait_for_selector(".exam-topic")
            check("an exam result opens the topic", await pg.evaluate("location.hash") == "#/exam/t/raised-icp")
            check("no JS errors", not errs, str(errs[:3]))
            await b.close()
    finally:
        srv.terminate()
    fails = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    sys.exit(1 if fails else 0)

asyncio.run(main())
