# -*- coding: utf-8 -*-
"""Round 9 (v0.42): seven medicines used in Indian neurosurgical wards that had no page: cefoperazone-sulbactam, imipenem,
aztreonam, intravenous fosfomycin, conventional amphotericin B, etamsylate and citicoline.

Same layout as more_r8_classes.py. Doses were read against the cited label or review on 30 December 2026. Etamsylate has no US or
UK label, so its doses come from a formulary summary; the page says how weak the evidence is. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, HAEM, INF, OBS, SURG

SOURCES = {
    "r9_magnex": "Magnex and Magnex Forte (sulbactam and cefoperazone) for injection, prescribing information for India, Pfizer, revised June 2023.",
    "r9_imipenem": "Imipenem and cilastatin for injection, US prescribing information, Fresenius Kabi, revised March 2022 (DailyMed).",
    "r9_aztreonam": "Aztreonam for injection, US prescribing information, Hospira, revised June 2024; and Azactam label, 2007.",
    "r9_fomicyt": "Fomicyt (fosfomycin) 40 mg/mL powder for solution for infusion, UK summary of product characteristics, InfectoPharm, revised August 2024 (emc).",
    "r9_ampho_b": "Amphotericin B for injection (deoxycholate), dosing summary from the US label. Drugs.com, 2026.",
    "r9_etamsylate": "Hunt R, Hey E. Ethamsylate for the prevention of morbidity and mortality in preterm or very low birth weight infants. Cochrane Database Syst Rev. 2010;(1):CD004343.",
    "r9_etamsylate_f": "Etamsylate, formulary summary (adult doses, unwanted effects). Medication Desktop, 2020.",
    "r9_ictus": "Davalos A, Alvarez-Sabin J, Castillo J, et al. Citicoline in the treatment of acute ischaemic stroke: an international, randomised, multicentre, placebo-controlled study (ICTUS trial). Lancet. 2012;380(9839):349-357.",
    "r9_cobrit": "Zafonte RD, Bagiella E, Ansel BM, et al. Effect of citicoline on functional and cognitive status among patients with traumatic brain injury: Citicoline Brain Injury Treatment Trial (COBRIT). JAMA. 2012;308(19):1993-2000.",
    "r9_citicoline_cochrane": "Marti-Carvajal AJ, Valli C, Marti-Amarista CE, et al. Citicoline for treating people with acute ischemic stroke. Cochrane Database Syst Rev. 2020;8:CD013066.",
    "r9_grieb": "Grieb P. Neuroprotective properties of citicoline: facts, doubts and unresolved issues. CNS Drugs. 2014;28(3):185-193.",
}
META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", "")
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


add("cefoperazone-sulbactam", "Cefoperazone-sulbactam", "Third-generation cephalosporin with a beta-lactamase inhibitor",
    [("Half-life", "Cefoperazone about 1.7 h, sulbactam about 1 h"), ("Elimination", "Cefoperazone mostly in bile, sulbactam in urine")], [],
    summary="Cefoperazone-sulbactam gives broad cover for hospital-acquired Gram-negative infection, including many Pseudomonas and Acinetobacter strains. It enters CSF poorly and unpredictably, so it is not a drug for meningitis or brain abscess. Its special risk in neurosurgery is bleeding from vitamin K deficiency.",
    adult=[D("Hospital-acquired pneumonia, abdominal, urinary or soft-tissue infection", ("IV, 1:1 product", ["2 to 4 g of the combination a day, divided every 12 hours", "Severe infection: up to 8 g a day, which is 4 g of sulbactam. Do not exceed this"]), ("IV, 1:2 product", ["3 to 6 g of the combination a day, divided every 12 hours", "Severe infection: up to 12 g a day, which is 4 g of sulbactam"]))],
    paeds=[D("Moderate to severe infection", ("IV", ["1:1 product: 40 to 80 mg/kg a day of the combination, in 2 to 4 doses; serious infection up to 160 mg/kg a day", "1:2 product: 60 to 120 mg/kg a day of the combination, in 2 to 4 doses; serious infection up to 240 mg/kg a day", "First week of life: give every 12 hours"]))],
    renal=[
            "CrCl 15 to 30 mL/min: no more than 1 g of sulbactam every 12 hours",
            "CrCl under 15 mL/min: no more than 500 mg of sulbactam every 12 hours",
            "Give the dose after haemodialysis.",
        ],
    hepatic=[
            "In severe liver disease with kidney impairment give no more than 2 g of cefoperazone a day, unless levels are measured.",
        ],
    pregnancy=[
            "Both drugs cross the placenta, so use it only when it is clearly needed.",
        ], lactation=[
            "Small amounts pass into milk, so use it with caution.",
        ],
    moa="Cefoperazone blocks bacterial cell wall synthesis. Sulbactam protects it from many beta-lactamases and is itself active against Acinetobacter.",
    adverse={"common": [
                "Diarrhoea, nausea and vomiting may occur.",
                "Rash and itching may occur.",
                "Phlebitis and fever may occur.",
            ], "serious": [
                "Low vitamin K can cause bleeding, which is sometimes fatal.",
                "Anaphylaxis can occur.",
                "Clostridioides difficile colitis can follow.",
                "Neutrophils or platelets can fall.",
            ]},
    interactions=[
            "Alcohol causes flushing, sweating and a fast pulse, up to 5 days after the last dose.",
            "Warfarin and other anticoagulants add to bleeding.",
        ],
    contra=[
            "Do not give it in allergy to cefoperazone, sulbactam or any other beta-lactam.",
        ],
    cautions=[
            "The risk of bleeding is higher with poor nutrition, long courses, liver disease or recent craniotomy.",
        ],
    admin=[
            "Dissolve it in sterile water first. Ringer lactate cannot be used for this step.",
            "Infuse it over 15 to 60 minutes, or inject it over at least 3 minutes.",
        ],
    monitor=[
            "Check the prothrombin time (INR) twice a week and before any procedure.",
            "Give vitamin K if the INR rises or the patient is not eating.",
            "Check the blood count in long courses.",
        ],
    refs=["r9_magnex"], check=["Prescribe the total and the ratio: 3 g of the 1:2 product and 3 g of the 1:1 product hold different amounts of each drug"])

add("imipenem", "Imipenem-cilastatin", "Carbapenem with a renal enzyme inhibitor",
    [("Half-life", "About 1 h"), ("Protein binding", "Imipenem about 20%"), ("Elimination", "About 70% in urine in 10 h")], [],
    summary="Imipenem-cilastatin is a carbapenem for severe resistant infection outside the brain. It causes seizures more often than meropenem and is not licensed for meningitis, so meropenem is preferred in neurosurgical patients.",
    adult=[D("Severe infection, normal kidney function (dose as imipenem)", ("IV infusion", ["Susceptible organism: 500 mg every 6 hours, or 1000 mg every 8 hours", "Intermediate organism: 1000 mg every 6 hours", "Maximum 4 g a day"]))],
    paeds=[D("Infection outside the central nervous system", ("IV infusion", ["3 months and over: 15 to 25 mg/kg every 6 hours, maximum 4 g a day", "4 weeks to 3 months: 25 mg/kg every 6 hours", "1 to 4 weeks: 25 mg/kg every 8 hours", "Under 1 week: 25 mg/kg every 12 hours"]))],
    paeds_note="It is not recommended for infection of the central nervous system, or under 30 kg with kidney impairment.",
    renal=["CrCl 60 to 89 mL/min: 400 or 500 mg every 6 hours", "CrCl 30 to 59 mL/min: 300 mg every 6 hours, or 500 mg every 8 hours", "CrCl 15 to 29 mL/min: 200 mg every 6 hours, or 500 mg every 12 hours", "CrCl under 15 mL/min: do not give unless dialysis begins within 48 hours"],
    hepatic=["No dose change is needed"], pregnancy=[
            "Human data are limited, so use it when the benefit outweighs the risk.",
        ], lactation=[
            "Data are too few to judge.",
        ],
    moa="Imipenem blocks cell wall synthesis and resists most beta-lactamases. Cilastatin stops the kidney from breaking it down.",
    adverse={"common": [
                "Phlebitis may occur.",
                "Nausea, vomiting and diarrhoea may occur.",
                "A rash may appear.",
            ], "serious": [
                "Seizures can occur.",
                "Anaphylaxis can occur.",
                "Clostridioides difficile colitis can follow.",
                "Hepatitis can occur.",
                "Blood counts can fall.",
            ]},
    interactions=[
            "The valproate level falls within a day or two and seizures can return, so avoid the combination.",
            "Seizures have been reported with ganciclovir.",
            "Probenecid raises its level.",
        ],
    contra=[
            "Do not give it in allergy to imipenem or cilastatin.",
            "Do not give it after anaphylaxis to a beta-lactam.",
        ], cautions=[
            "Seizures are more likely with a brain lesion, previous seizures or kidney impairment.",
        ],
    admin=[
            "Infuse a dose of up to 500 mg over 20 to 30 minutes.",
            "Infuse a dose of over 500 mg over 40 to 60 minutes.",
            "Slow the infusion if the patient feels sick.",
            "Never inject it directly.",
        ],
    monitor=[
            "Watch for seizures.",
            "Check creatinine, and change the dose as soon as it rises.",
            "Check liver tests and the blood count in long courses.",
        ], refs=["r9_imipenem"])

add("aztreonam", "Aztreonam", "Monobactam",
    [("Half-life", "About 1.7 h"), ("Protein binding", "About 56%"), ("CSF", "About 3 micrograms/mL after 2 g with inflamed meninges")], [],
    summary="Aztreonam works only against aerobic Gram-negative bacteria, including Pseudomonas. It is the usual choice when a patient with a severe penicillin allergy needs Gram-negative cover. With ceftazidime-avibactam it treats infections that make metallo-beta-lactamase (NDM), which are common in India.",
    adult=[D("Severe or life-threatening infection, or Pseudomonas", ("IV", ["2 g every 6 to 8 hours", "Maximum 8 g a day"])), D("Moderately severe infection", ("IV or IM", ["1 to 2 g every 8 to 12 hours"])), D("Urinary tract infection", ("IV or IM", ["500 mg to 1 g every 8 to 12 hours"])),
           D("Gram-negative meningitis with severe beta-lactam allergy (off-label)", ("IV", ["2 g every 6 to 8 hours (Infectious Diseases Society of America 2017)"]))],
    paeds=[D("Moderate to severe infection, 9 months to 16 years", ("IV", ["30 mg/kg every 6 to 8 hours", "Maximum 120 mg/kg a day"]))],
    renal=[
            "CrCl 10 to 30 mL/min: a normal first dose, then half the dose",
            "CrCl under 10 mL/min or haemodialysis: a normal first dose, then a quarter of the dose",
            "In serious infection add one eighth of the first dose after each dialysis.",
        ],
    hepatic=["No routine dose change is needed"], pregnancy=[
            "It crosses the placenta, so use it only when it is clearly needed.",
        ], lactation=[
            "Less than 1% of the blood level reaches milk.",
        ],
    moa="It binds penicillin-binding protein 3 of Gram-negative bacteria and stops the cell wall from forming. Metallo-beta-lactamases cannot break it down, but other enzymes can.",
    adverse={"common": [
                "Phlebitis and pain at the injection site may occur.",
                "Diarrhoea and nausea may occur.",
                "A rash may appear.",
                "Neutrophils may fall in children under 2 years.",
            ], "serious": [
                "Anaphylaxis is rare.",
                "Clostridioides difficile colitis can follow.",
                "Toxic epidermal necrolysis is rare.",
                "Seizures can occur.",
            ]},
    interactions=[
            "Imipenem and cefoxitin induce enzymes that destroy it, so do not combine them.",
            "With aminoglycosides watch the kidney function.",
        ],
    contra=[
            "Do not give it in allergy to aztreonam.",
        ], cautions=[
            "It shares a side chain with ceftazidime, so a patient with a severe allergy to ceftazidime may react to it.",
        ],
    admin=[
            "Inject it over 3 to 5 minutes, or infuse it over 20 to 60 minutes.",
            "Do not mix it with metronidazole.",
        ],
    monitor=[
            "Check creatinine.",
            "Check liver tests and the blood count in long courses.",
        ], refs=["r9_aztreonam", "ab_idsa2017"],
    check=["The dose and timing with ceftazidime-avibactam for NDM infection come from specialist guidance. Ask microbiology"])

add("fosfomycin", "Fosfomycin (intravenous)", "Phosphonic acid antibacterial",
    [("Half-life", "About 2 h; 3.6 to 3.8 h in critically ill or older patients"), ("Protein binding", "Negligible"), ("CSF", "About 20 to 50% of the blood level with inflamed meninges"), ("Elimination", "80 to 90% unchanged in urine")], [],
    summary="Intravenous fosfomycin is a reserve antibiotic for multidrug-resistant infection. It enters CSF well, so it is used in meningitis and ventriculitis. Always combine it with another active drug, because resistance appears quickly. Each gram carries a large sodium load.",
    adult=[D("Bacterial meningitis or ventriculitis", ("IV infusion", ["16 to 24 g a day, divided into 3 or 4 doses", "Maximum single dose 8 g"])), D("Other severe resistant infection", ("IV infusion", ["12 to 24 g a day, divided into 2 or 3 doses", "Safety data are limited above 16 g a day"]))],
    paeds=[D("Severe resistant infection", ("IV infusion", ["1 to under 12 years (10 to 40 kg): 200 to 400 mg/kg a day in 3 to 4 doses", "1 to 12 months: 200 to 300 mg/kg a day in 3 doses", "Term newborn: 200 mg/kg a day in 3 doses", "Preterm newborn: 100 mg/kg a day in 2 doses"]))],
    renal=[
            "CrCl 40 to 80 mL/min: no change, with care at high doses",
            "CrCl 30 mL/min: 60% of the dose",
            "CrCl 20 mL/min: 40% of the dose",
            "CrCl 10 mL/min: 20% of the dose",
            "Below 40 mL/min double the first dose, up to a maximum of 8 g.",
            "On haemodialysis give 2 g after each session.",
        ],
    hepatic=["No dose change is needed"], pregnancy=[
            "There are no human data for the IV form. Use it only when the benefit outweighs the risk.",
        ], lactation=[
            "Low levels reach milk, and it is not a first choice.",
        ],
    moa="Blocks the first step of cell wall synthesis (the enzyme MurA), so there is no cross-resistance with beta-lactams.",
    adverse={"common": [
                "Sodium rises and potassium falls.",
                "Phlebitis may occur.",
                "A rash may appear.",
                "Taste may change.",
            ], "serious": [
                "The sodium load can cause heart failure.",
                "Neutrophils can fall.",
                "Anaphylaxis is very rare.",
                "Clostridioides difficile colitis can follow.",
            ]},
    interactions=[
            "With oral anticoagulants the INR may rise.",
            "Loop diuretics, steroids and amphotericin B add to potassium loss.",
        ],
    contra=[
            "Do not give it in allergy to fosfomycin.",
        ], cautions=[
            "Take care in heart failure, high blood pressure, diabetes insipidus or high sodium.",
        ],
    admin=[
            "Dissolve and dilute it in water for injection or 5% glucose, never in saline.",
            "Infuse 2 g over 15 minutes, 4 g over 30 minutes and 8 g over 60 minutes.",
        ],
    monitor=[
            "Check sodium and potassium every day.",
            "Follow fluid balance.",
            "Check creatinine and the white cell count.",
        ], refs=["r9_fomicyt"],
    check=["Each gram contains about 0.32 g of sodium, so 24 g a day gives about 7.7 g. Count it when you treat hyponatraemia or raised pressure", "Oral fosfomycin trometamol (3 g sachet) treats only simple cystitis"])

add("amphotericin-b", "Amphotericin B (conventional)", "Polyene antifungal (deoxycholate formulation)",
    [("Elimination", "Very slow, over weeks; not removed by dialysis"), ("CSF", "Low levels, but effective in cryptococcal meningitis")], ["crypto-meningitis"],
    summary="The older, cheaper amphotericin. It is used when the liposomal form cannot be obtained. It damages the kidney in most patients and must never be given at the liposomal dose.",
    adult=[D("Cryptococcal meningitis, when liposomal amphotericin B is not available", ("IV infusion", ["0.7 to 1 mg/kg once daily with flucytosine or high-dose fluconazole", "WHO 2022 prefers 1 week of amphotericin B with flucytosine, then fluconazole"])),
           D("Invasive aspergillosis or candidiasis", ("IV infusion", ["0.5 to 1 mg/kg once daily", "Voriconazole or an echinocandin is usually better"])),
           D("Mucormycosis, when liposomal amphotericin B is not available", ("IV infusion", ["1 to 1.5 mg/kg once daily, with surgery and strict kidney protection", "Change to the liposomal form as soon as it can be obtained"])),
           D("Starting", ("IV infusion", ["Test dose 1 mg over 20 to 30 minutes, then watch for 2 to 4 hours", "In severe infection reach the full dose on the first day"])),
           D("Ceiling", ("IV infusion", ["Maximum 1.5 mg/kg a day, whatever the infection"]))],
    paeds=[D("Cryptococcal meningitis and other invasive fungal infection", ("IV infusion", ["0.7 to 1 mg/kg once daily", "Maximum 1.5 mg/kg a day, whatever the infection"]))],
    renal=[
            "Use it with caution. No reduced dose is defined, so protect the kidney with saline and avoid other nephrotoxic drugs.",
            "If creatinine doubles, stop for a day, give more saline, or change to the liposomal form.",
        ],
    hepatic=[
            "There are no data on changing the dose.",
        ], pregnancy=[
            "It is the antifungal with the most experience in pregnancy.",
        ], lactation=[
            "There are no data. It is poorly absorbed by mouth.",
        ],
    moa="It binds ergosterol in the fungal membrane and makes pores, so the cell leaks and dies.",
    adverse={"common": [
                "Fever, chills and rigors are common during the infusion.",
                "The kidney is often injured.",
                "Potassium and magnesium fall.",
                "Anaemia may develop.",
                "Phlebitis may occur.",
            ], "serious": [
                "An overdose or a rapid infusion can cause cardiac arrest.",
                "Low potassium can cause arrhythmia.",
                "Anaphylaxis can occur.",
            ]},
    interactions=[
            "Aminoglycosides, vancomycin, colistin, ciclosporin and contrast add to kidney injury.",
            "Steroids and diuretics lower potassium further.",
            "Low potassium makes digoxin toxic.",
            "Flucytosine levels rise as the kidney fails.",
        ],
    contra=[
            "Do not give it in allergy to amphotericin B, unless the infection is life-threatening and nothing else will work.",
        ], cautions=[
            "Take care in existing kidney impairment.",
            "Take care in heart disease.",
        ],
    boxed=[
            "Check the product and the dose when it exceeds 1.5 mg/kg a day. An overdose causes fatal cardiac or respiratory arrest.",
        ],
    admin=[
            "Dilute it in 5% glucose to 0.1 mg/mL. Saline makes it precipitate.",
            "Infuse it over 4 to 6 hours.",
            "Give 500 mL to 1 L of 0.9% saline before each dose, with potassium when needed.",
            "Paracetamol before the dose reduces fever. Hydrocortisone or pethidine helps with rigors.",
        ],
    monitor=[
            "Check creatinine, potassium and magnesium every day at first, then at least twice a week.",
            "Check haemoglobin every week.",
            "During the first infusion check temperature, pulse and blood pressure every 30 minutes.",
        ],
    refs=["r9_ampho_b", "ns_ecmm2019x"], check=["The advice on kidney protection is standard practice and is not in the dosing source"])

add("etamsylate", "Etamsylate (ethamsylate)", "Haemostatic agent",
    [("Elimination", "Mostly unchanged in urine")], [],
    summary="A haemostatic that is often prescribed in India for bleeding of many kinds. No good trial shows that it helps in intracerebral, subarachnoid or traumatic brain haemorrhage. Do not let it delay reversal of an anticoagulant, blood pressure control or surgery. Tranexamic acid has far better evidence where a haemostatic is needed.",
    adult=[D("Surgical bleeding (weak evidence)", ("IV, IM or oral", ["250 to 500 mg, one hour before surgery or at the time", "Then 250 to 500 mg every 4 to 6 hours as needed"])), D("Heavy menstrual bleeding", ("Oral", ["500 mg four times a day during the period"]))],
    paeds_note="Seven trials in 1,410 preterm babies found less bleeding into the ventricles but no fall in death or disability, so the Cochrane review does not support routine use.",
    renal=[
            "There are no clear data. The kidney excretes it, so use it with care.",
        ], hepatic=[
            "There are no data.",
        ],
    pregnancy=[
            "Data are limited, so avoid it unless it is needed.",
        ], lactation=[
            "It passes into milk.",
        ],
    moa="It is thought to improve platelet adhesion and strengthen the capillary wall. It does not change the clotting cascade or fibrinolysis.",
    adverse={"common": [
                "Nausea and diarrhoea may occur.",
                "Headache may occur.",
                "A rash may appear.",
            ], "serious": [
                "A fast IV dose can lower blood pressure.",
                "Sulfites in the product can cause severe allergy in patients with asthma.",
            ]},
    interactions=[
            "No important interaction is recorded.",
        ], contra=[
            "Do not give it in acute porphyria.",
            "Do not give it in allergy to etamsylate or sulfites.",
        ], cautions=[
            "Take care after a previous thrombosis.",
        ],
    admin=[
            "Give the IV dose slowly.",
            "Give the oral dose after food if it causes nausea.",
        ], monitor=[
            "Follow the bleeding itself, and the coagulation tests that show its cause.",
        ],
    refs=["r9_etamsylate", "r9_etamsylate_f"], check=["There is no US or UK label. Doses are from a formulary summary, so check the leaflet of the Indian brand", "Use in brain haemorrhage is outside the evidence"])

add("citicoline", "Citicoline", "Choline precursor (neuroprotectant)",
    [("Metabolism", "Split within minutes into choline and cytidine")], [],
    summary="Citicoline is sold widely in India for stroke and head injury. The two largest trials, ICTUS in stroke and COBRIT in head injury, found no benefit. It is safe but adds cost, and no major guideline recommends it. Reperfusion, blood pressure and rehabilitation deserve the effort instead.",
    adult=[D("Acute ischaemic stroke (dose used in ICTUS; no benefit shown)", ("IV, then oral", ["1000 mg IV every 12 hours for 3 days", "Then 1000 mg orally every 12 hours, to complete 6 weeks"])), D("Traumatic brain injury (dose used in COBRIT; no benefit shown)", ("Oral or by tube", ["2000 mg a day for 90 days"]))],
    paeds_note="It is not established in children.", renal=[
            "There are no data.",
        ], hepatic=[
            "There are no data.",
        ], pregnancy=[
            "There are no adequate data, so avoid it.",
        ], lactation=[
            "There are no data.",
        ],
    moa="It supplies choline and cytidine, which cells use to make phosphatidylcholine for membranes. This protects neurones in animals, but large human trials did not reproduce the effect.",
    adverse={"common": [
                "Nausea and diarrhoea may occur.",
                "Headache may occur.",
                "Restlessness and poor sleep may occur.",
            ], "serious": [
                "A fast IV dose can lower blood pressure.",
            ]},
    interactions=[
            "It may increase the effect of levodopa.",
        ], contra=[
            "Do not give it in allergy to citicoline.",
        ], cautions=[
            "Do not stop proven treatment in order to give it.",
        ],
    admin=[
            "Give the IV dose slowly or as an infusion.",
            "Give the last oral dose before the evening to protect sleep.",
        ], monitor=[
            "No specific monitoring is needed.",
        ],
    refs=["r9_ictus", "r9_cobrit", "r9_citicoline_cochrane", "r9_grieb"], check=["ICTUS had 2,298 patients and COBRIT 1,213. A 2020 Cochrane review of 10 trials found little or no difference in death or disability"])

for p in PAGES.values(): p["refs"] = [("r9_ecmm" if r == "ns_ecmm2019x" else r) for r in p["refs"]]
SOURCES["r9_ecmm"] = "Cornely OA, Alastruey-Izquierdo A, Arenz D, et al. Global guideline for the diagnosis and management of mucormycosis: an initiative of the European Confederation of Medical Mycology in cooperation with the Mycoses Study Group Education and Research Consortium. Lancet Infect Dis. 2019;19(12):e405-e421."

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"cefoperazone-sulbactam": [(INF, [("Hospital-acquired pneumonia", None), ("Abdominal, urinary and soft-tissue infection", None), ("Acinetobacter infection", "by sensitivity")]), (SURG, [("Wound infection after surgery", "not for meningitis")])],
"imipenem": [(INF, [("Severe hospital-acquired infection", "outside the brain"), ("Infection with ESBL-producing organisms", None)])],
"aztreonam": [(INF, [("Gram-negative infection with severe penicillin allergy", None), ("NDM-producing organisms", "with ceftazidime-avibactam")]), (NEURO, [("Gram-negative meningitis", "alternative in severe allergy")])],
"fosfomycin": [(NEURO, [("Meningitis and ventriculitis with resistant organisms", "in combination")]), (INF, [("Multidrug-resistant bloodstream, bone and urinary infection", "in combination")])],
"amphotericin-b": [(NEURO, [("Cryptococcal meningitis", "when the liposomal form is not available")]), (INF, [("Mucormycosis and other invasive mould infection", "when the liposomal form is not available"), ("Invasive candidiasis", None)])],
"etamsylate": [(SURG, [("Surgical bleeding", "weak evidence")]), (OBS, [("Heavy menstrual bleeding", None)]), (NCC, [("Brain haemorrhage", "often prescribed; no evidence of benefit")])],
"citicoline": [(NEURO, [("Acute ischaemic stroke", "no benefit in the ICTUS trial"), ("Traumatic brain injury", "no benefit in the COBRIT trial")])],
}
ALERTS = {
"cefoperazone-sulbactam": [("dose_unit", "Two ratios are sold, 1:1 and 1:2. Write the ratio and the grams of the whole combination.")],
"amphotericin-b": [("dose_unit", "Never give this product at a liposomal dose. The ceiling is 1.5 mg/kg a day."), ("boxed", "An overdose causes fatal cardiac or respiratory arrest."), ("lasa", "Confused with liposomal amphotericin B (AmBisome). Write the full name of the formulation.")],
"fosfomycin": [("route", "Dissolve in water or glucose, never in saline. The oral sachet is a different product.")],
}
TERMS = {"cefoperazone-sulbactam": ["cefoperazone-sulbactam", "cefoperazone"], "imipenem": ["imipenem", "imipenem-cilastatin"], "aztreonam": ["aztreonam"], "fosfomycin": ["fosfomycin"],
         "amphotericin-b": ["conventional amphotericin B", "amphotericin B deoxycholate"], "etamsylate": ["etamsylate", "ethamsylate"], "citicoline": ["citicoline"]}
FAMILIES = [("haemostasis", None, ["etamsylate"]), ("supportive", None, ["citicoline"])]   # the rest are placed by regroup.py
