"""v0.46: Home shortcuts and bookmarks, search help, infusions, documents, library, timers, personal notes, backup, icon shortcuts."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); PORT = 8797; U = f"http://localhost:{PORT}/index.html"; R = []
def check(n, c, info=""): R.append(bool(c)); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); c = await b.new_context(viewport={"width": 390, "height": 844}); g = await c.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)))
            store = lambda: g.evaluate("JSON.parse(localStorage.getItem('ins.store.v3') || '{}')"); txt = lambda s: g.locator(s).first.inner_text()
            async def go(h, sel): await g.goto(U + h); await g.wait_for_selector(sel)
            await go("#/home", ".read-card")
            # Home
            check("the header is short", await g.evaluate("document.querySelector('.hero').getBoundingClientRect().height") <= 130)
            both = []
            for y in (0, 1, 7, 20, 40, 55, 70, 120, 300, 120, 40, 7, 0):
                await g.evaluate("y => { window.scrollTo(0, y); window.dispatchEvent(new Event('scroll')); }", y); await g.wait_for_timeout(330)
                both.append(await g.evaluate("(() => { const m = document.querySelector('.mini-bar'), on = m.classList.contains('is-on'), h = document.querySelector('.hero').getBoundingClientRect().bottom; return [scrollY, on, on && h > m.offsetHeight + 1, !on && h < 0]; })()"))
            check("the small bar never shows together with the header, and is there once the header has gone", not any(x[2] or x[3] for x in both) and both[8][1] and not both[0][1] and not both[-1][1], str(both))
            check("the search box says Search", await g.get_attribute("#search", "placeholder") == "Search")
            check("today's read is one compact card", await g.evaluate("document.querySelector('.read-card').getBoundingClientRect().height") <= 110)
            await g.click(".read-card .icon-button"); fav = (await store())["favoriteRefs"]; check("today's read can be bookmarked", len(fav) == 1, str(fav))
            await go("#/favorites", "#home-favoriteRefs .home-row"); await g.wait_for_timeout(500); check("the bookmark is listed in Favourites by name", "Loading" not in await txt("#home-favoriteRefs .home-row .title"))
            await go("#/home", ".read-card"); await g.click('[data-act=home-edit][data-key=urgent]')
            await g.click('[data-act=home-move][data-key=urgent][data-index="1"][data-delta="-1"]'); check("urgent shortcuts can be reordered", (await store())["urgent"][0]["id"] == "icp-tiers")
            await g.click('[data-act=home-remove][data-id=reversal]'); check("and removed", all(u["id"] != "reversal" for u in (await store())["urgent"]))
            await g.click(".toast .toast-action"); check("with Undo", any(u["id"] == "reversal" for u in (await store())["urgent"]))
            await go("#/settings/pick/urgent", "#p-meningitis"); await g.locator("#p-meningitis").evaluate("e => e.click()"); await go("#/home", ".home-edit-row"); await g.click('[data-act=home-edit][data-key=urgent]'); check("a protocol can be added", await g.locator('.urgent-card[href="#/drugs/t/meningitis"]').count() == 1)
            await g.click('[data-act=home-edit][data-key=urgent]'); await g.click("[data-act=urgent-reset]"); check("the original set can be restored", len((await store())["urgent"]) == 8)
            await g.click('[data-act=home-edit][data-key=urgent]')
            # search
            async def q(s): await g.fill("#search", s); await g.wait_for_timeout(700); return await g.inner_text("#search-results")
            await q("man"); await g.wait_for_timeout(1200)
            t = await q("manitol"); check("a misspelt drug is found, and the correction is shown", "Showing results for mannitol" in t and "Mannitol" in t)
            t = await q("sah"); first = await txt("#search-results .card-list .title"); check("SAH finds subarachnoid haemorrhage first", "SAH" in first or "ubarachnoid" in first or "aneurysm" in first, first)
            check("a synonym is found", "Subarachnoid" in await q("subarachnoid hemorrhage"))
            await q("craniotomy"); n0 = await txt('[data-act=search-filter][data-value=all] .n'); await g.click('[data-act=search-spec][data-value=an]'); n1 = await txt('[data-act=search-filter][data-value=all] .n'); check("the specialty filter narrows the list", 0 < int(n1) < int(n0), f"{n0} {n1}")
            await g.click('[data-act=search-spec][data-value=""]'); check("the library is searched", "DECRA" in await q("decra")); await q("xqzv"); check("nonsense finds nothing", await g.locator("#search-results .empty-state").count() == 1)
            # infusions
            await go("#/infusion/d/noradrenaline", "#inf-kg"); await g.fill("#inf-kg", "70"); await g.fill("#inf-dose", "0.1")
            check("no rate is shown until the units are confirmed", await g.locator(".inf-result").count() == 0 and "micrograms per kg per minute" in await txt(".inf-gate"))
            await g.click("[data-act=inf-confirm]"); check("then the rate", "5.3 mL/h" in await txt(".inf-result"), await txt(".inf-result"))
            check("and the reverse sum", "Worked backwards: it agrees" in await g.inner_text("#inf-out") and "0.1 micrograms/kg/min" in await g.locator(".inf-steps").text_content())
            vis = await g.evaluate("(() => { const s = document.querySelector('[data-k=doseUnit]'), c = document.createElement('canvas').getContext('2d'); c.font = getComputedStyle(s).font; return s.clientWidth - c.measureText(s.value).width; })()"); check("the whole dose unit is visible", vis >= 20, str(vis))
            await g.fill("#inf-dose", "1"); check("above the usual range is said", "Above the usual range" in await txt(".inf-result"))
            await g.select_option("[data-k=doseUnit]", "mg/kg/h"); check("changing the unit asks again", await g.locator(".inf-gate").count() == 1)
            await g.click("[data-act=inf-confirm]"); await g.locator("[id=acc-inf-check] summary").click(); await g.fill("#inf-own", "1"); check("a second person's wrong answer is caught", "Does not match" in await txt("#inf-own-out"))
            await go("#/home", ".read-card"); await go("#/infusion", "#inf-drug"); check("what was typed is gone after leaving", await g.input_value("#inf-amount") == "" and await g.input_value("#inf-drug") == "")
            check("no infusion entry is stored", "0.1" not in json.dumps(await store()) and '"kg"' not in json.dumps(await store()))
            await go("#/drugs/d/noradrenaline", 'a.dose-btn'); check("the drug page opens it", await g.get_attribute("a.dose-btn", "href") == "#/infusion/d/noradrenaline")
            # documents
            await go("#/documents", "#doc-admission"); check("templates for every section", await g.locator(".section h2").count() == 8)
            await go("#/documents/t/proc-evd", ".doc-f"); await g.click(".doc-chips .chip >> text=hydrocephalus"); await g.fill("#doc-1", "ZZPATIENT"); await g.evaluate("void (window.Android = { copy: t => { window.__c = t; } })"); await g.click("[data-act=doc-copy]"); await g.wait_for_timeout(200)
            t = await g.evaluate("window.__c || ''"); check("Copy gives the filled lines only", "ZZPATIENT" in t and "Indication: hydrocephalus" in t and "Consent from" not in t, t[:200])
            check("what is typed is not stored", "ZZPATIENT" not in json.dumps(await store()))
            await g.evaluate("void (window.print = () => { window.__p = document.getElementById('print-root').textContent; })"); await g.evaluate("void (window.Android = undefined)"); await g.click("[data-act=doc-print]"); await g.wait_for_timeout(200); t = await g.evaluate("window.__p"); check("Print keeps blank lines to write on", "ZZPATIENT" in t and "Consent from" in t)
            await g.click('[data-doc=view][data-v=edit]'); await g.fill("#doc-text", "# Mine\nLine one:\nSide: [right | left]"); await g.click("[data-act=doc-save]"); check("a template can be changed and is kept", (await store())["docTemplates"].get("proc-evd", "").startswith("# Mine") and await g.locator(".doc-f").count() == 2)
            # library
            lib = json.load(open(os.path.join(ROOT, "content", "library.json"), encoding="utf-8")); bad = []
            for x in lib["topics"]:
                await g.evaluate("h => location.hash = h", "#/library/t/" + x["id"]); await g.wait_for_timeout(25)
                if await g.locator(".art").count() != 1 or await g.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): bad.append(x["id"])
            check(f"all {len(lib['topics'])} library pages open and fit the screen", not bad, str(bad[:6]))
            named = " ".join(x["title"] for x in lib["topics"]); check("every trial asked for is there", all(k in named for k in ["DECRA", "RESCUEicp", "CRASH", "DAWN", "DEFUSE 3", "DESTINY II", "STICH", "STICH II", "MISTIE III", "ENRICH", "Stupp", "EF-14", "Eurotherm3235", "POLAR"]))
            await go("#/library/t/no-fields", ".fg-svg"); check("a drawing is on the page with a description", len(await g.get_attribute(".fg-svg", "aria-label")) > 40)
            await go("#/library/t/th-instruments", ".pl-card"); check("twelve instrument plates, each with numbered parts", await g.locator(".pl-card").count() == 12 and await g.evaluate("[...document.querySelectorAll('.pl-card')].every(c => { const n = new Set([...c.querySelectorAll('.pl-nt')].map(t => t.textContent)); return n.size === c.querySelectorAll('ol li').length; })"))
            await g.click("[data-pl=test]"); check("names can be hidden", await g.locator(".pl-txt:visible").count() == 0); await g.locator("[data-pl=show]").first.click(); check("and shown one at a time", await g.locator(".pl-txt:visible").count() == 1)
            await go("#/library/t/th-implants-cranial", ".pl-card"); check("the clip, shunt and plates are on the cranial page", await g.locator(".pl-card").count() == 3)
            await go("#/library/t/lab-convert", "#cv-a"); await g.fill("#cv-a", "180"); check("180 mg/dL of glucose is 9.99 mmol/L", await g.input_value("#cv-b") == "9.99"); await g.fill("#cv-b", "10"); check("and back", await g.input_value("#cv-a") == "180.2")
            # section pages and leaflets
            await go("#/library/s/patients", ".exam-spec"); check("a section names itself once and has room above the search box", await g.evaluate("[...document.querySelectorAll('.appbar, .phead')].map(e => e.innerText).join(' ').split('For patients and families').length - 1") == 1 and await g.evaluate("document.querySelector('.searchbar').getBoundingClientRect().top - document.querySelector('.phead').getBoundingClientRect().bottom") >= 12)
            check("one group is a plain list", await g.locator(".exam-spec details").count() == 0 and await g.locator(".exam-spec .score-card").count() == 5)
            await go("#/library/t/pt-stroke", ".leaflet"); check("a leaflet shows one language", await g.locator(".leaf").count() == 1 and "blood stops" in await txt(".leaf"))
            await g.click('[data-leaf-lang=gu]'); check("the language can be changed", "મગજ" in await txt(".leaf") and "blood" not in await txt(".leaf") and await g.get_attribute(".leaf", "lang") == "gu")
            await g.evaluate("void (window.print = () => { window.__p = document.getElementById('print-root').textContent; })"); await g.click("[data-act=leaf-print]"); await g.wait_for_timeout(200); t = await g.evaluate("window.__p"); check("and that language is what prints", "સ્ટ્રોક" in t and "stroke" not in t.lower())
            await g.click('[data-leaf-lang=en]')
            # notes and backup
            await go("#/library/t/lab-convert", "#cv-a"); await g.locator("[id=acc-mynote] summary").click(); await g.fill("#my-note", "revise this"); await g.wait_for_timeout(600); check("a personal note is kept", (await store())["pageNotes"]["l:lab-convert"]["t"] == "revise this")
            await go("#/favorites", "#home-mynotes .home-row"); check("and listed", "revise this" in await txt("#home-mynotes"))
            ok = await g.evaluate("(() => { const j = Store.exportJSON(); Store.reset(); const e = Object.keys(Store.get().pageNotes).length; const r = Store.importJSON(j); return [e, r.ok, Store.get().pageNotes['l:lab-convert'].t, !!Store.get().docTemplates['proc-evd'], Store.get().favoriteRefs.length]; })()"); check("backup carries notes, templates and favourites", ok == [0, True, "revise this", True, 1], str(ok))
            # timers
            await go("#/timers", "[data-act=timer-start]"); await g.click('[data-act=timer-start][data-p=status]'); await g.evaluate("Store.update(s => { s.timers[0].start -= 299000; return s; })"); await g.wait_for_timeout(700); await g.wait_for_selector(".toast", timeout=4000); check("a timer announces its mark", "benzodiazepine" in await txt(".toast"))
            await g.reload(); await g.wait_for_selector(".timer"); check("and goes on after the app is closed", (await txt(".timer-c")).startswith("5:"))
            check("one-hour targets read as 60 min", "25, 60 min" in await g.inner_text("#tm-emergencies"))
            sc = await g.evaluate("window.__insShortcuts()"); check("four icon shortcuts, all real pages", len(sc) == 4 and all(s["hash"].startswith("#/calculate/s/") for s in sc))
            check("no errors", not errs, str(errs[:3])); await b.close()
    finally: srv.terminate()
    print(f"\n{sum(R)}/{len(R)} toolkit checks passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
