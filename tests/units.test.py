"""Every value written in two unit systems ({{SI ~ conventional}}) must agree, number by number."""
import json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
L = json.load(open(os.path.join(R, "app/assets/content/library.json"), encoding="utf-8"))
SUB = [("urea nitrogen", 0.357), ("bun", 0.357), ("urea", 0.1665), ("glucose", 0.0555), ("calcium", 0.2495), ("magnesium", 0.4114), ("phosphate", 0.3229), ("lactate", 0.111)]
def factor(si, cv, row):
    row = row.lower()
    if "mmol/L" in si and "mEq/L" in cv: return 1
    if "mmol/L" in si and "mg/dL" in cv: return next(f for k, f in SUB if k in row)
    for a, b, f in (("°C", "°F", None), ("micromol/L", "mg/dL", 17.1 if "bilirubin" in row else 88.4), ("g/L", "mg/dL", .01), ("g/L", "g/dL", 10), ("kPa", "mmHg", .1333), ("cm", "in", 2.54), ("kg", "lb", .4536), ("kJ", "kcal", 4.184),
                    ("10^9/L", "per mm3", .001), ("pmol/L", "pg/mL", .7378), ("nmol/L", "micrograms/dL", 27.59), ("micrograms/L", "ng/mL", 1)):
        if a in si and b in cv: return f
    raise SystemExit(f"no factor for {si} ~ {cv} in {row}")
def nums(s): return [float(x.replace(",", "")) for x in re.findall(r"(?<![\d^/])-?\d[\d,]*(?:\.\d+)?", s.replace("x 10^9/L", "").replace("per mm3", ""))]
bad, n = [], 0
for t in L["topics"]:
    for b in t["body"]:
        for r in b.get("t", {}).get("rows", []):
            for c in r:
                for si, cv in re.findall(r"\{\{(.+?) ~ (.+?)\}\}", c):
                    n += 1
                    if "0.03 x" in si: continue
                    a, d, f = nums(si), nums(cv), factor(si, cv, b["t"]["title"] + " " + r[0] + " " + " ".join(b["t"]["cols"]))
                    ok = len(a) == len(d)
                    for x, y in zip(a, d):
                        if f is None: w = (y * 5 / 9) if "higher" in si else (y - 32) * 5 / 9; ok &= abs(x - w) < .12
                        else: ok &= abs(x - y * f) <= max(.06 * abs(x), .051 * f if f > 1 else .006) or y == int(y) and abs(y - x / f) <= .51
                    if not ok: bad.append((t["id"], r[0], si, cv))
print(f"{n} values in two units, {len(bad)} do not agree"); [print("  ", *x) for x in bad]
sys.exit(1 if bad or n < 100 else 0)
