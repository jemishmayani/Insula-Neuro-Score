# -*- coding: utf-8 -*-
"""Build app/assets/content/drugs.json from content_src/drugs/ (topics, core pages, full pages).
Fails on missing required fields, unverified placeholders, unknown references and broken cross-links.
Run: python3 content_src/drugs/build_drugs.py        (--check: validate and compare with the shipped file, write nothing)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", ".."); A = os.path.join(ROOT, "app", "assets", "content")
sys.path.insert(0, HERE)
import topics as T, monographs as MO, neuro as N, indications as IN, alerts as AL, families as FA, schema


def tup(o):   # tuples → lists, as in JSON
    return json.loads(json.dumps(o))


def assemble():
    sources = dict(T.SOURCES); sources.update(MO.MORE_SOURCES); sources.update(N.NEW_SOURCES)
    core = [dict(d) for d in MO.DRUGS] + [dict(N.LACOSAMIDE_CORE)]
    by = {d["id"]: d for d in core}
    for i, extra in N.FULL.items():
        if i in by: by[i].update(extra)
    for i, d in by.items():   # indications across all specialties, and safety alerts as tappable indicators
        d["indications"] = [{"area": a, "items": [{"text": t, "note": n} for t, n in items]} for a, items in IN.IND.get(i, [])]
        d["alerts"] = [{"type": t, "text": x} for t, x in AL.ALERTS.get(i, [])]
        d["family"] = next((f for f, _, ids in FA.FAMILIES if i in ids), None)
        d["terms"] = FA.TERMS.get(i, [d["name"].split(" (")[0].lower()])
    drugs = tup(sorted(by.values(), key=lambda d: d["name"].lower()))
    topics = tup(T.TOPICS)
    for t in topics: t["drugs"] = [d["id"] for d in drugs if t["id"] in d["topics"]]
    return sources, topics, drugs


def problems(sources, topics, drugs):
    cat = json.load(open(os.path.join(A, "catalog.json"))); con = json.load(open(os.path.join(A, "consent.json")))
    P = schema.validate(drugs, topics, sources, {s["id"] for s in cat["scores"]}, {p["id"] for p in con["procedures"]}, set(N.FULL), AL.TYPES)
    used = {s for t in topics for s in (t["src"] + [x for p in t["points"] for x in p["src"]] + [x for tb in t["tables"] for x in tb["src"]])}
    used |= {r for d in drugs for r in d["refs"] + d.get("cites", [])}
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
    P += [f"{d['id']}: no family" for d in drugs if not d["family"]]
    P += [f"indications.py: unknown drug {k}" for k in IN.IND if k not in ids] + [f"alerts.py: unknown drug {k}" for k in AL.ALERTS if k not in ids]
    P += [f"families.py: unknown drug {x}" for _, _, xs in FA.FAMILIES for x in xs if x not in ids]
    fams = [{"id": f, "title": t, "drugs": xs} for f, t, xs in FA.FAMILIES]
    return {"version": T.REVIEWED, "disclaimer": T.DISCLAIMER, "sources": sources, "families": fams, "topics": topics, "drugs": drugs}, P


if __name__ == "__main__":
    out, P = payload()
    if P:
        print("DRUGS BUILD FAILED:"); [print(" -", p) for p in P]; sys.exit(1)
    path = os.path.join(A, "drugs.json"); text = json.dumps(out, ensure_ascii=False, indent=1)
    if "--check" in sys.argv:
        same = os.path.exists(path) and open(path, encoding="utf-8").read() == text
        print("drugs.json up to date" if same else "drugs.json is out of date: run content_src/drugs/build_drugs.py"); sys.exit(0 if same else 1)
    open(path, "w", encoding="utf-8").write(text)
    full = sum(1 for d in out["drugs"] if d["id"] in N.FULL)
    print(f"drugs.json: {len(out['drugs'])} drugs ({full} full pages, all pending review), {len(out['topics'])} topics, {len(out['sources'])} sources")
