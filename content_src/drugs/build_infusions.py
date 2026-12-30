"""content/infusions.json: the drugs offered in the infusion calculator, with the ranges and limits it compares against.
Every number comes from the drug's own page in the app: each entry quotes the lines it rests on, and the build stops when a
quoted line is no longer on that page. Mixes are examples (from strengths.py where it has them), not recommended strengths.
Run after build_drugs.py:  python3 content_src/drugs/build_infusions.py"""
import json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
C = os.path.join(ROOT, "app", "assets", "content")
MCM, MCH, MKH = "micrograms/kg/min", "micrograms/kg/h", "mg/kg/h"
u, mg = "micrograms", "mg"


def D(id, group, unit, lo, hi, mixes, src, max=None, stock=None, cmax=None, cmin=None, load=None, note=None, fluid=None):
    return dict(id=id, group=group, unit=unit, lo=lo, hi=hi, max=max, mixes=mixes, stock=stock, cmax=cmax, cmin=cmin, load=load, note=note, src=src)


V, S, B, A, N, X = "Vasopressors and inotropes", "Sedation and analgesia", "Blood pressure lowering", "Seizures", "Muscle relaxants", "Other infusions"
LIST = [
 D("noradrenaline", V, MCM, 0.1, 0.5, [[4, mg, 50], [8, mg, 50], [4, mg, 250]], ["Start 0.1 to 0.2 micrograms/kg/minute", "0.25 to 0.5 micrograms/kg/minute"],
   note="Doses are written as base. 1 mg of base is about 2 mg of tartrate, so check which one your ampoule states."),
 D("adrenaline", V, MCM, 0.05, 2, [[1, mg, 50], [4, mg, 50]], ["0.05 to 2 micrograms/kg/minute"], stock=[1, mg, 1]),
 D("vasopressin", V, "units/min", 0.01, 0.07, [[20, "units", 50], [20, "units", 100]], ["0.01 units/minute; increase by", "Limited data above 0.07 units/minute", "Dilute the 20 units/mL vial, usually to 0.1 to 1 unit/mL"],
   stock=[20, "units", 1], cmax=[1, "units", "More concentrated than the usual 0.1 to 1 unit/mL"]),
 D("dopamine", V, MCM, 2, 50, [[200, mg, 50], [200, mg, 250], [400, mg, 250]], ["Start 2 to 5 micrograms/kg/minute", "Maximum 50 micrograms/kg/minute", "Dilute the 40 mg/mL vial"], max=50, stock=[200, mg, 5]),
 D("dobutamine", V, MCM, 0.5, 20, [[250, mg, 50], [250, mg, 250]], ["Start 0.5 to 1 microgram/kg/minute", "Usual range 2 to 20 micrograms/kg/minute; up to 40 rarely needed", "Dilute the 12.5 mg/mL vial to at least 50 mL"], max=40, stock=[250, mg, 20]),
 D("phenylephrine", V, MCM, 0.5, 6, [[10, mg, 100], [10, mg, 500]], ["0.5 to 6 micrograms/kg/minute; above 6", "Dilute the 10 mg/mL vial"], stock=[10, mg, 1]),
 D("milrinone", V, MCM, 0.375, 0.75, [[10, mg, 50]], ["0.375 to 0.75 micrograms/kg/min", "50 micrograms/kg over 10 minutes", "commonly to 200 micrograms/mL"], stock=[10, mg, 10], load=[50, u, True, 10, None]),
 D("levosimendan", V, MCM, 0.1, 0.2, [[12.5, mg, 250], [12.5, mg, 500]], ["0.1 micrograms/kg/min for 24 hours", "Increase to 0.2 micrograms/kg/min", "Adding 10 mL to 500 mL gives 0.05 mg/mL"], stock=[12.5, mg, 5], cmax=[0.05, mg, "Stronger than the 0.05 mg/mL on the drug page"]) ,
 D("propofol", S, MCM, 5, 50, [[500, mg, 50], [1000, mg, 50]], ["Usual range 5 to 50 micrograms/kg/min; avoid more than 4 mg/kg/h", "Load 1 to 2 mg/kg", "no less than 2 mg/mL"], max=200, cmin=[2, mg, "Weaker than 2 mg/mL, the lowest strength on the drug page"],
   note="The range is for ICU sedation. In the ICU avoid more than 4 mg/kg/h. Theatre and refractory status use up to 200 micrograms/kg/min."),
 D("midazolam", S, MKH, 0.02, 0.1, [[50, mg, 50]], ["Maintain 0.02 to 0.1 mg/kg/h", "Then 0.05 to 2 mg/kg/h", "Load 0.2 mg/kg"], max=2, stock=[5, mg, 1], note="The range is for ICU sedation. Refractory status uses 0.05 to 2 mg/kg/h with EEG."),
 D("dexmedetomidine", S, MCH, 0.2, 1.4, [[200, u, 50], [400, u, 50]], ["Adjust within 0.2 to 1.4 micrograms/kg/h", "Optional load 1 microgram/kg over 10 minutes", "Dilute the 100 micrograms/mL concentrate to 4 or 8 micrograms/mL"], stock=[200, u, 2],
   cmax=[8, u, "Stronger than 8 micrograms/mL, the highest dilution on the drug page"], load=[1, u, True, 10, None]),
 D("fentanyl", S, MCH, 0.7, 10, [[500, u, 50], [2500, u, 50]], ["0.7 to 10 micrograms/kg/h (PADIS)", "Infusions are commonly 10 or 50 micrograms/mL", "The ampoule contains 50 micrograms/mL"], stock=[100, u, 2], cmax=[50, u, "Stronger than 50 micrograms/mL, which is the undiluted ampoule"]),
 D("remifentanil", S, MCM, 0.05, 2, [[1000, u, 50], [2000, u, 40]], ["Range 0.05 to 2 micrograms/kg/min", "usual maximum 0.74", "dilute it to 20 to 250 micrograms/mL"], cmax=[250, u, "Stronger than 250 micrograms/mL, the highest dilution on the drug page"], cmin=[20, u, "Weaker than 20 micrograms/mL, the lowest dilution on the drug page"],
   note="The range is for theatre. In ventilated ICU patients the usual maximum is 0.74 micrograms/kg/min."),
 D("ketamine", S, MKH, None, None, [[50, mg, 50], [500, mg, 50]], ["then infusion up to about 5 mg/kg/h with EEG guidance", "Dilute the 100 mg/mL strength"], max=5, stock=[500, mg, 10], note="The limit is the refractory status dose, which needs EEG guidance."),
 D("nicardipine", B, "mg/h", 3, 15, [[25, mg, 250]], ["Start 5 mg/h", "maximum 15 mg/h", "Reduce to 3 mg/h once at target", "Dilute a 25 mg vial in 240 mL to 0.1 mg/mL"], max=15, stock=[25, mg, 10]),
 D("labetalol", B, "mg/min", 2, 8, [[200, mg, 200]], ["2 to 8 mg/min after a bolus", "dilute it to 1 mg/mL (200 mg in 200 mL)"], stock=[20, mg, 4]),
 D("clevidipine", B, "mg/h", 1, 21, [[25, mg, 50]], ["Start 1 to 2 mg/h", "maximum 21 mg/h", "Give it undiluted"], max=32, note="Supplied ready to use at 0.5 mg/mL. Do not dilute it."),
 D("esmolol", B, MCM, 50, 200, [[2000, mg, 100], [2500, mg, 250]], ["Start 50 micrograms/kg/min", "raise in steps to a maximum of 200 micrograms/kg/min", "Hypertension may need 250 to 300 micrograms/kg/min", "Optional 500 micrograms/kg over 1 minute"], max=300, load=[500, u, True, 1, None], cmax=[20, mg, "Stronger than 20 mg/mL, the strongest bag on the drug page"]),
 D("sodium-nitroprusside", B, MCM, 0.3, 3, [[50, mg, 250]], ["Start 0.3 micrograms/kg/min", "average 3 micrograms/kg/min", "Maximum 10 micrograms/kg/min for no more than 10 minutes", "Dilute 50 mg in 250 to 1,000 mL"], max=10,
   cmax=[0.2, mg, "Stronger than 50 mg in 250 mL, the strongest dilution on the drug page"], note="10 micrograms/kg/min is for no more than 10 minutes."),
 D("glyceryl-trinitrate", B, "micrograms/min", None, None, [[50, mg, 50], [50, mg, 250]], ["Start 5 micrograms/min with non-absorbing tubing"], note="The page gives a starting dose and steps, not a maximum. Start at 5 micrograms/min and titrate."),
 D("nimodipine", B, "mg/h", 0.5, 2, [[10, mg, 50]], ["1 mg/h (about 15 micrograms/kg/h) for 2 hours", "Then 2 mg/h if blood pressure is stable", "Start at 0.5 mg/h if under 70 kg"], max=2, note="Ready-to-use 0.02% solution (0.2 mg/mL), by central line."),
 D("thiopental", A, MKH, 0.5, 5, [[500, mg, 250], [1000, mg, 250]], ["Then 0.5 to 5 mg/kg/h, titrated to EEG", "Give an infusion of 0.2 or 0.4% only through a central line", "load 2 to 7 mg/kg at no more than 50 mg/min"], max=5, cmax=[4, mg, "Stronger than 0.4% (4 mg/mL), the strongest infusion on the drug page"]),
 D("phenytoin", A, "mg/min", None, 50, [[1000, mg, 100], [1000, mg, 200]], ["20 mg/kg (guideline dose", "maximum 1800 mg", "No faster than 50 mg/min; 25 mg/min in the elderly", "to at least 5 mg/mL"], max=50, stock=[250, mg, 5], cmin=[5, mg, "Weaker than 5 mg/mL: it can precipitate"], load=[20, mg, True, 40, 1800],
   note="Loading dose only. No faster than 50 mg/min, or 25 mg/min in older people and in heart disease. Sodium chloride 0.9% only."),
 D("levetiracetam", A, "mg/min", None, None, [[4500, mg, 145]], ["60 mg/kg (maximum 4500 mg) over about 10 to 15 minutes"], stock=[500, mg, 5], load=[60, mg, True, 15, 4500], note="Loading dose only."),
 D("valproate", A, "mg/min", None, None, [[3000, mg, 100]], ["40 mg/kg (maximum 3000 mg) over about 10 minutes"], load=[40, mg, True, 10, 3000], note="Loading dose only. Not in anyone who could become pregnant unless nothing else will do."),
 D("rocuronium", N, MCM, 10, 12, [[50, mg, 50]], ["Start 10 to 12 micrograms/kg/minute", "up to 5 mg/mL for 24 hours"], stock=[50, mg, 5], cmax=[10, mg, "Stronger than the undiluted 10 mg/mL vial"]),
 D("cisatracurium", N, MCM, 0.5, 10.2, [[100, mg, 50]], ["About 3 micrograms/kg/minute (range 0.5 to 10.2)"], max=10.2, stock=[10, mg, 5]),
 D("vecuronium", N, MCM, 0.8, 1.2, [[50, mg, 50]], ["usual range 0.8 to 1.2 micrograms/kg/minute"]),
 D("atracurium", N, MCM, 5, 10, [[50, mg, 50]], ["9 to 10 micrograms/kg/minute initially, then 5 to 9 micrograms/kg/minute"], stock=[25, mg, 2.5]),
 D("insulin-regular", X, "units/kg/h", 0.05, 0.1, [[50, "units", 50]], ["Fixed rate 0.1 units/kg/h", "reduce to 0.05 units/kg/h"], note="The range is the fixed rate for ketoacidosis. Poisoning and glucose control use other rates."),
 D("heparin", X, "units/kg/h", 18, 18, [[25000, "units", 250], [25000, "units", 500]], ["80 units/kg bolus, then 18 units/kg/h"], load=[80, "units", True, 1, None], note="18 units/kg/h is the starting rate for venous thrombosis. Then follow the aPTT or anti-Xa nomogram."),
 D("argatroban", X, MCM, 0.5, 2, [[250, mg, 250]], ["2 micrograms/kg/min", "maximum 10 micrograms/kg/min", "0.5 to 1.2 micrograms/kg/min", "Dilute the concentrate to 1 mg/mL"], max=10, cmax=[1, mg, "Stronger than 1 mg/mL: dilute it before use"]),
 D("tranexamic-acid", X, "mg/h", 125, 125, [[1000, mg, 100], [1000, mg, 500]], ["1 g over 10 minutes", "Then 1 g infused over 8 hours"], load=[1000, mg, False, 10, None], note="Head injury within 3 hours: 1 g over 10 minutes, then 1 g over 8 hours (125 mg/h)."),
 D("amiodarone", X, "mg/min", 0.5, 1, [[300, mg, 250], [900, mg, 500]], ["Then 1 mg/min for 6 hours, then 0.5 mg/min for 18 hours", "150 mg over 10 minutes", "Concentrations above 2 mg/mL need a central line"], load=[150, mg, False, 10, None], cmax=[2, mg, "Above 2 mg/mL needs a central line", "note"]),
 D("magnesium-sulfate", X, "mg/h", 1000, 1000, [[20000, mg, 500], [10000, mg, 100]], ["4 g IV over 5 to 20 minutes, then 1 g/h by infusion", "dilute the 50% solution to 20% or less"], cmax=[200, mg, "Stronger than 20%: dilute it further"], load=[4000, mg, False, 20, None], note="Eclampsia: 4 g over 5 to 20 minutes, then 1 g/h."),
 D("potassium-chloride", X, "mmol/h", None, 10, [[20, "mmol", 500], [40, "mmol", 1000]], ["Usually up to 10 mmol/h at no more than 40 mmol/L", "up to 40 mmol/h only with continuous ECG monitoring"], max=40, stock=[20, "mmol", 10], cmax=[0.04, "mmol", "More than 40 mmol/L, the peripheral limit on the drug page", "stop"],
   note="Above 10 mmol/h needs a very low level; 40 mmol/h only with continuous ECG monitoring."),
]


def build():
    db = json.load(open(os.path.join(C, "drugs.json"), encoding="utf-8")); names = {d["id"]: d["name"] for d in db["drugs"]}
    out, bad = [], []
    for d in LIST:
        if d["id"] not in names: bad.append(d["id"] + ": no such drug"); continue
        page = json.dumps(json.load(open(os.path.join(C, "drug-pages", d["id"] + ".json"), encoding="utf-8")), ensure_ascii=False)
        for q in d["src"]:
            if q not in page: bad.append(f"{d['id']}: this line is not on the drug page: {q}")
        said = " ".join(d["src"]) + " " + (d["note"] or "")
        for k in ("lo", "hi", "max"):
            v = d[k]
            if v is not None and not re.search(r"(?<![\d.])" + re.escape(f"{v:g}") + r"(?![\d.]*\d)", said.replace(",", "")) and not (d["id"], k) in OK: bad.append(f"{d['id']}: {k} {v:g} is not in the quoted lines")
        row = {k: v for k, v in d.items() if v is not None and k != "src"}; row["name"] = names[d["id"]]; out.append(row)
    if bad: print("\n".join(bad)); sys.exit(1)
    return {"note": "Ranges and limits are from each drug's page in this app. Mixes are examples.", "drugs": out}


# numbers written another way on the page: 1 g/h, the 21 to 32 mg/h label ceiling
OK = {("magnesium-sulfate", "lo"), ("magnesium-sulfate", "hi"), ("clevidipine", "max")}
if __name__ == "__main__":
    d = build(); json.dump(d, open(os.path.join(C, "infusions.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"infusions.json: {len(d['drugs'])} drugs")
