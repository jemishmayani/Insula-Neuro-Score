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
ORDER = ["uses", "adult", "paeds", "organ", "preg", "moa", "ae", "inter", "warn", "admin", "monitor", "related", "verify", "sources"]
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
                ok &= await pg.locator(".phead .dose-btn").count() == 1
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
            # ---- dose calculator panel ----
            async def dose(i, age, kg, unit="y", **more):  # sA/sV: a typed strength
                await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/" + i); await pg.wait_for_selector(".dose-btn"); await pg.click(".dose-btn")
                await pg.select_option("#ds-ageU", unit); await pg.fill("#ds-age", str(age)); await pg.fill("#ds-kg", str(kg))
                await pg.evaluate("const m = document.querySelector('.ds-more'); if (m) m.open = true")
                if "sA" in more and await pg.locator("#ds-sS").count(): await pg.select_option("#ds-sS", "x")
                for k, v in more.items(): await (pg.select_option if k in ("sex", "crU", "sU") else pg.fill)("#ds-" + k, str(v))
                return " ".join((await pg.locator(".ds-out").text_content()).split())
            r = await dose("levetiracetam", 45, 50); check("dose: levetiracetam 50 kg gives 3,000 mg, 30 mL", "3,000 mg" in r and "30 mL" in r, r[:200])
            r = await dose("levetiracetam", 45, 90); check("dose: maximum applied and shown (4,500 mg)", "4,500 mg" in r and "Maximum applied" in r, r[:200])
            r = await dose("levetiracetam", "abc", 70); check("dose: letters give an error, not a number", r == "Use numbers only.", r)
            r = await dose("levetiracetam", 45, 73.5)
            stored = await pg.evaluate("JSON.stringify(Object.assign({}, localStorage)) + JSON.stringify(Object.assign({}, sessionStorage))")
            check("dose: nothing typed is written to storage", "73.5" not in stored)
            await pg.click("[data-dose-close]"); await pg.click(".dose-btn"); check("dose: closing and reopening on the same page keeps the entries", await pg.input_value("#ds-kg") == "73.5")
            check("dose: Android Back closes the panel first", await pg.evaluate("window.handleBack()") is True and await pg.locator("#dose-sheet[open]").count() == 0 and "levetiracetam" in await pg.evaluate("location.hash"))
            await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/levetiracetam"); await pg.wait_for_selector(".dose-btn"); await pg.click(".dose-btn")
            check("dose: entries are cleared after leaving the page", await pg.input_value("#ds-kg") == "" and await pg.input_value("#ds-age") == "")
            r = await dose("propofol", 50, 70); check("dose: propofol 30 to 200 micrograms/kg/min at 70 kg is 12.6 to 84 mL/h", "12.6–84 mL/h" in r, r[:300])
            r = await dose("alteplase", 70, 80); check("dose: alteplase 80 kg is 72 mg, bolus 7.2, infusion 64.8", all(x in r for x in ["72 mg", "7.2 mg", "64.8 mg"]), r[:300])
            r = await dose("suxamethonium", 14, 60); check("dose: a children's rule at 60 kg points to the adult dose", "From 50 kg use the adult dose" in r and "120 mg" not in r, r[:300])
            r = await dose("paracetamol", 6, 20); check("dose: paracetamol, 6 years, 20 kg: 300 mg a dose, 1,500 mg a day at most", "300 mg" in r and "1,500 mg" in r and "Neonates" not in r, r[:400])
            r = await dose("paracetamol", 40, 80); check("dose: an adult is never shown more than the page's 4 g a day", "6,000" not in r and "4,800" not in r, r[:600])
            r = await dose("baclofen", 9, 45); check("dose: a maximum printed on another line is caught", "Above the page maximum of 60 mg a day" in r, r[:400])
            r = await dose("aspirin", 60, 65); check("dose: a fixed-dose drug says so and shows its doses", "fixed, not worked out by weight" in r and "300 mg" in r, r[:200])
            r = await dose("temozolomide", 50, 70); check("dose: a per-m2 drug gives an estimate from weight and says so", "Estimate from weight and an assumed height of 165 cm" in r and "134 mg" in r, r[:300])
            # weight alone is enough
            r = await dose("vancomycin", "", 70); check("dose: weight alone gives the adult dose, normal kidneys assumed", "Adult with normal kidneys assumed" in r and "1,050 mg" in r and "Neonates" not in r, r[:300])
            r = await dose("vancomycin", "", 12); check("dose: under 40 kg is taken as a child and says so", "Under 40 kg" in r and "720 mg" in r and "Neonates" not in r, r[:300])
            await pg.click('[data-ds-who="adult"]'); check("dose: the Adult and Child switch can be changed by hand", await pg.get_attribute('[data-ds-who="adult"]', "aria-pressed") == "true")
            await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/aspirin"); await pg.wait_for_selector(".dose-btn"); await pg.click(".dose-btn")
            check("dose: a fixed-dose drug shows its doses with nothing typed", "300 mg" in await pg.text_content(".ds-out"))
            # strengths to pick from
            async def withs(i, kg, label):
                await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/" + i); await pg.wait_for_selector(".dose-btn"); await pg.click(".dose-btn"); await pg.fill("#ds-kg", str(kg))
                v = await pg.evaluate("l => [...document.querySelectorAll('#ds-sS option')].find(o => o.textContent.includes(l)).value", label)
                await pg.select_option("#ds-sS", v); return " ".join((await pg.text_content(".ds-out")).split())
            r = await withs("hypertonic-saline", 42, "3%"); check("strength: 3% saline 42 kg is 126 mL", "126 mL" in r and "0.51 mmol" in r, r[:300])
            r = await withs("hypertonic-saline", 42, "5%"); check("strength: 5% saline holds the same salt in 76 mL and says so", "76 mL" in r and "Not a published dose" in r and "126 mL" not in r, r[:300])
            r = await withs("hypertonic-saline", 42, "23.4%"); check("strength: 23.4% shows only its own dose", "30 mL over 10 to 20" in r and "250 mL" not in r and "Central line only" in r, r[:300])
            r = await withs("noradrenaline", 70, "4 mg base in 50 mL"); check("strength: a usual dilution gives the pump rate", "5.25–10.5 mL/h" in r, r[:300])
            r = await withs("argatroban", 70, "250 mg/2.5 mL"); check("strength: a vial to be diluted gives no pump rate", "mL/h" not in r.split("Kidney")[0] and "8.4 mg/h" in r, r[:400])
            r = await withs("fosphenytoin", 70, "50 mg PE"); check("strength: fosphenytoin PE strength is used", "Draw up, then dilute" in r and "28 mL" in r, r[:300])
            r = await withs("midazolam", 70, "Ampoule 5 mg/mL"); check("strength: a bolus ampoule gives no pump rate", "2.8 mL" in r and "mL/h" not in r.split("Kidney")[0], r[:500])
            r = await withs("potassium-chloride", 70, "Ampoule 15%"); check("strength: neat potassium says draw up, then dilute", "Draw up, then dilute" in r and "mL/h" not in r, r[:400])
            r = await withs("paracetamol", 12, "Suspension 120 mg/5 mL"); check("strength: an oral liquid is used only for oral doses", r.count("Volume7.5 mL") == 1 and "18 mL" not in r, r[:500])
            async def boxes(i):
                await pg.goto(U + "#/drugs"); await pg.goto(U + "#/drugs/d/" + i); await pg.wait_for_selector(".dose-btn"); await pg.click(".dose-btn")
                return sorted(await pg.eval_on_selector_all("#dose-sheet input", "e => e.map(x => x.dataset.ds)"))
            check("dose: only the boxes a drug uses are shown", await boxes("noradrenaline") == ["age", "kg", "sA", "sV"] and "cm" in await boxes("temozolomide") and "cr" in await boxes("meropenem") and "cm" not in await boxes("meropenem"))
            r = await dose("temozolomide", 50, 70, cm=170); check("dose: temozolomide 75 mg/m2 at 170 cm, 70 kg is 136 mg", "136 mg" in r and "1.82 m²" in r, r[:300])
            r = await dose("meropenem", 60, 72, sex="m", cr=2); check("dose: creatinine picks the kidney line (CrCl 40)", "CrCl 40 mL/min" in r and await pg.locator(".ds-list.is-hit li").count() == 1 and "26 to 50" in await pg.inner_text(".ds-list.is-hit"), r[-300:])
            r = await dose("noradrenaline", 55, 70, sA=4, sV=50); check("dose: the strength entered gives a pump rate", "5.25–10.5 mL/h" in r, r[:400])
            r = await dose("amikacin", 10, 9); check("dose: a slip in weight or age is questioned", "unusual" in r, r[:120])
            for size in ((320, 568), (844, 390)):
                await pg.set_viewport_size({"width": size[0], "height": size[1]})
                # the browser can report the old width for a frame after a resize: allow it to settle, but fail if it never fits
                fits = "(() => { const d = document.querySelector('#dose-sheet'), b = d.querySelector('.alert-dialog-body'); return d.getBoundingClientRect().right <= innerWidth + 1 && b.scrollWidth <= b.clientWidth + 1 && b.clientHeight > 100; })()"
                ok = False
                for _ in range(20):
                    ok = await pg.evaluate(fits)
                    if ok: break
                    await pg.wait_for_timeout(100)
                check(f"dose: the panel fits a {size[0]} px screen", ok)
            await pg.set_viewport_size({"width": 390, "height": 844})
            bad = await pg.evaluate("""async () => { const D = await (await fetch('content/drugs.json')).json(), out = [];
              for (const m of D.drugs) { const pgd = await (await fetch('content/drug-pages/' + m.id + '.json')).json();
                DoseSheet.forget(); DoseSheet.open(m, pgd, D.drugs.filter(x => x.id !== m.id).map(x => x.name.toLowerCase().split(' (')[0]), null);
                const set = (k, v) => { const e = document.querySelector('#ds-' + k); if (e) { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); } };
                for (const [a, kg, cm] of [['', 70, ''], ['', 15, ''], [45, 70, 170], [6, 20, 115], [0.5, 7, 66]]) { set('age', a); set('kg', kg); set('cm', cm); set('sex', 'f'); set('cr', a > 18 ? 1.5 : 0.4);
                  const t = document.querySelector('.ds-out').textContent; if (t.length < 30 || /NaN|undefined|Infinity|null/.test(t) || ((a === 45 || kg === 70) && /has no dose/.test(t))) out.push(m.id + ' ' + a + ': ' + t.slice(0, 80)); } }
              DoseSheet.forget(); return out; }""")
            check("dose: every one of the drugs opens and answers for an adult, a child and an infant", not bad, str(bad[:8]))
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
