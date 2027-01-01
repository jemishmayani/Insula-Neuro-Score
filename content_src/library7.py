"""Insula Neuro Score — v0.22 additions: Evans index, frontal and occipital horn ratio (FOHR), pupils.
Checked against the sources in each item's `sources` field. Descriptors are paraphrased in original wording.
No threshold is stated beyond what the cited sources report (FOHR has a reported normal mean, not a validated cut-off)."""
from library import o, single, st, conf, score

REVIEWED = "2026-12-14"


def mk(**k):
    d = score(**k); d["lastReviewed"] = REVIEWED; return d


def C(text, major=False):
    return {"text": text, "importance": "major"} if major else {"text": text}


def mm(id, label, short, help, lo=1, hi=250):
    return {"id": id, "type": "decimal", "label": label, "short": short, "unit": "mm", "min": lo, "max": hi, "decimals": 1, "help": help}


MEAS = lambda label: {"type": "measurement", "typeLabel": label, "meter": False}

EVANS_SRC = [{"citation": "Evans WA Jr. An encephalographic ratio for estimating ventricular enlargement and cerebral atrophy. Arch Neurol Psychiatry. 1942;47(6):931-937."},
             {"citation": "Zhou X, Xia J. Application of Evans index in normal pressure hydrocephalus patients: a mini review. Front Aging Neurosci. 2022;13:783092."}]
FOHR_SRC = [{"citation": "O'Hayon BB, Drake JM, Ossip MG, Tuli S, Clarke M. Frontal and occipital horn ratio: a linear estimate of ventricular size for multiple imaging modalities in pediatric hydrocephalus. Pediatr Neurosurg. 1998;29(5):245-249."},
            {"citation": "Kulkarni AV, Drake JM, Armstrong DC, Dirks PB. Measurement of ventricular size: reliability of the frontal and occipital horn ratio compared to subjective assessment. Pediatr Neurosurg. 1999;31(2):65-70."}]
BTF_SRC = {"citation": "Brain Trauma Foundation. Early indicators of prognosis in severe traumatic brain injury: pupillary diameter and light reflex. J Neurotrauma. 2000;17(6-7):583-590."}
GCSP_SRC = {"citation": "Brennan PM, Murray GD, Teasdale GM. Simplifying the use of prognostic information in traumatic brain injury. Part 1: The GCS-Pupils score. J Neurosurg. 2018;128(6):1612-1620."}


def build():
    L = []

    # ---------------------------------------------------------------- Evans index
    L.append(mk(id="evans", name="Evans Index", abbreviation="Evans index", aliases=["evans", "evans ratio", "evans' index", "ventriculomegaly", "frontal horn ratio", "nph"],
        category="exam", subcategory="Ventricular size (imaging)", specialties=["Neurosurgery", "Neurology", "Neuroradiology"],
        version={"label": "Evans (1942): frontal horn width ÷ maximal inner skull diameter", "detail": "Both widths are measured on the same axial CT or MRI slice, at the level of the frontal horns. Evans described 0.20–0.25 as normal, 0.25–0.30 as early or questionable enlargement and over 0.30 as definite enlargement; over 0.30 is the threshold used in normal pressure hydrocephalus criteria."},
        purpose="A linear estimate of lateral ventricle size on axial CT or MRI.", intendedPopulation="Adults having CT or MRI of the brain.",
        resultPresentation=MEAS("Ventricular size ratio"),
        calculatorNotice={"tone": "info", "title": "Same slice, inner table", "message": "Measure the widest span of the frontal horns, then the widest inner-table skull diameter on the same axial slice. Use the same unit for both."},
        inputDefinitions=[mm("fh", "Maximal width of the frontal horns", "Frontal horns", "Between the lateral walls of the two frontal horns, at their widest."),
                          mm("sk", "Maximal inner skull diameter, same slice", "Inner skull", "Inner table to inner table, at the widest point of the same slice.")],
        calculationMethod={"type": "expression", "expression": "fh / sk", "range": {"min": 0, "max": 1}, "formula": "{fh} ÷ {sk}", "display": "{fixed(total, total != 0.3 && total != 0.25 && min(abs(total - 0.3), abs(total - 0.25)) < 0.0051 ? 3 : 2)}", "share": "Evans index {fixed(total, total != 0.3 && total != 0.25 && min(abs(total - 0.3), abs(total - 0.25)) < 0.0051 ? 3 : 2)} (frontal horns {fh} mm, inner skull {sk} mm)"},
        consistencyRules=[{"when": "fh >= sk", "severity": "error", "inputs": ["fh"], "message": "The frontal horn width must be smaller than the inner skull diameter. Check the measurements and units."}],
        interpretationRules=[{"when": "total > 0.30", "state": "enl"}, {"when": "total > 0.25", "state": "border"}, {"state": "norm"}],
        resultStates=[st("norm", "favorable", "Not enlarged", "Evans index 0.25 or less at this assessment: within the range Evans described as normal.", "≤0.25", "A normal ratio does not exclude disproportionate enlargement of other parts of the ventricles."),
                      st("border", "low", "Borderline", "Evans index over 0.25 and up to 0.30: early or questionable enlargement.", "0.25–0.30", "Correlate with age, the rest of the imaging and previous scans."),
                      st("enl", "moderate", "Ventriculomegaly", "Evans index over 0.30: ventricular enlargement.", ">0.30", "Enlargement alone does not distinguish hydrocephalus from atrophy.")],
        clinicalContext=[C("Over 0.30 is the imaging criterion for ventricular enlargement in normal pressure hydrocephalus guidelines.", True), C("Quick to measure on any axial CT or MRI without software.")],
        clinicalInsights=[{"when": "total > 0.30", "text": "Look for features that favour hydrocephalus over atrophy: disproportionately enlarged subarachnoid spaces, a narrow callosal angle, tight high-convexity sulci."},
                          {"text": "Use the same method on follow-up scans; small changes are within measurement error."}],
        limitations=[C("Varies with slice level and angle; it is a rough marker of ventricular volume.", True), "Rises with age, and normal elderly people can exceed 0.30.", "Insensitive to occipital or temporal horn enlargement.", "Poor at detecting change after shunting compared with volume."],
        confounders=conf(("Cerebral atrophy", "Enlarges the ventricles without raised pressure."), ("Slice choice", "Measuring the skull on a lower slice lowers the ratio."), ("Head tilt", "An oblique slice changes both widths.")),
        whatItDoesNotTellYou=["Whether the enlargement is hydrocephalus or atrophy.", "Whether a shunt will help.", "Intracranial pressure."],
        commonErrors=["Measuring the skull diameter on a different slice from the frontal horns.", "Using the outer table instead of the inner table.", "Measuring the septum to one wall instead of wall to wall."],
        guideSections={"what": "The ratio of the widest span of the frontal horns to the widest inner skull diameter on the same axial slice.", "whenToUse": "Suspected ventriculomegaly, normal pressure hydrocephalus work-up, and simple follow-up of ventricular size.",
                       "howToPerform": "Choose the axial slice where the frontal horns are widest. Measure between their lateral walls, then measure inner table to inner table at the widest point of that same slice. Divide.",
                       "clinicalContext": "A screening measure only: normal pressure hydrocephalus also needs the typical clinical features."},
        sources=EVANS_SRC, licensing={"status": "Published method with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- FOHR
    L.append(mk(id="fohr", name="Frontal and Occipital Horn Ratio", abbreviation="FOHR", aliases=["fohr", "frontal occipital horn ratio", "fronto-occipital horn ratio", "for", "ventricular size", "paediatric hydrocephalus", "pediatric hydrocephalus"],
        category="exam", subcategory="Ventricular size (imaging)", specialties=["Neurosurgery", "Paediatric Neurosurgery", "Neuroradiology"],
        version={"label": "O'Hayon et al. (1998): (frontal + occipital horn width) ÷ (2 × biparietal diameter)", "detail": "Frontal and occipital horn widths are each measured where they are widest, which may be on different axial slices; the biparietal (inner table) diameter is the widest. Validated on CT, MRI and ultrasound in children. The normal value reported was 0.37, independent of age; O'Hayon and colleagues did not set a cut-off for hydrocephalus."},
        purpose="A linear estimate of lateral ventricle size that includes the occipital horns, which often enlarge more than the frontal horns in children.", intendedPopulation="Children with hydrocephalus or shunts, on CT, MRI or cranial ultrasound; also used in adults.",
        resultPresentation=MEAS("Ventricular size ratio"),
        calculatorNotice={"tone": "info", "title": "Each width at its widest", "message": "Frontal and occipital horns are each measured at their widest, even on different slices. Use the same unit for all three."},
        inputDefinitions=[mm("f", "Maximal width of the frontal horns", "Frontal horns", "Between the lateral walls of the frontal horns, at their widest."),
                          mm("oc", "Maximal width of the occipital horns", "Occipital horns", "Between the lateral walls of the occipital horns, at their widest (may be a different slice)."),
                          mm("bpd", "Maximal biparietal diameter (inner table)", "Biparietal", "Inner table to inner table, at the widest point.")],
        calculationMethod={"type": "expression", "expression": "(f + oc) / (2 * bpd)", "range": {"min": 0, "max": 1}, "formula": "({f} + {oc}) ÷ (2 × {bpd})", "display": "{fixed(total, 2)}", "share": "FOHR {fixed(total, 2)} (frontal {f} mm, occipital {oc} mm, biparietal {bpd} mm)"},
        consistencyRules=[{"when": "max(f, oc) >= bpd", "severity": "error", "inputs": ["bpd"], "message": "Each horn width must be smaller than the biparietal diameter. Check the measurements and units."}],
        interpretationRules=[{"state": "val"}],
        resultStates=[st("val", "informational", "FOHR {fixed(total, 2)}", "Frontal and occipital horn ratio. The normal value reported in children was about 0.37, independent of age.", None,
                         "There is no single validated cut-off for hydrocephalus. Compare with the patient's own previous scans and the clinical picture.")],
        clinicalContext=[C("Correlates with ventricular volume better than the Evans index, especially when the occipital horns are enlarged.", True), C("Reliable between observers, so useful for follow-up of shunted children.")],
        clinicalInsights=[{"when": "total >= 0.37", "text": "At or above the normal value reported in children (0.37). Trend against previous scans matters more than one value."},
                          {"text": "Measure the same way on every scan, with the same modality where possible."}],
        limitations=[C("No validated cut-off separates hydrocephalus from normal or from atrophy.", True), "Slit or very asymmetric ventricles are poorly described by a ratio.", "Ultrasound, CT and MRI values are close but not identical."],
        confounders=conf(("Cerebral atrophy", "Enlarges the ventricles without raised pressure."), ("Asymmetric ventricles", "One large horn can dominate the sum."), ("Head shape", "Very long or wide heads change the biparietal diameter.")),
        whatItDoesNotTellYou=["Whether the shunt is working.", "Intracranial pressure.", "The cause of the ventricular enlargement."],
        commonErrors=["Forcing the frontal and occipital horns onto one slice that shows neither at its widest.", "Using the outer table for the biparietal diameter.", "Mixing mm and cm between inputs."],
        guideSections={"what": "The sum of the widest frontal and widest occipital horn spans, divided by twice the widest biparietal inner diameter.", "whenToUse": "Paediatric hydrocephalus and shunt follow-up on CT, MRI or ultrasound.",
                       "howToPerform": "Find the slice where the frontal horns are widest and measure wall to wall. Find the slice where the occipital horns are widest and measure wall to wall. Measure the widest inner-table biparietal diameter. FOHR = (frontal + occipital) ÷ (2 × biparietal).",
                       "clinicalContext": "A quick linear measure of ventricular size, used mainly in children with hydrocephalus."},
        sources=FOHR_SRC, licensing={"status": "Published method with attribution", "note": "No reproduction restrictions identified."}))

    # ---------------------------------------------------------------- Pupils
    def reaction(id, label, short, eye):
        return single(id, label, short,
                      [o("brisk", "Brisk", 0, "brisk", "Constricts promptly to bright light."),
                       o("sluggish", "Sluggish", 0, "sluggish", "Constricts slowly or partly; still counts as reacting."),
                       o("fixed", "Fixed (no reaction)", 1, "fixed", "Less than 1 mm constriction to bright light.")],
                      help="Shine a bright light into the " + eye + " eye only, and watch that pupil.",
                      nt={"label": "Not assessable", "code": "NT", "reasons": ["Eye injury or swelling", "Prior eye surgery or disease", "Drug effect (e.g. dilating drops)"], "description": "Reaction cannot be assessed in this eye."})
    L.append(mk(id="pupils", name="Pupil Size and Reaction (each eye)", abbreviation="Pupils", aliases=["pupils", "pupil", "pupillary", "anisocoria", "blown pupil", "fixed dilated pupil", "prs", "pupil reactivity"],
        category="tbi", subcategory="Pupils", specialties=["Neurosurgery", "Neurocritical Care", "Trauma", "Emergency Medicine"],
        version={"label": "Pupil size (mm) and light reaction for each eye, with the Pupil Reactivity Score (Brennan et al. 2018)", "detail": "Definitions follow the Brain Trauma Foundation: asymmetry is a size difference of 1 mm or more; a fixed pupil constricts less than 1 mm to bright light; a dilated pupil is larger than 4 mm. The Pupil Reactivity Score counts fixed pupils: 0, 1 or 2."},
        purpose="Records each pupil's size and reaction to light, and gives the Pupil Reactivity Score used in GCS-P.", intendedPopulation="Patients with head injury or reduced consciousness; any neurological examination.",
        resultPresentation={"type": "severity", "typeLabel": "Pupil Reactivity Score", "meter": False},
        calculatorNotice={"tone": "info", "title": "Look at each eye on its own", "message": "Note size in mm before the light, then the direct reaction of the same pupil. Check for eye injury, drops or prior eye surgery first."},
        components=[{"id": "right", "label": "Right eye", "inputs": ["rs", "rr"], "showSubtotal": False}, {"id": "left", "label": "Left eye", "inputs": ["ls", "lr"], "showSubtotal": False}],
        inputDefinitions=[mm("rs", "Right pupil size", "R size", "Diameter at rest, in mm (a pupil gauge helps).", 1, 10), reaction("rr", "Right pupil reaction to light", "R reaction", "right"),
                          mm("ls", "Left pupil size", "L size", "Diameter at rest, in mm.", 1, 10), reaction("lr", "Left pupil reaction to light", "L reaction", "left")],
        calculationMethod={"type": "expression", "expression": "rr + lr", "notTestablePolicy": "block", "range": {"min": 0, "max": 2}, "formula": "R {rs} mm {rr_code} · L {ls} mm {lr_code}",
                           "display": "PRS {total}", "share": "Pupils: R {rs} mm {rr_code}, L {ls} mm {lr_code} (PRS {total})"},
        notTestable={"label": "PRS not reported", "summary": "One pupil's reaction cannot be assessed, so the Pupil Reactivity Score is not reported. Record the findings for each eye.",
                     "display": "No PRS", "share": "Pupils: R {rs} mm {rr_code}, L {ls} mm {lr_code} (PRS not reported)"},
        interpretationRules=[{"when": "total == 0", "state": "p0"}, {"when": "total == 1", "state": "p1"}, {"state": "p2"}],
        resultStates=[st("p0", "favorable", "Both pupils react", "Both pupils react to light at this assessment (PRS 0).", "PRS 0", "Check sizes for asymmetry; reacting pupils can still differ in size, and pupils can change quickly after head injury."),
                      st("p1", "high", "One pupil fixed", "One pupil does not react to light (PRS 1).", "PRS 1", "Correlate with GCS, pupil size, eye causes and imaging. After head injury, a new fixed or dilated pupil is a warning sign of herniation."),
                      st("p2", "critical", "Both pupils fixed", "Neither pupil reacts to light (PRS 2).", "PRS 2", "Correlate with drugs, hypothermia, eye causes, GCS and imaging.")],
        clinicalContext=[C("Pupil reactivity adds prognostic information to the GCS in traumatic brain injury (GCS-P = GCS − PRS).", True),
                         C("A change in size or reaction on repeated checks matters more than one reading.")],
        clinicalInsights=[{"when": "abs(rs - ls) >= 1", "importance": "major", "text": "Pupil sizes differ by 1 mm or more: asymmetry by the Brain Trauma Foundation definition."},
                          {"when": "max(rs, ls) > 4", "text": "A pupil larger than 4 mm counts as dilated by the Brain Trauma Foundation definition."},
                          {"text": "Use the PRS with the GCS components to report GCS-P."}],
        limitations=[C("Bedside size estimates vary between observers; a pupillometer is more reliable.", True), "Drugs (opioids, atropine, dilating drops), eye injury and prior surgery change pupils without brain injury.", "Ambient light changes resting size."],
        confounders=conf(("Drugs", "Opioids constrict; atropine and dilating drops dilate."), ("Eye injury or surgery", "Can fix or deform a pupil without intracranial cause."), ("Third nerve injury", "A dilated pupil can be local nerve damage rather than herniation.")),
        whatItDoesNotTellYou=["The cause of a pupil abnormality.", "Intracranial pressure.", "Whether surgery is needed."],
        commonErrors=["Judging reaction in the other eye (consensual) instead of the eye being tested.", "Calling a sluggish pupil fixed.", "Not recording sizes in mm."],
        guideSections={"what": "Size in mm and direct light reaction for each pupil, summarised as the Pupil Reactivity Score (number of fixed pupils).",
                       "whenToUse": "Every head injury and reduced-consciousness assessment, and on each repeat neurological check.",
                       "howToPerform": "In steady light, estimate each pupil's diameter with a gauge. Shine a bright light into one eye and watch that pupil; repeat for the other. Fixed means less than 1 mm constriction.",
                       "clinicalContext": "Asymmetry ≥1 mm, a dilated pupil (>4 mm) or a fixed pupil after head injury are warning signs; combine with GCS (GCS-P)."},
        sources=[BTF_SRC, GCSP_SRC], licensing={"status": "Published definitions with attribution", "note": "No reproduction restrictions identified."}))
    return L
