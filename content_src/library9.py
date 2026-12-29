"""Insula Neuro Score: v0.42 additions: ETV Success Score and SOFA-2.
Each item was checked against the sources in its `sources` field (verification notes: tools/evidence.py).
Descriptors are paraphrased in original wording."""
from library import o, single, yn, st, conf, score

REVIEWED = "2026-12-30"


def mk(**k):
    d = score(**k); d["lastReviewed"] = REVIEWED; return d


def C(text, major=False):
    return {"text": text, "importance": "major"} if major else {"text": text}


ETVSS_SRC = {"citation": "Kulkarni AV, Drake JM, Mallucci CL, Sgouros S, Roth J, Constantini S. Endoscopic third ventriculostomy in the treatment of childhood hydrocephalus. J Pediatr. 2009;155(2):254-259."}
ETVSS_VAL = {"citation": "Kulkarni AV, Drake JM, Kestle JRW, Mallucci CL, Sgouros S, Constantini S. Predicting who will benefit from endoscopic third ventriculostomy compared with shunt insertion in childhood hydrocephalus using the ETV Success Score. J Neurosurg Pediatr. 2010;6(4):310-315."}
SOFA2_SRC = {"citation": "Ranzani OT, Singer M, Salluh JIF, et al. Development and validation of the Sequential Organ Failure Assessment (SOFA)-2 score. JAMA. 2025;334(23):2090-2103.", "doi": "10.1001/jama.2025.20516"}


def build():
    L = []
    # ---------------------------------------------------------------- ETV Success Score
    L.append(mk(id="etvss", name="ETV Success Score", abbreviation="ETVSS", aliases=["etvss", "etv", "endoscopic third ventriculostomy", "hydrocephalus", "kulkarni"],
        category="exam", subcategory="Hydrocephalus", specialties=["Neurosurgery", "Paediatric Neurosurgery"],
        version={"label": "ETV Success Score (Kulkarni et al. 2009)", "detail": "Age (0 to 50), cause of hydrocephalus (0 to 30) and no previous shunt (10). Total 0 to 90."},
        purpose="Estimates the chance that an endoscopic third ventriculostomy will still be working 6 months after surgery in a child.", intendedPopulation="Children with hydrocephalus being considered for a first endoscopic third ventriculostomy.",
        resultPresentation={"type": "prognostic-category", "typeLabel": "Chance of success at 6 months", "meter": True},
        calculatorNotice={"tone": "info", "title": "Children only", "message": "Use the age at the time of the operation, corrected for prematurity if your unit does so."},
        inputDefinitions=[single("age", "Age at operation", "Age", [o("lt1m", "Under 1 month", 0, "<1 mo"), o("1m", "1 month to under 6 months", 10, "1–<6 mo"), o("6m", "6 months to under 1 year", 30, "6–<12 mo"), o("1y", "1 year to under 10 years", 40, "1–<10 y"), o("10y", "10 years or over", 50, "≥10 y")]),
                          single("cause", "Cause of hydrocephalus", "Cause", [o("inf", "After infection", 0, "Infection"),
                                                                              o("mid", "Myelomeningocele, intraventricular haemorrhage, or a brain tumour outside the tectum", 20, "MMC/IVH/tumour"),
                                                                              o("oth", "Aqueduct stenosis, tectal tumour, or another cause", 30, "Aqueduct/tectal/other")]),
                          single("shunt", "Previous shunt", "Previous shunt", [o("yes", "Yes", 0, "Yes"), o("no", "No", 10, "No")])],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 90}, "display": "{total}", "share": "ETV Success Score {total}"},
        interpretationRules=[{"when": "total <= 40", "state": "low"}, {"when": "total <= 70", "state": "mid"}, {"state": "high"}],
        resultStates=[st("low", "high", "Low chance of success", "A score of {total} predicts about a {total}% chance that the ventriculostomy is still working at 6 months.", "0–40", "A shunt is usually the more reliable first operation. In the 2010 comparison the ventriculostomy failed earlier and more often than a shunt in this group.", 0, 40),
                      st("mid", "moderate", "Moderate chance of success", "A score of {total} predicts about a {total}% chance that the ventriculostomy is still working at 6 months.", "50–70", "Either operation is reasonable. Early failure is more common after ventriculostomy, but its later risk is lower than that of a shunt.", 41, 70),
                      st("high", "favorable", "High chance of success", "A score of {total} predicts about a {total}% chance that the ventriculostomy is still working 6 months later, from the facts known at this assessment.", "80–90", "Ventriculostomy is a good first choice when the anatomy of the third ventricle floor is suitable.", 71, 90)],
        clinicalContext=[C("The total is read directly as the approximate percentage chance of success at 6 months.", True),
                         C("It was derived from 618 children in several centres.")],
        clinicalInsights=[{"when": "age_value == 'lt1m' || age_value == '1m'", "importance": "major", "text": "Under 6 months, age alone takes away most of the points. Consider adding choroid plexus cauterisation where the experience exists; this score does not account for it."},
                          {"when": "cause_value == 'inf'", "text": "After tuberculous or bacterial meningitis, look at the cisterns on MRI. Heavy basal exudate or scarring makes failure more likely than the score suggests."}],
        limitations=[C("It predicts the group average, not the result in one child.", True), "It does not include the anatomy on MRI, such as a thick floor, a narrow prepontine space or a scarred cistern.", "It was not derived in adults."],
        confounders=conf(("More than one cause", "Score the cause that is most likely to be driving the hydrocephalus."), ("Prematurity", "Chronological and corrected age can fall in different bands.")),
        whatItDoesNotTellYou=["Whether the anatomy allows the operation.", "The risk of the operation itself.", "Success beyond 6 months."],
        commonErrors=["Scoring a tectal tumour as another brain tumour.", "Giving 10 points for a previous shunt instead of for no previous shunt."],
        relatedScores=[],
        guideSections={"what": "Three facts known before surgery, added to give the approximate percentage chance that an endoscopic third ventriculostomy still works at 6 months.",
                       "whenToUse": "When you are choosing between ventriculostomy and a shunt in a child, and when you explain the choice to the parents.",
                       "howToPerform": "Choose the age band at the time of surgery, the cause of the hydrocephalus and whether the child has ever had a shunt. The total is the sum.",
                       "clinicalContext": "Read it together with the MRI. The operation needs a thinned, bowed floor of the third ventricle and a clear prepontine space."},
        sources=[ETVSS_SRC, ETVSS_VAL], licensing={"status": "Published score with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- SOFA-2
    def organ(id_, label, short, opts, help=None): return single(id_, label, short, [o(i, t, i, str(i)) for i, t in enumerate(opts)], help=help)
    L.append(mk(id="sofa2", name="Sequential Organ Failure Assessment-2 (SOFA-2)", abbreviation="SOFA-2", aliases=["sofa2", "sofa-2", "sofa", "organ failure", "sepsis", "organ dysfunction"],
        category="neurocritical", subcategory="Organ dysfunction", specialties=["Critical Care", "Neurocritical Care"],
        version={"label": "SOFA-2 (Ranzani et al. 2025)", "detail": "Six organ systems scored 0 to 4, total 0 to 24. Brain, respiratory, cardiovascular and kidney rows differ from the original SOFA (1996), so totals from the two versions cannot be compared."},
        purpose="Describes the degree of organ dysfunction in critically ill adults, using the 2025 update of SOFA.", intendedPopulation="Adults in intensive care.",
        resultPresentation={"type": "severity", "typeLabel": "Organ dysfunction", "meter": False},
        calculatorNotice={"tone": "info", "title": "SOFA-2, not the original SOFA", "message": "Use the worst value in each 24 hours. Vasopressor doses are in µg/kg/min, given for at least 1 hour, with noradrenaline as the base."},
        inputDefinitions=[organ("brain", "Brain: Glasgow Coma Scale", "Brain", ["15", "13–14, or any drug given for delirium", "9–12", "6–8", "3–5"],
                                help="In a sedated patient use the last GCS before sedation. If it is not known, score 0. If only the motor response can be tested: obeys 0, localises 1, withdraws 2, abnormal flexion 3, extension, no response or generalised myoclonus 4."),
                          organ("resp", "Respiratory: PaO₂/FiO₂, mmHg (kPa)", "Respiratory", ["Above 300 (40)", "300 or less (40)", "225 or less (30)", "150 or less (20) with advanced ventilatory support", "75 or less (10) with advanced ventilatory support, or ECMO for respiratory failure"],
                                help="Advanced support means high-flow nasal oxygen, CPAP, non-invasive or invasive ventilation. Without an arterial gas, and only when SpO₂ is below 98%, use SpO₂/FiO₂: 1 at 300 or less, 2 at 250 or less, 3 at 200 or less and 4 at 120 or less, with support needed for 3 and 4."),
                          organ("cv", "Cardiovascular", "Cardiovascular", ["MAP 70 mmHg or above, no vasopressor or inotrope", "MAP below 70 mmHg, no vasopressor or inotrope", "Noradrenaline plus adrenaline up to 0.2, or any dose of another vasopressor or inotrope",
                                                                              "Noradrenaline plus adrenaline above 0.2 and up to 0.4, or up to 0.2 with another agent", "Noradrenaline plus adrenaline above 0.4, or above 0.2 with another agent, or mechanical support"],
                                help="Add the noradrenaline and adrenaline doses. Dopamine as the only drug scores 2 up to 20, 3 up to 40 and 4 above 40. If vasopressors are not available or not to be given, use MAP alone: 1 at 60 to 69, 2 at 50 to 59, 3 at 40 to 49 and 4 below 40."),
                          organ("liver", "Liver: total bilirubin, mg/dL (µmol/L)", "Liver", ["1.2 or less (20.6)", "3.0 or less (51.3)", "6.0 or less (102.6)", "12.0 or less (205)", "Above 12.0 (205)"]),
                          organ("kidney", "Kidney: creatinine, mg/dL (µmol/L), or urine output", "Kidney", ["1.2 or less (110)", "2.0 or less (170), or urine below 0.5 mL/kg/h for 6 to 12 h", "3.5 or less (300), or urine below 0.5 mL/kg/h for 12 h or more",
                                                                              "Above 3.5 (300), or urine below 0.3 mL/kg/h for 24 h or more, or no urine for 12 h", "On kidney replacement therapy, or meets the criteria for it"],
                                help="Criteria for replacement therapy: creatinine above 1.2 mg/dL or urine below 0.3 mL/kg/h for over 6 hours, together with potassium 6.0 mmol/L or more, or pH 7.20 or less with bicarbonate 12 mmol/L or less. Dialysis given only to clear a poison does not count."),
                          organ("haem", "Haemostasis: platelets, ×10³/µL", "Haemostasis", ["Above 150", "150 or less", "100 or less", "80 or less", "50 or less"])],
        calculationMethod={"type": "sum", "range": {"min": 0, "max": 24}, "display": "{total}", "share": "SOFA-2 {total} (B{brain} R{resp} CV{cv} L{liver} K{kidney} H{haem})"},
        interpretationRules=[{"when": "total == 0", "state": "zero"}, {"state": "scored"}],
        resultStates=[st("zero", "favorable", "No organ dysfunction measured", "No organ dysfunction measured by SOFA-2 at this assessment.", "0", "SOFA-2 covers six organ systems only. The gut and the immune system are not scored."),
                      st("scored", "informational", "SOFA-2 {total}", "A higher total means more organ dysfunction. In the 2025 study the odds of death in intensive care rose by about 38% for each extra point.", "1–24",
                         "Look at which organ carries the points and at the change from yesterday, more than at the total.")],
        clinicalContext=[C("SOFA-2 was developed and validated in about 3.3 million adult ICU admissions in nine countries.", True),
                         C("The current sepsis definition (Sepsis-3, 2016) was written for the original SOFA. State which version you used.")],
        clinicalInsights=[{"when": "brain >= 1", "importance": "major", "text": "In a neurosurgical patient the brain points may come from the primary disease and not from sepsis or multi-organ failure. Record the baseline."},
                          {"when": "haem >= 3", "text": "Platelets of 80 or less matter before surgery. Most neurosurgical units want at least 100 for a craniotomy."}],
        limitations=[C("It describes organ dysfunction in a group and is not meant to decide treatment limits for one patient.", True),
                     "Missing values are counted as normal on the first day, which lowers the score.", "Different vasopressors in different units change the cardiovascular points."],
        confounders=conf(("Sedation", "Use the GCS from before sedation."), ("Chronic organ disease", "Raises the baseline score, including in a patient on long-term dialysis."), ("Transfusion", "Changes the platelet count.")),
        whatItDoesNotTellYou=["The cause of the organ dysfunction.", "Whether infection is present.", "One patient's prognosis."],
        commonErrors=["Comparing a SOFA-2 total with an original SOFA total.", "Scoring respiration 3 or 4 without advanced ventilatory support.", "Leaving out the point for delirium when the GCS is 15 and the patient is on a drug for it."],
        relatedScores=[{"id": "sofa", "relation": "Original 1996 version"}],
        guideSections={"what": "The 2025 update of SOFA: dysfunction in six organ systems, each scored 0 to 4.",
                       "whenToUse": "On admission to intensive care and then daily.",
                       "howToPerform": "For each organ choose the row that matches the worst value in the last 24 hours. The total is the sum of the six.",
                       "clinicalContext": "It follows today's practice better than the original: high-flow oxygen counts as support, vasopressor doses are higher and delirium scores a point."},
        sources=[SOFA2_SRC], licensing={"status": "Published score, original wording", "note": "No reproduction restrictions identified for a paraphrased calculator."}))
    return L
