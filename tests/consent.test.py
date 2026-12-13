"""v0.13 Consent guide: sub-specialties → procedures → procedure page in every language, paper pattern, search, navigation."""
import asyncio, json, os, re, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "assets"); SHOTS = os.path.join(os.path.dirname(__file__), "shots")
os.makedirs(SHOTS, exist_ok=True); PORT = 8773; U = f"http://localhost:{PORT}/index.html"; results = []
def check(n, c, info=""): results.append((n, bool(c))); print(("PASS " if c else "FAIL ") + n + (f"  [{info}]" if info and not c else ""))
D = json.load(open(os.path.join(ROOT, "content", "consent.json"), encoding="utf-8"))
LANGS = [l["code"] for l in D["languages"]]
NAMES = ["Katkar", "Bhasme", "Bhanage", "Akshay", "Anish", "Pratima", "Lazaro", "Mahtani", "Neelam"]

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); ctx = await b.new_context(viewport={"width": 392, "height": 860}); pg = await ctx.new_page()
            errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            h = lambda: pg.evaluate("location.hash")
            await pg.goto(U); await pg.wait_for_selector(".bottomnav")
            # ---- root ----
            await pg.click('.bottomnav a[data-tab="consent"]'); await pg.wait_for_selector("#specialties .category-card")
            check("Consent tab opens the consent root", await h() == "#/consent")
            cards = await pg.locator("#specialties .category-card").count()
            check(f"all {len(D['specialties'])} sub-specialties listed", cards == len(D["specialties"]), str(cards))
            check("counts say 'procedures'", "procedure" in await pg.locator("#specialties .category-card").first.inner_text())
            check("language picker shows every registered language", await pg.locator('[data-act="consent-lang"]').count() == len(LANGS))
            # ---- every sub-specialty lists its procedures, every procedure opens ----
            missing = []
            for s in D["specialties"]:
                await pg.goto(U + f"#/consent/c/{s['id']}"); await pg.wait_for_selector(".cs-row")
                n = await pg.locator(".cs-row").count(); exp = len([x for x in D["procedures"] if x["specialty"] == s["id"]])
                if n != exp: missing.append((s["id"], n, exp))
            check("each sub-specialty lists all its procedures", not missing, str(missing))
            await pg.goto(U + "#/consent/c/critical"); await pg.wait_for_selector(".cs-row")
            crit = await pg.locator(".cs-row a").evaluate_all("els => els.map(e => e.getAttribute('href').split('/').pop())")
            need = ["lumbar-puncture", "central-line", "arterial-line", "urinary-catheter", "intubation", "tracheostomy"]
            check("Critical care lists LP, central line, arterial line, urinary catheter, intubation, tracheostomy", all(n in crit for n in need), str(crit))
            await pg.goto(U + "#/consent/c/spine"); await pg.wait_for_selector(".cs-row")
            await pg.locator(".cs-row a").first.click(); await pg.wait_for_selector(".cs-risks")
            check("tapping a procedure opens its page", (await h()).startswith("#/consent/p/"))
            await pg.click('.appbar [data-act="back"]'); await pg.wait_for_selector(".cs-row")
            check("back returns to the sub-specialty list", await h() == "#/consent/c/spine")
            await pg.goto(U + "#/consent/c/skullbase"); await pg.wait_for_selector(".cs-row")
            order = await pg.locator(".cs-row a").evaluate_all("els => els.map(e => e.getAttribute('href').split('/').pop())")
            check("related variants listed together (retrosigmoid next to translabyrinthine)", abs(order.index("cpa-tumour") - order.index("translab")) == 1, str(order))
            check("sub-specialty list has group headings", await pg.locator(".group-h").count() >= 2)
            await pg.goto(U + "#/consent/p/cpa-tumour"); await pg.wait_for_selector(".cs-risks")
            check("procedure page links its related procedures", await pg.locator('.cs-related a[href="#/consent/p/translab"]').count() == 1)
            # ---- every procedure × every language ----
            bad = []
            for proc in D["procedures"]:
                await pg.goto(U + f"#/consent/p/{proc['id']}"); await pg.wait_for_selector(".cs-risks")
                for lc in LANGS:
                    await pg.click(f'[data-act="consent-lang"][data-value="{lc}"]'); await pg.wait_for_selector(f'[data-act="consent-lang"][data-value="{lc}"][aria-pressed="true"]')
                    n = await pg.locator(".cs-risk").count()
                    natives = await pg.locator(f'.cs-risk .cs-native[lang="{lc}"]').count()
                    paper = await pg.locator(".cs-paper").inner_text()
                    if n != len(proc["risks"]) or natives != n: bad.append((proc["id"], lc, "risks", n, natives))
                    if re.search(r"\{\w+\}", paper): bad.append((proc["id"], lc, "unfilled placeholder"))
                    if lc != "en" and await pg.locator("#cs-review .banner").count() != 1: bad.append((proc["id"], lc, "no review note"))
                    if lc == "en" and await pg.locator("#cs-review .banner").count(): bad.append((proc["id"], lc, "review note in English"))
            check(f"{len(D['procedures'])} procedures × {len(LANGS)} languages: every complication shown in the chosen language, paper pattern complete", not bad, str(bad[:5]))
            # ---- no source labelling, uniform list ----
            await pg.goto(U + "#/consent/p/pf-tumour"); await pg.wait_for_selector(".cs-risks")
            txt = await pg.locator("#main").inner_text()
            check("no 'Added' / 'Draft' / origin labels on items", not re.search(r"\bAdded\b|\bDraft\b|Recommended addition|From your drafts", txt))
            check("no sources shown in the consent section", not re.search(r"Sources?:|department's consent drafts|reference hospital|hospital form", txt, re.I))
            await pg.goto(U + "#/consent/p/lumbar-fusion"); await pg.wait_for_selector(".cs-risks")
            await pg.click('[data-act="consent-lang"][data-value="en"]')
            en = await pg.locator(".cs-risks").first.inner_text() + await pg.locator(".cs-risks").last.inner_text()
            check("clinical terms in brackets (re-surgery, wound dehiscence, DVT / PE, pneumonia / atelectasis)", all(k in en for k in ["(re-surgery)", "(wound dehiscence)", "(deep vein thrombosis, DVT)", "(pulmonary embolism, PE)", "(pneumonia)", "(atelectasis)"]), en[:200])
            # ---- paper pattern ----
            await pg.goto(U + "#/consent/p/pf-tumour"); await pg.wait_for_selector(".cs-risks")
            await pg.click('[data-act="consent-lang"][data-value="mr"]')
            sec = pg.locator(".cs-paper-sec .cl-btn")
            check("'How to put this on paper' is at the end and starts closed", await sec.get_attribute("aria-expanded") == "false" and
                  await pg.evaluate("(() => { const s = [...document.querySelectorAll('.cs-stack > .collapsible')]; return s[s.length-1].classList.contains('cs-paper-sec'); })()"))
            await sec.click(); await pg.wait_for_timeout(350)
            check("paper pattern opens from its heading", await sec.get_attribute("aria-expanded") == "true" and await pg.locator(".cs-paper").is_visible())
            ph = await pg.locator(".cs-paper .cs-ph").all_inner_texts()
            check("placeholders shown in the chosen language (Marathi)", "पेशंटचे नाव" in ph and "डॉक्टरांचे नाव" in ph, str(ph[:4]))
            rows = await pg.locator(".cs-sign-row").count(); check("signature block by default: patient, 2 relatives, witness, doctor", rows == 5, str(rows))
            dx = await pg.input_value("#csf-dx")
            check("diagnosis prefilled in the chosen language (Marathi) and editable", "ट्यूमर" in dx or "गाठ" in dx, dx)
            await pg.fill("#csf-doctor", "Dr Test Doctor"); await pg.fill("#csf-patient", "Sample Patient"); await pg.fill("#csf-side", "Left")
            await pg.fill("#csf-dx", "संपादित निदान")
            prev = await pg.locator("#cs-preview").inner_text()
            check("preview shows typed details and edited diagnosis; 'Dr' not doubled", "Sample Patient" in prev and "संपादित निदान" in prev and "Test Doctor" in prev and "Dr Test" not in prev and "(Left)" in prev)
            await pg.select_option('[data-cs-field="pprefix"]', "mrs")
            prev = await pg.locator("#cs-preview").inner_text()
            sig = await pg.locator(".cs-sign").inner_text()
            check("patient title (Mrs. → श्रीमती) in the text and the patient signature; doctor 'डॉ.' kept in the doctor signature",
                  "श्रीमती Sample Patient" in prev and "श्रीमती" in sig and "डॉ.Test Doctor" in sig.replace(" ", "").replace("\n", "") or ("डॉ." in sig and "Test Doctor" in sig), sig[-200:])
            await pg.click('[data-act="consent-signer"][data-value="relatives"]')
            prev = await pg.locator("#cs-preview").inner_text()
            check("'Relatives' signing resolves 'मला / आम्हाला' to 'आम्हाला' and drops the patient signature", "मला / आम्हाला" not in prev and "आम्हाला" in prev and await pg.locator(".cs-sign-row").count() == 4)
            await pg.check('[data-cs-toggle="interpreter"]'); await pg.fill("#csf-iname", "Interp Name")
            check("interpreter toggle adds the interpreter line and signature", "Interp Name" in await pg.locator("#cs-preview").inner_text() and await pg.locator(".cs-sign-row").count() == 5)
            await pg.uncheck('[data-cs-toggle="blood"]')
            check("blood transfusion line can be removed", "रक्त देण्याची गरज" not in await pg.locator("#cs-preview").inner_text())
            await pg.click('[data-cs-reset="dx"]')
            check("'Use suggested text' restores the suggested diagnosis", await pg.input_value("#csf-dx") == dx)
            await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
            await pg.click('[data-act="consent-copy"]'); await pg.wait_for_timeout(200)
            clip = await pg.evaluate("navigator.clipboard.readText()")
            check("Copy text gives the Marathi pattern with the typed details, titles and the full risk list",
                  "शस्त्रक्रियेसाठी संमतीपत्र" in clip and "डॉ. Test Doctor" in clip and "Sample Patient" in clip and "Interp Name" in clip and "[डॉक्टरांचे नाव]" not in clip and clip.count("\n") > 30)
            stored = await pg.evaluate("localStorage.getItem('ins.store.v3') || ''")
            check("typed names are never written to device storage", "Sample Patient" not in stored and "Test Doctor" not in stored)
            await pg.goto(U + "#/consent/p/vp-shunt"); await pg.wait_for_selector(".cs-risks")
            await pg.click('[data-act="consent-lang"][data-value="hi"]'); await pg.click('.cs-paper-sec .cl-btn'); await pg.wait_for_timeout(350)
            hdx = await pg.input_value("#csf-dx")
            check("Hindi diagnosis written in everyday Hindi (दिमाग), not a word-for-word translation", "दिमाग में पानी" in hdx and "मस्तिष्क" not in hdx, hdx)
            await pg.click('[data-act="consent-lang"][data-value="mr"]')
            # ---- language remembered ----
            await pg.goto(U + "#/consent/p/evd"); await pg.wait_for_selector(".cs-risks")
            check("chosen language is remembered across procedures", await pg.locator('[data-act="consent-lang"][data-value="mr"][aria-pressed="true"]').count() == 1)
            await pg.reload(); await pg.wait_for_selector(".cs-risks")
            check("chosen language survives a restart", await pg.locator('[data-act="consent-lang"][data-value="mr"][aria-pressed="true"]').count() == 1)
            # ---- collapsible state and checklist ----
            await pg.goto(U + "#/consent/checklist"); await pg.wait_for_selector(".cs-bullets")
            check("checklist page lists all sections", await pg.locator(".cs-check").count() == len(D["checklist"]))
            # ---- search ----
            await pg.goto(U + "#/consent"); await pg.wait_for_selector("#consent-search")
            for q, exp in [("acdf", "acdf"), ("burr", "burr-hole-sdh"), ("moyamoya", "moyamoya-edas"), ("trach", "tracheostomy")]:
                await pg.fill("#consent-search", q); await pg.wait_for_timeout(100)
                hrefs = await pg.locator("#search-results .cs-row a").evaluate_all("els => els.map(e => e.getAttribute('href'))")
                check(f"search '{q}' finds {exp}", f"#/consent/p/{exp}" in hrefs, str(hrefs[:3]))
            await pg.fill("#consent-search", "zzzz"); await pg.wait_for_timeout(100)
            check("search with no match shows an empty state", await pg.locator("#search-results .empty-state").count() == 1)
            # ---- privacy and startup ----
            blob = json.dumps(D, ensure_ascii=False)
            check("no patient or doctor names from the drafts in the shipped content", not any(n.lower() in blob.lower() for n in NAMES))
            await pg.goto(U + "#/settings"); await pg.click('[data-act="set-pref"][data-key="startup"][data-value="consent"]')
            await pg.goto(U); await pg.wait_for_selector("#specialties")
            check("Consent can be the startup screen", await h() == "#/consent")
            store = await pg.evaluate("JSON.parse(localStorage.getItem('ins.store.v3'))")
            check("store keeps only preferences (language, startup), no consent text", set(["consentLang"]) <= set(store) and "paper" not in json.dumps(store))
            await pg.goto(U + "#/consent/p/nope"); await pg.wait_for_selector(".error-state")
            check("unknown procedure shows Not found", "not in the consent guide" in await pg.locator(".error-state").inner_text())
            await pg.goto(U + "#/consent/p/lumbar-fusion"); await pg.wait_for_selector(".cs-risks")
            await pg.click('[data-act="consent-lang"][data-value="gu"]'); await pg.screenshot(path=f"{SHOTS}/consent_gu.png", full_page=True)
            check("no JavaScript errors", not errs, str(errs[:3]))
            await b.close()
    finally:
        srv.kill()
    f = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(f)}/{len(results)} passed"); sys.exit(1 if f else 0)

asyncio.run(main())
