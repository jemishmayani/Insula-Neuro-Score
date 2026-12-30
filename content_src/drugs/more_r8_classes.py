# -*- coding: utf-8 -*-
"""Round 8 (v0.36): glycerol, rabies vaccine and immunoglobulin, ten more antimicrobials, and medicines that fill the new
pharmacological classes that replaced "Supportive care and secondary prevention" (see regroup.py).

Same layout as more_r7_specialist.py. Checked on 27 December 2026: the main dose of every drug against a label, or for
glycerol and rabies products against the cited review, WHO position and Indian national programme documents. The rest is drafted
from the same sources and general pharmacology and was not read line by line. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, RESP, IMM, ONC, OBS, SURG, RENAL, EM, PAED

SOURCES = {
    "r8_glycerol": "Righetti E, Celani MG, Cantisani TA, Sterzi R, Boysen G, Ricci S. Glycerol for acute stroke. Cochrane Database Syst Rev. 2004;(2):CD000096.",
    "r8_ncdc_rabies": "National Rabies Control Programme. National Guidelines on Rabies Prophylaxis. National Centre for Disease Control, Government of India; 2015, 2019 review minutes and current programme training material.",
    "r8_who_rabies": "World Health Organization. Rabies vaccines: WHO position paper, April 2018. Wkly Epidemiol Rec. 2018;93(16):201-219.",
    "r8_cloxacillin": "Cloxacillin for injection, product monographs (Health Canada), and cloxacillin injectable, Medecins Sans Frontieres Essential Drugs guide.",
    "r8_daptomycin": "Daptomycin for injection (Cubicin and generic products), US prescribing information (Drugs@FDA and DailyMed, 2025).",
    "r8_coamoxiclav": "Co-amoxiclav 1000 mg/200 mg powder for solution for injection or infusion, UK summaries of product characteristics (emc).",
    "r8_ertapenem": "Ertapenem for injection (Invanz and generic products), US prescribing information (DailyMed).",
    "r8_avycaz": "Avycaz (ceftazidime and avibactam) for injection, US prescribing information (Drugs@FDA, 2015 and 2025).",
    "r8_tigecycline": "Tygacil and generic tigecycline for injection, US prescribing information (Drugs@FDA, 2025, and DailyMed).",
    "r8_minocin": "Minocin (minocycline) for injection, capsules and oral suspension, US prescribing information (Drugs@FDA, 2015 to 2025, and DailyMed).",
    "r8_caspofungin": "Caspofungin for injection, US prescribing information (Drugs@FDA and DailyMed), and UK summary of product characteristics (emc).",
    "r8_posaconazole": "Posaconazole injection and delayed-release tablets, US prescribing information (DailyMed).",
    "r8_chloramphenicol": "Chloramphenicol sodium succinate for injection, US prescribing information (DailyMed) and UK summaries of product characteristics (emc).",
    "r8_cangrelor": "Kengreal and generic cangrelor for injection, US prescribing information (Drugs@FDA, 2023, and DailyMed).",
    "r8_rosuvastatin": "Rosuvastatin calcium tablets, US prescribing information (DailyMed).",
    "r8_esomeprazole": "Nexium I.V. and generic esomeprazole sodium for injection, US prescribing information (Drugs@FDA and DailyMed).",
    "r8_domperidone": "Domperidone 10 mg tablets and 1 mg/mL oral suspension, UK summaries of product characteristics (emc).",
    "r8_solifenacin": "Solifenacin succinate tablets, US prescribing information (DailyMed) and UK summary of product characteristics (emc).",
    "r8_macrogol": "Macrogol 3350 with electrolytes (Movicol, Laxido, CosmoCol), UK summaries of product characteristics (emc).",
    "r8_denosumab": "Denosumab products (Xgeva 120 mg, Prolia 60 mg and biosimilars), US prescribing information (Drugs@FDA, 2025, and DailyMed).",
}
META, PAGES = {}, {}
READ = "Only the main dose was checked against its source, on 27 December 2026. The rest of this page still needs checking"


def add(id, name, cls, pk, topics, **page):
    page.setdefault("paeds", []); page.setdefault("paeds_note", ""); page.setdefault("cautions", []); page.setdefault("boxed", []); page.setdefault("check", [])
    page["check"] = page["check"] + [READ]
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


add("glycerol", "Glycerol (glycerin)", "Osmotic agent (trihydric alcohol)",
    [("Onset", "IV within minutes; oral 10 to 30 min"), ("Metabolism", "Liver, mostly to glucose"), ("Half-life", "About 30 to 45 min")], [],
    summary="Glycerol is an osmotic agent given by mouth or vein. In stroke trials it lowered early deaths but not later death or disability, so guidelines do not support routine use. Mannitol and hypertonic saline are better studied for raised ICP.",
    adult=[D("Cerebral oedema or raised ICP (off-label, unit protocol)", ("IV infusion, 10% solution", ["Trials mostly used 500 mL (50 g) once daily over 4 to 6 hours, for up to 6 to 10 days", "Give slowly: fast or stronger infusions break down red cells"]), ("Oral or nasogastric", ["About 30 mL three or four times daily is used in some units; no trial supports a set dose"])),
           D("Acute angle-closure glaucoma, short term", ("Oral", ["1 to 1.5 g/kg once, before surgery or laser"])),
           D("Constipation", ("Rectal", ["One 4 g suppository when needed"]))],
    paeds_note="WHO 2025 advises against routine glycerol in bacterial meningitis.",
    renal=[
            "Avoid it in anuria or severe kidney failure.",
        ], hepatic=[
            "It is metabolised more slowly, so watch glucose.",
        ],
    pregnancy=[
            "There are few data, so use it only if needed.",
        ], lactation=[
            "There are no data.",
        ],
    moa="It raises blood osmolality and draws water out of the brain and eye. Some enters the brain and is used as fuel, which may blunt its effect.",
    adverse={"common": [
                "By mouth it causes nausea, vomiting and headache.",
                "Blood glucose may rise.",
            ], "serious": [
                "IV use can cause haemolysis with blood in the urine.",
                "The kidney can be injured.",
                "A hyperosmolar state can develop.",
                "Fluid overload can occur.",
                "ICP can rebound.",
            ]},
    interactions=[
            "Other osmotic agents and loop diuretics add to dehydration.",
            "It raises glucose, so insulin and other diabetes medicines may need adjusting.",
        ],
    contra=[
            "Do not give it in anuria, severe dehydration or pulmonary oedema.",
            "Some labels bar osmotic agents during active intracranial bleeding outside surgery.",
        ], cautions=[
            "Take care in diabetes.",
            "Take care in heart or kidney failure.",
        ],
    admin=[
            "IV, use only a sterile product made for infusion, 10% in saline or in saline with glucose.",
            "Mix oral glycerol with juice to hide the sweetness.",
        ],
    monitor=[
            "Check urine colour, haemoglobin and creatinine.",
            "Check glucose, sodium and osmolality.",
            "Follow fluid balance.",
        ], refs=["r8_glycerol", "v_who_men25"],
    check=["No US or UK IV label exists: the IV, oral and glaucoma doses are from trials and general references, not a label", "Check that your hospital stocks a product for IV use"])

add("rabies-vaccine", "Rabies vaccine (anti-rabies vaccine)", "Inactivated viral vaccine (cell culture)",
    [("Antibody appears", "About 7 to 14 days after the first dose"), ("Why immunoglobulin is added", "It covers that first gap")], [],
    summary="Rabies vaccine prevents rabies after an animal bite if it is started before symptoms, at any interval after the bite. Wash the wound for 15 minutes first. Bites that break the skin and bleed also need rabies immunoglobulin or monoclonal antibody.",
    adult=[D("After exposure, not vaccinated before", ("Intradermal (India, updated Thai Red Cross)", ["0.1 mL at 2 sites on days 0, 3, 7 and 28 (2-2-2-0-2)"]), ("IM (Essen)", ["1 full vial on days 0, 3, 7, 14 and 28"])),
           D("After exposure, fully vaccinated before", ("Intradermal or IM", ["1 dose on day 0 and day 3; no immunoglobulin"])),
           D("Before exposure (vets, laboratory and animal workers)", ("Intradermal or IM", ["India: 1 dose on days 0, 7 and 21 or 28", "WHO 2018: days 0 and 7"]))],
    paeds=[D("After exposure, any age", ("Intradermal or IM", ["Same doses and days as adults"]))],
    renal=[
            "No change is needed.",
        ], hepatic=[
            "No change is needed.",
        ],
    pregnancy=[
            "Give it when it is needed, because rabies is almost always fatal.",
        ], lactation=[
            "Give it when it is needed.",
        ],
    moa="It contains killed rabies virus. The body then makes neutralising antibody before the virus travels along nerves to the brain.",
    adverse={"common": [
                "The site may hurt, redden and itch.",
                "Headache, fever and tiredness may occur.",
            ], "serious": [
                "Anaphylaxis is rare.",
                "Guillain-Barré syndrome has been reported very rarely.",
            ]},
    interactions=[
            "Immunosuppressants and steroids weaken the response. Use the full IM course, add immunoglobulin and check antibody.",
            "Never give it in the same syringe or site as rabies immunoglobulin.",
        ],
    contra=[
            "After exposure there is no contraindication.",
        ], cautions=[
            "In immunosuppressed patients use the IM route and ask for expert advice.",
            "After a severe allergy to a past dose give it with resuscitation ready, or change to another type of vaccine.",
        ],
    admin=[
            "Inject it into the deltoid, or into the outer thigh in small children. Never use the buttock, which gives poor protection.",
            "Reconstitute it just before use. Use intradermal vials within 6 to 8 hours.",
            "Category I is touching, or licks on intact skin, and needs no vaccine.",
            "Category II is nibbles or scratches without bleeding, and needs vaccine.",
            "Category III is bites or scratches that bleed, or licks on broken skin or mucosa. It needs vaccine and immunoglobulin.",
            "Give tetanus cover and wound care, and avoid early suturing.",
        ],
    monitor=[
            "Make sure that every dose is given on time.",
            "Observe the dog or cat for 10 days. If it stays healthy and local policy allows, stop the course.",
            "In immunosuppressed patients check the antibody level.",
        ],
    refs=["r8_ncdc_rabies", "r8_who_rabies"], check=["WHO also accepts a one-week intradermal course (2 sites on days 0, 3 and 7). India keeps the day 28 dose", "Follow the vaccine's own leaflet for its intradermal licence and storage time"])

add("rabies-immunoglobulin", "Rabies immunoglobulin", "Specific immunoglobulin (passive immunisation)",
    [("Onset", "Immediate, at the wound"), ("Half-life", "Human about 21 days; equine about 14 days")], [],
    summary="Rabies immunoglobulin is ready-made antibody put into and around the wound for category III bites. It is given once, with the first vaccine dose. It protects during the week before the vaccine works. It is not needed if the patient was fully vaccinated before.",
    adult=[D("Category III exposure, not vaccinated before", ("Into and around all wounds, once", ["Human (HRIG): up to 20 IU/kg", "Equine (ERIG): up to 40 IU/kg", "As soon as possible, and no later than day 7 after the first vaccine dose"]))],
    paeds=[D("Category III exposure", ("Into and around all wounds, once", ["Same IU/kg as adults; dilute with saline if the volume is too small for every wound"]))],
    renal=[
            "No change is needed.",
        ], hepatic=[
            "No change is needed.",
        ], pregnancy=[
            "Give it when it is needed.",
        ], lactation=[
            "Give it when it is needed.",
        ],
    moa="It neutralises rabies virus in the wound before the virus enters nerve endings.",
    adverse={"common": [
                "The wound may hurt and swell.",
                "A mild fever may occur.",
            ], "serious": [
                "Anaphylaxis can occur, more often with the equine form.",
                "With the equine form serum sickness can occur about a week later.",
                "If too much is forced into a finger or toe compartment syndrome can occur.",
            ]},
    interactions=[
            "More than the calculated dose weakens the response to the vaccine.",
            "After the human form (HRIG) delay live vaccines (measles, varicella) by about 3 to 4 months.",
        ],
    contra=[
            "Do not give it after full rabies vaccination in the past.",
            "Do not give it more than 7 days after the first vaccine dose.",
        ], cautions=[
            "In horse allergy or after horse serum use the human product or a monoclonal antibody.",
        ],
    admin=[
            "Put as much as possible into the wound. WHO no longer asks for the rest to be given IM at a distance.",
            "Never put it into a blood vessel, and never use the vaccine's syringe or site.",
            "Have adrenaline ready. WHO does not advise skin testing before the equine form (ERIG).",
            "If none is available start the vaccine without delay.",
        ],
    monitor=[
            "After the equine form (ERIG) watch for 30 to 60 minutes.",
            "Check the circulation in the finger or toe.",
        ], refs=["r8_who_rabies", "r8_ncdc_rabies"],
    check=["Rabies monoclonal antibodies are an alternative with their own doses: read the product leaflet"])

add("cloxacillin", "Cloxacillin", "Penicillinase-resistant penicillin",
    [("Protein binding", "About 94%"), ("Excretion", "Kidney and bile"), ("Half-life", "30 to 60 min")], [],
    summary="Cloxacillin is India's usual first choice for methicillin-sensitive Staphylococcus aureus (MSSA) in skin, bone, spine and bloodstream. It is equivalent to flucloxacillin and has no action against MRSA.",
    adult=[D("Usual infections", ("Oral", ["250 to 500 mg every 6 hours on an empty stomach"]), ("IV or IM", ["250 to 500 mg every 6 hours"])),
           D("Severe infection: bone, spine, endocarditis, bacteraemia", ("IV", ["2 g every 6 hours (MSF guide)", "Up to 2 g every 4 hours is used for endocarditis or brain infection: ask microbiology"]))],
    paeds=[D("Usual infections, up to 20 kg", ("IV or IM", ["25 to 50 mg/kg/day in 4 doses"])), D("Severe infection, over 1 month", ("IV", ["25 to 50 mg/kg every 6 hours, maximum 2 g per dose"]))],
    renal=[
            "No change is usually needed.",
        ], hepatic=[
            "Lower the dose when both liver and kidney disease are severe.",
        ],
    pregnancy=[
            "It is used when needed.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It blocks the cross-linking of the bacterial cell wall and resists staphylococcal penicillinase.",
    adverse={"common": [
                "Nausea and diarrhoea may occur.",
                "A rash may appear.",
                "The vein may be irritated.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "Hepatitis or cholestatic jaundice can occur.",
                "The kidney can become inflamed.",
                "Long courses can lower neutrophils.",
                "Very high doses can cause seizures.",
            ]},
    interactions=[
            "Probenecid raises its level.",
            "With warfarin the INR may fall.",
            "Methotrexate is cleared more slowly.",
        ],
    contra=[
            "Do not give it in penicillin allergy.",
        ], cautions=[
            "Take care if a penicillin has caused jaundice before.",
            "In newborns it may displace bilirubin.",
        ],
    admin=[
            "Take the oral form 1 hour before or 2 hours after food.",
            "Give the IV form over 30 to 60 minutes.",
        ], monitor=[
            "Check the blood count and liver tests every week in long courses.",
            "In bacteraemia repeat blood cultures.",
        ],
    refs=["r8_cloxacillin"], check=["The Canadian label caps adults at 6 g/day. The 8 to 12 g/day used in severe infection is guideline and specialist practice"])

add("co-amoxiclav", "Co-amoxiclav (amoxicillin-clavulanate)", "Penicillin with beta-lactamase inhibitor",
    [("CSF entry", "Poor"), ("Excretion", "Kidney (amoxicillin); kidney and liver (clavulanate)"), ("Half-life", "About 1 h")], [],
    summary="Co-amoxiclav is a broad oral and IV penicillin for bites, sinus and ear infection, aspiration and mixed skin infection. It suits prophylaxis before contaminated head and neck surgery. It reaches CSF poorly, so it is not for meningitis.",
    adult=[D("Treatment, 40 kg or more", ("IV", ["1000 mg/200 mg every 8 hours"]), ("Oral", ["500 mg/125 mg three times daily, or 875 mg/125 mg twice daily"])),
           D("Surgical prophylaxis", ("IV", ["1000 mg/200 mg to 2000 mg/200 mg at induction; repeat in long operations"]))],
    paeds=[D("Treatment, under 40 kg", ("IV", ["3 months and over: 25 mg/5 mg per kg every 8 hours", "Under 3 months or under 4 kg: 25 mg/5 mg per kg every 12 hours"]))],
    renal=["CrCl 10 to 30 mL/min: 1000/200 mg once, then 500/100 mg twice daily", "CrCl under 10 mL/min: 1000/200 mg once, then 500/100 mg once daily"], hepatic=[
            "Use it with care, and check liver tests.",
        ],
    pregnancy=[
            "It is used when needed. Avoid it in preterm labour with broken waters, because it is linked to bowel disease in the newborn.",
        ], lactation=[
            "It is compatible with breastfeeding. The baby may have loose stools.",
        ],
    moa="Amoxicillin blocks cell-wall synthesis. Clavulanate blocks many beta-lactamases that would destroy it.",
    adverse={"common": [
                "Diarrhoea and nausea are common.",
                "Thrush and rash may occur.",
            ], "serious": [
                "Cholestatic hepatitis can occur, often after stopping.",
                "Anaphylaxis can occur.",
                "C. difficile colitis can follow.",
                "Severe skin reactions can occur.",
            ]},
    interactions=[
            "With warfarin the INR may rise.",
            "Methotrexate is cleared more slowly.",
            "Allopurinol makes rashes more frequent.",
        ],
    contra=[
            "Do not give it in penicillin allergy.",
            "Do not give it if co-amoxiclav has caused jaundice before.",
        ], cautions=[
            "In glandular fever it causes a rash.",
            "Liver injury is more likely over the age of 65 or in courses beyond 14 days.",
        ],
    admin=[
            "Inject it IV over 3 to 4 minutes, or infuse it over 30 to 40 minutes.",
            "Take the oral form at the start of a meal.",
        ], monitor=[
            "Check liver tests in long courses.",
            "Check kidney function.",
        ],
    refs=["r8_coamoxiclav"], check=["Oral doses and the adult kidney table were not read on 27 December 2026"])

add("daptomycin", "Daptomycin", "Lipopeptide antibiotic",
    [("CSF entry", "Poor"), ("Protein binding", "About 90%"), ("Excretion", "Kidney, mostly unchanged"), ("Half-life", "About 8 h")], [],
    summary="Daptomycin is a once-daily IV option for MRSA and enterococcal bacteraemia and spinal infection when vancomycin fails or harms the kidneys. Lung surfactant inactivates it, so never use it for pneumonia. Watch CK.",
    adult=[D("Complicated skin infection", ("IV", ["4 mg/kg once daily for 7 to 14 days"])), D("S. aureus bacteraemia, right-sided endocarditis", ("IV", ["6 mg/kg once daily for 2 to 6 weeks", "8 to 10 mg/kg is often used by specialists (off-label)"])),
           D("Vertebral osteomyelitis or epidural abscess (off-label)", ("IV", ["6 to 8 mg/kg once daily: ask microbiology"]))],
    paeds_note="Licensed from age 1 with higher mg/kg doses that depend on age: use the label table. Avoid under 1 year.",
    renal=["CrCl under 30 mL/min or dialysis: same dose every 48 hours, after dialysis"], hepatic=[
            "No change is needed in mild or moderate impairment.",
        ],
    pregnancy=[
            "Data are limited, so use it if needed.",
        ], lactation=[
            "Low levels enter milk.",
        ],
    moa="With calcium it inserts into the bacterial membrane, which quickly loses its electrical charge.",
    adverse={"common": [
                "Diarrhoea and headache may occur.",
                "CK may rise.",
            ], "serious": [
                "Myopathy and rhabdomyolysis can occur.",
                "Eosinophilic pneumonia can occur.",
                "Peripheral neuropathy can occur.",
                "DRESS can occur.",
            ]},
    interactions=[
            "Consider pausing statins.",
            "It falsely raises the INR with some reagents, so take the sample just before the dose.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "It does not work in pneumonia.",
            "Its use in left-sided endocarditis is not established.",
        ],
    admin=[
            "In adults inject it over 2 minutes, or infuse it over 30 minutes.",
            "Mix most products only with sodium chloride 0.9%, not with glucose.",
        ], monitor=[
            "Check CK every week. Stop it if CK is over 1000 U/L with symptoms, or over 2000 U/L.",
            "Check kidney function.",
            "After 2 weeks watch for new cough or fever.",
        ],
    refs=["r8_daptomycin"])

add("ertapenem", "Ertapenem", "Carbapenem (no Pseudomonas cover)",
    [("CSF entry", "Poor"), ("Protein binding", "About 95%"), ("Excretion", "Kidney"), ("Half-life", "About 4 h")], [],
    summary="Ertapenem is a once-daily carbapenem for gut bacteria that make ESBL, and is convenient for IV treatment at home. Unlike meropenem it misses Pseudomonas and Acinetobacter and does not reach CSF. It sharply lowers valproate.",
    adult=[D("Abdominal, urinary, pelvic, skin infection or pneumonia", ("IV or IM", ["1 g once daily"]))],
    paeds=[D("Same infections, 3 months to 12 years", ("IV or IM", ["15 mg/kg twice daily, maximum 1 g/day"]))],
    renal=[
            "CrCl 30 mL/min or less: 500 mg once daily",
            "If haemodialysis takes place within 6 hours of the dose, give 150 mg more afterwards.",
        ], hepatic=[
            "No change is needed.",
        ],
    pregnancy=[
            "Data are limited, so use it if needed.",
        ], lactation=[
            "Low levels enter milk.",
        ],
    moa="It blocks bacterial cell-wall synthesis and resists most beta-lactamases, including ESBL.",
    adverse={"common": [
                "Diarrhoea and nausea may occur.",
                "The vein may be irritated, and headache may occur.",
            ], "serious": [
                "Seizures and encephalopathy can occur, mostly in kidney impairment.",
                "Anaphylaxis can occur.",
                "C. difficile colitis can follow.",
            ]},
    interactions=[
            "The valproate level falls within a day or two and seizures return, so use another antibiotic.",
            "Probenecid raises its level.",
        ],
    contra=[
            "Do not give it in severe allergy to any beta-lactam.",
            "Do not give the IM form in allergy to lidocaine-type anaesthetics.",
        ], cautions=[
            "Take care in epilepsy or with a brain lesion.",
            "Do not use it for meningitis.",
        ],
    admin=[
            "Infuse it over 30 minutes in sodium chloride 0.9%, not in glucose.",
        ], monitor=[
            "Check kidney function.",
            "Watch for new confusion or jerks.",
        ], refs=["r8_ertapenem"])

add("ceftazidime-avibactam", "Ceftazidime-avibactam", "Cephalosporin with beta-lactamase inhibitor (reserve)",
    [("Excretion", "Kidney, unchanged"), ("Half-life", "About 2.7 h")], [],
    summary="Ceftazidime-avibactam is a reserve antibiotic for carbapenem-resistant Klebsiella (KPC and OXA-48 types) and resistant Pseudomonas. It fails against NDM enzymes, which are common in India, unless aztreonam is added. Use it with microbiology advice.",
    adult=[D("Abdominal (with metronidazole), urinary or hospital-acquired chest infection", ("IV over 2 hours", ["2.5 g (2 g/0.5 g) every 8 hours"])), D("Resistant ventriculitis or meningitis (off-label)", ("IV over 2 hours", ["2.5 g every 8 hours, usually with a second drug: specialist decision"]))],
    paeds=[D("Same infections, 2 to 17 years", ("IV over 2 hours", ["62.5 mg/kg every 8 hours, maximum 2.5 g; lower doses in infants"]))],
    renal=["CrCl 31 to 50 mL/min: 1.25 g every 8 hours", "CrCl 16 to 30 mL/min: 0.94 g every 12 hours", "CrCl 6 to 15 mL/min: 0.94 g every 24 hours"], hepatic=[
            "No change is needed.",
        ],
    pregnancy=[
            "Data are limited, so use it if needed.",
        ], lactation=[
            "Small amounts of ceftazidime pass into milk.",
        ],
    moa="Ceftazidime blocks cell-wall synthesis. Avibactam blocks class A, class C and some class D beta-lactamases, but not metallo-enzymes such as NDM.",
    adverse={"common": [
                "Diarrhoea, nausea and vomiting may occur.",
                "The Coombs test may be positive.",
            ], "serious": [
                "If the dose is not reduced in kidney failure, encephalopathy, jerks and seizures can occur.",
                "Anaphylaxis can occur.",
                "C. difficile colitis can follow.",
            ]},
    interactions=[
            "Avoid probenecid.",
            "Copper tests can give falsely high urine glucose readings.",
        ], contra=[
            "Do not give it in serious cephalosporin allergy.",
        ], cautions=[
            "When kidney function is changing, check it every day and adjust the dose.",
        ],
    admin=[
            "Always give it over 2 hours.",
        ], monitor=[
            "Check creatinine every day while the patient is unstable.",
            "Check the sensitivity report, including the enzyme type.",
        ], refs=["r8_avycaz"])

add("tigecycline", "Tigecycline", "Glycylcycline antibiotic (reserve)",
    [("CSF entry", "Poor"), ("Tissue spread", "Very wide; low blood level"), ("Excretion", "Bile"), ("Half-life", "About 42 h")], [],
    summary="Tigecycline is a broad reserve drug for resistant abdominal and skin infection, including Acinetobacter and MRSA. Slightly more patients died than on other antibiotics, so use it only when better options are gone. It is poor for infection of the blood, urine and CSF.",
    adult=[D("Complicated abdominal or skin infection", ("IV", ["100 mg once, then 50 mg every 12 hours", "Twice these doses are used by specialists for resistant organisms (off-label)"]))],
    paeds_note="Avoid under 8 years (teeth and bone). Older children only when nothing else works.",
    renal=[
            "No change is needed.",
        ], hepatic=["Child-Pugh C: 100 mg once, then 25 mg every 12 hours"],
    pregnancy=[
            "Avoid it, because it affects teeth and bone.",
        ], lactation=[
            "Avoid longer courses.",
        ],
    moa="It binds the bacterial 30S ribosome and escapes the pumps that make bacteria resistant to other tetracyclines.",
    adverse={"common": [
                "Nausea and vomiting occur in about a quarter.",
                "Diarrhoea may occur.",
            ], "serious": [
                "Overall mortality is higher.",
                "Fibrinogen can fall and bleeding can follow.",
                "Pancreatitis can occur.",
                "The liver can be injured.",
            ]},
    interactions=[
            "With warfarin check the INR.",
            "Ciclosporin and tacrolimus levels rise.",
        ], contra=[
            "Do not give it after hypersensitivity to it or to a tetracycline.",
        ], cautions=[
            "In bacteraemia its blood levels are low.",
            "Outcomes are worse in ventilator pneumonia.",
        ],
    boxed=[
            "More patients died of any cause than on comparator drugs. Keep it for when alternatives are unsuitable.",
        ],
    admin=[
            "Infuse it over 30 to 60 minutes.",
            "The solution should be yellow to orange.",
        ], monitor=[
            "Check fibrinogen and clotting tests before and during treatment.",
            "Check liver tests, and lipase if there is abdominal pain.",
        ], refs=["r8_tigecycline"])

add("minocycline", "Minocycline", "Tetracycline antibiotic",
    [("CSF entry", "Better than other tetracyclines"), ("Metabolism", "Liver"), ("Half-life", "11 to 23 h")], [],
    summary="Minocycline is a tetracycline that spreads well into tissue. It is used for acne, MRSA skin infection and some resistant Acinetobacter. Two neurological effects matter, dizziness and raised intracranial pressure with papilloedema.",
    adult=[D("Usual infections", ("Oral or IV", ["200 mg once, then 100 mg every 12 hours", "IV maximum 400 mg in 24 hours"]))],
    paeds=[D("Usual infections, over 8 years", ("Oral or IV", ["4 mg/kg once, then 2 mg/kg every 12 hours; not above the adult dose"]))],
    renal=[
            "Give no more than 200 mg in 24 hours.",
        ], hepatic=[
            "Use it with care.",
        ], pregnancy=[
            "Avoid it, because it affects teeth and bone.",
        ], lactation=[
            "Avoid longer courses.",
        ],
    moa="It binds the bacterial 30S ribosome and stops protein synthesis.",
    adverse={"common": [
                "Dizziness and vertigo are common.",
                "Nausea may occur.",
                "Long use can darken the skin or gums.",
            ], "serious": [
                "Raised ICP can cause visual loss.",
                "Autoimmune hepatitis or lupus can occur.",
                "DRESS can occur.",
            ]},
    interactions=[
            "Isotretinoin and other retinoids add to raised ICP.",
            "Antacids, iron and calcium block its absorption.",
            "With warfarin the INR may rise.",
        ],
    contra=[
            "Do not give it in tetracycline allergy.",
        ], cautions=[
            "Take care after idiopathic intracranial hypertension.",
            "Take care in children under 8 years.",
        ], admin=[
            "Swallow it upright with water.",
            "Give the IV form over 60 minutes.",
        ],
    monitor=[
            "If headache or blurred vision appears, check for papilloedema.",
            "In long courses check liver tests and ANA.",
        ], refs=["r8_minocin"])

add("chloramphenicol", "Chloramphenicol", "Amphenicol antibiotic",
    [("CSF entry", "Excellent"), ("Metabolism", "Liver, by glucuronidation"), ("Half-life", "About 4 h")], ["meningitis"],
    summary="Chloramphenicol is an old drug that enters the brain and CSF very well. It is now a fallback for bacterial meningitis or brain abscess when severe allergy rules out beta-lactams. Its use is limited by aplastic anaemia, which is rare and unpredictable.",
    adult=[D("Meningitis or serious infection when safer drugs cannot be used", ("IV", ["50 mg/kg/day in 4 doses (12.5 mg/kg every 6 hours); UK label 1 g every 6 to 8 hours", "Up to 100 mg/kg/day in resistant infection; reduce as soon as possible"]))],
    paeds=[D("Serious infection", ("IV", ["Children: 50 mg/kg/day in 4 doses", "Newborns: 25 mg/kg/day in 4 doses, with blood levels"]))],
    renal=[
            "There is no set change. Watch the blood count.",
        ], hepatic=[
            "Lower the dose and check levels.",
        ], pregnancy=[
            "Avoid it near birth, because of the grey baby syndrome.",
        ], lactation=[
            "Avoid it.",
        ],
    moa="It binds the bacterial 50S ribosome and stops protein synthesis. It kills the common meningitis bacteria.",
    adverse={"common": [
                "Nausea and diarrhoea may occur.",
                "Higher doses suppress the marrow, and this reverses.",
            ], "serious": [
                "Aplastic anaemia does not depend on the dose and is often fatal.",
                "Newborns can develop the grey baby syndrome.",
                "Long courses can cause optic and peripheral neuropathy.",
            ]},
    interactions=[
            "It raises phenytoin and warfarin.",
            "Phenobarbital and rifampicin lower its level.",
            "Avoid other drugs that suppress the marrow.",
        ],
    contra=[
            "Do not give it after a reaction to chloramphenicol.",
            "Do not give it for minor infections or prophylaxis.",
        ], cautions=[
            "Take care in newborns.",
            "Take care in G6PD deficiency.",
        ],
    boxed=[
            "Serious and fatal blood disorders, including aplastic anaemia, have followed short and long courses.",
        ], admin=[
            "Inject it IV over at least 1 minute, as a 10% solution.",
        ],
    monitor=[
            "Check the blood count before treatment and every 2 days.",
            "In newborns and long courses aim for a peak level of about 10 to 20 mg/L.",
            "Check vision in long courses.",
        ], refs=["r8_chloramphenicol"])

add("caspofungin", "Caspofungin", "Echinocandin antifungal",
    [("CSF entry", "Poor"), ("Protein binding", "About 97%"), ("Metabolism", "Liver, slow breakdown; not CYP"), ("Half-life", "9 to 11 h, then a longer phase")], [],
    summary="Caspofungin is the first choice for Candida in the blood of ICU patients. It has few interactions and spares the kidneys. It reaches the brain, eye and urine poorly, so it is not for fungal meningitis.",
    adult=[D("Invasive candidiasis, or fungal cover in neutropenic fever", ("IV", ["70 mg on day 1, then 50 mg once daily", "Over 80 kg: 70 mg daily (UK label)"])), D("Invasive aspergillosis when other drugs fail", ("IV", ["70 mg on day 1, then 50 mg once daily"]))],
    paeds=[D("Same infections, 3 months to 17 years", ("IV", ["70 mg/m² on day 1, then 50 mg/m² once daily; maximum 70 mg"]))],
    renal=[
            "No change is needed.",
        ], hepatic=[
            "In moderate impairment give 70 mg on day 1, then 35 mg once daily.",
            "There are no data in severe impairment.",
        ], pregnancy=[
            "It is harmful in animals, so use it only if essential.",
        ], lactation=[
            "It is not known whether it enters milk.",
        ],
    moa="It blocks glucan synthase, so the fungal cell wall weakens and bursts.",
    adverse={"common": [
                "Fever, chills and rash may occur.",
                "Liver enzymes may rise.",
                "Potassium may fall.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "Hepatitis can occur.",
                "Severe skin reactions can occur.",
            ]},
    interactions=[
            "With phenytoin, carbamazepine or dexamethasone consider 70 mg daily.",
            "With rifampicin give 70 mg daily.",
            "With ciclosporin liver enzymes rise.",
            "The tacrolimus level falls.",
        ],
    contra=[
            "Do not give it after hypersensitivity to an echinocandin.",
        ], cautions=[
            "For Candida in the brain, eye or urine choose another drug.",
        ], admin=[
            "Infuse it over about 1 hour.",
            "Never dilute it in glucose.",
        ],
    monitor=[
            "Check liver tests and potassium.",
            "In candidaemia repeat blood cultures and examine the eyes.",
        ], refs=["r8_caspofungin"])

add("posaconazole", "Posaconazole", "Triazole antifungal (broad spectrum)",
    [("CSF entry", "Low but useful in case reports"), ("Metabolism", "Liver, UGT; strong CYP3A4 blocker"), ("Half-life", "About 26 to 31 h")], [],
    summary="Posaconazole is a broad azole that covers moulds, including Mucorales. It follows amphotericin in rhino-orbital-cerebral mucormycosis, as step-down or salvage treatment, and is used for aspergillosis. Do not combine it with vincristine if you can avoid it.",
    adult=[D("Invasive aspergillosis", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily for 6 to 12 weeks"])), D("Mucormycosis, after or with amphotericin (off-label)", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily"])), D("Prevention in severe immunosuppression", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily"]))],
    paeds_note="Licensed in children, with doses that differ by product, age and weight: use the label.",
    renal=[
            "Tablets need no change.",
            "Avoid the IV form if eGFR is under 50 mL/min, because its carrier builds up.",
        ], hepatic=[
            "There is no set change. Watch liver tests.",
        ], pregnancy=[
            "It is harmful in animals, so avoid it.",
        ], lactation=[
            "Avoid it.",
        ],
    moa="It blocks fungal lanosterol demethylase, which stops ergosterol production.",
    adverse={"common": [
                "Nausea and diarrhoea are common.",
                "Potassium may fall.",
                "Headache may occur.",
            ], "serious": [
                "The liver can be injured.",
                "The QT interval can lengthen.",
                "High blood pressure with low potassium (pseudoaldosteronism) can occur.",
            ]},
    interactions=[
            "Vincristine can cause severe neurotoxicity with it, so combine them only if there is no alternative.",
            "Phenytoin and rifabutin lower its level, so avoid them.",
            "It is contraindicated with simvastatin, atorvastatin, ergots and sirolimus.",
            "It raises midazolam, fentanyl and tacrolimus.",
        ],
    contra=[
            "Do not give it in azole allergy.",
            "Do not give it with the drugs named above as contraindicated.",
        ], cautions=[
            "Take care in QT prolongation, and when potassium or magnesium is low.",
        ], admin=[
            "Tablets and suspension are not interchangeable.",
            "Give it IV through a central line over 90 minutes, with a filter.",
        ],
    monitor=[
            "Check the trough after 5 to 7 days. For treatment aim for above 1 mg/L.",
            "Check potassium, magnesium, ECG and liver tests.",
        ], refs=["r8_posaconazole"])

add("cangrelor", "Cangrelor", "P2Y12 receptor antagonist (IV)",
    [("Onset", "Within 2 min"), ("Metabolism", "Broken down in blood; not by liver or kidney"), ("Half-life", "3 to 6 min"), ("Offset", "Platelets normal within 1 h")], ["inr-anaes"],
    summary="Cangrelor is an IV antiplatelet that works at once and wears off within an hour. It is licensed for coronary stenting. Neurointervention teams use it off-label for emergency carotid or intracranial stents, when bleeding may force a quick stop.",
    adult=[D("Coronary intervention (label)", ("IV", ["30 micrograms/kg bolus, then 4 micrograms/kg/min for at least 2 hours or the procedure"])), D("Emergency neurovascular stenting (off-label)", ("IV", ["Lower doses are often used, guided by platelet tests: follow your unit's protocol"])),
           D("Changing to an oral drug", ("Oral", ["Ticagrelor 180 mg during or after the infusion", "Clopidogrel 600 mg or prasugrel 60 mg only after it stops"]))],
    paeds_note="It is not established in children.", renal=[
            "No change is needed.",
        ], hepatic=[
            "No change is needed.",
        ], pregnancy=[
            "There are few data. Stop it 1 hour before birth or a neuraxial block.",
        ], lactation=[
            "It is not known whether it enters milk.",
        ],
    moa="It reversibly blocks the platelet P2Y12 receptor for ADP.", adverse={"common": [
                "Bleeding is common.",
                "Breathlessness may occur.",
            ], "serious": [
                "Intracranial or other major bleeding can occur.",
                "Anaphylaxis can occur.",
                "A stent can clot if the oral drug is given late.",
            ]},
    interactions=[
            "Clopidogrel and prasugrel do not work if they are given during the infusion.",
            "Heparin and other antithrombotics add to bleeding.",
        ], contra=[
            "Do not give it during significant active bleeding.",
            "Do not give it to a patient with hypersensitivity to it.",
            "The European label excludes past stroke or TIA.",
        ], cautions=[
            "Take care after a recent infarct or haemorrhage.",
        ],
    admin=[
            "Give it through a dedicated line.",
            "The usual dilution is 200 micrograms/mL.",
        ], monitor=[
            "Examine the nervous system repeatedly.",
            "Use a platelet function test if available.",
        ], refs=["r8_cangrelor"], check=["The European restriction on past stroke or TIA was not read on 27 December 2026"])

add("rosuvastatin", "Rosuvastatin", "HMG-CoA reductase inhibitor (statin)",
    [("Metabolism", "Little, CYP2C9"), ("Excretion", "Mostly faeces"), ("Half-life", "About 19 h")], ["stroke-secondary"],
    summary="Rosuvastatin is a strong statin for prevention after ischaemic stroke. Blood levels run higher in Asian patients, so start at 5 mg. It has fewer CYP3A4 interactions than atorvastatin.",
    adult=[D("Raised cholesterol; prevention after stroke or heart disease", ("Oral", ["5 to 40 mg once daily, any time of day", "Asian patients: start 5 mg; weigh risk before going above 20 mg"]))],
    paeds_note="Licensed for familial hypercholesterolaemia from age 7 or 8. Specialist use.",
    renal=["CrCl under 30 mL/min, not on dialysis: start 5 mg, maximum 10 mg"], hepatic=[
            "It is contraindicated in acute liver failure or decompensated cirrhosis.",
        ], pregnancy=[
            "Most patients should stop it in pregnancy.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It blocks cholesterol production in the liver, which then clears more LDL from blood.", adverse={"common": [
                "Muscle aches and headache may occur.",
                "Nausea and constipation may occur.",
            ], "serious": [
                "Rhabdomyolysis can occur.",
                "The liver can be injured.",
                "Diabetes can appear.",
                "At 40 mg protein can appear in the urine.",
                "Immune-mediated myopathy and worsening of myasthenia are rare.",
            ]},
    interactions=[
            "With ciclosporin give no more than 5 mg.",
            "Avoid gemfibrozil. If it must be used, give no more than 10 mg.",
            "Take antacids 2 hours apart from it.",
            "With warfarin the INR rises.",
        ],
    contra=[
            "Do not give it in acute liver failure or decompensated cirrhosis.",
        ], cautions=[
            "Take care in hypothyroidism, older age and kidney disease.",
            "After a recent lobar brain haemorrhage, weigh the benefit.",
        ], admin=[
            "Take it with or without food.",
        ], monitor=[
            "Check LDL at 4 to 12 weeks.",
            "Check CK only if muscle symptoms appear.",
            "Check liver tests at baseline.",
        ], refs=["r8_rosuvastatin"])

add("esomeprazole", "Esomeprazole", "Proton pump inhibitor",
    [("Metabolism", "Liver, CYP2C19 and CYP3A4"), ("Half-life", "About 1 to 1.5 h; effect lasts over 24 h")], [],
    summary="Esomeprazole suppresses acid in reflux, ulcers and bleeding ulcers, and prevents stress ulcers in high-risk ICU patients. It weakens clopidogrel, so pantoprazole is the usual choice after stroke or stenting.",
    adult=[D("Reflux oesophagitis when tablets are not possible", ("IV", ["20 or 40 mg once daily, for up to 10 days"])), D("After endoscopic treatment of a bleeding ulcer", ("IV", ["80 mg over 30 minutes, then 8 mg/hour for 71.5 hours"])),
           D("Reflux or ulcer healing", ("Oral", ["20 to 40 mg once daily, before food"])), D("Stress ulcer prevention in the ICU (off-label)", ("IV or oral", ["40 mg once daily while risk factors last"]))],
    paeds=[D("Reflux oesophagitis, 1 to 17 years", ("IV", ["Under 55 kg: 10 mg once daily", "55 kg or more: 20 mg once daily"]))],
    renal=[
            "No change is needed.",
        ], hepatic=[
            "In severe impairment the maximum is 20 mg/day. For a bleeding ulcer infuse 4 mg/hour, or 6 mg/hour if impairment is mild or moderate.",
        ], pregnancy=[
            "It is used when needed.",
        ], lactation=[
            "Low levels enter milk.",
        ],
    moa="It permanently blocks the acid pump in stomach parietal cells.", adverse={"common": [
                "Headache, diarrhoea and nausea may occur.",
            ], "serious": [
                "C. difficile infection can occur.",
                "Magnesium can fall and cause seizures.",
                "The kidney can become inflamed.",
                "Long use can lead to fractures and low B12.",
            ]},
    interactions=[
            "Avoid clopidogrel, because it works less well.",
            "It raises phenytoin, diazepam and citalopram.",
            "It slows methotrexate clearance.",
            "Rifampicin lowers its level.",
        ], contra=[
            "Do not give it after hypersensitivity to a proton pump inhibitor.",
        ], cautions=[
            "Stop it when the reason for it has gone.",
        ],
    admin=[
            "Give it IV over at least 3 minutes, or as an infusion.",
            "The tablets can be dispersed for a feeding tube.",
        ], monitor=[
            "In long use check magnesium.",
            "At each ward round ask whether it is still needed.",
        ], refs=["r8_esomeprazole"], check=["Oral and ICU doses are usual practice and were not read on 27 December 2026"])

add("domperidone", "Domperidone", "Dopamine D2 antagonist (outside the brain)",
    [("Brain entry", "Very little"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "7 to 9 h")], ["pd-treatment"],
    summary="Domperidone is the antiemetic of choice in Parkinson's disease, because it hardly enters the brain and does not worsen movement. It can prolong the QT interval, so keep the dose low and the course short, and check interactions.",
    adult=[D("Nausea and vomiting, including with levodopa or apomorphine", ("Oral", ["10 mg up to three times daily before meals; maximum 30 mg/day", "Usually no longer than 1 week; longer in Parkinson's disease only with ECG review"]))],
    paeds_note="UK label: not effective under 12 years. Same dose from 12 years if 35 kg or more.",
    renal=[
            "In severe impairment give it once or twice daily.",
        ], hepatic=[
            "It is contraindicated in moderate or severe impairment.",
        ], pregnancy=[
            "There are few data, so avoid it unless it is needed.",
        ], lactation=[
            "Low levels enter milk, and there are concerns about the QT interval.",
        ],
    moa="It blocks D2 receptors in the gut and in the vomiting centre, which lies outside the blood-brain barrier.", adverse={"common": [
                "Dry mouth may occur.",
                "The breasts may be tender or produce milk.",
            ], "serious": [
                "Ventricular arrhythmia and sudden death can occur.",
                "Movement reactions are rare.",
            ]},
    interactions=[
            "Macrolides, azoles and other CYP3A4 blockers that prolong the QT interval are contraindicated.",
            "Ondansetron, haloperidol, citalopram and amiodarone add to the QT risk.",
        ],
    contra=[
            "Do not give it in prolonged QT, heart failure or conduction disease.",
            "Do not give it in prolactinoma.",
            "Do not give it in gut bleeding, blockage or perforation.",
            "Do not give it in moderate or severe liver disease.",
        ], cautions=[
            "Take care over 60 years.",
            "Take care when potassium or magnesium is low.",
        ],
    admin=[
            "Give it 15 to 30 minutes before food.",
        ], monitor=[
            "If there are risk factors, check the ECG before and after starting.",
            "Check potassium and magnesium.",
        ], refs=["r8_domperidone"])

add("macrogol", "Macrogol 3350 (polyethylene glycol)", "Osmotic laxative",
    [("Absorption", "Almost none"), ("Onset", "1 to 3 days")], [],
    summary="Macrogol is the laxative of choice for neurogenic bowel, constipation from opioids and long ICU stays. It causes less wind than lactulose. Straining raises ICP, so prevent constipation early in brain injury.",
    adult=[D("Constipation", ("Oral, sachet of about 13.8 g", ["1 to 3 sachets daily in divided doses, each in 125 mL water", "Long term: 1 to 2 sachets daily"])), D("Faecal impaction", ("Oral", ["8 sachets in 1 litre of water within 6 hours, daily for up to 3 days"]))],
    paeds_note="Children under 12 need the paediatric half-strength product and its own dose steps.",
    renal=[
            "No change is needed. For the impaction dose there are no data.",
        ], hepatic=[
            "No change is needed.",
        ], pregnancy=[
            "It can be used.",
        ], lactation=[
            "It can be used.",
        ], moa="It holds water in the bowel, which softens and enlarges the stool.",
    adverse={"common": [
                "Bloating, cramps and diarrhoea may occur.",
                "Nausea may occur.",
            ], "serious": [
                "Impaction doses can disturb electrolytes.",
                "If swallowing is unsafe the patient can aspirate it.",
            ]},
    interactions=[
            "It thins starch-based thickeners, so patients with dysphagia can aspirate.",
            "During impaction doses antiseizure medicines may be absorbed less for a short time.",
        ], contra=[
            "Do not give it in bowel obstruction, perforation or ileus.",
            "Do not give it in severe inflammatory bowel disease or toxic megacolon.",
        ], cautions=[
            "In dysphagia or reduced consciousness give it by tube.",
            "In heart failure give no more than 2 sachets in an hour.",
        ],
    admin=[
            "It can go down a feeding tube.",
        ], monitor=[
            "Keep a bowel chart.",
            "During impaction treatment check electrolytes.",
        ], refs=["r8_macrogol"])

add("solifenacin", "Solifenacin", "Antimuscarinic (bladder, M3-selective)",
    [("Bioavailability", "About 90%"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "45 to 68 h")], [],
    summary="Solifenacin is a once-daily bladder drug that causes less dry mouth than oxybutynin. It helps urgency in multiple sclerosis, Parkinson's disease and after spinal injury, once a residual volume has been checked.",
    adult=[D("Overactive bladder", ("Oral", ["5 mg once daily; 10 mg if needed and tolerated"])), D("Neurogenic detrusor overactivity (off-label)", ("Oral", ["5 to 10 mg once daily, often with intermittent catheterisation"]))],
    paeds_note="Tablets are not established in children.", renal=[
            "CrCl under 30 mL/min: maximum 5 mg",
        ], hepatic=[
            "In moderate impairment the maximum is 5 mg.",
            "It is not recommended in severe impairment.",
        ], pregnancy=[
            "Avoid it unless it is needed.",
        ], lactation=[
            "Avoid it.",
        ],
    moa="It blocks M3 receptors on bladder muscle, so the bladder contracts less while it fills.", adverse={"common": [
                "Dry mouth and constipation are common.",
                "Vision may blur.",
            ], "serious": [
                "Urine can be retained.",
                "Confusion can occur.",
                "The QT interval can lengthen.",
                "Angioedema can occur.",
                "The bowel can obstruct.",
            ]},
    interactions=[
            "With ketoconazole, clarithromycin or another strong CYP3A4 blocker the maximum is 5 mg.",
            "Other anticholinergics add to its effects.",
            "Cholinesterase inhibitors and solifenacin oppose each other.",
        ],
    contra=[
            "Do not give it in urinary or gastric retention.",
            "Do not give it in uncontrolled narrow-angle glaucoma.",
            "Do not give it in myasthenia gravis (UK label).",
        ], cautions=[
            "Take care in dementia.",
            "Take care in long QT.",
        ], admin=[
            "Swallow it whole, with or without food.",
        ], monitor=[
            "Measure the residual volume.",
            "Ask about the bowels, and check cognition.",
        ], refs=["r8_solifenacin"])

add("denosumab", "Denosumab", "RANK ligand antibody (bone)",
    [("Route", "Subcutaneous"), ("Metabolism", "Broken down as a protein; no kidney clearance"), ("Half-life", "About 25 to 28 days")], ["spinal-emergencies"],
    summary="Denosumab is an injection that prevents fractures from bone metastases and treats osteoporosis. It works in kidney failure, where zoledronic acid cannot be used, but low calcium is then common. Stopping it suddenly can cause several vertebral fractures.",
    adult=[D("Bone metastases or myeloma (120 mg product)", ("SC", ["120 mg every 4 weeks, with calcium and vitamin D"])), D("Giant cell tumour of bone, including spine", ("SC", ["120 mg every 4 weeks, plus 120 mg on days 8 and 15 of the first month"])), D("Osteoporosis (60 mg product)", ("SC", ["60 mg every 6 months, with calcium 1000 mg and vitamin D 400 units daily"]))],
    paeds_note="Only for giant cell tumour in teenagers whose bones have stopped growing.",
    renal=[
            "No dose change; CrCl under 30 mL/min: high risk of severe low calcium",
        ], hepatic=[
            "It has not been studied.",
        ], pregnancy=[
            "It is harmful in pregnancy. Use contraception during treatment and for 5 months after.",
        ], lactation=[
            "It is not known whether it enters milk.",
        ],
    moa="It binds RANK ligand, so osteoclasts do not form or work.", adverse={"common": [
                "The back, muscles or limbs may hurt.",
                "Tiredness and nausea may occur.",
            ], "serious": [
                "Calcium can fall severely and cause seizures or arrhythmia.",
                "Osteonecrosis of the jaw can occur.",
                "The thigh bone can break in an atypical way.",
                "After stopping several vertebrae can fracture.",
                "Serious infection can occur.",
            ]},
    interactions=[
            "Other drugs that lower calcium add to low calcium.",
            "Never give both denosumab products together.",
        ], contra=[
            "Do not give it until low calcium is corrected.",
            "Do not give the osteoporosis product in pregnancy.",
        ], cautions=[
            "Finish dental work first.",
        ],
    boxed=[
            "With the osteoporosis product calcium can fall severely in advanced kidney disease.",
        ], admin=[
            "Inject it into the upper arm, thigh or abdomen.",
            "Do not delay the 6-monthly dose. Plan a bisphosphonate when stopping.",
        ], monitor=[
            "Check calcium before each dose, and within 2 weeks in kidney disease.",
            "Ask about the teeth and about thigh pain.",
        ], refs=["r8_denosumab"])

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"glycerol": [(NCC, [("Cerebral oedema and raised ICP", "off-label; limited evidence")]), ("Ophthalmology", [("Acute angle-closure glaucoma", "short term, by mouth")]), ("Gastroenterology", [("Constipation", "suppository")])],
"rabies-vaccine": [(INF, [("Prevention of rabies after an animal bite or scratch", "categories II and III"), ("Prevention before exposure", "vets, laboratory staff, animal handlers, some travellers")])],
"rabies-immunoglobulin": [(INF, [("Category III rabies exposure", "with the first vaccine dose, if not vaccinated before")])],
"cloxacillin": [(INF, [("Skin and soft-tissue infection", None), ("Osteomyelitis, including vertebral, and septic arthritis", None), ("Endocarditis and bacteraemia with MSSA", None)]), (NEURO, [("MSSA brain abscess or epidural abscess", "specialist dosing")])],
"co-amoxiclav": [(INF, [("Animal and human bites", None), ("Sinus, ear and dental infection", None), ("Community and aspiration pneumonia", None), ("Urinary, skin and bone infection", None)]), (SURG, [("Surgical prophylaxis", "gut, pelvic, biliary, head and neck")])],
"daptomycin": [(INF, [("Complicated skin infection", None), ("S. aureus bacteraemia and right-sided endocarditis", None), ("Bone and spinal infection with MRSA", "off-label")])],
"ertapenem": [(INF, [("Complicated abdominal and pelvic infection", None), ("Complicated urinary infection", "including ESBL organisms"), ("Community pneumonia and diabetic foot infection", None)]), (SURG, [("Prophylaxis in colorectal surgery", None)])],
"ceftazidime-avibactam": [(INF, [("Complicated urinary and abdominal infection", None), ("Hospital-acquired and ventilator pneumonia", None), ("Carbapenem-resistant Gram-negative infection", "KPC and OXA-48 types")])],
"tigecycline": [(INF, [("Complicated abdominal infection", None), ("Complicated skin infection", None), ("Community-acquired pneumonia", "when nothing else is suitable")])],
"minocycline": [(INF, [("Skin and soft-tissue infection", None), ("Atypical and rickettsial infection", None), ("Acinetobacter infection", "IV; by sensitivity")]), ("Dermatology", [("Acne", None)])],
"chloramphenicol": [(NEURO, [("Bacterial meningitis with severe beta-lactam allergy", None), ("Brain abscess", "alternative")]), (INF, [("Typhoid fever and rickettsial infection", "when safer drugs cannot be used")])],
"caspofungin": [(INF, [("Candidaemia and invasive candidiasis", None), ("Oesophageal candidiasis", None), ("Invasive aspergillosis", "when other drugs fail")]), (HAEM, [("Fever in neutropenia", "presumed fungal infection")])],
"posaconazole": [(INF, [("Invasive aspergillosis", None), ("Mucormycosis", "off-label; step-down or salvage")]), (HAEM, [("Prevention in severe neutropenia or graft-versus-host disease", None)])],
"cangrelor": [(CV, [("Percutaneous coronary intervention", None), ("Bridge to surgery after recent stenting", "off-label")]), (NEURO, [("Emergency carotid or intracranial stenting", "off-label")])],
"rosuvastatin": [(CV, [("Raised LDL cholesterol", None), ("Prevention of heart attack and stroke", None)]), (NEURO, [("Prevention after ischaemic stroke or TIA", None)])],
"esomeprazole": [("Gastroenterology", [("Reflux oesophagitis", None), ("Peptic ulcer, H. pylori and NSAID ulcers", None), ("Bleeding ulcer after endoscopy", "IV")]), (ICU, [("Stress ulcer prevention", "high-risk patients")])],
"domperidone": [("Gastroenterology", [("Nausea and vomiting", None), ("Gastroparesis", "off-label")]), (NEURO, [("Nausea from levodopa or apomorphine", None), ("Nausea in migraine", None)])],
"macrogol": [("Gastroenterology", [("Chronic constipation", None), ("Faecal impaction", None)]), (NEURO, [("Neurogenic bowel and opioid constipation", None)])],
"solifenacin": [("Urology", [("Overactive bladder", None)]), (NEURO, [("Neurogenic detrusor overactivity", "off-label in adults")])],
"denosumab": [(ONC, [("Bone metastases from solid tumours", "including spine"), ("Multiple myeloma", None), ("Giant cell tumour of bone", None), ("High calcium in cancer", "after bisphosphonates fail")]), (ENDO, [("Osteoporosis", "60 mg product")])],
}
ALERTS = {
"glycerol": [("route", "IV use needs a sterile product made for infusion. Fast or concentrated infusion causes haemolysis.")],
"rabies-vaccine": [("route", "Deltoid or outer thigh, never the buttock.")],
"rabies-immunoglobulin": [("dose_unit", "Human 20 IU/kg, equine 40 IU/kg. Mixing them up halves or doubles the dose.")],
"tigecycline": [("boxed", "Higher all-cause mortality than other antibiotics."), ("pregnancy", "Affects fetal teeth and bone.")],
"minocycline": [("pregnancy", "Affects fetal teeth and bone.")],
"chloramphenicol": [("boxed", "Fatal aplastic anaemia can follow even short courses.")],
"posaconazole": [("dose_unit", "Tablets and suspension are not interchangeable.")],
"cangrelor": [("high_alert", "IV antiplatelets raise bleeding risk; have a stop plan ready.")],
"rosuvastatin": [("pregnancy", "Stop in pregnancy for most patients.")],
"denosumab": [("dose_unit", "Two products: 120 mg (cancer, every 4 weeks) and 60 mg (osteoporosis, every 6 months)."), ("boxed", "Severe low calcium in advanced kidney disease (osteoporosis product)."), ("pregnancy", "Can harm the fetus.")],
}
TERMS = {
"glycerol": ["glycerol"], "rabies-vaccine": ["rabies vaccine", "anti-rabies vaccine"], "rabies-immunoglobulin": ["rabies immunoglobulin"], "cloxacillin": ["cloxacillin"], "co-amoxiclav": ["co-amoxiclav", "amoxicillin-clavulanate"],
"daptomycin": ["daptomycin"], "ertapenem": ["ertapenem"], "ceftazidime-avibactam": ["ceftazidime-avibactam"], "tigecycline": ["tigecycline"], "minocycline": ["minocycline"], "chloramphenicol": ["chloramphenicol"],
"caspofungin": ["caspofungin"], "posaconazole": ["posaconazole"], "cangrelor": ["cangrelor"], "rosuvastatin": ["rosuvastatin"], "esomeprazole": ["esomeprazole"], "domperidone": ["domperidone"], "macrogol": ["macrogol"],
"solifenacin": ["solifenacin"], "denosumab": ["denosumab"],
}
FAMILIES = [("osmotic", None, ["glycerol"]), ("immuno", None, ["rabies-vaccine", "rabies-immunoglobulin"])]   # the rest are placed by regroup.py
