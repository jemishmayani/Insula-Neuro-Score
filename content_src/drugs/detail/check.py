# -*- coding: utf-8 -*-
"""Validate the full-page detail for drugs. Used by build_drugs.py and by hand:
   python3 content_src/drugs/detail/check.py d03        (one batch module)"""
import json, os, re, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = ["renal", "hepatic", "pregnancy", "lactation", "interactions", "contra", "cautions", "boxed", "admin", "monitor", "refs", "check"]
REQUIRED = ["summary", "adult", "renal", "hepatic", "pregnancy", "lactation", "moa", "adverse", "interactions", "contra", "admin", "monitor", "refs"]
BAD = re.compile(r"\u2014|\b(TODO|TBD|FIXME|lorem|placeholder)\b|\?\?", re.I)


def _texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from _texts(v)
    elif isinstance(o, (list, tuple)):
        for v in o: yield from _texts(v)


def dose_blocks(i, key, blocks, P):
    if not isinstance(blocks, list): P.append(f"{i}: {key} must be a list"); return
    for b in blocks:
        if not (isinstance(b, dict) and b.get("for") and isinstance(b.get("routes"), list) and b["routes"]): P.append(f"{i}: {key} entry needs 'for' and routes: {str(b)[:80]}"); continue
        for r in b["routes"]:
            if not (isinstance(r, dict) and r.get("route") and isinstance(r.get("lines"), list) and r["lines"] and all(isinstance(x, str) and x.strip() for x in r["lines"])):
                P.append(f"{i}: {key} '{b['for']}' route needs 'route' and non-empty lines")


def validate(detail, sources, drug_ids):
    P = []
    for i, d in detail.items():
        if i not in drug_ids: P.append(f"{i}: not a drug id in drugs.json"); continue
        for k in REQUIRED:
            if not d.get(k): P.append(f"{i}: missing '{k}'")
        for k in LISTS:
            if k in d and not (isinstance(d[k], list) and all(isinstance(x, str) and x.strip() for x in d[k])): P.append(f"{i}: '{k}' must be a list of strings")
        dose_blocks(i, "adult", d.get("adult", []), P)
        dose_blocks(i, "paeds", d.get("paeds", []), P)
        if not d.get("paeds") and not d.get("paeds_note"): P.append(f"{i}: give paediatric dosing or a paeds_note saying why there is none")
        a = d.get("adverse") or {}
        if not (isinstance(a, dict) and a.get("common") and isinstance(a.get("serious"), list)): P.append(f"{i}: adverse needs 'common' and 'serious' lists")
        for r in d.get("refs", []):
            if r not in sources: P.append(f"{i}: unknown source '{r}'")
        if len(d.get("summary", "")) > 640: P.append(f"{i}: summary is too long (keep to one short paragraph)")
        for s in _texts(d):
            if BAD.search(s): P.append(f"{i}: em dash or placeholder text: {s[:60]}")
        extra = set(d) - set(REQUIRED) - set(LISTS) - {"paeds", "paeds_note"}
        if extra: P.append(f"{i}: unknown keys {sorted(extra)}")
    return P


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    root = os.path.join(HERE, "..", "..", "..")
    shipped = json.load(open(os.path.join(root, "app", "assets", "content", "drugs.json")))
    for name in sys.argv[1:]:
        M = importlib.import_module(name)
        dup = {k for k in M.SOURCES if k in shipped["sources"]}
        src = dict(shipped["sources"]); src.update(M.SOURCES)
        P = validate(M.DETAIL, src, {d["id"] for d in shipped["drugs"]}) + [f"source id already used in drugs.json: {k}" for k in dup]
        print(f"{name}: {len(M.DETAIL)} drugs, {len(M.SOURCES)} new sources, {len(P)} problems"); [print(" -", p) for p in P]
