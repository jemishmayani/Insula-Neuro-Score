"""Builds the design-proposal mock-up pages (tools/mock/*.html). Not shipped in the app."""
import os
H = os.path.dirname(__file__)
BACK = '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>'
STAR = '<svg viewBox="0 0 24 24"><path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/></svg>'
GEAR = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1a1.7 1.7 0 00-1.1-1.5 1.7 1.7 0 00-1.8.3l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.7 1.7 0 00.3-1.8 1.7 1.7 0 00-1.5-1H3a2 2 0 110-4h.1a1.7 1.7 0 001.5-1.1 1.7 1.7 0 00-.3-1.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.7 1.7 0 001.8.3H9a1.7 1.7 0 001-1.5V3a2 2 0 114 0v.1a1.7 1.7 0 001 1.5 1.7 1.7 0 001.8-.3l.1-.1a2 2 0 112.8 2.8l-.1.1a1.7 1.7 0 00-.3 1.8V9a1.7 1.7 0 001.5 1H21a2 2 0 110 4h-.1a1.7 1.7 0 00-1.5 1z"/></svg>'
ICON = {"Home": '<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/>', "Calculate": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
        "Guide": '<path d="M6 3h12v18H6z"/><path d="M9 8h6M9 12h6M9 16h4"/>', "Consent": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 13l2 2 4-4"/>'}
def page(name, title, tab, body, star=False, theme="light"):
    nav = "".join(f'<span class="{"on" if k == tab else ""}"><svg viewBox="0 0 24 24">{v}</svg>{k}</span>' for k, v in ICON.items())
    html = f'''<!DOCTYPE html><html lang="en" data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="../../app/assets/css/tokens.css"><link rel="stylesheet" href="mock.css"><title>{title}</title></head><body>
<header class="bar">{BACK}<span class="t">{title}</span>{STAR if star else ""}{GEAR}</header>{body}<nav class="nav">{nav}</nav></body></html>'''
    open(os.path.join(H, name + ".html"), "w", encoding="utf-8").write(html)
def tabs(names, on): return '<nav class="tabs">' + "".join(f'<a class="{"on" if n == on else ""}">{n}</a>' for n in names) + "</nav>"

# 1. Score guide, Overview tab
guide = f'''<section class="head"><p class="kicker">Score · Consciousness</p><h1>Glasgow Coma Scale</h1><p class="subtitle">Adult GCS, Glasgow structured approach</p>
<div class="meta"><span><b>Range</b> 3–15</span><span><b>Inputs</b> E, V, M</span><span><span class="dot"></span>Pending clinician review</span></div>{tabs(["Overview","Scoring","Results","More"],"Overview")}</section>
<div class="page"><section class="block"><p class="lead">Describes the level of consciousness from the best eye (1–4), verbal (1–5) and motor (1–6) responses. Report E, V and M with the total.</p></section>
<section class="block"><h2>When to use</h2><ul class="bul"><li>Initial and serial assessment of consciousness</li><li>Handover and trauma triage</li><li>As an input to WFNS, ICH Score and GCS-P</li></ul></section>
<section class="block"><h2>Before you rely on it</h2><ul class="bul caution"><li>Does not assess pupils, brainstem reflexes or lateralising signs.</li><li>Verbal response cannot be assessed when intubated or with severe aphasia: record V as NT.</li><li>When any component is not testable, no total is reported.</li></ul></section>
<section class="block"><a class="btn">Calculate GCS</a></section></div>'''
page("guide-gcs", "GCS", "Guide", guide, star=True)

# 2. Calculator with a result
def q(label, hint, opts, on):
    return f'<div class="q"><div class="ql">{label}<span>{hint}</span></div><div class="opts">' + "".join(f'<div class="opt{" on" if c == on else ""}"><span>{t}</span><span class="c">{c}</span></div>' for t, c in opts) + "</div></div>"
calc = f'''<section class="head"><p class="kicker">Score · Consciousness</p><h1>Glasgow Coma Scale</h1>{tabs(["Calculate","Guide"],"Calculate")}</section>
<div class="page"><section class="block">
{q("Eye opening","E",[("Spontaneous","E4"),("To sound","E3"),("To pressure","E2"),("None","E1")],"E2")}
{q("Verbal response","V",[("Orientated","V5"),("Confused","V4"),("Words","V3"),("Sounds","V2"),("None","V1")],"V3")}
{q("Best motor response","M",[("Obeys commands","M6"),("Localising","M5"),("Normal flexion","M4"),("Abnormal flexion","M3"),("Extension","M2"),("None","M1")],"M5")}
</section>
<section class="block"><h2>Result</h2><div class="result"><span class="n">10</span><div><div class="lbl">Moderate impairment</div><div class="sub">E2 V3 M5 · range 3–15</div></div></div>
<div class="scale"><i></i><i class="on"></i><i></i><i></i></div><div class="scale-l"><span>3</span><span>8</span><span>12</span><span>15</span></div>
<p class="fine" style="margin-top:12px">Assess the cause and trend; report the components, which carry more information than the total.</p>
<div class="acts"><a>Copy</a><a>Share</a><a>Add to notes</a><a>Reset</a></div></section>
<section class="block" style="padding-top:4px;padding-bottom:4px"><div class="disc" style="border-top:0">Breakdown<span>3 items</span></div><div class="disc">Limitations and confounders<span>12</span></div><div class="disc">Related scores<span>8</span></div></section></div>'''
page("calc-gcs", "GCS", "Calculate", calc, star=True)

# 3. Drug page, Dosing tab
drug = f'''<section class="head"><p class="kicker">Drug · Osmotic agents</p><h1>Mannitol</h1><p class="subtitle">Osmotic agent · IV only · Osmitrol</p>
<div class="meta"><span><b>Onset</b> 15–30 min</span><span><b>Half-life</b> 1–2 h</span><span><span class="dot"></span>Pending pharmacist review</span></div>{tabs(["Overview","Dosing","Safety","More"],"Dosing")}</section>
<div class="page"><section class="block"><h2>Adult</h2><div class="dose"><div class="ind">Raised ICP or herniation</div><div class="val">0.25–1 g/kg IV over 15–30 min</div><div class="note">Repeat doses guided by osmolality and osmolar gap.</div></div></section>
<section class="block"><h2>Children</h2><div class="dose"><div class="ind">Raised ICP</div><div class="val">0.25–1 g/kg IV</div><div class="note">The 2019 paediatric severe TBI guideline found insufficient evidence for a recommendation on mannitol.</div></div></section>
<section class="block"><h2>Weight-based dose</h2><div class="field"><label>Weight (kg)</label><div class="in">70</div></div>
<div class="out"><div class="row"><span>Dose</span><b>17.5–70 g</b></div><div class="row"><span>Volume of 20% (0.2 g/mL)</span><b>88–350 mL</b></div></div>
<p class="fine">Arithmetic only. The weight is not saved. Check your vial or bag.</p></section>
<section class="block"><h2>Guideline</h2><a class="navrow"><span><span class="nt">Osmotherapy: mannitol and hypertonic saline</span><br><span class="ns">BTF 2016 · Neurocritical Care Society 2020</span></span><span class="chev">›</span></a></section></div>'''
page("drug-mannitol", "Mannitol", "Guide", drug)

# 4. Protocol page, Doses tab
proto = f'''<section class="head"><p class="kicker">Protocol · Neurocritical care</p><h1>Status epilepticus</h1><p class="subtitle">Drug doses by stage</p>
<div class="meta"><span><b>Sources</b> AES 2016, NCS 2012, ESETT</span><span><span class="dot"></span>Pending pharmacist review</span></div>{tabs(["Key points","Doses","Cautions","Sources"],"Doses")}</section>
<div class="page"><section class="block"><h2>First line: benzodiazepine</h2><table class="tbl">
<tr><th>Lorazepam IV</th><td>0.1 mg/kg, max 4 mg<span class="note">May repeat once</span></td></tr>
<tr><th>Midazolam IM</th><td>10 mg if over 40 kg; 5 mg if 13–40 kg<span class="note">When there is no IV access</span></td></tr>
<tr><th>Diazepam IV</th><td>0.15–0.2 mg/kg, max 10 mg<span class="note">May repeat once</span></td></tr></table></section>
<section class="block"><h2>Second line: established status</h2><table class="tbl">
<tr><th>Levetiracetam IV</th><td>60 mg/kg, max 4500 mg<span class="note">Over about 10–15 min</span></td></tr>
<tr><th>Fosphenytoin IV</th><td>20 mg PE/kg, max 1500 mg PE<span class="note">Up to 150 mg PE/min; ECG and BP</span></td></tr>
<tr><th>Valproate IV</th><td>40 mg/kg, max 3000 mg<span class="note">Avoid in liver disease, pregnancy and suspected mitochondrial disease</span></td></tr></table></section>
<section class="block"><h2>Third line: refractory</h2><p>Anaesthetic infusions with continuous EEG. <a class="link">See doses</a></p></section></div>'''
page("protocol-status", "Protocol", "Guide", proto)

# 5. Drugs home
home = '''<div class="search"><svg viewBox="0 0 24 24" width="20" height="20" style="stroke:currentColor;fill:none;stroke-width:1.8"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>Search drugs, protocols, conditions</div>
<div class="page"><section class="block"><a class="navrow"><span><span class="nt">Protocols and guidelines</span><br><span class="ns">24 protocols · 3 calculators</span></span><span class="chev">›</span></a>
<a class="navrow"><span><span class="nt">Drug monographs</span><br><span class="ns">153 drugs in 22 families</span></span><span class="chev">›</span></a></section>
<section class="block"><h2>Families</h2>''' + "".join(f'<a class="navrow"><span class="nt" style="font-weight:400">{n}</span><span class="ns">{c} ›</span></a>' for n, c in [("Antiseizure medicines",13),("Sedatives and anaesthetics",10),("Opioids and reversal",10),("Antimicrobials",15),("Corticosteroids",5),("Osmotic agents",2),("Haemostasis and reversal",7)]) + '''
<a class="link" style="display:block;padding-top:10px">All 22 families</a></section>
<p class="fine" style="padding:0 20px">Educational reference from the cited guidelines and product information. Not a prescription.</p></div>'''
page("drugs-home", "Drugs", "Guide", home)
page("drug-mannitol-dark", "Mannitol", "Guide", drug, theme="dark")
page("guide-gcs-dark", "GCS", "Guide", guide, star=True, theme="dark")
print("built")
