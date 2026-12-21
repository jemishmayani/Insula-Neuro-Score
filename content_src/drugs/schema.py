# -*- coding: utf-8 -*-
"""Schema for the Drugs module. validate() returns a list of problems; build_drugs.py fails on any.
Tiers: every drug has the core page fields; drugs in neuro.FULL must also carry every full-page field.
Protocol links (topics) are optional: a monograph need not belong to a protocol page, but any it names must exist."""
import re

CORE = ["id", "name", "class", "pd", "pk", "indications", "dosing", "contra", "interactions", "adverse", "monitor", "refs"]
FULL = ["synonyms", "tags", "status", "moa", "adult", "paeds", "calc", "admin", "renal", "hepatic", "neuro_ae", "targets", "pitfalls", "summary", "links", "cites"]
STATUSES = {"pending_review", "verified"}
CALC_KINDS = {"dose", "volume", "rate", "hourly"}
GROUPS = {"adult", "paediatric", "both"}
# text that must never ship: unfinished drafting
PLACEHOLDER = re.compile(r"\b(TODO|TBD|FIXME|XXX|lorem|placeholder)\b|\?\?|\[\s*citation needed\s*\]", re.I)


def _texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from _texts(v)
    elif isinstance(o, (list, tuple)):
        for v in o: yield from _texts(v)


def validate(drugs, topics, sources, score_ids, consent_ids, full_ids, alert_types=()):
    P = []
    tids = {t["id"] for t in topics}
    seen = set()
    for d in drugs:
        i = d.get("id", "?")
        if i in seen: P.append(f"{i}: duplicate id")
        seen.add(i)
        for k in CORE:
            if not d.get(k): P.append(f"{i}: missing core field '{k}'")
        for g in d.get("indications", []):
            if not (isinstance(g, dict) and g.get("area") and g.get("items") and all(x.get("text") for x in g["items"])): P.append(f"{i}: indications must be grouped by area with at least one item")
        for a in d.get("alerts", []):
            if a.get("type") not in alert_types or not a.get("text"): P.append(f"{i}: alert needs a known type and text: {a}")
        for r in d.get("refs", []):
            if r not in sources: P.append(f"{i}: unknown reference '{r}'")
        # weight-based helpers: checked on every drug that has one
        for c in d.get("calc", []):
            if c.get("kind") not in CALC_KINDS: P.append(f"{i}: calc kind '{c.get('kind')}'")
            if c.get("group") not in GROUPS: P.append(f"{i}: calc group '{c.get('group')}'")
            if c["kind"] == "rate":
                if not (isinstance(c.get("perKgMin"), list) and c.get("conc", 0) > 0): P.append(f"{i}: rate rule needs perKgMin [lo, hi] and conc")
            else:
                pk = c.get("perKg"); vals = pk if isinstance(pk, list) else [pk]
                if not vals or any(not isinstance(v, (int, float)) or v <= 0 for v in vals): P.append(f"{i}: calc perKg must be positive")
                if isinstance(pk, list) and (len(pk) != 2 or pk[0] >= pk[1]): P.append(f"{i}: calc range must be [low, high]")
                if c["kind"] in ("dose", "hourly") and not (c.get("conc") or 0) > 0: P.append(f"{i}: dose rule needs a concentration")
                if c.get("max") is not None and c["max"] <= 0: P.append(f"{i}: calc max must be positive")
            if c.get("split") and abs(sum(s["frac"] for s in c["split"]) - 1) > 1e-9: P.append(f"{i}: split fractions must add up to 1")
            if c.get("maxKg") is not None and not (isinstance(c["maxKg"], (int, float)) and 0 < c["maxKg"] <= 150): P.append(f"{i}: calc maxKg must be a weight in kg")
            if c.get("group") == "paediatric" and c.get("kind") != "rate" and c.get("max") is None and c.get("maxKg") is None: P.append(f"{i}: a children's rule needs a maximum dose or a maxKg weight limit: {c.get('label')}")
        if not isinstance(d.get("topics"), list): P.append(f"{i}: topics must be a list (empty when the drug has no protocol page)")
        for t in d.get("topics", []):
            if t not in tids: P.append(f"{i}: unknown topic '{t}'")
        for s in _texts(d):
            if PLACEHOLDER.search(s): P.append(f"{i}: unverified placeholder text: {s[:60]}")
        if i in full_ids:
            for k in FULL:
                if k not in d or (d[k] in (None, "", []) and k not in ("calc",)): P.append(f"{i}: missing full-page field '{k}'")
            if d.get("status") not in STATUSES: P.append(f"{i}: status must be one of {sorted(STATUSES)}")
            if d.get("status") == "verified" and not (d.get("reviewedBy") and d.get("reviewedOn")): P.append(f"{i}: verified entries need reviewedBy and reviewedOn")
            for c in d.get("cites", []):
                if c not in sources: P.append(f"{i}: unknown citation '{c}'")
            for row in d.get("adult", []) + d.get("paeds", []):
                if len(row) != 3 or not all(row): P.append(f"{i}: dosing rows need condition, dose and limit/notes: {row}")
            for row in d.get("admin", []) + d.get("renal", []) + d.get("hepatic", []):
                if len(row) != 2 or not all(row): P.append(f"{i}: table rows need a label and a value: {row}")
            links = d.get("links") or {}
            for s in links.get("scores", []):
                if s not in score_ids: P.append(f"{i}: links to unknown score '{s}'")
            for c in links.get("consent", []):
                if c not in consent_ids: P.append(f"{i}: links to unknown consent procedure '{c}'")
    for f in full_ids:
        if f not in seen: P.append(f"full-page entry '{f}' has no core page")
    return P
