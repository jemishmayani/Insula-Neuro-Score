#!/usr/bin/env python3
"""content/reads.json: the list behind Today's read on Home.
One line per protocol, exam note and readable library page: [link, theme, title, summary, minutes]. The order is fixed and mixes the themes, so
neighbouring days bring different subjects; the app picks the line for the date, and every page comes once in a full round.
Run after the drug and exam builds:  python3 tools/build_reads.py"""
import hashlib, json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
C = os.path.join(ROOT, "app", "assets", "content")
sys.path.insert(0, os.path.join(ROOT, "content_src"))
import article
WPM = 200


def minutes(body): return max(1, round(sum(len(x.split()) for x in article.words(body)) / WPM))


def short(title): return title.split(": ")[0]


def build():
    D = json.load(open(os.path.join(C, "drugs.json"))); E = json.load(open(os.path.join(C, "exam.json"))); L = json.load(open(os.path.join(C, "library.json")))
    theme = {t: c["title"] for c in D["clusters"] for t in c["topics"]}
    spec = {s["id"]: s["name"] for s in E["specialties"]}
    rows = {}
    for t in D["topics"]: rows.setdefault("Protocols", []).append(["#/drugs/t/" + t["id"], theme.get(t["id"], "Protocol"), short(t["title"]), t["summary"], minutes(t["body"])])
    for t in E["topics"]: rows.setdefault(spec[t["specialty"]], []).append(["#/exam/t/" + t["id"], spec[t["specialty"]], t["title"], t["summary"], minutes(t["body"])])
    # library pages worth reading through: examination, trials and comparisons, not lookup tables or leaflets
    lib = {s["id"]: s["name"] for s in L["specialties"]}
    for t in L["topics"]:
        if t["specialty"] in ("examination", "evidence", "compare") and not t["id"].startswith("gl-"): rows.setdefault(lib[t["specialty"]], []).append(["#/library/t/" + t["id"], t["area"], t["title"], t["summary"], minutes(t["body"])])
    # each kind is shuffled by a fixed key, then spread evenly over the round
    spread = []
    for kind, xs in rows.items():
        xs.sort(key=lambda r: hashlib.sha1(r[0].encode()).hexdigest())
        spread += [((i + 0.5) / len(xs), kind, r) for i, r in enumerate(xs)]
    return [r for _, _, r in sorted(spread, key=lambda x: (x[0], x[1]))]


if __name__ == "__main__":
    out = build(); p = os.path.join(C, "reads.json")
    with open(p, "w", encoding="utf-8") as f: f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n]\n")
    print(f"reads.json: {len(out)} pages")
