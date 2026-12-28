# -*- coding: utf-8 -*-
"""Build app/assets/content/drugs.json from content_src/drugs/ (topics, core pages, full pages).
Fails on missing required fields, unverified placeholders, unknown references and broken cross-links.
Run: python3 content_src/drugs/build_drugs.py        (--check: validate and compare with the shipped file, write nothing)"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", ".."); A = os.path.join(ROOT, "app", "assets", "content")
sys.path.insert(0, HERE)
import topics as T, monographs as MO, neuro as N, indications as IN, alerts as AL, families as FA, schema
import calc_extra as CX
import strengths as ST
import protocols2 as PR2   # v0.28 protocol pages: adds to T.TOPICS on import; LINKS ties them to drugs
import importlib
# Protocol modules after topics.py: each adds to T.TOPICS on import and has SOURCES and LINKS (protocol id -> drug ids).
PROTOCOL_MODS = [PR2] + [importlib.import_module(m) for m in ("protocols3", "protocols4", "protocols5", "protocols6") if os.path.exists(os.path.join(HERE, m + ".py"))]
# Further monograph batches (v0.27+): each module has SOURCES, DRUGS, IND, ALERTS, TERMS and FAMILIES
# (family id, title or None to join an existing family, [drug ids]).
BATCHES = [importlib.import_module(m) for m in ("more_antimicrobials", "more_steroids_asm", "more_opd", "more_analgesics", "more_opioids", "more_anaesthesia", "more_nmb", "more_electrolytes", "more_neuroendo", "more_vasoactive", "more_migraine", "more_pain", "more_icu", "more_neuro_misc", "more_r3_neurology", "more_r3_neuroinfect", "more_r3_anaes", "more_r3_critical", "more_r4_viva", "more_r5_gaps", "more_r6_named", "more_r7_specialist", "more_r8_classes") if os.path.exists(os.path.join(HERE, m + ".py"))]


# Full drug pages (v0.30): detail/d01.py ... each has SOURCES and DETAIL {drug id: page}. Every drug must have one.
# The pages ship as content/drug-pages/<id>.json and load when a drug is opened, so drugs.json stays small for search.
import detail.check as DCHECK
DETAIL_MODS = [importlib.import_module("detail." + m) for m in sorted(f[:-3] for f in os.listdir(os.path.join(HERE, "detail")) if re.fullmatch(r"d\d\d\.py", f))]
PAGES_DIR = os.path.join(A, "drug-pages")


def detail_pages():
    pages = {}
    for DM in DETAIL_MODS:
        for k, v in DM.DETAIL.items():
            if k in pages: raise SystemExit(f"{DM.__name__}: {k} already has a page")
            pages[k] = v
    return pages


def tup(o):   # tuples → lists, as in JSON
    return json.loads(json.dumps(o))


REGROUP_P = []   # problems found while regrouping families


def merged():
    """Indications, alerts, link terms and families from the original files plus every batch (a batch may add drugs
    to an existing family by giving its id with title None)."""
    ind = dict(IN.IND); alerts = dict(AL.ALERTS); terms = dict(FA.TERMS); fams = [[f, t, list(ids)] for f, t, ids in FA.FAMILIES]
    for B in BATCHES:
        for k, v in B.IND.items():
            if k in ind: raise SystemExit(f"{B.__name__}: indications for {k} already defined")
            ind[k] = v
        alerts.update(B.ALERTS); terms.update(getattr(B, "TERMS", {}))
        for f, t, ids in B.FAMILIES:
            have = next((x for x in fams if x[0] == f), None)
            if have: have[2] += [i for i in ids if i not in have[2]]
            elif t: fams.append([f, t, list(ids)])
            else: raise SystemExit(f"{B.__name__}: family {f} needs a title")
    import regroup as RG
    fams, REGROUP_P[:] = RG.apply(fams)
    return ind, alerts, terms, [tuple(x) for x in fams]



IND, ALERTS, TERMS, FAMILIES = merged()


def assemble():
    sources = dict(T.SOURCES); sources.update(MO.MORE_SOURCES); sources.update(N.NEW_SOURCES)
    core = [dict(d) for d in MO.DRUGS] + [dict(N.LACOSAMIDE_CORE)]
    for B in BATCHES:
        dup = set(B.SOURCES) & set(sources)
        if dup: raise SystemExit(f"{B.__name__}: source ids already defined elsewhere: {sorted(dup)}")
        sources.update(B.SOURCES); core += [dict(d) for d in B.DRUGS]
    for PM in PROTOCOL_MODS:
        dup = set(PM.SOURCES) & set(sources)
        if dup: raise SystemExit(f"{PM.__name__}: source ids already defined elsewhere: {sorted(dup)}")
        sources.update(PM.SOURCES)
    for DM in DETAIL_MODS:
        dup = set(DM.SOURCES) & set(sources)
        if dup: raise SystemExit(f"{DM.__name__}: source ids already defined elsewhere: {sorted(dup)}")
        sources.update(DM.SOURCES)
    by = {d["id"]: d for d in core}
    for i, extra in N.FULL.items():
        if i in by: by[i].update(extra)
    for i, rules in CX.CALC.items():   # weight-based helpers for monograph-batch drugs (v0.32)
        if i not in by: raise SystemExit(f"calc_extra: unknown drug {i}")
        if by[i].get("calc"): raise SystemExit(f"calc_extra: {i} already has a calculator")
        by[i]["calc"] = rules
    for i, rows in ST.parse().items():   # marketed strengths for the calculator's strength list (v0.38)
        bad = ([] if i in by else [f"strengths: unknown drug {i}"]) + ST.check(rows, i)
        if bad: raise SystemExit("; ".join(bad))
        by[i]["strengths"] = rows
    for i in ST.NO_LIQUID: by[i]["strengths"] = []
    for tid, ids in [x for PM in PROTOCOL_MODS for x in PM.LINKS.items()]:   # link the protocol pages from their drugs
        bad = [i for i in ids if i not in by]
        if bad: raise SystemExit(f"protocols: {tid} links unknown drugs {bad}")
        for i in ids:
            by[i]["topics"] = list(by[i].get("topics", [])) + ([tid] if tid not in by[i].get("topics", []) else [])
    for i, d in by.items():   # indications across all specialties, and safety alerts as tappable indicators
        d["indications"] = [{"area": a, "items": [{"text": t, "note": n} for t, n in items]} for a, items in IND.get(i, [])]
        d["alerts"] = [{"type": t, "text": x} for t, x in ALERTS.get(i, [])]
        d["family"] = next((f for f, _, ids in FAMILIES if i in ids), None)
        d["terms"] = TERMS.get(i, [d["name"].split(" (")[0].lower()])
    drugs = tup(sorted(by.values(), key=lambda d: d["name"].lower()))
    topics = tup(T.TOPICS)
    for t in topics: t["drugs"] = [d["id"] for d in drugs if t["id"] in d["topics"]]
    return sources, topics, drugs


def problems(sources, topics, drugs):
    cat = json.load(open(os.path.join(A, "catalog.json"))); con = json.load(open(os.path.join(A, "consent.json")))
    P = schema.validate(drugs, topics, sources, {s["id"] for s in cat["scores"]}, {p["id"] for p in con["procedures"]}, set(N.FULL), AL.TYPES)
    used = {s for t in topics for s in (t["src"] + [x for p in t["points"] for x in p["src"]] + [x for tb in t["tables"] for x in tb["src"]])}
    used |= {r for d in drugs for r in d["refs"] + d.get("cites", [])}
    pages = detail_pages()
    used |= {r for pg in pages.values() for r in pg.get("refs", [])}
    P += DCHECK.validate(pages, sources, {d["id"] for d in drugs})
    P += [f"{d['id']}: no full drug page in detail/" for d in drugs if d["id"] not in pages]
    for t in topics:
        for s in t["src"] + [x for p in t["points"] for x in p["src"]] + [x for tb in t["tables"] for x in tb["src"]]:
            if s not in sources: P.append(f"topic {t['id']}: unknown source {s}")
        for tb in t["tables"]:
            for r in tb["rows"]:
                if len(r) != len(tb["cols"]): P.append(f"topic {t['id']}: row length in '{tb['title']}'")
    unused = set(sources) - used
    if unused: P.append(f"unused sources: {sorted(unused)}")
    return P


def payload():
    sources, topics, drugs = assemble()
    P = problems(sources, topics, drugs)
    ids = {d["id"] for d in drugs}
    P += REGROUP_P + [f"{d['id']}: no family" for d in drugs if not d["family"]]
    P += [f"indications: unknown drug {k}" for k in IND if k not in ids] + [f"alerts: unknown drug {k}" for k in ALERTS if k not in ids]
    P += [f"families: unknown drug {x}" for _, _, xs in FAMILIES for x in xs if x not in ids]
    P += [f"{d['id']}: no indications" for d in drugs if not d["indications"]]
    fams = [{"id": f, "title": t, "drugs": xs} for f, t, xs in FAMILIES]
    import clusters as C
    base = os.path.join(HERE, "..", "..", "app", "assets", "content")
    P += C.check([t["id"] for t in topics], {s["id"] for s in json.load(open(os.path.join(base, "catalog.json"), encoding="utf-8"))["scores"]},
                 {p["id"] for p in json.load(open(os.path.join(base, "consent.json"), encoding="utf-8"))["procedures"]})
    for t in topics:
        t["scores"], t["consent"] = C.SCORES.get(t["id"], []), C.CONSENT.get(t["id"], [])
    clusters = [{"id": i, "title": n, "glyph": g, "topics": ts} for i, n, g, ts in C.CLUSTERS]
    urgent = [{"id": i, "label": l} for i, l in C.URGENT]
    return {"version": T.REVIEWED, "clusters": clusters, "urgent": urgent, "disclaimer": T.DISCLAIMER, "sources": sources, "families": fams, "topics": topics, "drugs": drugs}, P


if __name__ == "__main__":
    out, P = payload()
    if P:
        print("DRUGS BUILD FAILED:"); [print(" -", p) for p in P]; sys.exit(1)
    path = os.path.join(A, "drugs.json"); text = json.dumps(out, ensure_ascii=False, indent=1)
    if "--check" in sys.argv:
        same = os.path.exists(path) and open(path, encoding="utf-8").read() == text
        print("drugs.json up to date" if same else "drugs.json is out of date: run content_src/drugs/build_drugs.py"); sys.exit(0 if same else 1)
    open(path, "w", encoding="utf-8").write(text)
    os.makedirs(PAGES_DIR, exist_ok=True)
    pages = detail_pages()
    for f in os.listdir(PAGES_DIR):
        if f.endswith(".json") and f[:-5] not in pages: os.remove(os.path.join(PAGES_DIR, f))
    for k, v in pages.items():
        open(os.path.join(PAGES_DIR, k + ".json"), "w", encoding="utf-8").write(json.dumps(tup(v), ensure_ascii=False, indent=1))
    print(f"drugs.json: {len(out['drugs'])} drugs ({len(pages)} full pages in drug-pages/, all pending review), {len(out['topics'])} topics, {len(out['sources'])} sources")
