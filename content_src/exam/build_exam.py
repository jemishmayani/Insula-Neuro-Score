"""Insula Neuro Score — Exam & viva topics.
Writes app/assets/content/exam.json from one module per specialty (neurology.py, neurosurgery.py,
neuroanaesthesia.py, neurocritical.py), which defines SPECIALTY and SOURCES, and the notes in notes/.
Run: python3 content_src/exam/build_exam.py   (validates; exits 1 on any problem)

The notes themselves are articles in notes/<specialty>.txt (format: content_src/article.py). Each note starts with a line
`=== id` (kebab-case, unique across all specialties), then the header:
  title, area (the sub-heading inside the specialty), summary (one sentence), keywords (comma separated),
  and optional links to the app's own pages: scores, drugs, protocols, consent (comma separated ids)
then `---` and the body. Sources come from the SOURCES of the four modules, or from the protocols' own list.
"""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "app", "assets", "content", "exam.json")
sys.path[:0] = [HERE, os.path.join(HERE, ".."), os.path.join(HERE, "..", "drugs")]
import article
MODULES = ["neurology", "neurosurgery", "neuroanaesthesia", "neurocritical"]
VERSION = "2026-12-30"
DISCLAIMER = ("Revision notes for exams and vivas, drawn from the cited guidelines, trials and textbooks. "
              "A sentence without a reference number is standard teaching. Not a protocol: follow current guidelines and your hospital's policy. Pending independent clinical review.")
ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []


def need(cond, msg):
    if not cond: errors.append(msg)


def known_ids():
    """ids that topics may link to in the app"""
    c = os.path.join(ROOT, "app", "assets", "content")
    k = {"scores": set(), "drugs": set(), "protocols": set(), "consent": set()}
    try: k["scores"] = {s["id"] for s in json.load(open(os.path.join(c, "catalog.json")))["scores"]}
    except Exception: pass
    try:
        d = json.load(open(os.path.join(c, "drugs.json"))); k["drugs"] = {m["id"] for m in d["drugs"]}; k["protocols"] = {t["id"] for t in d["topics"]}
    except Exception: pass
    try: k["consent"] = {p["id"] for p in json.load(open(os.path.join(c, "consent.json")))["procedures"]}
    except Exception: pass
    return k


def text_ok(s, where, lo=8):
    need(isinstance(s, str) and len(s.strip()) >= lo, f"{where}: text missing or too short")
    if isinstance(s, str):
        need(s == s.strip() and "  " not in s, f"{where}: stray spaces")
        need("\u2014" not in s, f"{where}: use no em dash")


RELATED = ("scores", "drugs", "protocols", "consent")
MIN_WORDS = 150


def notes(mod):
    """(id, meta, body, verify, used sources) for each note of one specialty, in the order of the file"""
    raw = open(os.path.join(HERE, "notes", mod + ".txt"), encoding="utf-8").read()
    parts = re.split(r"^=== (\S+)\n", raw, flags=re.M)
    need(not parts[0].strip(), f"notes/{mod}.txt: text before the first note")
    for tid, body in zip(parts[1::2], parts[2::2]):
        yield (tid,) + article.parse(body, f"{mod}/{tid}")


def build(only=None):
    import protocol_pages
    K = known_ids(); specs, topics, sources, seen, titles = [], [], dict(protocol_pages.SOURCES), set(), set()
    for mod in MODULES:
        for sid, cit in importlib.import_module(mod).SOURCES.items():
            need(ID.match(sid.replace("_", "-")), f"{mod}: bad source id {sid}")
            need(sources.get(sid, cit) == cit, f"{mod}: source id {sid} reused with different text")
            text_ok(cit, f"{mod} source {sid}", 20); sources[sid] = cit
    for mod in MODULES:
        if only and mod != only: continue
        sp = importlib.import_module(mod).SPECIALTY; need(ID.match(sp["id"]) and sp.get("name"), f"{mod}: SPECIALTY needs id and name")
        areas = []
        for tid, meta, body, verify, used in notes(mod):
            w = f"{mod}/{tid}"
            need(ID.match(tid), f"{w}: bad id"); need(tid not in seen, f"{w}: duplicate id"); seen.add(tid)
            need(set(meta) <= {"title", "area", "summary", "keywords"} | set(RELATED), f"{w}: unknown header {set(meta)}")
            for f in ("area", "title", "summary"): text_ok(meta.get(f), f"{w}.{f}", 3)
            need(meta.get("title") not in titles, f"{w}: title already used"); titles.add(meta.get("title"))
            text = article.words(body)
            need(sum(len(x.split()) for x in text) >= MIN_WORDS, f"{w}: under {MIN_WORDS} words")
            need(used, f"{w}: no source")
            for x in [y.strip(" |").replace(" |  | ", " | | ") for y in text] + verify: text_ok(x, f"{w} '{x[:40]}'", 1)
            for s in used: need(s in sources, f"{w}: unknown source {s}")
            t = {"id": tid, "specialty": sp["id"], "area": meta.get("area"), "title": meta.get("title"), "summary": meta.get("summary"),
                 "keywords": [k.strip() for k in meta.get("keywords", "").split(",") if k.strip()], "body": body, "src": used}
            if verify: t["verify"] = verify
            rel = {}
            for kind in RELATED:
                ids = [x.strip() for x in meta.get(kind, "").split(",") if x.strip()]
                for x in ids: need(not K.get(kind) or x in K[kind], f"{w}: related {kind} id '{x}' is not in the app")
                if ids: rel[kind] = ids
            if rel: t["related"] = rel
            topics.append(t)
            if t["area"] not in areas: areas.append(t["area"])
        specs.append({"id": sp["id"], "name": sp["name"], "blurb": sp.get("blurb", ""), "areas": areas, "essentials": essentials(sp["id"], K)})
    used_src = {s for t in topics for s in t["src"]}
    return {"version": VERSION, "disclaimer": DISCLAIMER, "essentials_note": ESSENTIALS_NOTE, "specialties": specs,
            "sources": {k: v for k, v in sources.items() if k in used_src}, "topics": topics}


ESSENTIALS_NOTE = ("Most asked first. The order is an editorial reading of the NMC and NBE curricula, question banks and standard textbooks "
                   "for each course, not a count from a survey of examiners. Pending review by the specialty editors.")


def essentials(spec, K):
    """the protocols, medicines and scores most asked in vivas for one specialty (viva_lists.py)"""
    import viva_lists
    lists = viva_lists.VIVA.get(spec)
    need(lists is not None, f"viva_lists: no lists for {spec}")
    out = {}
    for kind in ("protocols", "drugs", "scores"):
        ids = (lists or {}).get(kind, [])
        need(len(ids) >= 5, f"viva_lists/{spec}: needs at least 5 {kind}")
        need(len(set(ids)) == len(ids), f"viva_lists/{spec}: repeated {kind} id")
        for x in ids: need(not K.get(kind) or x in K[kind], f"viva_lists/{spec}: {kind} id '{x}' is not in the app")
        out[kind] = ids
    return out


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else None
    data = build(only)
    if errors:
        print("\n".join(errors)); print(f"{len(errors)} problem(s)"); sys.exit(1)
    if only: print(f"{only}: OK, {len(data['topics'])} topics (not written; run without an argument to write)"); sys.exit(0)
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(OUT, "a").write("\n")
    print(f"exam.json: {len(data['topics'])} topics in {len(data['specialties'])} specialties, {len(data['sources'])} sources")
