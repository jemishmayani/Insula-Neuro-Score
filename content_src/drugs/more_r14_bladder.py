# -*- coding: utf-8 -*-
"""Round 14: six bladder medicines for the neurogenic bladder. Generic names only. Layout as in more_r12_common.py.
Mirabegron and trospium doses were read from label summaries on 1 January 2027; the others are standard label doses, to be checked."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO
from more_r12_common import READ
URO = "Urology"
SOURCES = {
    "r14_mirabegron": "Mirabegron extended-release tablets, US prescribing information (DailyMed), and EU and UK summaries of product characteristics, 2026.",
    "r14_trospium": "Trospium chloride 20 mg tablets, US prescribing information (DailyMed setid 48d1b484-ee0a-4d66-9b45-4ba34e65ed13).",
    "r14_tolterodine": "Tolterodine tartrate tablets and extended-release capsules, US prescribing information.",
    "r14_darifenacin": "Darifenacin extended-release tablets, US prescribing information.",
    "r14_bethanechol": "Bethanechol chloride tablets, US prescribing information.",
    "r14_alfuzosin": "Alfuzosin extended-release tablets, US prescribing information.",
}
META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", ""); page["check"] = page["check"] + [READ]
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


T = ["neurogenic-bladder-medicines"]
NOT = "Dose not checked line by line against the current label"
AM_SE = {"common": ["Dry mouth, constipation and blurred vision are common."], "serious": ["Urine retention can occur.", "Confusion can occur, above all in older people.", "Angioedema is rare."]}
AM_CI = ["Do not give it in urine retention, unless the bladder is emptied by catheter.", "Do not give it in gastric retention or uncontrolled narrow-angle glaucoma."]
AM_CA = ["Measure the urine left after voiding before and after starting.", "In spinal injury at T6 or above, a full bladder can cause dysreflexia."]
AM_MON = ["Check residual urine at 2 to 4 weeks, and bowels and memory at each visit."]
AM_INT = ["Other antimuscarinics, such as amitriptyline and trihexyphenidyl, add to dry mouth, constipation and confusion.", "It opposes donepezil and rivastigmine."]

add("mirabegron", "Mirabegron", "Beta-3 agonist (bladder)", [("Peak", "About 3.5 h"), ("Half-life", "About 50 h"), ("Metabolism", "Several routes; it blocks CYP2D6"), ("Excretion", "Urine and faeces")], T,
    summary="Mirabegron relaxes the bladder wall so that it holds more. It does not cause dry mouth, constipation or confusion, so it suits older people and those with Parkinson's disease or poor memory. It can raise blood pressure.",
    adult=[D("Overactive bladder; neurogenic overactivity (off-label in adults)", ("Oral, extended-release", ["25 mg once a day", "After 4 to 8 weeks, 50 mg once a day if needed"]))],
    paeds=[D("Neurogenic detrusor overactivity, 3 years and older, 35 kg or more", ("Oral, extended-release, with food", ["25 mg once a day", "After 4 to 8 weeks, 50 mg once a day if needed"]))], paeds_note="Under 35 kg an oral suspension is used, by weight. Read its label.",
    renal=["eGFR 15 to 29: no more than 25 mg a day.", "End-stage disease: not advised."], hepatic=["Moderate disease: no more than 25 mg a day.", "Severe disease: not advised."], pregnancy=["There are few data."], lactation=["It is not known whether it passes into milk."],
    moa="It stimulates beta-3 receptors on the bladder muscle. This raises cyclic AMP and relaxes the wall during filling.",
    adverse={"common": ["Raised blood pressure, headache, a cold and urine infection may occur."], "serious": ["Very high blood pressure can occur.", "Urine retention can occur, more with an antimuscarinic.", "Angioedema is rare."]},
    interactions=["It raises metoprolol, flecainide, desipramine and other CYP2D6 medicines.", "Start digoxin at the lowest dose and check its level."], contra=["Do not give it with severe uncontrolled high blood pressure."], cautions=["It is not advised in severe high blood pressure, including uncontrolled dysreflexia."],
    admin=["Swallow it whole. Do not crush it or give it by tube."], monitor=["Blood pressure before and regularly after.", "Residual urine, above all with an antimuscarinic."], refs=["r14_mirabegron", "p9_eauneuro"], check=["Use in adults with neurogenic bladder is off-label"])
add("tolterodine", "Tolterodine", "Antimuscarinic (bladder)", [("Half-life", "2 to 4 h; about 10 h in poor CYP2D6 metabolisers"), ("Metabolism", "Liver, by CYP2D6, to an active form, and CYP3A4")], T,
    summary="Tolterodine calms an overactive bladder. It enters the brain less than oxybutynin, and dry mouth is milder.",
    adult=[D("Overactive bladder; neurogenic overactivity (off-label)", ("Oral", ["2 mg twice a day", "Or 4 mg extended-release once a day", "Reduce to 1 mg twice a day or 2 mg extended-release if not tolerated"]))], paeds_note="It is not established in children.",
    renal=["CrCl 10 to 30 mL/min: 1 mg twice a day, or 2 mg extended-release once a day."], hepatic=["Mild or moderate disease: 1 mg twice a day, or 2 mg extended-release once a day.", "Severe disease: avoid the extended-release form."], pregnancy=["Use it only when clearly needed."], lactation=["Avoid it. There are no data."],
    moa="It blocks muscarinic receptors on the bladder muscle, so it contracts less during filling.", adverse=AM_SE, interactions=["Ketoconazole, clarithromycin and other strong CYP3A4 blockers: halve the dose."] + AM_INT, contra=AM_CI, cautions=AM_CA + ["It can prolong the QT interval slightly."], admin=["Swallow the extended-release capsule whole."], monitor=AM_MON, refs=["r14_tolterodine", "p9_eauneuro"], check=[NOT])
add("trospium", "Trospium", "Antimuscarinic (bladder, does not enter the brain easily)", [("Bioavailability", "Under 10%; less with food"), ("Half-life", "About 20 h"), ("Excretion", "Mostly unchanged in urine")], T,
    summary="Trospium carries a charge, so little of it enters the brain. It is a good choice when memory matters, and it has few interactions because the liver enzymes do not handle it. It must be taken on an empty stomach.",
    adult=[D("Overactive bladder; neurogenic overactivity (off-label in some countries)", ("Oral, on an empty stomach", ["20 mg twice a day", "75 years and older: 20 mg once a day if not tolerated"]))], paeds_note="The dose in children is not established.",
    renal=["CrCl under 30 mL/min: 20 mg once a day at bedtime."], hepatic=["Use it with care in moderate or severe disease."], pregnancy=["Use it only when clearly needed."], lactation=["It is not known whether it passes into human milk."],
    moa="It blocks muscarinic receptors on the bladder muscle.", adverse=AM_SE, interactions=["Metformin may lower its level.", "Other medicines that leave by the kidney tubules may compete with it."] + AM_INT, contra=AM_CI, cautions=AM_CA, admin=["Give it with water at least 1 hour before a meal."], monitor=AM_MON, refs=["r14_trospium", "p9_eauneuro"])
add("darifenacin", "Darifenacin", "Antimuscarinic (bladder, M3-selective)", [("Half-life", "About 13 to 19 h"), ("Protein binding", "98%"), ("Metabolism", "Liver, by CYP2D6 and CYP3A4")], T,
    summary="Darifenacin acts mainly on the M3 receptor of the bladder and spares memory in short studies. Constipation is its weak point, which matters in a neurogenic bowel.",
    adult=[D("Overactive bladder; neurogenic overactivity (off-label)", ("Oral, extended-release", ["7.5 mg once a day", "After 2 weeks, 15 mg once a day if needed"]))], paeds_note="It is not established in children.",
    renal=["No change is needed."], hepatic=["Moderate disease: no more than 7.5 mg a day.", "Severe disease: not advised."], pregnancy=["Use it only when clearly needed."], lactation=["It is not known whether it passes into milk."],
    moa="It blocks the M3 receptor, which makes the bladder muscle contract.", adverse=AM_SE, interactions=["Ketoconazole, clarithromycin and other strong CYP3A4 blockers: no more than 7.5 mg a day.", "It raises flecainide and tricyclic antidepressants."] + AM_INT, contra=AM_CI, cautions=AM_CA + ["Treat constipation before starting it."], admin=["Swallow it whole."], monitor=AM_MON, refs=["r14_darifenacin", "p9_eauneuro"], check=[NOT])
add("bethanechol", "Bethanechol", "Muscarinic agonist", [("Onset", "30 to 90 min by mouth"), ("Duration", "About 1 h, longer with large doses")], ["urinary-retention"],
    summary="Bethanechol makes the bladder muscle contract. It is licensed for retention after surgery and for a floppy neurogenic bladder, but it rarely helps patients empty, and guidelines do not support it. Catheterisation is better. It is listed here because it is still prescribed.",
    adult=[D("Retention without obstruction", ("Oral, on an empty stomach", ["10 to 50 mg three or four times a day"]))], paeds_note="It is not established in children.",
    renal=["No change is described."], hepatic=["No change is described."], pregnancy=["Use it only when clearly needed."], lactation=["It is not known whether it passes into milk."],
    moa="It stimulates muscarinic receptors on the bladder and bowel. Cholinesterase does not break it down.",
    adverse={"common": ["Cramps, sweating, flushing, drooling and urgency are common."], "serious": ["Wheeze can occur.", "Low blood pressure and a slow or fast pulse can occur."]},
    interactions=["Antimuscarinics block it.", "Donepezil, neostigmine and pyridostigmine add to it."], contra=["Do not give it if the bladder outlet or bowel is blocked.", "Do not give it in asthma, peptic ulcer, a slow pulse, low blood pressure, coronary disease, epilepsy or Parkinson's disease."],
    cautions=["If the sphincter tightens at the same time, it can push urine back to the kidneys."], admin=["Give it 1 hour before or 2 hours after food, to avoid vomiting.", "Never inject it into a muscle or vein. Keep atropine ready."], monitor=["Residual urine, pulse and breathing."], refs=["r14_bethanechol", "p9_eauneuro"], check=[NOT])
add("alfuzosin", "Alfuzosin", "Alpha-1 blocker (prostate and bladder neck)", [("Half-life", "About 10 h"), ("Metabolism", "Liver, by CYP3A4")], ["urinary-retention"],
    summary="Alfuzosin relaxes the bladder neck and prostate. In men it makes it more likely that a catheter can come out after acute retention. It lowers blood pressure, which matters after cord injury and in multiple system atrophy.",
    adult=[D("Enlarged prostate; acute retention in men, around catheter removal (off-label in some countries)", ("Oral, extended-release", ["10 mg once a day, after the same meal each day"]))], paeds_note="It is not for children.",
    renal=["CrCl under 30 mL/min: use it with care."], hepatic=["Moderate or severe disease: do not give it."], pregnancy=["It is not for women."], lactation=["It is not for women."],
    moa="It blocks alpha-1 receptors in the smooth muscle of the bladder neck and prostate.",
    adverse={"common": ["Dizziness and tiredness are common."], "serious": ["Fainting on standing can occur, most with the first doses.", "The iris can be floppy in cataract surgery.", "A painful lasting erection is rare."]},
    interactions=["Ketoconazole, itraconazole and ritonavir: do not give them together.", "Blood pressure medicines and sildenafil add to low pressure."], contra=["Do not give it with a strong CYP3A4 blocker.", "Do not give it in moderate or severe liver disease."], cautions=["Take care in cord injury and autonomic failure, and with a long QT interval."],
    admin=["Swallow it whole after food."], monitor=["Blood pressure lying and standing.", "Residual urine after the catheter comes out."], refs=["r14_alfuzosin"], check=[NOT])

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]
_am = [(URO, [("Overactive bladder", None)]), (NEURO, [("Neurogenic detrusor overactivity", "off-label")])]
IND = {"mirabegron": [(URO, [("Overactive bladder", None)]), (NEURO, [("Neurogenic detrusor overactivity", "licensed from 3 years in children; off-label in adults")])], "tolterodine": _am, "trospium": _am, "darifenacin": _am,
       "bethanechol": [(URO, [("Retention of urine without obstruction", "little evidence that it helps")])], "alfuzosin": [(URO, [("Enlarged prostate", None), ("Acute retention in men, before the catheter comes out", "off-label in some countries")])]}
ALERTS = {}
TERMS = {i: [META[i]["name"].lower()] for i in META}
FAMILIES = []
