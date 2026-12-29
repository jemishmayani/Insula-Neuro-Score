"""Exam & viva (v0.30): Home tile, specialty cards with note counts, a specialty page with the protocols, medicines and
scores most asked in vivas (ranked lists that open the app's own pages) and revision notes folded by area, a search scoped
to that specialty, note pages written as articles, with related links, Verify notes and sources folded below with no
viva question and answer, Back, and the empty state.
exam.json is stubbed so the test does not depend on its content. Run: python3 tests/exam.test.py"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8796; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))

R = lambda t, *s: [[t, list(s)]] if s else [[t]]   # one run of text with its source ids
EXAM = {"version": "test", "disclaimer": "Revision notes for testing only.", "essentials_note": "Most asked first, for testing.",
        "sources": {"s1": "Test source one, a textbook chapter.", "s2": "Test source two, a guideline."},
        "specialties": [{"id": "neurocritical", "name": "Neuro critical care", "blurb": "ICU topics.", "areas": ["Raised ICP", "Seizures"],
                         "essentials": {"protocols": ["osmotherapy", "status"], "drugs": ["mannitol", "levetiracetam", "nimodipine"], "scores": ["gcs"]}},
                        {"id": "neurology", "name": "Neurology", "blurb": "Ward and clinic topics.", "areas": ["Neuromuscular"]}],
        "topics": [
            {"id": "raised-icp", "specialty": "neurocritical", "area": "Raised ICP", "title": "Raised intracranial pressure",
             "summary": "Recognise and treat raised ICP step by step.", "keywords": ["icp", "cpp"],
             "body": [{"p": R("Cerebral perfusion pressure is mean arterial pressure minus ICP.", "s1")}, {"h": "Treatment"}, {"p": R("Treatment is given in tiers.", "s2")},
                      {"ol": [R("Raise the head by 30 degrees.", "s1"), R("Drain CSF.")]}, {"h": "Common mistakes"}, {"ul": [R("Treating a number without looking at the patient.")]}], "verify": ["Local tier thresholds."],
             "related": {"scores": ["gcs"], "drugs": ["mannitol"], "protocols": ["osmotherapy"], "consent": ["evd"]}, "src": ["s1", "s2"]},
            {"id": "status-epilepticus", "specialty": "neurocritical", "area": "Seizures", "title": "Status epilepticus",
             "summary": "Time-critical treatment of continuous seizures.", "keywords": ["se", "seizure"],
             "body": [{"p": R("Give a benzodiazepine first, then a second drug by 20 minutes.", "s1")}], "src": ["s1"]},
            {"id": "myasthenia", "specialty": "neurology", "area": "Neuromuscular", "title": "Myasthenic crisis",
             "summary": "Respiratory failure from myasthenia gravis.", "keywords": ["mg", "seizure-free"],
             "body": [{"p": R("Watch the vital capacity and avoid drugs that worsen weakness.", "s1")}], "src": ["s1"]}]}
EMPTY = dict(EXAM, specialties=[], topics=[])

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 380, "height": 820}, device_scale_factor=1)
            await ctx.route("**/content/exam.json", lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(EXAM)))
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            hashof = lambda: pg.evaluate("location.hash")

            # ---- ways in ----
            await pg.goto(U + "#/home"); await pg.wait_for_selector(".home-tiles")
            check("Home has an Exam & viva tile", await pg.locator('.home-tile[data-tile=exam][href="#/exam"]').count() == 1)
            await pg.click(".home-tile[data-tile=exam]"); await pg.wait_for_selector("#exam-specs")
            check("the tile opens Exam & viva", await hashof() == "#/exam")
            check("the Home tab stays highlighted", await pg.locator('.bottomnav a[data-tab=home][aria-current=page]').count() == 1)

            # ---- specialty cards ----
            cards = pg.locator('#exam-specs a[href^="#/exam/s/"]')
            check("one card per specialty", await cards.count() == 2)
            t = await pg.locator('#exam-specs a[href="#/exam/s/neurocritical"]').inner_text()
            check("a card shows its topic count", "2" in t and "Neuro critical care" in t, t)
            check("the disclaimer shows", "testing only" in await pg.locator("main").inner_text())
            await pg.screenshot(path=f"{SHOTS}/v30_exam_root.png")
            await pg.fill("#exam-search", "seizure"); await pg.wait_for_timeout(80)
            hits = await pg.locator('#exam-hits a[href^="#/exam/t/"]').evaluate_all("as => as.map(a => a.getAttribute('href'))")
            check("search on the Exam page covers every specialty", "#/exam/t/status-epilepticus" in hits and "#/exam/t/myasthenia" in hits, str(hits))
            check("search hides the specialty cards", not await pg.locator("#page-body").is_visible())
            await pg.click("[data-act=clear-search]")
            check("clearing the search brings the cards back", await pg.locator("#page-body").is_visible())

            # ---- a specialty ----
            await pg.click('#exam-specs a[href="#/exam/s/neurocritical"]'); await pg.wait_for_selector(".exam-spec")
            await pg.wait_for_timeout(400)   # drug and protocol names load, then the page redraws
            check("the specialty opens on the protocols asked most", await pg.locator(".exam-spec details.acc[open]").evaluate_all("es => es.map(e => e.id)") == ["acc-viva-protocols"])
            prot = await pg.locator("#acc-viva-protocols .rank-row").evaluate_all("as => as.map(a => [a.getAttribute('href'), a.querySelector('.rank-n').textContent, a.querySelector('.rank-t').textContent])")
            check("protocols are ranked and link to the protocol pages", [h for h, _, _ in prot] == ["#/drugs/t/osmotherapy", "#/drugs/t/status"] and [n for _, n, _ in prot] == ["1", "2"], str(prot))
            check("ranked items show names, not ids", prot[0][2] != "osmotherapy" and prot[1][2] != "status", str(prot))
            med = await pg.locator("#acc-viva-drugs .rank-row").evaluate_all("as => as.map(a => a.getAttribute('href'))")
            check("medicines asked most link to the drug pages", med == ["#/drugs/d/mannitol", "#/drugs/d/levetiracetam", "#/drugs/d/nimodipine"], str(med))
            check("scores asked most link to the score guides", await pg.locator('#acc-viva-scores a[href="#/guide/s/gcs"]').count() == 1)
            check("the order note shows", "for testing" in await pg.locator("main").inner_text())
            areas = [h.strip() for h in await pg.locator(".exam-spec details.acc[id^=acc-area] .acc-t").all_inner_texts()]
            check("revision notes are folded by area, in the specialty's order", areas == ["Raised ICP", "Seizures"], str(areas))
            check("the specialty lists only its own notes", await pg.locator('main a[href^="#/exam/t/"]').count() == 2)
            check("there is no viva question and answer anywhere", await pg.locator(".viva-q, [data-act=viva-all]").count() == 0)
            await pg.screenshot(path=f"{SHOTS}/v30_exam_specialty.png", full_page=True)
            await pg.fill("#exam-search", "seizure"); await pg.wait_for_timeout(80)
            hits = await pg.locator('#exam-hits a[href^="#/exam/t/"]').evaluate_all("as => as.map(a => a.getAttribute('href'))")
            check("search inside a specialty stays in that specialty", hits == ["#/exam/t/status-epilepticus"], str(hits))
            await pg.fill("#exam-search", "zzzz"); await pg.wait_for_timeout(80)
            check("no match shows an empty state", await pg.locator("#exam-results .empty-state").count() == 1)
            await pg.click("[data-act=clear-search]")

            # ---- a topic ----
            await pg.click('#acc-area-0 > summary'); await pg.click('a[href="#/exam/t/raised-icp"]'); await pg.wait_for_selector(".exam-topic")
            await pg.wait_for_timeout(400)   # names of linked drugs and consent load, then the page redraws
            head = (await pg.locator(".mono-hero").inner_text()).lower()
            check("the topic head shows title, specialty and review status", "raised intracranial pressure" in head and "neuro critical care" in head and "pending clinical review" in head, head)
            check("the note has no tabs and no viva questions", await pg.locator(".exam-topic [data-ptab]").count() == 0 and await pg.locator(".viva-q").count() == 0)
            check("the note reads as an article: paragraphs, headings and numbered steps", await pg.locator(".exam-topic .art > p").count() == 2 and await pg.locator(".exam-topic .art-h").count() == 2 and await pg.locator(".exam-topic .art ol li").count() == 2)
            check("sentences carry numbered citations", await pg.locator('.exam-topic .art .drug-ref').count() == 3)
            check("common mistakes have their own heading", "without looking" in await pg.locator('.exam-topic .art').text_content() and "Common mistakes" in await pg.locator('.exam-topic .art').text_content())
            check("Verify notes show", await pg.locator('#acc-verify .acc-list li').count() == 1)
            rel = await pg.locator('#acc-related .exam-rel a').evaluate_all("as => as.map(a => [a.getAttribute('href'), a.textContent.trim()])")
            hrefs = [h for h, _ in rel]
            check("related links go to the guide, drug, protocol and consent pages",
                  hrefs == ["#/guide/s/gcs", "#/drugs/d/mannitol", "#/drugs/t/osmotherapy", "#/consent/p/evd"], str(rel))
            check("related links show names, not ids", dict(rel).get("#/drugs/d/mannitol", "").lower() == "mannitol" and dict(rel).get("#/guide/s/gcs") == "GCS", str(rel))
            check("Sources lists each cited source once", await pg.locator('#acc-sources .drug-sources li').count() == 2)
            await pg.click('#acc-related > summary')
            await pg.screenshot(path=f"{SHOTS}/v30_exam_topic.png", full_page=True)
            await pg.click('#acc-related a[href="#/drugs/d/mannitol"]'); await pg.wait_for_selector(".mono-hero")
            check("a related drug link opens the drug page", await hashof() == "#/drugs/d/mannitol")

            # ---- Back ----
            # a fresh load, so Back follows the page structure and not the links clicked above
            await pg.goto(U + "#/exam/t/raised-icp"); await pg.reload(); await pg.wait_for_selector(".exam-topic")
            check("Back from a topic goes to its specialty", await pg.evaluate("window.handleBack()") and await hashof() == "#/exam/s/neurocritical")
            await pg.wait_for_selector(".exam-spec")
            check("Back from a specialty goes to Exam & viva", await pg.evaluate("window.handleBack()") and await hashof() == "#/exam")
            await pg.wait_for_selector("#exam-specs")
            check("Back from Exam & viva goes Home", await pg.evaluate("window.handleBack()") and await hashof() == "#/home")
            await pg.goto(U + "#/exam/t/nope"); await pg.wait_for_selector("main")
            check("an unknown topic shows not found", await pg.locator(".error-state").count() == 1)
            await pg.goto(U + "#/exam/s/nope"); await pg.wait_for_selector("main")
            check("an unknown specialty shows not found", await pg.locator(".error-state").count() == 1)

            # ---- app-wide search ----
            await pg.goto(U + "#/home"); await pg.wait_for_selector("#search"); await pg.fill("#search", "myasthenic"); await pg.wait_for_timeout(400)
            check("Home search finds an exam topic", await pg.locator('#results-exam a[href="#/exam/t/myasthenia"]').count() == 1)
            check("no JS errors", not errs, str(errs[:3]))

            # ---- no topics yet ----
            c2 = await b.new_context(viewport={"width": 380, "height": 820})
            await c2.route("**/content/exam.json", lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(EMPTY)))
            q = await c2.new_page(); await q.goto(U + "#/exam"); await q.wait_for_selector("main .empty-state")
            check("with no topics the page shows an empty state", "No topics yet" in await q.locator("main").inner_text())
            await c2.close(); await b.close()
    finally:
        srv.terminate()
    fails = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    sys.exit(1 if fails else 0)

asyncio.run(main())
