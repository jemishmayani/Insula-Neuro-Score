# -*- coding: utf-8 -*-
"""Batch d03: analgesics, local anaesthetics, neuromuscular blockers and reversal, vasopressors and inotropes.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d03_apap_susp_uk": "Paracetamol 120 mg/5 ml Oral Suspension (Pinewood Laboratories, PL 04917/0083) SmPC, electronic Medicines Compendium, text revised 10 Jan 2026.",
    "d03_ibu_susp_uk": "Nurofen for Children Orange 3 months to 12 years (ibuprofen 100 mg/5 ml oral suspension) SmPC, Reckitt Benckiser Healthcare (UK), electronic Medicines Compendium, revised 6 Feb 2025.",
    "d03_aha_pals2025": "American Heart Association. Part 8: Pediatric Advanced Life Support, and the Pediatric Cardiac Arrest Algorithm. 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care. Circulation. 2025.",
}

_NSAID_BOX = "US class boxed warning: higher risk of serious cardiovascular thrombotic events (heart attack, stroke) and of serious GI bleeding, ulceration and perforation; contraindicated for pain around CABG surgery"

DETAIL = {
    # ------------------------------------------------------------------ analgesics
    "paracetamol": {
        "summary": "Non-opioid analgesic and antipyretic. It is the base of multimodal analgesia after craniotomy and spine surgery and the usual first drug for fever in brain injury. It does not affect platelets, so it adds no bleeding risk.",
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
        "renal": ["CrCl 30 mL/min or less: give IV doses at least 6 hours apart", "Consider a lower total daily dose in severe impairment (US label)"],
        "hepatic": ["IV form contraindicated in severe hepatic impairment or severe active liver disease", "Mild to moderate liver disease or chronic alcohol use: maximum 3 g/day and monitor liver tests"],
        "pregnancy": ["Analgesic of choice in pregnancy; use the lowest effective dose for the shortest time", "Large epidemiological studies show no clear link with birth defects or miscarriage"],
        "lactation": ["Passes into milk in small amounts (about 1 to 2% of the maternal dose); compatible with breastfeeding"],
        "moa": "Acts centrally to relieve pain and lower fever, probably through central COX inhibition and descending serotonergic pathways. It has little peripheral anti-inflammatory effect and no effect on platelets.",
        "adverse": {
            "common": ["Gastrointestinal: nausea and vomiting (IV use)", "Nervous system: headache, insomnia", "Cardiovascular: hypotension during IV infusion, mainly in the critically ill"],
            "serious": ["Liver: hepatotoxicity and acute liver failure in overdose, or at lower doses with risk factors", "Medication error: tenfold overdose from mg and mL confusion with the IV solution, mostly in infants", "Skin: Stevens-Johnson syndrome, toxic epidermal necrolysis and acute generalised exanthematous pustulosis (rare)", "Immune: anaphylaxis (rare)", "Metabolic: high anion gap metabolic acidosis (pyroglutamic acidosis) with flucloxacillin or in malnourished patients"],
        },
        "interactions": ["Warfarin: regular use for several days can raise the INR", "Flucloxacillin: pyroglutamic acidosis, mainly with sepsis, malnutrition or kidney disease", "Other paracetamol-containing products: risk of unintended overdose", "Enzyme-inducing antiepileptics (phenytoin, carbamazepine, phenobarbital) and isoniazid: may raise the risk of liver injury", "Metoclopramide speeds and colestyramine reduces oral absorption"],
        "contra": ["Hypersensitivity to paracetamol", "Severe hepatic impairment or severe active liver disease (IV form)"],
        "cautions": ["Weight under 50 kg, chronic malnutrition, dehydration or chronic alcohol use", "Severe renal impairment", "Prolonged high-dose use"],
        "boxed": ["IV form (US): medication errors and hepatotoxicity; dose by weight under 50 kg and keep the total from all sources within the daily maximum"],
        "admin": ["IV: infuse over 15 minutes; the solution is 10 mg/mL, so prescribe in mg and convert to mL deliberately", "For doses under 60 mL, use a syringe pump rather than the bag", "Do not give IV and oral doses together beyond the daily maximum", "Oral: with or without food"],
        "monitor": ["Total daily dose from all routes and products", "Weight before IV dosing", "Liver tests with prolonged use or risk factors", "Temperature and pain scores"],
        "refs": ["an_apap_iv", "an_apap_iv_uk", "an_apap_oral", "d03_apap_susp_uk", "an_mhra_apap", "an_prospect_cranio", "an_prospect_spine", "an_nice_lbp"],
        "check": ["Oral 15 mg/kg per dose in children is common practice; the UK suspension label doses by age band", "The interaction with enzyme-inducing antiepileptics and isoniazid rests on general teaching"],
    },

    "ibuprofen": {
        "summary": "Non-selective NSAID for mild to moderate pain, fever and inflammation. Given orally or IV, it is part of multimodal analgesia after spine surgery and a first choice for acute low back pain and headache.",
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
        "renal": ["Avoid in advanced renal disease unless benefit outweighs the risk", "Correct dehydration first; monitor creatinine and potassium in older, dehydrated or ICU patients", "Contraindicated in renal failure (UK SmPC)"],
        "hepatic": ["Contraindicated in severe hepatic failure (UK SmPC)", "Stop if liver tests rise persistently"],
        "pregnancy": ["20 to 30 weeks: only if needed, lowest dose, shortest time (risk of oligohydramnios and fetal kidney dysfunction)", "From about 30 weeks: avoid (premature closure of the ductus arteriosus); contraindicated in the third trimester in the UK"],
        "lactation": ["Very low amounts pass into milk; no infant harm reported; suitable during breastfeeding"],
        "moa": "Reversibly inhibits COX-1 and COX-2, so less prostaglandin is made, giving analgesic, anti-inflammatory and antipyretic effects. COX-1 block also reduces platelet aggregation, gastric protection and kidney blood flow when the patient is volume depleted.",
        "adverse": {
            "common": ["Gastrointestinal: dyspepsia, nausea, flatulence, abdominal pain", "Nervous system: headache, dizziness", "Fluid: mild oedema and fluid retention"],
            "serious": ["Gastrointestinal: ulceration, bleeding and perforation", "Cardiovascular: myocardial infarction and stroke, more with high doses and long use; hypertension and heart failure", "Renal: acute kidney injury and hyperkalaemia", "Respiratory: bronchospasm in aspirin-sensitive asthma", "Skin and immune: serious skin reactions, DRESS and anaphylaxis (rare)"],
        },
        "interactions": ["Anticoagulants, antiplatelets, SSRIs and SNRIs: higher bleeding risk", "Low-dose aspirin: may blunt its antiplatelet effect; avoid regular use together", "ACE inhibitors, ARBs and diuretics: weaker effect and risk of acute kidney injury", "Lithium: raised lithium levels", "Methotrexate: more toxicity", "Corticosteroids: more GI bleeding"],
        "contra": ["Hypersensitivity to ibuprofen", "Asthma, urticaria or allergic reactions after aspirin or another NSAID", "Pain around CABG surgery", "Active peptic ulcer or GI bleeding", "Severe heart, liver or kidney failure", "Third trimester of pregnancy"],
        "cautions": ["Previous GI bleeding or ulcer, older age, steroid or anticoagulant use: consider GI protection", "Hypertension, heart failure or cardiovascular disease", "Dehydration and hypovolaemia"],
        "boxed": [_NSAID_BOX],
        "admin": ["Oral: take with food or milk", "IV vials (100 mg/mL) must be diluted to 4 mg/mL or less in 0.9% sodium chloride, 5% glucose or Hartmann's", "Infuse over at least 30 minutes in adults and at least 10 minutes in children", "Ready-mixed 4 mg/mL bags are for 800 mg doses only; do not dilute them"],
        "monitor": ["Creatinine, potassium and urine output", "Blood pressure", "Signs of GI bleeding", "Liver tests with long use"],
        "refs": ["an_ibu", "an_ibu_iv", "d03_ibu_susp_uk", "an_nice_lbp", "an_acp_lbp", "an_prospect_spine"],
    },

    "diclofenac": {
        "summary": "Non-selective NSAID used widely in India as tablets, IM injection and IV infusion for musculoskeletal, postoperative and renal colic pain. It carries a higher arterial thrombotic risk than some NSAIDs, and its IV contraindications cover many neurosurgical patients.",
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
        "renal": ["Contraindicated in renal failure", "IV use contraindicated in moderate or severe impairment (creatinine above 160 micromol/L) and in hypovolaemia or dehydration", "Monitor creatinine and potassium in any kidney impairment"],
        "hepatic": ["Contraindicated in hepatic failure", "Liver enzymes often rise; check liver tests during longer courses and stop if hepatitis develops"],
        "pregnancy": ["Contraindicated in the last trimester", "First and second trimesters: avoid unless clearly needed, at the lowest dose; from 20 weeks it can reduce amniotic fluid"],
        "lactation": ["Small amounts pass into milk; the UK labels advise against use while breastfeeding"],
        "moa": "Inhibits COX-1 and COX-2, with some COX-2 preference, reducing prostaglandin synthesis for analgesic, anti-inflammatory and antipyretic effects. The COX-2 preference may explain its higher arterial thrombotic risk.",
        "adverse": {
            "common": ["Gastrointestinal: dyspepsia, nausea, diarrhoea, abdominal pain", "Nervous system: headache, dizziness", "Liver: raised transaminases", "Local: pain and induration at the IM site; rash"],
            "serious": ["Cardiovascular: myocardial infarction and stroke, especially at 150 mg/day and with long use", "Gastrointestinal: ulceration, bleeding and perforation", "Liver: hepatitis, rarely fulminant", "Renal: acute kidney injury, fluid retention, hyperkalaemia", "Skin: injection site necrosis and Nicolau syndrome after IM injection; severe skin reactions", "Immune: anaphylaxis and bronchospasm"],
        },
        "interactions": ["Anticoagulants (including low-dose heparin for IV use), antiplatelets, SSRIs and SNRIs: higher bleeding risk", "ACE inhibitors, ARBs and diuretics: weaker effect and risk of acute kidney injury", "Lithium and methotrexate: raised levels and toxicity", "Ciclosporin and tacrolimus: more nephrotoxicity", "Strong CYP2C9 inhibitors (voriconazole) raise levels"],
        "contra": ["Active or previous peptic ulcer, GI bleeding or perforation", "Heart failure (NYHA II to IV), ischaemic heart disease, peripheral arterial disease or cerebrovascular disease, including previous stroke or TIA", "Hepatic or renal failure", "Last trimester of pregnancy", "Aspirin- or NSAID-induced asthma, urticaria or rhinitis", "IV use: other NSAIDs or anticoagulants, bleeding disorders, history of intracranial bleeding, high-bleeding-risk surgery, asthma, hypovolaemia, moderate or severe kidney impairment"],
        "cautions": ["Hypertension, diabetes, high cholesterol or smoking (cardiovascular risk)", "Older or frail patients", "After cranial surgery: check the IV contraindications before use"],
        "boxed": ["US labels carry the NSAID class boxed warning for cardiovascular thrombotic events and GI bleeding, and contraindicate use around CABG surgery"],
        "admin": ["IV: dilute 75 mg in 100 to 500 mL of 0.9% sodium chloride or 5% glucose buffered with sodium bicarbonate, then infuse; never give as a bolus", "IM: deep into the upper outer gluteal muscle with a long needle; avoid subcutaneous or fat injection", "Oral: swallow prolonged-release tablets whole with food"],
        "monitor": ["Creatinine, potassium and urine output", "Liver tests with longer courses", "Blood pressure", "IM injection site"],
        "refs": ["an_diclo_inj", "an_diclo_sr", "an_nice_lbp", "pi"],
        "check": ["Breastfeeding advice and the bicarbonate-buffered dilution are from the UK SmPC; confirm against the Indian product insert in use", "US boxed warning statement rests on US diclofenac labels, not fetched for this page"],
    },

    "ketorolac": {
        "summary": "Potent parenteral NSAID for short-term moderately severe pain, giving analgesia close to a moderate opioid dose. Treatment is capped at 5 days, and the label contraindicates it in cerebrovascular bleeding and before major surgery.",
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
        "paeds_note": "The US label says ketorolac is not indicated in children; safety below 17 years is not established.",
        "renal": ["Contraindicated in advanced renal impairment or risk of renal failure from volume depletion", "Moderately raised creatinine: use the reduced dose (15 mg every 6 hours, maximum 60 mg/day)", "Correct hypovolaemia before the first dose"],
        "hepatic": ["Use with caution in liver disease", "Stop if signs of liver disease, eosinophilia or rash develop"],
        "pregnancy": ["Avoid from about 30 weeks (premature ductal closure)", "20 to 30 weeks: limit dose and duration", "Contraindicated during labour and delivery"],
        "lactation": ["Passes into milk in low amounts (about 0.4% of the maternal dose); use with caution"],
        "moa": "Strongly inhibits COX-1 and COX-2, blocking prostaglandin synthesis. It inhibits platelet function, and its renal and GI toxicity rise with dose, duration, age and volume depletion.",
        "adverse": {
            "common": ["Gastrointestinal: abdominal pain, dyspepsia, nausea", "Nervous system: headache, drowsiness, dizziness", "Fluid: oedema", "Local: injection site pain"],
            "serious": ["Bleeding: surgical-site and postoperative bleeding", "Gastrointestinal: ulceration, bleeding and perforation", "Renal: acute kidney injury", "Cardiovascular: thrombotic events, hypertension", "Immune: anaphylactoid reactions, bronchospasm, severe skin reactions"],
        },
        "interactions": ["Aspirin and other NSAIDs: contraindicated", "Probenecid and pentoxifylline: contraindicated", "Anticoagulants, therapeutic heparin, antiplatelets, SSRIs and SNRIs: higher bleeding risk", "ACE inhibitors, ARBs and diuretics: renal impairment", "Lithium and methotrexate: raised levels and toxicity"],
        "contra": ["Suspected or confirmed cerebrovascular bleeding, bleeding disorder, incomplete haemostasis or high bleeding risk", "Prophylactic analgesia before any major surgery", "Active or previous peptic ulcer or GI bleeding", "Advanced renal impairment or volume depletion", "Pain around CABG surgery", "Aspirin, other NSAIDs, probenecid or pentoxifylline", "Intrathecal or epidural use", "Labour and delivery", "Aspirin- or NSAID-induced allergy"],
        "cautions": ["Age 65 or over, weight under 50 kg", "After cranial surgery: PROSPECT could not conclude on safety after craniotomy", "Name confusion with ketamine (Ketalar): check drug and strength"],
        "boxed": ["Maximum 5 days of injection and tablets combined", "GI bleeding, ulceration and perforation", "Cardiovascular thrombotic events; contraindicated around CABG", "Renal failure risk; correct hypovolaemia first", "Bleeding risk; contraindicated in cerebrovascular bleeding and before major surgery", "Lower doses at 65 years or older, under 50 kg, or with raised creatinine", "Hypersensitivity reactions; not for intrathecal or epidural use"],
        "admin": ["IV: bolus over at least 15 seconds", "IM: slowly and deep into the muscle", "Do not give intrathecally or epidurally (contains alcohol)", "Record the start date and stop by day 5"],
        "monitor": ["Creatinine, urine output and potassium", "Wound and drain output", "Signs of GI bleeding", "Number of days of treatment"],
        "refs": ["an_ketorolac", "an_prospect_cranio", "an_prospect_spine", "ismp_lasa"],
    },

    "naproxen": {
        "summary": "Long-acting non-selective NSAID taken twice daily for acute pain, low back pain, arthritis, gout and dysmenorrhoea. It shares the class cardiovascular, GI and kidney risks.",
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
        "renal": ["CrCl under 30 mL/min: not recommended", "Correct dehydration first; monitor creatinine in mild to moderate impairment"],
        "hepatic": ["Use the lowest effective dose in liver disease; unbound drug rises in chronic alcoholic liver disease"],
        "pregnancy": ["20 to 30 weeks: only if needed, lowest dose, shortest time", "Avoid from about 30 weeks (premature ductal closure, oligohydramnios)"],
        "lactation": ["Passes into milk; its long half-life makes ibuprofen a better choice for short-term use when breastfeeding"],
        "moa": "Reversibly inhibits COX-1 and COX-2, reducing prostaglandin synthesis. Its long half-life of 12 to 17 hours allows twice-daily dosing.",
        "adverse": {
            "common": ["Gastrointestinal: dyspepsia, heartburn, nausea, abdominal pain", "Nervous system: drowsiness, dizziness, headache", "Fluid: oedema"],
            "serious": ["Gastrointestinal: ulceration, bleeding and perforation", "Cardiovascular: myocardial infarction, stroke, hypertension, heart failure", "Renal: acute kidney injury, hyperkalaemia", "Immune and skin: anaphylaxis, severe skin reactions"],
        },
        "interactions": ["Anticoagulants, antiplatelets, SSRIs and SNRIs: higher bleeding risk", "ACE inhibitors, ARBs, beta blockers and diuretics: weaker effect and renal risk", "Lithium: raised levels", "Methotrexate: more toxicity", "Probenecid: raised naproxen levels and longer half-life"],
        "contra": ["Hypersensitivity to naproxen", "Asthma, urticaria or allergic reactions after aspirin or another NSAID", "Pain around CABG surgery"],
        "cautions": ["Previous GI bleeding or ulcer", "Cardiovascular disease, hypertension, heart failure", "Older patients", "Write which salt is meant: naproxen 250 mg equals naproxen sodium 275 mg"],
        "boxed": [_NSAID_BOX],
        "admin": ["Take with food or milk", "Enteric-coated tablets are not for initial treatment of acute pain (slow onset)", "Do not crush or chew enteric-coated or prolonged-release forms"],
        "monitor": ["Creatinine and blood pressure", "Signs of GI bleeding"],
        "refs": ["an_naproxen", "an_nice_lbp", "an_acp_lbp"],
        "check": ["Paediatric juvenile arthritis dose of 10 mg/kg/day is from the US label suspension section, not re-read for this page", "Preference for ibuprofen over naproxen in breastfeeding is general teaching"],
    },

    "etoricoxib": {
        "summary": "Once-daily selective COX-2 inhibitor for arthritis, acute gout and short-term pain, often prescribed in India for back pain. It is not FDA approved and is contraindicated after stroke or TIA and in uncontrolled hypertension.",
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
        "paeds_note": "Not for children or adolescents under 16 years (UK SmPC).",
        "renal": ["CrCl 30 mL/min or more: no change", "CrCl under 30 mL/min: contraindicated"],
        "hepatic": ["Child-Pugh 5 to 6: maximum 60 mg/day", "Child-Pugh 7 to 9: maximum 30 mg/day", "Child-Pugh 10 or more: contraindicated"],
        "pregnancy": ["Contraindicated throughout pregnancy (UK SmPC)"],
        "lactation": ["Contraindicated during breastfeeding (UK SmPC)"],
        "moa": "Selectively inhibits COX-2, giving analgesic and anti-inflammatory effects with less gastric injury and no platelet effect at usual doses. Loss of COX-2 prostacyclin may tip the balance toward thrombosis and raise blood pressure.",
        "adverse": {
            "common": ["Cardiovascular: hypertension, oedema", "Gastrointestinal: dyspepsia, abdominal pain, diarrhoea", "Nervous system: dizziness, headache", "Liver: raised transaminases"],
            "serious": ["Cardiovascular: myocardial infarction and stroke, rising with dose and duration", "Gastrointestinal: ulceration and bleeding (less than non-selective NSAIDs)", "Renal: acute kidney injury", "Skin and immune: anaphylaxis, angioedema, severe skin reactions"],
        },
        "interactions": ["Warfarin: INR may rise", "ACE inhibitors, ARBs and diuretics: weaker effect and renal risk", "Lithium and methotrexate: raised levels and toxicity", "Low-dose aspirin: more GI complications; do not stop aspirin used for prevention", "Rifampicin: lowers etoricoxib levels"],
        "contra": ["Ischaemic heart disease, peripheral arterial disease or cerebrovascular disease (including previous stroke or TIA)", "Heart failure NYHA II to IV", "Hypertension persistently above 140/90 mmHg", "Active peptic ulcer or GI bleeding; inflammatory bowel disease", "CrCl under 30 mL/min; severe hepatic dysfunction", "Pregnancy and breastfeeding", "Aspirin- or NSAID-induced asthma, urticaria or angioedema"],
        "cautions": ["Cardiovascular risk factors (diabetes, smoking, high cholesterol)", "Dehydration", "Not FDA approved; doses follow the UK SmPC"],
        "boxed": [],
        "admin": ["Once daily, with or without food", "Use the lowest dose for the shortest time and review the need regularly"],
        "monitor": ["Blood pressure within 2 weeks of starting and periodically", "Creatinine", "Cardiovascular risk factors"],
        "refs": ["an_etoricoxib"],
    },

    "celecoxib": {
        "summary": "Selective COX-2 inhibitor used as the NSAID part of multimodal analgesia after spine surgery and craniotomy, and for arthritis and acute pain. It does not affect platelets but carries the NSAID cardiovascular and GI boxed warnings.",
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
        "renal": ["Avoid in advanced renal disease unless the benefit outweighs the risk", "Correct dehydration first; monitor creatinine"],
        "hepatic": ["Moderate impairment (Child-Pugh B): halve the daily dose", "Severe impairment: not recommended"],
        "pregnancy": ["20 to 30 weeks: only if needed, lowest dose, shortest time", "Avoid from about 30 weeks"],
        "lactation": ["Small amounts pass into milk; limited data show no infant harm"],
        "moa": "Selectively inhibits COX-2, reducing inflammatory prostaglandins with less gastric injury and no platelet effect at usual doses. It is metabolised mainly by CYP2C9.",
        "adverse": {
            "common": ["Gastrointestinal: dyspepsia, abdominal pain, diarrhoea", "Cardiovascular: hypertension, peripheral oedema", "Nervous system: headache, dizziness", "Skin: rash"],
            "serious": ["Cardiovascular: myocardial infarction and stroke", "Gastrointestinal: ulceration and bleeding", "Renal: acute kidney injury", "Skin: Stevens-Johnson syndrome, DRESS", "Blood: disseminated intravascular coagulation in systemic-onset juvenile arthritis"],
        },
        "interactions": ["Warfarin, antiplatelets, SSRIs and SNRIs: higher bleeding risk", "Fluconazole (CYP2C9 inhibitor): doubles levels; start at the lowest dose", "ACE inhibitors, ARBs, beta blockers and diuretics: weaker effect and renal risk", "Lithium: raised levels", "Methotrexate and ciclosporin: more toxicity", "Raises levels of CYP2D6 substrates (some antidepressants, metoprolol)"],
        "contra": ["Hypersensitivity to celecoxib", "Allergic reactions to sulfonamides", "Asthma, urticaria or allergic reactions after aspirin or another NSAID", "Pain around CABG surgery"],
        "cautions": ["CYP2C9 poor metabolisers: start at half the lowest dose", "Cardiovascular disease or risk factors", "Previous GI bleeding"],
        "boxed": [_NSAID_BOX],
        "admin": ["Take with or without food", "Use the lowest effective dose for the shortest time"],
        "monitor": ["Blood pressure", "Creatinine", "Signs of GI bleeding"],
        "refs": ["an_celecoxib", "an_prospect_spine", "an_prospect_cranio", "ismp_lasa"],
        "check": ["Lactation line rests on the label summary and LactMed, which were not re-read in full for this page"],
    },

    # ------------------------------------------------------------------ local anaesthetics
    "lidocaine": {
        "summary": "Intermediate-acting amide local anaesthetic used for scalp and pin-site infiltration, nerve blocks and epidurals. A separate IV product is an antiarrhythmic, and IV doses before intubation in head injury lack outcome evidence.",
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
        "renal": ["Kinetics of lidocaine itself are unchanged", "Metabolites can accumulate with repeated doses or infusions"],
        "hepatic": ["Half-life can double or more", "Moderate to severe impairment: reduce the dose and watch closely for toxicity"],
        "pregnancy": ["Decades of use show no link with birth defects or miscarriage", "Neuraxial use can cause maternal hypotension; monitor the fetal heart"],
        "lactation": ["Small amounts in milk and poor oral absorption by the infant; compatible with breastfeeding"],
        "moa": "Blocks voltage-gated sodium channels from inside the nerve membrane, stopping impulse generation and conduction. Adding adrenaline slows absorption, prolongs the block and raises the safe maximum dose.",
        "adverse": {
            "common": ["Local: pain, bruising or swelling at the injection site", "Nervous system: transient perioral tingling, light-headedness at higher levels", "Cardiovascular: hypotension and bradycardia after neuraxial block"],
            "serious": ["Local anaesthetic systemic toxicity: tinnitus, metallic taste, confusion, seizures, then bradycardia, arrhythmia and cardiac arrest", "Blood: methaemoglobinaemia", "Immune: allergic reactions (rare)", "Neuraxial: high or total spinal block after accidental intrathecal injection", "Joint: chondrolysis with intra-articular infusions (unapproved use)"],
        },
        "interactions": ["Other local anaesthetics: toxicity is additive; count every source", "Beta blockers and cimetidine: reduce lidocaine clearance", "Class I antiarrhythmics: additive cardiac effects", "Drugs that cause methaemoglobinaemia (nitrates, dapsone, sulfonamides): higher risk"],
        "contra": ["Hypersensitivity to amide local anaesthetics or other product components"],
        "cautions": ["Heart block, severe bradycardia or shock", "Liver disease", "Adrenaline-containing solutions in end-artery sites (digits, penis) per local practice", "G6PD deficiency or methaemoglobinaemia risk"],
        "boxed": [],
        "admin": ["Calculate the maximum dose in mg before starting", "Aspirate before injecting and give in small increments", "Multi-dose vials (methylparaben) are not for epidural or caudal use; no formulation is for intrathecal use", "Solutions with adrenaline contain sodium metabisulfite", "Keep 20% lipid emulsion available: 1.5 mL/kg IV over 2 to 3 minutes, then 15 mL/kg/hour, for systemic toxicity"],
        "monitor": ["Talk to the patient and watch for early CNS symptoms", "ECG, blood pressure and oxygen saturation with larger doses", "Block level and haemodynamics after neuraxial use"],
        "refs": ["ga_xylocaine", "ga_aoa_last", "ga_asra_last", "ga_robinson2001", "va_aha_als2025", "d03_aha_pals2025"],
        "check": ["IV 1.5 mg/kg before laryngoscopy is common practice, not a labelled dose", "Adult ALS lidocaine dose of 1 to 1.5 mg/kg was not re-read in the 2025 AHA text"],
    },

    "bupivacaine": {
        "summary": "Long-acting amide local anaesthetic for scalp blocks, infiltration, nerve blocks, epidurals and spinal anaesthesia. It is more cardiotoxic than lidocaine, and cardiac arrest from toxicity is hard to resuscitate.",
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
        "paeds_note": "The US label does not recommend bupivacaine under 12 years; continuous infusions in children have caused seizures. Paediatric caudal and regional doses are specialist anaesthetic practice.",
        "renal": ["Excreted by the kidney: toxicity risk may be higher; reduce repeat doses"],
        "hepatic": ["Moderate to severe impairment: consider lower doses and closer monitoring, especially with repeat doses"],
        "pregnancy": ["Obstetric epidural: use only 0.25% or 0.5%, in 3 to 5 mL increments, not more than 50 to 100 mg per dosing interval", "0.75% is not for obstetric anaesthesia; paracervical block is contraindicated"],
        "lactation": ["Passes into milk in small amounts; use when clearly indicated; harm to the infant is unlikely"],
        "moa": "Blocks voltage-gated sodium channels to stop nerve conduction, with a long sensory block. It binds cardiac sodium channels tightly and dissociates slowly, which explains its cardiotoxicity.",
        "adverse": {
            "common": ["Cardiovascular: hypotension and bradycardia after neuraxial block", "Gastrointestinal: nausea and vomiting", "Neuraxial: urinary retention, pruritus with added opioids"],
            "serious": ["Cardiac: ventricular arrhythmia, profound hypotension and cardiac arrest resistant to resuscitation", "Nervous system: tinnitus, perioral numbness, agitation, seizures", "Neuraxial: high or total spinal block, nerve injury", "Blood: methaemoglobinaemia", "Joint: chondrolysis with intra-articular infusions"],
        },
        "interactions": ["Other local anaesthetics: additive toxicity", "Class III antiarrhythmics (amiodarone): additive cardiac effects", "Beta blockers: reduced clearance"],
        "contra": ["Obstetric paracervical block", "IV regional anaesthesia (Bier block)", "Hypersensitivity to amide local anaesthetics", "0.75% for obstetric anaesthesia"],
        "cautions": ["Heart block, cardiovascular disease", "Liver disease", "Hypovolaemia before neuraxial block"],
        "boxed": ["Cardiac arrest with difficult resuscitation or death after epidural use in obstetrics, mostly with 0.75%; 0.75% is not recommended for obstetric anaesthesia"],
        "admin": ["Aspirate, use an epidural test dose and inject slowly in increments", "Use preservative-free solutions for neuraxial use", "Plain and hyperbaric (heavy) spinal solutions are different products: check the label", "Label epidural lines and pumps; have lipid emulsion available (see lidocaine)"],
        "monitor": ["ECG, blood pressure and oxygen saturation", "Early CNS symptoms of toxicity", "Block height and motor function after neuraxial use"],
        "refs": ["ga_marcaine", "ga_bupi_uk", "ga_aoa_last", "ga_asra_last", "ismp_high", "ismp_lasa"],
        "check": ["The spinal dose of 7.5 to 15 mg hyperbaric 0.5% rests on general practice; the hyperbaric product label was not read"],
    },

    "ropivacaine": {
        "summary": "Long-acting amide local anaesthetic (pure S-enantiomer) for scalp blocks, nerve blocks, epidurals and long postoperative infusions. It is somewhat less cardiotoxic than bupivacaine, but toxicity still occurs.",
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
        "renal": ["Drug and metabolites are renally excreted: start at the low end and watch for toxicity"],
        "hepatic": ["Metabolised in the liver: use cautiously, especially with repeat doses or infusions in severe liver disease"],
        "pregnancy": ["Widely used for labour epidurals; local anaesthetics cross the placenta", "Watch for maternal hypotension; use left lateral tilt and fetal heart monitoring"],
        "lactation": ["Low levels found in milk with no infant reactions; compatible with breastfeeding"],
        "moa": "Blocks voltage-gated sodium channels in nerve membranes. As the pure S-enantiomer it has less cardiac sodium-channel affinity than bupivacaine, with a slightly greater separation between sensory and motor block.",
        "adverse": {
            "common": ["Cardiovascular: hypotension, bradycardia", "Gastrointestinal: nausea, vomiting", "Nervous system: paraesthesia, headache", "Other: fever, urinary retention, back pain"],
            "serious": ["Local anaesthetic systemic toxicity: seizures, arrhythmia and cardiac arrest after accidental intravascular injection", "Blood: methaemoglobinaemia", "Neuraxial: high block, nerve injury", "Joint: chondrolysis with intra-articular infusions"],
        },
        "interactions": ["Fluvoxamine and other strong CYP1A2 inhibitors: clearance falls by up to 70%; avoid long infusions", "Other local anaesthetics: additive toxicity", "Class III antiarrhythmics (amiodarone): additive cardiac effects"],
        "contra": ["Hypersensitivity to ropivacaine or other amide local anaesthetics", "IV regional anaesthesia (Bier block)"],
        "cautions": ["Impaired cardiovascular function or heart block", "Severe liver disease", "Infusions longer than about 70 hours in debilitated patients"],
        "boxed": [],
        "admin": ["Aspirate and inject in increments; use a test dose for epidurals", "Single-use, preservative-free: discard unused solution", "Label epidural lines and pumps clearly", "Have lipid emulsion available (see lidocaine)"],
        "monitor": ["Blood pressure and heart rate", "Early signs of toxicity during and after large blocks", "Block level and motor function during epidural infusions"],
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
        "renal": ["Usual dose; the kidney has a limited role", "Duration is more variable in renal failure (22 to 90 minutes)"],
        "hepatic": ["Mainly cleared by the liver: duration can be about 1.5 times normal", "Ascites may need a larger initial dose for rapid sequence intubation"],
        "pregnancy": ["Use it only if it is clearly needed", "The label does not recommend it for rapid sequence induction at caesarean section"],
        "lactation": ["No human data; a quaternary drug, so oral absorption by the infant should be negligible"],
        "moa": "Competes with acetylcholine at nicotinic receptors on the motor end plate, causing flaccid paralysis with no sedation or analgesia. Sugammadex encapsulates it; neostigmine reverses it once recovery has begun.",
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
        "check": ["Negligible infant exposure through breast milk is inferred from its quaternary structure; no lactation data in the label"],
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
        "renal": ["No dose change, but avoid when potassium is already raised"],
        "hepatic": ["Severe liver disease lowers plasma cholinesterase, so the block may last longer"],
        "pregnancy": ["Commonly used for caesarean section", "Plasma cholinesterase falls by about 24% in pregnancy and after delivery, which can prolong apnoea"],
        "lactation": ["No data; it is hydrolysed in seconds, so infant exposure is unlikely"],
        "moa": "Acts like acetylcholine at the motor end plate, causing persistent depolarisation: fasciculations, then flaccid paralysis. Plasma cholinesterase breaks it down within minutes; anticholinesterases do not reverse it.",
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
        "boxed": ["Hyperkalaemic rhabdomyolysis, ventricular arrhythmia, cardiac arrest and death in apparently healthy children, often with undiagnosed muscular dystrophy; reserve use in children for emergency airway control"],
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
        "summary": "Intermediate-acting aminosteroid neuromuscular blocker with almost no histamine release or cardiovascular effect. It is supplied as a powder, and its active metabolite can accumulate during long ICU infusions.",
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
        "renal": ["Well tolerated in patients prepared by dialysis", "Anephric patients in emergencies: consider a lower first dose", "The active metabolite accumulates with long ICU infusions in kidney failure"],
        "hepatic": ["Cirrhosis or cholestasis prolongs recovery, which may double; no specific dose guidance"],
        "pregnancy": ["Use it only if it is clearly needed", "At caesarean after suxamethonium, 0.04 to 0.08 mg/kg was used with good Apgar scores", "Magnesium for eclampsia enhances the block"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Competitive nicotinic antagonist at the motor end plate, with intermediate duration and minimal histamine release. Its 3-desacetyl metabolite is about half as potent and is renally excreted.",
        "adverse": {
            "common": ["Usually haemodynamically neutral", "Residual weakness after surgery if not fully reversed"],
            "serious": ["Long ICU use: prolonged paralysis, muscle weakness and atrophy", "Immune: anaphylaxis", "Residual paralysis and respiratory compromise", "Awareness if sedation is inadequate"],
        },
        "interactions": ["Aminoglycosides, tetracyclines, polymyxins and colistin: prolonged block", "Magnesium salts: enhanced block", "Volatile anaesthetics: enhanced block", "Chronic phenytoin or carbamazepine: likely shorter block; monitor with a nerve stimulator", "Do not mix with alkaline solutions such as thiopental"],
        "contra": ["Hypersensitivity to vecuronium or bromide", "No means to ventilate and secure the airway"],
        "cautions": ["Myasthenia gravis and Lambert-Eaton syndrome: profound effect from small doses", "Liver disease", "Severe obesity: airway and ventilation difficulty", "Stop before clinical brain death testing (Society of Critical Care Medicine)"],
        "boxed": [],
        "admin": ["Reconstitute the powder to 1 mg/mL with sterile water; use within 24 hours (refrigerated)", "Vials reconstituted with bacteriostatic water contain benzyl alcohol and are not for newborns", "Do not give in the same line as alkaline drugs", "Store segregated with a paralysing agent warning label"],
        "monitor": ["Train-of-four", "Depth of sedation", "Kidney and liver function with long infusions"],
        "refs": ["nmb_vec", "nmb_roc", "nmb_cis", "nmb_sccm", "nmb_ismp_tmsbp", "ismp_high"],
    },

    "atracurium": {
        "summary": "Intermediate-acting benzylisoquinolinium neuromuscular blocker cleared by Hofmann elimination and ester hydrolysis, so its action does not depend on kidney or liver function. It releases histamine at larger or faster doses.",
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
        "renal": ["No dose change; duration does not depend on kidney function", "Laudanosine accumulates more with long infusions in kidney failure"],
        "hepatic": ["No dose change; elimination does not rely on the liver", "Laudanosine levels are higher in liver failure with long infusions"],
        "pregnancy": ["Use it only if the benefit justifies the risk", "At caesarean 0.3 mg/kg caused no harm to neonates; small amounts cross the placenta", "Magnesium sulfate may make reversal harder"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Competitive nicotinic antagonist at the motor end plate. It breaks down spontaneously at body pH and temperature (Hofmann elimination) and by ester hydrolysis, producing laudanosine.",
        "adverse": {
            "common": ["Histamine release: flushing, mild hypotension and tachycardia", "Skin: erythema or wheals along the vein"],
            "serious": ["Respiratory: bronchospasm", "Immune: anaphylaxis", "Residual paralysis", "Long ICU use: residual weakness (class effect)"],
        },
        "interactions": ["Aminoglycosides, polymyxins, lithium, magnesium, procainamide and quinidine: enhanced block", "Volatile anaesthetics: enhanced block", "Chronic phenytoin or carbamazepine: may raise dose needs; monitor with a nerve stimulator"],
        "contra": ["Hypersensitivity to atracurium", "Benzyl alcohol hypersensitivity (multiple-dose vials)"],
        "cautions": ["Asthma or history of histamine-related reactions: give slowly", "Myasthenia gravis: profound effect; use small doses", "Burns: resistance", "Hypothermia or acidosis slows Hofmann elimination"],
        "boxed": [],
        "admin": ["IV only; never IM; give after loss of consciousness", "Dilute infusions in 0.9% sodium chloride or 5% glucose, not Hartmann's; use within 24 hours", "Do not mix with alkaline drugs such as thiopental", "Store at 2 to 8 C; once at room temperature, use within 14 days", "Multiple-dose vials contain benzyl alcohol: avoid in neonates"],
        "monitor": ["Train-of-four", "Blood pressure and heart rate after the bolus", "Depth of sedation"],
        "refs": ["nmb_atr", "nmb_cis", "nmb_sccm", "ismp_high"],
    },

    "cisatracurium": {
        "summary": "Benzylisoquinolinium neuromuscular blocker, a purified isomer of atracurium, with organ-independent elimination and little histamine release. It is the usual choice for sustained paralysis in the ICU, including raised ICP and severe ARDS.",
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
        "renal": ["Usual dose; in end-stage kidney disease onset is about 1 minute slower, so allow an extra minute before intubation", "Laudanosine may accumulate with long infusions"],
        "hepatic": ["No dose change; recovery is not altered", "Laudanosine may accumulate with long infusions"],
        "pregnancy": ["No clinical trial data; no fetal harm in animals", "Prefer benzyl alcohol-free vials", "Magnesium enhances the block"],
        "lactation": ["No data; prefer benzyl alcohol-free vials"],
        "moa": "Competitive nicotinic antagonist at the motor end plate. It degrades by Hofmann elimination at body pH and temperature, forming laudanosine, so clearance is largely independent of kidney and liver function.",
        "adverse": {
            "common": ["Cardiovascular: bradycardia and hypotension (uncommon)", "Skin: flushing or rash (uncommon)"],
            "serious": ["Long ICU use: prolonged block, weakness and myopathy", "Immune: anaphylaxis", "Respiratory: bronchospasm (rare)", "Awareness if sedation is inadequate"],
        },
        "interactions": ["Chronic phenytoin or carbamazepine: shorter block and higher infusion needs", "Volatile anaesthetics, aminoglycosides, magnesium, lithium, local anaesthetics, procainamide and quinidine: prolonged block", "Suxamethonium given first: faster onset, same duration"],
        "contra": ["Hypersensitivity to cisatracurium", "Multiple-dose vials with benzyl alcohol: neonates and low-birth-weight infants"],
        "cautions": ["Hemiparesis or paraparesis: resistance in affected limbs; monitor a non-paretic limb (stroke, spinal cord injury)", "Burns: resistance", "Paralysis hides seizures and the neurological examination", "Stop before clinical brain death testing (Society of Critical Care Medicine)"],
        "boxed": [],
        "admin": ["IV only", "Do not dilute in plain Hartmann's; not compatible at the Y-site with propofol or ketorolac or with alkaline drugs", "Store at 2 to 8 C; once at room temperature, use within 21 days", "Multiple-dose vials contain benzyl alcohol", "Store segregated with a paralysing agent warning label"],
        "monitor": ["Train-of-four with clinical assessment (Society of Critical Care Medicine)", "Deep sedation and analgesia before and during paralysis", "Eye care: lubrication and lid closure", "Pressure areas and DVT prophylaxis"],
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
        "renal": ["Mild or moderate impairment (CrCl 30 to 80 mL/min): no change", "CrCl under 30 mL/min, including dialysis: not recommended", "High-flux haemodialysis removes about 70%"],
        "hepatic": ["Not metabolised by the liver; use caution with coagulopathy or severe oedema"],
        "pregnancy": ["No human trial data; animal studies show no malformations at clinical doses"],
        "lactation": ["No human data; poor oral absorption is expected; weigh benefit"],
        "moa": "Its cyclodextrin ring encapsulates rocuronium or vecuronium in plasma in a tight 1:1 complex. Free drug moves away from the end plate into plasma, and the complex is excreted by the kidney.",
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
        "summary": "Anticholinesterase used to reverse non-depolarising block once recovery has started, always with glycopyrronium or atropine. It is also used parenterally in myasthenia gravis when oral pyridostigmine cannot be given.",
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
        "renal": ["No dose change, but half-life is longer in kidney failure", "Watch that the neuromuscular block does not outlast the reversal"],
        "hepatic": ["No dose change; block from liver-cleared relaxants may outlast reversal"],
        "pregnancy": ["No drug-related risk identified; data come mostly from caesarean and labour"],
        "lactation": ["Not enough data; weigh benefit"],
        "moa": "Inhibits acetylcholinesterase, so more acetylcholine reaches the end plate to compete with the relaxant. Muscarinic effects (bradycardia, secretions, gut activity) need an anticholinergic.",
        "adverse": {
            "common": ["Cardiovascular: bradycardia", "Gastrointestinal: nausea, vomiting, abdominal cramps, increased bowel activity", "Secretions: salivation, sweating"],
            "serious": ["Cardiac: heart block and asystole, especially without an anticholinergic", "Respiratory: bronchospasm and excess secretions", "Neuromuscular: weakness when given with little block left; cholinergic crisis in overdose", "Immune: hypersensitivity"],
        },
        "interactions": ["Suxamethonium: does not reverse it and prolongs phase I block", "Glycopyrronium or atropine: give before or with neostigmine", "Aminoglycosides and other drugs with neuromuscular blocking effect: weaker reversal"],
        "contra": ["Hypersensitivity to neostigmine", "Peritonitis or mechanical obstruction of the bowel or urinary tract"],
        "cautions": ["Asthma, bradycardia, recent coronary event, arrhythmia", "Epilepsy and parkinsonism", "Deep block with no twitches: will not reverse; use sugammadex for rocuronium or vecuronium", "In myasthenia, distinguish cholinergic from myasthenic crisis"],
        "boxed": [],
        "admin": ["IV slowly over at least 1 minute", "Give glycopyrronium 0.2 mg per 1 mg neostigmine, at the same time or just before; give the anticholinergic first if bradycardic", "Check the ampoule strength: concentrations differ between products"],
        "monitor": ["Heart rate and ECG", "Train-of-four ratio of 0.9 or more before extubation", "Breathing in recovery"],
        "refs": ["nmb_neo_us", "nmb_neo_uk", "nmb_glyco"],
        "check": ["The 0.9 train-of-four ratio target is consensus practice, not stated on this label"],
    },

    "glycopyrrolate": {
        "summary": "Quaternary antimuscarinic given with neostigmine to block its muscarinic effects, and used to treat intraoperative bradycardia and dry secretions. It does not cross the blood-brain barrier, so central effects are few.",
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
        "renal": ["Elimination falls in kidney failure (half-life about 47 minutes versus 19); a lower dose may be needed"],
        "hepatic": ["No specific advice in the label"],
        "pregnancy": ["Caesarean data show no harm to mother or baby; little crosses the placenta"],
        "lactation": ["No data; it may reduce milk supply"],
        "moa": "Competitively blocks muscarinic receptors, raising heart rate and drying secretions. Being a quaternary amine, it hardly crosses the blood-brain barrier or placenta.",
        "adverse": {
            "common": ["Cardiovascular: tachycardia", "Anticholinergic: dry mouth, urinary retention, constipation", "Eye: blurred vision", "Skin: reduced sweating"],
            "serious": ["Eye: acute angle-closure glaucoma", "Heat illness from reduced sweating", "Cardiac: arrhythmia", "Immune: hypersensitivity"],
        },
        "interactions": ["Other anticholinergics (phenothiazines, antiparkinson drugs, tricyclic antidepressants): additive effects", "Solid oral potassium chloride: slower gut transit may worsen gut injury"],
        "contra": ["Hypersensitivity to glycopyrronium", "For repeated use: glaucoma, obstructive uropathy, bowel obstruction or paralytic ileus, myasthenia gravis, severe ulcerative colitis or toxic megacolon, unstable cardiovascular state in acute bleeding"],
        "cautions": ["Fever or hot environments", "Tachyarrhythmia, heart failure, thyrotoxicosis", "Older men with prostate enlargement"],
        "boxed": [],
        "admin": ["Give IM or IV undiluted, or through a running saline line", "Compatible in the same syringe with neostigmine", "Not compatible with Hartmann's or with alkaline drugs (thiopental, sodium bicarbonate, diazepam, dexamethasone)", "Vials with benzyl alcohol are not for newborns"],
        "monitor": ["Heart rate", "Urine output and bladder", "Bowel function with oral use"],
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
        "pregnancy": ["Limited data show no rise in birth defects or adverse outcomes", "Do not withhold it in life-threatening hypotension because of fetal concerns"],
        "lactation": ["No data; short half-life and poor oral absorption mean infant exposure is not expected"],
        "moa": "Stimulates alpha-1 receptors, causing strong arterial and venous constriction that raises MAP, with moderate beta-1 stimulation that supports contractility. Reflex vagal slowing usually offsets any rise in heart rate.",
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
        "summary": "Catecholamine with alpha and beta effects: the first drug in anaphylaxis (IM) and in cardiac arrest (IV), and an infusion for refractory septic shock or low output. Strength is now labelled in mg/mL, not as a ratio.",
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
        "paeds_note": "Septic shock infusion dosing in children is not established in the label; follow PICU protocols.",
        "renal": ["IV infusion can briefly constrict renal vessels and reduce urine output; no dose change"],
        "hepatic": ["No label guidance; cleared mainly by the liver and other tissues"],
        "pregnancy": ["Use as usual for anaphylaxis and septic shock; do not withhold", "Avoid in the second stage of labour and in obstetrics when blood pressure is above 130/80 mmHg"],
        "lactation": ["Very low infant exposure expected (poor oral absorption, short half-life); use normally"],
        "moa": "Stimulates beta-1 (more contractility and rate), beta-2 (bronchodilation, mast cell stabilisation) and alpha-1 receptors (vasoconstriction). Low doses favour beta effects; higher doses add strong alpha constriction.",
        "adverse": {
            "common": ["Cardiovascular: tachycardia, palpitations", "Nervous system: anxiety, tremor, headache", "Metabolic: hyperglycaemia, hypokalaemia, raised lactate"],
            "serious": ["Cardiac: arrhythmia, myocardial ischaemia, stress cardiomyopathy", "Cardiovascular: severe hypertension and cerebral haemorrhage after IV use or overdose", "Respiratory: pulmonary oedema", "Local: necrosis after extravasation or injection into digits, hands or feet", "Infection: serious injection-site infections reported"],
        },
        "interactions": ["Beta blockers: unopposed alpha effect with hypertension and bradycardia, and weaker anaphylaxis response", "Tricyclic antidepressants, MAO inhibitors, COMT inhibitors and other sympathomimetics: stronger pressor effect", "Halogenated anaesthetics, digoxin and quinidine: arrhythmia risk", "Alpha blockers, nitrates and other antihypertensives: weaker pressor effect", "Corticosteroids, diuretics and theophylline: additive hypokalaemia"],
        "contra": ["None in life-threatening emergencies (US label)"],
        "cautions": ["Coronary or other heart disease", "Hyperthyroidism, diabetes, Parkinson disease", "Sulfite content should not stop its use in anaphylaxis"],
        "boxed": [],
        "admin": ["Anaphylaxis: IM into the thigh, not the buttock, digits, hands or feet", "Infusion: dilute in glucose-containing fluid (US: 1 mg in 1000 mL gives 1 microgram/mL); use a large vein and a pump", "Old ratios: 1:1000 is 1 mg/mL, 1:10,000 is 0.1 mg/mL; check the strength before every dose", "Indian ampoules are usually 1 mg/mL: never give undiluted IV outside cardiac arrest"],
        "monitor": ["Continuous ECG and blood pressure (arterial line for infusions)", "Glucose, potassium and lactate", "Infusion site", "Response and recurrence of anaphylaxis"],
        "refs": ["va_epi_us", "va_rcuk_ana", "va_aha_als2025", "d03_aha_pals2025", "va_ssc2021", "va_apsf2016", "ismp_high", "ismp_lasa"],
        "check": ["Stress cardiomyopathy and cerebral haemorrhage after IV overdose rest on general teaching, not the current label warnings"],
    },

    "phenylephrine": {
        "summary": "Pure alpha-1 agonist given as small IV boluses or an infusion for hypotension under anaesthesia, including spinal hypotension at caesarean section. It raises blood pressure but slows the heart reflexly and can lower cardiac output.",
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
        "renal": ["End-stage kidney disease on haemodialysis: more responsive, consider lower doses", "May increase the need for renal replacement therapy in septic shock"],
        "hepatic": ["Cirrhosis: less responsive, larger doses may be needed"],
        "pregnancy": ["Well established for hypotension with neuraxial anaesthesia at caesarean", "Otherwise use only if clearly needed"],
        "lactation": ["No data; short action and single-dose use make infant exposure unlikely"],
        "moa": "Directly stimulates alpha-1 receptors, constricting arterioles and veins and raising systemic vascular resistance. It has almost no beta activity, so the rise in pressure triggers a reflex fall in heart rate.",
        "adverse": {
            "common": ["Cardiovascular: reflex bradycardia, hypertension", "Gastrointestinal: nausea, vomiting", "Nervous system: headache, nervousness"],
            "serious": ["Cardiac: atrioventricular block; reduced cardiac output, angina or worse heart failure", "Respiratory: raised pulmonary arterial pressure", "Ischaemia: peripheral and visceral ischaemia", "Local: extravasation necrosis", "Immune: allergic reactions (sulfite in the 10 mg/mL product)"],
        },
        "interactions": ["MAO inhibitors, tricyclic antidepressants, beta blockers, alpha-2 agonists, ergot alkaloids, steroids and atropine: stronger pressor effect", "Oxytocic drugs: stronger pressor effect, with reports of haemorrhagic stroke", "Alpha blockers, phenothiazines and amiodarone: weaker effect"],
        "contra": ["Hypersensitivity to the product or its components"],
        "cautions": ["Severe bradycardia or heart block: in neurogenic shock with bradycardia after cervical injury, an agent with beta activity is usually preferred", "Heart failure, angina, pulmonary hypertension", "Autonomic dysfunction (including spinal cord injury): exaggerated response"],
        "boxed": [],
        "admin": ["The 10 mg/mL vial must be diluted: 10 mg in 100 mL gives 100 micrograms/mL for boluses", "An undiluted bolus from the 10 mg/mL vial is a 100-fold overdose", "Ready-to-use 100 micrograms/mL products are not diluted", "Check whether the chart uses micrograms/minute or micrograms/kg/minute"],
        "monitor": ["Blood pressure every few minutes during boluses and infusion", "Heart rate and rhythm", "Infusion site", "Kidney function in septic shock"],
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
        "pregnancy": ["Higher doses may be needed in the second and third trimesters (placental vasopressinase)", "Can cause tonic uterine contractions"],
        "lactation": ["No data; a peptide destroyed in the infant's gut, so exposure is unlikely"],
        "moa": "Stimulates V1 receptors on vascular smooth muscle, causing vasoconstriction independent of adrenergic receptors. V2 stimulation in the kidney retains water.",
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
        "summary": "Catecholamine whose effect changes with dose: dopaminergic at low rates, beta-1 at moderate rates and alpha at high rates. It is now a second-line agent, used when noradrenaline is unavailable or for bradycardia with poor perfusion.",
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
        "renal": ["Low-dose dopamine does not protect the kidney; Surviving Sepsis Campaign 2021 recommends against it for that purpose", "In hypovolaemia it can reduce renal perfusion despite normal pressure"],
        "hepatic": ["The label gives no dose change"],
        "pregnancy": ["No human data; do not withhold in life-threatening hypotension", "With some oxytocics it can cause severe maternal hypertension"],
        "lactation": ["There are no data"],
        "moa": "Below about 5 micrograms/kg/minute it stimulates dopamine receptors in renal and mesenteric vessels; at 5 to 10 it stimulates beta-1 receptors; above 10 alpha-1 vasoconstriction predominates. It also releases noradrenaline from nerve endings.",
        "adverse": {
            "common": ["Cardiovascular: palpitations, tachycardia, ectopic beats", "Gastrointestinal: nausea, vomiting", "Nervous system: headache, anxiety"],
            "serious": ["Cardiac: tachyarrhythmia and angina; more arrhythmia than noradrenaline in shock and spinal cord injury", "Ischaemia: severe peripheral and visceral vasoconstriction", "Local: necrosis after extravasation", "Immune: allergic reactions in sulfite-sensitive patients"],
        },
        "interactions": ["MAO inhibitors: greatly increased effect; reduce the dose", "Tricyclic antidepressants: stronger cardiovascular effect", "Halogenated anaesthetics: arrhythmia", "Phenytoin: hypotension and bradycardia reported with IV phenytoin during dopamine infusion"],
        "contra": ["Phaeochromocytoma"],
        "cautions": ["Correct hypovolaemia, acidosis and hypoxia first", "Peripheral vascular disease", "Wean gradually; abrupt stop can cause hypotension"],
        "boxed": [],
        "admin": ["Dilute the 40 mg/mL vial (for example 200 mg in 250 mL gives 800 micrograms/mL); use within 24 hours", "Large vein and infusion pump, preferably in a monitored setting", "Do not run with sodium bicarbonate or other alkaline solutions, blood or iron salts", "Extravasation: infiltrate phentolamine 5 to 10 mg in 10 to 15 mL 0.9% sodium chloride"],
        "monitor": ["Continuous ECG and blood pressure", "Skin of the extremities", "Infusion site for free flow and extravasation", "Urine output"],
        "refs": ["va_dopamine", "va_ssc2021", "va_aha_als2025", "va_taman2025", "va_kwon2024", "ismp_high", "ismp_lasa"],
        "check": ["The phenytoin interaction rests on general teaching, not the current dopamine label"],
    },

    "dobutamine": {
        "summary": "Synthetic beta-1 agonist inotrope that raises cardiac output with little effect on blood pressure. It is used for low output from heart failure or septic cardiomyopathy, usually alongside a vasopressor.",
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
        "pregnancy": ["No adequate human studies; use only if clearly needed"],
        "lactation": ["Unknown whether it enters milk; the label advises stopping breastfeeding during treatment"],
        "moa": "Mainly stimulates beta-1 receptors, increasing contractility with a modest rise in heart rate. Mild beta-2 and alpha-1 effects roughly balance, so blood pressure changes little.",
        "adverse": {
            "common": ["Cardiovascular: rise in heart rate (5 to 15 beats/minute) and systolic pressure (10 to 20 mmHg)", "Cardiac: ventricular ectopic beats", "Metabolic: mild fall in potassium", "Local: phlebitis"],
            "serious": ["Cardiac: ventricular tachycardia; fast ventricular response in atrial fibrillation; myocardial ischaemia", "Cardiovascular: sudden hypotension", "Immune: hypersensitivity, including sulfite reactions", "Skin: necrosis after infiltration (rare)"],
        },
        "interactions": ["Recent beta blockers: weaker effect", "Nitroprusside: higher output and lower wedge pressure together"],
        "contra": ["Hypertrophic obstructive cardiomyopathy (idiopathic hypertrophic subaortic stenosis)", "Hypersensitivity to dobutamine"],
        "cautions": ["Hypovolaemia: correct first", "Atrial fibrillation: control the rate first", "Severe aortic stenosis or other fixed obstruction", "Recent myocardial infarction"],
        "boxed": [],
        "admin": ["Dilute the 12.5 mg/mL vial to at least 50 mL in 5% glucose or 0.9% sodium chloride; use within 24 hours", "Do not add to sodium bicarbonate or other alkaline solutions", "Can run peripherally, through a pump"],
        "monitor": ["Continuous ECG and blood pressure", "Cardiac output, echocardiography or filling pressures where available", "Potassium", "Lactate and urine output"],
        "refs": ["va_dobutamine", "va_ssc2021", "aha_sah", "ismp_high", "ismp_lasa"],
        "check": ["Use after SAH for stress cardiomyopathy is not addressed by the label; confirm against the American Heart Association 2023 SAH guideline text", "Paediatric use of the adult micrograms/kg/minute range is general practice"],
    },
}
