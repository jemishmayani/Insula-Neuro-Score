"""Insula Neuro Score: v0.29 additions: neuro anaesthesia and perioperative care (new group), thrombolysis
outcome and bleeding risk, SAH and unruptured aneurysm tools, cerebral amyloid angiopathy, GBS respiratory
risk and paediatric head injury rules.
Each item was checked against the sources in its `sources` field (verification notes: tools/evidence.py).
Descriptors are paraphrased in original wording. Risk figures are given only where the cited source reports them.
Items considered and not implemented, with the reason: WITHHELD_V29 below."""
from library import o, single, yn, st, conf, score

REVIEWED = "2026-12-18"


def mk(**k):
    d = score(**k); d["lastReviewed"] = REVIEWED; return d


def C(text, major=False):
    return {"text": text, "importance": "major"} if major else {"text": text}


def YN(id, label, short, help=None, points=1):
    return yn(id, label, short, yes="Yes", no="No", help=help, points=points)


RULE = lambda label: {"type": "decision-rule", "typeLabel": label, "meter": False}
PROG = lambda label, meter=True: {"type": "prognostic-category", "typeLabel": label, "meter": meter}
GRADE = lambda label: {"type": "examination-grade", "typeLabel": label, "meter": False}

SEDAN_SRC = {"citation": "Strbian D, Engelter S, Michel P, et al. Symptomatic intracranial hemorrhage after stroke thrombolysis: the SEDAN score. Ann Neurol. 2012;71(5):634-641.", "doi": "10.1002/ana.23546"}
DRAGON_SRC = {"citation": "Strbian D, Meretoja A, Ahlhelm FJ, et al. Predicting outcome of IV thrombolysis-treated ischemic stroke patients: the DRAGON score. Neurology. 2012;78(6):427-432."}
OSAH_SRC = {"citation": "Perry JJ, Stiell IG, Sivilotti ML, et al. Clinical decision rules to rule out subarachnoid hemorrhage for acute headache. JAMA. 2013;310(12):1248-1255.", "doi": "10.1001/jama.2013.278018"}
OSAH_VAL = {"citation": "Perry JJ, Sivilotti MLA, Sutherland J, et al. Validation of the Ottawa Subarachnoid Hemorrhage Rule in patients with acute headache. CMAJ. 2017;189(45):E1379-E1385."}
VASO_SRC = {"citation": "de Oliveira Manoel AL, Jaja BN, Germans MR, et al. The VASOGRADE: a simple grading scale for prediction of delayed cerebral ischemia after subarachnoid hemorrhage. Stroke. 2015;46(7):1826-1831.", "doi": "10.1161/STROKEAHA.115.008728"}
PHASES_SRC = {"citation": "Greving JP, Wermer MJH, Brown RD Jr, et al. Development of the PHASES score for prediction of risk of rupture of intracranial aneurysms: a pooled analysis of six prospective cohort studies. Lancet Neurol. 2014;13(1):59-66."}
BOSTON_SRC = {"citation": "Charidimou A, Boulouis G, Frosch MP, et al. The Boston criteria version 2.0 for cerebral amyloid angiopathy: a multicentre MRI-neuropathology diagnostic accuracy study. Lancet Neurol. 2022;21(8):714-725.", "doi": "10.1016/S1474-4422(22)00208-3"}
EGRIS_SRC = {"citation": "Walgaard C, Lingsma HF, Ruts L, et al. Prediction of respiratory insufficiency in Guillain-Barré syndrome. Ann Neurol. 2010;67(6):781-787.", "doi": "10.1002/ana.21976"}
EGRIS_VAL = {"citation": "Doets AY, Walgaard C, Lingsma HF, et al. International validation of the Erasmus Guillain-Barré Syndrome Respiratory Insufficiency Score. Ann Neurol. 2022;91(4):521-531.", "doi": "10.1002/ana.26312"}
MEGOS_SRC = {"citation": "Walgaard C, Lingsma HF, Ruts L, van Doorn PA, Steyerberg EW, Jacobs BC. Early recognition of poor prognosis in Guillain-Barré syndrome. Neurology. 2011;76(11):968-975.", "doi": "10.1212/WNL.0b013e3182104407"}
APFEL_SRC = {"citation": "Apfel CC, Läärä E, Koivuranta M, Greim CA, Roewer N. A simplified risk score for predicting postoperative nausea and vomiting: conclusions from cross-validations between two centers. Anesthesiology. 1999;91(3):693-700."}
RCRI_SRC = {"citation": "Lee TH, Marcantonio ER, Mangione CM, et al. Derivation and prospective validation of a simple index for prediction of cardiac risk of major noncardiac surgery. Circulation. 1999;100(10):1043-1049.", "doi": "10.1161/01.cir.100.10.1043"}
SY_SRC = {"citation": "Samsoon GL, Young JR. Difficult tracheal intubation: a retrospective study. Anaesthesia. 1987;42(5):487-490."}
MALL_SRC = {"citation": "Mallampati SR, Gatt SP, Gugino LD, et al. A clinical sign to predict difficult tracheal intubation: a prospective study. Can Anaesth Soc J. 1985;32(4):429-434."}
CL_SRC = {"citation": "Cormack RS, Lehane J. Difficult tracheal intubation in obstetrics. Anaesthesia. 1984;39(11):1105-1111.", "doi": "10.1111/j.1365-2044.1984.tb08932.x"}
YL_SRC = {"citation": "Yentis SM, Lee DJH. Evaluation of an improved scoring system for the grading of direct laryngoscopy. Anaesthesia. 1998;53(11):1041-1044."}
PECARN_SRC = {"citation": "Kuppermann N, Holmes JF, Dayan PS, et al. Identification of children at very low risk of clinically-important brain injuries after head trauma: a prospective cohort study. Lancet. 2009;374(9696):1160-1170.", "doi": "10.1016/S0140-6736(09)61558-0"}

# Considered for v0.29 and not implemented: (name, abbreviation, category, reason category, reason)
WITHHELD_V29 = {
    "asaps": ("ASA Physical Status Classification", "ASA PS", "anaesthesia", "Licensing",
              "The American Society of Anesthesiologists publishes the classification and its examples table, and other bodies reproduce it with ASA permission. Not implemented until reproduction terms are confirmed."),
    "aldrete": ("Modified Aldrete recovery score", "Modified Aldrete", "anaesthesia", "Verification",
                "The circulation item is reproduced in different forms (blood pressure within 20 mmHg, within 20% or heart rate bands) and the discharge threshold is given as 8 or 9 in different sources; the 1995 paper was not seen in full."),
    "hat": ("Hemorrhage After Thrombolysis score", "HAT score", "stroke", "Verification",
            "Point values are only in an image table in the primary paper, and reproductions give the middle NIHSS band as 15–19 or 15–20, so the band boundary could not be confirmed."),
    "elapss": ("ELAPSS score for growth of unruptured intracranial aneurysms", "ELAPSS", "sah", "Verification",
               "The points for earlier subarachnoid haemorrhage and the age term, and the growth risk table, could not be confirmed against the primary paper."),
    "megos": ("Modified Erasmus GBS Outcome Score", "mEGOS", "neurology", "Verification",
              "Category cut-offs and points are only in an image table in the primary paper, and the probabilities are only plotted; not implemented until both can be confirmed."),
    "cpot": ("Critical-care Pain Observation Tool", "CPOT", "neurocritical", "Licensing",
             "Reproduction terms of the tool were not confirmed."),
    "bps": ("Behavioural Pain Scale", "BPS", "neurocritical", "Licensing",
            "Reproduction terms of the scale were not confirmed."),
    "mgadl": ("Myasthenia Gravis Activities of Daily Living profile", "MG-ADL", "neurology", "Licensing",
              "Reproduction terms of the instrument were not confirmed."),
    "stopbang": ("STOP-Bang questionnaire", "STOP-Bang", "anaesthesia", "Licensing",
                 "The questionnaire is copyrighted with terms of use set by its owner; not implemented until permission is confirmed."),
}


def per_total(rows, tone_of, fmt_label, fmt_summary, detail=None):
    """rows: [(lo, hi, figure text)] → rules + states with meter bounds."""
    rules, states = [], []
    for i, (lo, hi, fig) in enumerate(rows):
        sid = "t%d" % i
        rules.append({"when": "total <= %s" % hi, "state": sid} if i < len(rows) - 1 else {"state": sid})
        rng = str(lo) if lo == hi else "%s–%s" % (lo, hi)
        states.append(st(sid, tone_of(lo), fmt_label(lo, hi), fmt_summary(lo, hi, fig), rng, detail, lo, hi))
    return rules, states


def build():
    L = []

    # =====================================================================================  STROKE: THROMBOLYSIS
    # ---------------------------------------------------------------- SEDAN
    sedan_rows = [(0, 0, "1.4% (derivation) and 1.0% (validation)"), (1, 1, "2.9% and 3.5%"), (2, 2, "8.5% and 5.1%"), (3, 3, "12.2% and 9.2%"),
                  (4, 4, "21.7% and 16.9%"), (5, 5, "33.3% and 27.8%"), (6, 6, None)]
    r, s = per_total(sedan_rows, lambda t: "low" if t <= 1 else "moderate" if t <= 3 else "high", lambda lo, hi: "SEDAN %d" % lo,
                     lambda lo, hi, f: ("Symptomatic intracranial haemorrhage after thrombolysis in the original cohorts: %s." % f) if f else
                     "Highest score. The original publication does not report a rate for a score of 6; at 5 it was 33.3% (derivation) and 27.8% (validation).",
                     "A group-level association in the derivation and validation cohorts, not an individual prediction. Do not withhold thrombolysis because of the score alone.")
    L.append(mk(id="sedan", name="SEDAN Score", abbreviation="SEDAN", aliases=["sedan", "sich", "symptomatic ich", "post tpa haemorrhage", "post-tpa hemorrhage", "thrombolysis bleeding", "alteplase bleeding", "haemorrhagic transformation", "hemorrhagic transformation"],
        category="stroke", subcategory="Thrombolysis risk", specialties=["Stroke", "Neurology", "Emergency Medicine", "Neurocritical Care"],
        version={"label": "SEDAN (Strbian et al. 2012)", "detail": "Blood Sugar on admission (8.1–12.0 mmol/L = 1, over 12.0 mmol/L = 2), Early infarct signs on admission CT (1), hyperDense cerebral artery sign (1), Age over 75 years (1) and NIHSS 10 or more on admission (1). Total 0–6. Derived in 974 patients at one Finnish centre and validated in 828 patients from three Swiss centres."},
        purpose="Estimates the risk of symptomatic intracranial haemorrhage in patients with ischaemic stroke treated with intravenous thrombolysis.", intendedPopulation="Adults with anterior or posterior circulation ischaemic stroke treated with intravenous thrombolysis.",
        resultPresentation=PROG("Bleeding risk group"),
        calculatorNotice={"tone": "info", "title": "Admission values, plain CT", "message": "Use the glucose, CT findings and NIHSS from admission, before treatment. The hyperdense artery sign and early infarct signs are scored separately."},
        inputDefinitions=[single("glu", "Blood glucose on admission", "Glucose", [o("lo", "8.0 mmol/L or less (144 mg/dL or less)", 0, "≤8.0"), o("mid", "8.1–12.0 mmol/L (145–216 mg/dL)", 1, "8.1–12.0"), o("hi", "Over 12.0 mmol/L (over 216 mg/dL)", 2, ">12.0")]),
                          YN("eis", "Early infarct signs on admission CT", "Early infarct signs", "Early hypoattenuation, loss of grey-white differentiation or swelling in the affected territory."),
                          YN("dense", "Hyperdense cerebral artery sign on admission CT", "Hyperdense artery", "For example a hyperdense middle cerebral artery."),
                          YN("age", "Age over 75 years", "Age >75"), YN("nih", "NIHSS 10 or more on admission", "NIHSS ≥10")],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 6}, "display": "{total}", "share": "SEDAN {total}"},
        interpretationRules=r, resultStates=s,
        clinicalContext=[C("Each point roughly corresponds to a stepwise rise in symptomatic haemorrhage risk; the score was externally validated in the original publication.", True),
                         C("Uses only information available before treatment, so it can be calculated at the bedside before or soon after thrombolysis.")],
        clinicalInsights=[{"when": "total >= 4", "importance": "major", "text": "High end of the score. Watch closely for neurological worsening after treatment, and re-image urgently if it occurs."},
                          {"text": "Glucose counts twice the weight of the other items above 12.0 mmol/L; check the unit of the laboratory value."}],
        limitations=[C("Derived and validated in alteplase-treated cohorts; not designed for thrombectomy or tenecteplase decisions.", True),
                     "A group-level estimate. It was not validated as a reason to withhold thrombolysis.", "Early infarct signs and hyperdense artery signs on CT vary between readers."],
        confounders=conf(("Stress hyperglycaemia", "Raises the glucose item without known diabetes."), ("CT reading", "Subtle early infarct signs are missed or over-called."), ("Unit mix-up", "mg/dL and mmol/L bands differ by a factor of 18.")),
        whatItDoesNotTellYou=["Functional outcome (see DRAGON).", "Whether an individual patient will bleed.", "Whether to give or withhold thrombolysis."],
        commonErrors=["Counting a hyperdense artery sign as an early infarct sign (they are separate items).", "Using a glucose value taken after treatment started.", "Mixing mg/dL and mmol/L bands."],
        guideSections={"what": "A 0–6 score from admission glucose, early infarct signs, hyperdense artery sign, age over 75 and NIHSS 10 or more.", "whenToUse": "Ischaemic stroke treated, or being considered for treatment, with intravenous thrombolysis, to estimate symptomatic haemorrhage risk.",
                       "howToPerform": "Take the admission glucose and NIHSS and the admission plain CT. Score glucose 0, 1 or 2 and one point for each other item present. Sum.",
                       "clinicalContext": "A help in explaining risk and planning monitoring. It does not replace the treatment decision."},
        sources=[SEDAN_SRC], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- DRAGON
    dragon_rows = [(0, 1, "good outcome (mRS 0–2) 96%, miserable outcome (mRS 5–6) 0%"), (2, 2, "good outcome 88%, miserable outcome 2%"), (3, 3, "good outcome 74%, miserable outcome 5%"),
                   (4, 7, None), (8, 8, "good outcome 0%, miserable outcome 70%"), (9, 10, "good outcome 0%, miserable outcome 100%")]
    tones = {0: "low", 2: "low", 3: "mild", 4: "moderate", 8: "high", 9: "critical"}
    r, s = per_total(dragon_rows, lambda t: tones[t], lambda lo, hi: "DRAGON {total}",
                     lambda lo, hi, f: ("At 3 months in the original publication: %s." % f) if f else
                     "Intermediate scores: outcome worsens with each point. See the published figures below.",
                     "A group-level association with 3-month outcome after intravenous alteplase, not an individual prediction. Integrate with the full clinical picture.")
    L.append(mk(id="dragon", name="DRAGON Score", abbreviation="DRAGON", aliases=["dragon", "post tpa outcome", "thrombolysis outcome", "alteplase outcome", "stroke prognosis", "ivt outcome"],
        category="stroke", subcategory="Thrombolysis risk", specialties=["Stroke", "Neurology", "Emergency Medicine"],
        version={"label": "DRAGON (Strbian et al. 2012)", "detail": "(Hyper)Dense artery sign or early infarct signs on admission CT (either 1, both 2), pre-stroke mRS over 1 (1), Age (65–79 = 1, 80 or over = 2), Glucose over 8 mmol/L (1), Onset-to-treatment over 90 minutes (1), NIHSS (5–9 = 1, 10–15 = 2, over 15 = 3). Total 0–10. Outcome at 3 months: good = mRS 0–2, miserable = mRS 5–6. Derived in 1319 patients (Helsinki), validated in 330 (Basel). The MRI-DRAGON variant is a different score."},
        purpose="Estimates 3-month functional outcome in ischaemic stroke treated with intravenous thrombolysis, from pre-treatment information.", intendedPopulation="Adults with ischaemic stroke treated with intravenous alteplase (not studied in basilar artery occlusion).",
        resultPresentation=PROG("Outcome risk group"),
        calculatorNotice={"tone": "info", "title": "Pre-treatment information only", "message": "Score the admission CT, pre-stroke mRS, age, glucose, onset-to-treatment time and baseline NIHSS."},
        inputDefinitions=[single("ct", "Admission CT: hyperdense cerebral artery sign and early infarct signs", "CT signs", [o("none", "Neither", 0, "neither"), o("one", "One of the two", 1, "one"), o("both", "Both", 2, "both")]),
                          YN("prem", "Pre-stroke modified Rankin Scale over 1", "Pre-stroke mRS >1"),
                          single("age", "Age", "Age", [o("lt65", "Under 65 years", 0, "<65"), o("65", "65–79 years", 1, "65–79"), o("80", "80 years or over", 2, "≥80")]),
                          YN("glu", "Baseline glucose over 8 mmol/L (over 144 mg/dL)", "Glucose >8"), YN("ott", "Onset-to-treatment time over 90 minutes", "OTT >90 min"),
                          single("nih", "Baseline NIHSS", "NIHSS", [o("0", "0–4", 0, "0–4"), o("5", "5–9", 1, "5–9"), o("10", "10–15", 2, "10–15"), o("16", "Over 15", 3, ">15")])],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 10}, "display": "{total}", "share": "DRAGON {total}"},
        interpretationRules=r, resultStates=s,
        clinicalContext=[C("Good discrimination for 3-month outcome in the derivation (AUC 0.84) and external validation (AUC 0.80) cohorts.", True),
                         C("The authors suggested it may help when invasive add-on treatment is being considered.")],
        clinicalInsights=[{"when": "total >= 8", "importance": "major", "text": "High score: no patient scoring 8–10 had a good outcome in the first (Helsinki) group, and 1 of 14 scoring 8 did in the second (Basel). Discuss expectations with the family alongside the full clinical picture."},
                          {"text": "Bleeding risk after thrombolysis is estimated by a different score (SEDAN)."}],
        limitations=[C("Derived in alteplase-treated patients before routine thrombectomy; outcomes with modern reperfusion may differ.", True), "Not studied in basilar artery occlusion.",
                     "A group-level estimate; not for withholding treatment in an individual."],
        confounders=conf(("Pre-stroke disability", "A high pre-stroke mRS lowers the chance of a good outcome independent of the stroke."), ("Time recording", "Uncertain onset time changes the onset-to-treatment item.")),
        whatItDoesNotTellYou=["Symptomatic haemorrhage risk (see SEDAN).", "Outcome after thrombectomy.", "Whether to treat."],
        commonErrors=["Scoring the hyperdense sign and early infarct signs as two separate one-point items instead of one 0–2 item.", "Using post-treatment NIHSS.", "Confusing DRAGON with MRI-DRAGON."],
        guideSections={"what": "A 0–10 score of pre-treatment CT signs, pre-stroke disability, age, glucose, onset-to-treatment time and NIHSS.", "whenToUse": "Ischaemic stroke treated with intravenous thrombolysis, to estimate 3-month outcome for counselling.",
                       "howToPerform": "Score each item from the pre-treatment information and sum.", "clinicalContext": "A prognostic aid for counselling and research; individual decisions need the full clinical picture."},
        sources=[DRAGON_SRC], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # =====================================================================================  SAH AND ANEURYSMS
    # ---------------------------------------------------------------- Ottawa SAH Rule
    crit = [("c1", "Age 40 years or older", "Age ≥40"), ("c2", "Neck pain or stiffness", "Neck pain/stiffness"), ("c3", "Witnessed loss of consciousness", "Witnessed LOC"),
            ("c4", "Onset during exertion", "Onset with exertion"), ("c5", "Thunderclap headache (pain peaking instantly)", "Thunderclap"), ("c6", "Limited neck flexion on examination", "Limited neck flexion")]
    applies = single("applies", "Does the rule apply?", "Applies", [
        o("yes", "Yes: alert, 15 or older, new severe non-traumatic headache peaking within 1 hour", 1, "yes"),
        o("no", "No: outside the rule", 0, "no", "e.g. new neurological deficit, previous aneurysm or SAH, known brain tumour, or recurrent similar headaches (3 or more episodes over more than 6 months).")])
    L.append(mk(id="ottawasah", name="Ottawa Subarachnoid Haemorrhage Rule", abbreviation="Ottawa SAH Rule", aliases=["ottawa sah", "ottawa subarachnoid", "sah rule", "headache rule", "thunderclap", "acute headache", "ottawa"],
        category="sah", subcategory="Headache decision rule", specialties=["Emergency Medicine", "Neurology", "Neurosurgery"],
        version={"label": "Ottawa SAH Rule (Perry et al. 2013)", "detail": "For alert patients aged 15 or older with a new severe non-traumatic headache reaching maximum intensity within 1 hour. Investigate for SAH if any of six criteria is present: age 40 or older, neck pain or stiffness, witnessed loss of consciousness, onset during exertion, thunderclap headache, limited neck flexion on examination."},
        purpose="Identifies which patients with acute headache meet the rule's criteria for investigation for subarachnoid haemorrhage.", intendedPopulation="Alert patients aged 15 or older with a new, severe, atraumatic headache that peaked within 1 hour.",
        resultPresentation=RULE("Decision rule result"),
        calculatorNotice={"tone": "warning", "title": "Check that the rule applies", "message": "Not for patients with new neurological deficits, previous aneurysm or SAH, known brain tumour or a pattern of similar recurrent headaches."},
        inputDefinitions=[applies] + [YN(c[0], c[1], c[2]) for c in crit],
        components=[{"id": "c_app", "label": "Applicability", "inputs": ["applies"]}, {"id": "crit", "label": "Criteria", "inputs": [c[0] for c in crit]}],
        calculationMethod={"type": "expression", "expression": "applies == 0 ? 0 : (crit > 0 ? 2 : 1)", "range": {"min": 0, "max": 2},
                           "display": "{total == 0 ? 'Not applicable' : total == 2 ? 'Investigate' : 'Rule negative'}",
                           "share": "Ottawa SAH Rule: {total == 0 ? 'rule not applicable' : total == 2 ? 'criterion present, investigation indicated by the rule' : 'no criteria present'}"},
        interpretationRules=[{"when": "total == 0", "state": "na"}, {"when": "total == 2", "state": "pos"}, {"state": "neg"}],
        resultStates=[st("na", "informational", "Rule not applicable", "The patient is outside the population in which the rule was derived.", None, "Decide on clinical grounds, with a low threshold for imaging."),
                      st("pos", "high", "Criterion present", "At least one criterion is present: the rule's criteria for investigating SAH are met.", None, "Arrange a CT. A clear CT done more than 6 hours after onset does not exclude bleeding, so a lumbar puncture or CT angiography follows it."),
                      st("neg", "low", "No criterion present", "None of the six criteria is present: by the rule, SAH can be ruled out without further investigation.", None, "Clinical judgement still applies; reassess if the history or examination changes.")],
        clinicalContext=[C("Very high sensitivity (100% in the 2013 cohort) with low specificity (about 15%): designed to rule SAH out, not in.", True),
                         C("Prospectively validated in a later multicentre study (CMAJ 2017).")],
        clinicalInsights=[{"when": "crit >= 1", "text": "Most patients who meet the criteria do not have SAH; the rule selects patients for investigation."},
                          {"text": "Applicability matters most: patients with neurological deficits or known aneurysm are outside the rule and need assessment anyway."}],
        limitations=[C("Applies only to alert patients with a new severe headache peaking within an hour; not to those with deficits, previous SAH or aneurysm, or recurrent headaches.", True),
                     "Low specificity: many patients will be investigated.", "Depends on an accurate history of onset and on examination of neck flexion."],
        confounders=conf(("Uncertain onset timing", "Makes it unclear whether the headache peaked within 1 hour."), ("Neck pain from other causes", "Counts as a criterion even when musculoskeletal.")),
        whatItDoesNotTellYou=["Which investigation to use.", "The cause of the headache.", "The SAH grade (see WFNS, Hunt and Hess)."],
        commonErrors=["Applying the rule to patients with a neurological deficit or a known aneurysm.", "Applying it when the headache took more than 1 hour to peak.", "Treating a negative rule as permission to ignore red flags outside the rule."],
        guideSections={"what": "A six-criterion rule for alert patients with acute severe headache: any criterion present means investigate for SAH.", "whenToUse": "New severe non-traumatic headache peaking within 1 hour in an alert patient aged 15 or older.",
                       "howToPerform": "Confirm the rule applies. Ask about age, neck pain or stiffness, witnessed collapse, exertion at onset and instant peak; examine neck flexion. Any one present meets the rule.",
                       "clinicalContext": "Supports, and does not replace, clinical judgement and local SAH pathways."},
        sources=[OSAH_SRC, OSAH_VAL], licensing={"status": "Published decision rule with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- VASOGRADE
    wf = [o(i, "WFNS %s" % rn, i, rn) for i, rn in enumerate(["I", "II", "III", "IV", "V"], 1)]
    mf = [o(i, "Modified Fisher %d" % i, i, str(i), det) for i, det in enumerate(["No SAH or IVH", "Thin SAH, no IVH", "Thin SAH with IVH", "Thick SAH, no IVH", "Thick SAH with IVH"])]
    L.append(mk(id="vasograde", name="VASOGRADE", abbreviation="VASOGRADE", aliases=["vasograde", "dci", "delayed cerebral ischaemia", "delayed cerebral ischemia", "vasospasm risk", "sah vasospasm"],
        category="sah", subcategory="Delayed cerebral ischaemia risk", specialties=["Neurocritical Care", "Neurosurgery", "Neurology"],
        version={"label": "VASOGRADE (de Oliveira Manoel et al. 2015)", "detail": "Green: WFNS I–II with modified Fisher 1–2. Yellow: WFNS I–III with modified Fisher 3–4. Red: WFNS IV–V, whatever the modified Fisher grade. Combinations outside these definitions (for example WFNS III with modified Fisher 1–2) are not assigned a colour in the original paper."},
        purpose="Groups patients with aneurysmal subarachnoid haemorrhage by risk of delayed cerebral ischaemia, from the WFNS grade and the modified Fisher grade.", intendedPopulation="Adults with aneurysmal subarachnoid haemorrhage at presentation.",
        resultPresentation=PROG("Delayed cerebral ischaemia risk group", False),
        calculatorNotice={"tone": "info", "title": "Two grades combined", "message": "Enter the WFNS clinical grade and the modified Fisher CT grade at presentation."},
        inputDefinitions=[single("wfns", "WFNS grade", "WFNS", wf), single("mf", "Modified Fisher grade", "mFisher", mf)],
        calculationMethod={"type": "expression", "expression": "wfns >= 4 ? 3 : (mf >= 3 && wfns <= 3 ? 2 : (mf >= 1 && mf <= 2 && wfns <= 2 ? 1 : 0))", "range": {"min": 0, "max": 3},
                           "formula": "WFNS {wfns_code} + modified Fisher {mf_code}",
                           "display": "{total == 1 ? 'Green' : total == 2 ? 'Yellow' : total == 3 ? 'Red' : 'Not assigned'}",
                           "share": "VASOGRADE {total == 1 ? 'green' : total == 2 ? 'yellow' : total == 3 ? 'red' : 'not assigned'} (WFNS {wfns_code}, modified Fisher {mf_code})"},
        interpretationRules=[{"when": "total == 1", "state": "green"}, {"when": "total == 2", "state": "yellow"}, {"when": "total == 3", "state": "red"}, {"state": "none"}],
        resultStates=[st("green", "low", "Green", "WFNS I–II with modified Fisher 1–2: the reference (lowest) risk group for delayed cerebral ischaemia.", None),
                      st("yellow", "moderate", "Yellow", "WFNS I–III with modified Fisher 3–4. In the validation study the odds of delayed cerebral ischaemia were not significantly higher than green (OR 1.31, 95% CI 0.77–2.23).", None),
                      st("red", "high", "Red", "WFNS IV–V. In the validation study the odds of delayed cerebral ischaemia were about three times those of green (OR 3.19, 95% CI 2.07–4.50).", None,
                         "A group-level association. Monitor every patient with SAH for delayed cerebral ischaemia, whatever the colour."),
                      st("none", "informational", "Not assigned", "This combination of WFNS and modified Fisher grades is not assigned a VASOGRADE colour in the original paper.", None, "Report the two grades separately.")],
        clinicalContext=[C("A simple traffic-light summary of the two grades already recorded at presentation; validated in 746 patients from three trials and one hospital series.", True),
                         C("Discrimination was modest (AUC 0.63).")],
        clinicalInsights=[{"when": "total == 0", "text": "Unassigned combinations include WFNS III with modified Fisher 1–2 and modified Fisher 0 with WFNS I–III."},
                          {"text": "Delayed cerebral ischaemia can occur in any group; the grade does not replace clinical and imaging monitoring."}],
        limitations=[C("Modest discrimination: many patients in the red group do not develop delayed cerebral ischaemia, and some in the green group do.", True),
                     "Some WFNS and modified Fisher combinations have no colour.", "The definition of delayed cerebral ischaemia varied between the source studies."],
        confounders=conf(("Timing of grading", "WFNS after resuscitation can differ from the grade on arrival."), ("CT timing", "Blood clears over days; late CT underestimates the modified Fisher grade.")),
        whatItDoesNotTellYou=["Which patient will develop delayed cerebral ischaemia.", "Functional outcome.", "Treatment choices."],
        commonErrors=["Forcing an unassigned combination into a colour.", "Using a delayed CT for the modified Fisher grade."],
        guideSections={"what": "Three risk groups (green, yellow, red) for delayed cerebral ischaemia, combining the WFNS and modified Fisher grades.", "whenToUse": "At presentation with aneurysmal SAH, to summarise delayed cerebral ischaemia risk.",
                       "howToPerform": "Record the WFNS grade and the modified Fisher grade on the presentation CT. WFNS IV–V is red; WFNS I–III with modified Fisher 3–4 is yellow; WFNS I–II with modified Fisher 1–2 is green.",
                       "clinicalContext": "A risk communication aid for monitoring and research."},
        sources=[VASO_SRC], licensing={"status": "Published grading with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- PHASES
    ph_rows = [(0, 2, "0.4%"), (3, 3, "0.7%"), (4, 4, "0.9%"), (5, 5, "1.3%"), (6, 6, "1.7%"), (7, 7, "2.4%"), (8, 8, "3.2%"), (9, 9, "4.3%"), (10, 10, "5.3%"), (11, 11, "7.2%"), (12, 22, "17.8%")]
    r, s = per_total(ph_rows, lambda t: "low" if t <= 4 else "mild" if t <= 7 else "moderate" if t <= 10 else "high", lambda lo, hi: "PHASES {total}",
                     lambda lo, hi, f: "Estimated 5-year risk of aneurysm rupture: %s." % f,
                     "A group-level estimate from pooled prospective cohorts of untreated aneurysms. Integrate with growth, symptoms, treatment risk and patient preference; it informs, and does not make, the treatment decision.")
    L.append(mk(id="phases", name="PHASES Score", abbreviation="PHASES", aliases=["phases", "unruptured aneurysm", "aneurysm rupture risk", "uia", "rupture risk"],
        category="sah", subcategory="Unruptured aneurysm", specialties=["Neurosurgery", "Neurology", "Neuroradiology", "Interventional Neuroradiology"],
        version={"label": "PHASES (Greving et al. 2014)", "detail": "Population (North American or European other than Finnish 0, Japanese 3, Finnish 5), Hypertension (1), Age 70 or over (1), Size (under 7.0 mm 0, 7.0–9.9 mm 3, 10.0–19.9 mm 6, 20 mm or over 10), Earlier SAH from another aneurysm (1), Site (internal carotid 0, middle cerebral 2, anterior cerebral, posterior communicating or posterior circulation 4). Total 0–22. Derived from 8382 participants in six prospective cohorts."},
        purpose="Estimates the 5-year risk of rupture of an unruptured intracranial aneurysm.", intendedPopulation="Adults with an unruptured, untreated saccular intracranial aneurysm.",
        resultPresentation=PROG("5-year rupture risk"),
        calculatorNotice={"tone": "info", "title": "Largest aneurysm, untreated", "message": "Score the aneurysm being considered. Size is the largest diameter in mm."},
        inputDefinitions=[single("pop", "Population", "Population", [o("na", "North American or European (other than Finnish)", 0, "NA/EU"), o("jp", "Japanese", 3, "Japanese"), o("fi", "Finnish", 5, "Finnish")]),
                          YN("htn", "Hypertension", "Hypertension"), YN("age", "Age 70 or over", "Age ≥70"),
                          single("size", "Aneurysm size (largest diameter)", "Size", [o("lt7", "Under 7.0 mm", 0, "<7"), o("7", "7.0–9.9 mm", 3, "7–9.9"), o("10", "10.0–19.9 mm", 6, "10–19.9"), o("20", "20 mm or over", 10, "≥20")]),
                          YN("sah", "Earlier subarachnoid haemorrhage from another aneurysm", "Earlier SAH"),
                          single("site", "Aneurysm site", "Site", [o("ica", "Internal carotid artery", 0, "ICA"), o("mca", "Middle cerebral artery", 2, "MCA"), o("other", "Anterior cerebral, posterior communicating or posterior circulation", 4, "ACA/PComm/posterior")])],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 22}, "display": "{total}", "share": "PHASES {total}"},
        interpretationRules=r, resultStates=s,
        clinicalContext=[C("Size and site carry most of the weight; Finnish and Japanese populations had higher rupture risk than North American and other European populations.", True),
                         C("Pooled from six prospective cohorts (230 ruptures over 29,166 person-years).")],
        clinicalInsights=[{"text": "Rupture risk is one input to treatment decisions; growth, symptoms, treatment risk and patient preference also count."},
                          {"when": "sah == 1", "text": "Earlier SAH here means a previous haemorrhage from a different, already treated aneurysm."}],
        limitations=[C("Derived from aneurysms selected for observation; treated aneurysms (often the higher-risk ones) were not followed, so risk may be underestimated.", True),
                     "Populations outside North America, Europe, Japan and Finland were not studied.", "Does not include shape, irregularity, growth or smoking."],
        confounders=conf(("Measurement method", "Size differs between CTA, MRA and catheter angiography."), ("Multiple aneurysms", "Each aneurysm is scored separately.")),
        whatItDoesNotTellYou=["Growth risk.", "Treatment risk.", "Whether to treat."],
        commonErrors=["Counting the presenting haemorrhage of the same aneurysm as earlier SAH.", "Putting posterior communicating aneurysms in the internal carotid group (PHASES scores them 4).", "Using the neck width instead of the largest diameter."],
        guideSections={"what": "A 0–22 score from population, hypertension, age, size, earlier SAH and site, giving an estimated 5-year rupture risk.", "whenToUse": "Counselling about an unruptured intracranial aneurysm.",
                       "howToPerform": "Score each of the six items for the aneurysm in question and sum. Read the 5-year risk for the total.", "clinicalContext": "One part of a shared decision about observation or treatment."},
        sources=[PHASES_SRC], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # =====================================================================================  ICH: CEREBRAL AMYLOID ANGIOPATHY
    L.append(mk(id="boston2", name="Boston Criteria v2.0 for Cerebral Amyloid Angiopathy", abbreviation="Boston v2.0", aliases=["boston", "boston criteria", "caa", "cerebral amyloid angiopathy", "amyloid angiopathy", "lobar haemorrhage", "lobar hemorrhage", "microbleeds", "superficial siderosis"],
        category="ich", subcategory="Cerebral amyloid angiopathy", specialties=["Stroke", "Neurology", "Neuroradiology"],
        version={"label": "Boston criteria v2.0 (Charidimou et al. 2022): MRI-based categories", "detail": "Probable CAA: age 50 or over, presentation with spontaneous ICH, transient focal neurological episodes or cognitive impairment, and either 2 or more strictly lobar haemorrhagic lesions on T2*-weighted MRI (ICH, microbleeds, cortical superficial siderosis or convexity SAH foci, in any combination) or 1 such lesion plus 1 white matter feature; no deep haemorrhagic lesion and no other cause. Possible CAA: the same but with 1 lobar lesion or 1 white matter feature. Definite CAA and probable CAA with supporting pathology need tissue and are not covered here."},
        purpose="Assigns the MRI-based Boston v2.0 category (probable or possible cerebral amyloid angiopathy) from clinical and MRI features.", intendedPopulation="Adults aged 50 or over with spontaneous ICH, transient focal neurological episodes or cognitive impairment, who have had MRI with blood-sensitive sequences.",
        resultPresentation={"type": "classification", "typeLabel": "Diagnostic category", "meter": False},
        calculatorNotice={"tone": "info", "title": "Needs T2*-weighted MRI", "message": "Count haemorrhagic lesions on susceptibility or gradient-echo sequences. Cerebellar lesions count as neither lobar nor deep. Tissue diagnosis categories are not covered."},
        inputDefinitions=[YN("age", "Age 50 or over", "Age ≥50"),
                          YN("pres", "Presentation with spontaneous ICH, transient focal neurological episodes, or cognitive impairment or dementia", "Presentation"),
                          single("lobar", "Strictly lobar haemorrhagic lesions on T2*-weighted MRI", "Lobar lesions", [o("0", "None", 0, "0"), o("1", "One", 1, "1"), o("2", "Two or more", 2, "≥2")],
                                 help="Count ICH, cerebral microbleeds and foci of cortical superficial siderosis or convexity SAH. A single siderosis focus counts once; multifocal siderosis counts as more than one."),
                          YN("cso", "Severe visible perivascular spaces in the centrum semiovale", "Severe CSO-PVS", "More than 20 in one hemisphere."),
                          YN("wmh", "White matter hyperintensities in a multispot pattern", "WMH multispot", "More than 10 small round or oval subcortical T2/FLAIR hyperintensities across both hemispheres."),
                          YN("deep", "Any deep haemorrhagic lesion (ICH or microbleed)", "Deep lesion"),
                          YN("other", "Another cause of the haemorrhagic lesions", "Other cause", "For example trauma, vascular malformation, tumour or haemorrhagic transformation of an infarct.")],
        components=[{"id": "clin", "label": "Clinical", "inputs": ["age", "pres"]}, {"id": "mri", "label": "MRI features", "inputs": ["lobar", "cso", "wmh"]}, {"id": "excl", "label": "Exclusions", "inputs": ["deep", "other"]}],
        scoringRules=[{"id": "wmf", "expr": "cso + wmh"}],
        calculationMethod={"type": "expression", "expression": "(age == 0 || pres == 0 || deep == 1 || other == 1) ? 0 : ((lobar >= 2 || (lobar == 1 && wmf >= 1)) ? 3 : ((lobar == 1 || wmf >= 1) ? 2 : 1))", "range": {"min": 0, "max": 3},
                           "display": "{total == 3 ? 'Probable CAA' : total == 2 ? 'Possible CAA' : total == 1 ? 'Criteria not met' : 'Outside criteria'}",
                           "share": "Boston criteria v2.0: {total == 3 ? 'probable CAA' : total == 2 ? 'possible CAA' : total == 1 ? 'no qualifying MRI feature' : 'outside the criteria (age, presentation, deep lesion or other cause)'}"},
        interpretationRules=[{"when": "total == 3", "state": "prob"}, {"when": "total == 2", "state": "poss"}, {"when": "total == 1", "state": "nil"}, {"state": "out"}],
        resultStates=[st("prob", "high", "Probable CAA", "Meets the MRI-based Boston v2.0 criteria for probable cerebral amyloid angiopathy.", None, "A diagnostic category, not a tissue diagnosis. Integrate with the clinical picture."),
                      st("poss", "moderate", "Possible CAA", "Meets the MRI-based Boston v2.0 criteria for possible cerebral amyloid angiopathy.", None, "Lower specificity than probable CAA."),
                      st("nil", "informational", "Criteria not met", "No strictly lobar haemorrhagic lesion and no white matter feature: the MRI criteria for possible or probable CAA are not met.", None),
                      st("out", "informational", "Outside the criteria", "Age under 50, a different presentation, a deep haemorrhagic lesion or another cause: the MRI-based categories do not apply.", None, "Mixed lobar and deep lesions suggest other small vessel disease, which the criteria exclude.")],
        clinicalContext=[C("Version 2.0 adds white matter features (severe centrum semiovale perivascular spaces, multispot white matter hyperintensities) and transient focal neurological episodes and cognitive presentations to the earlier Boston criteria.", True),
                         C("In the validation cohorts, probable CAA had a sensitivity of about 80–93% and a specificity of about 82–90% against neuropathology.")],
        clinicalInsights=[{"when": "total >= 2", "text": "Cortical superficial siderosis and convexity SAH foci count as lobar haemorrhagic lesions; record them as well as microbleeds."},
                          {"when": "deep == 1", "text": "A deep haemorrhagic lesion excludes the MRI-based categories; mixed patterns are common with hypertensive small vessel disease."},
                          {"text": "Cerebellar haemorrhagic lesions count as neither lobar nor deep."}],
        limitations=[C("Validated against neuropathology in selected cohorts, mostly from memory and stroke centres; accuracy differs in general populations.", True),
                     "Lesion counts depend on MRI field strength and sequence; susceptibility-weighted imaging shows more microbleeds than gradient echo.", "Not validated for people under 50."],
        confounders=conf(("MRI sequence", "SWI detects more microbleeds than gradient-echo T2*."), ("Haemorrhagic transformation or trauma", "Lobar blood from another cause must be excluded."), ("Calcification or vessel flow voids", "Can mimic microbleeds.")),
        whatItDoesNotTellYou=["Definite CAA, which needs tissue.", "Recurrence risk for an individual.", "Antithrombotic decisions."],
        commonErrors=["Counting cerebellar microbleeds as lobar.", "Applying the categories when a deep microbleed is present.", "Counting siderosis next to a lobar haematoma as a separate lesion."],
        guideSections={"what": "MRI-based criteria assigning probable or possible cerebral amyloid angiopathy from lobar haemorrhagic lesions, white matter features and exclusions.",
                       "whenToUse": "Spontaneous lobar ICH, transient focal neurological episodes or cognitive impairment in people aged 50 or over with blood-sensitive MRI.",
                       "howToPerform": "Confirm age and presentation. Count strictly lobar haemorrhagic lesions on T2*-weighted MRI and look for severe centrum semiovale perivascular spaces and multispot white matter hyperintensities. Exclude deep haemorrhagic lesions and other causes.",
                       "clinicalContext": "A diagnostic framework for clinical practice and research; it supports, not replaces, specialist interpretation."},
        sources=[BOSTON_SRC], licensing={"status": "Published criteria with attribution", "note": "No reproduction restrictions identified."}))

    # =====================================================================================  NEUROMUSCULAR
    L.append(mk(id="egris", name="Erasmus GBS Respiratory Insufficiency Score", abbreviation="EGRIS", aliases=["egris", "gbs ventilation", "gbs respiratory failure", "guillain-barre ventilation", "guillain barre", "gbs intubation", "erasmus"],
        category="neurology", subcategory="Neuromuscular", specialties=["Neurology", "Neurocritical Care"],
        version={"label": "EGRIS (Walgaard et al. 2010)", "detail": "Days from onset of weakness to admission (more than 7 = 0, 4–7 = 1, 3 or fewer = 2), facial and/or bulbar weakness at admission (1), MRC sum score at admission (51–60 = 0, 41–50 = 1, 31–40 = 2, 21–30 = 3, 20 or less = 4). Total 0–7. Outcome: mechanical ventilation within the first week of admission."},
        purpose="Estimates the risk that a patient with Guillain-Barré syndrome will need mechanical ventilation within the first week of admission.", intendedPopulation="Patients with Guillain-Barré syndrome at hospital admission.",
        resultPresentation=PROG("Respiratory failure risk", False),
        calculatorNotice={"tone": "info", "title": "Findings at admission", "message": "Score the interval from onset of weakness to admission, facial or bulbar weakness and the MRC sum score at admission."},
        inputDefinitions=[single("days", "Days from onset of weakness to hospital admission", "Days to admission", [o("gt7", "More than 7 days", 0, ">7 d"), o("4", "4–7 days", 1, "4–7 d"), o("le3", "3 days or fewer", 2, "≤3 d")]),
                          YN("fb", "Facial and/or bulbar weakness at admission", "Facial/bulbar"),
                          single("mrc", "MRC sum score at admission", "MRC sum", [o("51", "51–60", 0, "51–60"), o("41", "41–50", 1, "41–50"), o("31", "31–40", 2, "31–40"), o("21", "21–30", 3, "21–30"), o("0", "20 or less", 4, "≤20")])],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 7}, "display": "{total}", "share": "EGRIS {total}"},
        interpretationRules=[{"state": "val"}],
        resultStates=[st("val", "informational", "EGRIS {total}", "Higher scores mean a higher predicted risk of needing ventilation within the first week. In the original model the risk rose from about 1% at 0 to about 90% at 7.", "0–7",
                         "A group-level estimate. Monitor respiratory and bulbar function in every patient with GBS.", 0, 7)],
        clinicalContext=[C("Rapid onset, facial or bulbar weakness and severe limb weakness at admission predict early respiratory failure.", True),
                         C("Derived in 397 Dutch patients (AUC 0.84) and validated in 191 (AUC 0.82); internationally validated in 2022, with a recalibrated version for Europe and North America.")],
        clinicalInsights=[{"when": "total >= 5", "importance": "major", "text": "High end of the score. Move the patient to a place where vital capacity can be measured often and intubation is at hand."},
                          {"text": "The score uses admission findings; serial vital capacity and bulbar assessment still guide day-to-day decisions."}],
        limitations=[C("Uses admission findings only; patients can deteriorate later.", True), "Calibration differs between regions; the 2022 international study recalibrated it for Europe and North America.",
                     "Predicts ventilation within the first week only."],
        confounders=conf(("Uncertain onset date", "Changes the days-to-admission item."), ("MRC sum score reliability", "Pain and fatigue can lower the score.")),
        whatItDoesNotTellYou=["Walking ability at 6 months (see EGOS).", "The timing of intubation.", "Autonomic instability."],
        commonErrors=["Scoring later in the admission instead of at admission.", "Counting days from symptom onset of sensory symptoms rather than onset of weakness."],
        guideSections={"what": "A 0–7 score from days to admission, facial or bulbar weakness and MRC sum score, predicting ventilation in the first week.", "whenToUse": "At admission with Guillain-Barré syndrome.",
                       "howToPerform": "Count days from onset of weakness to admission, check facial and bulbar muscles, calculate the MRC sum score, and sum the points.", "clinicalContext": "Helps decide the level of monitoring; it does not replace serial respiratory assessment."},
        sources=[EGRIS_SRC, EGRIS_VAL], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # =====================================================================================  NEURO ANAESTHESIA AND PERIOPERATIVE
    # ---------------------------------------------------------------- Apfel
    apfel_rows = [(0, 0, "10%"), (1, 1, "21%"), (2, 2, "39%"), (3, 3, "61%"), (4, 4, "79%")]
    r, s = per_total(apfel_rows, lambda t: ["low", "low", "mild", "moderate", "high"][t], lambda lo, hi: "{total} of 4 risk factors",
                     lambda lo, hi, f: "Incidence of nausea or vomiting within 24 hours in the original cohorts: about %s." % f,
                     "Observed in adults having inhalational general anaesthesia without antiemetic prophylaxis. Plan prophylaxis according to local guidance.")
    L.append(mk(id="apfel", name="Simplified Apfel Score for Postoperative Nausea and Vomiting", abbreviation="Apfel", aliases=["apfel", "ponv", "postoperative nausea", "post operative nausea and vomiting", "nausea vomiting risk", "antiemetic"],
        category="anaesthesia", subcategory="PONV risk", specialties=["Neuro Anaesthesia", "Anaesthesia", "Neurosurgery"],
        version={"label": "Simplified risk score (Apfel et al. 1999)", "detail": "One point each for female sex, non-smoker, history of postoperative nausea and vomiting or motion sickness, and postoperative opioids. Incidence of PONV within 24 hours with 0, 1, 2, 3 and 4 factors: about 10%, 21%, 39%, 61% and 79%."},
        purpose="Estimates the risk of postoperative nausea and vomiting in adults having general anaesthesia.", intendedPopulation="Adults having inhalational general anaesthesia.",
        resultPresentation=PROG("PONV risk group"),
        inputDefinitions=[YN("fem", "Female sex", "Female"), YN("ns", "Non-smoker", "Non-smoker"), YN("hx", "History of postoperative nausea and vomiting or motion sickness", "PONV/motion sickness"),
                          YN("op", "Postoperative opioids expected", "Postoperative opioids")],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 4}, "display": "{total}/4", "share": "Apfel {total}/4"},
        interpretationRules=r, resultStates=s,
        clinicalContext=[C("Four easily obtained factors; risk rises with each factor present.", True), C("Developed and cross-validated in two centres (Finland and Germany).")],
        clinicalInsights=[{"when": "total >= 3", "text": "High risk group: plan prophylaxis according to local PONV guidance."},
                          {"text": "Vomiting and retching after craniotomy can raise intracranial and blood pressure; record the risk at the pre-operative visit."}],
        limitations=[C("Derived in adults having volatile anaesthesia without prophylaxis; not validated for children.", True), "Moderate discrimination; many high-risk patients do not vomit.",
                     "Type and duration of surgery are not included."],
        confounders=conf(("Anaesthetic technique", "Total intravenous anaesthesia lowers baseline risk."), ("Prophylaxis given", "The original incidences are without antiemetics.")),
        whatItDoesNotTellYou=["Which antiemetic to use.", "Risk after discharge.", "Risk in children."],
        commonErrors=["Counting a former smoker as a smoker (the factor is current non-smoking).", "Forgetting that opioids refers to the expected postoperative use."],
        guideSections={"what": "A count of four risk factors (female, non-smoker, previous PONV or motion sickness, postoperative opioids) for postoperative nausea and vomiting.", "whenToUse": "Pre-operative assessment before general anaesthesia.",
                       "howToPerform": "Ask about each factor and count those present (0–4).", "clinicalContext": "Used to plan antiemetic prophylaxis according to local guidance."},
        sources=[APFEL_SRC], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- RCRI
    rc_rows = [(0, 0, "I", "0.5% (derivation) and 0.4% (validation)"), (1, 1, "II", "1.3% and 0.9%"), (2, 2, "III", "3.6% and 6.6%"), (3, 6, "IV", "9.1% and 11.0%")]
    rules = [{"when": "total <= %d" % hi, "state": "c" + cl} for lo, hi, cl, _ in rc_rows[:-1]] + [{"state": "cIV"}]
    states = [st("c" + cl, ["low", "low", "moderate", "high"][i], "Class %s" % cl, "Rate of major cardiac complications in the original cohorts: %s." % f, str(lo) if lo == hi else "%d–%d" % (lo, hi),
                 "Major cardiac complications were myocardial infarction, pulmonary oedema, ventricular fibrillation or cardiac arrest, and complete heart block. Assess according to local perioperative guidance.", lo, hi) for i, (lo, hi, cl, f) in enumerate(rc_rows)]
    L.append(mk(id="rcri", name="Revised Cardiac Risk Index", abbreviation="RCRI", aliases=["rcri", "lee index", "lee score", "cardiac risk", "perioperative cardiac risk", "preoperative assessment", "goldman"],
        category="anaesthesia", subcategory="Perioperative cardiac risk", specialties=["Neuro Anaesthesia", "Anaesthesia", "Neurosurgery", "Perioperative Medicine"],
        version={"label": "Revised Cardiac Risk Index (Lee et al. 1999)", "detail": "One point each: high-risk surgery (intraperitoneal, intrathoracic or suprainguinal vascular), ischaemic heart disease, congestive heart failure, cerebrovascular disease, insulin-treated diabetes, pre-operative creatinine over 2.0 mg/dL (about 177 µmol/L). Classes I (0), II (1), III (2), IV (3 or more). Derived in 2893 and validated in 1422 patients aged 50 or over having elective major non-cardiac surgery."},
        purpose="Estimates the risk of major cardiac complications after major non-cardiac surgery.", intendedPopulation="Adults aged 50 or over having elective major non-cardiac surgery.",
        resultPresentation=PROG("Cardiac risk class"),
        calculatorNotice={"tone": "info", "title": "Neurosurgery is not 'high-risk surgery' here", "message": "The surgery item counts only intraperitoneal, intrathoracic and suprainguinal vascular procedures. Craniotomy and spine surgery do not score it."},
        inputDefinitions=[YN("surg", "High-risk surgery: intraperitoneal, intrathoracic or suprainguinal vascular", "High-risk surgery"),
                          YN("ihd", "Ischaemic heart disease", "Ischaemic heart disease", "Previous myocardial infarction, positive exercise test, current ischaemic chest pain, nitrate use or pathological Q waves."),
                          YN("chf", "Congestive heart failure", "Heart failure", "History of heart failure, pulmonary oedema or paroxysmal nocturnal dyspnoea; bilateral crackles or S3; or vascular redistribution on chest X-ray."),
                          YN("cvd", "Cerebrovascular disease (stroke or TIA)", "Stroke or TIA"), YN("ins", "Diabetes treated with insulin", "Insulin"),
                          YN("cr", "Pre-operative creatinine over 2.0 mg/dL (about 177 µmol/L)", "Creatinine >2.0")],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 6}, "display": "{total}", "share": "RCRI {total}"},
        interpretationRules=rules, resultStates=states,
        clinicalContext=[C("Six simple factors; widely used in pre-operative cardiac risk assessment guidelines.", True),
                         C("Many neurosurgical patients score the cerebrovascular disease item because of previous stroke or TIA.")],
        clinicalInsights=[{"when": "cvd == 1", "text": "Cerebrovascular disease counts whatever the planned operation; an aneurysm or tumour without stroke or TIA does not."},
                          {"text": "Functional capacity and the urgency of surgery are not in the index but are part of the assessment."}],
        limitations=[C("Derived at one centre in elective surgery; later cohorts using broader outcomes and routine troponin report higher event rates.", True),
                     "Does not include age, functional capacity or emergency surgery.", "Neurosurgical procedures were not studied separately."],
        confounders=conf(("Emergency surgery", "Outside the derivation population."), ("Creatinine units", "2.0 mg/dL is about 177 µmol/L.")),
        whatItDoesNotTellYou=["Non-cardiac complications.", "Whether to delay surgery or test further.", "Stroke risk after surgery."],
        commonErrors=["Scoring craniotomy or spine surgery as high-risk surgery.", "Counting diabetes treated with tablets (only insulin counts).", "Using creatinine in µmol/L against the mg/dL cut-off."],
        guideSections={"what": "A count of six risk factors for major cardiac complications after non-cardiac surgery, grouped into classes I–IV.", "whenToUse": "Pre-operative assessment of adults before major non-cardiac surgery.",
                       "howToPerform": "Check each of the six factors from the history, examination and creatinine; count those present.", "clinicalContext": "Part of perioperative risk assessment with functional capacity and local guidance."},
        sources=[RCRI_SRC], licensing={"status": "Published index with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- Modified Mallampati
    mp = [("I", "favorable", "Soft palate, fauces, uvula and faucial pillars visible."), ("II", "low", "Soft palate, fauces and uvula visible."),
          ("III", "moderate", "Soft palate and base of the uvula visible."), ("IV", "high", "Soft palate not visible.")]
    L.append(mk(id="mallampati", name="Modified Mallampati Classification", abbreviation="Mallampati", aliases=["mallampati", "modified mallampati", "samsoon", "airway assessment", "difficult airway", "difficult intubation", "oropharyngeal view"],
        category="anaesthesia", subcategory="Airway assessment", specialties=["Neuro Anaesthesia", "Anaesthesia", "Neurocritical Care", "Emergency Medicine"],
        version={"label": "Modified Mallampati (Samsoon and Young 1987), classes I–IV", "detail": "Mallampati (1985) described three classes; Samsoon and Young added class IV (soft palate not visible). The patient sits, opens the mouth as wide as possible and protrudes the tongue fully, without phonation. Wording of classes II and III differs slightly between reproductions."},
        purpose="Grades the oropharyngeal view at the bedside as one part of airway assessment.", intendedPopulation="Adults having airway assessment before anaesthesia or airway management.",
        resultPresentation=GRADE("Oropharyngeal class"),
        calculatorNotice={"tone": "info", "title": "Sitting, tongue out, no 'aah'", "message": "Look from eye level with the mouth fully open and the tongue fully protruded. Phonation can improve the view and change the class."},
        inputDefinitions=[single("cls", "Structures visible", "Class", [o(i, "Class %s: %s" % (c, d.rstrip(".")), i, c) for i, (c, _, d) in enumerate(mp, 1)])],
        calculationMethod={"type": "select", "input": "cls", "range": {"min": 1, "max": 4}, "display": "Class {cls_code}", "share": "Modified Mallampati class {cls_code}"},
        interpretationRules=[{"when": "total == %d" % i, "state": "m%d" % i} for i in range(1, 5)],
        resultStates=[st("m%d" % i, tone, "Class %s" % c, ("Class I at this assessment: " + d[0].lower() + d[1:]) if i == 1 else d + (" Classes III and IV were associated with difficult laryngoscopy in the original studies." if i >= 3 else ""), c,
                         "A favourable class does not exclude a difficult airway; assess the other airway predictors." if i == 1 else "Plan the airway according to the full assessment and local difficult airway guidance.") for i, (c, tone, d) in enumerate(mp, 1)],
        clinicalContext=[C("A quick bedside test; classes III and IV are associated with difficult laryngoscopy and intubation.", True), C("Best used with other airway predictors rather than alone.")],
        clinicalInsights=[{"when": "cls >= 3", "text": "Combine with other predictors (mouth opening, thyromental distance, neck movement) and plan the airway accordingly."},
                          {"text": "Cervical spine immobilisation or limited neck movement can make intubation difficult whatever the class."}],
        limitations=[C("Poor to moderate accuracy alone: many patients in class III–IV have an easy laryngoscopy and some in class I–II have a difficult one.", True), "Inter-observer variation is substantial; posture and phonation change the class.",
                     "Cannot be done in uncooperative or unconscious patients."],
        confounders=conf(("Phonation", "Saying 'aah' lifts the soft palate and improves the class."), ("Posture", "Supine assessment can worsen the class."), ("Poor cooperation", "Incomplete mouth opening or tongue protrusion.")),
        whatItDoesNotTellYou=["The laryngoscopic view (see Cormack-Lehane).", "Difficulty of mask ventilation.", "Front-of-neck access difficulty."],
        commonErrors=["Assessing with the patient lying flat or saying 'aah'.", "Confusing the Mallampati class (bedside view) with the Cormack-Lehane grade (laryngoscopic view)."],
        guideSections={"what": "Four classes of oropharyngeal view, from all structures visible (I) to soft palate not visible (IV).", "whenToUse": "Pre-operative and pre-intubation airway assessment.",
                       "howToPerform": "Sit the patient upright, ask them to open the mouth fully and protrude the tongue without phonation, look from eye level and record which structures are seen.",
                       "clinicalContext": "One component of airway assessment; record it with the other predictors and the airway plan."},
        sources=[SY_SRC, MALL_SRC], licensing={"status": "Published classification with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- Cormack-Lehane
    cl = [("1", "favorable", "Most or all of the glottis visible."), ("2", "low", "Only part of the glottis visible (posterior glottis or arytenoids)."),
          ("3", "moderate", "Only the epiglottis visible; no part of the glottis."), ("4", "high", "Neither the glottis nor the epiglottis visible.")]
    L.append(mk(id="cormack", name="Cormack-Lehane Grade of Laryngoscopic View", abbreviation="Cormack-Lehane", aliases=["cormack", "cormack lehane", "laryngoscopy grade", "laryngoscopic view", "intubation grade", "difficult intubation", "cl grade"],
        category="anaesthesia", subcategory="Airway assessment", specialties=["Neuro Anaesthesia", "Anaesthesia", "Neurocritical Care", "Emergency Medicine"],
        version={"label": "Cormack and Lehane (1984), grades 1–4", "detail": "Grades the best view of the larynx at direct laryngoscopy. Yentis and Lee (1998) split grade 2 into 2a (part of the glottis) and 2b (only the posterior glottis or arytenoids); that modification is noted but not combined."},
        purpose="Records the laryngoscopic view of the larynx during direct laryngoscopy.", intendedPopulation="Patients having direct laryngoscopy for intubation.",
        resultPresentation=GRADE("Laryngoscopic grade"),
        calculatorNotice={"tone": "info", "title": "Record the best view and what helped", "message": "Note the device, blade and whether external laryngeal manipulation was used, since they change the view."},
        inputDefinitions=[single("g", "Best laryngoscopic view", "Grade", [o(i, "Grade %s: %s" % (c, d.rstrip(".")), i, c) for i, (c, _, d) in enumerate(cl, 1)])],
        calculationMethod={"type": "select", "input": "g", "range": {"min": 1, "max": 4}, "display": "Grade {g_code}", "share": "Cormack-Lehane grade {g_code}"},
        interpretationRules=[{"when": "total == %d" % i, "state": "g%d" % i} for i in range(1, 5)],
        resultStates=[st("g%d" % i, tone, "Grade %s" % c, ("Grade 1 at this assessment: " + d[0].lower() + d[1:]) if i == 1 else d + (" Grades 3 and 4 indicate a difficult laryngoscopic view." if i >= 3 else ""), c,
                         "The view can differ at the next laryngoscopy, with another operator, device or position." if i == 1 else "Document the grade with the device and adjuncts, and manage the airway according to local difficult airway guidance.") for i, (c, tone, d) in enumerate(cl, 1)],
        clinicalContext=[C("Documents the view so that the next anaesthetist can plan; grade 3 and 4 views make intubation difficult.", True), C("Grade 2 covers a wide range of difficulty; the 2a/2b split addresses this.")],
        clinicalInsights=[{"when": "g >= 3", "importance": "major", "text": "Record the grade, the device and the adjuncts in the notes, and give the patient an airway alert if intubation was difficult."},
                          {"text": "Video laryngoscopes give a different view; state the device when reporting the grade."}],
        limitations=[C("Moderate inter-observer agreement; familiarity with the exact definitions is often poor.", True), "Describes direct laryngoscopy; video laryngoscopy views are not directly comparable.",
                     "The view changes with blade, position and external laryngeal manipulation."],
        confounders=conf(("External laryngeal manipulation", "Can improve the grade."), ("Device and blade", "A video laryngoscope often improves the view.")),
        whatItDoesNotTellYou=["Whether the tube passed easily.", "Mask ventilation difficulty.", "The bedside prediction (see modified Mallampati)."],
        commonErrors=["Reporting the grade without the device or adjuncts used.", "Calling a view of the arytenoids grade 3 (it is grade 2)."],
        guideSections={"what": "Four grades of laryngoscopic view, from full glottic view (1) to no view of the epiglottis (4).", "whenToUse": "Every direct laryngoscopy, to document the airway.",
                       "howToPerform": "At laryngoscopy, record the best view obtained and which structures were seen, with the device and any manipulation.",
                       "clinicalContext": "Airway documentation and planning for future anaesthetics."},
        sources=[CL_SRC, YL_SRC], licensing={"status": "Published classification with attribution", "note": "No reproduction restrictions identified."}))

    # =====================================================================================  PAEDIATRIC HEAD INJURY (PECARN)
    ams_help = "GCS 14, or agitation, somnolence, repetitive questioning or slow response to verbal communication."
    def pecarn(pid, name, abbr, age_label, age_detail, hi, mid, hi_risk, mech, alias_extra):
        ap = single("applies", "Does the rule apply?", "Applies", [o("yes", "Yes: " + age_label + ", blunt head trauma, GCS 14–15, within 24 hours", 1, "yes"),
                    o("no", "No: outside the rule", 0, "no", "e.g. penetrating trauma, known brain tumour, pre-existing neurological disorder that complicates assessment, or neuroimaging already done elsewhere.")])
        inputs = [ap] + [YN(x[0], x[1], x[2], x[3] if len(x) > 3 else None) for x in hi + mid]
        return mk(id=pid, name=name, abbreviation=abbr, aliases=["pecarn", "paediatric head injury", "pediatric head injury", "child head injury", "head ct child", "citbi"] + alias_extra,
            category="tbi", subcategory="Imaging decision rule", specialties=["Emergency Medicine", "Paediatrics", "Paediatric Neurosurgery", "Trauma"],
            version={"label": "PECARN head trauma rule (Kuppermann et al. 2009): " + age_label, "detail": age_detail},
            purpose="Identifies children with minor blunt head trauma at very low risk of clinically important traumatic brain injury, in whom CT can usually be avoided.",
            intendedPopulation="Children " + age_label + " with blunt head trauma, GCS 14–15, presenting within 24 hours.",
            resultPresentation=RULE("Decision rule result"),
            calculatorNotice={"tone": "warning", "title": "Check age group and applicability", "message": "Use the rule for the child's age group. Not for penetrating trauma, known brain tumour or pre-existing neurological disorders that complicate assessment."},
            inputDefinitions=inputs,
            components=[{"id": "c_app", "label": "Applicability", "inputs": ["applies"]}, {"id": "high", "label": "Higher-risk findings", "inputs": [x[0] for x in hi]}, {"id": "mid", "label": "Intermediate-risk findings", "inputs": [x[0] for x in mid]}],
            calculationMethod={"type": "expression", "expression": "applies == 0 ? 0 : (high > 0 ? 3 : (mid > 0 ? 2 : 1))", "range": {"min": 0, "max": 3},
                               "display": "{total == 0 ? 'Not applicable' : total == 3 ? 'CT recommended' : total == 2 ? 'Observation or CT' : 'Very low risk'}",
                               "share": abbr + ": {total == 0 ? 'rule not applicable' : total == 3 ? 'higher-risk finding, CT recommended by the rule' : total == 2 ? 'intermediate-risk finding, observation or CT' : 'very low risk, CT not recommended by the rule'}"},
            interpretationRules=[{"when": "total == 0", "state": "na"}, {"when": "total == 3", "state": "high"}, {"when": "total == 2", "state": "mid"}, {"state": "low"}],
            resultStates=[st("na", "informational", "Rule not applicable", "The child is outside the population in which the rule was derived.", None, "Decide on clinical grounds, with a low threshold for imaging."),
                          st("high", "high", "CT recommended by the rule", "A higher-risk finding is present. In the derivation study the risk of clinically important brain injury in this group was about %s." % hi_risk, None, "Arrange a CT of the head now, and observe the child until it is reported."),
                          st("mid", "moderate", "Observation or CT", "An intermediate-risk finding without a higher-risk finding. The rule suggests observation or CT, guided by clinical factors.", None,
                             "Factors favouring CT include multiple findings, worsening symptoms or signs during observation, clinician experience and parental preference" + (", and age under 3 months." if pid == "pecarnu2" else ".")),
                          st("low", "low", "Very low risk", "None of the rule's findings: very low risk of clinically important brain injury; the rule does not recommend CT.", None, "Clinical judgement, safety-netting and observation still apply.")],
            clinicalContext=[C("Derived and validated in over 42,000 children at 25 North American emergency departments; clinically important brain injury meant death, neurosurgery, intubation for more than 24 hours or admission for 2 or more nights for the injury.", True),
                             C("Separate rules for children under 2 and aged 2 or over.")],
            clinicalInsights=[{"when": "total == 1", "text": "No finding present: in validation the rule's negative predictive value was close to 100%."},
                              {"text": "Severe mechanism: " + mech}],
            limitations=[C("Applies only to blunt trauma with GCS 14–15 within 24 hours; not to penetrating trauma or children with conditions that complicate assessment.", True),
                         "The intermediate group needs judgement; the rule does not decide for it.", "Validated in North American emergency departments; local guidance (for example NICE) uses different criteria."],
            confounders=conf(("Non-accidental injury", "Histories may be unreliable; follow safeguarding pathways."), ("Intoxication or post-ictal state", "Makes mental status hard to judge.")),
            whatItDoesNotTellYou=["Need for admission.", "C-spine status.", "Safeguarding concerns."],
            commonErrors=["Using the wrong age-group rule.", "Applying the rule when the GCS is below 14.", "Ignoring the severe mechanism definition."],
            guideSections={"what": "A decision rule sorting children with minor blunt head trauma into CT recommended, observation or CT, and very low risk groups.",
                           "whenToUse": "Children " + age_label + " with blunt head trauma, GCS 14–15, within 24 hours.",
                           "howToPerform": "Confirm the rule applies. Check the higher-risk findings first, then the intermediate-risk findings.",
                           "clinicalContext": "Supports clinical judgement and observation, and does not replace them."},
            sources=[PECARN_SRC], licensing={"status": "Published decision rule with attribution", "note": "No reproduction restrictions identified."})

    L.append(pecarn("pecarnu2", "PECARN Head Injury Rule (under 2 years)", "PECARN <2 y", "under 2 years",
        "Higher-risk: GCS 14 or other signs of altered mental status, or palpable skull fracture (CT recommended). Intermediate-risk: occipital, parietal or temporal scalp haematoma, loss of consciousness for 5 seconds or more, severe mechanism, or not acting normally according to the parent (observation or CT). None: very low risk.",
        [("ams", "GCS 14 or other signs of altered mental status", "Altered mental status", ams_help), ("skull", "Palpable skull fracture", "Palpable fracture")],
        [("haem", "Occipital, parietal or temporal scalp haematoma", "Non-frontal haematoma"), ("loc", "Loss of consciousness for 5 seconds or more", "LOC ≥5 s"),
         ("mech", "Severe mechanism of injury", "Severe mechanism", "Vehicle crash with ejection, death of another passenger or rollover; pedestrian or unhelmeted cyclist struck by a motor vehicle; fall over 0.9 m (3 feet); head struck by a high-impact object."),
         ("beh", "Not acting normally according to the parent", "Not acting normally")],
        "4.4%", "vehicle crash with ejection, death of another passenger or rollover; pedestrian or unhelmeted cyclist struck by a motor vehicle; fall over 0.9 m (3 feet); or head struck by a high-impact object.",
        ["pecarn under 2", "infant head injury", "toddler head injury"]))
    L.append(pecarn("pecarn2", "PECARN Head Injury Rule (2 years and older)", "PECARN ≥2 y", "aged 2 to 17 years",
        "Higher-risk: GCS 14 or other signs of altered mental status, or signs of basal skull fracture (CT recommended). Intermediate-risk: any loss of consciousness, vomiting, severe mechanism or severe headache (observation or CT). None: very low risk.",
        [("ams", "GCS 14 or other signs of altered mental status", "Altered mental status", ams_help), ("bsf", "Signs of basal skull fracture", "Basal skull fracture", "Haemotympanum, periorbital or retroauricular bruising, CSF otorrhoea or rhinorrhoea.")],
        [("loc", "Any loss of consciousness", "LOC"), ("vom", "Vomiting", "Vomiting"),
         ("mech", "Severe mechanism of injury", "Severe mechanism", "Vehicle crash with ejection, death of another passenger or rollover; pedestrian or unhelmeted cyclist struck by a motor vehicle; fall over 1.5 m (5 feet); head struck by a high-impact object."),
         ("head", "Severe headache", "Severe headache")],
        "4.3%", "vehicle crash with ejection, death of another passenger or rollover; pedestrian or unhelmeted cyclist struck by a motor vehicle; fall over 1.5 m (5 feet); or head struck by a high-impact object.",
        ["pecarn 2 and over", "pecarn over 2", "child minor head injury"]))
    return L
