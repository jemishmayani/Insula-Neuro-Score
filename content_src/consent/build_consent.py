# -*- coding: utf-8 -*-
"""Build app/assets/content/consent.json from the consent sources and validate it.

Run: python3 content_src/consent/build_consent.py
Fails (exit 1) when: a referenced term or aim is missing; a registered language is missing from any string;
a procedure is in an unknown sub-specialty; a duplicate risk appears in one procedure; or identifying names
from the source drafts appear anywhere in the output.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from terms import T  # noqa: E402
from procedures import SPECIALTIES, A, P, NOT_BUILT  # noqa: E402
from pattern import LANGUAGES, CODES, PLACEHOLDERS, PATTERN, SIGNATURE, SAY, CHECKLIST, CHECK_SOURCES  # noqa: E402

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
    aims[aid] = dict(t=strings(a), src=a["src"])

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
        if p.get("bandNote"):
            band = None
        risks.append(dict(term=tid, band=band))
    say = SAY.get(p["id"], [])
    for i, s in enumerate(say):
        need_langs(s, f"{where} say[{i}]")
    procedures.append(dict(id=p["id"], specialty=p["specialty"], name=p["name"], aims=p["aims"],
                           plain=dict(t=strings(p["plain"]), src=p["plain"]["src"]), risks=risks, sources=p["sources"],
                           notes=p["notes"], aliases=p["aliases"], bandNote=p["bandNote"],
                           say=[dict(t=strings(s), origin=s["origin"]) for s in say]))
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
if len(ids) != len(set(ids)):
    errors.append("duplicate procedure ids")

out = dict(
    contentVersion=CONTENT_VERSION,
    status="Drafted from the department's consent drafts and a reference hospital form; not reviewed. Non-English wording needs review by native-speaking clinicians.",
    languages=LANGUAGES,
    specialties=[dict(id=s[0], name=s[1], glyph=s[2], description=s[3]) for s in SPECIALTIES],
    bands=dict(c="Common (more than 5%)", u="Uncommon (1–5%)", r="Rare (less than 1%)"),
    sourceLabels=dict(draft="Department consent drafts", form="Reference hospital consent form", clinical="Standard clinical references (listed in docs/CONSENT.md)"),
    terms=terms, aims=aims, procedures=procedures,
    pattern=dict(blocks=[{k: v for k, v in b.items()} for b in PATTERN], placeholders=PLACEHOLDERS, signature=SIGNATURE),
    checklist=[dict(id=c["id"], title=c["title"], items=[dict(text=i[0], source=i[1]) for i in c["items"]]) for c in CHECKLIST],
    checkSources=CHECK_SOURCES,
    notBuilt=NOT_BUILT,
)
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
