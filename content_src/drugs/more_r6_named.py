# -*- coding: utf-8 -*-
"""Round 6 (v0.34): 20 medicines that the app's own text names most often (interactions, protocols, exam notes) but that had no page.

Same layout as more_r5_gaps.py: PAGES[id] is the full page (detail/d13.py re-exports it) and the short record is derived from it.

Checked on 25 December 2026: the main adult dose of every drug against its US label (DailyMed or Drugs@FDA) or UK SmPC.
Kinetics, interactions, pregnancy and side effects are drafted from the same product information but were not read line by
line; dose points not confirmed on that date are listed in the page's "check" notes. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, RESP, IMM, ONC, OBS, SURG, RENAL, EM, PAED

SOURCES = {
    "r6_digoxin": "Digoxin injection and tablets (Lanoxin and generic products), US prescribing information (DailyMed).",
    "r6_lithium": "Lithium carbonate tablets and capsules, US prescribing information (Drugs@FDA and DailyMed generic labels).",
    "r6_cipro": "Ciprofloxacin injection and tablets (Cipro and generic products), US prescribing information (Drugs@FDA and DailyMed).",
    "r6_levoflox": "Levofloxacin tablets, oral solution and injection (Levaquin and generic products), US prescribing information (DailyMed).",
    "r6_cefotaxime": "Cefotaxime for injection USP (Claforan and generic products), US prescribing information (Drugs@FDA and DailyMed).",
    "r6_clozapine_uk": "Clozapine tablets (Zaponex and Clozapine Viatris), UK summaries of product characteristics (emc).",
    "r6_clozapine_us": "Clozapine tablets, US prescribing information (DailyMed generic labels).",
    "r6_cypro": "Cyproheptadine hydrochloride tablets and oral solution USP, US prescribing information (DailyMed generic labels).",
    "r6_diltiazem": "Diltiazem hydrochloride injection, US prescribing information (Drugs@FDA, 2025, and DailyMed generic labels).",
    "r6_nifedipine": "Nifedipine extended-release tablets USP, US prescribing information (DailyMed generic labels).",
    "r6_fluoxetine": "Fluoxetine capsules, tablets and oral solution, US prescribing information (DailyMed generic labels).",
    "r6_focus": "FOCUS Trial Collaboration. Effects of fluoxetine on functional outcomes after acute stroke (FOCUS): a pragmatic, double-blind, randomised, controlled trial. Lancet. 2019;393(10168):265-274.",
    "r6_leucovorin": "Leucovorin calcium injection (generic products and Vykoura), US prescribing information (DailyMed and Drugs@FDA, 2026).",
    "r6_provayblue": "Provayblue (methylene blue) injection, US prescribing information, American Regent (DailyMed).",
    "r6_methadone": "Methadone hydrochloride tablets, oral solution and concentrate, US prescribing information (DailyMed generic labels).",
    "r6_pethidine_uk": "Pethidine injection 50 mg/mL, UK summaries of product characteristics (emc).",
    "r6_demerol": "Demerol (meperidine hydrochloride) injection, US prescribing information (Drugs@FDA, 2025).",
    "r6_foscavir": "Foscarnet sodium injection (Foscavir and generic products), US prescribing information (Drugs@FDA and DailyMed).",
    "r6_clinda": "Clindamycin injection (Cleocin Phosphate and generic products), US prescribing information (Drugs@FDA, 2026, and DailyMed).",
    "r6_palo": "Palonosetron hydrochloride injection, US prescribing information (DailyMed generic labels).",
    "r6_valtrex": "Valtrex (valaciclovir) tablets, US prescribing information (Drugs@FDA, 2025, and DailyMed generic labels).",
    "r6_aggrenox": "Aggrenox (aspirin 25 mg and extended-release dipyridamole 200 mg) capsules, US prescribing information (Drugs@FDA, 2021, and DailyMed generic labels).",
    "r6_galantamine": "Galantamine tablets, oral solution and extended-release capsules, US prescribing information (DailyMed generic labels).",
}

META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    page.setdefault("paeds", []); page.setdefault("paeds_note", ""); page.setdefault("cautions", []); page.setdefault("boxed", [])
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


# ------------------------------------------------------------------ heart rate and blood pressure
add("digoxin", "Digoxin", "Cardiac glycoside",
    [("Bioavailability", "60 to 80% (tablets)"), ("Onset", "IV 5 to 30 min; full effect in hours"), ("Excretion", "Mostly kidney, unchanged"), ("Half-life", "36 to 48 h; several days in kidney failure")],
    [],
    summary="Digoxin slows the ventricular rate in atrial fibrillation and modestly strengthens the heartbeat. The gap between a helpful level and a toxic one is small, and many drugs used in neurology change it.",
    adult=[D("Atrial fibrillation, rapid control", ("IV loading", ["Total 8 to 12 micrograms/kg (lean weight): half first, then a quarter after 6 to 8 hours, twice", "Give each part slowly; avoid a fast bolus"]), ("Oral loading", ["Total 10 to 15 micrograms/kg in the same three parts"])),
           D("Atrial fibrillation or heart failure, maintenance", ("Oral", ["3.4 to 5.1 micrograms/kg once daily with normal kidneys; usually 62.5 to 250 micrograms/day", "Older people: not above 125 micrograms/day"]), ("IV", ["2.4 to 3.6 micrograms/kg once daily"]))],
    paeds=[D("Heart failure or arrhythmia", ("Oral or IV", ["Over 10 years: per kg as for adults", "Younger children: specialist dosing by age"]))],
    renal=[
            "Reduce the maintenance dose and give it less often, guided by CrCl and levels.",
            "Dialysis does not remove it.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "It is used in pregnancy when needed. Levels fall, so monitor them.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It blocks the sodium-potassium pump in heart muscle, which raises calcium inside the cell. It also increases vagal tone, which slows the AV node.",
    adverse={"common": [
                "Appetite may fall, and nausea may occur.",
                "Dizziness and fatigue may occur.",
            ], "serious": [
                "It can cause any arrhythmia. The typical ones are atrial tachycardia with block and ventricular ectopics.",
                "Heart block can occur.",
                "Toxicity causes confusion and yellow-green or blurred vision.",
                "An acute overdose raises potassium.",
            ]},
    interactions=[
            "Amiodarone, verapamil, quinidine, macrolides and ciclosporin raise its level, so cut the dose, often by half.",
            "Phenytoin and rifampicin can lower its level.",
            "Diuretics, steroids, amphotericin and mannitol lower potassium or magnesium, which brings on toxicity.",
            "Arrhythmias have been reported with IV calcium and suxamethonium, so take care.",
        ],
    contra=[
            "Do not give it in ventricular fibrillation.",
            "Do not give it after hypersensitivity to digoxin.",
        ], cautions=[
            "Take care in atrial fibrillation with an accessory pathway (Wolff-Parkinson-White).",
            "Take care in AV block without a pacemaker.",
            "Take care when potassium or magnesium is low.",
        ],
    admin=[
            "Write doses in micrograms.",
            "The antidote is digoxin-specific antibody fragments.",
        ],
    monitor=[
            "Check the level at least 6 hours after a dose. In heart failure aim for 0.5 to 0.9 ng/mL.",
            "Check potassium, magnesium and creatinine.",
            "Check the pulse and ECG.",
        ],
    refs=["r6_digoxin"], check=["The usual daily range of 62.5 to 250 micrograms and the target level are common practice. Check your local protocol"])

add("diltiazem", "Diltiazem", "Calcium-channel blocker (rate-limiting)",
    [("Onset", "IV about 3 min"), ("Bioavailability", "About 40%"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "About 3 to 5 h")],
    [],
    summary="Diltiazem slows the ventricular rate in atrial fibrillation or flutter and lowers blood pressure. It is useful when a beta blocker is unsuitable, but not in heart failure with a weak left ventricle.",
    adult=[D("Fast atrial fibrillation or flutter, or supraventricular tachycardia", ("IV bolus", ["0.25 mg/kg over 2 minutes (about 20 mg)", "If needed after 15 minutes: 0.35 mg/kg over 2 minutes (about 25 mg)"]), ("IV infusion", ["Start 5 to 10 mg/h after the bolus; raise by 5 mg/h up to 15 mg/h", "Usually for no more than 24 hours"])),
           D("Hypertension or angina", ("Oral, extended release", ["120 to 240 mg once daily, up to 360 mg or more by product"]))],
    paeds_note="Injection not established in children.",
    renal=[
            "There is no set change. Use it with care.",
        ], hepatic=[
            "Use lower doses, because clearance falls in cirrhosis.",
        ],
    pregnancy=[
            "There are few human data, so use it only if needed.",
        ], lactation=[
            "It passes into milk in small amounts and is usually acceptable.",
        ],
    moa="It blocks L-type calcium channels in the AV node and arteries, which slows conduction and relaxes vessels.",
    adverse={"common": [
                "Hypotension is common.",
                "Ankles may swell, and headache may occur.",
                "Constipation and flushing may occur.",
            ], "serious": [
                "Severe bradycardia or heart block can occur.",
                "Heart failure can worsen.",
                "A severe rash is rare.",
            ]},
    interactions=[
            "Do not give it within a few hours of an IV beta blocker.",
            "It raises midazolam, statins, ciclosporin, digoxin and carbamazepine, which can become toxic.",
            "Phenytoin, phenobarbital and rifampicin lower its level.",
        ],
    contra=[
            "Do not give it in sick sinus syndrome, or in second- or third-degree AV block without a pacemaker.",
            "Do not give it in severe hypotension or cardiogenic shock.",
            "Do not give it in atrial fibrillation or flutter with an accessory pathway.",
            "Do not give it in ventricular tachycardia.",
        ], cautions=[
            "Take care when the ejection fraction is reduced.",
            "In raised ICP or stroke avoid a sharp fall in blood pressure.",
        ],
    admin=[
            "Have ECG monitoring and a defibrillator ready.",
            "The injection is 5 mg/mL. Some vials need refrigeration.",
        ],
    monitor=[
            "During IV use monitor the ECG continuously and check blood pressure often.",
            "Check heart rate, and look for signs of heart failure.",
        ],
    refs=["r6_diltiazem"], check=["Labels differ on the first infusion rate: 5 mg/h in newer ready-mixed bags, 10 mg/h in older vials", "Oral doses are from general product ranges and were not re-read for this page"])

add("nifedipine", "Nifedipine", "Calcium-channel blocker (dihydropyridine)",
    [("Bioavailability", "About 45 to 85% by product"), ("Protein binding", "92 to 98%"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "About 2 h (extended release about 7 h)")],
    ["sci-acute"],
    summary="Long-acting nifedipine tablets treat hypertension and angina. Short-acting capsules drop blood pressure too fast for routine use. Their remaining role in neurology is autonomic dysreflexia after spinal cord injury.",
    adult=[D("Hypertension or angina", ("Oral, extended release", ["30 to 60 mg once daily; increase over 7 to 14 days", "Usual maximum 90 mg/day for hypertension"])),
           D("Autonomic dysreflexia (off-label)", ("Oral, immediate release", ["10 mg, bitten and swallowed, when removing the trigger is not enough; may repeat after 20 to 30 minutes"])),
           D("Raynaud's phenomenon (off-label)", ("Oral, extended release", ["30 to 60 mg once daily"]))],
    paeds_note="It is not established in children by the label. Only specialists should use it.",
    renal=[
            "There is no set change.",
        ], hepatic=[
            "Start low, because levels rise in cirrhosis.",
        ],
    pregnancy=[
            "The extended-release form is a usual choice for hypertension in pregnancy.",
            "It is also used to delay preterm labour.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It blocks L-type calcium channels in artery walls, which widens arteries with little effect on conduction in the heart.",
    adverse={"common": [
                "Headache and flushing are common.",
                "Ankles may swell.",
                "Dizziness may occur.",
            ], "serious": [
                "Short-acting capsules can cause severe hypotension, stroke or myocardial infarction.",
                "Angina can worsen.",
                "Gums can overgrow with long use.",
            ]},
    interactions=[
            "Phenytoin, carbamazepine, phenobarbital and rifampicin greatly reduce its effect, so avoid them together.",
            "Azoles, macrolides and grapefruit raise its level.",
            "IV magnesium deepens hypotension.",
            "Sildenafil within 24 hours can cause severe hypotension, so ask before treating dysreflexia.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it in cardiogenic shock.",
            "Do not use short-acting capsules for hypertensive emergencies or stroke.",
        ], cautions=[
            "Take care in severe aortic stenosis.",
            "The extended-release tablet can lodge where the bowel is narrowed.",
        ],
    admin=[
            "Swallow extended-release tablets whole. Never crush them for a feeding tube.",
        ], monitor=[
            "Check blood pressure and pulse.",
            "During dysreflexia check them every 2 to 5 minutes.",
        ],
    refs=["r6_nifedipine", "p3_krassioukov2021"], check=["The dysreflexia dose follows spinal injury practice, not the label"])

# ------------------------------------------------------------------ mood and psychosis
add("lithium", "Lithium carbonate", "Mood stabiliser",
    [("Bioavailability", "Near complete"), ("Protein binding", "None"), ("Excretion", "Kidney, unchanged; follows sodium"), ("Half-life", "18 to 36 h")],
    ["headache-prevention"],
    summary="Lithium is a mood stabiliser for bipolar disorder that also prevents cluster headache. Its toxicity is mainly neurological and occurs close to treatment levels, so blood tests guide every dose.",
    adult=[D("Bipolar disorder, acute mania", ("Oral, immediate release", ["Start 300 mg three times daily", "Aim for a 12-hour level of 0.8 to 1.2 mmol/L (US label)"])),
           D("Bipolar disorder, maintenance", ("Oral", ["Adjust to 0.8 to 1.0 mmol/L (US label); lower targets are common elsewhere"])),
           D("Cluster headache prevention (off-label)", ("Oral", ["Adjust by blood level under a specialist, when verapamil is unsuitable or fails"]))],
    paeds=[D("Bipolar I disorder, from age 7 (US label)", ("Oral", ["20 to 30 kg: start 300 mg twice daily", "Over 30 kg: start 300 mg three times daily"]))],
    renal=[
            "CrCl 30 to 89 mL/min: start lower and raise slowly",
            "CrCl under 30 mL/min: avoid",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "First-trimester use slightly raises heart malformations, so plan with a specialist.",
            "Levels fall in pregnancy and rise after delivery.",
        ], lactation=[
            "It is usually avoided. If it is used, the infant needs monitoring.",
        ],
    moa="It acts on second-messenger systems, including inositol phosphate and GSK-3 signalling. How this steadies mood is not fully known.",
    adverse={"common": [
                "A fine tremor is common.",
                "Thirst and passing more urine are common.",
                "Nausea and weight gain may occur.",
            ], "serious": [
                "Toxicity causes coarse tremor, ataxia, slurred speech, confusion and seizures.",
                "Severe toxicity can damage the cerebellum for good.",
                "Nephrogenic diabetes insipidus can occur, with high sodium.",
                "Kidney impairment, hypothyroidism and hypercalcaemia can occur.",
                "Bradycardia can occur.",
            ]},
    interactions=[
            "NSAIDs, ACE inhibitors, ARBs and thiazides raise its level.",
            "Mannitol, acetazolamide and high sodium intake lower its level.",
            "Antipsychotics, carbamazepine and phenytoin can make it toxic to the nervous system even at normal levels.",
            "Serotonergic drugs can cause serotonin syndrome with it.",
            "Neuromuscular blockers paralyse for longer.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it in severe kidney impairment, dehydration or sodium depletion.",
            "Do not give it in Brugada syndrome.",
        ], cautions=[
            "In vomiting, diarrhoea, fever or fasting for surgery the level can climb quickly.",
        ],
    boxed=[
            "Toxicity is closely tied to the blood level and can occur near treatment levels. Levels must be readily available.",
        ],
    admin=[
            "Keep salt and fluid intake steady.",
            "Many units stop it 24 to 72 hours before major surgery. Check with psychiatry.",
        ],
    monitor=[
            "Check a 12-hour level after 3 days (US label), and then regularly until stable. A level of 1.5 mmol/L or more is toxic.",
            "Check creatinine, sodium, calcium and thyroid function every 6 months.",
            "Look for tremor, and check gait and speech.",
        ],
    refs=["r6_lithium", "p4_ean_cluster"])

add("clozapine", "Clozapine", "Atypical antipsychotic (reserve)",
    [("Bioavailability", "About 50 to 60%"), ("Protein binding", "About 97%"), ("Metabolism", "Liver, mainly CYP1A2"), ("Half-life", "About 12 h")],
    ["pd-treatment"],
    summary="The antipsychotic with the best evidence for psychosis in Parkinson's disease because it hardly worsens movement. It is also the drug for treatment-resistant schizophrenia. Regular white-cell checks are essential.",
    adult=[D("Psychosis in Parkinson's disease, after other treatment has failed (UK label)", ("Oral", ["Start no higher than 12.5 mg at night", "Increase by 12.5 mg, at most twice a week, up to 50 mg", "Usual dose 25 to 37.5 mg; up to 100 mg/day only in exceptional cases"])),
           D("Treatment-resistant schizophrenia", ("Oral", ["12.5 mg once or twice on day 1", "Increase by 25 to 50 mg/day to 300 to 450 mg/day by 2 weeks", "Maximum 900 mg/day, in divided doses"]))],
    paeds_note="It is not established in children. UK label from age 16 for schizophrenia.",
    renal=[
            "Give lower doses. The UK label says to avoid it in severe disease.",
        ], hepatic=[
            "Give lower doses and check liver tests. Avoid it in active liver disease or liver failure.",
        ],
    pregnancy=[
            "Use it only if it is clearly needed. The newborn may have withdrawal or movement signs.",
        ], lactation=["Do not breastfeed"],
    moa="It blocks many receptors. It blocks D2 weakly and serotonin 5-HT2A strongly. It leaves D2 quickly, which explains why parkinsonism is rare.",
    adverse={"common": [
                "Sleepiness and drooling are common.",
                "Dizziness and a fast pulse are common.",
                "Constipation and weight gain are common.",
            ], "serious": [
                "Severe neutropenia and infection can occur.",
                "Seizures can occur and depend on the dose.",
                "Myocarditis and cardiomyopathy can occur, mostly in the first weeks.",
                "Severe constipation can obstruct the bowel.",
                "Blood pressure can fall and cause collapse.",
                "Diabetes can occur.",
            ]},
    interactions=[
            "Avoid carbamazepine, because it suppresses the marrow and lowers the clozapine level.",
            "Ciprofloxacin and fluvoxamine raise its level greatly.",
            "Stopping smoking raises its level by up to half.",
            "Collapse or respiratory arrest has been reported with benzodiazepines.",
            "Avoid other drugs that suppress the marrow.",
        ],
    contra=[
            "Do not give it with a low white-cell count or after neutropenia from clozapine.",
            "Do not give it in uncontrolled epilepsy (UK label).",
            "Do not give it in paralytic ileus.",
            "Do not give it in severe heart, kidney or liver disease (UK label).",
        ], cautions=[
            "Take care in dementia.",
            "Take care in prostate enlargement or narrow-angle glaucoma.",
            "In infection or fever check the neutrophil count the same day.",
        ],
    boxed=[
            "It can cause severe neutropenia, which can be fatal.",
            "It can cause orthostatic hypotension, bradycardia and syncope.",
            "It can cause seizures.",
            "It can cause myocarditis and cardiomyopathy.",
            "Deaths are more frequent in older people with dementia-related psychosis.",
        ],
    admin=[
            "Where a national or company blood-monitoring scheme exists, register the patient.",
            "If more than 2 days are missed, restart at 12.5 mg.",
        ],
    monitor=[
            "Check neutrophils before starting, every week at first, and then as the scheme sets.",
            "In the first month check troponin, CRP and the ECG.",
            "Check bowel habit, glucose, lipids and weight.",
            "Check blood pressure lying and standing.",
        ],
    refs=["r6_clozapine_uk", "r6_clozapine_us"])

add("fluoxetine", "Fluoxetine", "Selective serotonin reuptake inhibitor (SSRI)",
    [("Bioavailability", "About 70 to 90%"), ("Protein binding", "About 95%"), ("Metabolism", "Liver, CYP2D6, to active norfluoxetine"), ("Half-life", "4 to 6 days; norfluoxetine 4 to 16 days")],
    ["nms-serotonin"],
    summary="Fluoxetine is a long-acting antidepressant that also treats obsessive-compulsive disorder, bulimia and panic. Large trials found that routine use after stroke does not reduce disability.",
    adult=[D("Depression", ("Oral", ["20 mg each morning; review after several weeks", "Maximum 80 mg/day"])), D("Obsessive-compulsive disorder", ("Oral", ["Start 20 mg/day; usual 20 to 60 mg/day; maximum 80 mg/day"])),
           D("Bulimia nervosa", ("Oral", ["60 mg each morning, built up over days if needed"])), D("Panic disorder", ("Oral", ["Start 10 mg/day, then 20 mg/day after a week; up to 60 mg/day"]))],
    paeds=[D("Depression, from age 8 (US label)", ("Oral", ["10 to 20 mg/day"])), D("Obsessive-compulsive disorder, from age 7 (US label)", ("Oral", ["Start 10 mg/day; usual 10 to 60 mg/day"]))],
    renal=[
            "No routine change is needed.",
        ], hepatic=[
            "Give lower or less frequent doses.",
        ],
    pregnancy=[
            "Weigh the risk against the benefit. Late use is linked to adaptation problems and rare pulmonary hypertension in the newborn.",
        ], lactation=[
            "More of it passes into milk than of any other SSRI, so another is usually preferred.",
        ],
    moa="It blocks the serotonin transporter, which raises serotonin at the synapse.",
    adverse={"common": [
                "Nausea and diarrhoea are common.",
                "Poor sleep and anxiety may occur.",
                "Headache and sexual dysfunction may occur.",
            ], "serious": [
                "Young people can have suicidal thoughts.",
                "Serotonin syndrome can occur.",
                "Sodium can fall, mostly in older people.",
                "Bleeding can occur, including gastrointestinal.",
                "Seizures, mania and QT prolongation can occur.",
                "Fractures can occur, and were more frequent in the stroke trials.",
            ]},
    interactions=[
            "MAO inhibitors, linezolid and methylene blue cause serotonin syndrome. After stopping fluoxetine wait 5 weeks before an MAO inhibitor.",
            "It raises phenytoin, carbamazepine and tricyclic levels.",
            "Triptans, tramadol, pethidine, fentanyl and lithium can cause serotonin syndrome with it.",
            "Antiplatelets, NSAIDs and anticoagulants add to bleeding.",
            "Pimozide and thioridazine are contraindicated.",
        ],
    contra=[
            "Do not give it with an MAO inhibitor or within 14 days of stopping one.",
            "Do not give it with pimozide or thioridazine.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care in epilepsy.",
            "Take care after recent intracranial bleeding.",
            "Take care in bipolar disorder.",
        ],
    boxed=[
            "Suicidal thoughts and behaviour rise in children, adolescents and young adults, so monitor them closely.",
        ],
    admin=[
            "Give it in the morning.",
            "Its effects last for weeks after stopping. Remember this before surgery or a new serotonergic drug.",
        ],
    monitor=[
            "Ask about mood and suicidal thoughts, especially in the first weeks.",
            "In older people check sodium.",
            "Follow seizure control.",
        ],
    refs=["r6_fluoxetine", "r6_focus"])

# ------------------------------------------------------------------ infection
add("ciprofloxacin", "Ciprofloxacin", "Fluoroquinolone antibiotic",
    [("Bioavailability", "About 70 to 80%"), ("CSF penetration", "Moderate, better with inflamed meninges"), ("Excretion", "Kidney and gut"), ("Half-life", "About 4 h")],
    [],
    summary="Ciprofloxacin is an antibiotic with broad Gram-negative cover, including Pseudomonas. It can cause seizures and confusion and can worsen myasthenia gravis, so it is a second choice in many neurological patients.",
    adult=[D("Serious infection, including hospital pneumonia", ("IV over 60 minutes", ["400 mg every 8 to 12 hours; every 8 hours for hospital pneumonia"]), ("Oral", ["500 to 750 mg every 12 hours; 750 mg by mouth is about equal to 400 mg IV every 8 hours"])),
           D("Urinary infection", ("Oral", ["250 to 500 mg every 12 hours"])), D("Gram-negative meningitis, when beta-lactams cannot be used (off-label)", ("IV", ["400 mg every 8 to 12 hours, with microbiology advice"])),
           D("Meningococcal contact prophylaxis", ("Oral", ["500 mg once, where strains are susceptible"]))],
    paeds=[D("Complicated urinary infection, age 1 to 17 (US label)", ("IV", ["6 to 10 mg/kg every 8 hours; maximum 400 mg per dose"]))],
    renal=["CrCl 5 to 29 mL/min: 250 to 500 mg orally every 18 hours, or 200 to 400 mg IV every 18 to 24 hours"], hepatic=[
            "No change is needed in stable cirrhosis.",
        ],
    pregnancy=[
            "Avoid it when there is an alternative.",
        ], lactation=[
            "Short courses are acceptable. Watch the infant for diarrhoea.",
        ],
    moa="It blocks bacterial DNA gyrase and topoisomerase IV, which stops DNA copying.",
    adverse={"common": [
                "Nausea and diarrhoea are common.",
                "Headache and dizziness may occur.",
            ], "serious": [
                "Seizures, confusion and psychosis can occur.",
                "A tendon can rupture.",
                "Peripheral neuropathy can occur and may be permanent.",
                "It can bring on a myasthenic crisis.",
                "The QT interval can lengthen, and blood glucose can fall.",
                "An aortic aneurysm can rupture, and C. difficile colitis can follow.",
            ]},
    interactions=[
            "It is contraindicated with tizanidine, because it causes severe hypotension.",
            "It raises theophylline and clozapine, and strengthens warfarin.",
            "The phenytoin level can rise or fall, so check it.",
            "NSAIDs add to the risk of seizures.",
            "Calcium, iron, magnesium, zinc and tube feeds block its absorption, so give it 2 hours before or 6 hours after them.",
        ],
    contra=[
            "Do not give it with tizanidine.",
            "Do not give it after hypersensitivity to a quinolone.",
        ], cautions=[
            "Avoid it in myasthenia gravis.",
            "Take care in epilepsy or a low seizure threshold.",
            "Take care in a known aortic aneurysm.",
            "Steroid use or age over 60 makes tendon rupture more likely.",
        ],
    boxed=[
            "It can cause tendinitis and tendon rupture.",
            "It can cause peripheral neuropathy.",
            "It can affect the central nervous system.",
            "It can worsen myasthenia gravis, so avoid it if there is a history of this.",
        ],
    admin=[
            "Infuse it over 60 minutes into a large vein.",
            "Stop tube feeds around enteral doses.",
        ], monitor=[
            "Follow mental state, and watch for seizures.",
            "Stop it if a tendon hurts or the limbs tingle.",
            "Check the ECG with other drugs that prolong the QT interval.",
            "Check kidney function and glucose.",
        ],
    refs=["r6_cipro", "ab_idsa2017"], check=["The CNS and prophylaxis doses are from guideline practice and were not re-read for this page"])

add("levofloxacin", "Levofloxacin", "Fluoroquinolone antibiotic",
    [("Bioavailability", "About 99%"), ("CSF penetration", "Good for a quinolone"), ("Excretion", "Kidney, mostly unchanged"), ("Half-life", "6 to 8 h")],
    [],
    summary="Levofloxacin is a once-daily fluoroquinolone that reaches good levels in lung and CSF. It is important in drug-resistant tuberculosis, including tuberculous meningitis. Like the other quinolones it can cause seizures and worsen myasthenia.",
    adult=[D("Pneumonia and other serious infection", ("Oral or IV", ["750 mg every 24 hours; 500 mg every 24 hours for some infections", "IV: 500 mg over 60 minutes, 750 mg over 90 minutes"])),
           D("Drug-resistant or drug-intolerant tuberculosis (off-label in the US)", ("Oral", ["Weight-banded, often 750 to 1000 mg once daily: follow the national TB programme"]))],
    paeds=[D("Inhalational anthrax or plague, from 6 months (US label)", ("Oral or IV", ["Under 50 kg: 8 mg/kg every 12 hours, maximum 250 mg per dose", "Over 50 kg: 500 mg every 24 hours"]))],
    renal=["For the 750 mg regimen: CrCl 20 to 49 mL/min, 750 mg every 48 hours", "CrCl 10 to 19 mL/min or dialysis: 750 mg once, then 500 mg every 48 hours"], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Avoid it when there is an alternative.",
        ], lactation=[
            "Short courses are acceptable with monitoring.",
        ],
    moa="It blocks bacterial DNA gyrase and topoisomerase IV, which stops DNA copying.",
    adverse={"common": [
                "Nausea and diarrhoea are common.",
                "Headache and poor sleep may occur.",
            ], "serious": [
                "Seizures and delirium can occur.",
                "A tendon can rupture.",
                "Peripheral neuropathy can occur.",
                "It can bring on a myasthenic crisis.",
                "The QT interval can lengthen.",
                "Blood glucose can rise or fall.",
                "An aortic aneurysm can rupture, and C. difficile colitis can follow.",
            ]},
    interactions=[
            "NSAIDs add to the risk of seizures.",
            "With warfarin the INR may rise.",
            "With antidiabetic drugs glucose can swing up or down.",
            "Other drugs that prolong the QT interval add to the risk.",
            "Separate oral doses from antacids, iron and zinc by at least 2 hours.",
        ],
    contra=[
            "Do not give it after hypersensitivity to a quinolone.",
        ], cautions=[
            "Avoid it in myasthenia gravis.",
            "Take care in epilepsy.",
            "Take care in a known aortic aneurysm.",
            "A course given for presumed pneumonia can hide tuberculosis.",
        ],
    boxed=[
            "It can cause tendinitis and tendon rupture.",
            "It can cause peripheral neuropathy.",
            "It can affect the central nervous system.",
            "It can worsen myasthenia gravis, so avoid it if there is a history of this.",
        ],
    admin=[
            "Oral and IV doses are the same.",
            "Its name is easily confused with levetiracetam, so check the indication.",
        ], monitor=[
            "Follow mental state, and watch for seizures.",
            "Stop it if a tendon hurts or the limbs tingle.",
            "Check the ECG, glucose and kidney function.",
        ],
    refs=["r6_levoflox", "ismp_lasa"], check=["Tuberculosis doses follow national programme weight bands and were not re-read for this page"])

add("cefotaxime", "Cefotaxime", "Third-generation cephalosporin",
    [("Protein binding", "About 30 to 50%"), ("CSF penetration", "Good with inflamed meninges"), ("Excretion", "Kidney, with an active metabolite"), ("Half-life", "About 1 h")],
    ["meningitis"],
    summary="Cefotaxime is an alternative to ceftriaxone for bacterial meningitis. It is preferred in newborns, because it does not displace bilirubin and can be given alongside calcium.",
    adult=[D("Bacterial meningitis and other life-threatening infection", ("IV", ["2 g every 4 to 6 hours", "Maximum 12 g/day"])), D("Moderate to severe infection", ("IV or IM", ["1 to 2 g every 8 hours"])), D("Septicaemia", ("IV", ["2 g every 6 to 8 hours"]))],
    paeds=[D("Severe infection including meningitis, 1 month to 12 years, under 50 kg", ("IV", ["50 to 180 mg/kg/day in 4 to 6 doses (US label); use the top of the range for meningitis", "Guidelines go to 225 to 300 mg/kg/day for meningitis; maximum 12 g/day"])),
           D("Newborns", ("IV", ["Up to 1 week: 50 mg/kg every 12 hours", "1 to 4 weeks: 50 mg/kg every 8 hours"]))],
    renal=["CrCl under 20 mL/min: halve the dose"], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "It is considered safe.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It binds penicillin-binding proteins and stops bacteria building their cell wall. It resists many beta-lactamases, but not ESBLs.",
    adverse={"common": [
                "Diarrhoea may occur.",
                "A rash may appear.",
                "The vein may be irritated.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "Encephalopathy and seizures can occur, mostly in kidney failure.",
                "Long courses can cause neutropenia.",
                "C. difficile colitis can follow.",
                "A rapid bolus through a central line can cause arrhythmia.",
            ]},
    interactions=[
            "Probenecid raises its level.",
            "Aminoglycosides add to kidney injury. Do not mix them in one syringe.",
        ],
    contra=[
            "Do not give it after hypersensitivity to a cephalosporin.",
            "After a severe immediate reaction to a penicillin, seek advice first.",
        ], cautions=[
            "It does not cover Listeria, so add ampicillin when the patient is at risk.",
            "It does not reliably cover Pseudomonas.",
        ],
    admin=[
            "Give an IV bolus over 3 to 5 minutes, never faster, or a short infusion.",
        ], monitor=[
            "Follow the clinical response, and repeat the CSF examination if the patient is not improving.",
            "Check the blood count if treatment lasts longer than 10 days.",
            "Check creatinine.",
        ],
    refs=["r6_cefotaxime", "tunkel"], check=["Newborn and upper meningitis doses are from the label and guideline tables and were not re-read for this page"])

add("clindamycin", "Clindamycin", "Lincosamide antibiotic",
    [("Bioavailability", "About 90%"), ("CSF penetration", "Not significant, even with inflamed meninges"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "About 2 to 3 h")],
    ["prophylaxis"],
    summary="Clindamycin covers Gram-positive cocci and anaerobes, and is an option for surgical prophylaxis in serious beta-lactam allergy. It does not treat meningitis, although it does work against brain toxoplasmosis.",
    adult=[D("Serious infection", ("IV", ["600 to 1200 mg/day in 2 to 4 doses"])), D("More severe infection", ("IV", ["1200 to 2700 mg/day in 2 to 4 doses"])),
           D("Surgical prophylaxis with beta-lactam allergy", ("IV", ["900 mg within 60 minutes before the incision; repeat after 6 hours in long operations"])),
           D("Cerebral toxoplasmosis, when sulfonamides cannot be used", ("Oral or IV", ["600 mg every 6 hours with pyrimethamine and leucovorin"]))],
    paeds=[D("Serious infection, 1 month to 16 years", ("IV", ["20 to 40 mg/kg/day in 3 or 4 doses"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "In severe impairment lengthen the interval and check liver tests.",
        ],
    pregnancy=[
            "It is considered safe when needed.",
        ], lactation=[
            "It is acceptable. Watch the infant for diarrhoea.",
        ],
    moa="It binds the 50S ribosome and stops bacteria making proteins, including toxins.",
    adverse={"common": [
                "Diarrhoea and nausea are common.",
                "A rash may appear.",
                "A fast infusion causes a metallic taste.",
            ], "serious": [
                "C. difficile colitis can follow.",
                "Severe skin reactions can occur.",
                "Infusing it too fast can cause hypotension or cardiac arrest.",
            ]},
    interactions=[
            "It prolongs the paralysis from neuromuscular blockers.",
            "Erythromycin blocks its effect.",
            "Rifampicin lowers its level.",
        ],
    contra=[
            "Do not give it after hypersensitivity to clindamycin or lincomycin.",
        ], cautions=[
            "Take care after previous colitis.",
            "It may add to weakness in myasthenia gravis.",
        ],
    boxed=[
            "C. difficile colitis can be fatal. Keep clindamycin for serious infection when safer antibiotics are unsuitable.",
        ],
    admin=[
            "Dilute it and infuse it at no more than 30 mg/min, over at least 10 minutes.",
            "Never give it undiluted as a bolus.",
            "Give no more than 600 mg in one IM site.",
        ], monitor=[
            "Ask how often the bowels open, during treatment and for weeks after.",
            "Check liver and kidney tests in long courses.",
            "Check local resistance (D-test).",
        ],
    refs=["r6_clinda", "bratzler", "r3n_nih_toxo"])

add("foscarnet", "Foscarnet", "Antiviral (pyrophosphate analogue)",
    [("CSF penetration", "Variable; roughly a quarter to two thirds of blood level"), ("Excretion", "Kidney, unchanged"), ("Half-life", "About 3 to 6 h; far longer in kidney impairment")],
    [],
    summary="Foscarnet is a reserve IV antiviral for herpes simplex resistant to aciclovir and for cytomegalovirus, including CNS disease. Its use is limited by kidney damage, and by seizures from low calcium and magnesium.",
    adult=[D("Cytomegalovirus retinitis, induction", ("IV infusion", ["90 mg/kg over 1.5 to 2 hours every 12 hours, or 60 mg/kg over at least 1 hour every 8 hours, for 2 to 3 weeks"])), D("Cytomegalovirus, maintenance", ("IV infusion", ["90 to 120 mg/kg over 2 hours once daily"])),
           D("Aciclovir-resistant herpes simplex", ("IV infusion", ["40 mg/kg over at least 1 hour every 8 or 12 hours for 2 to 3 weeks"])),
           D("Cytomegalovirus encephalitis (off-label)", ("IV infusion", ["Induction doses, often with ganciclovir; specialist advice"]))],
    paeds_note="It is not established in children. It builds up in teeth and bone. Only specialists should use it.",
    renal=[
            "Recalculate every dose from the CrCl per kg, using the label table.",
            "It is not recommended when CrCl is under 0.4 mL/min/kg.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "There are too few data, so use it only if it is clearly needed.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It directly blocks the pyrophosphate site of viral DNA polymerase. It does not need viral thymidine kinase, so it works when aciclovir fails.",
    adverse={"common": [
                "Nausea and fever are common.",
                "Anaemia may develop.",
                "Drug in the urine can cause genital ulcers.",
            ], "serious": [
                "The kidney can be injured, often in week 2.",
                "Seizures can occur.",
                "Calcium, magnesium and potassium fall. Phosphate can be high or low.",
                "The QT interval can lengthen.",
            ]},
    interactions=[
            "IV pentamidine can cause severe hypocalcaemia with it.",
            "Aminoglycosides, amphotericin and other nephrotoxic drugs add to kidney injury.",
            "Drugs that prolong the QT interval add to the risk.",
        ],
    contra=[
            "Do not give it after hypersensitivity to foscarnet.",
        ], cautions=[
            "Take care in epilepsy.",
            "Correct any electrolyte disturbance first.",
        ],
    boxed=[
            "Kidney impairment is the major toxicity. Check creatinine often, adjust each dose and hydrate the patient.",
            "Changes in minerals and electrolytes can cause seizures.",
        ],
    admin=[
            "Give 750 to 1000 mL of fluid before the first dose, then 500 to 1000 mL with each dose.",
            "Never give it faster than 1 mg/kg/min, and use a pump.",
            "Give 24 mg/mL through a central line. Dilute it to 12 mg/mL for a peripheral vein.",
        ],
    monitor=[
            "Check creatinine 2 to 3 times a week in induction, then at least every 1 to 2 weeks.",
            "At the same times check calcium (ionised if possible), magnesium, potassium and phosphate.",
            "If the skin tingles around the mouth, slow or stop it and check calcium.",
        ],
    refs=["r6_foscavir", "d06_nih_cmv"])

add("valaciclovir", "Valaciclovir", "Antiviral (oral prodrug of aciclovir)",
    [("Bioavailability", "About 55% as aciclovir"), ("CSF penetration", "Too low by mouth for encephalitis"), ("Excretion", "Kidney"), ("Half-life", "About 3 h; about 14 h in end-stage kidney disease")],
    [],
    summary="Valaciclovir is an oral prodrug that gives higher aciclovir levels than aciclovir tablets. It treats shingles, including of the face and ear, and herpes. Herpes encephalitis needs IV aciclovir.",
    adult=[D("Shingles, including Ramsay Hunt syndrome", ("Oral", ["1 g three times daily for 7 days, ideally within 72 hours of the rash"])), D("Bell's palsy, optional with a steroid (off-label)", ("Oral", ["1 g three times daily for 7 days in severe palsy; the added benefit is small and uncertain"])),
           D("Genital herpes", ("Oral", ["First episode: 1 g twice daily for 10 days", "Recurrence: 500 mg twice daily for 3 days", "Suppression: 500 mg to 1 g once daily"])), D("Cold sores", ("Oral", ["2 g every 12 hours for 1 day"]))],
    paeds=[D("Chickenpox, age 2 to under 18", ("Oral", ["20 mg/kg three times daily for 5 days; maximum 1 g per dose"])), D("Cold sores, age 12 and over", ("Oral", ["2 g every 12 hours for 1 day"]))],
    renal=["Shingles dose: CrCl 30 to 49 mL/min, 1 g every 12 hours; 10 to 29, 1 g every 24 hours; under 10, 500 mg every 24 hours"], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Data are reassuring. Use it when it is needed.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="The body turns it into aciclovir, which viral thymidine kinase activates. The active form blocks viral DNA polymerase.",
    adverse={"common": [
                "Headache is common.",
                "Nausea and abdominal pain may occur.",
            ], "serious": [
                "Confusion, hallucinations, myoclonus and coma can occur, mostly in kidney impairment or older age.",
                "The kidney can be injured.",
                "At high doses in severe immunosuppression TTP or HUS can occur.",
            ]},
    interactions=[
            "Other nephrotoxic drugs add to kidney injury.",
            "Probenecid and cimetidine raise its level slightly.",
            "In kidney impairment it and mycophenolate raise each other's levels.",
        ],
    contra=[
            "Do not give it after hypersensitivity to valaciclovir or aciclovir.",
        ], cautions=[
            "In older people and in kidney impairment new confusion may come from the drug and not from encephalitis.",
        ],
    admin=[
            "Give it with or without food, and keep the patient well hydrated.",
        ], monitor=[
            "Check kidney function before and during treatment.",
            "In older people follow mental state.",
        ],
    refs=["r6_valtrex", "sa_aaohns_bell"], check=["Kidney dose steps are from the label table and were not re-read for this page"])

# ------------------------------------------------------------------ antidotes and rescue
add("cyproheptadine", "Cyproheptadine", "Antihistamine and serotonin antagonist",
    [("Absorption", "Good by mouth; no injection exists"), ("Metabolism", "Liver"), ("Half-life", "About 8 to 16 h")],
    ["nms-serotonin"],
    summary="Cyproheptadine is an old antihistamine that also blocks serotonin. It is the usual oral antidote for moderate serotonin syndrome, and an option for preventing migraine in children.",
    adult=[D("Serotonin syndrome (off-label)", ("Oral or feeding tube", ["12 mg once, then 2 mg every 2 hours until better", "Then 8 mg every 6 hours", "Up to 32 mg in 24 hours"])), D("Allergy, urticaria", ("Oral", ["4 mg three times daily; usual 12 to 16 mg/day", "Maximum 0.5 mg/kg/day"]))],
    paeds=[D("Allergy", ("Oral", ["2 to 6 years: 2 mg two or three times daily; maximum 12 mg/day", "7 to 14 years: 4 mg two or three times daily; maximum 16 mg/day"])), D("Migraine prevention (off-label)", ("Oral", ["Low dose at night under a specialist"]))],
    renal=[
            "Clearance falls, so use it with care.",
        ], hepatic=[
            "Use lower doses.",
        ],
    pregnancy=[
            "Data are limited, so use it only if needed.",
        ], lactation=[
            "Avoid it. It sedates the infant and may lower the milk supply.",
        ],
    moa="It blocks serotonin 5-HT1A and 5-HT2A receptors and histamine H1 receptors, and has a mild anticholinergic action.",
    adverse={"common": [
                "Sleepiness is common.",
                "The mouth may be dry.",
                "Appetite and weight increase.",
            ], "serious": [
                "Delirium and urinary retention can occur.",
                "Children can become excited instead of sleepy.",
                "An overdose can cause seizures.",
            ]},
    interactions=[
            "The label contraindicates it with MAO inhibitors, which strengthen its anticholinergic effects.",
            "Alcohol and sedatives add to the sleepiness.",
            "It makes SSRIs less effective.",
        ],
    contra=[
            "Do not give it to newborns, premature infants or breastfeeding mothers.",
            "Do not give it in narrow-angle glaucoma.",
            "Do not give it in urinary retention or bowel obstruction.",
            "The label contraindicates it with an MAO inhibitor.",
        ], cautions=[
            "Older people are prone to falls and confusion.",
            "Anticholinergic poisoning looks similar, and cyproheptadine can hide or worsen its fever.",
        ],
    admin=[
            "Crush the tablets for a feeding tube.",
            "It is an add-on. Stop the serotonergic drug first and give benzodiazepines.",
        ], monitor=[
            "Follow temperature, clonus, tone and heart rate.",
            "Watch sedation and urine output.",
        ],
    refs=["r6_cypro", "p3_boyer2005"], check=["The serotonin syndrome dose is from a review article, not the label. No trial supports it"])

add("methylene-blue", "Methylene blue (methylthioninium chloride)", "Antidote (redox dye); also an MAO-A inhibitor",
    [("Onset", "Methaemoglobin falls within 30 to 60 min"), ("Excretion", "Urine, turning it blue-green"), ("Half-life", "About 24 h")],
    ["nms-serotonin"],
    summary="Methylene blue is the antidote for methaemoglobinaemia, for example after benzocaine, prilocaine or nitrates. It also blocks MAO-A, so it can cause serotonin syndrome in people on antidepressants.",
    adult=[D("Methaemoglobinaemia", ("IV over 5 to 30 minutes", ["1 mg/kg", "Repeat 1 mg/kg once after 1 hour if the level stays above 30% or symptoms persist"])),
           D("Refractory vasoplegic shock (off-label)", ("IV", ["1 to 2 mg/kg once has been used; specialist decision"])), D("Ifosfamide encephalopathy (off-label)", ("IV", ["50 mg every 4 to 8 hours has been used; evidence is weak"]))],
    paeds=[D("Methaemoglobinaemia", ("IV over 5 to 30 minutes", ["1 mg/kg, as for adults"]))],
    renal=["Moderate or severe impairment (eGFR 15 to 59): a single 1 mg/kg dose only"], hepatic=[
            "The liver clears it, so monitor for longer.",
        ],
    pregnancy=[
            "It can harm the fetus, so use it only for life-threatening need.",
        ], lactation=[
            "Stop breastfeeding during treatment and for 8 days after (US label).",
        ],
    moa="NADPH changes it to leucomethylene blue, which turns methaemoglobin back to haemoglobin. This needs G6PD, so in G6PD deficiency it fails and causes haemolysis.",
    adverse={"common": [
                "Urine and skin turn blue-green.",
                "Limb pain and sweating may occur.",
                "Dizziness, headache and nausea may occur.",
            ], "serious": [
                "Serotonin syndrome can occur.",
                "Haemolysis can occur.",
                "Anaphylaxis can occur.",
                "Too high a dose itself causes methaemoglobinaemia.",
            ]},
    interactions=[
            "SSRIs, SNRIs, MAO inhibitors, tricyclics and serotonergic opioids can cause serotonin syndrome with it, sometimes fatal.",
            "With fluoxetine the risk lasts for weeks after stopping.",
        ],
    contra=[
            "Do not give it in G6PD deficiency.",
            "Do not give it after severe hypersensitivity to it.",
        ], cautions=[
            "In G6PD deficiency exchange transfusion or hyperbaric oxygen are alternatives.",
        ],
    boxed=[
            "Serious or fatal serotonin syndrome can occur with serotonergic drugs and opioids, so avoid the combination.",
        ],
    admin=[
            "Dilute it in glucose 5%, not in saline, where it can precipitate.",
            "Never inject it under the skin or into the spine, because it damages tissue and the cord.",
        ], monitor=[
            "Measure methaemoglobin by co-oximetry, because pulse oximetry reads falsely low.",
            "Monitor ECG and blood pressure.",
            "Watch for clonus, agitation and fever for at least 4 hours.",
            "Check haemoglobin.",
        ],
    refs=["r6_provayblue"], check=["Vasoplegia and ifosfamide doses come from small studies and case series"])

add("leucovorin", "Leucovorin (folinic acid)", "Reduced folate; methotrexate rescue",
    [("Bioavailability", "Complete at 25 mg, falling at higher oral doses"), ("CNS penetration", "Small, as methylfolate"), ("Half-life", "About 4 to 6 h (total reduced folates)")],
    ["neuro-oncology"],
    summary="Leucovorin is an active folate that rescues normal cells after high-dose methotrexate, as used for primary CNS lymphoma. It also protects the marrow during pyrimethamine treatment. It must never be given intrathecally.",
    adult=[D("Rescue after high-dose methotrexate", ("IV, IM or oral", ["15 mg (about 10 mg/m²) every 6 hours, starting 24 hours after the methotrexate infusion begins", "Continue until methotrexate is below 0.05 micromol/L", "Raise the dose for delayed clearance or a rising creatinine: follow the protocol table"])),
           D("With pyrimethamine for toxoplasmosis", ("Oral", ["10 to 25 mg once daily"])), D("Megaloblastic anaemia from folate deficiency", ("IV or IM", ["Up to 1 mg/day"]))],
    paeds=[D("Rescue after high-dose methotrexate", ("IV, IM or oral", ["As for adults, by protocol"]))],
    renal=[
            "No change is needed. When methotrexate clears slowly, give more leucovorin, not less.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Use it when it is needed.",
        ], lactation=[
            "The drug itself is compatible with breastfeeding, but methotrexate is not.",
        ],
    moa="It enters cells as an active folate and bypasses the enzyme that methotrexate and pyrimethamine block, so cells can make DNA again.",
    adverse={"common": [
                "Side effects are few at rescue doses.",
                "Nausea may occur.",
            ], "serious": [
                "Allergic reactions, including anaphylaxis, can occur.",
                "Seizures occur mostly in people with epilepsy or brain metastases.",
                "Given intrathecally, it causes death or severe neurotoxicity.",
            ]},
    interactions=[
            "Phenytoin, phenobarbital and primidone levels can fall, and seizures can return.",
            "It strengthens the effect and toxicity of fluorouracil.",
            "With co-trimoxazole for Pneumocystis, treatment can fail.",
        ],
    contra=[
            "Do not use it alone in pernicious anaemia or B12 deficiency. The blood improves while nerve damage progresses.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Levoleucovorin is given at half the dose.",
        ],
    boxed=[],
    admin=[
            "Never give it intrathecally.",
            "Give it IV no faster than 160 mg/min, because of its calcium.",
            "Above 25 mg give it IV rather than by mouth.",
        ], monitor=[
            "Check the methotrexate level at 24, 48 and 72 hours, and until it has cleared.",
            "Check creatinine, urine pH and urine output.",
            "Check the blood count, and look for mucositis.",
        ],
    refs=["r6_leucovorin", "r3n_nih_toxo"], check=["Rescue timing and dose vary between CNS lymphoma protocols: follow yours"])

# ------------------------------------------------------------------ opioids
add("methadone", "Methadone", "Long-acting opioid and NMDA antagonist",
    [("Bioavailability", "About 70 to 80%, but variable"), ("Protein binding", "About 85 to 90%"), ("Metabolism", "Liver, CYP2B6 and CYP3A4"), ("Half-life", "8 to 59 h: far longer than its pain relief")],
    [],
    summary="Methadone is a long-acting opioid for opioid dependence and severe pain, and is sometimes chosen for nerve pain. It builds up over days, so late depression of breathing is the main danger.",
    adult=[D("Severe pain, not on opioids", ("Oral", ["2.5 mg every 8 to 12 hours", "Increase no more often than every 3 to 5 days"])), D("Opioid dependence, starting", ("Oral, supervised", ["Single first dose 20 to 30 mg, not above 30 mg", "Not more than 40 mg in total on day 1", "Stable maintenance is often 80 to 120 mg/day"])),
           D("Changing from another opioid", ("Oral", ["Use specialist conversion: the ratio changes with the previous dose"]))],
    paeds_note="It is not established in children. Only specialists should use it.",
    renal=[
            "Start lower, with longer intervals.",
        ], hepatic=[
            "Start lower and raise the dose slowly. Avoid it in severe disease.",
        ],
    pregnancy=[
            "It is used for opioid dependence in pregnancy, and the newborn needs monitoring for withdrawal.",
        ], lactation=[
            "It is usually compatible with breastfeeding at stable doses. Watch the infant for sleepiness.",
        ],
    moa="It is a mu-opioid agonist that also blocks NMDA receptors and slows the reuptake of serotonin and noradrenaline.",
    adverse={"common": [
                "Constipation and sweating are common.",
                "Sleepiness and nausea may occur.",
            ], "serious": [
                "Respiratory depression comes late, and peaks after the pain relief does.",
                "The QT interval can lengthen, and torsades de pointes can follow.",
                "Blood glucose can fall when the dose is raised fast.",
                "Serotonin syndrome and dependence can occur.",
            ]},
    interactions=[
            "Carbamazepine, phenytoin, phenobarbital and rifampicin can bring on withdrawal within days.",
            "Azoles, macrolides and fluvoxamine raise its level. It also rises when an enzyme inducer is stopped.",
            "Benzodiazepines, gabapentinoids and other sedatives add to respiratory depression.",
            "Drugs that prolong the QT interval, such as haloperidol and ondansetron, add to the risk.",
        ],
    contra=[
            "Do not give it in significant respiratory depression.",
            "Do not give it in severe asthma without monitoring.",
            "Do not give it in bowel obstruction or ileus.",
        ], cautions=[
            "With a QTc above 450 ms, weigh the risk. Above 500 ms, reduce it or change to another drug.",
            "Take care in raised ICP or head injury.",
            "Take care in sleep apnoea.",
        ],
    boxed=[
            "It can cause life-threatening respiratory depression.",
            "It can prolong the QT interval.",
            "It can lead to addiction, abuse and misuse.",
            "Deaths have occurred with benzodiazepines or other sedatives.",
            "The newborn can have a withdrawal syndrome.",
            "Children have been poisoned by swallowing it by accident.",
        ],
    admin=[
            "Do not use it for as-needed pain relief.",
            "Check the strength of the liquid, because 1 mg/mL and 10 mg/mL both exist.",
            "Consider take-home naloxone. Methadone outlasts naloxone, so reversal may need an infusion.",
        ], monitor=[
            "Record an ECG before starting, after 30 days and every year.",
            "Watch breathing and sedation, especially in the first 3 to 5 days.",
        ],
    refs=["r6_methadone"])

add("pethidine", "Pethidine (meperidine)", "Opioid (short-acting)",
    [("Protein binding", "About 65 to 75%"), ("Metabolism", "Liver, to active norpethidine"), ("Half-life", "About 3 to 6 h; norpethidine 15 to 30 h, longer in kidney disease")],
    [],
    summary="Pethidine is a short-acting opioid that is no longer a first choice for pain, because its metabolite causes seizures. Small doses still treat shivering, including during temperature control.",
    adult=[D("Acute pain", ("SC or IM", ["25 to 100 mg, not more often than every 4 hours"]), ("Slow IV", ["25 to 50 mg, not more often than every 4 hours"])), D("Labour pain", ("SC or IM", ["50 to 100 mg, repeated after 1 to 3 hours; maximum 400 mg in 24 hours"])),
           D("Older or frail people", ("Any route", ["First dose no more than 25 mg"])), D("Shivering (off-label)", ("Slow IV", ["12.5 to 25 mg"]))],
    paeds=[D("Acute pain", ("IM", ["0.5 to 2 mg/kg per dose (UK label)"]))],
    renal=[
            "Avoid it, because norpethidine builds up and causes seizures.",
        ], hepatic=[
            "Use lower doses and longer intervals.",
        ],
    pregnancy=[
            "It is used in labour, and the newborn may breathe slowly.",
        ], lactation=[
            "Avoid repeated doses, because it sedates the infant.",
        ],
    moa="It is a mu- and kappa-opioid agonist with anticholinergic action and a weak block of serotonin reuptake. Its kappa and alpha-2 effects may explain why it stops shivering.",
    adverse={"common": [
                "Nausea and sleepiness are common.",
                "The mouth may be dry and the pulse fast.",
                "Dizziness may occur.",
            ], "serious": [
                "Norpethidine toxicity causes tremor, myoclonus, agitation and seizures.",
                "Respiratory depression can occur.",
                "Serotonin syndrome can occur.",
                "Blood pressure can fall.",
            ]},
    interactions=[
            "It is contraindicated within 14 days of an MAO inhibitor, including selegiline and rasagiline. Deaths have been reported.",
            "SSRIs, SNRIs, linezolid and methylene blue can cause serotonin syndrome with it.",
            "Benzodiazepines and other sedatives add to respiratory depression.",
            "Phenytoin and phenobarbital raise norpethidine.",
        ],
    contra=[
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it in significant respiratory depression.",
            "The UK label excludes severe kidney impairment.",
            "The UK label also excludes raised ICP and head injury.",
        ], cautions=[
            "Take care in epilepsy.",
            "Seizures are more likely in sickle cell disease.",
            "Do not use it long term or for patient-controlled analgesia.",
        ],
    boxed=[
            "It can cause respiratory depression.",
            "It can lead to addiction, abuse and misuse.",
            "Its interaction with MAO inhibitors is dangerous.",
            "Deaths have occurred with benzodiazepines or other sedatives.",
        ],
    admin=[
            "Dilute it and inject it IV slowly.",
            "Naloxone reverses the depressed breathing but not norpethidine seizures. Treat those with a benzodiazepine.",
        ], monitor=[
            "Watch breathing, sedation and oxygen saturation.",
            "Stop it if tremor, twitching or agitation appears.",
        ],
    refs=["r6_pethidine_uk", "r6_demerol"], check=["The shivering dose is from anaesthetic practice, not the label"])

# ------------------------------------------------------------------ antiemetic, antiplatelet, dementia
add("palonosetron", "Palonosetron", "5-HT3 receptor antagonist (long-acting)",
    [("Protein binding", "About 62%"), ("Metabolism", "Liver, mainly CYP2D6"), ("Half-life", "About 40 h")],
    ["ponv-craniotomy"],
    summary="Palonosetron is a long-acting relative of ondansetron. One IV dose before induction helps prevent nausea and vomiting for about a day, with little effect on the QT interval.",
    adult=[D("Prevention of postoperative nausea and vomiting", ("IV over 10 seconds", ["0.075 mg just before induction"])), D("Prevention of chemotherapy-induced nausea and vomiting", ("IV over 30 seconds", ["0.25 mg about 30 minutes before chemotherapy"]))],
    paeds=[D("Chemotherapy-induced nausea and vomiting, 1 month to under 17 years", ("IV over 15 minutes", ["20 micrograms/kg, maximum 1.5 mg, about 30 minutes before chemotherapy"]))],
    paeds_note="It is not established for postoperative use in children in the US.",
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "There are too few data, so use it only if needed.",
        ], lactation=[
            "There are no data. Weigh the benefit against the risk.",
        ],
    moa="It blocks 5-HT3 receptors on vagal nerves and in the brain's vomiting centre. It binds more tightly and for longer than ondansetron.",
    adverse={"common": [
                "Headache may occur.",
                "Constipation may occur.",
            ], "serious": [
                "Hypersensitivity can occur.",
                "Serotonin syndrome can occur with other serotonergic drugs.",
            ]},
    interactions=[
            "Avoid apomorphine with any 5-HT3 antagonist, because severe hypotension can occur.",
            "SSRIs, SNRIs, fentanyl and tramadol rarely cause serotonin syndrome with it.",
        ],
    contra=[
            "Do not give it after hypersensitivity to palonosetron.",
        ], cautions=[
            "It can hide bowel obstruction after surgery.",
            "Do not repeat it, or add another 5-HT3 antagonist, on the same day.",
        ],
    admin=[
            "Doses for surgery and chemotherapy differ more than threefold, so check the indication.",
            "Flush the line before and after it.",
        ], monitor=[
            "Follow nausea and the need for rescue drugs.",
            "Follow bowel function.",
        ],
    refs=["r6_palo", "p3_gan2020"])

add("dipyridamole", "Dipyridamole", "Antiplatelet and vasodilator",
    [("Protein binding", "About 99%"), ("Metabolism", "Liver, excreted in bile"), ("Half-life", "About 10 to 13 h")],
    ["stroke-secondary"],
    summary="Dipyridamole is used with low-dose aspirin to prevent another stroke after a non-cardioembolic stroke or TIA. Headache in the first weeks is the main reason why people stop it.",
    adult=[D("Prevention after ischaemic stroke or TIA", ("Oral, extended release with aspirin", ["Dipyridamole 200 mg with aspirin 25 mg, twice daily", "Bad headache at the start: one capsule at night with low-dose aspirin in the morning, back to twice daily within a week"]), ("Oral, extended release alone (UK)", ["200 mg twice daily when aspirin is not tolerated"])),
           D("With warfarin after mechanical valve surgery", ("Oral, immediate release", ["75 to 100 mg four times daily"])), D("Heart stress imaging", ("IV", ["Specialist test protocol"]))],
    paeds_note="It is not established in children for stroke prevention.",
    renal=[
            "Avoid the combination with aspirin when CrCl is under 10 mL/min.",
        ], hepatic=[
            "Avoid the combination with aspirin in severe impairment.",
        ],
    pregnancy=[
            "There are few data. Avoid the aspirin combination in the third trimester.",
        ], lactation=[
            "Small amounts pass into milk. Weigh the benefit against the risk.",
        ],
    moa="It blocks phosphodiesterase and adenosine uptake, which raises cyclic AMP in platelets and widens vessels.",
    adverse={"common": [
                "Headache is common.",
                "Dizziness and flushing may occur.",
                "Diarrhoea and nausea may occur.",
            ], "serious": [
                "Bleeding can occur with aspirin.",
                "Angina can worsen, and the heart can race.",
                "Blood pressure can fall.",
                "Myasthenia gravis can worsen.",
            ]},
    interactions=[
            "It greatly strengthens adenosine. Avoid adenosine or cut its dose sharply.",
            "It may oppose cholinesterase inhibitors such as pyridostigmine, so myasthenia can worsen.",
            "Anticoagulants and other antiplatelets add to bleeding.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give the combination product in aspirin allergy, or in asthma with nasal polyps.",
        ], cautions=[
            "Take care in unstable angina, after a recent infarction and in aortic outflow obstruction.",
            "Stop it 24 to 48 hours before a dipyridamole or adenosine stress test.",
        ],
    admin=[
            "Swallow extended-release capsules whole.",
            "Separate standard tablets cannot replace the combination capsule.",
        ], monitor=[
            "Ask about headache in the first month.",
            "Look for bleeding.",
            "Check blood pressure, and ask about angina.",
        ],
    refs=["r6_aggrenox", "opd_aha_sp2021"], check=["The UK single-drug, valve and stress-test details were not re-read for this page"])

add("galantamine", "Galantamine", "Cholinesterase inhibitor",
    [("Bioavailability", "About 90%"), ("Protein binding", "About 18%"), ("Metabolism", "Liver, CYP2D6 and CYP3A4"), ("Half-life", "About 7 h")],
    [],
    summary="Galantamine treats the symptoms of mild to moderate Alzheimer's disease, like donepezil and rivastigmine. It does not slow the disease, and it is not for mild cognitive impairment.",
    adult=[D("Mild to moderate Alzheimer's disease", ("Oral, immediate release", ["4 mg twice daily for at least 4 weeks", "Then 8 mg twice daily; after 4 more weeks, 12 mg twice daily if tolerated"]), ("Oral, extended release", ["8 mg each morning for at least 4 weeks", "Then 16 mg; after 4 more weeks, 24 mg if tolerated"]))],
    paeds_note="Not for use in children.",
    renal=[
            "CrCl 9 to 59 mL/min: maximum 16 mg/day",
            "CrCl under 9 mL/min: do not use",
        ], hepatic=[
            "In moderate impairment the maximum is 16 mg a day.",
            "Do not use it in severe impairment.",
        ],
    pregnancy=[
            "Animal data suggest possible harm.",
        ], lactation=[
            "There are no data, and it is not recommended.",
        ],
    moa="It reversibly blocks acetylcholinesterase and boosts nicotinic receptors, which strengthens cholinergic signalling.",
    adverse={"common": [
                "Nausea and vomiting are common.",
                "Appetite and weight may fall.",
                "Dizziness may occur.",
            ], "serious": [
                "Bradycardia, heart block and syncope can occur.",
                "Gastrointestinal bleeding can occur.",
                "Seizures can occur.",
                "Severe skin reactions can occur.",
                "More patients died in trials of mild cognitive impairment.",
            ]},
    interactions=[
            "Beta blockers, digoxin and diltiazem add to bradycardia.",
            "Suxamethonium paralysis lasts longer, so tell the anaesthetist.",
            "Anticholinergics and galantamine oppose each other.",
            "Paroxetine, fluoxetine and ketoconazole raise its level.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care in sick sinus syndrome or conduction disease.",
            "Take care in asthma or COPD.",
            "Take care in peptic ulcer, urinary obstruction and epilepsy.",
        ],
    admin=[
            "Take it with food and enough fluid.",
            "If it has been stopped for more than 3 days, restart at the lowest dose.",
        ], monitor=[
            "Check the pulse, and ask about fainting and falls.",
            "Check weight.",
            "Judge the benefit after 3 to 6 months, and stop it if there is none.",
        ],
    refs=["r6_galantamine"])


DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"digoxin": [(CV, [("Rate control in atrial fibrillation or flutter", "often with heart failure or low blood pressure"), ("Heart failure with reduced ejection fraction", "add-on; fewer admissions, no survival gain")]), (NEURO, [("Rate control in cardioembolic stroke with atrial fibrillation", "when beta blockers are unsuitable")])],
"diltiazem": [(CV, [("Rate control in atrial fibrillation or flutter", "IV or oral"), ("Paroxysmal supraventricular tachycardia", "IV"), ("Hypertension and angina", "oral")])],
"nifedipine": [(CV, [("Hypertension", "extended release"), ("Angina, including vasospastic angina", None), ("Raynaud's phenomenon", "off-label")]), (OBS, [("Hypertension in pregnancy", "extended release"), ("Delaying preterm labour", "off-label")]), (NEURO, [("Autonomic dysreflexia after spinal cord injury", "immediate release; off-label")])],
"lithium": [(PSY, [("Bipolar disorder: acute mania and maintenance", None), ("Add-on in resistant depression", "off-label")]), (NEURO, [("Prevention of cluster headache", "off-label; second line")])],
"clozapine": [(NEURO, [("Psychosis in Parkinson's disease", "after other treatment has failed; UK licence")]), (PSY, [("Treatment-resistant schizophrenia", None), ("Reducing suicidal behaviour in schizophrenia or schizoaffective disorder", "US licence")])],
"fluoxetine": [(PSY, [("Depression", None), ("Obsessive-compulsive disorder", None), ("Bulimia nervosa", None), ("Panic disorder", None)]), (NEURO, [("Depression after stroke", "treats mood; does not improve disability when given routinely")])],
"ciprofloxacin": [(INF, [("Hospital pneumonia, bone, abdominal and complicated urinary infection", None), ("Pseudomonas infection", "by susceptibility"), ("Anthrax and plague", None)]), (NCC, [("Gram-negative meningitis or ventriculitis when beta-lactams cannot be used", "off-label")]), ("Public health", [("Prophylaxis for contacts of meningococcal disease", "single dose")])],
"levofloxacin": [(INF, [("Pneumonia, skin, urinary and prostate infection", None), ("Drug-resistant tuberculosis", "core drug in WHO regimens"), ("Anthrax and plague", None)]), (NEURO, [("Tuberculous meningitis with resistance or drug intolerance", "off-label; specialist")])],
"cefotaxime": [(NEURO, [("Bacterial meningitis", "alternative to ceftriaxone")]), (PAED, [("Newborn sepsis and meningitis", "with ampicillin")]), (INF, [("Septicaemia, pneumonia, abdominal, bone and urinary infection", None), ("Spontaneous bacterial peritonitis", None)])],
"clindamycin": [(INF, [("Skin, bone, lung and pelvic infection with Gram-positive cocci or anaerobes", None), ("Necrotising soft-tissue infection", "to block toxins, with other antibiotics")]), (SURG, [("Surgical prophylaxis with serious beta-lactam allergy", None)]), (NEURO, [("Cerebral toxoplasmosis when sulfonamides cannot be used", "with pyrimethamine; off-label")])],
"foscarnet": [(INF, [("Aciclovir-resistant herpes simplex", "in immunosuppression"), ("Ganciclovir-resistant cytomegalovirus", None)]), ("Ophthalmology", [("Cytomegalovirus retinitis", None)]), (NEURO, [("Cytomegalovirus encephalitis or polyradiculitis", "off-label; specialist")])],
"valaciclovir": [(INF, [("Shingles", "within 72 hours of the rash"), ("Genital herpes and cold sores", None), ("Chickenpox in children", "US licence")]), (NEURO, [("Ramsay Hunt syndrome", "with a steroid"), ("Severe Bell's palsy", "optional, with a steroid; off-label")])],
"cyproheptadine": [("Toxicology", [("Moderate serotonin syndrome", "off-label; add-on to supportive care")]), ("Allergy and anaphylaxis", [("Allergic rhinitis, urticaria and itch", None)]), (NEURO, [("Migraine prevention in children", "off-label")]), ("Nutrition", [("Poor appetite", "off-label")])],
"methylene-blue": [("Toxicology", [("Acquired methaemoglobinaemia", None)]), (ICU, [("Vasoplegic shock not responding to vasopressors", "off-label")]), (ONC, [("Ifosfamide encephalopathy", "off-label; weak evidence")]), (SURG, [("Marking tissue during surgery", "dye")])],
"leucovorin": [(ONC, [("Rescue after high-dose methotrexate", "including primary CNS lymphoma"), ("Colorectal cancer, with fluorouracil", None)]), ("Toxicology", [("Overdose of methotrexate or other folate antagonists", None)]), (INF, [("Marrow protection during pyrimethamine for toxoplasmosis", None)]), (HAEM, [("Megaloblastic anaemia from folate deficiency", "when oral treatment is not possible")]), (NEURO, [("Cerebral folate deficiency and folinic acid-responsive seizures", "specialist use")])],
"methadone": [(PSY, [("Opioid dependence: withdrawal and maintenance", None)]), ("Pain", [("Severe persistent pain needing an opioid", None), ("Neuropathic or cancer pain not controlled by other opioids", "specialist use")])],
"pethidine": [("Pain", [("Short-term moderate to severe pain", "not first choice")]), (OBS, [("Labour pain", None)]), (ICU, [("Shivering after anaesthesia or during temperature control", "off-label; small doses")])],
"palonosetron": [(SURG, [("Prevention of postoperative nausea and vomiting", "single dose, up to 24 hours")]), (ONC, [("Prevention of chemotherapy-induced nausea and vomiting", None)])],
"dipyridamole": [(NEURO, [("Secondary prevention after non-cardioembolic stroke or TIA", "with aspirin")]), (CV, [("Prevention of clots after mechanical valve replacement", "with warfarin"), ("Heart perfusion stress imaging", "IV")])],
"galantamine": [(NEURO, [("Mild to moderate Alzheimer's disease", None), ("Mixed Alzheimer's and vascular dementia", "off-label")])],
}

ALERTS = {
"digoxin": [("high_alert", "IV inotropes such as digoxin are ISMP high-alert medicines. Small level changes cause toxicity: check potassium, kidney function and interactions."), ("dose_unit", "Dosed in micrograms. A tenfold error (0.125 mg written as 1.25 mg) can kill.")],
"nifedipine": [("lasa", "NIFEdipine can be confused with niMODipine and niCARdipine (ISMP).")],
"lithium": [("boxed", "Toxicity can occur close to treatment levels. Levels must be available before starting."), ("pregnancy", "Linked to fetal heart malformations, mostly with first-trimester use.")],
"clozapine": [("boxed", "Severe neutropenia, seizures, myocarditis, and collapse from low blood pressure. Blood counts are required before and during treatment."), ("lasa", "cloZAPine can be confused with clonazePAM and cloNIDine (ISMP).")],
"fluoxetine": [("boxed", "Suicidal thoughts and behaviour rise in children, adolescents and young adults."), ("lasa", "FLUoxetine can be confused with DULoxetine and PARoxetine (ISMP).")],
"ciprofloxacin": [("boxed", "Tendon rupture, peripheral neuropathy, seizures and other CNS effects, and worsening of myasthenia gravis.")],
"levofloxacin": [("boxed", "Tendon rupture, peripheral neuropathy, seizures and other CNS effects, and worsening of myasthenia gravis."), ("lasa", "levoFLOXacin can be confused with levETIRAcetam (ISMP). Check the indication.")],
"clindamycin": [("boxed", "C. difficile colitis, which can be fatal.")],
"foscarnet": [("boxed", "Kidney injury, and seizures from low calcium, magnesium or potassium. Hydrate and adjust every dose.")],
"methylene-blue": [("boxed", "Serious or fatal serotonin syndrome with SSRIs, SNRIs, MAO inhibitors and opioids."), ("route", "IV only. Intrathecal injection damages the spinal cord."), ("pregnancy", "Can harm the fetus.")],
"leucovorin": [("route", "Never give intrathecally: it may be fatal. Keep it away from intrathecal methotrexate trays."), ("lasa", "Leucovorin can be confused with levoleucovorin, which is given at half the dose, and with Leukeran.")],
"methadone": [("high_alert", "Opioids are ISMP high-alert medicines, and methadone needs special care: it builds up for days."), ("boxed", "Respiratory depression, QT prolongation, addiction, and deaths with other sedatives.")],
"pethidine": [("high_alert", "Opioids are ISMP high-alert medicines."), ("boxed", "Contraindicated with MAO inhibitors, including selegiline and rasagiline, now or in the last 14 days. Seizures from norpethidine, especially with kidney impairment.")],
"palonosetron": [("dose_unit", "0.075 mg for surgery but 0.25 mg for chemotherapy; children's doses are in micrograms/kg.")],
}

TERMS = {
"digoxin": ["digoxin"], "diltiazem": ["diltiazem"], "nifedipine": ["nifedipine"], "lithium": ["lithium"], "clozapine": ["clozapine"], "fluoxetine": ["fluoxetine"],
"ciprofloxacin": ["ciprofloxacin"], "levofloxacin": ["levofloxacin"], "cefotaxime": ["cefotaxime"], "clindamycin": ["clindamycin"], "foscarnet": ["foscarnet"],
"valaciclovir": ["valaciclovir", "valacyclovir"], "cyproheptadine": ["cyproheptadine"], "methylene-blue": ["methylene blue", "methylthioninium"],
"leucovorin": ["leucovorin", "folinic acid"], "methadone": ["methadone"], "pethidine": ["pethidine", "meperidine"], "palonosetron": ["palonosetron"],
"dipyridamole": ["dipyridamole"], "galantamine": ["galantamine"],
}

FAMILIES = [
    ("vascular", None, ["digoxin", "diltiazem", "nifedipine"]), ("mood", "Mood and psychosis medicines", ["lithium", "clozapine", "fluoxetine"]),
    ("antimicrobial", None, ["ciprofloxacin", "levofloxacin", "cefotaxime", "clindamycin", "foscarnet", "valaciclovir"]),
    ("antidote", None, ["cyproheptadine", "methylene-blue", "leucovorin"]), ("opioid", None, ["methadone", "pethidine"]),
    ("supportive", None, ["palonosetron", "dipyridamole"]), ("neurodegen", None, ["galantamine"]),
]
