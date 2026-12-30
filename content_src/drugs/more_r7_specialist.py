# -*- coding: utf-8 -*-
"""Round 7 (v0.35): 20 specialist medicines across neurology, neurosurgery, neurocritical care, neuro infection and neuro anaesthesia.

Same layout as more_r5_gaps.py: PAGES[id] is the full page (detail/d14.py re-exports it) and the short record is derived from it.

Checked on 25 December 2026: the main labelled dose of every drug against its US label (DailyMed or Drugs@FDA) or UK SmPC.
Kinetics, interactions, pregnancy and side effects are drafted from the same product information but were not read line by
line; dose points not confirmed on that date are listed in the page's "check" notes. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, RESP, IMM, ONC, OBS, SURG, RENAL, EM, PAED

SOURCES = {
    "r7_spinraza": "Spinraza (nusinersen) injection, US prescribing information, Biogen (Drugs@FDA, 2026) and UK summary of product characteristics for the 28 mg strength (emc).",
    "r7_evrysdi": "Evrysdi (risdiplam) for oral solution and tablets, US prescribing information, Genentech (Drugs@FDA, 2026).",
    "r7_kesimpta": "Kesimpta (ofatumumab) injection, US prescribing information, Novartis (Drugs@FDA, 2026) and UK summary of product characteristics (emc).",
    "r7_leqembi": "Leqembi and Leqembi Iqlik (lecanemab) injection, US prescribing information, Eisai (Drugs@FDA and DailyMed, 2026).",
    "r7_xadago": "Xadago (safinamide) tablets, US prescribing information (Drugs@FDA, 2021, and DailyMed) and UK summary of product characteristics (emc).",
    "r7_epidiolex": "Epidiolex (cannabidiol) oral solution, US prescribing information, Jazz Pharmaceuticals (Drugs@FDA, 2026) and Epidyolex, UK summary of product characteristics (emc).",
    "r7_ampyra": "Ampyra and generic dalfampridine extended-release tablets, US prescribing information (DailyMed).",
    "r7_zomig": "Zomig and generic zolmitriptan tablets and nasal spray, US prescribing information (Drugs@FDA and DailyMed).",
    "r7_betahistine": "Betahistine dihydrochloride tablets (Serc and generic products), UK summaries of product characteristics (emc).",
    "r7_bemed": "Adrion C, Fischer CS, Wagner J, et al. Efficacy and safety of betahistine treatment in patients with Meniere's disease: primary results of a long term, multicentre, double blind, randomised, placebo controlled, dose defining trial (BEMED trial). BMJ. 2016;352:h6816.",
    "r7_oxybutynin": "Oxybutynin chloride tablets, syrup and extended-release tablets, US prescribing information (DailyMed), and oxybutynin 5 mg tablets, UK summary of product characteristics (emc).",
    "r7_vincristine": "Vincristine sulfate injection, US prescribing information, Hospira (DailyMed), and UK summary of product characteristics (emc).",
    "r7_afinitor": "Afinitor and Afinitor Disperz (everolimus), US prescribing information, Novartis (Drugs@FDA, 2026).",
    "r7_zoledronic": "Zoledronic acid 4 mg injection (Zometa and generic products), US prescribing information (Drugs@FDA and DailyMed).",
    "r7_eptifibatide": "Eptifibatide injection (Integrilin and generic products), US prescribing information (Drugs@FDA, 2021, and DailyMed).",
    "r7_bivalirudin": "Bivalirudin injection, US prescribing information (Drugs@FDA, 2021, and DailyMed generic labels).",
    "r7_teicoplanin": "Teicoplanin 200 mg and 400 mg powder for injection (Targocid and generic products), UK summaries of product characteristics (emc).",
    "r7_fluclox": "Flucloxacillin powder for injection and capsules, UK summaries of product characteristics (emc).",
    "r7_zyprexa": "Zyprexa (olanzapine) tablets and intramuscular injection, US prescribing information (Drugs@FDA, 2026, and DailyMed generic labels).",
    "r7_actemra": "Actemra (tocilizumab) injection, US prescribing information, Genentech (Drugs@FDA, 2025).",
    "r7_pancuronium": "Pancuronium bromide injection, US prescribing information (Pavulon, Drugs@FDA, 2010, and current generic labels).",
}

META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    page.setdefault("paeds", []); page.setdefault("paeds_note", ""); page.setdefault("cautions", []); page.setdefault("boxed", [])
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


# ------------------------------------------------------------------ neuromuscular, MS and dementia
add("nusinersen", "Nusinersen", "Antisense oligonucleotide (SMN2)",
    [("Route", "Into the CSF by lumbar puncture"), ("Metabolism", "Exonucleases, not CYP enzymes"), ("Half-life", "About 135 to 177 days in CSF")],
    [],
    summary="Nusinersen treats spinal muscular atrophy and is given by lumbar puncture for life. There are now two regimens, low dose and high dose, and their vials are not interchangeable.",
    adult=[D("Spinal muscular atrophy, low-dose regimen", ("Intrathecal", ["Loading: 12 mg on days 0, 14, 28 and about 58 to 63", "Maintenance: 12 mg every 4 months"])),
           D("Spinal muscular atrophy, high-dose regimen", ("Intrathecal", ["Loading: 50 mg, then 50 mg again 14 days later", "Maintenance: 28 mg every 4 months"]))],
    paeds=[D("Spinal muscular atrophy, all ages", ("Intrathecal", ["Same fixed doses as adults; no weight adjustment"]))],
    renal=[
            "It has not been studied. Test urine protein before each dose.",
        ], hepatic=[
            "It has not been studied. CYP enzymes do not metabolise it.",
        ],
    pregnancy=[
            "There are no adequate human data. Weigh the benefit against the risk.",
        ], lactation=[
            "It is not known whether it passes into milk.",
        ],
    moa="It binds SMN2 messenger RNA and changes its splicing, so that more full-length survival motor neuron protein is made.",
    adverse={"common": [
                "Headache, back pain and vomiting may follow the lumbar puncture.",
                "Respiratory infection may occur.",
                "Constipation and fever may occur.",
            ], "serious": [
                "Platelets can fall, and bleeding can occur.",
                "The kidney can be injured, with proteinuria.",
                "Meningitis or hydrocephalus has been reported.",
            ]},
    interactions=[
            "Manage anticoagulants and antiplatelets as for any lumbar puncture.",
        ],
    contra=[
            "The US label lists no absolute contraindication. The UK label lists hypersensitivity.",
        ], cautions=[
            "Take care with infection at the puncture site or raised ICP.",
            "In scoliosis or spinal fusion image guidance may be needed.",
            "There is little evidence with a ventriculoperitoneal shunt.",
        ],
    admin=[
            "Warm it to room temperature. No filter is needed.",
            "Remove 5 mL of CSF, and then inject it over 1 to 3 minutes.",
            "Use it within 4 hours of drawing it up.",
        ],
    monitor=[
            "Before every dose check platelets, clotting tests and urine protein.",
            "Follow motor function scales.",
        ],
    refs=["r7_spinraza"], check=["Changing from 12 mg to the high-dose regimen has its own schedule: see the label"])

add("risdiplam", "Risdiplam", "SMN2 splicing modifier",
    [("Time to peak", "1 to 4 h"), ("Protein binding", "About 89%"), ("Metabolism", "Liver, mainly FMO1 and FMO3"), ("Half-life", "About 50 h")],
    [],
    summary="Risdiplam is a once-daily oral treatment for spinal muscular atrophy at any age, so repeated lumbar punctures are not needed. The dose goes by age first and then by weight.",
    adult=[D("Spinal muscular atrophy, 20 kg or more", ("Oral solution or tablet", ["5 mg once daily, with or without food"]))],
    paeds=[D("Spinal muscular atrophy", ("Oral, once daily", ["Under 2 months: 0.15 mg/kg", "2 months to under 2 years: 0.2 mg/kg", "2 years and over, under 20 kg: 0.25 mg/kg", "2 years and over, 20 kg or more: 5 mg"]))],
    renal=[
            "No change is expected.",
        ], hepatic=[
            "No change is needed in mild or moderate impairment. It has not been studied in severe impairment.",
        ],
    pregnancy=[
            "It was harmful in animals. Test for pregnancy before starting, and use contraception during treatment and for 1 month after.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It is a small molecule that corrects SMN2 splicing in the nervous system and other tissues, which raises survival motor neuron protein.",
    adverse={"common": [
                "Fever and rash may occur.",
                "Diarrhoea and vomiting may occur.",
                "Infants may have chest infection and constipation.",
            ], "serious": [
                "Vasculitis of the skin is rare.",
                "It may reduce male fertility.",
            ]},
    interactions=[
            "It may raise metformin and other drugs that MATE transports.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it (UK label).",
        ], cautions=[
            "With men who plan a family discuss storing sperm first.",
        ],
    admin=[
            "The pharmacy makes up the solution to 0.75 mg/mL. Give it within 5 minutes with the oral syringe supplied.",
            "Do not mix it into milk or formula.",
            "The 5 mg tablet can be swallowed or dispersed in water, but not given down a tube.",
        ],
    monitor=[
            "Check weight and age at every review, because the dose changes.",
            "Follow motor, swallowing and breathing function.",
        ],
    refs=["r7_evrysdi"], check=["Liver, pregnancy and tablet-handling advice was not re-read on 25 December 2026"])

add("ofatumumab", "Ofatumumab", "Anti-CD20 monoclonal antibody (subcutaneous)",
    [("Route", "Subcutaneous"), ("Metabolism", "Broken down as a protein; no CYP interactions"), ("Half-life", "About 16 days"), ("B-cell recovery", "About 6 months after stopping")],
    [],
    summary="Ofatumumab is a B-cell treatment for relapsing multiple sclerosis that patients inject every month. It works like ocrelizumab but needs no infusion centre. An older IV product for leukaemia uses far higher doses.",
    adult=[D("Relapsing multiple sclerosis", ("SC", ["20 mg at weeks 0, 1 and 2 (no dose at week 3)", "From week 4: 20 mg once a month", "Missed dose: give as soon as possible"]))],
    paeds_note="It is not established in children.",
    renal=[
            "No change is expected.",
        ], hepatic=[
            "No change is expected.",
        ],
    pregnancy=[
            "It can deplete the baby's B cells. Use contraception during treatment and for 6 months after.",
        ], lactation=[
            "It is not known whether it enters milk. Weigh the benefit against the risk.",
        ],
    moa="It binds CD20 on B cells and destroys them, which lowers relapses and new MRI lesions.",
    adverse={"common": [
                "Upper respiratory infection is common.",
                "Fever, headache and aches may follow an injection.",
                "The site may redden.",
            ], "serious": [
                "Serious infection can occur.",
                "Hepatitis B can reactivate.",
                "PML has been reported with this class.",
                "Immunoglobulins can fall.",
                "The liver can be injured.",
            ]},
    interactions=[
            "Other immunosuppressants, including steroids, add to infection.",
            "Finish live vaccines at least 4 weeks before starting, and inactivated vaccines at least 2 weeks before.",
        ],
    contra=[
            "Do not give it in active hepatitis B.",
            "Do not give it after a life-threatening reaction to ofatumumab.",
        ], cautions=[
            "In active infection delay it.",
            "Take care in severe immunosuppression, which the UK label lists as a contraindication.",
        ],
    admin=[
            "Give the first dose under supervision.",
            "Inject it into the abdomen, thigh or outer upper arm, after warming it for 15 to 30 minutes.",
        ],
    monitor=[
            "Before starting check hepatitis B, immunoglobulins and liver tests.",
            "Check immunoglobulins during treatment and after stopping.",
            "For new neurological signs do an MRI to look for PML.",
        ],
    refs=["r7_kesimpta"])

add("fampridine", "Fampridine (dalfampridine)", "Potassium-channel blocker",
    [("Bioavailability", "About 96%"), ("Excretion", "Kidney, almost all unchanged"), ("Half-life", "About 6 h (prolonged release)")],
    [],
    summary="Fampridine improves walking speed in some people with multiple sclerosis. It does not change the disease. Seizures become much more likely with a higher dose or poor kidney function, so 10 mg twice daily is the ceiling.",
    adult=[D("Walking difficulty in multiple sclerosis", ("Oral, prolonged release", ["10 mg twice daily, 12 hours apart", "Do not exceed; higher doses add seizures, not benefit", "Stop if walking has not improved after 2 to 4 weeks (UK practice)"]))],
    paeds_note="It is not established in children.",
    renal=[
            "CrCl 50 mL/min or less: contraindicated",
            "CrCl 51 to 80 mL/min: seizure risk may be higher; weigh carefully",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "It was harmful in animals, so avoid it.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It blocks potassium channels that demyelination exposes on axons. The action potential then lasts longer and travels further.",
    adverse={"common": [
                "Urinary tract infection is common.",
                "Poor sleep, dizziness and headache may occur.",
                "Unsteadiness and back pain may occur.",
            ], "serious": [
                "Seizures can occur.",
                "Anaphylaxis can occur.",
                "Trigeminal neuralgia has been reported.",
            ]},
    interactions=[
            "Do not combine it with other forms of 4-aminopyridine or with amifampridine.",
            "Cimetidine and other OCT2 blockers raise its level, and are contraindicated in the UK.",
        ],
    contra=[
            "Do not give it to a patient who has ever had a seizure.",
            "Do not give it when CrCl is 50 mL/min or less.",
            "Do not give it after hypersensitivity to 4-aminopyridine.",
        ], cautions=[
            "Take care with drugs that lower the seizure threshold.",
            "In older age kidney function is often lower than creatinine suggests.",
        ],
    admin=[
            "Swallow it whole, and never crush, split or chew it.",
            "Do not double the dose after a missed one.",
        ],
    monitor=[
            "Check CrCl before starting and at least once a year.",
            "Time a 25-foot walk before and after starting.",
            "If a seizure occurs, stop it for good.",
        ],
    refs=["r7_ampyra"], check=["The 2 to 4 week stopping rule is from the European label and was not re-read on 25 December 2026"])

add("lecanemab", "Lecanemab", "Anti-amyloid monoclonal antibody",
    [("Route", "IV infusion or weekly subcutaneous injection"), ("Metabolism", "Broken down as a protein"), ("Half-life", "About 5 to 7 days")],
    ["ais-reperfusion"],
    summary="Lecanemab is an antibody that clears amyloid in early Alzheimer's disease with proven amyloid. It modestly slows decline. It can cause brain swelling and bleeding (ARIA), so MRI is repeated. This also matters if the patient presents with a possible stroke.",
    adult=[D("Early Alzheimer's disease (mild cognitive impairment or mild dementia), starting", ("IV", ["10 mg/kg every 2 weeks, over about 1 hour"]), ("SC autoinjector (US)", ["500 mg once a week"])),
           D("Early Alzheimer's disease, after 18 months", ("IV", ["Continue every 2 weeks, or change to 10 mg/kg every 4 weeks"]), ("SC autoinjector (US)", ["360 mg once a week"]))],
    paeds_note="It is not for children.",
    renal=[
            "No change is expected.",
        ], hepatic=[
            "No change is expected.",
        ],
    pregnancy=[
            "There are no data, and it is not expected to be needed.",
        ], lactation=[
            "There are no data.",
        ],
    moa="It binds soluble amyloid-beta protofibrils and plaque, and marks them for clearance by immune cells.",
    adverse={"common": [
                "Infusion reactions cause fever, chills and aches.",
                "Headache may occur.",
                "ARIA may occur, usually without symptoms.",
            ], "serious": [
                "ARIA-E is brain oedema. ARIA-H is microbleeds and superficial siderosis.",
                "Intracerebral haemorrhage over 1 cm can occur and is sometimes fatal.",
                "ARIA can cause seizures or status epilepticus.",
                "Anaphylaxis can occur.",
            ]},
    interactions=[
            "Fatal brain haemorrhage has been reported with thrombolytics.",
            "Anticoagulants add to haemorrhage, and the UK label excludes them.",
        ],
    contra=[
            "Do not give it after serious hypersensitivity to lecanemab.",
            "Do not give it with anticoagulation or an uncontrolled bleeding disorder (UK label).",
        ],
    cautions=[
            "People with two ApoE e4 copies have much more ARIA. In the UK it is not licensed for them.",
            "Take care if MRI shows more than 4 microbleeds, superficial siderosis or a past large haemorrhage.",
        ],
    boxed=[
            "ARIA can be serious or fatal, most often in people with two ApoE e4 copies. Test for the genotype first.",
        ],
    admin=[
            "Dilute it in 250 mL sodium chloride 0.9%, and use a 0.2 micron in-line filter.",
            "Confirm amyloid by PET or CSF before starting.",
        ],
    monitor=[
            "Have an MRI from within the year before starting.",
            "Repeat MRI at about 1, 2, 3 and 6 months (before the 3rd, 5th, 7th and 14th infusions).",
            "For new headache, confusion, visual change or focal signs do an urgent MRI with blood-sensitive sequences.",
        ],
    refs=["r7_leqembi"], check=["UK restrictions, microbleed limits and dilution were not re-read on 25 December 2026"])

# ------------------------------------------------------------------ Parkinson's disease, epilepsy, headache, vertigo, bladder
add("safinamide", "Safinamide", "Reversible MAO-B inhibitor",
    [("Bioavailability", "About 95%"), ("Protein binding", "About 88%"), ("Metabolism", "Liver amidases, mostly not CYP"), ("Half-life", "20 to 26 h")],
    ["pd-treatment"],
    summary="Safinamide is added to levodopa for Parkinson's disease when each dose wears off. Unlike selegiline and rasagiline it blocks MAO-B reversibly, and it also dampens glutamate release.",
    adult=[D("Parkinson's disease with off periods, with levodopa", ("Oral", ["50 mg once daily at the same time each day", "After 2 weeks: 100 mg once daily if needed (maximum)"]))],
    paeds_note="It is not for children.",
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "In moderate impairment the maximum is 50 mg a day.",
            "It is contraindicated in severe impairment.",
        ],
    pregnancy=[
            "It was harmful in animals, so avoid it.",
        ], lactation=[
            "Do not breastfeed.",
        ],
    moa="It reversibly blocks MAO-B, which prolongs the action of dopamine. It also blocks sodium channels, which reduces glutamate release.",
    adverse={"common": [
                "Dyskinesia is common.",
                "Falls and nausea may occur.",
                "Poor sleep or sleepiness may occur.",
            ], "serious": [
                "Serotonin syndrome can occur.",
                "Blood pressure can rise.",
                "Hallucinations and impulse control disorders can occur.",
                "Sleep can come on suddenly.",
                "Retinal damage was seen in animals.",
            ]},
    interactions=[
            "Pethidine, tramadol and methadone are contraindicated.",
            "SNRIs, tricyclics, St John's wort and dextromethorphan are contraindicated.",
            "With an SSRI use the lowest effective dose and watch closely.",
            "Linezolid and other MAO inhibitors are contraindicated.",
        ],
    contra=[
            "Do not give it in severe liver impairment.",
            "Do not give it with the drugs listed as contraindicated under interactions. After stopping it wait 14 days before pethidine or another MAO inhibitor.",
            "Do not give it in albinism, retinal degeneration, uveitis or severe diabetic retinopathy (UK label).",
        ],
    cautions=[
            "Tell the anaesthetist before surgery.",
            "Take care in psychosis.",
        ],
    admin=[
            "Give it with or without food.",
            "Reduce it to 50 mg for 1 week before stopping.",
        ], monitor=[
            "Check blood pressure.",
            "Watch for dyskinesia, because the levodopa dose may need lowering.",
            "Check the eyes if there is retinal disease.",
        ],
    refs=["r7_xadago"])

add("cannabidiol", "Cannabidiol (purified, oral)", "Antiseizure medicine (cannabinoid)",
    [("Bioavailability", "Low; 4 to 5 times higher with a fatty meal"), ("Protein binding", "Over 94%"), ("Metabolism", "Liver, CYP2C19 and CYP3A4"), ("Half-life", "56 to 61 h")],
    ["epilepsy-asm"],
    summary="This is pharmaceutical-grade cannabidiol for Lennox-Gastaut syndrome, Dravet syndrome and tuberous sclerosis. Shop-bought CBD oil is no substitute, because its content varies. Liver tests and the clobazam level need watching.",
    adult=[D("Lennox-Gastaut or Dravet syndrome", ("Oral solution", ["Start 2.5 mg/kg twice daily", "After 1 week: 5 mg/kg twice daily", "If needed and tolerated: up to 10 mg/kg twice daily"])),
           D("Tuberous sclerosis complex", ("Oral solution", ["Start 2.5 mg/kg twice daily", "Increase each week by 2.5 mg/kg twice daily", "Target 12.5 mg/kg twice daily"]))],
    paeds=[D("Same syndromes, from age 1 (US) or 2 (UK)", ("Oral solution", ["Same mg/kg doses as adults"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "In moderate impairment start at 1.25 mg/kg twice daily and use about half the usual doses.",
            "In severe impairment start at 0.5 mg/kg twice daily and use about one fifth of the usual doses.",
        ],
    pregnancy=[
            "There are few human data, so plan treatment with a specialist.",
        ], lactation=[
            "It is not known whether it is safe in breastfeeding. Weigh the benefit against the risk.",
        ],
    moa="It reduces neuronal excitability through several targets, including GPR55 and TRPV1. It does not act on CB1 receptors, so it causes no high.",
    adverse={"common": [
                "Sleepiness and fatigue are common.",
                "Poor appetite, diarrhoea and weight loss may occur.",
                "A rash may appear.",
            ], "serious": [
                "Liver enzymes can rise, mostly with valproate or at high doses.",
                "Heavy sedation can occur with clobazam.",
                "Pneumonia has been reported.",
                "Suicidal thoughts can occur, as with all antiseizure medicines.",
            ]},
    interactions=[
            "The active metabolite of clobazam rises about threefold. Lower the clobazam dose if the patient is drowsy.",
            "With valproate, liver enzymes rise more often.",
            "It raises the levels of everolimus, sirolimus, tacrolimus, phenytoin and diazepam.",
            "Rifampicin and other strong enzyme inducers lower its level.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to cannabidiol or sesame oil.",
        ], cautions=[
            "Take care if liver enzymes are already raised at baseline.",
            "Alcohol and other sedatives add to the sleepiness.",
        ],
    admin=[
            "The solution is 100 mg/mL, so measure it with the oral syringe supplied.",
            "Take it the same way with food every time, because food changes its absorption.",
            "Withdraw it gradually.",
        ],
    monitor=[
            "Check ALT, AST and bilirubin before starting, then at 1, 3 and 6 months.",
            "Repeat them within a month of any change in its dose or in valproate.",
            "Follow weight and sedation.",
        ],
    refs=["r7_epidiolex"], check=["Liver-impairment doses follow the US label table but were not re-read on 25 December 2026"])

add("zolmitriptan", "Zolmitriptan", "Triptan (5-HT1B/1D agonist)",
    [("Bioavailability", "About 40%"), ("Onset", "Nasal spray about 15 min; tablet about 45 min"), ("Metabolism", "Liver, CYP1A2 then MAO-A, to an active metabolite"), ("Half-life", "About 3 h")],
    ["headache-prevention", "acute-migraine"],
    summary="Zolmitriptan is a triptan with a nasal spray, which helps when vomiting makes tablets useless. The spray is also used for cluster headache attacks when injected sumatriptan is not possible.",
    adult=[D("Acute migraine", ("Oral", ["2.5 mg (or 1.25 mg); repeat after 2 hours if needed", "Maximum 5 mg per dose and 10 mg in 24 hours"]), ("Nasal spray", ["2.5 mg in one nostril; repeat after 2 hours if needed", "Maximum 5 mg per dose and 10 mg in 24 hours"])),
           D("Cluster headache attack (off-label in the US)", ("Nasal spray", ["5 mg at the start of the attack; stay within 10 mg in 24 hours"]))],
    paeds=[D("Acute migraine, age 12 and over (US label)", ("Nasal spray", ["2.5 mg; maximum 5 mg per dose and 10 mg in 24 hours"]))],
    paeds_note="Tablets are not established under 18.",
    renal=[
            "No dose change is needed. Take care if CrCl is under 15 mL/min.",
        ], hepatic=[
            "In moderate or severe impairment give 1.25 mg by mouth, and not above 5 mg/day in severe disease.",
            "The nasal spray is not recommended.",
        ],
    pregnancy=[
            "There is less evidence than for sumatriptan, which is preferred.",
        ], lactation=["Sumatriptan is preferred"],
    moa="It stimulates 5-HT1B and 5-HT1D receptors. This narrows dilated cranial vessels and blocks CGRP release from trigeminal nerves.",
    adverse={"common": [
                "The spray may leave an odd taste.",
                "Tingling, dizziness and sleepiness may occur.",
                "The neck, throat or chest may feel tight.",
            ], "serious": [
                "Coronary spasm and myocardial infarction can occur.",
                "Stroke can occur.",
                "The bowel can become ischaemic.",
                "Serotonin syndrome can occur.",
                "Overuse can cause medication-overuse headache.",
            ]},
    interactions=[
            "Another triptan or an ergot within 24 hours is contraindicated.",
            "An MAO-A inhibitor within 2 weeks is contraindicated.",
            "With cimetidine the maximum is 2.5 mg per dose and 5 mg/day.",
            "With SSRIs and SNRIs watch for serotonin syndrome.",
        ],
    contra=[
            "Do not give it in coronary disease or vasospasm.",
            "Do not give it after a stroke or TIA, or in hemiplegic or basilar migraine.",
            "Do not give it in peripheral vascular or ischaemic bowel disease.",
            "Do not give it in uncontrolled hypertension.",
            "Do not give it in arrhythmia with an accessory pathway.",
        ],
    cautions=[
            "If there are several cardiovascular risk factors, assess the heart first.",
        ], admin=[
            "Take it early in the headache, not during aura alone.",
            "Do not prime the nasal device, because each one holds one dose.",
        ],
    monitor=[
            "Keep use to fewer than 10 days a month.",
            "Ask about chest symptoms after the first dose.",
        ], refs=["r7_zomig", "p4_ean_cluster"],
    check=["The nasal dose for cluster headache comes from trials and guideline practice. The US label states it is not established"])

add("betahistine", "Betahistine", "Histamine analogue (vestibular)",
    [("Absorption", "Rapid; broken down almost completely to 2-pyridylacetic acid"), ("Excretion", "Urine, about 85% as the metabolite"), ("Half-life", "About 3.5 h (metabolite)")],
    [],
    summary="Betahistine is widely prescribed for vertigo in India and Europe, but it is licensed only for Meniere's syndrome. In the largest trial it was no better than placebo for the number of attacks.",
    adult=[D("Meniere's syndrome: vertigo, tinnitus, hearing loss", ("Oral", ["Start 16 mg three times daily with food", "Maintenance 24 to 48 mg/day in divided doses; maximum 48 mg/day"]))],
    paeds_note="It is not recommended under 18.",
    renal=[
            "There is no set change.",
        ], hepatic=[
            "There is no set change.",
        ],
    pregnancy=[
            "Avoid it unless it is clearly needed, because there are few data.",
        ], lactation=[
            "It is not known whether it enters milk. Weigh the benefit against the risk.",
        ],
    moa="It is a weak H1 agonist and a stronger H3 antagonist. It is thought to raise blood flow in the inner ear and help vestibular compensation.",
    adverse={"common": [
                "Nausea and indigestion may occur.",
                "Headache may occur.",
            ], "serious": [
                "Hypersensitivity can occur, including anaphylaxis.",
                "In asthma bronchospasm can occur.",
            ]},
    interactions=[
            "Antihistamines and betahistine may cancel each other out.",
            "MAO inhibitors, including selegiline, raise its level.",
        ],
    contra=[
            "Do not give it in phaeochromocytoma.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care in asthma.",
            "Take care in present or past peptic ulcer.",
            "In vertigo with new headache, unsteady gait or focal signs exclude posterior fossa stroke first.",
        ],
    admin=[
            "Take it with or after food.",
        ], monitor=[
            "Review it after a few months, and stop it if there is no benefit.",
        ],
    refs=["r7_betahistine", "r7_bemed"])

add("oxybutynin", "Oxybutynin", "Antimuscarinic (bladder)",
    [("Bioavailability", "About 6% (large first-pass effect)"), ("Metabolism", "Liver and gut wall, CYP3A4, to an active metabolite"), ("Half-life", "2 to 3 h; extended release about 13 h")],
    [],
    summary="Oxybutynin calms an overactive bladder, including neurogenic detrusor overactivity after spinal cord injury, multiple sclerosis or spina bifida. It crosses into the brain and can worsen memory, so older people need care.",
    adult=[D("Overactive or neurogenic bladder", ("Oral, immediate release", ["5 mg two or three times daily; maximum 5 mg four times daily", "Frail or older people: start 2.5 mg twice daily"]), ("Oral, extended release", ["5 to 10 mg once daily; adjust weekly by 5 mg", "Maximum 30 mg/day (US label)"]))],
    paeds=[D("Neurogenic detrusor overactivity (for example spina bifida)", ("Oral, immediate release, over 5 years", ["5 mg twice daily; maximum 5 mg three times daily"]), ("Oral, extended release, 6 years and over", ["5 mg once daily; maximum 20 mg/day"]))],
    renal=[
            "There is no set change. Use it with care.",
        ], hepatic=[
            "There is no set change. Use it with care.",
        ],
    pregnancy=[
            "There are few data, so avoid it unless it is needed.",
        ], lactation=[
            "It is not known whether it enters milk. It may reduce the milk supply.",
        ],
    moa="It blocks M3 muscarinic receptors on the bladder muscle and also relaxes it directly. The bladder then fills to a larger volume at lower pressure.",
    adverse={"common": [
                "Dry mouth and constipation are common.",
                "Vision may blur.",
                "Dizziness and sleepiness may occur.",
            ], "serious": [
                "Urine can be retained.",
                "Confusion, hallucinations and memory loss can occur.",
                "Reduced sweating can lead to heat stroke.",
                "Acute angle-closure glaucoma can occur.",
                "Angioedema can occur.",
            ]},
    interactions=[
            "Amitriptyline, trihexyphenidyl and other anticholinergics add to its effects.",
            "Cholinesterase inhibitors for dementia and oxybutynin oppose each other.",
            "Azoles and macrolides raise its level.",
        ],
    contra=[
            "Do not give it in urinary retention that is not managed by catheter.",
            "Do not give it in gastric retention or bowel obstruction.",
            "Do not give it in uncontrolled angle-closure glaucoma.",
            "Do not give it in myasthenia gravis (UK label).",
        ],
    cautions=[
            "Take care in dementia or Parkinson's disease.",
            "In spinal injury at T6 or above a full bladder can trigger dysreflexia, so confirm that it empties.",
        ],
    admin=[
            "Swallow extended-release tablets whole.",
            "It is often combined with clean intermittent catheterisation.",
        ],
    monitor=[
            "Measure the residual volume before and after starting.",
            "Ask about the bowels, and check cognition.",
            "In neurogenic bladder do urodynamics and a kidney ultrasound.",
        ], refs=["r7_oxybutynin"])

# ------------------------------------------------------------------ neurosurgery, neuro-oncology and spine
add("vincristine", "Vincristine", "Vinca alkaloid (chemotherapy)",
    [("CSF entry", "Poor"), ("Metabolism", "Liver, CYP3A4 and CYP3A5"), ("Excretion", "Bile, about 80%"), ("Half-life", "About 85 h (terminal)")],
    ["neuro-oncology"],
    summary="Vincristine is part of PCV chemotherapy for oligodendroglioma and of regimens for children's brain tumours. Neuropathy limits its dose. If it is given into the CSF by mistake, it is almost always fatal.",
    adult=[D("Cancer regimens, general (label)", ("IV only", ["1.4 mg/m² once a week; usually capped at 2 mg per dose"])),
           D("PCV for oligodendroglioma, with radiotherapy", ("IV only", ["1.4 mg/m² (maximum 2 mg) on days 8 and 29 of a 6-week cycle, as the protocol sets"]))],
    paeds=[D("Cancer regimens, general (label)", ("IV only", ["Over 10 kg: 1.5 to 2 mg/m² once a week, usually capped at 2 mg", "10 kg or less: 0.05 mg/kg once a week"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "When direct bilirubin is above 3 mg/dL (51 micromol/L) halve the dose.",
        ],
    pregnancy=[
            "It can harm the fetus, so use effective contraception.",
        ], lactation=[
            "Do not breastfeed.",
        ],
    moa="It binds tubulin and stops microtubules forming, which halts cell division. The same effect on axons causes neuropathy.",
    adverse={"common": [
                "Peripheral neuropathy causes tingling, lost ankle jerks and foot drop.",
                "Constipation and jaw pain may occur.",
                "Hair may fall out.",
            ], "serious": [
                "Paralytic ileus can occur.",
                "A cranial nerve or the vocal cords can be paralysed.",
                "SIADH and hyponatraemia can cause seizures.",
                "Tissue dies if it leaks from the vein.",
                "In children veno-occlusive disease of the liver can occur.",
            ]},
    interactions=[
            "Avoid itraconazole, voriconazole and posaconazole, which make it severely toxic to nerves.",
            "Phenytoin and carbamazepine lower its level, and it can lower phenytoin.",
        ],
    contra=[
            "Do not give it into the CSF or by any route other than IV.",
            "Do not give it in demyelinating Charcot-Marie-Tooth disease.",
        ], cautions=[
            "Take care in existing neuropathy or with other neurotoxic drugs.",
            "Take care when the radiation field includes the liver.",
        ],
    boxed=[
            "It is for IV use only and is fatal by any other route.",
            "Leakage causes severe tissue damage, so confirm that the cannula is in the vein.",
        ],
    admin=[
            "Dilute it in a small infusion bag, never a syringe, to prevent an intrathecal error.",
            "Keep it apart in time and place from intrathecal drugs.",
            "If it leaks, stop, aspirate, and use a warm compress and hyaluronidase.",
        ],
    monitor=[
            "Before each dose check for neuropathy and ask about the bowels.",
            "Check sodium, the blood count and bilirubin.",
        ], refs=["r7_vincristine", "p4_eano_glioma"],
    check=["The PCV timing and the 2 mg cap come from trial protocols: use your oncology unit's schedule"])

add("everolimus", "Everolimus", "mTOR inhibitor",
    [("Time to peak", "1 to 2 h"), ("Protein binding", "About 74%"), ("Metabolism", "Liver, CYP3A4 and P-gp"), ("Half-life", "About 30 h")],
    ["epilepsy-asm"],
    summary="Everolimus shrinks subependymal giant cell astrocytoma and reduces focal seizures in tuberous sclerosis, guided by blood level. It slows wound healing, so stop it around surgery. Antiseizure drugs that induce enzymes cut its level sharply.",
    adult=[D("SEGA in tuberous sclerosis, not suitable for curative resection", ("Oral", ["Start 4.5 mg/m² once daily", "Adjust to a trough of 5 to 15 ng/mL"])),
           D("Focal seizures in tuberous sclerosis, add-on", ("Oral, tablets for suspension", ["Start 5 mg/m² once daily", "Adjust to a trough of 5 to 15 ng/mL"])),
           D("Kidney angiomyolipoma, and some breast, kidney and neuroendocrine cancers", ("Oral", ["10 mg once daily"]))],
    paeds=[D("Tuberous sclerosis: SEGA from age 1, seizures from age 2", ("Oral", ["Same mg/m² doses and trough as adults"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "For SEGA or seizures in severe impairment start with 2.5 mg/m².",
            "For cancer or angiomyolipoma lower the dose by severity.",
        ],
    pregnancy=[
            "It can harm the fetus. Use contraception during treatment and for 8 weeks after.",
        ], lactation=[
            "Do not breastfeed until 2 weeks after stopping.",
        ],
    moa="It blocks mTORC1, which is overactive when TSC1 or TSC2 is lost. This slows cell growth and abnormal excitability.",
    adverse={"common": [
                "Mouth ulcers are common.",
                "Infections and fever may occur.",
                "Diarrhoea, rash and tiredness may occur.",
            ], "serious": [
                "Pneumonitis without infection can occur.",
                "Serious infection can occur.",
                "Kidney failure and proteinuria can occur.",
                "Wounds can heal poorly.",
                "Glucose and lipids can rise.",
                "Blood counts can fall.",
                "Angioedema can occur, more often with ACE inhibitors.",
            ]},
    interactions=[
            "With phenytoin, carbamazepine, phenobarbital or rifampicin it may need double the dose. Check the trough again.",
            "Azoles, macrolides, verapamil and cannabidiol raise its level.",
            "Avoid live vaccines.",
        ],
    contra=[
            "Do not give it after hypersensitivity to everolimus, sirolimus or temsirolimus.",
        ], cautions=[
            "Take care in active infection, including hepatitis B.",
            "Before surgery follow the advice under how to give it.",
        ],
    admin=[
            "Take it at the same time daily, always with or always without food.",
            "Never mix the two tablet forms to make up a dose.",
            "Stop it at least 1 week before planned surgery. After major surgery wait at least 2 weeks and until the wound has healed.",
        ],
    monitor=[
            "Check the trough 1 to 2 weeks after starting or after any change in dose, form or interacting drug.",
            "Check the blood count, creatinine, urine protein, glucose and lipids.",
            "Ask about new cough or breathlessness.",
            "Follow SEGA size with MRI.",
        ],
    refs=["r7_afinitor"], check=["Severe liver impairment dose and the surgery intervals were not re-read on 25 December 2026"])

add("zoledronic-acid", "Zoledronic acid", "Bisphosphonate (IV)",
    [("Onset", "Calcium falls within 1 to 2 days, lowest at 4 to 7 days"), ("Excretion", "Kidney, unchanged"), ("Half-life", "Leaves blood in hours; stays in bone for years")],
    ["spinal-emergencies"],
    summary="Zoledronic acid reduces fractures and bone pain from spinal metastases and myeloma. It also treats osteoporosis and high calcium in cancer. Check the kidneys, calcium and teeth first.",
    adult=[D("Bone metastases or myeloma", ("IV infusion", ["4 mg over at least 15 minutes, every 3 to 4 weeks", "Add calcium 500 mg and vitamin D 400 units daily"])),
           D("High calcium in cancer (corrected 12 mg/dL or more)", ("IV infusion", ["Rehydrate first, then 4 mg once over at least 15 minutes", "Repeat after at least 7 days if needed"])),
           D("Osteoporosis (separate 5 mg product)", ("IV infusion", ["5 mg once a year over at least 15 minutes"]))],
    paeds_note="It is not established in children. Only specialists should use it.",
    renal=[
            "For metastases or myeloma give 3.5 mg at CrCl 50 to 60 mL/min, 3.3 mg at 40 to 49 mL/min and 3 mg at 30 to 39 mL/min.",
            "CrCl under 30 mL/min: not recommended",
            "The osteoporosis product is contraindicated if CrCl is under 35 mL/min.",
        ], hepatic=[
            "There is no set change.",
        ],
    pregnancy=[
            "It can harm the fetus, and it stays in bone for years.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It sticks to bone and blocks farnesyl pyrophosphate synthase in osteoclasts, which stops them breaking down bone.",
    adverse={"common": [
                "Fever, aches and a flu-like illness may last up to 3 days, mostly after the first dose.",
                "Bone pain and nausea may occur.",
                "Phosphate or calcium may fall.",
            ], "serious": [
                "The kidney can be injured, more so if it is infused too fast.",
                "Osteonecrosis of the jaw can occur.",
                "Calcium can fall severely and cause seizures or arrhythmia.",
                "The thigh bone can break in an atypical way.",
            ]},
    interactions=[
            "Aminoglycosides and loop diuretics add to low calcium.",
            "NSAIDs, contrast and other drugs that harm the kidney add to kidney injury.",
        ],
    contra=[
            "Do not give it after hypersensitivity to any bisphosphonate.",
            "Do not give the osteoporosis product until low calcium is corrected.",
        ], cautions=[
            "Avoid dental surgery during treatment.",
            "Take care in dehydration.",
            "Take care in aspirin-sensitive asthma.",
        ],
    admin=[
            "Never infuse it faster than 15 minutes.",
            "Do not mix it with fluids that contain calcium, such as Ringer's lactate.",
            "Paracetamol helps the flu-like reaction.",
        ],
    monitor=[
            "Check creatinine before every dose.",
            "Check calcium, phosphate and magnesium.",
            "Have the teeth checked before starting.",
        ], refs=["r7_zoledronic"],
    check=["The kidney dose table and the 5 mg osteoporosis dose were not re-read on 25 December 2026"])

# ------------------------------------------------------------------ neurocritical care and neurointervention
add("eptifibatide", "Eptifibatide", "Glycoprotein IIb/IIIa inhibitor",
    [("Onset", "Within 15 min"), ("Excretion", "Kidney, mostly"), ("Half-life", "About 2.5 h"), ("Offset", "Platelets recover in about 4 to 8 h")],
    ["inr-anaes"],
    summary="Eptifibatide is a short-acting IV platelet blocker licensed for coronary disease. Neurointervention teams use it off-label when a clot forms on a stent or coil during a procedure. Its label excludes recent stroke, so this is a specialist decision.",
    adult=[D("Coronary intervention (label)", ("IV", ["180 micrograms/kg bolus, then 2 micrograms/kg/min", "Second 180 micrograms/kg bolus 10 minutes after the first"])),
           D("Acute coronary syndrome (label)", ("IV", ["180 micrograms/kg bolus, then 2 micrograms/kg/min for up to 72 hours"])),
           D("Clot during neurointervention (off-label)", ("IV or intra-arterial", ["No agreed dose: follow your unit's protocol, after excluding haemorrhage"]))],
    paeds_note="It is not established in children.",
    renal=[
            "CrCl under 50 mL/min: same bolus, infusion 1 microgram/kg/min",
            "It is contraindicated on dialysis.",
        ], hepatic=[
            "There is no set change.",
        ],
    pregnancy=[
            "There are few data, so use it only if needed.",
        ], lactation=[
            "It is not known whether it enters milk, so use it with care.",
        ],
    moa="It reversibly blocks the platelet IIb/IIIa receptor, the final step that links platelets through fibrinogen.",
    adverse={"common": [
                "The puncture site may bleed.",
                "Blood pressure may fall.",
            ], "serious": [
                "Intracranial haemorrhage can occur.",
                "Other major bleeding can occur.",
                "Platelets can fall suddenly and severely.",
                "Anaphylaxis can occur.",
            ]},
    interactions=[
            "Thrombolytics, heparin and other antiplatelets add to bleeding.",
            "It is contraindicated with tirofiban or another IIb/IIIa blocker.",
        ],
    contra=[
            "Do not give it within 30 days of a stroke, or after any haemorrhagic stroke.",
            "Do not give it during active bleeding or within 30 days of it.",
            "Do not give it within 6 weeks of major surgery.",
            "Do not give it when blood pressure stays above 200/110 mmHg despite treatment.",
            "Do not give it to a patient on dialysis.",
        ], cautions=[
            "Take care when platelets are under 100,000/mm³.",
        ],
    admin=[
            "The bolus vial is 2 mg/mL. The infusion vial is usually 0.75 mg/mL.",
            "Over 121 kg the label maximum is a 22.6 mg bolus and 15 mg/h.",
        ],
    monitor=[
            "Check platelets at 4 to 6 hours, then every day.",
            "Examine the nervous system and the puncture site, and check haemoglobin.",
            "If bleeding occurs, stop the infusion. Give platelets if it is severe.",
        ], refs=["r7_eptifibatide"],
    check=["The maximum doses above 121 kg and the 4 to 6 hour platelet check were not re-read on 25 December 2026"])

add("bivalirudin", "Bivalirudin", "Direct thrombin inhibitor (IV)",
    [("Onset", "Immediate"), ("Metabolism", "Split by thrombin and other enzymes; about 20% by kidney"), ("Half-life", "25 min; 57 min in severe kidney disease; 3.5 h on dialysis")],
    [],
    summary="Bivalirudin is a very short-acting anticoagulant for coronary intervention, including in heparin-induced thrombocytopenia (HIT). It depends less on the liver than argatroban. There is no antidote.",
    adult=[D("Coronary intervention, with or without HIT (label)", ("IV", ["0.75 mg/kg bolus, then 1.75 mg/kg/h for the procedure", "Check ACT after 5 minutes; extra 0.3 mg/kg if needed"])),
           D("HIT without a procedure (off-label)", ("IV infusion", ["About 0.15 mg/kg/h with no bolus, adjusted to 1.5 to 2.5 times the baseline aPTT", "Lower in kidney impairment; ask haematology"]))],
    paeds_note="It is not established in children.",
    renal=[
            "During a procedure, bolus unchanged: CrCl under 30 mL/min 1 mg/kg/h; dialysis 0.25 mg/kg/h",
            "Check the ACT.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "There are few data, so use it only if needed.",
        ], lactation=[
            "It is not known whether it enters milk, so use it with care.",
        ],
    moa="It binds thrombin directly at two sites, including thrombin already in a clot, without needing antithrombin.",
    adverse={"common": [
                "Bleeding is common.",
                "Headache and back pain may occur.",
                "Blood pressure may fall.",
            ], "serious": [
                "Major or intracranial bleeding can occur.",
                "A stent can clot soon after it is stopped.",
                "Hypersensitivity can occur.",
            ]},
    interactions=[
            "Heparin, warfarin, thrombolytics and IIb/IIIa blockers add to bleeding.",
            "It raises the INR, so take care when moving to warfarin.",
        ],
    contra=[
            "Do not give it during active major bleeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care after recent brain or spinal surgery or haemorrhage.",
            "Blood that stands still in a circuit can clot, because the drug breaks down there.",
        ],
    admin=[
            "The usual strength after dilution is 5 mg/mL.",
            "Do not mix it with other drugs, including alteplase and vancomycin.",
        ],
    monitor=[
            "Follow the ACT in procedures and the aPTT in HIT.",
            "Check haemoglobin, platelets and creatinine.",
        ], refs=["r7_bivalirudin"],
    check=["The dose for HIT without a procedure, and the exact infusion rates in kidney impairment, were not re-read on 25 December 2026. Current labels say to reduce the infusion"])

add("tocilizumab", "Tocilizumab", "Interleukin-6 receptor antibody",
    [("Route", "IV or subcutaneous"), ("Metabolism", "Broken down as a protein"), ("Half-life", "Up to 18 to 19 days at steady state in giant cell arteritis")],
    ["status-refractory"],
    summary="Tocilizumab blocks interleukin-6. It spares steroids in giant cell arteritis and treats cytokine release syndrome after CAR-T therapy. It is a second-line option in new-onset refractory status epilepticus. It hides the CRP rise and fever of infection.",
    adult=[D("Giant cell arteritis, with a tapering steroid", ("SC", ["162 mg once a week (every other week for some)"]), ("IV", ["6 mg/kg every 4 weeks; maximum 600 mg"])),
           D("Cytokine release syndrome", ("IV", ["30 kg or more: 8 mg/kg over 1 hour; maximum 800 mg", "Up to 3 more doses, at least 8 hours apart"])),
           D("Rheumatoid arthritis", ("IV", ["4 mg/kg every 4 weeks, then 8 mg/kg if needed; maximum 800 mg"]), ("SC", ["Under 100 kg: 162 mg every other week, then weekly if needed", "100 kg or more: 162 mg weekly"])),
           D("NORSE or FIRES, or NMOSD (off-label)", ("IV", ["Specialist decision; no agreed dose for NORSE"]))],
    paeds=[D("Cytokine release syndrome, age 2 and over", ("IV", ["Under 30 kg: 12 mg/kg", "30 kg or more: 8 mg/kg; maximum 800 mg"]))],
    renal=[
            "No change is needed in mild or moderate impairment. It has not been studied in severe impairment.",
        ], hepatic=[
            "It is not recommended in active liver disease.",
        ],
    pregnancy=[
            "Data are limited, so use it only if needed.",
        ], lactation=[
            "Data are limited. Weigh the benefit against the risk.",
        ],
    moa="It blocks both the soluble and membrane forms of the interleukin-6 receptor, which damps inflammation.",
    adverse={"common": [
                "Colds and headache are common.",
                "Blood pressure and cholesterol may rise.",
                "Liver enzymes may rise.",
            ], "serious": [
                "Serious infection can occur, including tuberculosis.",
                "The bowel can perforate.",
                "The liver can be injured.",
                "Neutrophils or platelets can fall.",
                "Anaphylaxis can occur.",
            ]},
    interactions=[
            "As inflammation settles, CYP enzymes recover. Levels of warfarin, ciclosporin and similar drugs may then fall.",
            "Avoid live vaccines.",
            "Avoid other biologics.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it in active severe infection (UK label).",
        ], cautions=[
            "In diverticulitis or with steroids the bowel may perforate.",
            "Do not start it with neutrophils under 2000/mm³, platelets under 100,000/mm³, or ALT or AST above 1.5 times normal. These limits are not applied to cytokine release.",
        ],
    boxed=[
            "Serious infections, including tuberculosis, can occur and are sometimes fatal. Test for and treat latent TB first.",
        ],
    admin=[
            "Infuse it IV over 1 hour, never as a bolus.",
            "For cytokine release syndrome use only the IV route.",
        ],
    monitor=[
            "Check neutrophils, platelets and liver tests every 4 to 8 weeks at first.",
            "Check lipids.",
            "Look for infection by examination and cultures, because CRP is unreliable.",
        ], refs=["r7_actemra", "p4_norse2022"],
    check=["In brain toxicity after CAR-T therapy (ICANS) without cytokine release, steroids are preferred to tocilizumab: follow your haematology protocol"])

add("olanzapine", "Olanzapine", "Atypical antipsychotic",
    [("Bioavailability", "About 60%"), ("Protein binding", "About 93%"), ("Metabolism", "Liver, CYP1A2 and conjugation"), ("Half-life", "About 30 h (21 to 54 h)")],
    ["delirium"],
    summary="Olanzapine is an antipsychotic for schizophrenia, mania and acute agitation, and an effective add-on against sickness from chemotherapy. In delirium it is used off-label at low doses for a short time. Avoid it in Parkinson's disease.",
    adult=[D("Schizophrenia", ("Oral", ["5 to 10 mg once daily; target 10 mg/day within days", "Maximum 20 mg/day"])),
           D("Mania in bipolar I disorder", ("Oral", ["10 to 15 mg once daily (10 mg with lithium or valproate); maximum 20 mg/day"])),
           D("Acute agitation in schizophrenia or mania", ("IM", ["10 mg (5 to 7.5 mg if frail); up to 3 doses, 2 to 4 hours apart", "Check for low blood pressure before each repeat"])),
           D("Distressing agitation in delirium (off-label)", ("Oral", ["2.5 to 5 mg once daily, for days, not weeks"]))],
    paeds=[D("Schizophrenia or mania, age 13 to 17 (US label)", ("Oral", ["Start 2.5 to 5 mg once daily; target 10 mg/day"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "Start with 5 mg, and increase it with care.",
        ],
    pregnancy=[
            "It is used when needed. Watch for diabetes, and for withdrawal or movement signs in the newborn.",
        ], lactation=[
            "Low levels enter milk. Monitor the infant.",
        ],
    moa="It blocks dopamine D2, serotonin 5-HT2A and 5-HT3, histamine and muscarinic receptors.",
    adverse={"common": [
                "Weight gain is common.",
                "Sleepiness is common.",
                "Dry mouth and constipation may occur.",
                "Dizziness may occur.",
            ], "serious": [
                "Diabetes and ketoacidosis can occur.",
                "Neuroleptic malignant syndrome can occur.",
                "Older people with dementia can have a stroke.",
                "Tardive dyskinesia can occur.",
                "DRESS can occur.",
                "Seizures can occur.",
            ]},
    interactions=[
            "Do not give the IM form with an injected benzodiazepine. The heart and breathing have stopped with this combination.",
            "Carbamazepine and smoking lower its level.",
            "Fluvoxamine raises its level.",
            "It opposes levodopa and dopamine agonists.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it when there is a risk of narrow-angle glaucoma (UK label).",
        ], cautions=[
            "In Parkinson's disease or Lewy body dementia it worsens movement and hallucinations.",
            "Take care after seizures or when the threshold is low.",
            "Take care in diabetes.",
        ],
    boxed=[
            "Deaths are more frequent in older people with dementia-related psychosis.",
        ],
    admin=[
            "Disintegrating tablets help when the patient cannot swallow or may not take tablets.",
            "The long-acting injection is a separate product with its own risk of sedation.",
        ],
    monitor=[
            "Check weight, glucose and lipids.",
            "After IM doses check blood pressure.",
            "Watch movement, temperature and rigidity.",
        ], refs=["r7_zyprexa", "op_padis"],
    check=["The delirium dose is common practice, not a label dose"])

add("teicoplanin", "Teicoplanin", "Glycopeptide antibiotic",
    [("CSF entry", "Poor"), ("Protein binding", "About 90%"), ("Excretion", "Kidney, unchanged"), ("Half-life", "About 100 to 170 h")],
    [],
    summary="Teicoplanin is a long-acting alternative to vancomycin for MRSA and other Gram-positive infection, given once daily after loading. It is good for spinal and bone infection. It reaches CSF poorly, so it is not a meningitis drug.",
    adult=[D("Skin, chest or complicated urinary infection", ("IV or IM", ["Loading: 6 mg/kg (about 400 mg) every 12 hours for 3 doses", "Then 6 mg/kg once daily"])),
           D("Bone, joint or spinal infection, endocarditis", ("IV", ["Loading: 12 mg/kg (about 800 mg) every 12 hours for 3 to 5 doses", "Then 12 mg/kg once daily"])),
           D("C. difficile infection (UK label)", ("Oral", ["100 to 200 mg twice daily for 7 to 14 days"]))],
    paeds=[D("Gram-positive infection, over 2 months to 12 years", ("IV", ["Loading: 10 mg/kg every 12 hours for 3 doses", "Then 6 to 10 mg/kg once daily"])),
           D("Gram-positive infection, up to 2 months", ("IV infusion", ["16 mg/kg once, then 8 mg/kg once daily"]))],
    renal=[
            "No change is needed until day 4.",
            "Then CrCl 30 to 80 mL/min: half the daily dose, or the full dose every 2 days",
            "CrCl under 30 mL/min or dialysis: one third, or the full dose every 3 days",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Use it only if it is clearly needed. It may affect the inner ear or kidney of the fetus.",
        ], lactation=[
            "It is not known whether it enters milk. Weigh the benefit against the risk.",
        ],
    moa="It binds the D-Ala-D-Ala end of the building blocks of the cell wall, which stops Gram-positive bacteria forming a wall.",
    adverse={"common": [
                "Rash and itching may occur.",
                "Fever and pain at the injection site may occur.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "Platelets can fall, mostly with high doses.",
                "The kidney can be injured.",
                "Hearing can be lost.",
                "Severe skin reactions can occur.",
            ]},
    interactions=[
            "Aminoglycosides, amphotericin and loop diuretics add to damage to the kidney or ear.",
        ],
    contra=[
            "Do not give it after hypersensitivity to teicoplanin.",
        ], cautions=[
            "A patient with vancomycin allergy may react to it. Past flushing alone is not a bar.",
        ],
    admin=[
            "Give a slow IV injection over 3 to 5 minutes, or a 30-minute infusion.",
            "In newborns only infuse it.",
            "Do not give it into the ventricle, because seizures have been reported.",
        ],
    monitor=[
            "After loading check the trough by immunoassay. Aim for at least 15 mg/L, for 20 mg/L or more in bone infection, and for 30 mg/L or more in endocarditis.",
            "In long courses check the trough every week.",
            "Check creatinine, the blood count and hearing.",
        ],
    refs=["r7_teicoplanin"], check=["Target troughs depend on the assay: HPLC targets are lower than immunoassay targets, so ask your laboratory", "The kidney schedule and oral dose were not re-read on 25 December 2026"])

add("flucloxacillin", "Flucloxacillin", "Penicillinase-resistant penicillin",
    [("Bioavailability", "About 50 to 80%, less with food"), ("Protein binding", "About 95%"), ("Excretion", "Kidney, mostly unchanged"), ("Half-life", "About 1 h")],
    [],
    summary="Flucloxacillin is the first choice for methicillin-sensitive Staphylococcus aureus (MSSA) that makes penicillinase, including in spinal infection. Cloxacillin is the usual equivalent in India. It has no action against MRSA.",
    adult=[D("Usual infections", ("Oral", ["250 to 500 mg four times daily on an empty stomach"]), ("IV", ["250 mg to 1 g every 6 hours; double in severe infection"])),
           D("Osteomyelitis (including vertebral) or endocarditis", ("IV", ["Up to 8 g/day in 3 or 4 divided doses", "Endocarditis above 85 kg: 12 g/day in 6 doses (some labels)"])),
           D("Surgical prophylaxis", ("IV", ["1 to 2 g at induction, then 500 mg every 6 hours for up to 72 hours (label; most guidelines advise 24 hours or less)"])),
           D("MSSA brain abscess, meningitis or subdural empyema (off-label dosing)", ("IV", ["2 g every 4 hours is used in some units: ask microbiology"]))],
    paeds=[D("Usual infections, under 12 years", ("IV", ["25 to 50 mg/kg/day in 3 or 4 doses", "Severe infection: higher doses with specialist advice"]))],
    renal=["CrCl under 10 mL/min: lower the dose or give every 8 to 12 hours"], hepatic=[
            "There is no set change. Avoid it if it has ever caused jaundice.",
        ],
    pregnancy=[
            "It is used in pregnancy when needed.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It blocks the cross-linking of the bacterial cell wall and resists staphylococcal penicillinase.",
    adverse={"common": [
                "Nausea and diarrhoea may occur.",
                "A rash may appear.",
                "The vein may be irritated.",
            ], "serious": [
                "Cholestatic jaundice can appear up to 2 months after stopping.",
                "Anaphylaxis can occur.",
                "The kidney can become inflamed.",
                "With paracetamol it can cause acidosis with a high anion gap.",
                "Very high doses can cause seizures.",
                "Potassium can fall.",
            ]},
    interactions=[
            "Regular paracetamol can cause pyroglutamic acidosis with it, especially in sepsis, malnutrition or kidney disease.",
            "Methotrexate is cleared more slowly.",
            "Probenecid raises its level.",
            "With warfarin the INR may fall.",
            "The voriconazole level may fall.",
        ],
    contra=[
            "Do not give it in penicillin allergy.",
            "Do not give it if flucloxacillin has caused jaundice or liver injury before.",
        ], cautions=[
            "Jaundice is more likely over 55 years or after more than 14 days.",
            "Each gram carries about 2.3 mmol of sodium.",
        ],
    admin=[
            "Take the oral form 1 hour before or 2 hours after food.",
            "Inject it IV over 3 to 4 minutes, or infuse it.",
            "Do not mix it with aminoglycosides.",
        ],
    monitor=[
            "Check liver tests in courses over 2 weeks.",
            "Check creatinine and potassium.",
            "If acidosis is unexplained, stop paracetamol and check for this cause.",
        ], refs=["r7_fluclox"],
    check=["The 2 g every 4 hours dose for brain infection is specialist practice, not a label dose", "The kidney dose was not re-read on 25 December 2026"])

# ------------------------------------------------------------------ neuro anaesthesia
add("pancuronium", "Pancuronium", "Non-depolarising neuromuscular blocker (long-acting)",
    [("Onset", "2 to 4 min"), ("Duration", "About 100 min to 25% recovery after 0.1 mg/kg"), ("Excretion", "Mostly kidney; some liver"), ("Half-life", "About 2 h; longer in kidney or liver failure")],
    [],
    summary="Pancuronium is a long-acting muscle relaxant that raises heart rate and blood pressure. Rocuronium and cisatracurium have mostly replaced it in neurosurgery, but it is still in use and is often asked about in exams.",
    adult=[D("Muscle relaxation during anaesthesia", ("IV", ["Start 0.04 to 0.1 mg/kg", "Top up with 0.01 mg/kg, guided by train-of-four"])),
           D("Tracheal intubation", ("IV", ["0.06 to 0.1 mg/kg; ready in 2 to 3 minutes", "Too slow for rapid sequence intubation"]))],
    paeds=[D("Muscle relaxation, over 1 month", ("IV", ["Same mg/kg doses as adults", "Newborns: give a 0.02 mg/kg test dose first"]))],
    renal=[
            "It lasts much longer, so avoid it or use smaller doses.",
        ], hepatic=[
            "A larger first dose may be needed, and recovery is slower.",
        ],
    pregnancy=[
            "It crosses the placenta a little. Magnesium prolongs the block.",
        ], lactation=[
            "It is unlikely to matter after a single dose.",
        ],
    moa="It competes with acetylcholine at the muscle endplate. It also blocks cardiac muscarinic receptors, which causes the fast pulse.",
    adverse={"common": [
                "The pulse and blood pressure rise.",
                "Saliva may increase.",
            ], "serious": [
                "Paralysis can remain and breathing can fail.",
                "Weakness can last after long use in the ICU, more so with steroids.",
                "Anaphylaxis can occur.",
            ]},
    interactions=[
            "Volatile anaesthetics, aminoglycosides, magnesium and lithium prolong the block.",
            "Long-term phenytoin or carbamazepine shortens the block, so larger doses are needed.",
            "Tricyclics together with halothane can cause arrhythmias.",
        ],
    contra=[
            "Do not give it after hypersensitivity to pancuronium or bromide.",
        ], cautions=[
            "Patients with myasthenia gravis or Lambert-Eaton syndrome are extremely sensitive to it.",
            "The rise in pulse and pressure is unwelcome in coronary disease, or before an aneurysm is secured.",
            "It hides seizures, so use EEG.",
        ],
    boxed=[
            "Only experienced clinicians should give it, with intubation, ventilation, oxygen and reversal at hand.",
        ],
    admin=[
            "Ampoules are 1 mg/mL or 2 mg/mL, so check the strength.",
            "Reverse it with neostigmine and glycopyrrolate. Sugammadex is not licensed for it.",
            "Always give it with sedation or anaesthesia.",
        ],
    monitor=[
            "Monitor with train-of-four, and confirm a ratio of 0.9 or more before extubation.",
            "Check heart rate, blood pressure and temperature.",
        ], refs=["r7_pancuronium"],
    check=["The kidney, liver and newborn advice was not re-read on 25 December 2026"])


DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"nusinersen": [(NEURO, [("Spinal muscular atrophy", "children and adults")])],
"risdiplam": [(NEURO, [("Spinal muscular atrophy", "all ages; oral")])],
"ofatumumab": [(NEURO, [("Relapsing multiple sclerosis", "including clinically isolated syndrome and active secondary progressive disease")]), (HAEM, [("Chronic lymphocytic leukaemia", "separate high-dose IV product; limited availability")])],
"fampridine": [(NEURO, [("Walking difficulty in multiple sclerosis", None), ("Downbeat nystagmus and episodic ataxia type 2", "off-label; specialist")])],
"lecanemab": [(NEURO, [("Early Alzheimer's disease with confirmed amyloid", "mild cognitive impairment or mild dementia")])],
"safinamide": [(NEURO, [("Parkinson's disease with wearing-off", "add-on to levodopa")])],
"cannabidiol": [(NEURO, [("Lennox-Gastaut syndrome", "UK licence: with clobazam"), ("Dravet syndrome", "UK licence: with clobazam"), ("Seizures in tuberous sclerosis complex", None)])],
"zolmitriptan": [(NEURO, [("Acute migraine, with or without aura", None), ("Cluster headache attack", "nasal spray; off-label in the US")])],
"betahistine": [("Ear, nose and throat", [("Meniere's syndrome", "vertigo, tinnitus and hearing loss")]), (NEURO, [("Other causes of peripheral vertigo", "off-label; weak evidence")])],
"oxybutynin": [("Urology", [("Overactive bladder: urgency, frequency and urge incontinence", None), ("Bedwetting with detrusor overactivity", "children; when other treatment has failed")]), (NEURO, [("Neurogenic detrusor overactivity", "spinal cord injury, multiple sclerosis, spina bifida")]), ("Dermatology", [("Excessive sweating", "off-label")])],
"vincristine": [(ONC, [("Acute leukaemia", None), ("Lymphomas", "in combination"), ("Neuroblastoma, rhabdomyosarcoma and Wilms tumour", "in combination")]), (NEURO, [("Oligodendroglioma", "in PCV, with radiotherapy"), ("Medulloblastoma and childhood low-grade glioma", "in combination")])],
"everolimus": [(NEURO, [("Subependymal giant cell astrocytoma (SEGA) in tuberous sclerosis", "when it cannot be curatively resected"), ("Focal seizures in tuberous sclerosis", "add-on")]), (ONC, [("Advanced breast, kidney and neuroendocrine cancers", "by label criteria")]), (RENAL, [("Kidney angiomyolipoma in tuberous sclerosis", None)]), ("Transplant", [("Prevention of kidney and liver rejection", "separate product and doses")])],
"zoledronic-acid": [(ONC, [("Bone metastases from solid tumours", "including spine"), ("Multiple myeloma", None), ("High calcium in cancer", None)]), (ENDO, [("Osteoporosis", "5 mg product, once a year"), ("Paget's disease of bone", "5 mg product")])],
"eptifibatide": [(CV, [("Acute coronary syndrome", None), ("Percutaneous coronary intervention", None)]), (NEURO, [("Clot during stenting, coiling or thrombectomy", "off-label; specialist decision")])],
"bivalirudin": [(CV, [("Percutaneous coronary intervention", "including patients with HIT")]), (HAEM, [("Heparin-induced thrombocytopenia without a procedure", "off-label")]), (ICU, [("Anticoagulation on ECMO", "off-label; specialist")])],
"tocilizumab": [(IMM, [("Giant cell arteritis", None), ("Rheumatoid arthritis and juvenile idiopathic arthritis", None)]), (ONC, [("Cytokine release syndrome after CAR-T therapy", None)]), (NEURO, [("New-onset refractory status epilepticus (NORSE or FIRES)", "off-label; second line"), ("Neuromyelitis optica spectrum disorder", "off-label")]), (RESP, [("Severe COVID-19", "hospital patients on steroids")])],
"olanzapine": [(PSY, [("Schizophrenia", None), ("Bipolar mania, and preventing relapse", None), ("Acute agitation", "IM")]), (ONC, [("Prevention of chemotherapy-induced nausea and vomiting", "off-label; add-on")]), (ICU, [("Distressing agitation in delirium", "off-label; short term")])],
"teicoplanin": [(INF, [("Bone and joint infection, including spinal infection", None), ("Endocarditis and bacteraemia", None), ("Skin, chest and complicated urinary infection", None), ("C. difficile infection", "by mouth; UK licence")])],
"flucloxacillin": [(INF, [("Skin and soft-tissue infection", None), ("Osteomyelitis, including vertebral", None), ("Endocarditis and bacteraemia with MSSA", None), ("Pneumonia", "adjunct when staphylococcal")]), (SURG, [("Surgical prophylaxis", "orthopaedic and cardiac")]), (NEURO, [("MSSA brain abscess, subdural empyema or meningitis", "specialist dosing")])],
"pancuronium": [("Anaesthesia", [("Long-lasting muscle relaxation for surgery", None), ("Tracheal intubation", "not rapid sequence")]), (ICU, [("Paralysis to help ventilation", "shorter-acting drugs are usually preferred")])],
}

ALERTS = {
"nusinersen": [("route", "Intrathecal only."), ("dose_unit", "Vials of 12, 28 and 50 mg belong to different regimens. Check the regimen before drawing up.")],
"risdiplam": [("pregnancy", "May harm the fetus and reduce male fertility.")],
"fampridine": [("dose_unit", "More than 10 mg twice daily, or a crushed tablet, can cause seizures.")],
"lecanemab": [("boxed", "ARIA: brain oedema and bleeding, most often in ApoE e4 homozygotes. Thrombolysis has been followed by fatal haemorrhage.")],
"vincristine": [("high_alert", "Chemotherapy is an ISMP high-alert medicine."), ("boxed", "IV only. Fatal if given intrathecally. Dispense in an infusion bag, not a syringe."), ("lasa", "vinCRIStine can be confused with vinBLAStine (ISMP), and with liposomal vincristine, which has a different dose."), ("pregnancy", "Can harm the fetus.")],
"everolimus": [("pregnancy", "Can harm the fetus.")],
"zoledronic-acid": [("dose_unit", "Two products: 4 mg (cancer) and 5 mg (osteoporosis). Never give both to one patient."), ("pregnancy", "Can harm the fetus and stays in bone for years.")],
"eptifibatide": [("high_alert", "IIb/IIIa inhibitors are ISMP high-alert medicines. The label excludes stroke within 30 days.")],
"bivalirudin": [("high_alert", "Injected anticoagulants are ISMP high-alert medicines. There is no antidote; the effect fades within hours.")],
"tocilizumab": [("boxed", "Serious infections, including tuberculosis. CRP and fever may be masked.")],
"olanzapine": [("boxed", "Increased deaths in older people with dementia-related psychosis."), ("lasa", "OLANZapine can be confused with QUEtiapine (ISMP).")],
"teicoplanin": [("route", "Not for intraventricular use: seizures reported.")],
"pancuronium": [("high_alert", "Neuromuscular blockers are ISMP high-alert medicines: the patient stops breathing. Sedate and ventilate."), ("boxed", "To be given only by clinicians experienced with paralysing drugs.")],
}

TERMS = {
"nusinersen": ["nusinersen"], "risdiplam": ["risdiplam"], "ofatumumab": ["ofatumumab"], "fampridine": ["fampridine", "dalfampridine"], "lecanemab": ["lecanemab"],
"safinamide": ["safinamide"], "cannabidiol": ["cannabidiol"], "zolmitriptan": ["zolmitriptan"], "betahistine": ["betahistine"], "oxybutynin": ["oxybutynin"],
"vincristine": ["vincristine"], "everolimus": ["everolimus"], "zoledronic-acid": ["zoledronic acid", "zoledronate"], "eptifibatide": ["eptifibatide"], "bivalirudin": ["bivalirudin"],
"tocilizumab": ["tocilizumab"], "olanzapine": ["olanzapine"], "teicoplanin": ["teicoplanin"], "flucloxacillin": ["flucloxacillin"], "pancuronium": ["pancuronium"],
}

FAMILIES = [
    ("mnd", None, ["nusinersen", "risdiplam"]), ("ms_dmt", None, ["ofatumumab", "fampridine"]), ("neurodegen", None, ["lecanemab", "safinamide"]),
    ("antiseizure", None, ["cannabidiol"]), ("migraine", None, ["zolmitriptan"]), ("supportive", None, ["betahistine", "oxybutynin", "zoledronic-acid", "eptifibatide"]),
    ("neuro_onc", None, ["vincristine", "everolimus"]), ("anticoag", None, ["bivalirudin"]), ("neuroimmunology", None, ["tocilizumab"]),
    ("mood", None, ["olanzapine"]), ("antimicrobial", None, ["teicoplanin", "flucloxacillin"]), ("nmb", None, ["pancuronium"]),
]
