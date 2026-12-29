# -*- coding: utf-8 -*-
"""Build app/assets/content/consent.json from the consent sources and validate it.

Run: python3 content_src/consent/build_consent.py
Fails (exit 1) when: a referenced term or aim is missing; a registered language is missing from any string;
a procedure is in an unknown sub-specialty; a duplicate risk appears in one procedure; a procedure lists a risk or aim
that another of its risks or aims already says (REPEATS below); or identifying names
from the source drafts appear anywhere in the output.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from terms import T  # noqa: E402
from procedures import SPECIALTIES, A, P, NOT_BUILT  # noqa: E402
from pattern import LANGUAGES, CODES, PLACEHOLDERS, PATTERN, SIGNATURE, SAY, CHECKLIST, CHECK_SOURCES, PRONOUNS  # noqa: E402
from clinical import EN, NATIVE, PLAIN_TERMS  # noqa: E402
from diagnoses import DX, GROUPS, EMERGENCY_DEFAULT  # noqa: E402
import refusal as RF  # noqa: E402
from figures import FIGURES  # noqa: E402
import expansion_terms, expansion_aims, expansion_procedures  # noqa: E402,F401  (v0.20 added procedures; extend T, A, P, DX and PROC_RISKS in place)
from idiomatic import DX as DX_NATIVE, PLAIN as PLAIN_NATIVE, PATIENT_PREFIX, DOCTOR_PREFIX  # noqa: E402

# Everyday words for the patient's family (Hindi/Marathi), applied to complications and aims.
LAY = {
    "hi": [("मस्तिष्कावरण शोथ", "दिमाग की झिल्ली में संक्रमण"), ("मस्तिष्कावरण की सूजन", "दिमाग की झिल्ली में सूजन"), ("मस्तिष्क-मेरु द्रव का", "दिमाग और रीढ़ के पानी का"), ("मस्तिष्क द्रव के", "दिमाग के पानी के"),
           ("मस्तिष्क द्रव का", "दिमाग के पानी का"), ("मेरु द्रव का", "रीढ़ के पानी का"), ("मेरु द्रव की", "रीढ़ के पानी की"), ("मस्तिष्क-मेरु द्रव", "दिमाग और रीढ़ का पानी"), ("मस्तिष्क द्रव", "दिमाग का पानी"), ("मेरु द्रव", "रीढ़ का पानी"), ("मेरुरज्जु", "रीढ़ की मुख्य नस"),
           ("मस्तिष्क", "दिमाग"), ("दिमागावरण", "मस्तिष्कावरण")],
    "mr": [("मस्तिष्क-मेरुद्रव", "मेंदू व मणक्यातील पाणी"), ("मेरुद्रवाचा", "मणक्यातील पाण्याचा"), ("मेरुद्रव", "मणक्यातील पाणी"), ("मज्जारज्जूला", "मणक्यातील मुख्य नसेला"),
           ("मज्जारज्जूभोवती", "मणक्यातील मुख्य नसेभोवती"), ("मज्जारज्जू", "मणक्यातील मुख्य नस")],
}


def lay(text, lc):
    for a, b in LAY.get(lc, []):
        text = text.replace(a, b)
    return text

OUT = os.path.join(HERE, "..", "..", "app", "assets", "content", "consent.json")
CONTENT_VERSION = "1.0.0"
# Names that appeared in the source drafts (patients and doctors). They must never ship.
FORBIDDEN = ["Katkar", "Bhasme", "Bhanage", "Akshay", "Yadav", "Anish", "Thorat", "Pratima", "Haibatti", "Lazaro", "Massamba", "Luisa",
             "Mahtani", "Neelam", "AH/COS"]

errors = []


def need_langs(obj, where, keys=None):
    for c in CODES:
        v = obj.get(c)
        if not isinstance(v, str) or (not v.strip() and obj.get("kind") not in ("say", "signatures")):
            errors.append(f"{where}: missing '{c}'")


def strings(obj):
    return {c: obj[c] for c in CODES}


def last_bracket(text):
    m = re.findall(r"\(([^()]*)\)", text)
    return m[-1] if m else ""


def with_anatomy(text):
    for word, clin in PLAIN_TERMS:
        text = re.sub(r"\b(" + re.escape(word) + r")\b(?! \()", r"\1 (" + clin + ")", text, count=1, flags=re.I)
    return text


for tid in EN:
    if tid not in T:
        errors.append(f"clinical.EN for unknown term {tid}")
for tid, t in T.items():
    if tid in EN:
        t["en"] = EN[tid]
    for c in LAY:
        t[c] = lay(t[c], c)
    clin = NATIVE.get(tid) or last_bracket(t["en"])
    if clin:
        clin = clin[0].upper() + clin[1:]
        for c in CODES:
            if c != "en" and not re.search(r"[A-Za-z]{3,}", t[c]):
                t[c] = t[c] + " (" + clin + ")"

terms = {}
for tid, t in T.items():
    need_langs(t, f"term {tid}")
    for s in t["src"]:
        if s not in CODES:
            errors.append(f"term {tid}: unknown source language {s}")
    terms[tid] = dict(t=strings(t), src=t["src"], general=t["general"])

aims = {}
for aid, a in A.items():
    need_langs(a, f"aim {aid}")
    a["en"] = with_anatomy(a["en"])
    for c in LAY:
        a[c] = lay(a[c], c)
    aims[aid] = dict(t=strings(a), src=a["src"])

# Pairs that say the same thing to the family. A procedure may list either one, never both.
# The broad risk "neurodeficit" already names new weakness, numbness and speech problems; the more severe
# items (paralysis, paraplegia, lost vision) stay beside it because they spell out the worse outcome.
REPEATS = [
    ("risk", "neurodeficit", "weakness"), ("risk", "neurodeficit", "sensory_deficit"), ("risk", "neurodeficit", "speech"),
    ("risk", "bulbar", "pseudobulbar"), ("risk", "bulbar", "dysphagia"), ("risk", "trachea_injury", "trachea_fistula"),
    ("risk", "te_fistula", "trachea_fistula"), ("risk", "ischaemia", "reduced_perfusion"), ("risk", "hydrocephalus", "permanent_shunt"),
    ("aim", "drain_cyst", "lower_icp"), ("aim", "test_shunt", "measure_csf"),
]

spec_ids = [s[0] for s in SPECIALTIES]
procedures, used_terms = [], set()
for p in P:
    where = f"procedure {p['id']}"
    if p["specialty"] not in spec_ids:
        errors.append(f"{where}: unknown specialty {p['specialty']}")
    for a in p["aims"]:
        if a not in A:
            errors.append(f"{where}: unknown aim {a}")
    need_langs(p["plain"], where + " plain")
    p["plain"]["en"] = with_anatomy(p["plain"]["en"])
    if p["id"] in PLAIN_NATIVE:
        p["plain"].update(PLAIN_NATIVE[p["id"]])
    dx = DX.get(p["id"])
    if dx and p["id"] in DX_NATIVE:
        dx = dict(dx, **DX_NATIVE[p["id"]])
    if dx:
        need_langs(dx, where + " diagnosis")
    seen, risks = set(), []
    for r in p["risks"]:
        tid, band = r[0], r[1]
        if tid not in T:
            errors.append(f"{where}: unknown term {tid}"); continue
        if tid in seen:
            errors.append(f"{where}: duplicate risk {tid}")
        seen.add(tid); used_terms.add(tid)
        if band not in (None, "c", "u", "r"):
            errors.append(f"{where}: bad band {band}")
        band = FIGURES.get(p["id"], {}).get("bands", {}).get(tid)   # only a study of this operation can label a risk
        risks.append(dict(term=tid, band=band))
    for k in FIGURES.get(p["id"], {}).get("bands", {}):
        if k not in seen:
            errors.append(f"{where}: a figure for {k}, which is not in its risks")
    for kind, x, y in REPEATS:
        have = seen if kind == "risk" else set(p["aims"])
        if x in have and y in have:
            errors.append(f"{where}: {kind}s {x} and {y} say the same thing; keep one")
    say = SAY.get(p["id"], [])
    for i, s in enumerate(say):
        need_langs(s, f"{where} say[{i}]")
    procedures.append(dict(id=p["id"], specialty=p["specialty"], name=p["name"], aims=p["aims"],
                           plain=dict(t=strings(p["plain"]), src=p["plain"]["src"]), risks=risks,
                           diagnosis=strings(dx) if dx else None, emergency=p["id"] in EMERGENCY_DEFAULT,
                           notes=p["notes"], figures=[dict(text=t, source=n, url=u) for t, n, u in FIGURES.get(p["id"], {}).get("notes", [])], aliases=p["aliases"],
                           say=[dict(t=strings(s)) for s in say]))
for k in SAY:
    if k not in [p["id"] for p in P]:
        errors.append(f"SAY for unknown procedure {k}")
unused = sorted(set(T) - used_terms)

for b in PATTERN:
    need_langs(b, f"pattern {b['id']}")
for k, ph in PLACEHOLDERS.items():
    need_langs(ph, f"placeholder {k}")
for r in SIGNATURE["roles"]:
    need_langs(r, f"signature role {r['id']}")
for k, f in SIGNATURE["fields"].items():
    need_langs(f, f"signature field {k}")

ids = [p["id"] for p in P]
spec_of = {p["id"]: p["specialty"] for p in P}
for sp, gs in GROUPS.items():
    if sp not in spec_ids:
        errors.append(f"groups for unknown specialty {sp}")
    listed = [i for _, m in gs for i in m]
    for i in listed:
        if spec_of.get(i) != sp:
            errors.append(f"group {sp}: {i} is not a {sp} procedure")
    for i in [x for x in ids if spec_of[x] == sp and x not in listed]:
        errors.append(f"group {sp}: {i} is not in any group")
for k in list(DX) + list(DX_NATIVE) + list(PLAIN_NATIVE):
    if k not in spec_of:
        errors.append(f"diagnosis for unknown procedure {k}")
if len(ids) != len(set(ids)):
    errors.append("duplicate procedure ids")

out = dict(
    contentVersion=CONTENT_VERSION,
    languages=LANGUAGES,
    specialties=[dict(id=s[0], name=s[1], glyph=s[2], description=s[3], groups=[dict(title=g[0], members=g[1]) for g in GROUPS.get(s[0], [])]) for s in SPECIALTIES],
    bands=dict(c="Common (more than 5%)", u="Uncommon (1–5%)", r="Rare (less than 1%)"),
    terms=terms, aims=aims, procedures=procedures,
    prefixes=dict(patient=PATIENT_PREFIX, doctor=DOCTOR_PREFIX),
    pattern=dict(blocks=[{k: v for k, v in b.items() if k not in ("origin", "why")} for b in PATTERN], placeholders=PLACEHOLDERS, signature=SIGNATURE, pronouns=PRONOUNS),
    checklist=[dict(id=c["id"], title=c["title"], items=[dict(text=i[0]) for i in c["items"]]) for c in CHECKLIST],
    notBuilt=NOT_BUILT,
    refusal=dict(titles=RF.TITLES, blocks=RF.BLOCKS, risks=RF.RISKS, warn=RF.WARN, procRisks=RF.PROC_RISKS, riskGroups=[dict(id=g[0], title=g[1], items=g[2]) for g in RF.RISK_GROUPS], placeholders=RF.PLACEHOLDERS, witness=RF.WITNESS, doctorNote=RF.DOCTOR_NOTE, ownDefaults=RF.OWN_DEFAULTS),
)
# Refusal / LAMA pattern: every string in every registered language; ids unique; default rules refer to real sub-specialties.
for k, v in list(RF.TITLES.items()) + [("witness", RF.WITNESS)] + list(RF.PLACEHOLDERS.items()):
    need_langs(v, f"refusal {k}")
for b in RF.BLOCKS:
    need_langs(b, f"refusal block {b['id']}")
risk_ids = {x["id"] for x in RF.RISKS}
grouped = [i for g in RF.RISK_GROUPS for i in g[2]]
if sorted(grouped) != sorted(risk_ids):
    errors.append("refusal: every risk must be in exactly one group (RISK_GROUPS)")
for pid in ids:
    if pid not in RF.PROC_RISKS:
        errors.append(f"refusal: no default risks of refusing for {pid}")
for pid, lst in RF.PROC_RISKS.items():
    if pid not in ids:
        errors.append(f"refusal: risks for unknown procedure {pid}")
    for rid in lst:
        if rid not in risk_ids:
            errors.append(f"refusal: {pid} lists unknown risk {rid}")
for lst, name in ((RF.RISKS, "risk"), (RF.WARN, "warning sign")):
    if len({x["id"] for x in lst}) != len(lst):
        errors.append(f"refusal: duplicate {name} id")
    for x in lst:
        need_langs(x, f"refusal {name} {x['id']}")
        for sp in x.get("default", []):
            if sp != "*" and sp not in spec_ids:
                errors.append(f"refusal {name} {x['id']}: unknown sub-specialty {sp}")
for b in RF.BLOCKS:
    for c in CODES:
        for ph in re.findall(r"\{(\w+)\}", b.get(c, "")):
            if ph not in PLACEHOLDERS and ph not in RF.PLACEHOLDERS and ph not in ("operation", "plain"):
                errors.append(f"refusal block {b['id']} ({c}): unknown placeholder {{{ph}}}")
blob = json.dumps(out, ensure_ascii=False, indent=1)
for name in FORBIDDEN:
    if re.search(re.escape(name), blob, re.I):
        errors.append(f"identifying name from the drafts found in output: {name}")

# Coverage report: which strings came from the drafts and which were drafted for the app.
cov = {c: [0, 0] for c in CODES if c != "en"}
for t in list(terms.values()) + list(aims.values()):
    for c in cov:
        cov[c][0 if c in t["src"] else 1] += 1

if errors:
    print("CONSENT BUILD FAILED"); [print("  -", e) for e in errors]; sys.exit(1)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(f"consent.json: {len(procedures)} procedures in {len(SPECIALTIES)} sub-specialties, {len(terms)} terms, {len(aims)} aims, "
      f"{len(CODES)} languages, {os.path.getsize(OUT)//1024} KB")
for c, (s, d) in cov.items():
    print(f"  {c}: {s} strings from drafts, {d} drafted for the app (need review)")
if unused:
    print("  unused terms:", ", ".join(unused))
