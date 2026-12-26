"""Phase 7 — Guide experience: structure, navigation, related-score links (all clicked), search, hierarchy."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8770; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
CAT = json.load(open(os.path.join(ROOT, "content", "catalog.json"))); BY = {s["id"]: s for s in CAT["scores"]}
IMPL = [s["id"] for s in CAT["scores"] if s["status"] == "implemented"]; REVIEW = []   # v0.10: under-review entries are no longer in the active catalogue
WITHHELD = [w["id"] for w in CAT.get("withheld", [])]
ORDER = ["Overview", "Purpose", "Intended population", "When to use", "Calculation", "Interpretation", "Clinical context", "Limitations", "Confounders",
         "Common mistakes", "What it does not tell you", "Related scores", "Version", "Sources"]

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await (await b.new_context(reduced_motion="reduce", viewport={"width": 412, "height": 915}, device_scale_factor=2)).new_page()
            errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(U); await pg.wait_for_selector(".bottomnav")
            hashof = lambda: pg.evaluate("location.hash")
            async def open_guide(sid): await pg.goto(U + f"#/guide/s/{sid}"); await pg.wait_for_selector("#g-sources", state="attached")

            # ---------- 1. structure, hierarchy, limitations prominence: every implemented guide ----------
            bad_order, bad_lims, long_paras, missing_parts = [], [], [], []
            for sid in IMPL:
                await open_guide(sid)
                titles = await pg.locator(".guide-body details.acc > summary .acc-t").evaluate_all("es => es.map(e => e.textContent.trim())")
                if titles != ORDER: bad_order.append(sid)
                kw = await pg.locator("#g-overview [data-block=key-warnings] .insight-card, #g-overview [data-block=key-warnings] .alert-chip").count()
                if kw < 1: bad_lims.append(sid)
                longest = await pg.evaluate("Math.max(...[...document.querySelectorAll('.guide-body p')].map(p => p.textContent.length))")
                if longest > 420: long_paras.append(f"{sid}:{longest}")
                parts = await pg.evaluate("""({ facts: !!document.querySelector('#g-overview table.g-facts'), box: document.querySelectorAll('.guide-body .g-box').length,
                    tables: document.querySelectorAll('#g-calculation table.breakdown').length, steps: document.querySelectorAll('#g-calculation .g-steps li').length,
                    lim: document.querySelectorAll('#g-limitations .insight-card').length, conf: document.querySelectorAll('#g-confounders .insight-card').length,
                    states: document.querySelectorAll('#g-interpretation .state-card').length, warn: document.querySelectorAll('#g-mistakes .insight-card').length })""")
                if not (parts["facts"] and parts["box"] >= 2 and parts["tables"] >= 1 and parts["steps"] >= 1 and parts["lim"] >= 2 and parts["conf"] >= 1 and parts["states"] >= 1 and parts["warn"] >= 1):
                    missing_parts.append(f"{sid}:{parts}")
            check(f"all {len(IMPL)} guides: 14 sections in the Phase 7 order, as folding sections", not bad_order, str(bad_order))
            check("all guides: limitations surfaced in Overview (key warnings) and full section at position 8 of 14", not bad_lims and ORDER.index("Limitations") == 7, str(bad_lims))
            check("all guides: no paragraph over 420 characters", not long_paras, str(long_paras[:5]))
            check("all guides: fact table, highlight boxes, component tables, numbered steps, limitation/confounder/state/warning cards", not missing_parts, str(missing_parts[:2]))
            await open_guide("gcs")
            await pg.click("#g-overview [data-block=key-warnings] .g-jump"); await pg.wait_for_timeout(200)
            in_view = await pg.evaluate("(() => { const r = document.querySelector('#g-limitations').getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight / 2; })()")
            check("'See all limitations' opens the Limitations section and scrolls to it", in_view and await pg.evaluate("document.querySelector('#g-limitations').open"))
            await pg.goto(U + "#/guide"); await pg.wait_for_timeout(100); await open_guide("gcs")   # a fresh visit (same-hash goto is a no-op)
            vis = await pg.locator(".guide-body details.acc[open]").evaluate_all("es => es.map(e => e.id)")
            check("a guide opens with only Overview unfolded", vis == ["g-overview"], str(vis))
            await pg.click("#g-calculation > summary"); await pg.wait_for_timeout(50)
            check("tapping a section heading unfolds it", await pg.evaluate("document.querySelector('#g-calculation').open"))
            await pg.click(".guide-body [data-act=acc-all]"); await pg.wait_for_timeout(50)
            check("Expand all unfolds all 14 sections", await pg.locator(".guide-body details.acc[open]").count() == 14)
            await pg.click(".guide-body [data-act=acc-all]"); await pg.wait_for_timeout(50)
            await open_guide("sins"); await pg.goto(U + "#/guide/s/gcs"); await pg.wait_for_selector("#g-sources", state="attached")
            vis = await pg.locator(".guide-body details.acc[open]").evaluate_all("es => es.map(e => e.id)")
            check("opening a guide afresh starts with only Overview unfolded again", vis == ["g-overview"], str(vis))
            await pg.screenshot(path=f"{SHOTS}/p7_gcs_limitations.png")

            # ---------- 2. top and bottom navigation on every guide ----------
            top_bad, bottom_bad = [], []
            for sid in IMPL + REVIEW:
                await open_guide(sid)
                await pg.click('.ptabs a:has-text("Calculate")'); await pg.wait_for_timeout(60)
                if await hashof() != f"#/calculate/s/{sid}": top_bad.append(sid)
                await open_guide(sid)
                await pg.click("[data-block=guide-nav-bottom] .btn-primary"); await pg.wait_for_timeout(60)
                if await hashof() != f"#/calculate/s/{sid}": bottom_bad.append(sid)
            check(f"top 'Calculate' works on all {len(IMPL) + len(REVIEW)} guides", not top_bad, str(top_bad))
            check(f"bottom 'Calculate this score' works on all {len(IMPL) + len(REVIEW)} guides", not bottom_bad, str(bottom_bad))
            await open_guide("nihss"); await pg.click('.jumpbar .jump[data-jump="g-related"]'); await pg.wait_for_timeout(200)
            check("'Related scores' in the jump bar opens and jumps to Related", await pg.evaluate("document.querySelector('#g-related').getBoundingClientRect().top < innerHeight / 2"))

            # ---------- 3. spec examples ----------
            async def related_ids(sid):
                await open_guide(sid); return await pg.evaluate("[...new Set([...document.querySelectorAll('#g-related [data-related]')].map(e => e.dataset.related))]")
            r = await related_ids("gcs"); check("GCS → GCS-P, GOSE (no withheld scores linked)", all(x in r for x in ["gcsp", "gose"]) and not set(r) & set(WITHHELD), str(r))
            r = await related_ids("wfns"); check("SAH → Hunt & Hess, Modified Fisher, Fisher (from WFNS)", all(x in r for x in ["hunthess", "mfisher", "fisher"]), str(r))
            check("SAH cluster card present", await pg.locator("#g-related [data-cluster=sah]").count() == 1)
            r = await related_ids("sins"); check("Spinal metastases → Tokuhashi, Tomita, KPS (from SINS)", all(x in r for x in ["rtokuhashi", "tomita", "kps"]), str(r))
            r = await related_ids("nihss"); check("Stroke → ASPECTS, mRS (from NIHSS)", all(x in r for x in ["aspects", "mrs"]), str(r))
            await pg.screenshot(path=f"{SHOTS}/p7_nihss_related.png")

            # ---------- 4. click EVERY related link in EVERY guide, and back ----------
            clicked, failures, back_fail = 0, [], []
            for sid in IMPL + REVIEW:
                await open_guide(sid)
                targets = await pg.evaluate("""[...document.querySelectorAll('#g-related [data-related]')].flatMap(row => {
                    const id = row.dataset.related, out = [{ id, kind: 'guide', sel: '[data-related=\"' + id + '\"] a.open' }];
                    if (row.querySelector('a.alt-view')) out.push({ id, kind: 'calculate', sel: '[data-related=\"' + id + '\"] a.alt-view' });
                    return out; })""")
                seen = set()
                for t in targets:
                    key = (t["id"], t["kind"])
                    if key in seen: continue
                    seen.add(key)
                    await open_guide(sid); await pg.evaluate("document.querySelector('#g-related').open = true")
                    await pg.locator("#g-related " + t["sel"]).first.click()
                    want = BY[t["id"]]["abbreviation"]
                    try: await pg.wait_for_function("w => { const a = document.querySelector('.detail-head .abbr'); return a && a.textContent.trim() === w; }", arg=want, timeout=3000)
                    except Exception: pass
                    h = await hashof(); head = await pg.locator(".detail-head .abbr").inner_text()
                    ok = h == f"#/{t['kind']}/s/{t['id']}" and head.strip() == BY[t["id"]]["abbreviation"] and await pg.locator(".error-state").count() == 0
                    if not ok: failures.append(f"{sid}→{t['id']}({t['kind']}) got {h} '{head}'")
                    clicked += 1
                    await pg.evaluate("window.handleBack()"); await pg.wait_for_timeout(80)
                    if await hashof() != f"#/guide/s/{sid}": back_fail.append(f"{sid}←{t['id']}")
            check(f"every related link opens the right score ({clicked} links clicked across {len(IMPL) + len(REVIEW)} guides)", not failures and clicked > 150, str(failures[:4]))
            check("Back from each related score returns to the originating guide", not back_fail, str(back_fail[:4]))
            await open_guide("gcs")
            check("no related links to withheld scores", await pg.locator(",".join(f'#g-related [data-related="{w}"]' for w in WITHHELD)).count() == 0)
            await pg.goto(U + "#/guide/s/four"); await pg.wait_for_selector("main")
            check("withheld score is not reachable (FOUR → not found)", await pg.locator(".error-state").count() == 1)

            # ---------- 5. Guide search ----------
            async def gsearch(q):
                # v0.30: Guide search lists every kind; scores sit in #results, 5 shown until "Show all"
                await pg.goto(U + "#/guide"); await pg.wait_for_selector("#search"); await pg.fill("#search", q); await pg.wait_for_timeout(60)
                more = pg.locator('#results [data-act="search-more"]')
                if await more.count(): await more.click(); await pg.wait_for_timeout(30)
                return [t.split("\n")[0].replace("Calculator", "").strip() for t in await pg.locator("#results .score-card .title").all_inner_texts()]
            r = await gsearch("SAH"); check("'SAH' surfaces the Ottawa SAH Rule (name match), then Hunt & Hess, WFNS, Fisher, Modified Fisher", r[0] == "Ottawa SAH Rule" and sorted(r[1:5]) == sorted(["Hunt & Hess", "WFNS", "Fisher", "mFisher"]), str(r))
            await pg.screenshot(path=f"{SHOTS}/p7_search_sah.png")
            check("search shows why a result matched", await pg.locator("#results .sub:has-text('matched')").count() >= 1)
            r = await gsearch("gcs"); check("abbreviation search (GCS first)", r[0] == "GCS", str(r))
            r = await gsearch("Rankin"); check("name search (Rankin → mRS)", r[:1] == ["mRS"], str(r))
            r = await gsearch("subarachnoid"); check("category search (subarachnoid)", set(["Hunt & Hess", "WFNS", "Fisher", "mFisher"]) <= set(r), str(r))
            r = await gsearch("radiation oncology"); check("specialty search (radiation oncology)", "SINS" in r and "KPS" in r, str(r))
            r = await gsearch("lvo"); check("keyword search (LVO → RACE, LAMS, FAST-ED)", {"RACE", "LAMS", "FAST-ED"} <= set(r), str(r))
            r = await gsearch("spinal metastasis"); check("keyword search (spinal metastasis → SINS, Tokuhashi, Tomita)", {"SINS", "Revised Tokuhashi", "Tomita"} <= set(r), str(r))
            r = await gsearch("hemorrhage"); r2 = await gsearch("haemorrhage"); check("spelling variants (hemorrhage / haemorrhage) both find ICH", "ICH Score" in r and "ICH Score" in r2)
            r = await gsearch("tia"); check("keyword search (TIA → ABCD²)", "ABCD²" in r, str(r))
            await pg.locator("#results .score-card a.open").first.click(); await pg.wait_for_selector("#g-sources", state="attached")
            check("search result opens the guide", (await hashof()).startswith("#/guide/s/"))

            # ---------- 6. layouts ----------
            for name, vp, scheme in [("small", {"width": 320, "height": 640}, "light"), ("tablet", {"width": 1280, "height": 900}, "dark")]:
                c = await b.new_context(viewport=vp, device_scale_factor=2 if name == "small" else 1, color_scheme=scheme); q = await c.new_page()
                for sid in ["gcs", "iss", "sins"]:
                    await q.goto(U + f"#/guide/s/{sid}"); await q.wait_for_selector("#g-sources", state="attached")
                    if not await q.evaluate("document.documentElement.scrollWidth <= innerWidth"): check(f"{name}: {sid} guide overflows", False)
                check(f"{name}: guides fit without horizontal scroll", True)
                await q.goto(U + "#/guide/s/sins"); await q.wait_for_selector("#g-sources", state="attached"); await q.screenshot(path=f"{SHOTS}/p7_{name}_sins.png")
                await q.goto(U + "#/guide/s/iss"); await q.wait_for_selector("#g-sources", state="attached"); await q.evaluate("document.querySelector('#g-calculation').open = true"); await q.locator("#g-calculation").screenshot(path=f"{SHOTS}/p7_{name}_iss_calc.png")
                await c.close()
            check("no JS errors", not errs, errs[:3])
            await b.close()
    finally: srv.terminate()
    f = [n for n, ok in results if not ok]; print(f"\n{len(results) - len(f)} passed, {len(f)} failed" + (": " + "; ".join(f) if f else "")); sys.exit(1 if f else 0)
asyncio.run(main())
