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
READ = "Only the main dose was read against its source on 27 December 2026; the rest of this page was not"


def add(id, name, cls, pk, topics, **page):
    page.setdefault("paeds", []); page.setdefault("paeds_note", ""); page.setdefault("cautions", []); page.setdefault("boxed", []); page.setdefault("check", [])
    page["check"] = page["check"] + [READ]
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


add("glycerol", "Glycerol (glycerin)", "Osmotic agent (trihydric alcohol)",
    [("Onset", "IV within minutes; oral 10 to 30 min"), ("Metabolism", "Liver, mostly to glucose"), ("Half-life", "About 30 to 45 min")], [],
    summary="Osmotic agent that can be given by mouth or vein. In stroke trials it lowered early deaths but not later death or disability, so guidelines do not support routine use. Mannitol and hypertonic saline are better studied for raised ICP.",
    adult=[D("Cerebral oedema or raised ICP (off-label, unit protocol)", ("IV infusion, 10% solution", ["Trials mostly used 500 mL (50 g) once daily over 4 to 6 hours, for up to 6 to 10 days", "Give slowly: fast or stronger infusions break down red cells"]), ("Oral or nasogastric", ["About 30 mL three or four times daily is used in some units; no trial supports a set dose"])),
           D("Acute angle-closure glaucoma, short term", ("Oral", ["1 to 1.5 g/kg once, before surgery or laser"])),
           D("Constipation", ("Rectal", ["One 4 g suppository when needed"]))],
    paeds_note="Oral glycerol has been tried in childhood bacterial meningitis with mixed results; not routine.",
    renal=["Avoid in anuria or severe kidney failure"], hepatic=["Slower metabolism; watch glucose"],
    pregnancy=["Little data; use only if needed"], lactation=["No data"],
    moa="Raises blood osmolality and draws water out of brain and eye. Some enters the brain and is used as fuel, which may blunt its effect.",
    adverse={"common": ["Nausea, vomiting, headache (oral)", "High blood glucose"], "serious": ["Haemolysis with blood in the urine (IV)", "Kidney injury", "Hyperosmolar state", "Fluid overload", "Rebound rise in ICP"]},
    interactions=["Other osmotic agents and loop diuretics: more dehydration", "Insulin and other diabetes medicines: glucose rises"],
    contra=["Anuria, severe dehydration or pulmonary oedema", "Active intracranial bleeding outside surgery is a listed bar for osmotic agents on some labels"], cautions=["Diabetes", "Heart or kidney failure"],
    admin=["Use only a sterile IV product made for infusion, 10% in saline or saline with glucose", "Mix oral glycerol with juice to hide the sweetness"],
    monitor=["Urine colour, haemoglobin and creatinine", "Glucose, sodium and osmolality", "Fluid balance"], refs=["r8_glycerol"],
    check=["No US or UK IV label exists: the IV, oral and glaucoma doses are from trials and general references, not a label", "Check that your hospital stocks a product for IV use"])

add("rabies-vaccine", "Rabies vaccine (anti-rabies vaccine)", "Inactivated viral vaccine (cell culture)",
    [("Antibody appears", "About 7 to 14 days after the first dose"), ("Why immunoglobulin is added", "It covers that first gap")], [],
    summary="Prevents rabies after an animal bite if started before symptoms, at any interval after the bite. Wash the wound for 15 minutes first. Bites that break the skin and bleed also need rabies immunoglobulin or monoclonal antibody.",
    adult=[D("After exposure, not vaccinated before", ("Intradermal (India, updated Thai Red Cross)", ["0.1 mL at 2 sites on days 0, 3, 7 and 28 (2-2-2-0-2)"]), ("IM (Essen)", ["1 full vial on days 0, 3, 7, 14 and 28"])),
           D("After exposure, fully vaccinated before", ("Intradermal or IM", ["1 dose on day 0 and day 3; no immunoglobulin"])),
           D("Before exposure (vets, laboratory and animal workers)", ("Intradermal or IM", ["India: 1 dose on days 0, 7 and 21 or 28", "WHO 2018: days 0 and 7"]))],
    paeds=[D("After exposure, any age", ("Intradermal or IM", ["Same doses and days as adults"]))],
    renal=["No change"], hepatic=["No change"],
    pregnancy=["Give when needed: rabies is almost always fatal"], lactation=["Give when needed"],
    moa="Killed rabies virus makes the body produce neutralising antibody before the virus travels along nerves to the brain.",
    adverse={"common": ["Pain, redness and itch at the site", "Headache, fever, tiredness"], "serious": ["Anaphylaxis (rare)", "Guillain-Barré syndrome (very rare reports)"]},
    interactions=["Immunosuppressants and steroids weaken the response: use the full IM course, add immunoglobulin and check antibody", "Never in the same syringe or site as rabies immunoglobulin"],
    contra=["None after exposure"], cautions=["Immunosuppressed patients: intramuscular route and expert advice", "Severe allergy to a past dose: give with resuscitation ready, or change brand type"],
    admin=["Deltoid; in small children the outer thigh. Never the buttock, which gives poor protection", "Reconstitute just before use; intradermal vials: use within 6 to 8 hours", "Category I (touching, licks on intact skin): no vaccine. Category II (nibbles, scratches without bleeding): vaccine. Category III (bites or scratches that bleed, licks on broken skin or mucosa): vaccine and immunoglobulin", "Tetanus cover and wound care; avoid suturing early"],
    monitor=["That every dose is given on time", "Observe the dog or cat for 10 days; stop if it stays healthy and local policy allows", "Antibody level in immunosuppressed patients"],
    refs=["r8_ncdc_rabies", "r8_who_rabies"], check=["WHO also accepts a one-week intradermal course (2 sites on days 0, 3 and 7); India keeps the day 28 dose", "Follow the vaccine's own leaflet for its intradermal licence and storage time"])

add("rabies-immunoglobulin", "Rabies immunoglobulin", "Specific immunoglobulin (passive immunisation)",
    [("Onset", "Immediate, at the wound"), ("Half-life", "Human about 21 days; equine about 14 days")], [],
    summary="Ready-made antibody put into and around the wound for category III bites, once, with the first vaccine dose. It protects during the week before the vaccine works. Not needed if the patient was fully vaccinated before.",
    adult=[D("Category III exposure, not vaccinated before", ("Into and around all wounds, once", ["Human (HRIG): up to 20 IU/kg", "Equine (ERIG): up to 40 IU/kg", "As soon as possible, and no later than day 7 after the first vaccine dose"]))],
    paeds=[D("Category III exposure", ("Into and around all wounds, once", ["Same IU/kg as adults; dilute with saline if the volume is too small for every wound"]))],
    renal=["No change"], hepatic=["No change"], pregnancy=["Give when needed"], lactation=["Give when needed"],
    moa="Neutralises rabies virus in the wound before it enters nerve endings.",
    adverse={"common": ["Pain and swelling at the wound", "Mild fever"], "serious": ["Anaphylaxis (more with equine)", "Serum sickness about a week later (equine)", "Compartment syndrome if too much is forced into a finger or toe"]},
    interactions=["More than the calculated dose weakens the vaccine response", "Live vaccines (measles, varicella): delay by about 3 to 4 months after HRIG"],
    contra=["Previous full rabies vaccination", "More than 7 days after the first vaccine dose"], cautions=["Horse allergy or past horse serum: use human product or monoclonal antibody"],
    admin=["Put as much as possible into the wound; WHO no longer needs the rest given IM at a distance", "Never into a blood vessel, and never in the vaccine's syringe or site", "Have adrenaline ready; WHO does not advise skin testing before ERIG", "If none is available, start the vaccine without delay"],
    monitor=["Watch for 30 to 60 minutes after ERIG", "Finger and toe circulation"], refs=["r8_who_rabies", "r8_ncdc_rabies"],
    check=["Rabies monoclonal antibodies are an alternative with their own doses: read the product leaflet"])

add("cloxacillin", "Cloxacillin", "Penicillinase-resistant penicillin",
    [("Protein binding", "About 94%"), ("Excretion", "Kidney and bile"), ("Half-life", "30 to 60 min")], [],
    summary="India's usual first choice for methicillin-sensitive Staphylococcus aureus (MSSA): skin, bone, spine and bloodstream infection. Equivalent to flucloxacillin. No action against MRSA.",
    adult=[D("Usual infections", ("Oral", ["250 to 500 mg every 6 hours on an empty stomach"]), ("IV or IM", ["250 to 500 mg every 6 hours"])),
           D("Severe infection: bone, spine, endocarditis, bacteraemia", ("IV", ["2 g every 6 hours (MSF guide)", "Up to 2 g every 4 hours is used for endocarditis or brain infection: ask microbiology"]))],
    paeds=[D("Usual infections, up to 20 kg", ("IV or IM", ["25 to 50 mg/kg/day in 4 doses"])), D("Severe infection, over 1 month", ("IV", ["25 to 50 mg/kg every 6 hours, maximum 2 g per dose"]))],
    renal=["No change usually needed"], hepatic=["Lower the dose in combined severe liver and kidney disease"],
    pregnancy=["Used when needed"], lactation=["Compatible"],
    moa="Blocks bacterial cell-wall cross-linking and resists staphylococcal penicillinase.",
    adverse={"common": ["Nausea, diarrhoea", "Rash", "Vein irritation"], "serious": ["Anaphylaxis", "Hepatitis or cholestatic jaundice", "Kidney inflammation", "Low neutrophils in long courses", "Seizures at very high doses"]},
    interactions=["Probenecid raises its level", "Warfarin: INR may fall", "Methotrexate: cleared more slowly"],
    contra=["Penicillin allergy"], cautions=["Past jaundice with a penicillin", "Newborns: may displace bilirubin"],
    admin=["Oral: 1 hour before or 2 hours after food", "IV over 30 to 60 minutes"], monitor=["Blood count and liver tests weekly in long courses", "Repeat blood cultures in bacteraemia"],
    refs=["r8_cloxacillin"], check=["The Canadian label caps adults at 6 g/day; the 8 to 12 g/day used in severe infection is guideline and specialist practice"])

add("co-amoxiclav", "Co-amoxiclav (amoxicillin-clavulanate)", "Penicillin with beta-lactamase inhibitor",
    [("CSF entry", "Poor"), ("Excretion", "Kidney (amoxicillin); kidney and liver (clavulanate)"), ("Half-life", "About 1 h")], [],
    summary="Broad oral and IV penicillin for bites, sinus and ear infection, aspiration and mixed skin infection. Good before planned contaminated head and neck surgery. It reaches CSF poorly, so it is not for meningitis.",
    adult=[D("Treatment, 40 kg or more", ("IV", ["1000 mg/200 mg every 8 hours"]), ("Oral", ["500 mg/125 mg three times daily, or 875 mg/125 mg twice daily"])),
           D("Surgical prophylaxis", ("IV", ["1000 mg/200 mg to 2000 mg/200 mg at induction; repeat in long operations"]))],
    paeds=[D("Treatment, under 40 kg", ("IV", ["3 months and over: 25 mg/5 mg per kg every 8 hours", "Under 3 months or under 4 kg: 25 mg/5 mg per kg every 12 hours"]))],
    renal=["CrCl 10 to 30 mL/min: 1000/200 mg once, then 500/100 mg twice daily", "CrCl under 10 mL/min: 1000/200 mg once, then 500/100 mg once daily"], hepatic=["Use with care; check liver tests"],
    pregnancy=["Used when needed; avoid in preterm waters-broken labour (newborn bowel disease)"], lactation=["Compatible; baby may get loose stools"],
    moa="Amoxicillin blocks cell-wall synthesis. Clavulanate blocks many beta-lactamases that would destroy it.",
    adverse={"common": ["Diarrhoea, nausea", "Thrush, rash"], "serious": ["Cholestatic hepatitis, often after stopping", "Anaphylaxis", "C. difficile colitis", "Severe skin reactions"]},
    interactions=["Warfarin: INR may rise", "Methotrexate: cleared more slowly", "Allopurinol: more rashes"],
    contra=["Penicillin allergy", "Past jaundice with co-amoxiclav"], cautions=["Glandular fever: rash", "Over 65 or courses beyond 14 days: more liver injury"],
    admin=["IV injection over 3 to 4 minutes or infusion over 30 to 40 minutes", "Oral with the start of a meal"], monitor=["Liver tests in long courses", "Kidney function"],
    refs=["r8_coamoxiclav"], check=["Oral doses and the adult kidney table were not read on 27 December 2026"])

add("daptomycin", "Daptomycin", "Lipopeptide antibiotic",
    [("CSF entry", "Poor"), ("Protein binding", "About 90%"), ("Excretion", "Kidney, mostly unchanged"), ("Half-life", "About 8 h")], [],
    summary="Once-daily IV option for MRSA and enterococcal bacteraemia and spinal infection when vancomycin fails or harms the kidneys. Lung surfactant inactivates it, so never for pneumonia. Watch CK.",
    adult=[D("Complicated skin infection", ("IV", ["4 mg/kg once daily for 7 to 14 days"])), D("S. aureus bacteraemia, right-sided endocarditis", ("IV", ["6 mg/kg once daily for 2 to 6 weeks", "8 to 10 mg/kg is often used by specialists (off-label)"])),
           D("Vertebral osteomyelitis or epidural abscess (off-label)", ("IV", ["6 to 8 mg/kg once daily: ask microbiology"]))],
    paeds_note="Licensed from age 1 with higher mg/kg doses that depend on age: use the label table. Avoid under 1 year.",
    renal=["CrCl under 30 mL/min or dialysis: same dose every 48 hours, after dialysis"], hepatic=["No change in mild or moderate impairment"],
    pregnancy=["Limited data; use if needed"], lactation=["Low levels in milk"],
    moa="Inserts into the bacterial membrane with calcium and causes rapid loss of its electrical charge.",
    adverse={"common": ["Diarrhoea, headache", "Raised CK"], "serious": ["Myopathy and rhabdomyolysis", "Eosinophilic pneumonia", "Peripheral neuropathy", "DRESS"]},
    interactions=["Statins: consider pausing", "Falsely raises INR with some reagents: sample just before the dose"],
    contra=["Hypersensitivity"], cautions=["Pneumonia: does not work", "Left-sided endocarditis: not established"],
    admin=["Injection over 2 minutes or infusion over 30 minutes in adults", "Mix only with sodium chloride 0.9%, not glucose, for most products"], monitor=["CK weekly; stop if over 1000 U/L with symptoms, or over 2000 U/L", "Kidney function", "New cough or fever after 2 weeks"],
    refs=["r8_daptomycin"])

add("ertapenem", "Ertapenem", "Carbapenem (no Pseudomonas cover)",
    [("CSF entry", "Poor"), ("Protein binding", "About 95%"), ("Excretion", "Kidney"), ("Half-life", "About 4 h")], [],
    summary="Once-daily carbapenem for ESBL-producing gut bacteria, handy for home IV treatment. Unlike meropenem it misses Pseudomonas and Acinetobacter and does not reach CSF. It sharply lowers valproate.",
    adult=[D("Abdominal, urinary, pelvic, skin infection or pneumonia", ("IV or IM", ["1 g once daily"]))],
    paeds=[D("Same infections, 3 months to 12 years", ("IV or IM", ["15 mg/kg twice daily, maximum 1 g/day"]))],
    renal=["CrCl 30 mL/min or less: 500 mg once daily", "Haemodialysis within 6 hours of the dose: give 150 mg more afterwards"], hepatic=["No change"],
    pregnancy=["Limited data; use if needed"], lactation=["Low levels in milk"],
    moa="Blocks bacterial cell-wall synthesis and resists most beta-lactamases, including ESBL.",
    adverse={"common": ["Diarrhoea, nausea", "Vein irritation, headache"], "serious": ["Seizures and encephalopathy, most in kidney impairment", "Anaphylaxis", "C. difficile colitis"]},
    interactions=["Valproate: level falls within a day or two and seizures return; use another antibiotic", "Probenecid raises its level"],
    contra=["Severe allergy to any beta-lactam", "IM form: allergy to lidocaine-type anaesthetics"], cautions=["Epilepsy or brain lesion", "Meningitis: do not use"],
    admin=["Infuse over 30 minutes in sodium chloride 0.9%; not glucose"], monitor=["Kidney function", "New confusion or jerks"], refs=["r8_ertapenem"])

add("ceftazidime-avibactam", "Ceftazidime-avibactam", "Cephalosporin with beta-lactamase inhibitor (reserve)",
    [("Excretion", "Kidney, unchanged"), ("Half-life", "About 2.7 h")], [],
    summary="Reserve antibiotic for carbapenem-resistant Klebsiella (KPC and OXA-48 types) and resistant Pseudomonas. It fails against NDM enzymes, common in India, unless aztreonam is added. Use with microbiology advice.",
    adult=[D("Abdominal (with metronidazole), urinary or hospital-acquired chest infection", ("IV over 2 hours", ["2.5 g (2 g/0.5 g) every 8 hours"])), D("Resistant ventriculitis or meningitis (off-label)", ("IV over 2 hours", ["2.5 g every 8 hours, usually with a second drug: specialist decision"]))],
    paeds=[D("Same infections, 2 to 17 years", ("IV over 2 hours", ["62.5 mg/kg every 8 hours, maximum 2.5 g; lower doses in infants"]))],
    renal=["CrCl 31 to 50 mL/min: 1.25 g every 8 hours", "CrCl 16 to 30 mL/min: 0.94 g every 12 hours", "CrCl 6 to 15 mL/min: 0.94 g every 24 hours"], hepatic=["No change"],
    pregnancy=["Limited data; use if needed"], lactation=["Ceftazidime passes in small amounts"],
    moa="Ceftazidime blocks cell-wall synthesis. Avibactam blocks class A, class C and some class D beta-lactamases, but not metallo-enzymes such as NDM.",
    adverse={"common": ["Diarrhoea, nausea, vomiting", "Positive Coombs test"], "serious": ["Encephalopathy, jerks and seizures if not reduced in kidney failure", "Anaphylaxis", "C. difficile colitis"]},
    interactions=["Probenecid: avoid", "Can give false urine glucose readings with copper tests"], contra=["Serious cephalosporin allergy"], cautions=["Changing kidney function: check daily and re-dose"],
    admin=["Always over 2 hours"], monitor=["Creatinine daily while unstable", "Sensitivity report, including enzyme type"], refs=["r8_avycaz"])

add("tigecycline", "Tigecycline", "Glycylcycline antibiotic (reserve)",
    [("CSF entry", "Poor"), ("Tissue spread", "Very wide; low blood level"), ("Excretion", "Bile"), ("Half-life", "About 42 h")], [],
    summary="Broad reserve drug for resistant abdominal and skin infection, including Acinetobacter and MRSA. Deaths were slightly higher than with other antibiotics, so use only when better options are gone. Poor for blood, urine and CSF.",
    adult=[D("Complicated abdominal or skin infection", ("IV", ["100 mg once, then 50 mg every 12 hours", "Twice these doses are used by specialists for resistant organisms (off-label)"]))],
    paeds_note="Avoid under 8 years (teeth and bone). Older children only when nothing else works.",
    renal=["No change"], hepatic=["Child-Pugh C: 100 mg once, then 25 mg every 12 hours"],
    pregnancy=["Avoid: affects teeth and bone"], lactation=["Avoid longer courses"],
    moa="Binds the bacterial 30S ribosome and avoids the usual tetracycline resistance pumps.",
    adverse={"common": ["Nausea and vomiting in about a quarter", "Diarrhoea"], "serious": ["Higher overall mortality", "Low fibrinogen and bleeding", "Pancreatitis", "Liver injury"]},
    interactions=["Warfarin: check INR", "Ciclosporin and tacrolimus: levels rise"], contra=["Hypersensitivity, including to tetracyclines"], cautions=["Bacteraemia: blood levels are low", "Ventilator pneumonia: worse outcomes"],
    boxed=["Higher all-cause mortality than comparators: keep for when alternatives are unsuitable"],
    admin=["Infuse over 30 to 60 minutes", "Solution should be yellow to orange"], monitor=["Fibrinogen and clotting tests before and during treatment", "Liver tests, lipase if abdominal pain"], refs=["r8_tigecycline"])

add("minocycline", "Minocycline", "Tetracycline antibiotic",
    [("CSF entry", "Better than other tetracyclines"), ("Metabolism", "Liver"), ("Half-life", "11 to 23 h")], [],
    summary="Tetracycline with good tissue spread, for acne, MRSA skin infection and some resistant Acinetobacter. Two neurological effects matter: dizziness, and raised intracranial pressure with papilloedema.",
    adult=[D("Usual infections", ("Oral or IV", ["200 mg once, then 100 mg every 12 hours", "IV maximum 400 mg in 24 hours"]))],
    paeds=[D("Usual infections, over 8 years", ("Oral or IV", ["4 mg/kg once, then 2 mg/kg every 12 hours; not above the adult dose"]))],
    renal=["Maximum 200 mg in 24 hours"], hepatic=["Use with care"], pregnancy=["Avoid: affects teeth and bone"], lactation=["Avoid longer courses"],
    moa="Binds the bacterial 30S ribosome and stops protein synthesis.",
    adverse={"common": ["Dizziness, vertigo", "Nausea", "Skin or gum darkening with long use"], "serious": ["Raised ICP with visual loss", "Autoimmune hepatitis or lupus", "DRESS"]},
    interactions=["Isotretinoin and other retinoids: more raised ICP", "Antacids, iron and calcium block absorption", "Warfarin: INR may rise"],
    contra=["Tetracycline allergy"], cautions=["Past idiopathic intracranial hypertension", "Children under 8 years"], admin=["Swallow upright with water", "IV over 60 minutes"],
    monitor=["Headache or blurred vision: check for papilloedema", "Liver tests and ANA in long courses"], refs=["r8_minocin"])

add("chloramphenicol", "Chloramphenicol", "Amphenicol antibiotic",
    [("CSF entry", "Excellent"), ("Metabolism", "Liver, by glucuronidation"), ("Half-life", "About 4 h")], ["meningitis"],
    summary="Old drug with excellent brain and CSF entry. Now a fallback for bacterial meningitis or brain abscess when severe allergy rules out beta-lactams. Rare, unpredictable aplastic anaemia limits it.",
    adult=[D("Meningitis or serious infection when safer drugs cannot be used", ("IV", ["50 mg/kg/day in 4 doses (12.5 mg/kg every 6 hours); UK label 1 g every 6 to 8 hours", "Up to 100 mg/kg/day in resistant infection; reduce as soon as possible"]))],
    paeds=[D("Serious infection", ("IV", ["Children: 50 mg/kg/day in 4 doses", "Newborns: 25 mg/kg/day in 4 doses, with blood levels"]))],
    renal=["No set change; watch the blood count"], hepatic=["Lower the dose and check levels"], pregnancy=["Avoid near birth (grey baby syndrome)"], lactation=["Avoid"],
    moa="Binds the bacterial 50S ribosome and stops protein synthesis. It kills the common meningitis bacteria.",
    adverse={"common": ["Nausea, diarrhoea", "Dose-related, reversible marrow suppression"], "serious": ["Aplastic anaemia, not dose-related, often fatal", "Grey baby syndrome", "Optic and peripheral neuropathy in long courses"]},
    interactions=["Raises phenytoin and warfarin", "Phenobarbital and rifampicin lower its level", "Other marrow-suppressing drugs: avoid"],
    contra=["Past reaction to chloramphenicol", "Minor infections or prophylaxis"], cautions=["Newborns", "G6PD deficiency"],
    boxed=["Serious and fatal blood disorders, including aplastic anaemia, after short or long courses"], admin=["IV injection over at least 1 minute as a 10% solution"],
    monitor=["Blood count before and every 2 days", "Peak level about 10 to 20 mg/L in newborns and long courses", "Vision in long courses"], refs=["r8_chloramphenicol"])

add("caspofungin", "Caspofungin", "Echinocandin antifungal",
    [("CSF entry", "Poor"), ("Protein binding", "About 97%"), ("Metabolism", "Liver, slow breakdown; not CYP"), ("Half-life", "9 to 11 h, then a longer phase")], [],
    summary="First choice for Candida in the blood of ICU patients. Few interactions and kind to kidneys. It does not reach brain, eye or urine well, so not for fungal meningitis.",
    adult=[D("Invasive candidiasis, or fungal cover in neutropenic fever", ("IV", ["70 mg on day 1, then 50 mg once daily", "Over 80 kg: 70 mg daily (UK label)"])), D("Invasive aspergillosis when other drugs fail", ("IV", ["70 mg on day 1, then 50 mg once daily"]))],
    paeds=[D("Same infections, 3 months to 17 years", ("IV", ["70 mg/m² on day 1, then 50 mg/m² once daily; maximum 70 mg"]))],
    renal=["No change"], hepatic=["Moderate impairment: 70 mg on day 1, then 35 mg once daily", "Severe: no data"], pregnancy=["Harmful in animals; use only if essential"], lactation=["Not known"],
    moa="Blocks glucan synthase, so the fungal cell wall weakens and bursts.",
    adverse={"common": ["Fever, chills, rash", "Raised liver enzymes", "Low potassium"], "serious": ["Anaphylaxis", "Hepatitis", "Severe skin reactions"]},
    interactions=["Phenytoin, carbamazepine and dexamethasone: consider 70 mg daily", "Rifampicin: 70 mg daily", "Ciclosporin: liver enzymes rise", "Tacrolimus: level falls"],
    contra=["Hypersensitivity to an echinocandin"], cautions=["Brain, eye or urinary Candida: choose another drug"], admin=["Infuse over about 1 hour", "Never dilute in glucose"],
    monitor=["Liver tests, potassium", "Repeat blood cultures; eye examination in candidaemia"], refs=["r8_caspofungin"])

add("posaconazole", "Posaconazole", "Triazole antifungal (broad spectrum)",
    [("CSF entry", "Low but useful in case reports"), ("Metabolism", "Liver, UGT; strong CYP3A4 blocker"), ("Half-life", "About 26 to 31 h")], [],
    summary="Broad azole covering moulds, including Mucorales. Used as step-down or salvage after amphotericin in rhino-orbital-cerebral mucormycosis, and for aspergillosis. Never with vincristine if avoidable.",
    adult=[D("Invasive aspergillosis", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily for 6 to 12 weeks"])), D("Mucormycosis, after or with amphotericin (off-label)", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily"])), D("Prevention in severe immunosuppression", ("IV or delayed-release tablet", ["300 mg twice on day 1, then 300 mg once daily"]))],
    paeds_note="Licensed in children, with doses that differ by product, age and weight: use the label.",
    renal=["Tablets: no change", "IV: avoid if eGFR is under 50 mL/min (carrier builds up)"], hepatic=["No set change; watch liver tests"], pregnancy=["Harmful in animals; avoid"], lactation=["Avoid"],
    moa="Blocks fungal lanosterol demethylase, stopping ergosterol production.",
    adverse={"common": ["Nausea, diarrhoea", "Low potassium", "Headache"], "serious": ["Liver injury", "QT prolongation", "High blood pressure with low potassium (pseudoaldosteronism)"]},
    interactions=["Vincristine: severe neurotoxicity; only if no alternative", "Phenytoin and rifabutin lower its level: avoid", "Statins (simvastatin, atorvastatin), ergots and sirolimus: contraindicated", "Raises midazolam, fentanyl, tacrolimus"],
    contra=["Azole allergy", "The drugs named above as contraindicated"], cautions=["QT prolongation or low potassium or magnesium"], admin=["Tablets and suspension are not interchangeable", "IV through a central line over 90 minutes with a filter"],
    monitor=["Trough after 5 to 7 days: above 1 mg/L for treatment", "Potassium, magnesium, ECG, liver tests"], refs=["r8_posaconazole"])

add("cangrelor", "Cangrelor", "P2Y12 receptor antagonist (IV)",
    [("Onset", "Within 2 min"), ("Metabolism", "Broken down in blood; not by liver or kidney"), ("Half-life", "3 to 6 min"), ("Offset", "Platelets normal within 1 h")], ["inr-anaes"],
    summary="IV antiplatelet that works at once and wears off within an hour. Licensed for coronary stenting. Neurointervention teams use it off-label for emergency carotid or intracranial stents, when bleeding may force a quick stop.",
    adult=[D("Coronary intervention (label)", ("IV", ["30 micrograms/kg bolus, then 4 micrograms/kg/min for at least 2 hours or the procedure"])), D("Emergency neurovascular stenting (off-label)", ("IV", ["Lower doses are often used, guided by platelet tests: follow your unit's protocol"])),
           D("Changing to an oral drug", ("Oral", ["Ticagrelor 180 mg during or after the infusion", "Clopidogrel 600 mg or prasugrel 60 mg only after it stops"]))],
    paeds_note="Not established in children.", renal=["No change"], hepatic=["No change"], pregnancy=["Little data; stop 1 hour before birth or neuraxial block"], lactation=["Not known"],
    moa="Reversibly blocks the platelet P2Y12 receptor for ADP.", adverse={"common": ["Bleeding", "Breathlessness"], "serious": ["Intracranial or major bleeding", "Anaphylaxis", "Stent clot if the oral drug is late"]},
    interactions=["Clopidogrel and prasugrel do not work if given during the infusion", "Heparin and other antithrombotics: more bleeding"], contra=["Significant active bleeding", "Hypersensitivity", "Past stroke or TIA (European label)"], cautions=["Recent infarct or haemorrhage"],
    admin=["Dedicated line", "Usual dilution 200 micrograms/mL"], monitor=["Neurological checks", "Platelet function test if available"], refs=["r8_cangrelor"], check=["The European restriction on past stroke or TIA was not read on 27 December 2026"])

add("rosuvastatin", "Rosuvastatin", "HMG-CoA reductase inhibitor (statin)",
    [("Metabolism", "Little, CYP2C9"), ("Excretion", "Mostly faeces"), ("Half-life", "About 19 h")], ["stroke-secondary"],
    summary="Strong statin for prevention after ischaemic stroke. Blood levels run higher in Asian patients, so start at 5 mg. Fewer CYP3A4 interactions than atorvastatin.",
    adult=[D("Raised cholesterol; prevention after stroke or heart disease", ("Oral", ["5 to 40 mg once daily, any time of day", "Asian patients: start 5 mg; weigh risk before going above 20 mg"]))],
    paeds_note="Licensed for familial hypercholesterolaemia from age 7 or 8; specialist use.",
    renal=["CrCl under 30 mL/min, not on dialysis: start 5 mg, maximum 10 mg"], hepatic=["Contraindicated in acute liver failure or decompensated cirrhosis"], pregnancy=["Stop in pregnancy for most patients"], lactation=["Not recommended"],
    moa="Blocks cholesterol production in the liver, which then clears more LDL from blood.", adverse={"common": ["Muscle aches, headache", "Nausea, constipation"], "serious": ["Rhabdomyolysis", "Liver injury", "New diabetes", "Protein in urine at 40 mg", "Immune-mediated myopathy; worsening myasthenia (rare)"]},
    interactions=["Ciclosporin: maximum 5 mg", "Gemfibrozil: avoid; otherwise maximum 10 mg", "Antacids: 2 hours apart", "Warfarin: INR rises"],
    contra=["Acute liver failure or decompensated cirrhosis"], cautions=["Hypothyroidism, older age, kidney disease", "Recent lobar brain haemorrhage: weigh benefit"], admin=["With or without food"], monitor=["LDL at 4 to 12 weeks", "CK only if muscle symptoms", "Liver tests at baseline"], refs=["r8_rosuvastatin"])

add("esomeprazole", "Esomeprazole", "Proton pump inhibitor",
    [("Metabolism", "Liver, CYP2C19 and CYP3A4"), ("Half-life", "About 1 to 1.5 h; effect lasts over 24 h")], [],
    summary="Acid suppressant for reflux, ulcers and bleeding ulcers, and to prevent stress ulcers in high-risk ICU patients. It weakens clopidogrel, so pantoprazole is the usual choice after stroke or stenting.",
    adult=[D("Reflux oesophagitis when tablets are not possible", ("IV", ["20 or 40 mg once daily, for up to 10 days"])), D("After endoscopic treatment of a bleeding ulcer", ("IV", ["80 mg over 30 minutes, then 8 mg/hour for 71.5 hours"])),
           D("Reflux or ulcer healing", ("Oral", ["20 to 40 mg once daily, before food"])), D("Stress ulcer prevention in the ICU (off-label)", ("IV or oral", ["40 mg once daily while risk factors last"]))],
    paeds=[D("Reflux oesophagitis, 1 to 17 years", ("IV", ["Under 55 kg: 10 mg once daily", "55 kg or more: 20 mg once daily"]))],
    renal=["No change"], hepatic=["Severe impairment: maximum 20 mg/day; bleeding ulcer infusion 4 mg/hour (6 mg/hour if mild or moderate)"], pregnancy=["Used when needed"], lactation=["Low levels in milk"],
    moa="Permanently blocks the acid pump in stomach parietal cells.", adverse={"common": ["Headache, diarrhoea, nausea"], "serious": ["C. difficile infection", "Low magnesium, with seizures", "Kidney inflammation", "Fractures and low B12 with long use"]},
    interactions=["Clopidogrel: weaker effect; avoid", "Raises phenytoin, diazepam and citalopram", "Methotrexate: slower clearance", "Rifampicin lowers its level"], contra=["PPI hypersensitivity"], cautions=["Stop when the reason has gone"],
    admin=["IV over at least 3 minutes, or infusion", "Tablets can be dispersed for a feeding tube"], monitor=["Magnesium in long use", "Need for it at each ward round"], refs=["r8_esomeprazole"], check=["Oral and ICU doses are usual practice and were not read on 27 December 2026"])

add("domperidone", "Domperidone", "Dopamine D2 antagonist (outside the brain)",
    [("Brain entry", "Very little"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "7 to 9 h")], ["pd-treatment"],
    summary="Antiemetic of choice in Parkinson's disease, because it hardly enters the brain and does not worsen movement. It can prolong the QT interval, so keep the dose low, the course short and check interactions.",
    adult=[D("Nausea and vomiting, including with levodopa or apomorphine", ("Oral", ["10 mg up to three times daily before meals; maximum 30 mg/day", "Usually no longer than 1 week; longer in Parkinson's disease only with ECG review"]))],
    paeds_note="UK label: not effective under 12 years; same dose from 12 years if 35 kg or more.",
    renal=["Severe impairment: give once or twice daily"], hepatic=["Contraindicated in moderate or severe impairment"], pregnancy=["Little data; avoid unless needed"], lactation=["Low levels in milk; QT concerns"],
    moa="Blocks D2 receptors in the gut and the vomiting centre, which lies outside the blood-brain barrier.", adverse={"common": ["Dry mouth", "Breast tenderness or milk"], "serious": ["Ventricular arrhythmia, sudden death", "Movement reactions (rare)"]},
    interactions=["Macrolides, azoles and other CYP3A4 blockers that prolong QT: contraindicated", "Ondansetron, haloperidol, citalopram, amiodarone: more QT risk"],
    contra=["Prolonged QT, heart failure or conduction disease", "Prolactinoma", "Gut bleeding, blockage or perforation", "Moderate or severe liver disease"], cautions=["Over 60 years", "Low potassium or magnesium"],
    admin=["15 to 30 minutes before food"], monitor=["ECG before and after starting if risk factors", "Potassium and magnesium"], refs=["r8_domperidone"])

add("macrogol", "Macrogol 3350 (polyethylene glycol)", "Osmotic laxative",
    [("Absorption", "Almost none"), ("Onset", "1 to 3 days")], [],
    summary="Laxative of choice for neurogenic bowel, opioid constipation and long ICU stays. Causes less wind than lactulose. Straining raises ICP, so prevent constipation early in brain injury.",
    adult=[D("Constipation", ("Oral, sachet of about 13.8 g", ["1 to 3 sachets daily in divided doses, each in 125 mL water", "Long term: 1 to 2 sachets daily"])), D("Faecal impaction", ("Oral", ["8 sachets in 1 litre of water within 6 hours, daily for up to 3 days"]))],
    paeds_note="Children under 12 need the paediatric half-strength product and its own dose steps.",
    renal=["No change; impaction dose: no data"], hepatic=["No change"], pregnancy=["Can be used"], lactation=["Can be used"], moa="Holds water in the bowel, softening and enlarging the stool.",
    adverse={"common": ["Bloating, cramps, diarrhoea", "Nausea"], "serious": ["Electrolyte disturbance with impaction doses", "Aspiration if swallowing is unsafe"]},
    interactions=["Starch-based thickeners turn thin: aspiration risk in dysphagia", "Antiepileptic absorption may fall briefly during impaction doses"], contra=["Bowel obstruction or perforation, ileus", "Severe inflammatory bowel disease, toxic megacolon"], cautions=["Dysphagia or reduced consciousness: give by tube", "Heart failure: not more than 2 sachets in an hour"],
    admin=["Can go down a feeding tube"], monitor=["Bowel chart", "Electrolytes in impaction treatment"], refs=["r8_macrogol"])

add("solifenacin", "Solifenacin", "Antimuscarinic (bladder, M3-selective)",
    [("Bioavailability", "About 90%"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "45 to 68 h")], [],
    summary="Once-daily bladder drug with less dry mouth than oxybutynin. Useful for urgency in multiple sclerosis, Parkinson's disease and after spinal injury, once a residual volume is checked.",
    adult=[D("Overactive bladder", ("Oral", ["5 mg once daily; 10 mg if needed and tolerated"])), D("Neurogenic detrusor overactivity (off-label)", ("Oral", ["5 to 10 mg once daily, often with intermittent catheterisation"]))],
    paeds_note="Tablets are not established in children.", renal=["CrCl under 30 mL/min: maximum 5 mg"], hepatic=["Moderate impairment: maximum 5 mg", "Severe: not recommended"], pregnancy=["Avoid unless needed"], lactation=["Avoid"],
    moa="Blocks M3 receptors on bladder muscle, so it contracts less during filling.", adverse={"common": ["Dry mouth, constipation", "Blurred vision"], "serious": ["Urinary retention", "Confusion", "QT prolongation", "Angioedema", "Bowel obstruction"]},
    interactions=["Strong CYP3A4 blockers (ketoconazole, clarithromycin): maximum 5 mg", "Other anticholinergics: additive", "Cholinesterase inhibitors: oppose each other"],
    contra=["Urinary or gastric retention", "Uncontrolled narrow-angle glaucoma", "Myasthenia gravis (UK label)"], cautions=["Dementia", "Long QT"], admin=["Swallow whole, with or without food"], monitor=["Residual volume", "Bowels, cognition"], refs=["r8_solifenacin"])

add("denosumab", "Denosumab", "RANK ligand antibody (bone)",
    [("Route", "Subcutaneous"), ("Metabolism", "Broken down as a protein; no kidney clearance"), ("Half-life", "About 25 to 28 days")], ["spinal-emergencies"],
    summary="Injection that prevents fractures from bone metastases and treats osteoporosis. It works in kidney failure, where zoledronic acid cannot, but low calcium is then common. Stopping it suddenly can cause several vertebral fractures.",
    adult=[D("Bone metastases or myeloma (120 mg product)", ("SC", ["120 mg every 4 weeks, with calcium and vitamin D"])), D("Giant cell tumour of bone, including spine", ("SC", ["120 mg every 4 weeks, plus 120 mg on days 8 and 15 of the first month"])), D("Osteoporosis (60 mg product)", ("SC", ["60 mg every 6 months, with calcium 1000 mg and vitamin D 400 units daily"]))],
    paeds_note="Only for giant cell tumour in teenagers whose bones have stopped growing.",
    renal=["No dose change; CrCl under 30 mL/min: high risk of severe low calcium"], hepatic=["Not studied"], pregnancy=["Harmful: use contraception during and for 5 months after"], lactation=["Not known"],
    moa="Binds RANK ligand, so osteoclasts do not form or work.", adverse={"common": ["Back, muscle or limb pain", "Tiredness, nausea"], "serious": ["Severe low calcium with seizures or arrhythmia", "Osteonecrosis of the jaw", "Atypical thigh fractures", "Several vertebral fractures after stopping", "Serious infection"]},
    interactions=["Other calcium-lowering drugs: more low calcium", "Never both denosumab products together"], contra=["Low calcium until corrected", "Pregnancy (osteoporosis product)"], cautions=["Dental work: finish first"],
    boxed=["Osteoporosis product: severe low calcium in advanced kidney disease"], admin=["Upper arm, thigh or abdomen", "Do not delay the 6-monthly dose; plan a bisphosphonate when stopping"], monitor=["Calcium before each dose, and within 2 weeks in kidney disease", "Teeth, thigh pain"], refs=["r8_denosumab"])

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
