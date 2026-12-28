# -*- coding: utf-8 -*-
"""Drugs module, protocol pages added in v0.39 from guidelines read in full text (educational ranges, not prescriptions).
Built by build_drugs.py. Same rules as the other protocol files: every point and table names its sources and is paraphrased.
Everything here is pending pharmacist review."""
from topics import topic, P, T

SOURCES = {
    "p6_who_crypto": "World Health Organization. Guidelines for diagnosing, preventing and managing cryptococcal disease among adults, adolescents and children living with HIV. Geneva: WHO; 2022.",
}
LINKS = {
    "stroke-early-care": ["aspirin", "mannitol", "hypertonic-saline", "heparin", "enoxaparin", "insulin-regular", "labetalol", "nicardipine"],
    "crypto-meningitis": ["amphotericin-b-liposomal", "flucytosine", "fluconazole"],
    "prolactinoma": ["cabergoline", "bromocriptine"],
    "bells-palsy": ["prednisolone", "valaciclovir", "aciclovir"],
    "vancomycin-levels": ["vancomycin"],
}
PEND = "Pending pharmacist review."

# ============================================================================================== stroke, first days
topic("stroke-early-care", "Neurology & stroke", "Ischaemic stroke: first days and brain swelling",
      "Blood pressure, glucose, oxygen, swallowing and clot prevention after a stroke, and when swelling needs surgery.",
      [P("No thrombolysis or thrombectomy, and pressure below 220/120 mmHg: starting blood pressure treatment in the first 48 to 72 hours does not prevent death or dependency. At 220/120 mmHg or more the benefit is uncertain.", ["aha_ais"]),
       P("Treat high pressure early when another condition needs it, such as acute coronary syndrome, heart failure, aortic dissection, pre-eclampsia or bleeding after thrombolysis. Correct low pressure and low volume.", ["aha_ais"]),
       P("Glucose: treat below 60 mg/dL (3.3 mmol/L). For lasting high levels aim for 140 to 180 mg/dL (7.8 to 10 mmol/L). A tight target of 80 to 130 mg/dL gave no benefit and more severe hypoglycaemia.", ["aha_ais"]),
       P("Oxygen: give it only to keep saturation above 94%. Head position: routinely lying flat has no benefit over 30 degrees.", ["aha_ais"]),
       P("Swallow screen before any food, drink or tablets.", ["aha_ais"]),
       P("Aspirin within 48 hours of onset. After thrombolysis it is usually held for the first 24 hours.", ["aha_ais"]),
       P("Reduced mobility: use intermittent pneumatic compression. Low-dose heparin is reasonable to lower the risk of clots. Do not use elastic stockings: they damage skin.", ["aha_ais"]),
       P("Do not give preventive antiseizure medication, and do not give full anticoagulation in the first 48 hours just to stop early worsening.", ["aha_ais"]),
       P("Large cerebral or cerebellar infarct: watch closely for swelling in the first days, transfer early to a centre with neurosurgery, and talk with the family early about options and likely outcome.", ["aha_ais"]),
       P("Swelling with worsening: osmotic therapy is reasonable as a bridge to surgery. Do not use steroids, barbiturates or hypothermia for it. IV glibenclamide did not help.", ["aha_ais"])],
      [T("Surgery for swelling (AHA 2026)", ["Situation", "Advice"],
         [["Middle cerebral artery infarct, age 60 or under, worsening within 48 h", "Decompressive craniectomy with dural expansion: lowers deaths and improves function"],
          ["Middle cerebral artery infarct, over 60, worsening within 48 h", "May be considered to reduce deaths"],
          ["When to act", "Falling consciousness from swelling is a reasonable trigger"],
          ["Cerebellar infarct with obstructive hydrocephalus", "Ventricular drain: recommended; craniectomy depends on size and brainstem compression"],
          ["Cerebellar infarct, worsening from brainstem compression, or 35 mL or more", "Suboccipital craniectomy with dural expansion: recommended"]],
         ["aha_ais"], note="Thrombolysis earlier does not rule out craniectomy. " + PEND)],
      ["Limits after thrombolysis or thrombectomy are different: see the acute ischaemic stroke page.",
       "New drowsiness, vomiting or a blown pupil in a large infarct needs an urgent CT."],
      ["aha_ais"],
      keywords=["stroke", "stroke unit", "malignant mca", "hemicraniectomy", "decompressive craniectomy", "cerebellar infarct", "brain swelling", "oedema", "dysphagia", "swallow", "glucose", "permissive hypertension", "ipc"])

# ============================================================================================== cryptococcal meningitis
topic("crypto-meningitis", "Neurocritical care", "Cryptococcal meningitis: HIV",
      "Test CSF for cryptococcal antigen, start the three-drug induction, drain CSF when pressure is high, and delay antiretrovirals.",
      [P("Suspect it in anyone with HIV and headache, fever or confusion. Do a prompt lumbar puncture with opening pressure and a rapid cryptococcal antigen test on CSF; use India ink if the antigen test is not available.", ["p6_who_crypto"]),
       P("Raised pressure by itself is not a reason to avoid lumbar puncture in suspected cryptococcal meningitis. Contraindications are a clotting problem, a suspected mass (focal signs other than a sixth nerve palsy, or repeated seizures; CT if possible) and major spinal deformity.", ["p6_who_crypto"]),
       P("Induction, preferred: one dose of liposomal amphotericin B 10 mg/kg, with flucytosine 100 mg/kg a day in 4 doses and fluconazole 1200 mg daily, both for 14 days.", ["p6_who_crypto"]),
       P("Opening pressure 25 cm H2O or more counts as raised. Drain CSF to below 20 cm H2O, or to half if it starts very high; 20 to 30 mL is usually enough. Recheck the pressure after every 10 mL.", ["p6_who_crypto"]),
       P("Symptoms of raised pressure that persist: repeat the lumbar puncture every day until they settle or pressure is normal for at least 2 days. Do an early repeat puncture in everyone, even without symptoms.", ["p6_who_crypto"]),
       P("Do not give steroids routinely during induction.", ["p6_who_crypto"]),
       P("Do not start antiretroviral therapy at once: it raises mortality. Wait 4 to 6 weeks from the start of antifungal treatment.", ["p6_who_crypto"])],
      [T("Treatment phases (adults)", ["Phase", "Regimen", "Length"],
         [["Induction, preferred", "Liposomal amphotericin B 10 mg/kg once + flucytosine 25 mg/kg every 6 h + fluconazole 1200 mg daily", "14 days"],
          ["Consolidation", "Fluconazole 800 mg daily", "8 weeks"],
          ["Maintenance", "Fluconazole 200 mg daily", "Until CD4 is over 200 and viral load is suppressed on treatment"]],
         ["p6_who_crypto"], note=PEND),
       T("If a drug is missing (adults, induction)", ["Not available", "Use instead"],
         [["Liposomal amphotericin", "Amphotericin B deoxycholate 1 mg/kg daily + flucytosine for 7 days, then fluconazole 1200 mg daily for 7 days"],
          ["Any amphotericin", "Fluconazole 1200 mg daily + flucytosine for 14 days"],
          ["Flucytosine", "Liposomal amphotericin 3–4 mg/kg daily + fluconazole 1200 mg daily for 14 days"],
          ["Both of these", "Amphotericin B deoxycholate 1 mg/kg daily + fluconazole 1200 mg daily for 14 days"]],
         ["p6_who_crypto"], note="Regimens with flucytosine work better: try to get it."),
       T("Children and adolescents", ["Drug", "Dose"],
         [["Amphotericin and flucytosine", "Same mg/kg doses as adults"],
          ["Fluconazole, induction", "12 mg/kg daily, maximum 800 mg"],
          ["Fluconazole, consolidation", "6–12 mg/kg daily, maximum 800 mg"],
          ["Fluconazole, maintenance", "6 mg/kg daily"]],
         ["p6_who_crypto"], note=PEND)],
      ["Amphotericin: watch potassium, magnesium, creatinine and haemoglobin, and give fluids first, especially with the deoxycholate form.",
       "Exclude tuberculous meningitis, a close mimic."],
      ["p6_who_crypto"],
      keywords=["cryptococcal", "cryptococcus", "crypto", "hiv", "aids", "fungal meningitis", "crag", "india ink", "amphotericin", "flucytosine", "fluconazole", "therapeutic lumbar puncture", "opening pressure"])

# ============================================================================================== prolactinoma
topic("prolactinoma", "Neurosurgery", "High prolactin and prolactinoma",
      "Rule out other causes, treat with cabergoline first, and know when surgery and pregnancy change the plan.",
      [P("One raised prolactin sample, taken without undue stress, confirms the diagnosis. Dynamic tests are not needed.", ["ne_melmed2011"]),
       P("Look for other causes first: medicines (antipsychotics, metoclopramide), pregnancy, kidney failure, hypothyroidism, and a parasellar mass pressing on the stalk.", ["ne_melmed2011"]),
       P("Very large tumour but only mildly raised prolactin: ask the laboratory to dilute the sample, because the assay can read falsely low (hook effect). No symptoms: check for macroprolactin.", ["ne_melmed2011"]),
       P("Symptomatic prolactinoma of any size: a dopamine agonist lowers prolactin, shrinks the tumour and restores gonadal function. Cabergoline is preferred because it works better and shrinks tumours more often.", ["ne_melmed2011"]),
       P("A microprolactinoma without symptoms does not need a dopamine agonist.", ["ne_melmed2011"]),
       P("Tapering can be tried after at least 2 years, with normal prolactin and no visible tumour on MRI, under close follow-up.", ["ne_melmed2011"]),
       P("Poor response: raise cabergoline as far as tolerated before surgery, and change from bromocriptine to cabergoline. Offer transsphenoidal surgery when high doses are not tolerated or do not work.", ["ne_melmed2011"]),
       P("Pregnancy: stop the dopamine agonist as soon as pregnancy is known. A woman with a large tumour near the chiasm may need to continue it. New severe headache or visual loss needs visual fields and MRI without gadolinium; bromocriptine is used if the tumour grows.", ["ne_melmed2011"], check="Continuing treatment for selected macroprolactinomas is summarised from the guideline text.")],
      [T("Doses (adults)", ["Drug", "Start", "Usual"],
         [["Cabergoline", "0.25–0.5 mg once or twice a week", "1 mg a week, up to 2 mg a week or more in resistant tumours"],
          ["Bromocriptine", "1.25–2.5 mg at bedtime with food", "2.5–15 mg daily in divided doses"]],
         ["ne_melmed2011", "ne_parlodel_pi"], note="Full doses are on each medicine's page. " + PEND)],
      ["Very high cabergoline doses for a long time: echocardiography may be needed. At 1–2 mg a week regular screening is unlikely to be needed.",
       "Sudden headache with visual loss may be pituitary apoplexy: see that page."],
      ["ne_melmed2011", "ne_parlodel_pi"],
      keywords=["prolactinoma", "prolactin", "hyperprolactinaemia", "hyperprolactinemia", "cabergoline", "bromocriptine", "hook effect", "macroprolactin", "galactorrhoea", "pituitary adenoma"])

# ============================================================================================== Bell's palsy
topic("bells-palsy", "Neurology & stroke", "Bell's palsy",
      "Exclude other causes, start a steroid within 72 hours, protect the eye, and review at 3 months.",
      [P("Bell's palsy is sudden weakness of one side of the face, forehead included, reaching its worst within 72 hours and with no cause found. Take a history and examine to exclude other causes, stroke first.", ["sa_aaohns_bell"], check="Forehead sparing in stroke is general teaching."),
       P("Do not order routine blood tests or imaging for a new typical case.", ["sa_aaohns_bell"]),
       P("Age 16 and over: give an oral steroid within 72 hours of onset.", ["sa_aaohns_bell"]),
       P("An antiviral may be added to the steroid within 72 hours; any extra benefit is small. Never give an antiviral alone.", ["sa_aaohns_bell"]),
       P("Eye that does not close fully: protect it with drops by day, ointment and taping at night.", ["sa_aaohns_bell"]),
       P("Nerve conduction tests: not for incomplete paralysis; they may be offered when paralysis is complete.", ["sa_aaohns_bell"]),
       P("Refer or reassess for any new or worsening neurological sign, any eye symptom, or incomplete recovery at 3 months.", ["sa_aaohns_bell"])],
      [T("Steroid regimens (adults)", ["Drug", "Dose"],
         [["Prednisolone", "50 mg once daily for 10 days"],
          ["Or prednisolone", "60 mg daily for 5 days, then reduce by 10 mg a day over 5 days"]],
         ["sa_aaohns_bell"], note="Started within 72 hours. " + PEND)],
      ["Red flags: gradual onset over weeks, both sides affected, other cranial nerves, a parotid lump, ear vesicles, or a previous palsy on the same side.",
       "Record the House-Brackmann grade at the first visit so that recovery can be judged."],
      ["sa_aaohns_bell"],
      keywords=["bell's palsy", "bells palsy", "facial palsy", "facial nerve", "facial weakness", "house-brackmann", "prednisolone", "valaciclovir", "eye care"])

# ============================================================================================== vancomycin
topic("vancomycin-levels", "Neurocritical care", "Vancomycin: loading, levels and dialysis",
      "Dose serious MRSA infection by AUC rather than trough, with loading doses for obesity, dialysis and children.",
      [P("Serious MRSA infection: aim for an AUC of 400 to 600 mg·h/L (MIC 1 mg/L or less). A trough of 15 to 20 mg/L is no longer advised as the target there, because it causes more kidney injury.", ["ab_vanco2020"]),
       P("Meningitis and ventriculitis: evidence for an AUC target is lacking. The 2017 IDSA guideline keeps a trough of 15 to 20 mg/L.", ["ab_vanco2020", "ab_idsa2017"]),
       P("Estimate the AUC with Bayesian software from one or two levels, or from two levels taken 1 to 2 hours after the infusion and at the end of the interval.", ["ab_vanco2020"]),
       P("Critically ill with suspected serious MRSA: a loading dose of 20 to 35 mg/kg actual weight, maximum 3 g, reaches the target sooner.", ["ab_vanco2020"]),
       P("Take levels early, within 24 to 48 hours. In unstable patients repeat them daily; when stable, once a week is enough.", ["ab_vanco2020"], check="Frequency summarised from the guideline text.")],
      [T("Starting doses", ["Patient", "Loading dose", "Then"],
         [["Adult, normal kidneys", "20–35 mg/kg if critically ill, maximum 3 g", "15–20 mg/kg every 8–12 h"],
          ["Obesity", "20–25 mg/kg, maximum 3 g", "By levels; most need no more than 4.5 g a day"],
          ["Continuous infusion", "15–20 mg/kg", "30–40 mg/kg a day, up to 60 mg/kg; steady level 20–25 mg/L"],
          ["CRRT, 20–25 mL/kg/h", "20–25 mg/kg", "7.5–10 mg/kg every 12 h, by levels"],
          ["Child, 3 months to under 12 years", "By local protocol", "60–80 mg/kg a day in 4 doses"],
          ["Child, 12 years and over", "By local protocol", "60–70 mg/kg a day in 3 or 4 doses"]],
         ["ab_vanco2020"], note="Children: usual maximum 3.6 g a day. Haemodialysis: aim for a pre-dialysis level of 15–20 mg/L. " + PEND)],
      ["Infuse at 10 to 15 mg/min or slower: at least 1 hour for each gram.",
       "Piperacillin-tazobactam with vancomycin raises the risk of kidney injury."],
      ["ab_vanco2020", "ab_idsa2017"],
      keywords=["vancomycin", "auc", "trough", "mrsa", "loading dose", "levels", "therapeutic drug monitoring", "obesity", "dialysis", "crrt", "continuous infusion"])
