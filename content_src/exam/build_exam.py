"""Insula Neuro Score — Exam & viva topics.
Writes app/assets/content/exam.json from one module per specialty (neurology.py, neurosurgery.py,
neuroanaesthesia.py, neurocritical.py). Each module defines SPECIALTY, SOURCES and TOPICS (schema below).
Run: python3 content_src/exam/build_exam.py   (validates; exits 1 on any problem)

Topic schema:
  {"id": "kebab-case, unique across all specialties",
   "area": "sub-heading inside the specialty, e.g. 'Stroke' or 'Spine'",
   "title": "short title",
   "summary": "one sentence: what the examiner wants you to know",
   "keywords": ["search words, abbreviations, synonyms"],
   "points": [{"text": "one key fact, a full sentence", "src": ["source ids"]}],      # 4-10
   "viva": [...],   # old self-test questions; still validated if present but no longer written to exam.json
   "pitfalls": ["common mistakes in exams or on the ward"],     # optional
   "verify": ["points that rest on general teaching, to check"],  # optional
   "related": {"scores": [...], "drugs": [...], "protocols": [...], "consent": [...]}}   # optional, ids in the app
"""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "app", "assets", "content", "exam.json")
sys.path.insert(0, HERE)
MODULES = ["neurology", "neurosurgery", "neuroanaesthesia", "neurocritical"]
VERSION = "2026-12-18"
DISCLAIMER = ("Revision notes for exams and vivas, drawn from the cited guidelines, trials and textbooks. "
              "Not a protocol: follow current guidelines and your hospital's policy. Pending independent clinical review.")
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


def build(only=None):
    K = known_ids(); specs, topics, sources, seen = [], [], {}, set()
    for mod in MODULES:
        if not os.path.exists(os.path.join(HERE, mod + ".py")): continue
        if only and mod != only: continue
        m = importlib.import_module(mod)
        sp = m.SPECIALTY; need(ID.match(sp["id"]) and sp.get("name"), f"{mod}: SPECIALTY needs id and name")
        for sid, cit in m.SOURCES.items():
            need(ID.match(sid.replace("_", "-")), f"{mod}: bad source id {sid}")
            need(sid not in sources or sources[sid] == cit, f"{mod}: source id {sid} reused with different text")
            text_ok(cit, f"{mod} source {sid}", 20); sources[sid] = cit
        areas = []
        for t in m.TOPICS:
            w = f"{mod}/{t.get('id')}"
            need(ID.match(t.get("id", "")), f"{w}: bad id"); need(t["id"] not in seen, f"{w}: duplicate id"); seen.add(t["id"])
            for f in ("area", "title", "summary"): text_ok(t.get(f), f"{w}.{f}", 3)
            need(set(t) <= {"id", "area", "title", "summary", "keywords", "points", "viva", "pitfalls", "verify", "related"}, f"{w}: unknown keys {set(t) - {'id','area','title','summary','keywords','points','viva','pitfalls','verify','related'}}")
            need(isinstance(t.get("keywords"), list), f"{w}: keywords list")
            pts, vv = t.get("points", []), t.get("viva", [])
            need(3 <= len(pts) <= 12, f"{w}: needs 3-12 points"); need(len(vv) <= 10, f"{w}: at most 10 viva questions")
            used = set()
            for i, p in enumerate(pts):
                text_ok(p.get("text"), f"{w}.points[{i}]"); need(p.get("src"), f"{w}.points[{i}]: no source"); used |= set(p.get("src", []))
            for i, v in enumerate(vv):
                text_ok(v.get("q"), f"{w}.viva[{i}].q"); text_ok(v.get("a"), f"{w}.viva[{i}].a"); need(v.get("src"), f"{w}.viva[{i}]: no source")
                for s_ in v.get("src", []): need(s_ in sources, f"{w}.viva[{i}]: unknown source {s_}")
            for i, x in enumerate(t.get("pitfalls", []) + t.get("verify", [])): text_ok(x, f"{w} pitfall/verify {i}")
            for s in used: need(s in sources, f"{w}: unknown source {s}")
            low = [p["text"].lower() for p in pts]
            need(len(set(low)) == len(low), f"{w}: repeated point")
            for kind, ids in (t.get("related") or {}).items():
                need(kind in K, f"{w}: related kind {kind}")
                for x in ids:
                    need(not K.get(kind) or x in K[kind], f"{w}: related {kind} id '{x}' is not in the app")
            t = dict(t); t.pop("viva", None); t["specialty"] = sp["id"]; t["src"] = sorted(used); topics.append(t)
            if t["area"] not in areas: areas.append(t["area"])
        specs.append({"id": sp["id"], "name": sp["name"], "blurb": sp.get("blurb", ""), "areas": areas, "essentials": essentials(sp["id"], K)})
    used_src = set()
    for t in topics: used_src |= set(t["src"])
    sources = {k: v for k, v in sources.items() if k in used_src}
    return {"version": VERSION, "disclaimer": DISCLAIMER, "essentials_note": ESSENTIALS_NOTE, "specialties": specs, "sources": sources, "topics": topics}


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
