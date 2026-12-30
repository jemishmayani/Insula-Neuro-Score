# -*- coding: utf-8 -*-
"""Batch d03: analgesics, local anaesthetics, neuromuscular blockers and reversal, vasopressors and inotropes.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d03_apap_susp_uk": "Paracetamol 120 mg/5 ml Oral Suspension (Pinewood Laboratories, PL 04917/0083) SmPC, electronic Medicines Compendium, text revised 10 Jan 2026.",
    "d03_ibu_susp_uk": "Nurofen for Children Orange 3 months to 12 years (ibuprofen 100 mg/5 ml oral suspension) SmPC, Reckitt Benckiser Healthcare (UK), electronic Medicines Compendium, revised 6 Feb 2025.",
    "d03_aha_pals2025": "American Heart Association. Part 8: Pediatric Advanced Life Support, and the Pediatric Cardiac Arrest Algorithm. 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care. Circulation. 2025.",
}

_NSAID_BOX = "The US label of every NSAID warns of serious thrombotic events (heart attack and stroke), and of serious bleeding, ulceration and perforation of the gut. It must not be used for pain around CABG surgery."

DETAIL = {
    # ------------------------------------------------------------------ analgesics
    "paracetamol": {
        "summary": "Paracetamol relieves pain and lowers fever and is not an opioid. It is the base of combined pain relief after craniotomy and spine surgery, and the usual first drug for fever in brain injury. It does not affect platelets, so it adds no bleeding risk.",
        "adult": [
            {"for": "Pain after craniotomy or spine surgery, and fever in neurocritical care", "routes": [
                {"route": "IV infusion (10 mg/mL)", "lines": ["50 kg or more: 1 g over 15 minutes every 6 hours (or 650 mg every 4 hours)", "Under 50 kg: 15 mg/kg every 6 hours, maximum 750 mg per dose", "Daily maximum 4 g from all sources (US label 75 mg/kg/day under 50 kg; UK SmPC 60 mg/kg/day for 33 to 50 kg)", "Give regularly, started during surgery, with an NSAID unless contraindicated (PROSPECT)"]},
                {"route": "Oral", "lines": ["500 mg to 1 g every 4 to 6 hours, at least 4 hours apart", "Maximum 4 g in 24 hours", "Indian tablets come as 500 mg and 650 mg: count every strength and combination product toward the daily total"]},
            ]},
            {"for": "Risk factors for liver injury (alcohol, malnutrition, dehydration, liver disease)", "routes": [
                {"route": "IV or oral", "lines": ["Maximum 3 g in 24 hours (UK SmPC)"]},
            ]},
            {"for": "Headache, low back pain and other mild to moderate pain", "routes": [
                {"route": "Oral", "lines": ["1 g every 4 to 6 hours as needed, maximum 4 g/day", "For low back pain, NICE advises against paracetamol alone; combine with other treatment"]},
            ]},
        ],
        "paeds": [
            {"for": "Fever or pain", "routes": [
                {"route": "IV infusion over 15 minutes", "lines": ["Neonates (32 weeks gestation or more) to 28 days: 12.5 mg/kg every 6 hours, maximum 50 mg/kg/day", "29 days to under 2 years: 15 mg/kg every 6 hours, maximum 60 mg/kg/day", "2 to 12 years: 15 mg/kg every 6 hours or 12.5 mg/kg every 4 hours, maximum 750 mg per dose and 75 mg/kg/day", "Draw the dose into a syringe; the 100 mL bag is not for patients under 50 kg"]},
                {"route": "Oral suspension (120 mg/5 mL)", "lines": ["UK label by age: 3 to 6 months 60 mg; 6 to 24 months 120 mg; 2 to 4 years 180 mg; 4 to 6 years 240 mg", "Each dose at least 4 hours apart, no more than 4 doses in 24 hours", "Not under 2 months; 2 to 3 months only if over 4 kg and born after 37 weeks", "Weight-based 15 mg/kg per dose is the common Indian practice"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "CrCl 30 mL/min or less: give IV doses at least 6 hours apart",
            "In severe impairment consider a lower total daily dose (US label).",
        ],
        "hepatic": [
            "The IV form is contraindicated in severe hepatic impairment or severe active liver disease.",
            "In mild to moderate liver disease or chronic alcohol use the maximum is 3 g/day. Monitor liver tests.",
        ],
        "pregnancy": [
            "It is the painkiller of choice in pregnancy. Use the lowest effective dose for the shortest time.",
            "Large epidemiological studies show no clear link with birth defects or miscarriage.",
        ],
        "lactation": [
            "Small amounts pass into milk (about 1 to 2% of the maternal dose). It is compatible with breastfeeding.",
        ],
        "moa": "It relieves pain and lowers fever in the brain, probably through central COX inhibition and descending serotonergic pathways. It has little anti-inflammatory effect elsewhere and no effect on platelets.",
        "adverse": {
            "common": [
                "With IV use nausea and vomiting may occur.",
                "Headache and poor sleep may occur.",
                "Blood pressure may fall during an IV infusion, mainly in the critically ill.",
            ],
            "serious": [
                "Overdose, or lower doses with risk factors, can injure the liver and cause acute liver failure.",
                "Confusing mg with mL of the IV solution can cause a tenfold overdose, mostly in infants.",
                "Stevens-Johnson syndrome, toxic epidermal necrolysis and acute generalised exanthematous pustulosis are rare.",
                "Anaphylaxis is rare.",
                "With flucloxacillin or in malnourished patients metabolic acidosis with a high anion gap (pyroglutamic acidosis) can occur.",
            ],
        },
        "interactions": [
            "With warfarin regular use for several days can raise the INR.",
            "Flucloxacillin can cause pyroglutamic acidosis with it, mainly in sepsis, malnutrition or kidney disease.",
            "Other products that contain paracetamol can cause an unintended overdose.",
            "Phenytoin, carbamazepine, phenobarbital and isoniazid may raise the risk of liver injury.",
            "Metoclopramide speeds its absorption by mouth, and colestyramine reduces it.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to paracetamol.",
            "Do not give the IV form in severe hepatic impairment or severe active liver disease.",
        ],
        "cautions": [
            "Take care at a weight under 50 kg, and in chronic malnutrition, dehydration or chronic alcohol use.",
            "Take care in severe renal impairment.",
            "Take care with prolonged high-dose use.",
        ],
        "boxed": [
            "The US warning on the IV form is for medication errors and liver toxicity. Dose by weight under 50 kg, and keep the total from all sources within the daily maximum.",
        ],
        "admin": [
            "Infuse the IV form over 15 minutes. The solution is 10 mg/mL, so prescribe in mg and convert to mL with care.",
            "For doses under 60 mL use a syringe pump rather than the bag.",
            "Do not give IV and oral doses together beyond the daily maximum.",
            "By mouth give it with or without food.",
        ],
        "monitor": [
            "Add up the total daily dose from all routes and products.",
            "Weigh the patient before IV dosing.",
            "In prolonged use or with risk factors check liver tests.",
            "Follow temperature and pain scores.",
        ],
        "refs": ["an_apap_iv", "an_apap_iv_uk", "an_apap_oral", "d03_apap_susp_uk", "an_mhra_apap", "an_prospect_cranio", "an_prospect_spine", "an_nice_lbp"],
        "check": ["Oral 15 mg/kg per dose in children is common practice. The UK suspension label doses by age band", "The interaction with enzyme-inducing antiepileptics and isoniazid rests on general teaching"],
    },

    "ibuprofen": {
        "summary": "Ibuprofen is a non-selective NSAID for mild to moderate pain, fever and inflammation. By mouth or IV it is part of combined pain relief after spine surgery. It is a first choice for acute low back pain and headache.",
        "adult": [
            {"for": "Acute and postoperative pain, including after spine surgery", "routes": [
                {"route": "Oral", "lines": ["400 mg every 4 to 6 hours as needed, with food", "Maximum 3200 mg/day under prescription; keep courses short"]},
                {"route": "IV infusion", "lines": ["400 to 800 mg over at least 30 minutes every 6 hours as needed", "Maximum 3200 mg/day; hydrate the patient first"]},
            ]},
            {"for": "Fever", "routes": [
                {"route": "IV infusion", "lines": ["400 mg, then 400 mg every 4 to 6 hours or 100 to 200 mg every 4 hours as needed"]},
            ]},
            {"for": "Acute low back pain, sciatica, migraine and tension-type headache", "routes": [
                {"route": "Oral", "lines": ["400 mg every 4 to 6 hours for a short course; NSAIDs are preferred over paracetamol for low back pain (NICE, ACP)"]},
            ]},
            {"for": "Rheumatoid arthritis and osteoarthritis", "routes": [
                {"route": "Oral", "lines": ["1200 to 3200 mg/day in 3 or 4 divided doses"]},
            ]},
        ],
        "paeds": [
            {"for": "Fever or pain", "routes": [
                {"route": "IV infusion over at least 10 minutes", "lines": ["3 to under 6 months: 10 mg/kg as a single dose only, maximum 100 mg", "6 months to under 12 years: 10 mg/kg every 4 to 6 hours, maximum 400 mg per dose", "12 to 17 years: 400 mg every 4 to 6 hours", "Daily maximum 40 mg/kg or 2400 mg, whichever is less"]},
                {"route": "Oral suspension (100 mg/5 mL)", "lines": ["20 to 30 mg/kg/day in divided doses every 6 to 8 hours, at least 4 hours apart", "Not under 3 months or under 5 kg unless advised by a doctor"]},
            ]},
            {"for": "Juvenile idiopathic arthritis (specialist)", "routes": [
                {"route": "Oral", "lines": ["30 to 40 mg/kg/day in 3 or 4 divided doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "In advanced renal disease avoid it unless the benefit outweighs the risk.",
            "Correct dehydration first. In older, dehydrated or ICU patients monitor creatinine and potassium.",
            "It is contraindicated in renal failure (UK label).",
        ],
        "hepatic": [
            "It is contraindicated in severe hepatic failure (UK label).",
            "Stop it if liver tests keep rising.",
        ],
        "pregnancy": [
            "From 20 to 30 weeks use it only if needed, at the lowest dose for the shortest time. It can reduce amniotic fluid and harm the fetal kidney.",
            "Avoid it from about 30 weeks, because the ductus arteriosus can close early. In the UK it is contraindicated in the third trimester.",
        ],
        "lactation": [
            "Very low amounts pass into milk, and no harm to infants has been reported. It is suitable during breastfeeding.",
        ],
        "moa": "It reversibly inhibits COX-1 and COX-2, so less prostaglandin is made and pain, inflammation and fever settle. Blocking COX-1 also reduces platelet aggregation, the protection of the stomach and, when volume is low, blood flow to the kidney.",
        "adverse": {
            "common": [
                "Indigestion, nausea, wind and abdominal pain are common.",
                "Headache and dizziness may occur.",
                "Fluid may be retained, with mild oedema.",
            ],
            "serious": [
                "The gut can ulcerate, bleed and perforate.",
                "Myocardial infarction and stroke can occur, more often with high doses and long use. Hypertension and heart failure can occur.",
                "Acute kidney injury and hyperkalaemia can occur.",
                "In aspirin-sensitive asthma bronchospasm can occur.",
                "Serious skin reactions, DRESS and anaphylaxis are rare.",
            ],
        },
        "interactions": [
            "Anticoagulants, antiplatelets, SSRIs and SNRIs add to bleeding.",
            "It may weaken the antiplatelet effect of low-dose aspirin, so avoid regular use together.",
            "It weakens ACE inhibitors, ARBs and diuretics, and acute kidney injury can follow.",
            "It raises lithium levels.",
            "It makes methotrexate more toxic.",
            "Corticosteroids add to GI bleeding.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to ibuprofen.",
            "Do not give it if aspirin or another NSAID has caused asthma, urticaria or an allergic reaction.",
            "Do not give it for pain around CABG surgery.",
            "Do not give it in active peptic ulcer or GI bleeding.",
            "Do not give it in severe heart, liver or kidney failure.",
            "Do not give it in the third trimester of pregnancy.",
        ],
        "cautions": [
            "After GI bleeding or ulcer, in older age, or with a steroid or anticoagulant, consider GI protection.",
            "Take care in hypertension, heart failure or cardiovascular disease.",
            "Take care in dehydration and hypovolaemia.",
        ],
        "boxed": [
            "The US class warning is for serious cardiovascular thrombotic events (heart attack, stroke) and serious GI bleeding, ulceration and perforation. It is contraindicated for pain around CABG surgery.",
        ],
        "admin": [
            "By mouth take it with food or milk.",
            "Dilute IV vials (100 mg/mL) to 4 mg/mL or less in 0.9% sodium chloride, 5% glucose or Hartmann's.",
            "Infuse it over at least 30 minutes in adults and at least 10 minutes in children.",
            "Ready-mixed 4 mg/mL bags are for 800 mg doses only. Do not dilute them.",
        ],
        "monitor": [
            "Check creatinine, potassium and urine output.",
            "Check blood pressure.",
            "Look for signs of GI bleeding.",
            "In long use check liver tests.",
        ],
        "refs": ["an_ibu", "an_ibu_iv", "d03_ibu_susp_uk", "an_nice_lbp", "an_acp_lbp", "an_prospect_spine"],
    },

    "diclofenac": {
        "summary": "Diclofenac is a non-selective NSAID used widely in India as tablets, IM injection and IV infusion. It treats musculoskeletal, postoperative and renal colic pain. It carries a higher risk of arterial thrombosis than some NSAIDs. Its IV contraindications cover many neurosurgical patients.",
        "adult": [
            {"for": "Postoperative pain", "routes": [
                {"route": "IV infusion", "lines": ["75 mg infused over 30 minutes to 2 hours; may repeat once after 4 to 6 hours", "Maximum 150 mg in 24 hours and no more than 2 days; never as an IV bolus"]},
                {"route": "IV infusion, to prevent postoperative pain", "lines": ["25 to 50 mg over 15 minutes to 1 hour after surgery, then about 5 mg/hour, maximum 150 mg/day"]},
                {"route": "IM", "lines": ["75 mg once daily by deep gluteal injection; twice daily in severe cases, using the other buttock", "Maximum 150 mg/day for 2 days, then switch to oral or rectal"]},
            ]},
            {"for": "Acute low back and musculoskeletal pain", "routes": [
                {"route": "Oral", "lines": ["Prolonged-release 75 mg once or twice daily, maximum 150 mg/day", "Use the lowest dose for the shortest time"]},
            ]},
            {"for": "Renal colic", "routes": [
                {"route": "IM", "lines": ["75 mg; a further 75 mg after 30 minutes if needed"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The UK injection and prolonged-release labels do not recommend these products in children. Oral use in juvenile arthritis is specialist only.",
        "renal": [
            "It is contraindicated in renal failure.",
            "IV use is contraindicated in moderate or severe impairment (creatinine above 160 micromol/L) and in hypovolaemia or dehydration.",
            "In any kidney impairment monitor creatinine and potassium.",
        ],
        "hepatic": [
            "It is contraindicated in hepatic failure.",
            "Liver enzymes often rise. Check liver tests during longer courses, and stop it if hepatitis develops.",
        ],
        "pregnancy": [
            "It is contraindicated in the last trimester.",
            "In the first and second trimesters avoid it unless it is clearly needed, and give the lowest dose. From 20 weeks it can reduce amniotic fluid.",
        ],
        "lactation": [
            "Small amounts pass into milk. The UK labels advise against use while breastfeeding.",
        ],
        "moa": "It inhibits COX-1 and COX-2, and prefers COX-2 slightly. This reduces prostaglandins and so relieves pain, inflammation and fever. The preference for COX-2 may explain its higher risk of arterial thrombosis.",
        "adverse": {
            "common": [
                "Indigestion, nausea, diarrhoea and abdominal pain are common.",
                "Headache and dizziness may occur.",
                "Transaminases may rise.",
                "The IM site may hurt and harden, and a rash may appear.",
            ],
            "serious": [
                "Myocardial infarction and stroke can occur, especially at 150 mg/day and with long use.",
                "The gut can ulcerate, bleed and perforate.",
                "Hepatitis can occur and is rarely fulminant.",
                "Acute kidney injury, fluid retention and hyperkalaemia can occur.",
                "After an IM injection the tissue can die (Nicolau syndrome). Severe skin reactions can occur.",
                "Anaphylaxis and bronchospasm can occur.",
            ],
        },
        "interactions": [
            "Anticoagulants (including low-dose heparin for IV use), antiplatelets, SSRIs and SNRIs add to bleeding.",
            "It weakens ACE inhibitors, ARBs and diuretics, and acute kidney injury can follow.",
            "It raises lithium and methotrexate levels and makes them more toxic.",
            "It adds to kidney injury from ciclosporin and tacrolimus.",
            "Voriconazole and other strong CYP2C9 inhibitors raise its level.",
        ],
        "contra": [
            "Do not give it in active or previous peptic ulcer, GI bleeding or perforation.",
            "Do not give it in heart failure (NYHA II to IV), ischaemic heart disease, peripheral arterial disease or cerebrovascular disease, including previous stroke or TIA.",
            "Do not give it in hepatic or renal failure.",
            "Do not give it in the last trimester of pregnancy.",
            "Do not give it if aspirin or an NSAID has caused asthma, urticaria or rhinitis.",
            "Do not give it IV with other NSAIDs or anticoagulants, or in bleeding disorders, past intracranial bleeding, surgery with a high bleeding risk, asthma, hypovolaemia, or moderate or severe kidney impairment.",
        ],
        "cautions": [
            "Hypertension, diabetes, high cholesterol and smoking raise the cardiovascular risk.",
            "Take care in older or frail patients.",
            "After cranial surgery check the IV contraindications before use.",
        ],
        "boxed": [
            "US labels carry the NSAID class warning for cardiovascular thrombotic events and GI bleeding. They contraindicate use around CABG surgery.",
        ],
        "admin": [
            "For IV use dilute 75 mg in 100 to 500 mL of 0.9% sodium chloride or 5% glucose buffered with sodium bicarbonate, and infuse it. Never give it as a bolus.",
            "For IM use inject it deep into the upper outer gluteal muscle with a long needle. Avoid injecting it under the skin or into fat.",
            "By mouth swallow prolonged-release tablets whole with food.",
        ],
        "monitor": [
            "Check creatinine, potassium and urine output.",
            "In longer courses check liver tests.",
            "Check blood pressure.",
            "Look at the IM site.",
        ],
        "refs": ["an_diclo_inj", "an_diclo_sr", "an_nice_lbp", "pi"],
        "check": ["Breastfeeding advice and the bicarbonate-buffered dilution are from the UK SmPC. Confirm against the Indian product insert in use", "US boxed warning statement rests on US diclofenac labels, not fetched for this page"],
    },

    "ketorolac": {
        "summary": "Ketorolac is a potent injected NSAID for short-term, moderately severe pain. Its pain relief is close to that of a moderate opioid dose. Treatment stops at 5 days. The label contraindicates it in cerebrovascular bleeding and before major surgery.",
        "adult": [
            {"for": "Short-term moderately severe postoperative pain, under 65 years", "routes": [
                {"route": "IV or IM, single dose", "lines": ["30 mg IV (bolus over at least 15 seconds) or 60 mg IM"]},
                {"route": "IV or IM, repeated doses", "lines": ["30 mg every 6 hours, maximum 120 mg/day"]},
            ]},
            {"for": "Short-term pain at 65 years or older, under 50 kg, or with raised creatinine", "routes": [
                {"route": "IV or IM", "lines": ["Single dose 15 mg IV or 30 mg IM", "Repeated doses 15 mg every 6 hours, maximum 60 mg/day"]},
            ]},
            {"for": "After spine surgery (with the surgeon's agreement)", "routes": [
                {"route": "IV", "lines": ["Use a short course at the lower dose; effects on fusion depend on dose and duration (PROSPECT)"]},
            ]},
            {"for": "Continuation after parenteral therapy", "routes": [
                {"route": "Oral", "lines": ["10 mg every 4 to 6 hours, maximum 40 mg/day", "All routes combined must not exceed 5 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The US label says ketorolac is not indicated in children. Safety below 17 years is not established.",
        "renal": [
            "It is contraindicated in advanced renal impairment, or when volume depletion puts the kidney at risk of failure.",
            "When creatinine is moderately raised use the reduced dose (15 mg every 6 hours, maximum 60 mg/day).",
            "Correct hypovolaemia before the first dose.",
        ],
        "hepatic": [
            "Use it with caution in liver disease.",
            "Stop it if signs of liver disease, eosinophilia or a rash develop.",
        ],
        "pregnancy": [
            "Avoid it from about 30 weeks, because the ductus can close early.",
            "From 20 to 30 weeks limit the dose and duration.",
            "It is contraindicated during labour and delivery.",
        ],
        "lactation": [
            "Low amounts pass into milk (about 0.4% of the maternal dose). Use it with caution.",
        ],
        "moa": "It strongly inhibits COX-1 and COX-2, which blocks prostaglandin synthesis. It inhibits platelets. Harm to the kidney and gut rises with dose, duration, age and volume depletion.",
        "adverse": {
            "common": [
                "Abdominal pain, indigestion and nausea are common.",
                "Headache, drowsiness and dizziness may occur.",
                "Oedema may occur.",
                "The injection site may hurt.",
            ],
            "serious": [
                "The surgical site can bleed, and bleeding can follow surgery.",
                "The gut can ulcerate, bleed and perforate.",
                "Acute kidney injury can occur.",
                "Thrombotic events and hypertension can occur.",
                "Anaphylactoid reactions, bronchospasm and severe skin reactions can occur.",
            ],
        },
        "interactions": [
            "Aspirin and other NSAIDs are contraindicated.",
            "Probenecid and pentoxifylline are contraindicated.",
            "Anticoagulants, therapeutic heparin, antiplatelets, SSRIs and SNRIs add to bleeding.",
            "ACE inhibitors, ARBs and diuretics with it can impair the kidney.",
            "It raises lithium and methotrexate levels and makes them more toxic.",
        ],
        "contra": [
            "Do not give it in suspected or confirmed cerebrovascular bleeding, a bleeding disorder, incomplete haemostasis or a high bleeding risk.",
            "Do not give it to prevent pain before any major surgery.",
            "Do not give it in active or previous peptic ulcer or GI bleeding.",
            "Do not give it in advanced renal impairment or volume depletion.",
            "Do not give it for pain around CABG surgery.",
            "Do not give it with aspirin, other NSAIDs, probenecid or pentoxifylline.",
            "Do not give it into the CSF or epidural space.",
            "Do not give it during labour and delivery.",
            "Do not give it if aspirin or an NSAID has caused an allergy.",
        ],
        "cautions": [
            "Take care at age 65 or over and at a weight under 50 kg.",
            "The PROSPECT group could not conclude whether it is safe after craniotomy.",
            "Its name is easily confused with ketamine (Ketalar), so check the drug and strength.",
        ],
        "boxed": [
            "Give it for at most 5 days, injection and tablets combined.",
            "It can cause GI bleeding, ulceration and perforation.",
            "It can cause cardiovascular thrombotic events and is contraindicated around CABG.",
            "It can cause renal failure, so correct hypovolaemia first.",
            "It can cause bleeding. It is contraindicated in cerebrovascular bleeding and before major surgery.",
            "Use lower doses at 65 years or older, under 50 kg, or with raised creatinine.",
            "Hypersensitivity reactions can occur. It is not for intrathecal or epidural use.",
        ],
        "admin": [
            "Give an IV bolus over at least 15 seconds.",
            "Give an IM dose slowly and deep into the muscle.",
            "Do not give it intrathecally or epidurally, because it contains alcohol.",
            "Record the start date, and stop by day 5.",
        ],
        "monitor": [
            "Check creatinine, urine output and potassium.",
            "Check the wound and drain output.",
            "Look for signs of GI bleeding.",
            "Count the days of treatment.",
        ],
        "refs": ["an_ketorolac", "an_prospect_cranio", "an_prospect_spine", "ismp_lasa"],
    },

    "naproxen": {
        "summary": "Naproxen is a long-acting non-selective NSAID taken twice daily for acute pain, low back pain, arthritis, gout and painful periods. It shares the class risks for the heart, gut and kidney.",
        "adult": [
            {"for": "Acute pain, including low back pain, tendonitis, bursitis and dysmenorrhoea", "routes": [
                {"route": "Oral naproxen", "lines": ["500 mg, then 250 mg every 6 to 8 hours as needed", "Maximum 1250 mg/day"]},
                {"route": "Oral naproxen sodium", "lines": ["550 mg, then 550 mg every 12 hours or 275 mg every 6 to 8 hours", "Maximum 1375 mg on the first day, then 1100 mg/day"]},
            ]},
            {"for": "Rheumatoid arthritis, osteoarthritis and ankylosing spondylitis", "routes": [
                {"route": "Oral", "lines": ["250 to 500 mg twice daily"]},
            ]},
            {"for": "Acute gout", "routes": [
                {"route": "Oral", "lines": ["750 mg, then 250 mg every 8 hours until the attack settles"]},
            ]},
        ],
        "paeds": [
            {"for": "Juvenile arthritis, 2 years and older (specialist)", "routes": [
                {"route": "Oral suspension", "lines": ["About 10 mg/kg/day in 2 divided doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "CrCl under 30 mL/min: not recommended",
            "Correct dehydration first. In mild to moderate impairment monitor creatinine.",
        ],
        "hepatic": [
            "In liver disease use the lowest effective dose. In chronic alcoholic liver disease unbound drug rises.",
        ],
        "pregnancy": [
            "From 20 to 30 weeks use it only if needed, at the lowest dose for the shortest time.",
            "Avoid it from about 30 weeks, because the ductus can close early and amniotic fluid can fall.",
        ],
        "lactation": [
            "It passes into milk. Its half-life is long, so ibuprofen is a better choice for short-term use when breastfeeding.",
        ],
        "moa": "It reversibly inhibits COX-1 and COX-2, which reduces prostaglandin synthesis. Its long half-life of 12 to 17 hours allows twice-daily dosing.",
        "adverse": {
            "common": [
                "Indigestion, heartburn, nausea and abdominal pain are common.",
                "Drowsiness, dizziness and headache may occur.",
                "Oedema may occur.",
            ],
            "serious": [
                "The gut can ulcerate, bleed and perforate.",
                "Myocardial infarction, stroke, hypertension and heart failure can occur.",
                "Acute kidney injury and hyperkalaemia can occur.",
                "Anaphylaxis and severe skin reactions can occur.",
            ],
        },
        "interactions": [
            "Anticoagulants, antiplatelets, SSRIs and SNRIs add to bleeding.",
            "It weakens ACE inhibitors, ARBs, beta blockers and diuretics, and the kidney is at risk.",
            "It raises lithium levels.",
            "It makes methotrexate more toxic.",
            "Probenecid raises its level and prolongs its half-life.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to naproxen.",
            "Do not give it if aspirin or another NSAID has caused asthma, urticaria or an allergic reaction.",
            "Do not give it for pain around CABG surgery.",
        ],
        "cautions": [
            "Take care after GI bleeding or ulcer.",
            "Take care in cardiovascular disease, hypertension and heart failure.",
            "Take care in older patients.",
            "Write which salt is meant. Naproxen 250 mg equals naproxen sodium 275 mg.",
        ],
        "boxed": [
            "The US class warning is for serious cardiovascular thrombotic events (heart attack, stroke) and serious GI bleeding, ulceration and perforation. It is contraindicated for pain around CABG surgery.",
        ],
        "admin": [
            "Take it with food or milk.",
            "Enteric-coated tablets act slowly, so they are not for the first treatment of acute pain.",
            "Do not crush or chew enteric-coated or prolonged-release forms.",
        ],
        "monitor": [
            "Check creatinine and blood pressure.",
            "Look for signs of GI bleeding.",
        ],
        "refs": ["an_naproxen", "an_nice_lbp", "an_acp_lbp"],
        "check": ["Paediatric juvenile arthritis dose of 10 mg/kg/day is from the US label suspension section, not re-read for this page", "Preference for ibuprofen over naproxen in breastfeeding is general teaching"],
    },

    "etoricoxib": {
        "summary": "Etoricoxib is a once-daily selective COX-2 inhibitor for arthritis, acute gout and short-term pain. In India it is often prescribed for back pain. It is not FDA approved. It is contraindicated after stroke or TIA and in uncontrolled hypertension.",
        "adult": [
            {"for": "Osteoarthritis", "routes": [
                {"route": "Oral", "lines": ["30 mg once daily; maximum 60 mg/day"]},
            ]},
            {"for": "Rheumatoid arthritis and ankylosing spondylitis", "routes": [
                {"route": "Oral", "lines": ["60 mg once daily; maximum 90 mg/day"]},
            ]},
            {"for": "Acute gout", "routes": [
                {"route": "Oral", "lines": ["120 mg once daily, only while symptoms are acute; maximum 8 days"]},
            ]},
            {"for": "Pain after dental surgery", "routes": [
                {"route": "Oral", "lines": ["90 mg once daily; maximum 3 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not for children or adolescents under 16 years (UK SmPC).",
        "renal": [
            "CrCl 30 mL/min or more: no change",
            "CrCl under 30 mL/min: contraindicated",
        ],
        "hepatic": [
            "At Child-Pugh 5 to 6 the maximum is 60 mg/day.",
            "At Child-Pugh 7 to 9 the maximum is 30 mg/day.",
            "At Child-Pugh 10 or more it is contraindicated.",
        ],
        "pregnancy": [
            "The UK label contraindicates it throughout pregnancy.",
        ],
        "lactation": [
            "The UK label contraindicates it during breastfeeding.",
        ],
        "moa": "It selectively inhibits COX-2 and relieves pain and inflammation. It injures the stomach less and does not affect platelets at usual doses. The loss of COX-2 prostacyclin may favour thrombosis and raise blood pressure.",
        "adverse": {
            "common": [
                "Blood pressure may rise, and oedema may occur.",
                "Indigestion, abdominal pain and diarrhoea may occur.",
                "Dizziness and headache may occur.",
                "Transaminases may rise.",
            ],
            "serious": [
                "Myocardial infarction and stroke can occur, and the risk rises with dose and duration.",
                "The gut can ulcerate and bleed, less often than with non-selective NSAIDs.",
                "Acute kidney injury can occur.",
                "Anaphylaxis, angioedema and severe skin reactions can occur.",
            ],
        },
        "interactions": [
            "With warfarin the INR may rise.",
            "It weakens ACE inhibitors, ARBs and diuretics, and the kidney is at risk.",
            "It raises lithium and methotrexate levels and makes them more toxic.",
            "With low-dose aspirin GI complications are more frequent. Do not stop aspirin used for prevention.",
            "Rifampicin lowers its level.",
        ],
        "contra": [
            "Do not give it in ischaemic heart disease, peripheral arterial disease or cerebrovascular disease (including previous stroke or TIA).",
            "Do not give it in heart failure NYHA II to IV.",
            "Do not give it when blood pressure stays above 140/90 mmHg.",
            "Do not give it in active peptic ulcer or GI bleeding, or in inflammatory bowel disease.",
            "Do not give it when CrCl is under 30 mL/min or in severe hepatic dysfunction.",
            "Do not give it in pregnancy or breastfeeding.",
            "Do not give it if aspirin or an NSAID has caused asthma, urticaria or angioedema.",
        ],
        "cautions": [
            "Take care in diabetes, smoking and high cholesterol, which raise the cardiovascular risk.",
            "Take care in dehydration.",
            "It is not FDA approved, and the doses here follow the UK label.",
        ],
        "boxed": [],
        "admin": [
            "Give it once daily, with or without food.",
            "Use the lowest dose for the shortest time, and review the need regularly.",
        ],
        "monitor": [
            "Check blood pressure within 2 weeks of starting and periodically.",
            "Check creatinine.",
            "Review cardiovascular risk factors.",
        ],
        "refs": ["an_etoricoxib"],
    },

    "celecoxib": {
        "summary": "Celecoxib is a selective COX-2 inhibitor. It is the NSAID part of combined pain relief after spine surgery and craniotomy, and it treats arthritis and acute pain. It does not affect platelets, but it carries the NSAID boxed warnings for the heart and gut.",
        "adult": [
            {"for": "Acute pain, including after spine surgery or craniotomy", "routes": [
                {"route": "Oral", "lines": ["400 mg once, then a further 200 mg on the first day if needed", "Then 200 mg twice daily as needed", "PROSPECT lists a COX-2 inhibitor as an option with paracetamol after spine surgery and craniotomy"]},
            ]},
            {"for": "Osteoarthritis", "routes": [
                {"route": "Oral", "lines": ["200 mg once daily or 100 mg twice daily"]},
            ]},
            {"for": "Rheumatoid arthritis and ankylosing spondylitis", "routes": [
                {"route": "Oral", "lines": ["Rheumatoid arthritis: 100 to 200 mg twice daily", "Ankylosing spondylitis: 200 mg/day; 400 mg/day may be tried after 6 weeks"]},
            ]},
        ],
        "paeds": [
            {"for": "Juvenile rheumatoid arthritis, 2 years and older", "routes": [
                {"route": "Oral", "lines": ["10 to 25 kg: 50 mg twice daily", "Over 25 kg: 100 mg twice daily", "Capsule contents may be sprinkled on a teaspoon of apple sauce"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "In advanced renal disease avoid it unless the benefit outweighs the risk.",
            "Correct dehydration first, and monitor creatinine.",
        ],
        "hepatic": [
            "In moderate impairment (Child-Pugh B) halve the daily dose.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "From 20 to 30 weeks use it only if needed, at the lowest dose for the shortest time.",
            "Avoid it from about 30 weeks.",
        ],
        "lactation": [
            "Small amounts pass into milk. Limited data show no harm to the infant.",
        ],
        "moa": "It selectively inhibits COX-2, which reduces inflammatory prostaglandins. It injures the stomach less and does not affect platelets at usual doses. CYP2C9 metabolises most of it.",
        "adverse": {
            "common": [
                "Indigestion, abdominal pain and diarrhoea may occur.",
                "Blood pressure may rise, and the ankles may swell.",
                "Headache and dizziness may occur.",
                "A rash may appear.",
            ],
            "serious": [
                "Myocardial infarction and stroke can occur.",
                "The gut can ulcerate and bleed.",
                "Acute kidney injury can occur.",
                "Severe skin reactions include Stevens-Johnson syndrome and DRESS.",
                "In systemic-onset juvenile arthritis disseminated intravascular coagulation can occur.",
            ],
        },
        "interactions": [
            "Warfarin, antiplatelets, SSRIs and SNRIs add to bleeding.",
            "Fluconazole (CYP2C9 inhibitor) doubles its level, so start at the lowest dose.",
            "It weakens ACE inhibitors, ARBs, beta blockers and diuretics, and the kidney is at risk.",
            "It raises lithium levels.",
            "It makes methotrexate and ciclosporin more toxic.",
            "It raises levels of CYP2D6 substrates (some antidepressants, metoprolol).",
        ],
        "contra": [
            "Do not give it after hypersensitivity to celecoxib.",
            "Do not give it after an allergic reaction to a sulfonamide.",
            "Do not give it if aspirin or another NSAID has caused asthma, urticaria or an allergic reaction.",
            "Do not give it for pain around CABG surgery.",
        ],
        "cautions": [
            "In CYP2C9 poor metabolisers start at half the lowest dose.",
            "Take care in cardiovascular disease or with its risk factors.",
            "Take care after GI bleeding.",
        ],
        "boxed": [
            "The US class warning is for serious cardiovascular thrombotic events (heart attack, stroke) and serious GI bleeding, ulceration and perforation. It is contraindicated for pain around CABG surgery.",
        ],
        "admin": [
            "Take it with or without food.",
            "Use the lowest effective dose for the shortest time.",
        ],
        "monitor": [
            "Check blood pressure.",
            "Check creatinine.",
            "Look for signs of GI bleeding.",
        ],
        "refs": ["an_celecoxib", "an_prospect_spine", "an_prospect_cranio", "ismp_lasa"],
        "check": ["Lactation line rests on the label summary and LactMed, which were not re-read in full for this page"],
    },

    # ------------------------------------------------------------------ local anaesthetics
    "lidocaine": {
        "summary": "Lidocaine is an intermediate-acting amide local anaesthetic for scalp and pin-site infiltration, nerve blocks and epidurals. A separate IV product is an antiarrhythmic. IV doses before intubation in head injury have no evidence of better outcome.",
        "adult": [
            {"for": "Scalp block, pin-site and wound infiltration", "routes": [
                {"route": "Infiltration", "lines": ["0.5 to 1% solution within the maximum dose", "Maximum 4.5 mg/kg plain (not over 300 mg) or 7 mg/kg with adrenaline (not over 500 mg)", "Add every site (scalp block, pins, wound) into one total"]},
            ]},
            {"for": "Peripheral nerve block and epidural", "routes": [
                {"route": "Perineural", "lines": ["Brachial plexus: 1.5% solution 15 to 20 mL (225 to 300 mg)"]},
                {"route": "Epidural", "lines": ["Test dose 3 mL of 1.5% with adrenaline 1:200,000 (45 mg with 15 micrograms adrenaline)", "Use only preservative-free single-dose solutions"]},
            ]},
            {"for": "Blunting the response to laryngoscopy (off-label)", "routes": [
                {"route": "IV", "lines": ["1.5 mg/kg about 2 to 3 minutes before laryngoscopy", "A review found no evidence that it improves outcome in head injury"]},
            ]},
            {"for": "Shock-refractory VF or pulseless VT", "routes": [
                {"route": "IV or IO (antiarrhythmic product)", "lines": ["1 to 1.5 mg/kg as an alternative to amiodarone; follow the ALS algorithm"]},
            ]},
        ],
        "paeds": [
            {"for": "Local and regional anaesthesia", "routes": [
                {"route": "Infiltration or block", "lines": ["Dose by age, weight and condition, within the adult mg/kg maximum", "Label example: 75 to 100 mg for a 23 kg 5-year-old", "IV regional anaesthesia: 0.25 to 0.5% solution, total 3 mg/kg or less"]},
            ]},
            {"for": "Shock-refractory VF or pulseless VT", "routes": [
                {"route": "IV or IO", "lines": ["1 mg/kg as an alternative to amiodarone (American Heart Association paediatric life support, 2025)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The kidney does not change the kinetics of lidocaine itself.",
            "Metabolites can accumulate with repeated doses or infusions.",
        ],
        "hepatic": [
            "Its half-life can double or more.",
            "In moderate to severe impairment reduce the dose and watch closely for toxicity.",
        ],
        "pregnancy": [
            "Decades of use show no link with birth defects or miscarriage.",
            "Neuraxial use can cause hypotension in the mother, so monitor the fetal heart.",
        ],
        "lactation": [
            "Small amounts enter milk, and the infant absorbs little by mouth. It is compatible with breastfeeding.",
        ],
        "moa": "It blocks voltage-gated sodium channels from inside the nerve membrane, so impulses cannot start or travel. Adding adrenaline slows its absorption, prolongs the block and raises the safe maximum dose.",
        "adverse": {
            "common": [
                "The injection site may hurt, bruise or swell.",
                "At higher levels tingling around the mouth and light-headedness may occur for a short time.",
                "After a neuraxial block blood pressure and heart rate may fall.",
            ],
            "serious": [
                "Local anaesthetic systemic toxicity causes tinnitus, a metallic taste, confusion and seizures. Bradycardia, arrhythmia and cardiac arrest can follow.",
                "Methaemoglobinaemia can occur.",
                "Allergic reactions are rare.",
                "An accidental intrathecal injection can cause a high or total spinal block.",
                "Infusions into a joint, which are not approved, can destroy cartilage.",
            ],
        },
        "interactions": [
            "The toxicity of all local anaesthetics adds up, so count every source.",
            "Beta blockers and cimetidine reduce its clearance.",
            "Class I antiarrhythmics add to its effects on the heart.",
            "Nitrates, dapsone and sulfonamides also cause methaemoglobinaemia and add to the risk.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to amide local anaesthetics or other parts of the product.",
        ],
        "cautions": [
            "Take care in heart block, severe bradycardia or shock.",
            "Take care in liver disease.",
            "For the fingers, toes and penis follow local practice on solutions with adrenaline.",
            "Take care in G6PD deficiency or a risk of methaemoglobinaemia.",
        ],
        "boxed": [],
        "admin": [
            "Work out the maximum dose in mg before starting.",
            "Aspirate before injecting, and give it in small increments.",
            "Multi-dose vials (methylparaben) are not for epidural or caudal use. No formulation is for intrathecal use.",
            "Solutions with adrenaline contain sodium metabisulfite.",
            "Keep 20% lipid emulsion available. For systemic toxicity give 1.5 mL/kg IV over 2 to 3 minutes, then 15 mL/kg/hour.",
        ],
        "monitor": [
            "Talk to the patient, and watch for early CNS symptoms.",
            "With larger doses monitor the ECG, blood pressure and oxygen saturation.",
            "After neuraxial use check the block level and haemodynamics.",
        ],
        "refs": ["ga_xylocaine", "ga_aoa_last", "ga_asra_last", "ga_robinson2001", "va_aha_als2025", "d03_aha_pals2025"],
        "check": ["IV 1.5 mg/kg before laryngoscopy is common practice, not a labelled dose", "Adult ALS lidocaine dose of 1 to 1.5 mg/kg was not re-read in the 2025 AHA text"],
    },

    "bupivacaine": {
        "summary": "Bupivacaine is a long-acting amide local anaesthetic for scalp blocks, infiltration, nerve blocks, epidurals and spinal anaesthesia. It is more toxic to the heart than lidocaine, and cardiac arrest from it is hard to resuscitate.",
        "adult": [
            {"for": "Scalp block and local infiltration", "routes": [
                {"route": "Infiltration", "lines": ["0.25% solution: up to 175 mg plain or 225 mg with adrenaline"]},
            ]},
            {"for": "Peripheral nerve block", "routes": [
                {"route": "Perineural", "lines": ["0.25 to 0.5% solution: 25 to 175 mg plain or up to 225 mg with adrenaline"]},
            ]},
            {"for": "Epidural anaesthesia", "routes": [
                {"route": "Lumbar epidural", "lines": ["0.25 to 0.5% solution, 10 to 20 mL (25 to 100 mg), in increments", "0.75% (75 to 150 mg) only for non-obstetric surgery needing a dense block"]},
            ]},
            {"for": "Spinal anaesthesia", "routes": [
                {"route": "Intrathecal (hyperbaric 0.5% in glucose)", "lines": ["Usually 7.5 to 15 mg (1.5 to 3 mL), by procedure and patient height", "Use only products labelled for spinal use"]},
            ]},
            {"for": "Maximum doses", "routes": [
                {"route": "All routes combined", "lines": ["US label: may repeat every 3 hours; do not exceed 400 mg in 24 hours", "UK SmPC: single dose up to 150 mg; no more than 2 mg/kg in any 4 hours"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The US label does not recommend bupivacaine under 12 years. Continuous infusions in children have caused seizures. Paediatric caudal and regional doses are specialist anaesthetic practice.",
        "renal": [
            "The kidney excretes it, so toxicity may be more likely. Reduce repeat doses.",
        ],
        "hepatic": [
            "In moderate to severe impairment consider lower doses and closer monitoring, especially with repeat doses.",
        ],
        "pregnancy": [
            "For an obstetric epidural use only 0.25% or 0.5%, in 3 to 5 mL increments, and not more than 50 to 100 mg per dosing interval.",
            "The 0.75% strength is not for obstetric anaesthesia. Paracervical block is contraindicated.",
        ],
        "lactation": [
            "Small amounts pass into milk. Use it when it is clearly indicated, because harm to the infant is unlikely.",
        ],
        "moa": "It blocks voltage-gated sodium channels and stops nerve conduction, with a long sensory block. It binds cardiac sodium channels tightly and leaves them slowly, which explains its toxicity to the heart.",
        "adverse": {
            "common": [
                "After a neuraxial block blood pressure and heart rate may fall.",
                "Nausea and vomiting may occur.",
                "After a neuraxial block urine may be retained, and an added opioid may cause itching.",
            ],
            "serious": [
                "Ventricular arrhythmia, profound hypotension and cardiac arrest can occur and resist resuscitation.",
                "Tinnitus, numbness around the mouth, agitation and seizures can occur.",
                "A neuraxial block can rise too high or become total. A nerve can be injured.",
                "Methaemoglobinaemia can occur.",
                "Infusions into a joint can destroy cartilage.",
            ],
        },
        "interactions": [
            "Other local anaesthetics add to its toxicity.",
            "Amiodarone and other class III antiarrhythmics add to its effects on the heart.",
            "Beta blockers reduce its clearance.",
        ],
        "contra": [
            "Do not give it for obstetric paracervical block.",
            "Do not give it for IV regional anaesthesia (Bier block).",
            "Do not give it after hypersensitivity to amide local anaesthetics.",
            "Do not give the 0.75% strength for obstetric anaesthesia.",
        ],
        "cautions": [
            "Take care in heart block and cardiovascular disease.",
            "Take care in liver disease.",
            "Correct hypovolaemia before a neuraxial block.",
        ],
        "boxed": [
            "Cardiac arrest with difficult resuscitation or death has followed epidural use in obstetrics, mostly with 0.75%. The 0.75% strength is not recommended for obstetric anaesthesia.",
        ],
        "admin": [
            "Aspirate, use a test dose for epidurals, and inject slowly in increments.",
            "For neuraxial use give preservative-free solutions.",
            "Plain and hyperbaric (heavy) spinal solutions are different products, so check the label.",
            "Label epidural lines and pumps, and have lipid emulsion available (see lidocaine).",
        ],
        "monitor": [
            "Monitor the ECG, blood pressure and oxygen saturation.",
            "Watch for early CNS symptoms of toxicity.",
            "After neuraxial use check block height and motor function.",
        ],
        "refs": ["ga_marcaine", "ga_bupi_uk", "ga_aoa_last", "ga_asra_last", "ismp_high", "ismp_lasa"],
        "check": ["The spinal dose of 7.5 to 15 mg hyperbaric 0.5% rests on general practice. The hyperbaric product label was not read"],
    },

    "ropivacaine": {
        "summary": "Ropivacaine is a long-acting amide local anaesthetic (pure S-enantiomer) for scalp blocks, nerve blocks, epidurals and long infusions after surgery. It is somewhat less toxic to the heart than bupivacaine, but toxicity still occurs.",
        "adult": [
            {"for": "Scalp block, infiltration and field block", "routes": [
                {"route": "Infiltration", "lines": ["5 mg/mL, 1 to 40 mL (5 to 200 mg), or 2 mg/mL, 1 to 100 mL (2 to 200 mg)"]},
            ]},
            {"for": "Major nerve block", "routes": [
                {"route": "Perineural (for example brachial plexus)", "lines": ["5 mg/mL, 35 to 50 mL (175 to 250 mg)"]},
            ]},
            {"for": "Epidural for surgery", "routes": [
                {"route": "Lumbar epidural", "lines": ["5 mg/mL 15 to 30 mL (75 to 150 mg) or 7.5 mg/mL 15 to 25 mL (113 to 188 mg)"]},
            ]},
            {"for": "Postoperative or labour epidural infusion", "routes": [
                {"route": "Epidural infusion", "lines": ["2 mg/mL at 6 to 14 mL/hour (12 to 28 mg/hour), for up to 72 hours", "Cumulative doses up to 770 mg in 24 hours have been tolerated"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The US label says safety in children is not established. Paediatric caudal and epidural doses exist in some European labels but are specialist anaesthetic practice.",
        "renal": [
            "The kidney excretes the drug and its metabolites, so start at the low end and watch for toxicity.",
        ],
        "hepatic": [
            "The liver metabolises it. Use it cautiously, especially with repeat doses or infusions in severe liver disease.",
        ],
        "pregnancy": [
            "It is widely used for labour epidurals. Local anaesthetics cross the placenta.",
            "Watch for hypotension in the mother. Use left lateral tilt and monitor the fetal heart.",
        ],
        "lactation": [
            "Low levels were found in milk with no reactions in infants, so it is compatible with breastfeeding.",
        ],
        "moa": "It blocks voltage-gated sodium channels in nerve membranes. As the pure S-enantiomer it binds cardiac sodium channels less than bupivacaine does. It also spares movement slightly more for the same sensory block.",
        "adverse": {
            "common": [
                "Blood pressure and heart rate may fall.",
                "Nausea and vomiting may occur.",
                "Tingling and headache may occur.",
                "Fever, urinary retention and back pain may occur.",
            ],
            "serious": [
                "If it enters a vessel by accident, local anaesthetic systemic toxicity can cause seizures, arrhythmia and cardiac arrest.",
                "Methaemoglobinaemia can occur.",
                "A neuraxial block can rise too high, or a nerve can be injured.",
                "Infusions into a joint can destroy cartilage.",
            ],
        },
        "interactions": [
            "Fluvoxamine and other strong CYP1A2 inhibitors cut its clearance by up to 70%, so avoid long infusions.",
            "Other local anaesthetics add to its toxicity.",
            "Amiodarone and other class III antiarrhythmics add to its effects on the heart.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to ropivacaine or other amide local anaesthetics.",
            "Do not give it for IV regional anaesthesia (Bier block).",
        ],
        "cautions": [
            "Take care in impaired heart function or heart block.",
            "Take care in severe liver disease.",
            "Take care with infusions longer than about 70 hours in debilitated patients.",
        ],
        "boxed": [],
        "admin": [
            "Aspirate and inject it in increments, and use a test dose for epidurals.",
            "It is single-use and preservative-free, so discard unused solution.",
            "Label epidural lines and pumps clearly.",
            "Have lipid emulsion available (see lidocaine).",
        ],
        "monitor": [
            "Check blood pressure and heart rate.",
            "During and after large blocks watch for early signs of toxicity.",
            "During an epidural infusion check block level and motor function.",
        ],
        "refs": ["ga_naropin", "ga_aoa_last", "ga_asra_last", "ismp_lasa", "ismp_high"],
    },

    # ------------------------------------------------------------------ neuromuscular blockers and reversal
    "rocuronium": {
        "summary": "Rocuronium is a non-depolarising muscle relaxant with the fastest onset of its class. At 1.2 mg/kg it is the usual alternative to suxamethonium for rapid sequence intubation, and sugammadex can reverse it at any depth. At that dose it lasts for about an hour or longer. During this time seizures are hidden and the patient cannot be examined, so record the GCS and pupils first and give enough sedation.",
        "adult": [
            {"for": "Rapid sequence intubation", "routes": [
                {"route": "IV bolus", "lines": ["0.6 to 1.2 mg/kg; 1.2 mg/kg gives intubating conditions in about 1 minute but lasts about 67 minutes", "Have sugammadex 16 mg/kg calculated and at hand"]},
            ]},
            {"for": "Routine intubation and maintenance in theatre", "routes": [
                {"route": "IV bolus", "lines": ["Intubation 0.6 mg/kg", "Maintenance 0.1 to 0.2 mg/kg at 25% recovery of the first twitch"]},
                {"route": "IV infusion", "lines": ["Start 10 to 12 micrograms/kg/minute only after early recovery from the intubating dose", "Titrate to train-of-four response"]},
            ]},
            {"for": "Obese patients", "routes": [
                {"route": "IV", "lines": ["Base the intubating dose on actual body weight (label)"]},
            ]},
        ],
        "paeds": [
            {"for": "Intubation and maintenance (birth to 17 years)", "routes": [
                {"route": "IV bolus", "lines": ["Intubation 0.6 mg/kg; 0.45 mg/kg may be used depending on technique and age", "Maintenance 0.15 mg/kg at reappearance of the third twitch"]},
                {"route": "IV infusion", "lines": ["7 to 10 micrograms/kg/minute from reappearance of the second twitch; lowest need in neonates", "Rapid sequence intubation is not recommended in children by the label"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Use the usual dose, because the kidney has a limited role.",
            "Its duration varies more in renal failure (22 to 90 minutes).",
        ],
        "hepatic": [
            "The liver does most of the clearance, so it can last about 1.5 times as long.",
            "In ascites a larger initial dose may be needed for rapid sequence intubation.",
        ],
        "pregnancy": [
            "Use it only if it is clearly needed.",
            "The label does not recommend it for rapid sequence induction at caesarean section.",
        ],
        "lactation": [
            "There are no human data. It is a quaternary drug, so the infant should absorb a negligible amount by mouth.",
        ],
        "moa": "It competes with acetylcholine at nicotinic receptors on the motor end plate and causes flaccid paralysis, with no sedation or pain relief. Sugammadex encapsulates it. Neostigmine reverses it once recovery has begun.",
        "adverse": {
            "common": [
                "The injection may hurt, or make the arm withdraw, before consciousness is lost.",
                "Heart rate and blood pressure may change briefly.",
            ],
            "serious": [
                "Anaphylaxis can occur, and patients may react to several muscle relaxants.",
                "Weakness may persist after extubation, more often in older patients.",
                "The patient may be aware if sedation is too light.",
                "Long use in intensive care can cause myopathy, above all with corticosteroids.",
                "Prolongation of the QT interval has been reported.",
            ],
        },
        "interactions": [
            "Long-term phenytoin or carbamazepine shortens the block and raises the dose needed. This is common in neurosurgical patients.",
            "Aminoglycosides, vancomycin, polymyxins, tetracyclines, magnesium and volatile anaesthetics prolong the block.",
            "After suxamethonium, wait until it has begun to wear off before you give rocuronium.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to rocuronium or another muscle relaxant.",
            "Do not give it if you cannot ventilate the patient and secure the airway.",
        ],
        "cautions": [
            "Patients with myasthenia gravis or Lambert-Eaton syndrome are extremely sensitive. Use very small doses.",
            "Patients with burns, disuse atrophy or denervation are resistant.",
            "In low cardiac output and old age the onset is slower. Do not repeat the dose too early.",
            "Paralysis removes the neurological examination and hides seizures.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV only, after the patient has lost consciousness.",
            "It is compatible with sodium chloride 0.9%, glucose 5% and Hartmann's solution, up to 5 mg/mL for 24 hours.",
            "Do not mix it with alkaline drugs such as thiopental. Flush a line shared with dexamethasone, furosemide or vancomycin.",
            "Store it at 2 to 8 °C. At room temperature use it within 60 days.",
            "Keep it apart from other drugs, with a label that warns of paralysis.",
        ],
        "monitor": [
            "Use a train-of-four monitor, quantitative where available.",
            "Check the depth of sedation as long as the patient is paralysed.",
            "Confirm full recovery, with a train-of-four ratio of 0.9 or more, before extubation.",
        ],
        "refs": ["nmb_roc", "nmb_sug", "nmb_sccm", "nmb_ismp_tmsbp", "ismp_high", "ismp_lasa"],
        "check": ["Negligible infant exposure through breast milk is inferred from its quaternary structure. No lactation data in the label"],
    },

    "suxamethonium": {
        "summary": "Suxamethonium has the fastest onset and the shortest action of all muscle relaxants, which is why it is still used for emergency intubation. It depolarises the muscle, and potassium escapes as it does so. After a spinal cord injury, stroke with weakness, burns, long immobility or in a muscle disease, the rise can stop the heart. It also triggers malignant hyperthermia. Ask about these every time, and choose rocuronium when in doubt.",
        "adult": [
            {"for": "Rapid sequence intubation", "routes": [
                {"route": "IV bolus", "lines": ["1 mg/kg (UK label); 1.5 mg/kg gives no better conditions than 1 mg/kg (meta-analysis)", "US label: average 0.6 mg/kg, range 0.3 to 1.1 mg/kg", "Onset 30 to 60 seconds; recovery in about 4 to 6 minutes"]},
            ]},
            {"for": "No IV access", "routes": [
                {"route": "IM", "lines": ["Up to 3 to 4 mg/kg, maximum 150 mg total; onset about 2 to 3 minutes"]},
            ]},
            {"for": "Prolonged procedures (rarely used)", "routes": [
                {"route": "IV infusion", "lines": ["Dilute to 1 mg/mL; average 2.5 to 4.3 mg/minute with nerve-stimulator monitoring", "Risk of phase II block with large total doses"]},
            ]},
        ],
        "paeds": [
            {"for": "Emergency intubation only (laryngospasm, difficult airway, full stomach)", "routes": [
                {"route": "IV bolus", "lines": ["Infants and small children: 2 mg/kg", "Older children and adolescents: 1 mg/kg", "Bradycardia is more frequent than in adults: have atropine ready"]},
                {"route": "IM", "lines": ["Up to 3 to 4 mg/kg, maximum 150 mg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, but avoid it when potassium is already raised.",
        ],
        "hepatic": [
            "Severe liver disease lowers plasma cholinesterase, so the block may last longer.",
        ],
        "pregnancy": [
            "It is commonly used for caesarean section.",
            "Plasma cholinesterase falls by about 24% in pregnancy and after delivery, which can prolong apnoea.",
        ],
        "lactation": [
            "There are no data. It is hydrolysed in seconds, so the infant is unlikely to be exposed.",
        ],
        "moa": "It acts like acetylcholine at the motor end plate and keeps it depolarised, which causes fasciculations and then flaccid paralysis. Plasma cholinesterase breaks it down within minutes. Anticholinesterases do not reverse it.",
        "adverse": {
            "common": [
                "Muscle twitching is followed by muscle pain in the next days.",
                "The pressure within the eye rises.",
                "Bradycardia may occur, mostly in children and after a second dose.",
                "Potassium rises by about 0.5 mmol/L in healthy people.",
            ],
            "serious": [
                "Life-threatening hyperkalaemia and cardiac arrest can follow in the conditions listed above.",
                "Malignant hyperthermia can occur.",
                "Apnoea is prolonged when plasma cholinesterase is low or atypical.",
                "Anaphylaxis can occur.",
                "Muscle breaks down in a patient with an undiagnosed myopathy.",
            ],
        },
        "interactions": [
            "Neostigmine and other anticholinesterases prolong the block. Never use them to reverse it.",
            "Magnesium, lithium, lidocaine, quinidine, beta blockers, some antibiotics and volatile anaesthetics strengthen the block.",
            "Oral contraceptives, glucocorticoids and some MAO inhibitors lower plasma cholinesterase and prolong the effect.",
            "With digoxin, the rise in potassium can cause arrhythmia.",
        ],
        "contra": [
            "Do not give it to a patient with a personal or family history of malignant hyperthermia.",
            "Do not give it after the acute phase of major burns, multiple trauma, denervation or upper motor neurone injury. This includes spinal cord injury, stroke with weakness, Guillain-Barré syndrome and prolonged immobility.",
            "Do not give it in muscle diseases such as Duchenne muscular dystrophy.",
            "Do not give it when potassium is already high.",
            "Do not give it to a patient with known low or atypical plasma cholinesterase, or with hypersensitivity.",
        ],
        "cautions": [
            "The risk of hyperkalaemia rises over days after the injury and peaks at about 7 to 10 days.",
            "Intracranial pressure may rise a little for a short time. Weigh this against the need to secure the airway quickly.",
            "In myasthenia gravis a larger dose is needed, and a phase II block may follow.",
            "Take care with an open eye injury.",
        ],
        "boxed": [
            "Hyperkalaemic rhabdomyolysis, ventricular arrhythmia, cardiac arrest and death have occurred in apparently healthy children, often with undiagnosed muscular dystrophy. In children reserve it for emergency control of the airway.",
        ],
        "admin": [
            "Give it as an undiluted IV bolus. Dilute it only for infusion, to 1 to 2 mg/mL.",
            "Store it in a refrigerator, as the label states.",
            "Dantrolene must be at hand wherever it is used.",
            "Keep it apart from other drugs, with a label that warns of paralysis.",
        ],
        "monitor": [
            "Watch the ECG and heart rate.",
            "Check potassium beforehand in a neurological patient at risk.",
            "Follow end-tidal carbon dioxide and temperature, for malignant hyperthermia.",
            "Use a nerve stimulator with repeated doses.",
        ],
        "refs": ["nmb_sux_us", "nmb_sux_uk", "nmb_putzu", "nmb_ismp_tmsbp", "ismp_high"],
    },

    "vecuronium": {
        "summary": "Vecuronium is an intermediate-acting aminosteroid neuromuscular blocker with almost no histamine release or effect on the circulation. It is supplied as a powder. Its active metabolite can accumulate during long ICU infusions.",
        "adult": [
            {"for": "Intubation", "routes": [
                {"route": "IV bolus", "lines": ["0.08 to 0.1 mg/kg; intubating conditions in about 2.5 to 3 minutes", "After suxamethonium: 0.04 to 0.06 mg/kg"]},
            ]},
            {"for": "Maintenance", "routes": [
                {"route": "IV bolus", "lines": ["0.01 to 0.015 mg/kg, usually every 12 to 15 minutes under balanced anaesthesia"]},
                {"route": "IV infusion", "lines": ["Start 1 microgram/kg/minute; usual range 0.8 to 1.2 micrograms/kg/minute, guided by train-of-four"]},
            ]},
        ],
        "paeds": [
            {"for": "Intubation and maintenance", "routes": [
                {"route": "IV bolus", "lines": ["10 to 16 years: adult mg/kg doses", "1 to 10 years: may need a slightly higher first dose and more frequent top-ups", "7 weeks to 1 year: more sensitive, with about 1.5 times longer recovery; use lower doses", "No infusion dosing in children; not established under 7 weeks"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Patients prepared by dialysis tolerate it well.",
            "In an emergency consider a lower first dose for a patient without kidneys.",
            "Its active metabolite accumulates during long ICU infusions in kidney failure.",
        ],
        "hepatic": [
            "Cirrhosis or cholestasis can double the recovery time. There is no specific dose guidance.",
        ],
        "pregnancy": [
            "Use it only if it is clearly needed.",
            "At caesarean section 0.04 to 0.08 mg/kg after suxamethonium was used with good Apgar scores.",
            "Magnesium for eclampsia strengthens the block.",
        ],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "It competes with acetylcholine at nicotinic receptors on the motor end plate. It has an intermediate duration and releases very little histamine. Its 3-desacetyl metabolite is about half as potent and is excreted by the kidney.",
        "adverse": {
            "common": [
                "It usually has no effect on the circulation.",
                "Weakness can remain after surgery if it is not fully reversed.",
            ],
            "serious": [
                "Long use in the ICU can cause prolonged paralysis, muscle weakness and atrophy.",
                "Anaphylaxis can occur.",
                "Paralysis can remain and compromise breathing.",
                "The patient may be aware if sedation is inadequate.",
            ],
        },
        "interactions": [
            "Aminoglycosides, tetracyclines, polymyxins and colistin prolong the block.",
            "Magnesium salts strengthen the block.",
            "Volatile anaesthetics strengthen the block.",
            "Long-term phenytoin or carbamazepine is likely to shorten the block. Monitor with a nerve stimulator.",
            "Do not mix it with alkaline solutions such as thiopental.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to vecuronium or bromide.",
            "Do not give it without the means to ventilate and secure the airway.",
        ],
        "cautions": [
            "Small doses have a profound effect in myasthenia gravis and Lambert-Eaton syndrome.",
            "Take care in liver disease.",
            "In severe obesity the airway and ventilation may be difficult.",
            "Stop it before clinical brain death testing, as the Society of Critical Care Medicine advises.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute the powder to 1 mg/mL with sterile water, keep it refrigerated and use it within 24 hours.",
            "Vials reconstituted with bacteriostatic water contain benzyl alcohol and are not for newborns.",
            "Do not give it in the same line as alkaline drugs.",
            "Store it apart from other drugs, with a warning label for a paralysing agent.",
        ],
        "monitor": [
            "Monitor with train-of-four.",
            "Check the depth of sedation.",
            "Check kidney and liver function during long infusions.",
        ],
        "refs": ["nmb_vec", "nmb_roc", "nmb_cis", "nmb_sccm", "nmb_ismp_tmsbp", "ismp_high"],
    },

    "atracurium": {
        "summary": "Atracurium is an intermediate-acting neuromuscular blocker. Hofmann elimination and ester hydrolysis clear it, so its action does not depend on the kidney or liver. It releases histamine at larger or faster doses.",
        "adult": [
            {"for": "Intubation", "routes": [
                {"route": "IV bolus", "lines": ["0.4 to 0.5 mg/kg", "Cardiovascular disease or histamine-release risk: 0.3 to 0.4 mg/kg slowly or in divided doses over 1 minute", "After suxamethonium: 0.3 to 0.4 mg/kg"]},
            ]},
            {"for": "Maintenance in theatre", "routes": [
                {"route": "IV bolus", "lines": ["0.08 to 0.1 mg/kg as the block recovers"]},
                {"route": "IV infusion", "lines": ["9 to 10 micrograms/kg/minute initially, then 5 to 9 micrograms/kg/minute"]},
            ]},
        ],
        "paeds": [
            {"for": "Intubation and maintenance", "routes": [
                {"route": "IV bolus", "lines": ["2 years and older: adult doses", "1 month to 2 years: 0.3 to 0.4 mg/kg; top-ups may be needed more often", "Not established under 1 month"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, because its duration does not depend on kidney function.",
            "Laudanosine accumulates more with long infusions in kidney failure.",
        ],
        "hepatic": [
            "No dose change is needed, because its elimination does not rely on the liver.",
            "Laudanosine levels are higher with long infusions in liver failure.",
        ],
        "pregnancy": [
            "Use it only if the benefit justifies the risk.",
            "At caesarean section 0.3 mg/kg caused no harm to newborns, though small amounts cross the placenta.",
            "Magnesium sulfate may make reversal harder.",
        ],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "It competes with acetylcholine at nicotinic receptors on the motor end plate. It breaks down by itself at body pH and temperature (Hofmann elimination) and by ester hydrolysis, which produces laudanosine.",
        "adverse": {
            "common": [
                "Histamine release causes flushing, mild hypotension and tachycardia.",
                "The skin may redden or wheal along the vein.",
            ],
            "serious": [
                "Bronchospasm can occur.",
                "Anaphylaxis can occur.",
                "Paralysis can remain after surgery.",
                "Long use in the ICU can leave weakness, as with all these drugs.",
            ],
        },
        "interactions": [
            "Aminoglycosides, polymyxins, lithium, magnesium, procainamide and quinidine strengthen the block.",
            "Volatile anaesthetics strengthen the block.",
            "Long-term phenytoin or carbamazepine may raise the dose needed. Monitor with a nerve stimulator.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to atracurium.",
            "Do not use multiple-dose vials in benzyl alcohol hypersensitivity.",
        ],
        "cautions": [
            "Give it slowly in asthma or after a previous histamine reaction.",
            "In myasthenia gravis its effect is profound, so use small doses.",
            "Patients with burns resist it.",
            "Hypothermia or acidosis slows Hofmann elimination.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV only, never IM, and only after the patient has lost consciousness.",
            "Dilute an infusion in 0.9% sodium chloride or 5% glucose, not Hartmann's, and use it within 24 hours.",
            "Do not mix it with alkaline drugs such as thiopental.",
            "Store it at 2 to 8 C. Once at room temperature, use it within 14 days.",
            "Multiple-dose vials contain benzyl alcohol, so avoid them in neonates.",
        ],
        "monitor": [
            "Monitor with train-of-four.",
            "Check blood pressure and heart rate after the bolus.",
            "Check the depth of sedation.",
        ],
        "refs": ["nmb_atr", "nmb_cis", "nmb_sccm", "ismp_high"],
    },

    "cisatracurium": {
        "summary": "Cisatracurium is a purified isomer of atracurium. It is cleared without the kidney or liver and releases little histamine. It is the usual choice for sustained paralysis in the ICU, including in raised ICP and severe ARDS.",
        "adult": [
            {"for": "Intubation and maintenance in theatre", "routes": [
                {"route": "IV bolus", "lines": ["Intubation 0.15 to 0.2 mg/kg", "Maintenance 0.03 mg/kg, first about 40 to 50 minutes after 0.15 mg/kg"]},
                {"route": "IV infusion", "lines": ["3 micrograms/kg/minute initially, then 1 to 2 micrograms/kg/minute"]},
            ]},
            {"for": "Sustained paralysis in ICU", "routes": [
                {"route": "IV infusion", "lines": ["About 3 micrograms/kg/minute (range 0.5 to 10.2), titrated by train-of-four and clinical review", "Use only with deep sedation and analgesia; review need daily (Society of Critical Care Medicine)"]},
            ]},
            {"for": "Myasthenia gravis and other neuromuscular disease", "routes": [
                {"route": "IV bolus", "lines": ["Maximum initial bolus 0.02 mg/kg"]},
            ]},
        ],
        "paeds": [
            {"for": "Intubation and maintenance", "routes": [
                {"route": "IV bolus over 5 to 10 seconds", "lines": ["1 to 23 months: 0.15 mg/kg", "2 to 12 years: 0.1 to 0.15 mg/kg", "Not established under 1 month"]},
                {"route": "IV infusion (2 years and older)", "lines": ["3 micrograms/kg/minute after spontaneous recovery from the bolus, then 1 to 2 micrograms/kg/minute"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Use the usual dose. In end-stage kidney disease the onset is about 1 minute slower, so allow an extra minute before intubation.",
            "Laudanosine may accumulate with long infusions.",
        ],
        "hepatic": [
            "No dose change is needed, and recovery is not altered.",
            "Laudanosine may accumulate with long infusions.",
        ],
        "pregnancy": [
            "There are no clinical trial data, and it caused no fetal harm in animals.",
            "Prefer vials without benzyl alcohol.",
            "Magnesium strengthens the block.",
        ],
        "lactation": [
            "There are no data. Prefer vials without benzyl alcohol.",
        ],
        "moa": "It competes with acetylcholine at nicotinic receptors on the motor end plate. It breaks down by Hofmann elimination at body pH and temperature, forming laudanosine, so its clearance hardly depends on the kidney or liver.",
        "adverse": {
            "common": [
                "Bradycardia and hypotension are uncommon.",
                "Flushing or rash is uncommon.",
            ],
            "serious": [
                "Long use in the ICU can cause a prolonged block, weakness and myopathy.",
                "Anaphylaxis can occur.",
                "Bronchospasm is rare.",
                "The patient may be aware if sedation is inadequate.",
            ],
        },
        "interactions": [
            "Long-term phenytoin or carbamazepine shortens the block and raises the infusion rate needed.",
            "Volatile anaesthetics, aminoglycosides, magnesium, lithium, local anaesthetics, procainamide and quinidine prolong the block.",
            "After suxamethonium its onset is faster and its duration is the same.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to cisatracurium.",
            "Do not give multiple-dose vials with benzyl alcohol to neonates and low-birth-weight infants.",
        ],
        "cautions": [
            "After stroke or spinal cord injury the weak limbs resist it, so monitor a limb that is not weak.",
            "Patients with burns resist it.",
            "Paralysis hides seizures and the neurological examination.",
            "Stop it before clinical brain death testing, as the Society of Critical Care Medicine advises.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV only.",
            "Do not dilute it in plain Hartmann's. At the Y-site it is not compatible with propofol, ketorolac or alkaline drugs.",
            "Store it at 2 to 8 C. Once at room temperature, use it within 21 days.",
            "Multiple-dose vials contain benzyl alcohol.",
            "Store it apart from other drugs, with a warning label for a paralysing agent.",
        ],
        "monitor": [
            "Use train-of-four together with clinical assessment, as the Society of Critical Care Medicine advises.",
            "Give deep sedation and analgesia before and during paralysis.",
            "Protect the eyes with lubrication and lid closure.",
            "Care for pressure areas and give DVT prophylaxis.",
        ],
        "refs": ["nmb_cis", "nmb_sccm", "nmb_ismp_tmsbp", "ismp_high"],
    },

    "sugammadex": {
        "summary": "Sugammadex wraps itself around rocuronium or vecuronium in the blood and removes it from the muscle. It reverses a block of any depth within minutes, which allows an early neurological examination and offers a way out of a failed intubation. It does not reverse atracurium, cisatracurium or suxamethonium. A woman who uses a hormonal contraceptive needs another method for 7 days.",
        "adult": [
            {"for": "Routine reversal of rocuronium or vecuronium", "routes": [
                {"route": "IV bolus over 10 seconds", "lines": ["Moderate block (second twitch has reappeared): 2 mg/kg", "Deep block (1 to 2 post-tetanic counts, no twitches): 4 mg/kg", "Use actual body weight"]},
            ]},
            {"for": "Immediate reversal after rocuronium 1.2 mg/kg (cannot intubate, cannot ventilate)", "routes": [
                {"route": "IV bolus", "lines": ["16 mg/kg about 3 minutes after rocuronium; rocuronium only"]},
            ]},
            {"for": "Re-paralysis after sugammadex up to 4 mg/kg", "routes": [
                {"route": "IV", "lines": ["Wait 5 minutes before rocuronium 1.2 mg/kg", "Wait 4 hours before rocuronium 0.6 mg/kg or vecuronium 0.1 mg/kg (24 hours in mild to moderate kidney impairment)"]},
            ]},
        ],
        "paeds": [
            {"for": "Reversal of rocuronium or vecuronium, birth and older", "routes": [
                {"route": "IV bolus", "lines": ["Moderate block 2 mg/kg; deep block 4 mg/kg (actual body weight)", "For small doses, dilute the 200 mg vial in 18 mL 0.9% sodium chloride to 10 mg/mL", "16 mg/kg immediate reversal has not been studied in children"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Mild or moderate impairment (CrCl 30 to 80 mL/min): no change",
            "CrCl under 30 mL/min, including dialysis: not recommended",
            "High-flux haemodialysis removes about 70% of it.",
        ],
        "hepatic": [
            "The liver does not metabolise it. Use caution in coagulopathy or severe oedema.",
        ],
        "pregnancy": [
            "There are no human trial data. Animal studies show no malformations at clinical doses.",
        ],
        "lactation": [
            "There are no human data. The infant should absorb little by mouth, so weigh the benefit.",
        ],
        "moa": "Its cyclodextrin ring encapsulates rocuronium or vecuronium in plasma in a tight 1:1 complex. Free drug then moves away from the end plate into plasma, and the kidney excretes the complex.",
        "adverse": {
            "common": [
                "Nausea, vomiting and headache are common.",
                "Hypotension may occur.",
            ],
            "serious": [
                "Anaphylaxis can occur, more often at 16 mg/kg.",
                "Marked bradycardia, sometimes with cardiac arrest, can occur within minutes.",
                "The block may return after a dose that was too small.",
                "The aPTT and INR rise by up to 25% for about an hour.",
                "Bronchospasm can occur.",
            ],
        },
        "interactions": [
            "Hormonal contraceptives, oral or not, become less effective. Add a non-hormonal method for 7 days.",
            "Toremifene displaces rocuronium or vecuronium and delays recovery.",
            "With anticoagulants, watch for bleeding, above all after 16 mg/kg.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to sugammadex.",
        ],
        "cautions": [
            "It is not recommended in severe kidney impairment.",
            "Clotting tests are slightly prolonged for a short time, so take care in coagulopathy or full anticoagulation.",
            "If anaesthesia is light, the patient may move or cough when the block is reversed.",
            "Have atropine ready for bradycardia.",
        ],
        "boxed": [],
        "admin": [
            "Give a single IV bolus over 10 seconds into a running line.",
            "Flush the line with sodium chloride 0.9% before and after other drugs. It is incompatible with verapamil, ondansetron and ranitidine.",
            "Before a rapid sequence intubation with rocuronium in a difficult airway, calculate the 16 mg/kg dose and have it in the room.",
        ],
        "monitor": [
            "Watch the heart rate and ECG during the injection and for some minutes afterwards.",
            "Confirm recovery with a train-of-four monitor.",
            "Watch the breathing after extubation, in case the block returns.",
        ],
        "refs": ["nmb_sug"],
    },

    "neostigmine": {
        "summary": "Neostigmine is an anticholinesterase that reverses non-depolarising block once recovery has started. Always give it with glycopyrronium or atropine. It is also given by injection in myasthenia gravis when oral pyridostigmine cannot be used.",
        "adult": [
            {"for": "Reversal of non-depolarising neuromuscular block", "routes": [
                {"route": "IV over at least 1 minute", "lines": ["0.03 to 0.07 mg/kg, maximum 0.07 mg/kg or 5 mg, whichever is less", "Use 0.03 mg/kg for shorter-acting blockers or when the second twitch is present; 0.07 mg/kg for weaker recovery", "Give only once the first twitch is at least 10% of baseline", "UK label: 2.5 mg, maximum 5 mg per dose"]},
            ]},
            {"for": "Myasthenia gravis (no enteral route)", "routes": [
                {"route": "SC or IM", "lines": ["1 to 2.5 mg repeated through the day; usual total 5 to 20 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Reversal of non-depolarising neuromuscular block", "routes": [
                {"route": "IV", "lines": ["0.03 to 0.07 mg/kg, maximum 0.07 mg/kg or 5 mg", "Give the anticholinergic first and see its effect in infants and neonates"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, but its half-life is longer in kidney failure.",
            "Make sure that the block does not outlast the reversal.",
        ],
        "hepatic": [
            "No dose change is needed. The block from relaxants cleared by the liver may outlast the reversal.",
        ],
        "pregnancy": [
            "No drug-related risk has been identified. The data come mostly from caesarean section and labour.",
        ],
        "lactation": [
            "There are not enough data, so weigh the benefit.",
        ],
        "moa": "It inhibits acetylcholinesterase, so more acetylcholine reaches the end plate to compete with the relaxant. It also causes muscarinic effects (bradycardia, secretions and gut activity), which need an anticholinergic.",
        "adverse": {
            "common": [
                "Bradycardia is common.",
                "Nausea, vomiting, abdominal cramps and an active bowel may occur.",
                "Salivation and sweating increase.",
            ],
            "serious": [
                "Heart block and asystole can occur, especially without an anticholinergic.",
                "Bronchospasm and excess secretions can occur.",
                "It can cause weakness when little block remains. An overdose can cause a cholinergic crisis.",
                "Hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "It does not reverse suxamethonium, and prolongs its phase I block.",
            "Give glycopyrronium or atropine before it or with it.",
            "Aminoglycosides and other drugs that block the neuromuscular junction weaken the reversal.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to neostigmine.",
            "Do not give it in peritonitis or mechanical obstruction of the bowel or urinary tract.",
        ],
        "cautions": [
            "Take care in asthma, bradycardia, arrhythmia and after a recent coronary event.",
            "Take care in epilepsy and parkinsonism.",
            "It will not reverse a deep block with no twitches. Use sugammadex for rocuronium or vecuronium.",
            "In myasthenia gravis tell a cholinergic crisis from a myasthenic one.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV slowly, over at least 1 minute.",
            "Give glycopyrronium 0.2 mg for each 1 mg of neostigmine, at the same time or just before. Give the anticholinergic first if the patient is bradycardic.",
            "Check the strength of the ampoule, because concentrations differ between products.",
        ],
        "monitor": [
            "Watch heart rate and ECG.",
            "Confirm a train-of-four ratio of 0.9 or more before extubation.",
            "Watch breathing in recovery.",
        ],
        "refs": ["nmb_neo_us", "nmb_neo_uk", "nmb_glyco"],
        "check": ["The 0.9 train-of-four ratio target is consensus practice, not stated on this label"],
    },

    "glycopyrrolate": {
        "summary": "Glycopyrronium is an antimuscarinic given with neostigmine to block its muscarinic effects. It is also used to treat bradycardia during surgery and to dry secretions. It does not cross the blood-brain barrier, so its central effects are few.",
        "adult": [
            {"for": "With neostigmine for reversal", "routes": [
                {"route": "IV", "lines": ["0.2 mg for each 1 mg of neostigmine, given at the same time"]},
            ]},
            {"for": "Intraoperative bradycardia or vagal reflexes", "routes": [
                {"route": "IV", "lines": ["0.1 mg, repeated every 2 to 3 minutes as needed"]},
            ]},
            {"for": "Pre-anaesthetic drying of secretions", "routes": [
                {"route": "IM", "lines": ["0.004 mg/kg 30 to 60 minutes before induction"]},
            ]},
        ],
        "paeds": [
            {"for": "Anaesthesia", "routes": [
                {"route": "IM (pre-anaesthetic)", "lines": ["0.004 mg/kg 30 to 60 minutes before induction; under 2 years may need up to 0.009 mg/kg"]},
                {"route": "IV (intraoperative)", "lines": ["0.004 mg/kg, maximum 0.1 mg per dose, every 2 to 3 minutes as needed", "With neostigmine: 0.2 mg per 1 mg neostigmine"]},
            ]},
            {"for": "Chronic drooling in neurological conditions, 3 to 16 years", "routes": [
                {"route": "Oral solution", "lines": ["Start 0.02 mg/kg three times daily; increase every 5 to 7 days as tolerated (US label)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Elimination falls in kidney failure, where the half-life is about 47 minutes against 19. A lower dose may be needed.",
        ],
        "hepatic": [
            "The label gives no specific advice.",
        ],
        "pregnancy": [
            "Data from caesarean section show no harm to mother or baby, and little crosses the placenta.",
        ],
        "lactation": [
            "There are no data. It may reduce the milk supply.",
        ],
        "moa": "It competitively blocks muscarinic receptors, which raises heart rate and dries secretions. It is a quaternary amine, so it hardly crosses the blood-brain barrier or placenta.",
        "adverse": {
            "common": [
                "Tachycardia is common.",
                "Dry mouth, urinary retention and constipation may occur.",
                "Vision may blur.",
                "Sweating is reduced.",
            ],
            "serious": [
                "Acute angle-closure glaucoma can occur.",
                "Reduced sweating can lead to heat illness.",
                "Arrhythmia can occur.",
                "Hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "Other anticholinergic drugs add to its effects. They include phenothiazines, antiparkinson drugs and tricyclic antidepressants.",
            "Solid oral potassium chloride stays longer in a slowed gut and may injure it more.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to glycopyrronium.",
            "Do not use it repeatedly in glaucoma, obstructive uropathy, bowel obstruction or paralytic ileus, myasthenia gravis, severe ulcerative colitis or toxic megacolon, or an unstable circulation in acute bleeding.",
        ],
        "cautions": [
            "Take care in fever and hot environments.",
            "Take care in tachyarrhythmia, heart failure and thyrotoxicosis.",
            "Take care in older men with an enlarged prostate.",
        ],
        "boxed": [],
        "admin": [
            "Give it IM or IV undiluted, or through a running saline line.",
            "It can share a syringe with neostigmine.",
            "It is not compatible with Hartmann's or with alkaline drugs such as thiopental, sodium bicarbonate, diazepam and dexamethasone.",
            "Vials with benzyl alcohol are not for newborns.",
        ],
        "monitor": [
            "Check heart rate.",
            "Check urine output and the bladder.",
            "Ask about the bowels during oral use.",
        ],
        "refs": ["nmb_glyco", "nmb_glyco_oral", "nmb_neo_us", "ismp_lasa"],
    },

    # ------------------------------------------------------------------ vasopressors and inotropes
    "noradrenaline": {
        "summary": "Noradrenaline is the first-line vasopressor in septic and other vasodilatory shock. In neurological patients it is the drug most often used to reach the target for cerebral perfusion pressure after head injury and for mean arterial pressure after spinal cord injury. It constricts arteries and veins with little change in heart rate. Correct low blood volume first, and watch the infusion site, because leakage kills tissue.",
        "adult": [
            {"for": "Septic and vasodilatory shock", "routes": [
                {"route": "IV infusion (dose as base)", "lines": ["Start 0.1 to 0.2 micrograms/kg/minute (UK) or 8 to 12 micrograms/minute (US); titrate to MAP 65 mmHg", "Usual maintenance 2 to 4 micrograms/minute; no fixed maximum, titrate to effect", "Add vasopressin rather than escalating when noradrenaline reaches 0.25 to 0.5 micrograms/kg/minute (Surviving Sepsis Campaign 2021)"]},
            ]},
            {"for": "Severe traumatic brain injury", "routes": [
                {"route": "IV infusion", "lines": ["Titrate to CPP 60 to 70 mmHg", "Systolic at least 100 mmHg at 50 to 69 years, or 110 mmHg at 15 to 49 or over 70 years (Brain Trauma Foundation)", "Avoid pushing CPP above 70 mmHg with fluids and pressors (lung injury risk)"]},
            ]},
            {"for": "Acute spinal cord injury", "routes": [
                {"route": "IV infusion", "lines": ["MAP 85 to 90 mmHg for 7 days (American neurosurgical societies 2013)", "AO Spine 2024: MAP at least 75 to 80 and not above 90 to 95 mmHg for 3 to 7 days"]},
            ]},
            {"for": "Delayed cerebral ischaemia after SAH (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["Raising blood pressure in symptomatic DCI can help; no target is set (American Heart Association 2023)", "Do not use prophylactic haemodynamic augmentation or hypervolaemia"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Labels do not establish paediatric dosing. Weight-based infusions in paediatric shock follow PICU protocols and specialist advice.",
        "renal": ["The label gives no dose change, so titrate to effect"],
        "hepatic": ["The label gives no dose change, so titrate to effect"],
        "pregnancy": [
            "Limited data show no rise in birth defects or adverse outcomes.",
            "Do not withhold it in life-threatening hypotension because of concern for the fetus.",
        ],
        "lactation": [
            "There are no data. Its half-life is short and it is poorly absorbed by mouth, so the infant is not expected to be exposed.",
        ],
        "moa": "It stimulates alpha-1 receptors, which strongly constricts arteries and veins and raises MAP. It moderately stimulates beta-1 receptors, which supports contractility. Reflex vagal slowing usually offsets any rise in heart rate.",
        "adverse": {
            "common": [
                "Hypertension with a reflex slowing of the heart may occur.",
                "Anxiety, headache and breathlessness are reported.",
            ],
            "serious": [
                "Fingers, toes, bowel and kidneys can become ischaemic.",
                "Leakage outside the vein causes necrosis.",
                "Arrhythmia and myocardial ischaemia can occur.",
                "Some products contain metabisulfite and cause allergic reactions in sensitive patients.",
            ],
        },
        "interactions": [
            "MAO inhibitors, including linezolid, and tricyclic antidepressants can cause severe, prolonged hypertension.",
            "Volatile anaesthetics with it can cause ventricular arrhythmia.",
            "It raises glucose, so adjust insulin.",
        ],
        "contra": [
            "The US label lists no absolute contraindication.",
            "Avoid it in thrombosis of the mesenteric or peripheral vessels.",
            "Correct hypovolaemia first.",
        ],
        "cautions": [
            "In hypovolaemia give volume before or with it.",
            "In older patients and in arterial disease avoid the veins of the leg.",
            "Take care in patients on MAO inhibitors.",
            "Do not stop it suddenly. Reduce it step by step.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it in glucose 5% or glucose-saline. The US label, which gives 4 mg in 1000 mL (4 micrograms/mL), does not recommend saline alone.",
            "A central line is preferred. The 2021 Surviving Sepsis Campaign guideline accepts a short start through a large vein at or above the elbow.",
            "Doses are written as base, and 1 mg of base equals about 2 mg of tartrate. Check which one your chart and ampoule use.",
            "If it leaks, stop the infusion and infiltrate the area with phentolamine 5 to 10 mg in 10 to 15 mL of sodium chloride 0.9%.",
        ],
        "monitor": [
            "Use an arterial line. Without one, measure blood pressure every 2 minutes while you adjust the rate, and then every 5 minutes.",
            "Follow intracranial pressure and perfusion pressure where they are measured.",
            "Watch the ECG and heart rate.",
            "Look at the infusion site, limbs and abdomen.",
            "Follow lactate, urine output and glucose.",
        ],
        "refs": ["va_levophed", "va_norad_uk", "va_ssc2021", "btf4", "va_ryken2013", "va_kwon2024", "aha_sah", "ismp_high"],
    },

    "adrenaline": {
        "summary": "Adrenaline is a catecholamine with alpha and beta effects. It is the first drug in anaphylaxis (IM) and in cardiac arrest (IV), and is infused for refractory septic shock or low output. Its strength is now labelled in mg/mL, not as a ratio.",
        "adult": [
            {"for": "Anaphylaxis", "routes": [
                {"route": "IM, 1 mg/mL, anterolateral thigh", "lines": ["0.5 mg (0.5 mL); repeat after 5 minutes if airway, breathing or circulation problems persist (Resuscitation Council UK 2021)", "US label: 0.3 to 0.5 mg, maximum 0.5 mg per injection, every 5 to 10 minutes"]},
                {"route": "IV infusion (refractory, specialist only)", "lines": ["RCUK peripheral protocol: 1 mg in 100 mL 0.9% sodium chloride, start 0.5 to 1 mL/kg/hour, titrate", "No IV boluses unless in cardiac arrest"]},
            ]},
            {"for": "Cardiac arrest", "routes": [
                {"route": "IV or IO", "lines": ["1 mg every 3 to 5 minutes", "Non-shockable rhythm: as soon as possible; shockable: after initial shocks fail (American Heart Association 2025)"]},
            ]},
            {"for": "Septic shock hypotension and low cardiac output", "routes": [
                {"route": "IV infusion", "lines": ["0.05 to 2 micrograms/kg/minute, titrated every 10 to 15 minutes in steps of 0.05 to 0.2", "Surviving Sepsis Campaign 2021: add when MAP stays low despite noradrenaline and vasopressin; wean over 12 to 24 hours"]},
            ]},
            {"for": "Bradycardia with compromise after atropine fails", "routes": [
                {"route": "IV infusion", "lines": ["May be considered (American Heart Association 2025); titrate to heart rate and perfusion"]},
            ]},
        ],
        "paeds": [
            {"for": "Anaphylaxis", "routes": [
                {"route": "IM, 1 mg/mL, anterolateral thigh (Resuscitation Council UK 2021)", "lines": ["Under 6 months: 100 to 150 micrograms (0.1 to 0.15 mL)", "6 months to 6 years: 150 micrograms (0.15 mL)", "6 to 12 years: 300 micrograms (0.3 mL)", "Over 12 years: 500 micrograms (300 micrograms if small or prepubertal); repeat after 5 minutes if needed"]},
                {"route": "IM or SC (US label)", "lines": ["Under 30 kg: 0.01 mg/kg, maximum 0.3 mg, every 5 to 10 minutes as needed"]},
            ]},
            {"for": "Cardiac arrest", "routes": [
                {"route": "IV or IO", "lines": ["0.01 mg/kg (0.1 mL/kg of 0.1 mg/mL), maximum 1 mg, every 3 to 5 minutes (American Heart Association paediatric life support, 2025)"]},
            ]},
        ],
        "paeds_note": "Septic shock infusion dosing in children is not established in the label. Follow PICU protocols.",
        "renal": [
            "No dose change is needed. An IV infusion can briefly constrict renal vessels and reduce urine output.",
        ],
        "hepatic": [
            "The label gives no guidance. The liver and other tissues do most of the clearance.",
        ],
        "pregnancy": [
            "Use it as usual for anaphylaxis and septic shock. Do not withhold it.",
            "Avoid it in the second stage of labour, and in obstetrics when blood pressure is above 130/80 mmHg.",
        ],
        "lactation": [
            "The infant is expected to receive very little, because it is poorly absorbed by mouth and has a short half-life. Use it normally.",
        ],
        "moa": "It stimulates beta-1 receptors (stronger and faster heartbeat), beta-2 receptors (bronchodilation and stable mast cells) and alpha-1 receptors (vasoconstriction). Low doses favour the beta effects, and higher doses add strong constriction.",
        "adverse": {
            "common": [
                "Tachycardia and palpitations are common.",
                "Anxiety, tremor and headache may occur.",
                "Glucose and lactate rise, and potassium falls.",
            ],
            "serious": [
                "Arrhythmia, myocardial ischaemia and stress cardiomyopathy can occur.",
                "IV use or overdose can cause severe hypertension and cerebral haemorrhage.",
                "Pulmonary oedema can occur.",
                "Leakage outside the vein, or injection into digits, hands or feet, can cause necrosis.",
                "Serious infections at the injection site have been reported.",
            ],
        },
        "interactions": [
            "With beta blockers its alpha effect is unopposed, which causes hypertension and bradycardia, and it works less well in anaphylaxis.",
            "Tricyclic antidepressants, MAO inhibitors, COMT inhibitors and other sympathomimetics strengthen its pressor effect.",
            "Halogenated anaesthetics, digoxin and quinidine add to the risk of arrhythmia.",
            "Alpha blockers, nitrates and other antihypertensives weaken its pressor effect.",
            "Corticosteroids, diuretics and theophylline add to hypokalaemia.",
        ],
        "contra": [
            "The US label gives no contraindication in a life-threatening emergency.",
        ],
        "cautions": [
            "Take care in coronary or other heart disease.",
            "Take care in hyperthyroidism, diabetes and Parkinson disease.",
            "Its sulfite content should not stop its use in anaphylaxis.",
        ],
        "boxed": [],
        "admin": [
            "In anaphylaxis inject it IM into the thigh, not into the buttock, digits, hands or feet.",
            "For an infusion dilute it in fluid that contains glucose. The US label uses 1 mg in 1000 mL, which gives 1 microgram/mL. Use a large vein and a pump.",
            "The old ratio 1:1000 means 1 mg/mL, and 1:10,000 means 0.1 mg/mL. Check the strength before every dose.",
            "Indian ampoules are usually 1 mg/mL. Never give this undiluted IV outside cardiac arrest.",
        ],
        "monitor": [
            "Monitor ECG and blood pressure continuously, with an arterial line for infusions.",
            "Check glucose, potassium and lactate.",
            "Look at the infusion site.",
            "Follow the response, and watch for anaphylaxis returning.",
        ],
        "refs": ["va_epi_us", "va_rcuk_ana", "va_aha_als2025", "d03_aha_pals2025", "va_ssc2021", "va_apsf2016", "ismp_high", "ismp_lasa"],
        "check": ["Stress cardiomyopathy and cerebral haemorrhage after IV overdose rest on general teaching, not the current label warnings"],
    },

    "phenylephrine": {
        "summary": "Phenylephrine is a pure alpha-1 agonist. It is given as small IV boluses or an infusion for hypotension under anaesthesia, including after spinal anaesthesia at caesarean section. It raises blood pressure, but slows the heart by reflex and can lower cardiac output.",
        "adult": [
            {"for": "Hypotension during anaesthesia, including neuraxial block at caesarean", "routes": [
                {"route": "IV bolus (100 micrograms/mL)", "lines": ["50 to 250 micrograms, usually 50 or 100 micrograms first, titrated to blood pressure"]},
                {"route": "IV infusion", "lines": ["0.5 to 1.4 micrograms/kg/minute, titrated to the blood pressure goal (10 mg in 500 mL gives 20 micrograms/mL)"]},
            ]},
            {"for": "Septic or vasodilatory shock", "routes": [
                {"route": "IV infusion (no bolus)", "lines": ["0.5 to 6 micrograms/kg/minute; above 6 adds little further rise in pressure"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The label says safety and effectiveness in children are not established. Paediatric use follows specialist anaesthesia protocols.",
        "renal": [
            "Patients on haemodialysis for end-stage kidney disease respond more, so consider lower doses.",
            "In septic shock it may increase the need for renal replacement therapy.",
        ],
        "hepatic": [
            "Patients with cirrhosis respond less, so larger doses may be needed.",
        ],
        "pregnancy": [
            "It is well established for hypotension with neuraxial anaesthesia at caesarean section.",
            "Otherwise use it only if it is clearly needed.",
        ],
        "lactation": [
            "There are no data. Its action is short and it is given as single doses, so the infant is unlikely to be exposed.",
        ],
        "moa": "It directly stimulates alpha-1 receptors, which constricts arterioles and veins and raises systemic vascular resistance. It has almost no beta activity, so the rise in pressure triggers a reflex fall in heart rate.",
        "adverse": {
            "common": [
                "Reflex bradycardia and hypertension are common.",
                "Nausea and vomiting may occur.",
                "Headache and nervousness may occur.",
            ],
            "serious": [
                "AV block, reduced cardiac output, angina or worse heart failure can occur.",
                "Pulmonary arterial pressure can rise.",
                "Peripheral and visceral ischaemia can occur.",
                "Leakage outside the vein can cause necrosis.",
                "The 10 mg/mL product contains sulfite, which can cause allergic reactions.",
            ],
        },
        "interactions": [
            "MAO inhibitors, tricyclic antidepressants, beta blockers, alpha-2 agonists, ergot alkaloids, steroids and atropine strengthen its pressor effect.",
            "Oxytocic drugs also strengthen it, and haemorrhagic stroke has been reported.",
            "Alpha blockers, phenothiazines and amiodarone weaken its effect.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to the product or its components.",
        ],
        "cautions": [
            "Take care in severe bradycardia or heart block. In neurogenic shock with bradycardia after cervical injury, a drug with beta activity is usually preferred.",
            "Take care in heart failure, angina and pulmonary hypertension.",
            "The response is exaggerated in autonomic dysfunction, including after spinal cord injury.",
        ],
        "boxed": [],
        "admin": [
            "Dilute the 10 mg/mL vial. For boluses, 10 mg in 100 mL gives 100 micrograms/mL.",
            "An undiluted bolus from the 10 mg/mL vial is a 100-fold overdose.",
            "Do not dilute ready-to-use 100 micrograms/mL products.",
            "Check whether the chart uses micrograms/minute or micrograms/kg/minute.",
        ],
        "monitor": [
            "Check blood pressure every few minutes during boluses and infusion.",
            "Check heart rate and rhythm.",
            "Look at the infusion site.",
            "Check kidney function in septic shock.",
        ],
        "refs": ["va_phenyl", "va_taman2025", "va_kwon2024", "ismp_high", "ismp_lasa"],
    },

    "vasopressin": {
        "summary": "Vasopressin raises blood pressure through a different receptor from noradrenaline. It is added in septic shock when the noradrenaline dose is climbing, which spares catecholamines. The dose is a number of units per minute, not per kilogram. In a brain-injured patient follow sodium closely, because it can fall during the infusion and rise when the infusion stops.",
        "adult": [
            {"for": "Septic shock", "routes": [
                {"route": "IV infusion", "lines": ["0.01 units/minute; increase by 0.005 units/minute every 10 to 15 minutes to target pressure", "Limited data above 0.07 units/minute; many units use a fixed 0.03 units/minute", "Add when noradrenaline reaches 0.25 to 0.5 micrograms/kg/minute (Surviving Sepsis Campaign 2021)"]},
            ]},
            {"for": "Post-cardiotomy shock", "routes": [
                {"route": "IV infusion", "lines": ["0.03 units/minute; titrate as above; limited data above 0.1 units/minute"]},
            ]},
            {"for": "Weaning", "routes": [
                {"route": "IV infusion", "lines": ["After 8 hours at target without catecholamines, reduce by 0.005 units/minute every hour as tolerated"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and effectiveness in children with vasodilatory shock are not established in the label.",
        "renal": ["The label gives no dose change"],
        "hepatic": ["The label gives no dose change"],
        "pregnancy": [
            "Higher doses may be needed in the second and third trimesters, because the placenta makes vasopressinase.",
            "It can cause tonic contractions of the uterus.",
        ],
        "lactation": [
            "There are no data. It is a peptide that the infant's gut destroys, so exposure is unlikely.",
        ],
        "moa": "It stimulates V1 receptors on vascular smooth muscle, which constricts vessels without adrenergic receptors. It also stimulates V2 receptors in the kidney, which retains water.",
        "adverse": {
            "common": [
                "Sodium may fall.",
                "The heart may slow and cardiac output fall.",
                "The skin becomes pale or mottled.",
            ],
            "serious": [
                "The heart, bowel, fingers and skin can become ischaemic.",
                "Arrhythmia, including atrial fibrillation, can occur.",
                "Diabetes insipidus may appear when the infusion stops.",
                "Platelets may fall.",
            ],
        },
        "interactions": [
            "Catecholamines, indometacin and ganglion blockers strengthen its pressor effect.",
            "Drugs that cause SIADH, such as SSRIs, tricyclic antidepressants and chlorpropamide, strengthen it.",
            "Drugs that cause diabetes insipidus, such as lithium, demeclocycline, foscarnet and clozapine, weaken it.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to vasopressin, or to chlorobutanol in products that contain it.",
        ],
        "cautions": [
            "Take care in coronary artery disease and low cardiac output.",
            "In brain injury sodium may fall during the infusion, and polyuria with a high sodium may follow.",
            "It is not interchangeable with desmopressin.",
        ],
        "boxed": [],
        "admin": [
            "Dilute the 20 units/mL vial, usually to 0.1 to 1 unit/mL, in sodium chloride 0.9% or glucose 5%.",
            "Use a dedicated line and an infusion pump.",
        ],
        "monitor": [
            "Use an arterial line.",
            "Follow sodium, urine output and osmolality during the infusion and after it stops.",
            "Look for cold fingers and toes and signs of gut ischaemia.",
            "Measure cardiac output where possible.",
        ],
        "refs": ["va_vasostrict", "va_vaso_baxter", "va_ssc2021", "va_aha_als2025", "ismp_high", "ismp_lasa"],
        "check": ["Usual dilution of 0.1 to 1 unit/mL and the fixed 0.03 units/minute practice were not re-read in the current label", "Hepatic and renal 'no adjustment' rests on absence of guidance in the label"],
    },

    "dopamine": {
        "summary": "The effect of dopamine changes with its dose. It acts on dopamine receptors at low rates, beta-1 receptors at moderate rates and alpha receptors at high rates. It is now a second-line drug, for when noradrenaline is unavailable or for bradycardia with poor perfusion.",
        "adult": [
            {"for": "Shock", "routes": [
                {"route": "IV infusion", "lines": ["Start 2 to 5 micrograms/kg/minute; titrate in steps of 5 to 10 micrograms/kg/minute", "Maximum 50 micrograms/kg/minute", "Surviving Sepsis Campaign 2021: only if noradrenaline is unavailable, watching for arrhythmia"]},
            ]},
            {"for": "Bradycardia with compromise after atropine fails", "routes": [
                {"route": "IV infusion", "lines": ["May be considered (American Heart Association 2025); titrate to heart rate and perfusion"]},
            ]},
            {"for": "Patients on MAO inhibitors", "routes": [
                {"route": "IV infusion", "lines": ["Start at no more than one-tenth of the usual dose"]},
            ]},
        ],
        "paeds": [
            {"for": "Shock", "routes": [
                {"route": "IV infusion", "lines": ["Used from birth to adolescence at adult micrograms/kg/minute doses (label)", "Never infuse through an umbilical artery catheter", "Extravasation: phentolamine 0.1 to 0.2 mg/kg, maximum 10 mg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Low-dose dopamine does not protect the kidney. The Surviving Sepsis Campaign 2021 guideline recommends against it for that purpose.",
            "In hypovolaemia it can reduce blood flow to the kidney even when the pressure is normal.",
        ],
        "hepatic": ["The label gives no dose change"],
        "pregnancy": [
            "There are no human data. Do not withhold it in life-threatening hypotension.",
            "With some oxytocics it can cause severe hypertension in the mother.",
        ],
        "lactation": ["There are no data"],
        "moa": "Below about 5 micrograms/kg/minute it stimulates dopamine receptors in renal and mesenteric vessels. At 5 to 10 it stimulates beta-1 receptors, and above 10 alpha-1 vasoconstriction dominates. It also releases noradrenaline from nerve endings.",
        "adverse": {
            "common": [
                "Palpitations, tachycardia and ectopic beats are common.",
                "Nausea and vomiting may occur.",
                "Headache and anxiety may occur.",
            ],
            "serious": [
                "Tachyarrhythmia and angina can occur. In shock and spinal cord injury it causes more arrhythmia than noradrenaline.",
                "Severe constriction of peripheral and visceral vessels can cause ischaemia.",
                "Leakage outside the vein can cause necrosis.",
                "Sulfite-sensitive patients can have allergic reactions.",
            ],
        },
        "interactions": [
            "MAO inhibitors greatly increase its effect, so reduce the dose.",
            "Tricyclic antidepressants strengthen its effect on the circulation.",
            "Halogenated anaesthetics can cause arrhythmia with it.",
            "Hypotension and bradycardia have been reported when IV phenytoin was given during a dopamine infusion.",
        ],
        "contra": [
            "Do not give it in phaeochromocytoma.",
        ],
        "cautions": [
            "Correct hypovolaemia, acidosis and hypoxia first.",
            "Take care in peripheral vascular disease.",
            "Wean it gradually, because an abrupt stop can cause hypotension.",
        ],
        "boxed": [],
        "admin": [
            "Dilute the 40 mg/mL vial and use it within 24 hours. For example, 200 mg in 250 mL gives 800 micrograms/mL.",
            "Use a large vein and an infusion pump, preferably where the patient can be monitored.",
            "Do not run it with sodium bicarbonate or other alkaline solutions, blood or iron salts.",
            "If it leaks outside the vein, infiltrate phentolamine 5 to 10 mg in 10 to 15 mL of 0.9% sodium chloride.",
        ],
        "monitor": [
            "Monitor ECG and blood pressure continuously.",
            "Look at the skin of the hands and feet.",
            "Check the infusion site for free flow and leakage.",
            "Follow urine output.",
        ],
        "refs": ["va_dopamine", "va_ssc2021", "va_aha_als2025", "va_taman2025", "va_kwon2024", "ismp_high", "ismp_lasa"],
        "check": ["The phenytoin interaction rests on general teaching, not the current dopamine label"],
    },

    "dobutamine": {
        "summary": "Dobutamine is a synthetic beta-1 agonist that strengthens the heartbeat and raises cardiac output, with little effect on blood pressure. It is used for low output from heart failure or septic cardiomyopathy, usually together with a vasopressor.",
        "adult": [
            {"for": "Cardiac decompensation and low cardiac output", "routes": [
                {"route": "IV infusion", "lines": ["Start 0.5 to 1 microgram/kg/minute; titrate every few minutes", "Usual range 2 to 20 micrograms/kg/minute; up to 40 rarely needed"]},
            ]},
            {"for": "Septic shock with cardiac dysfunction and persisting hypoperfusion", "routes": [
                {"route": "IV infusion", "lines": ["Add to noradrenaline, or use adrenaline alone (Surviving Sepsis Campaign 2021); dose as above"]},
            ]},
            {"for": "Low output from stress cardiomyopathy after SAH (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["Dose as above with echocardiographic guidance; specialist decision"]},
            ]},
        ],
        "paeds": [
            {"for": "Low cardiac output", "routes": [
                {"route": "IV infusion", "lines": ["Raises output in all paediatric age groups (label); no separate dose given", "Adult micrograms/kg/minute range is used in practice", "In premature neonates it raises blood pressure less well than dopamine"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["The label gives no dose change"],
        "hepatic": ["The label gives no dose change"],
        "pregnancy": [
            "There are no adequate human studies, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. The label advises stopping breastfeeding during treatment.",
        ],
        "moa": "It mainly stimulates beta-1 receptors, which increases contractility with a modest rise in heart rate. Its mild beta-2 and alpha-1 effects roughly balance, so blood pressure changes little.",
        "adverse": {
            "common": [
                "Heart rate rises by 5 to 15 beats/minute, and systolic pressure by 10 to 20 mmHg.",
                "Ventricular ectopic beats may occur.",
                "Potassium may fall slightly.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Ventricular tachycardia, a fast ventricular response in atrial fibrillation, and myocardial ischaemia can occur.",
                "Blood pressure can fall suddenly.",
                "Hypersensitivity can occur, including reactions to sulfite.",
                "Skin necrosis after leakage is rare.",
            ],
        },
        "interactions": [
            "Recent beta blockers weaken its effect.",
            "With nitroprusside, cardiac output is higher and wedge pressure lower.",
        ],
        "contra": [
            "Do not give it in hypertrophic obstructive cardiomyopathy (idiopathic hypertrophic subaortic stenosis).",
            "Do not give it after hypersensitivity to dobutamine.",
        ],
        "cautions": [
            "Correct hypovolaemia first.",
            "In atrial fibrillation control the rate first.",
            "Take care in severe aortic stenosis or another fixed obstruction.",
            "Take care after a recent myocardial infarction.",
        ],
        "boxed": [],
        "admin": [
            "Dilute the 12.5 mg/mL vial to at least 50 mL in 5% glucose or 0.9% sodium chloride, and use it within 24 hours.",
            "Do not add it to sodium bicarbonate or another alkaline solution.",
            "It can run through a peripheral vein, by pump.",
        ],
        "monitor": [
            "Monitor ECG and blood pressure continuously.",
            "Follow cardiac output, echocardiography or filling pressures where available.",
            "Check potassium.",
            "Follow lactate and urine output.",
        ],
        "refs": ["va_dobutamine", "va_ssc2021", "aha_sah", "ismp_high", "ismp_lasa"],
        "check": ["Use after SAH for stress cardiomyopathy is not addressed by the label. Confirm against the American Heart Association 2023 SAH guideline text", "Paediatric use of the adult micrograms/kg/minute range is general practice"],
    },
}
