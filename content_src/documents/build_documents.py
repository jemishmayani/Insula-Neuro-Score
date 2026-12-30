"""content/documents.json: the document templates, from templates.txt.
A template is plain text the user can change on the phone: `# Heading`, `Label:` (a field to fill in), `Label: [a | b]` (choices
to tap, with room to type), and any other line is printed as it stands. Run: python3 content_src/documents/build_documents.py"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "..", "..", "app", "assets", "content", "documents.json")
ORDER = ["Admission", "Progress notes", "Operative notes", "Counselling", "Discharge", "Referral", "Handover", "Procedures"]


def build():
    raw = open(os.path.join(H, "templates.txt"), encoding="utf-8").read(); parts = re.split(r"^=== (\S+)\n", raw, flags=re.M); out, bad = [], []
    for tid, t in zip(parts[1::2], parts[2::2]):
        head, body = t.split("\n---\n", 1); m = dict(l.split(": ", 1) for l in head.strip().split("\n"))
        if m["section"] not in ORDER: bad.append(tid + ": unknown section")
        if "\u2014" in t: bad.append(tid + ": use no em dash")
        if body.count("[") != body.count("]"): bad.append(tid + ": brackets do not match")
        if re.search(r"no complaints|not responsible|waive|will not hold|cannot be blamed", t, re.I): bad.append(tid + ": no liability-waiver wording")
        out.append({"id": tid, "title": m["title"], "section": m["section"], "summary": m["summary"], "text": body.strip("\n")})
    if len({x["id"] for x in out}) != len(out): bad.append("duplicate id")
    if bad: print("\n".join(bad)); sys.exit(1)
    return {"sections": ORDER, "templates": out}


if __name__ == "__main__":
    d = build(); json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(f"documents.json: {len(d['templates'])} templates")
