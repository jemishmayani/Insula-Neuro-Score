# -*- coding: utf-8 -*-
"""Published outcome figures shown under a result and in the guide (v0.39). Each table was read from the full paper named in "source".
Rows match the current result by total (min/max) or by result state (states); a row with neither is only shown, never highlighted.
They describe the patients in that paper, not the individual in front of the reader; the screen says so."""

def T(title, cols, rows, source, note=None): return {"title": title, "cols": cols, "rows": rows, "source": source, **({"note": note} if note else {})}
def R(cells, lo=None, hi=None, states=None):
    d = {"cells": cells}
    if lo is not None: d["min"] = lo; d["max"] = hi if hi is not None else lo
    if states: d["states"] = states
    return d

OUTCOMES = {
    "egos": T("Unable to walk unaided at 6 months", ["EGOS", "Patients"],
              [R(["1 to 3", "0.5%"], 1, 3), R(["3.5 to 4.5", "7%"], 3.5, 4.5), R(["5", "27%"], 5), R(["5.5 to 7", "52%"], 5.5, 7)],
              "van Koningsveld 2007, 762 patients"),
    "cognard": T("Findings when first seen", ["Type", "Finding"],
                 [R(["IIa", "Raised intracranial pressure in about 20%"], states=["t2"]), R(["IIb and IIa+b", "Haemorrhage in about 10%"], states=["t3", "t4"]), R(["III", "Haemorrhage in 40%"], states=["t5"]),
                  R(["IV", "Haemorrhage in about 65%"], states=["t6"]), R(["V", "Progressive myelopathy in 50%"], states=["t7"])],
                 "Cognard 1995, 205 patients", "Type I had a benign course in all but one patient."),
    "knosp": T("Complete removal at endoscopic surgery", ["Grade", "Complete removal"],
               [R(["1", "83%"], states=["s2"]), R(["2", "71%"], states=["s3"]), R(["3A", "85%"], states=["s4"]), R(["3B", "64%"], states=["s5"]), R(["4", "0%"], states=["s6"])],
               "Micko 2015, 137 patients", "One centre; results depend on the surgeon."),
    "marshall": T("Deaths before discharge", ["Category", "Deaths"],
                  [R(["Diffuse injury I", "About 10%"], states=["c1"]), R(["Diffuse injury IV", "Over 50%"], states=["c4"])],
                  "Marshall 1991, 746 patients with severe head injury", "Care has improved since 1991."),
    "koos": T("Subgroups of grade 2 (Koos and colleagues, 1998)", ["Subgroup", "Reach into the angle"],
              [R(["IIA", "Up to 10 mm"], states=[]), R(["IIB", "11 to 18 mm"], states=[])], "Koos 1998"),
    "stess": T("Deaths in hospital", ["STESS", "Deaths"], [R(["0 to 2", "3%"], 0, 2), R(["3 to 6", "39%"], 3, 6)], "Rossetti 2008, 154 patients"),
    "egris": T("Ventilated in the first week", ["EGRIS", "Patients"], [R(["0 to 2", "4%"], 0, 2), R(["5 to 7", "65%"], 5, 7)], "Walgaard 2010"),
    "bat": T("Haematoma growth", ["BAT", "Patients"], [R(["0 to 2", "11.0%"], 0, 2), R(["3 to 5", "50.8%"], 3, 5)], "Morotti 2018",
             "A score of 3 or more: sensitivity 0.50, specificity 0.89."),
    "mfisher": T("Symptomatic vasospasm", ["Grade", "Patients"], [R(["0 to 1", "24%"], states=["g0", "g1"]), R(["2", "33%"], states=["g2"]), R(["3", "33%"], states=["g3"]), R(["4", "40%"], states=["g4"])],
                 "Frontera 2006"),
    "race": T("Finding a large vessel occlusion", ["Cut-off", "Sensitivity", "Specificity"], [R(["5 or more", "0.85", "0.68"], 5, 9)], "Pérez de la Ossa 2014"),
    "lams": T("Finding a large vessel occlusion", ["Cut-off", "Sensitivity", "Specificity"], [R(["4 or more", "0.81", "0.89"], 4, 5)], "Nazliel 2008"),
    "fasted": T("Large vessel occlusion", ["FAST-ED", "Patients"], [R(["0 to 1", "Under 15%"], 0, 1), R(["2 to 3", "About 30%"], 2, 3), R(["4 or more", "About 60% or higher"], 4, 9)], "Lima 2016",
                "A score of 4 or more: sensitivity 0.60, specificity 0.89."),
    "graeb": T("Severity groups (Graeb and colleagues, 1982)", ["Graeb score", "Group"], [R(["1 to 4", "Mild"], 1, 4), R(["5 to 8", "Moderate"], 5, 8), R(["9 to 12", "Severe"], 9, 12)], "Graeb 1982"),
    "tomita": T("Goal the authors linked to each score", ["Score", "Goal"],
                [R(["2 to 3", "Long-term local control"], 2, 3), R(["4 to 5", "Middle-term control"], 4, 5), R(["6 to 7", "Short-term palliation"], 6, 7), R(["8 to 10", "Supportive care"], 8, 10)],
                "Tomita 2001", "Set before targeted drugs and immunotherapy: survival can now be longer for some tumours."),
    "pecarnu2": T("Risk of a clinically important brain injury", ["Findings", "Risk"], [R(["Intermediate group", "0.9%"], states=["mid"]), R(["No findings", "Below 0.02%"], states=["low"])], "Kuppermann 2009"),
    "pecarn2": T("Risk of a clinically important brain injury", ["Findings", "Risk"], [R(["Intermediate group", "0.8%"], states=["mid"]), R(["No findings", "Below 0.05%"], states=["low"])], "Kuppermann 2009"),
    "dragon": T("Outcome at 3 months", ["DRAGON", "Good (mRS 0–2)", "Very poor (mRS 5–6)"],
                [R(["0 to 1", "96%", "0%"], 0, 1), R(["2", "88%", "2%"], 2), R(["3", "74%", "5%"], 3), R(["4", "About 55%", "About 10%"], 4), R(["5", "About 46%", "About 17%"], 5),
                 R(["6", "About 26%", "About 32%"], 6), R(["7", "About 13%", "About 56%"], 7), R(["8", "0%", "70%"], 8), R(["9 to 10", "0%", "100%"], 9, 10)],
                "Strbian 2012, Helsinki patients", "Scores 4 to 7 were read from a graph. In the second group of patients (Basel), 1 of 14 who scored 8 had a good outcome."),
    "pcaspects": T("Basilar occlusion: favourable outcome (mRS 0–3)", ["pc-ASPECTS on CT angiography source images", "Patients"], [R(["8 to 10", "52%"], 8, 10), R(["0 to 7", "4%"], 0, 7)], "Puetz 2008, 46 patients",
                   "Small study, before modern thrombectomy."),
}
