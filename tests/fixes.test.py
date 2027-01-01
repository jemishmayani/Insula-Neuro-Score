"""v0.47: one check for every fault mended in this version, on the real screens."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); PORT = 8799; U = f"http://localhost:{PORT}/index.html"; R = []
def check(n, c, info=""): R.append(bool(c)); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); c = await b.new_context(viewport={"width": 390, "height": 844}); g = await c.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)))
            store = lambda: g.evaluate("JSON.parse(localStorage.getItem('ins.store.v3') || '{}')"); txt = lambda s: g.locator(s).first.inner_text()
            async def go(h, sel): await g.goto("about:blank"); await g.goto(U + h); await g.wait_for_selector(sel)
            async def hop(h, sel): await g.evaluate("h => location.hash = h", h); await g.wait_for_selector(sel)
            # the dose panel: a strength with a comma
            await go("#/drugs/d/heparin", "[data-dose-open]"); await g.click("[data-dose-open]"); await g.fill("#ds-kg", "70")
            if await g.locator("#ds-sS").count(): await g.select_option("#ds-sS", "x")
            await g.fill("#ds-sA", "25,000"); await g.select_option("#ds-sU", "units"); await g.fill("#ds-sV", "5"); t = await txt(".ds-out")
            check("a strength of 25,000 is never read as 25", "two ways" in t and "mL" not in t, t[:200])
            await g.set_viewport_size({"width": 320, "height": 568}); check("the whole strength can be read on a small phone", await g.evaluate("(() => { const i = document.getElementById('ds-sA'); return i.scrollWidth <= i.clientWidth && document.getElementById('dose-sheet').scrollWidth <= innerWidth; })()")); await g.set_viewport_size({"width": 390, "height": 844})
            await g.fill("#ds-sA", "25000"); t = await txt(".ds-out"); check("typed without the comma it gives the volume", "1.12 mL" in t and "1120" not in t.replace(",", ""), t[:300])
            # a maximum with a comma in the loading dose
            await go("#/infusion", "#inf-drug"); await g.click('[data-inf=view][data-v=load]')
            for k, v in (("amount", "1000"), ("volume", "100"), ("kg", "100"), ("ld", "20"), ("ldMin", "40"), ("ldMax", "1,500")): await g.fill(f"#inf-{k}", v)
            t = await txt("#inf-out"); check("a maximum of 1,500 is never left out in silence", "two ways" in t and "2000" not in t, t)
            await g.fill("#inf-ldMax", "1500"); await g.click("[data-act=inf-confirm]"); t = await txt("#inf-out"); check("typed without the comma it holds the dose", "1500 mg" in t and "Held at the maximum" in t, t)
            check("the loading dose is really worked backwards", "it agrees" in t and await g.evaluate("InfusionCalc.checkLoad({dose:'20',unit:'mg',perKg:true,kg:'100',max:'1500',mix:{amount:'1000',unit:'mg',volume:'100'}},151).ok") is False)
            await go("#/infusion/d/labetalol", "#inf-dose"); await g.fill("#inf-dose", "2"); await g.click("[data-act=inf-confirm]"); check("a time never reads 60 min", " 60 min" not in await g.evaluate("(() => { let s = ''; for (const v of ['1.0004', '0.5001', '2.0001', '3.3334']) { const i = document.getElementById('inf-dose'); i.value = v; i.dispatchEvent(new Event('input', {bubbles: true})); s += document.getElementById('inf-out').innerText; } return s; })()"))
            await go("#/infusion/d/noradrenaline", "#inf-kg"); await g.select_option("[data-k=doseUnit]", "micrograms/min"); await g.fill("#inf-dose", "5"); await g.click("[data-act=inf-confirm]"); check("a range that cannot be checked is said", "Not checked against the drug page" in await txt("#inf-out"))
            await g.fill("#inf-kg", "2"); check("and is checked once the weight is there", "Not checked" not in await txt("#inf-out") and "drug page" in await txt("#inf-out"), await txt("#inf-out"))
            # the small calculators
            async def tool_page(i): await hop("#/drugs/c/" + i, f'[data-tool="{i}"]')
            await tool_page("phenytoin"); await g.fill("#ph-level", "8"); await g.fill("#ph-alb", "10"); t = await txt(".drug-tool-out"); check("phenytoin: albumin 10 is 10 g/L", "26.7 mg/L" in t, t)
            await g.fill("#ph-alb", "2.5"); t = await txt(".drug-tool-out"); check("albumin in g/dL is said", "read as 2.5 g/dL" in t and "13.3 mg/L" in t, t)
            await tool_page("osmolar"); await g.fill("#os-vol", "1,000"); check("1,000 mL is not read as 1 mL", "two ways" in await txt(".drug-tool-out")); await g.fill("#os-vol", "16abc"); check("letters are refused", "numbers only" in await txt(".drug-tool-out"))
            # Reset in a calculator
            sid = await g.evaluate("(async () => { const c = await (await fetch('content/catalog.json')).json(); for (const s of c.scores) { try { const d = await (await fetch('content/scores/' + s.id + '.json')).json(); const i = d.inputDefinitions.find(x => x.type === 'integer'); if (i && i.max - i.min > 20) return [s.id, i.id, i.min]; } catch (e) {} } return null; })()")
            await go("#/calculate/s/" + sid[0], ".stepper"); box = g.locator(f'input[data-input="{sid[1]}"]'); plus = g.locator(f'.stepper[data-step="1"][data-input="{sid[1]}"]')
            await box.fill(str(sid[2] + 5)); await g.click('[data-act=calc-reset]'); await box.fill(str(sid[2] + 5)); await plus.click(); check("after Reset + adds 1", await box.input_value() == str(sid[2] + 6), await box.input_value())
            await g.click('[data-act=calc-reset]'); await g.click(".toast-action"); check("a second Reset can be undone", await box.input_value() == str(sid[2] + 6), await box.input_value()); await plus.click(); check("and + still adds 1", await box.input_value() == str(sid[2] + 7))
            check("no notice while the answers are new", await g.locator("#stale-note").count() == 0)
            await g.evaluate("(() => { const n = Date.now; Date.now = () => n() + 20 * 60000; })()"); await hop("#/home", ".read-card"); await hop("#/calculate/s/" + sid[0], ".stepper"); check("earlier answers are pointed out", "20 min ago" in await txt("#stale-note"))
            await g.click("[data-act=calc-fresh]"); check("Start fresh clears them", await box.input_value() == "" and await g.locator("#stale-note").count() == 0)
            # timers
            await go("#/timers", ".timer-row"); await g.evaluate("void (window.Android = { setTimerMarks: s => { window.__m = s; }, buzz: () => {} })")
            for _ in range(7): await g.locator('[data-act=timer-start][data-p=cpr]').click(); await g.wait_for_timeout(20)
            ts = (await store())["timers"]; check("a seventh timer is refused and the six stay", len(ts) == 6 and "Remove one first" in await txt(".toast") and len({x["id"] for x in ts}) == 6)
            ex = await g.evaluate("Store.exportJSON()"); check("a backup carries no running timer", json.loads(ex)["settings"]["timers"] == [])
            check("vibrations are set", len(await g.evaluate("window.__m")) > 0); g.on("dialog", lambda d: asyncio.ensure_future(d.accept())); await hop("#/settings/data", "[data-act=reset-all]"); await g.click("[data-act=reset-all]"); await g.wait_for_timeout(200)
            check("Reset all settings also clears the vibrations", await g.evaluate("window.__m") == "")
            # names
            await go("#/settings/consent", "[data-act=names-add]"); K = {"savedDoctors": "Drashti Patel", "savedHospitals": "Drishti Eye Hospital"}
            for k, v in K.items(): await g.locator(f'.names-add:has([data-key={k}]) input').fill(v); await g.click(f'[data-act=names-add][data-key={k}]')
            s = await store(); check("Drashti and Drishti keep their names", s["savedDoctors"] == ["Drashti Patel"] and s["savedHospitals"] == ["Drishti Eye Hospital"], str(s["savedDoctors"]))
            check("the title is still taken off", await g.evaluate("['Dr. Shah', 'Dr Shah', 'dr.Shah', 'डॉ. शाह', 'Drew'].map(Consent.cleanDoctor).join('|')") == "Shah|Shah|Shah|शाह|Drew")
            # consent
            await go("#/consent", "#consent-search"); pid = await g.evaluate("(async () => { await Consent.load(p => fetch(p).then(r => r.json())); return Consent.data().procedures[3].id; })()")
            await hop("#/consent/p/" + pid, ".cs-page"); await g.evaluate("document.querySelectorAll('.cs-page details').forEach(d => d.open = true)"); await g.locator(".cs-paper-sec > .cl-h .cl-btn").click(); await g.locator(".cs-refusal-sec > .cl-h .cl-btn").click()
            await g.fill("#csf-patient", "ZZPATIENT"); check("the paper names the doctor in full", "Drashti Patel" in await txt("#cs-preview")); check("the refusal form has the date", await g.locator('.cs-refusal-sec [data-cs-field=cdate]').count() == 1)
            await g.fill('.cs-refusal-sec [data-cs-field=cdate]', "2026-12-31T09:05"); check("one date serves both sheets", "31 Dec 2026" in await txt(".cs-paper-sec .when-v"))
            await g.locator("[data-act=consent-clear]").first.click(); check("Clear the form empties it", await g.input_value("#csf-patient") == "" and "ZZPATIENT" not in await g.locator(".cs-page").inner_text())
            await g.click(".toast-action"); check("with Undo", await g.input_value("#csf-patient") == "ZZPATIENT")
            # documents
            await go("#/documents/t/progress-ward", "[data-vit=bp]"); await g.locator("[data-vit=bp][data-k=a]").press_sequentially("120/80"); check("120/80 typed in one box fills both", [await g.input_value("[data-vit=bp][data-k=a]"), await g.input_value("[data-vit=bp][data-k=b]")] == ["120", "80"])
            await g.fill("[data-vit=temp][data-k=a]", "37,2"); await g.select_option("[data-vit-add]", "urine"); await g.fill("[data-vit=urine][data-k=a]", "1,500"); await g.select_option("[data-vit=urine][data-k=u]", "mL/24 h")
            dr = g.locator(".doc-f", has=g.locator("[data-drains]")); await dr.locator(".chip", has_text="in place").click(); await g.fill('[data-dr="0"][data-k=ml]', "12,5"); t = await g.evaluate("Documents.plain('progress-ward')")
            check("commas in amounts are read rightly", all(x in t for x in ("BP 120/80 mmHg", "Temperature 37.2 °C", "Urine output 1500 mL/24 h", "12.5 mL in 24 h")), t)
            await g.fill('[data-dr="0"][data-k=ml]', "30-40"); check("a range stays a range", "30-40 mL" in await g.evaluate("Documents.plain('progress-ward')"))
            await g.click('[data-doc=view][data-v=edit]'); await g.fill("#doc-text", "# New first heading\nBed:\n" + await g.input_value("#doc-text")); await g.click("[data-act=doc-save]"); t = await g.evaluate("Documents.plain('progress-ward')"); check("what was filled in stays when the template is saved", "BP 120/80 mmHg" in t and "30-40 mL" in t, t[:300])
            # pickers, history, search, Back
            await go("#/settings/pick/priorityScores", "#p-gcs"); check("every switch has its own id", await g.evaluate("(() => { const i = [...document.querySelectorAll('[id]')].map(e => e.id); return i.length === new Set(i).size; })()"))
            tw = g.locator('[data-act=pick][data-id=gcs]'); n = await tw.count(); await tw.nth(n - 1).evaluate("e => e.click()"); on = await tw.evaluate_all("l => l.every(e => e.checked)"); await tw.nth(0).evaluate("e => e.click()"); off = await tw.evaluate_all("l => l.some(e => e.checked)"); check("a score listed twice moves as one", n > 1 and on and not off and "gcs" not in (await store())["priorityScores"])
            eid = await g.evaluate("(async () => { await Exam.load(p => fetch(p).then(r => r.json())); return Exam.data().topics[0].id; })()"); await hop("#/exam/t/" + eid, ".art"); check("exam pages are in Recents", ("e:" + eid) in [x["id"] for x in (await store())["recentRefs"]])
            await g.evaluate("Store.update(x => { x.recentCalc = []; x.recentGuide = []; x.recentConsent = []; return x; })"); await hop("#/settings/data", '[data-act=clear-recent][data-key=all]'); check("Clear all history works when only pages were opened", await g.is_enabled('[data-act=clear-recent][data-key=all]') and await g.is_enabled('[data-act=clear-recent][data-key=recentRefs]'))
            await go("#/home", "#search"); await g.fill("#search", "mannitol"); await g.wait_for_timeout(1500)
            for q, want in (("discharge", "Discharge summary"), ("timer", "Timers"), ("lama", "Consent forms"), ("clexane", "Enoxaparin"), ("ecosprin", "Aspirin")):
                await g.fill("#search", q); await g.wait_for_timeout(700); check(f"search: {q}", want in await txt("#search-results .card-list"), (await txt("#search-results"))[:120])
            await g.evaluate("(() => { const d = document.createElement('div'); d.className = 'crop-modal'; document.body.appendChild(d); })()"); await g.evaluate("window.handleBack()"); check("Back closes the letterhead cropper first", await g.locator(".crop-modal").count() == 0 and "#/home" in g.url)
            check("no script errors", not errs, str(errs[:3])); await b.close()
    finally: srv.terminate()
    print(f"{sum(R)}/{len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
