# -*- coding: utf-8 -*-
"""Batch d02: full drug pages for cenobamate, benzodiazepines, IV and inhaled anaesthetics, opioids and naloxone.
Written in our own words from the cited labels and guidelines."""

SOURCES = {
    "d02_xcopri": "Xcopri (cenobamate tablets) prescribing information, SK Life Science, revised Apr 2024 (Drugs@FDA label, NDA 212839 supplements 009 and 010).",
    "d02_ativan": "Ativan (lorazepam) injection prescribing information, Hikma Pharmaceuticals USA, revised Sep 2026 (DailyMed setid 5fc0e987-61c9-40c4-b0d5-fcea07c8733e).",
    "d02_midazolam_us": "Midazolam injection USP prescribing information, Civica, revised Jun 2026 (DailyMed setid f0c8b6cd-9efc-4344-9212-fbdd3b8e2f9b).",
    "d02_buccolam": "Buccolam (midazolam) 2.5 mg, 5 mg, 7.5 mg and 10 mg oromucosal solution SmPC, Neuraxpharm UK, electronic Medicines Compendium, text revised 7 Oct 2024.",
    "d02_diazepam_us": "Diazepam injection USP prescribing information, revised Feb 2024 (repackaged label, DailyMed setid c57af2a2-aa9a-4dac-a200-e0d845005d05).",
    "d02_diprivan": "Diprivan (propofol) injectable emulsion prescribing information, Fresenius Kabi USA, revised Aug 2022 (Drugs@FDA label, NDA 019627 supplement 069).",
    "d02_nembutal": "Nembutal Sodium (pentobarbital sodium injection) prescribing information, Akorn, revised Feb 2024 (DailyMed setid 5c380ab0-4386-48b6-80ab-ca594b23bc74).",
    "d02_morphine_uk": "Morphine Sulfate 10 mg in 1 ml Solution for Injection SmPC, Martindale Pharma, electronic Medicines Compendium, revised 2 Oct 2023.",
    "d02_green2011": "Green SM, Roback MG, Kennedy RM, Krauss B. Clinical practice guideline for emergency department ketamine dissociative sedation: 2011 update. Ann Emerg Med. 2011;57(5):449-461.",
}

OPIOID_BOX = "US class warning: addiction, abuse and misuse; life-threatening respiratory depression"
BENZO_OPIOID = "US class warning: with opioids, profound sedation, respiratory depression, coma and death"
BENZO_ABUSE = "US class warning: abuse, misuse and addiction; dependence and life-threatening withdrawal if stopped abruptly"

DETAIL = {
    # ------------------------------------------------------------------ cenobamate
    "cenobamate": {
        "summary": "Newer oral antiseizure medicine for drug-resistant focal seizures in adults, used as add-on therapy. Highly effective but needs a slow two-weekly titration because DRESS occurred with fast schedules.",
        "adult": [
            {"for": "Focal-onset seizures, add-on (adults)", "routes": [
                {"route": "Oral, once daily", "lines": ["12.5 mg daily for weeks 1 and 2", "25 mg for weeks 3 and 4, then 50 mg for weeks 5 and 6", "100 mg for weeks 7 and 8, 150 mg for weeks 9 and 10", "Target 200 mg once daily from week 11", "If needed, raise by 50 mg every 2 weeks to a maximum of 400 mg daily"]},
                {"route": "Crushed tablet or nasogastric tube", "lines": ["Tablets can be crushed, mixed with about 25 mL water and swallowed or given down an NG tube (US label)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not licensed under 18 years; safety and efficacy in children are not established.",
        "renal": ["Mild to severe impairment: use with caution and consider a lower dose", "UK SmPC suggests a maximum of 300 mg daily in kidney impairment", "End-stage kidney disease on dialysis: not recommended"],
        "hepatic": ["Mild or moderate impairment (Child-Pugh A or B): maximum 200 mg daily; consider lower", "Severe impairment: not recommended"],
        "pregnancy": ["Animal data suggest possible fetal harm; no adequate human data", "Not recommended in women who could become pregnant unless using effective contraception", "Enrol exposed pregnancies in an antiseizure drug pregnancy registry"],
        "lactation": ["No human milk data; passes into milk in animals", "Weigh the benefit of breastfeeding against the need for treatment; watch the infant for sleepiness"],
        "moa": "Reduces the persistent (late) sodium current that sustains repetitive firing, and acts as a positive allosteric modulator of GABA-A receptors at a site distinct from benzodiazepines.",
        "adverse": {
            "common": ["Neurological: somnolence and fatigue (dose related), dizziness, headache, gait disturbance", "Visual: diplopia, blurred vision", "Gastrointestinal: nausea, constipation"],
            "serious": ["DRESS or multi-organ hypersensitivity, mainly with fast titration", "Dose-related QT shortening", "Suicidal thoughts or behaviour", "Raised liver enzymes"],
        },
        "interactions": ["Phenytoin: levels rise; lower phenytoin gradually by up to 50% during titration", "Phenobarbital and clobazam: levels rise; consider dose reduction", "Lamotrigine and carbamazepine: levels fall; increase dose if needed", "Hormonal contraceptives: may fail; add non-hormonal contraception", "CYP3A4 and CYP2B6 substrates fall; CYP2C19 substrates rise", "Alcohol and other CNS depressants: additive sedation", "Other QT-shortening drugs: use with caution"],
        "contra": ["Familial short QT syndrome", "Hypersensitivity to cenobamate or excipients"],
        "cautions": ["Never speed up the titration", "Advise against driving until the effect is known", "Stop at once if rash with fever, lymph node swelling or organ involvement appears"],
        "boxed": [],
        "admin": ["Take once daily at the same time, with or without food", "Taper over at least 2 weeks when stopping"],
        "monitor": ["Rash, fever and liver tests during titration", "ECG if other QT-shortening drugs are used", "Levels of phenytoin, phenobarbital and clobazam when starting", "Mood and suicidality"],
        "refs": ["r3n_ontozry", "d02_xcopri"],
        "check": ["UK 300 mg daily ceiling in kidney impairment: confirm in current Ontozry SmPC", "Availability in India: confirm whether cenobamate is approved by CDSCO"],
    },

    # ------------------------------------------------------------------ lorazepam
    "lorazepam": {
        "summary": "Lorazepam is a first-line IV drug for convulsive status epilepticus. Its effect on seizures lasts for hours, longer than that of diazepam, although both act within minutes. It is also used before procedures and in agitation, catatonia and alcohol withdrawal. The commonest error in status epilepticus is to give too little.",
        "adult": [
            {"for": "Convulsive status epilepticus", "routes": [
                {"route": "IV", "lines": ["0.1 mg/kg, maximum 4 mg per dose (American Epilepsy Society 2016)", "US label: 4 mg slowly at 2 mg/min", "Repeat once after 5 to 15 minutes if seizures continue", "Then load a second-line drug; do not give more than two benzodiazepine doses"]},
            ]},
            {"for": "Premedication and procedural sedation", "routes": [
                {"route": "IV", "lines": ["About 0.044 mg/kg, maximum 2 mg, 15 to 20 minutes before the procedure"]},
                {"route": "IM", "lines": ["0.05 mg/kg, maximum 4 mg, at least 2 hours before surgery"]},
            ]},
            {"for": "Acute agitation or catatonia", "routes": [
                {"route": "IV, IM or oral", "lines": ["1 to 2 mg, repeated according to response and sedation", "Catatonia: a positive response to a lorazepam challenge supports the diagnosis"]},
            ]},
        ],
        "paeds": [
            {"for": "Convulsive status epilepticus", "routes": [
                {"route": "IV", "lines": ["0.1 mg/kg, maximum 4 mg per dose; may repeat once (American Epilepsy Society 2016)", "Paradoxical excitation is more common under 8 years"]},
            ]},
        ],
        "paeds_note": "US label: efficacy in paediatric status epilepticus not established; guideline dosing is shown.",
        "renal": ["Single doses: no change", "Label does not recommend it in kidney failure", "Propylene glycol and polyethylene glycol in the vehicle can accumulate with repeated doses or infusions"],
        "hepatic": ["Glucuronidated, no CYP metabolism or active metabolite, so often preferred in liver disease", "Use lower doses in severe impairment; label advises against use in hepatic failure", "Can precipitate hepatic encephalopathy"],
        "pregnancy": ["Late-pregnancy use can cause neonatal sedation, floppiness and withdrawal", "Parenteral use in labour is not recommended; status epilepticus in pregnancy should still be treated"],
        "lactation": ["It passes into milk", "Single doses are compatible; watch the infant for sedation and poor feeding with repeated doses"],
        "moa": "Positive allosteric modulator of GABA-A receptors: increases how often the chloride channel opens, hyperpolarising neurons. Lower lipid solubility than diazepam keeps it in the brain longer.",
        "adverse": {
            "common": [
                "Sedation, dizziness, unsteadiness and loss of memory for events are common.",
                "Some patients become agitated instead, mostly children and older adults.",
                "The injection may be painful.",
            ],
            "serious": [
                "Respiratory depression, apnoea and hypotension can occur.",
                "High doses can cause propylene glycol toxicity, with lactic acidosis, high osmolality and kidney injury.",
                "Dependence develops with prolonged use, and withdrawal can cause seizures.",
            ],
        },
        "interactions": [
            "Opioids, propofol, alcohol and other sedatives add to respiratory depression.",
            "Valproate and probenecid slow its clearance, so halve the dose of lorazepam.",
            "With clozapine, marked sedation and respiratory collapse have been reported.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to benzodiazepines, propylene glycol, polyethylene glycol or benzyl alcohol.",
            "Do not give it in acute narrow-angle glaucoma.",
            "Do not give it in sleep apnoea or severe respiratory insufficiency unless the patient is ventilated.",
            "Never inject it into an artery, and do not give it to a premature infant.",
        ],
        "cautions": [
            "It can worsen weakness in myasthenia gravis.",
            "Use lower doses in older or frail patients.",
            "In status epilepticus, give the full dose. Small repeated doses fail.",
        ],
        "boxed": [BENZO_OPIOID, BENZO_ABUSE],
        "admin": [
            "Dilute the IV dose with an equal volume of sodium chloride 0.9% just before use.",
            "Inject it no faster than 2 mg/min into a vein that runs freely.",
            "Stop if the patient feels pain, and check that the needle is not in an artery or outside the vein.",
            "The IM route is slower, so use IV in status epilepticus.",
            "Store the vials in a refrigerator, away from light.",
        ],
        "monitor": [
            "Watch the airway, respiratory rate, oxygen saturation and blood pressure.",
            "The seizure should stop within 5 to 10 minutes. If it does not, move to the next drug.",
            "After high total doses, check the osmolar gap and lactate.",
        ],
        "refs": ["d02_ativan", "aes2016", "ncs_se"],
        "check": ["Catatonia challenge dosing rests on psychiatric teaching, not the label", "Indian cold-chain practice: confirm local storage requirements for lorazepam vials"],
    },

    # ------------------------------------------------------------------ midazolam
    "midazolam": {
        "summary": "Midazolam is a short-acting, water-soluble benzodiazepine. Given IM, buccally or into the nose, it stops seizures without the delay of finding a vein. By infusion it treats refractory status epilepticus and sedates patients in intensive care. After a long infusion it accumulates, so waking may take days and the neurological examination is lost for that time.",
        "adult": [
            {"for": "Status epilepticus, no IV access", "routes": [
                {"route": "IM", "lines": ["10 mg once if over 40 kg; 5 mg if 13 to 40 kg (RAMPART dosing)"]},
                {"route": "Buccal or intranasal", "lines": ["10 mg once"]},
            ]},
            {"for": "Refractory status epilepticus", "routes": [
                {"route": "IV infusion", "lines": ["Load 0.2 mg/kg, repeat 0.2 to 0.4 mg/kg boluses every 5 minutes as needed, to a maximum of 2 mg/kg", "Then 0.05 to 2 mg/kg/h, titrated to seizure control or burst suppression on EEG"]},
            ]},
            {"for": "Sedation of ventilated ICU patients", "routes": [
                {"route": "IV infusion", "lines": ["Load 0.01 to 0.05 mg/kg slowly, repeat every 10 to 15 minutes if needed", "Maintain 0.02 to 0.1 mg/kg/h (about 1 to 7 mg/h)", "Reduce the rate by 10 to 25% every few hours to find the lowest effective rate"]},
            ]},
            {"for": "Procedural sedation and premedication", "routes": [
                {"route": "IV", "lines": ["Under 60 years: 1 to 2.5 mg over 2 minutes, wait 2 minutes, then titrate; total above 5 mg rarely needed", "60 years or over, frail or with opioids: no more than 1.5 mg, then 1 mg steps; total above 3.5 mg rarely needed"]},
                {"route": "IM", "lines": ["0.07 to 0.08 mg/kg (about 5 mg) up to 1 hour before surgery; 2 to 3 mg in older patients"]},
            ]},
        ],
        "paeds": [
            {"for": "Status epilepticus, no IV access", "routes": [
                {"route": "Buccal (Buccolam)", "lines": ["3 months to under 1 year: 2.5 mg (under 6 months in hospital only)", "1 to under 5 years: 5 mg; 5 to under 10 years: 7.5 mg; 10 years and over: 10 mg", "Seek help if the seizure has not stopped 10 minutes after the dose"]},
                {"route": "IM", "lines": ["13 to 40 kg: 5 mg; over 40 kg: 10 mg, single dose"]},
                {"route": "Intranasal", "lines": ["0.2 mg/kg, maximum 10 mg (American Epilepsy Society 2016)"]},
            ]},
            {"for": "Refractory status epilepticus", "routes": [
                {"route": "IV infusion", "lines": ["Load 0.2 mg/kg, then 0.05 to 2 mg/kg/h titrated to EEG, as in adults"]},
            ]},
            {"for": "Procedural sedation", "routes": [
                {"route": "IV", "lines": ["6 months to 5 years: 0.05 to 0.1 mg/kg, total up to 0.6 mg/kg, usually no more than 6 mg", "6 to 12 years: 0.025 to 0.05 mg/kg, total up to 0.4 mg/kg, usually no more than 10 mg", "12 to 16 years: adult dosing, usually no more than 10 mg"]},
                {"route": "IM", "lines": ["0.1 to 0.15 mg/kg; total usually no more than 10 mg"]},
            ]},
            {"for": "Sedation of ventilated children", "routes": [
                {"route": "IV infusion", "lines": ["Load 0.05 to 0.2 mg/kg over at least 2 to 3 minutes", "Maintain about 0.06 to 0.12 mg/kg/h, titrated to sedation score", "Neonates: no bolus; start a low-rate infusion only"]},
            ]},
        ],
        "paeds_note": "Use ideal body weight in obese children.",
        "renal": [
            "The active metabolite accumulates in kidney failure.",
            "Use a lower infusion rate and review the sedation every day.",
        ],
        "hepatic": [
            "Clearance falls in cirrhosis, and the half-life is about 2.5 times longer.",
            "Use lower doses. The buccal product Buccolam is contraindicated in severe liver impairment.",
        ],
        "pregnancy": ["Crosses the placenta; not recommended for obstetric sedation", "Late-pregnancy exposure can cause neonatal sedation and withdrawal", "Treat status epilepticus in pregnancy without delay"],
        "lactation": ["Passes into milk in small amounts", "After a single dose, breastfeeding can usually resume once the mother is alert; caution with repeated doses"],
        "moa": "Positive allosteric modulator of GABA-A receptors. Water-soluble at the acidic pH of the vial and lipid-soluble at body pH, so it is well absorbed through muscle and mucosa and enters the brain quickly.",
        "adverse": {
            "common": [
                "Sedation and loss of memory for events are expected, and some patients become agitated instead.",
                "Blood pressure falls slightly.",
                "Breathing becomes slower and shallower.",
            ],
            "serious": [
                "Respiratory depression and apnoea can occur, above all with opioids and in older adults.",
                "Rapid injection in a newborn can cause severe hypotension.",
                "Sedation after a long infusion hides the neurological examination.",
                "Tolerance, delirium and withdrawal follow prolonged use.",
            ],
        },
        "interactions": [
            "Strong CYP3A4 inhibitors raise the level greatly and prolong sedation. They include azoles, clarithromycin, erythromycin, ritonavir, diltiazem and verapamil.",
            "Rifampicin, phenytoin and carbamazepine lower the level.",
            "Opioids, propofol, alcohol and other sedatives add to respiratory depression and hypotension.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to benzodiazepines, or with acute narrow-angle glaucoma.",
            "Never give it intrathecally or epidurally. Some vials contain benzyl alcohol.",
            "Do not use the buccal product in myasthenia gravis, severe respiratory insufficiency, sleep apnoea or severe liver impairment.",
        ],
        "cautions": [
            "Vials come as 1 mg/mL and 5 mg/mL. Confirm the strength before you draw it up.",
            "Use smaller and slower doses in older adults, chronic lung disease and heart failure.",
            "Keep flumazenil and airway equipment ready.",
        ],
        "boxed": ["US label: give only where breathing and circulation are continuously monitored and resuscitation is possible", BENZO_OPIOID, "Neonates: avoid rapid IV injection, which can cause severe hypotension and seizures"],
        "admin": [
            "Give IV boluses slowly, and wait 2 to 3 minutes for the full effect before you repeat one.",
            "Dilute an infusion in sodium chloride 0.9% or glucose 5%, for example to 1 mg/mL.",
            "Give a buccal dose into the space between the gum and the cheek. Carers give one dose only.",
            "After several days of infusion, wean it gradually.",
        ],
        "monitor": [
            "Watch the respiratory rate, oxygen saturation and, if available, end-tidal carbon dioxide.",
            "Measure blood pressure.",
            "Use a sedation score, and interrupt the sedation each day where this is safe.",
            "Use continuous EEG during an infusion for refractory status epilepticus.",
        ],
        "refs": ["d02_midazolam_us", "d02_buccolam", "rampart", "aes2016", "ncs_se"],
        "check": ["Paediatric ICU maintenance rate 0.06 to 0.12 mg/kg/h and neonatal rates: confirm in the full US label section", "Breastfeeding after a single dose rests on general teaching"],
    },

    # ------------------------------------------------------------------ diazepam
    "diazepam": {
        "summary": "Diazepam enters the brain within a minute or so and stops a seizure quickly. It then moves out into fat, so its effect on seizures is short although the drug stays in the body for days. Follow it with a longer-acting antiseizure medicine. It is also used for tetanus, muscle spasm and alcohol withdrawal.",
        "adult": [
            {"for": "Convulsive status epilepticus", "routes": [
                {"route": "IV", "lines": ["0.15 to 0.2 mg/kg, maximum 10 mg per dose; may repeat once (American Epilepsy Society 2016)", "US label: 5 to 10 mg every 10 to 15 minutes, maximum 30 mg", "Follow with a longer-acting antiseizure drug because the effect wears off quickly"]},
                {"route": "Rectal", "lines": ["0.2 mg/kg, maximum 20 mg, single dose"]},
            ]},
            {"for": "Tetanus or severe muscle spasm", "routes": [
                {"route": "IV or IM", "lines": ["5 to 10 mg, then 5 to 10 mg every 3 to 4 hours as needed", "Tetanus may need much larger doses or infusions under ICU care"]},
            ]},
            {"for": "Acute alcohol withdrawal", "routes": [
                {"route": "IV or IM", "lines": ["10 mg, then 5 to 10 mg in 3 to 4 hours if needed"]},
                {"route": "Oral", "lines": ["Symptom-triggered or fixed reducing regimens per local protocol"]},
            ]},
        ],
        "paeds": [
            {"for": "Convulsive status epilepticus", "routes": [
                {"route": "IV (3 months to 17 years)", "lines": ["0.2 mg/kg (maximum 8 mg) over 1 minute", "If needed, 0.1 mg/kg (maximum 4 mg) 5 minutes later (US label)"]},
                {"route": "Rectal", "lines": ["0.2 to 0.5 mg/kg, maximum 20 mg, single dose (American Epilepsy Society 2016)"]},
            ]},
            {"for": "Tetanus", "routes": [
                {"route": "IV or IM", "lines": ["Infants over 30 days: 1 to 2 mg slowly, every 3 to 4 hours as needed", "5 years and over: 5 to 10 mg every 3 to 4 hours as needed"]},
            ]},
        ],
        "paeds_note": "Safety in neonates 30 days or younger is not established.",
        "renal": ["Active metabolites are renally excreted: use caution and lower repeated doses", "Propylene glycol in the injection can accumulate in kidney impairment"],
        "hepatic": ["CYP2C19 and CYP3A4 metabolism: half-life rises sharply in cirrhosis", "Reduce dose; avoid in severe impairment (can precipitate encephalopathy)"],
        "pregnancy": ["Late-pregnancy use can cause neonatal hypotonia, hypothermia, sedation and withdrawal", "Treat status epilepticus in pregnancy without delay"],
        "lactation": ["Passes into milk and the long half-life lets it build up in the infant", "US label advises against breastfeeding during treatment; single doses are less of a concern"],
        "moa": "Positive allosteric modulator of GABA-A receptors. High lipid solubility gives rapid brain entry, then redistribution to fat ends the clinical effect within about 30 minutes despite a half-life of 20 to 100 hours.",
        "adverse": {
            "common": ["Neurological: drowsiness, ataxia, amnesia", "Local: pain and thrombophlebitis with IV injection", "Muscle weakness"],
            "serious": ["Respiratory depression and apnoea", "Hypotension", "Prolonged sedation in older adults and liver disease from accumulation of desmethyldiazepam", "Dependence and withdrawal seizures after long use"],
        },
        "interactions": ["Opioids and other sedatives: additive respiratory depression", "CYP2C19 or CYP3A4 inhibitors (omeprazole, fluconazole, fluvoxamine): higher levels", "Enzyme inducers (rifampicin, carbamazepine, phenytoin): lower levels", "Valproate displaces diazepam from protein and raises free levels", "Alcohol: additive CNS depression"],
        "contra": [
            "Do not give it to a patient with hypersensitivity to diazepam, or with acute narrow-angle glaucoma.",
            "Do not inject it in shock, coma, or acute alcohol intoxication with depressed vital signs.",
            "Do not use oral products in severe respiratory insufficiency, sleep apnoea, severe liver impairment or myasthenia gravis.",
        ],
        "cautions": [
            "In older or frail adults start with 2 to 5 mg.",
            "When an opioid is also given, reduce the opioid by at least one-third.",
        ],
        "boxed": [BENZO_OPIOID, BENZO_ABUSE],
        "admin": ["Inject undiluted IV, no faster than 5 mg (1 mL) per minute, into a large vein", "Do not mix or dilute with other drugs or fluids: it precipitates", "Avoid small hand veins and intra-arterial injection", "IM absorption is slow and erratic; prefer IV or rectal", "Adsorbs to PVC tubing; avoid prolonged infusions through PVC"],
        "monitor": ["Airway, breathing and oxygen saturation", "Blood pressure", "Seizure recurrence after 20 to 30 minutes"],
        "refs": ["d02_diazepam_us", "aes2016", "ncs_se"],
        "check": ["Valproate protein-binding interaction and PVC adsorption rest on general pharmacology teaching"],
    },

    # ------------------------------------------------------------------ propofol
    "propofol": {
        "summary": "Propofol is a short-acting IV anaesthetic used for induction and maintenance, for sedation, and for refractory status epilepticus. It lowers the metabolism of the brain, its blood flow and intracranial pressure, and it wears off quickly, which allows an early neurological examination. It also lowers blood pressure, so perfusion of an injured brain may fall unless a vasopressor is ready. Large doses for more than about two days carry a risk of propofol infusion syndrome.",
        "adult": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "IV bolus", "lines": ["Healthy adults under 65: 2 to 2.5 mg/kg titrated to effect", "Older, frail or ASA III to IV: 1 to 1.5 mg/kg, avoid rapid boluses", "Neurosurgery: 1 to 2 mg/kg given more slowly to protect CPP"]},
            ]},
            {"for": "Maintenance of anaesthesia (TIVA)", "routes": [
                {"route": "IV infusion", "lines": ["100 to 200 micrograms/kg/min, then 50 to 100 micrograms/kg/min", "Older or ASA III to IV: 50 to 100 micrograms/kg/min"]},
            ]},
            {"for": "Sedation of ventilated ICU patients", "routes": [
                {"route": "IV infusion", "lines": ["Start 5 micrograms/kg/min (0.3 mg/kg/h)", "Increase by 5 to 10 micrograms/kg/min at least 5 minutes apart", "Usual range 5 to 50 micrograms/kg/min; avoid more than 4 mg/kg/h"]},
            ]},
            {"for": "Refractory status epilepticus", "routes": [
                {"route": "IV infusion", "lines": ["Load 1 to 2 mg/kg, repeat 1 to 2 mg/kg every 3 to 5 minutes as needed", "Then 30 to 200 micrograms/kg/min, titrated to EEG", "Use caution with high doses for over 48 hours (PRIS)"]},
            ]},
            {"for": "Procedural sedation", "routes": [
                {"route": "IV", "lines": ["Start 100 to 150 micrograms/kg/min for 3 to 5 minutes, or about 0.5 mg/kg slowly", "Maintain 25 to 75 micrograms/kg/min; about 80% of this in older patients"]},
            ]},
        ],
        "paeds": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "IV bolus", "lines": ["3 to 16 years: 2.5 to 3.5 mg/kg; younger children may need more", "Lower doses in ASA III to IV"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "IV infusion", "lines": ["From 2 months: 200 to 300 micrograms/kg/min, then usually 125 to 150 micrograms/kg/min after 30 minutes"]},
            ]},
        ],
        "paeds_note": "Not licensed for prolonged ICU sedation in children: higher mortality and PRIS were reported. Fentanyl with propofol can cause marked bradycardia in children.",
        "renal": [
            "No dose change is needed.",
            "Some products contain EDTA, which at high doses rarely damages the renal tubules. Check the urine in patients at risk.",
        ],
        "hepatic": [
            "No dose change is needed. Titrate to effect.",
            "Long-term use in liver failure has not been studied.",
        ],
        "pregnancy": ["Crosses the placenta and can cause neonatal depression", "No signal of birth defects in human data; safe for indicated anaesthesia"],
        "lactation": ["Small amounts pass into milk with no reported harm", "Breastfeeding can resume once the mother is awake"],
        "moa": "Potentiates GABA-A receptor chloride currents. It lowers cerebral metabolic rate with coupled falls in cerebral blood flow and ICP, and stops seizures at anaesthetic doses.",
        "adverse": {
            "common": [
                "Hypotension and bradycardia are related to the dose.",
                "Apnoea usually follows an induction dose.",
                "The injection is painful in many patients.",
                "Brief twitching at induction is not a seizure.",
            ],
            "serious": [
                "Propofol infusion syndrome causes metabolic acidosis, high potassium, muscle breakdown, an ECG like that of Brugada syndrome, and kidney and heart failure. Stop the drug at once.",
                "Prolonged infusion can cause high triglycerides and pancreatitis.",
                "Hypotension lowers cerebral perfusion in brain injury.",
                "Contaminated emulsion can cause sepsis.",
                "Anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "Opioids, benzodiazepines and volatile agents add to the sedation, apnoea and hypotension.",
            "Antihypertensive drugs and beta blockers make hypotension worse.",
            "Fentanyl with propofol has caused serious bradycardia in children.",
            "Valproate may reduce the dose of propofol needed.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to propofol or any component.",
            "The US label also excludes patients with a history of anaphylaxis to egg or soya.",
            "In the UK it is not used for prolonged sedation of children in intensive care.",
        ],
        "cautions": [
            "Hypovolaemia, shock and poor cardiac reserve make hypotension severe. Give volume first and use small doses.",
            "Take care in disorders of fat metabolism.",
            "Count its calories in the nutrition plan. The 1% emulsion gives about 1.1 kcal/mL.",
        ],
        "boxed": [],
        "admin": [
            "Shake the ampoule and use strict asepsis. Draw it up immediately after opening, because the emulsion supports the growth of bacteria.",
            "Discard syringes, tubing and unused drug within 12 hours.",
            "Give it undiluted, or dilute it only with glucose 5% to no less than 2 mg/mL.",
            "With products that contain EDTA, plan a break or give zinc after 5 days of infusion.",
            "A large vein, or lidocaine beforehand, makes the injection less painful.",
        ],
        "monitor": [
            "Follow blood pressure and ECG, and cerebral perfusion pressure where it is measured.",
            "After 48 hours of infusion, check triglycerides, lactate, pH, potassium and creatine kinase each day.",
            "Use a sedation score and review the need every day.",
            "Use continuous EEG in refractory status epilepticus.",
        ],
        "refs": ["d02_diprivan", "ncs_se", "ga_padis2025"],
        "check": ["PRIS threshold: US label cites over 5 mg/kg/h for over 48 hours; many protocols use 4 mg/kg/h", "Valproate interaction and lidocaine for injection pain rest on general teaching"],
    },

    # ------------------------------------------------------------------ pentobarbital
    "pentobarbital": {
        "summary": "Barbiturate given by infusion to induce burst suppression in refractory status epilepticus and refractory raised ICP. Effective but causes marked hypotension and very prolonged sedation; often unavailable in India, where thiopental is used.",
        "adult": [
            {"for": "Refractory and super-refractory status epilepticus", "routes": [
                {"route": "IV infusion", "lines": ["Load 5 to 15 mg/kg at no more than 50 mg/min; extra 5 to 10 mg/kg if needed", "Then 0.5 to 5 mg/kg/h titrated to burst suppression on EEG"]},
            ]},
            {"for": "Refractory raised ICP (barbiturate coma)", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg over 30 minutes, then 5 mg/kg/h for 3 hours", "Then 1 mg/kg/h, titrated to burst suppression or ICP", "Only with haemodynamic stability; prophylactic use is not recommended (Brain Trauma Foundation)"]},
            ]},
            {"for": "Sedation (label)", "routes": [
                {"route": "IV", "lines": ["100 mg in a 70 kg adult, then small increments; total 200 to 500 mg"]},
                {"route": "IM", "lines": ["150 to 200 mg as a single deep injection"]},
            ]},
        ],
        "paeds": [
            {"for": "Sedation (label)", "routes": [
                {"route": "IM", "lines": ["2 to 6 mg/kg once, maximum 100 mg"]},
            ]},
            {"for": "Refractory status epilepticus or raised ICP", "routes": [
                {"route": "IV infusion", "lines": ["Specialist use; mg/kg dosing similar to adults, titrated to EEG burst suppression"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Reduce dose in kidney impairment (label)"],
        "hepatic": ["Reduce dose and start low in liver disease", "Do not give with signs of impending hepatic coma"],
        "pregnancy": ["Barbiturates can harm the fetus and cause neonatal withdrawal and respiratory depression", "Use only for life-threatening indications"],
        "lactation": ["Small amounts pass into milk; use caution"],
        "moa": "Prolongs GABA-A channel opening and at high doses opens the channel directly. Produces dose-related suppression of EEG activity and cerebral metabolic rate, lowering cerebral blood flow and ICP.",
        "adverse": {
            "common": ["Cardiovascular: hypotension needing vasopressors", "Gastrointestinal: ileus and feed intolerance", "Hypothermia"],
            "serious": ["Cardiovascular collapse and myocardial depression", "Immunosuppression and pneumonia", "Very prolonged coma after stopping, delaying brain-death testing and prognosis", "Tissue necrosis or gangrene after extravasation or intra-arterial injection", "Hepatic dysfunction and hypokalaemia"],
        },
        "interactions": ["Potent enzyme inducer: lowers warfarin, corticosteroids, doxycycline, hormonal contraceptives and many antiseizure drugs", "Valproate: slows barbiturate metabolism", "Phenytoin: unpredictable changes in levels", "Other CNS depressants and alcohol: additive", "MAOIs: prolonged barbiturate effect"],
        "contra": ["Porphyria, current or past", "Barbiturate hypersensitivity"],
        "cautions": ["Needs intubation, ventilation, arterial line and vasopressor support", "Shock or uncorrected hypovolaemia"],
        "boxed": [],
        "admin": ["Highly alkaline: give into a large or central vein", "IV no faster than 50 mg/min", "Stop at once if the patient reports limb pain during injection", "Do not use if a precipitate is visible"],
        "monitor": ["Continuous EEG, aiming for burst suppression", "Invasive blood pressure, CPP and ICP", "Temperature, infection markers, bowel function", "Serum levels where available"],
        "refs": ["d02_nembutal", "ncs_se", "btf4"],
        "check": ["Paediatric infusion dosing is specialist and was not confirmed in a primary paediatric source", "Unavailability of pentobarbital in India: confirm with CDSCO listings"],
    },

    # ------------------------------------------------------------------ dexmedetomidine
    "dexmedetomidine": {
        "summary": "Dexmedetomidine is a selective alpha-2 agonist. Its sedation resembles natural sleep, so the patient can be woken, examined and allowed to sleep again, and breathing is hardly depressed. This suits neurological intensive care, awake craniotomy and awake fibreoptic intubation. Expect bradycardia and hypotension. It does not give deep sedation on its own, and must not be the only sedative in a paralysed patient.",
        "adult": [
            {"for": "Sedation of ventilated ICU patients", "routes": [
                {"route": "IV infusion (US label)", "lines": ["Optional load 1 microgram/kg over 10 minutes (often omitted)", "Maintain 0.2 to 0.7 micrograms/kg/h; label limits continuous use to 24 hours"]},
                {"route": "IV infusion (UK SmPC)", "lines": ["Start 0.7 micrograms/kg/h in already sedated patients", "Adjust within 0.2 to 1.4 micrograms/kg/h; no loading dose"]},
            ]},
            {"for": "Procedural sedation (non-intubated)", "routes": [
                {"route": "IV infusion", "lines": ["Load 1 microgram/kg over 10 minutes (0.5 microgram/kg if over 65)", "Then 0.6 micrograms/kg/h, range 0.2 to 1 microgram/kg/h"]},
            ]},
            {"for": "Awake fibreoptic intubation", "routes": [
                {"route": "IV infusion", "lines": ["Load 1 microgram/kg over 10 minutes, then 0.7 micrograms/kg/h until the tube is secured"]},
            ]},
            {"for": "Awake craniotomy (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["Low-dose infusions titrated to keep the patient cooperative for mapping; follow local protocol"]},
            ]},
        ],
        "paeds": [
            {"for": "Procedural sedation, non-intubated (1 month to under 18 years)", "routes": [
                {"route": "IV infusion", "lines": ["1 month to under 2 years: load 1.5 micrograms/kg over 10 minutes", "2 to under 18 years: load 2 micrograms/kg over 10 minutes", "Then start 1.5 micrograms/kg/h, titrated within 0.5 to 1.5 micrograms/kg/h"]},
            ]},
        ],
        "paeds_note": "Paediatric ICU sedation is off-label.",
        "renal": ["No dose change; pharmacokinetics are not altered in severe kidney impairment"],
        "hepatic": ["Clearance falls with severity (about half in severe impairment): consider a lower dose"],
        "pregnancy": ["Limited human data; crosses the placenta", "Use it only if the benefit justifies the risk"],
        "lactation": ["Small amounts pass into milk; limited data", "Watch the infant if breastfeeding during continued infusion"],
        "moa": "Activates central alpha-2A receptors in the locus coeruleus, reducing noradrenergic output to give sleep-like, rousable sedation and mild analgesia. Peripheral alpha-2 effects lower heart rate and blood pressure.",
        "adverse": {
            "common": [
                "Hypotension and bradycardia are common.",
                "Blood pressure may rise briefly during a loading dose.",
                "Dry mouth and nausea occur.",
            ],
            "serious": [
                "Sinus arrest and heart block can occur, mostly in patients with high vagal tone or on other drugs that slow the heart.",
                "Agitation, tachycardia and hypertension can follow the end of a long infusion.",
                "In the SPICE III trial, mortality was higher in patients aged 65 or under.",
                "A high temperature that resists cooling is rare.",
            ],
        },
        "interactions": [
            "Anaesthetics, sedatives and opioids act more strongly with it. Use lower doses of both.",
            "Beta blockers, digoxin and other drugs that slow the heart add to the bradycardia.",
            "Vasodilators and antihypertensive drugs add to the hypotension.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity.",
            "The UK label excludes second-degree or third-degree heart block without a pacemaker, uncontrolled hypotension and acute cerebrovascular conditions.",
        ],
        "cautions": [
            "Do not rely on it alone for deep sedation or with a muscle relaxant.",
            "In severe brain injury it may lower cerebral blood flow, so protect the perfusion pressure.",
            "Take care in hypovolaemia, diabetes and older age.",
        ],
        "boxed": [],
        "admin": [
            "Give it only by infusion pump.",
            "Premixed bags hold 4 micrograms/mL. Dilute the 100 micrograms/mL concentrate to 4 or 8 micrograms/mL in sodium chloride 0.9%.",
            "Do not run it in the same line as blood or plasma, amphotericin B or diazepam.",
            "After a long infusion reduce it gradually.",
        ],
        "monitor": [
            "Watch the ECG, blood pressure and oxygen saturation continuously.",
            "Record a sedation score. A patient who wakes when spoken to may still be sedated well enough.",
            "Look for withdrawal after you stop it.",
        ],
        "refs": ["ga_precedex", "ga_dexmed_uk", "ga_padis2025"],
        "check": ["Awake craniotomy dosing varies by centre; no labelled regimen"],
    },

    # ------------------------------------------------------------------ ketamine
    "ketamine": {
        "summary": "Ketamine is a dissociative anaesthetic that blocks the NMDA receptor. Blood pressure, airway reflexes and breathing are relatively well preserved, which makes it a good choice for intubating a patient in shock or with a head injury. It was once avoided in raised intracranial pressure. In a ventilated patient with a normal carbon dioxide, the evidence does not show a harmful rise. In small doses it also relieves pain.",
        "adult": [
            {"for": "Induction of anaesthesia or RSI", "routes": [
                {"route": "IV", "lines": ["1 to 4.5 mg/kg over about 60 seconds; 2 mg/kg gives 5 to 10 minutes of anaesthesia", "RSI in shock: 1 to 2 mg/kg is commonly used; lower in severe shock"]},
                {"route": "IM", "lines": ["6.5 to 13 mg/kg; 9 to 13 mg/kg gives surgical anaesthesia in 3 to 4 minutes for 12 to 25 minutes"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "IV", "lines": ["Increments of half to the full induction dose, or 0.1 to 0.5 mg/min by infusion"]},
            ]},
            {"for": "Procedural sedation", "routes": [
                {"route": "IV", "lines": ["About 1 mg/kg over 30 to 60 seconds, then 0.5 to 1 mg/kg as needed"]},
                {"route": "IM", "lines": ["4 to 5 mg/kg"]},
            ]},
            {"for": "Refractory status epilepticus (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["Bolus about 0.5 to 4.5 mg/kg, then infusion up to about 5 mg/kg/h with EEG guidance"]},
            ]},
        ],
        "paeds": [
            {"for": "Procedural sedation (American College of Emergency Physicians)", "routes": [
                {"route": "IV", "lines": ["1.5 to 2 mg/kg over 30 to 60 seconds; repeat 0.5 to 1 mg/kg if needed"]},
                {"route": "IM", "lines": ["4 to 5 mg/kg; repeat 2 to 4 mg/kg after 10 minutes if needed"]},
            ]},
        ],
        "paeds_note": "US label: safety under 16 years not established. ACEP advises against dissociative sedation under 3 months.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Hepatic metabolism (CYP2B6, CYP3A4): use caution and titrate", "Repeated or long-term use can cause cholestatic liver injury"],
        "pregnancy": ["Human data are limited", "Repeated or prolonged anaesthetic exposure in the third trimester may affect fetal brain development (FDA class warning)"],
        "lactation": ["No adequate data; breastfeeding can usually resume once the mother has recovered from anaesthesia"],
        "moa": "Non-competitive NMDA receptor antagonist, giving dissociative anaesthesia and strong analgesia. Indirect sympathomimetic effects raise heart rate and blood pressure; direct myocardial depression shows when catecholamines are depleted.",
        "adverse": {
            "common": [
                "Vivid dreams, confusion or agitation may occur during waking.",
                "Blood pressure and heart rate rise.",
                "Salivation, nausea and vomiting are common.",
                "Nystagmus, double vision and stiffness may occur.",
            ],
            "serious": [
                "Laryngospasm can occur.",
                "Rapid injection or overdose can depress breathing.",
                "A patient whose catecholamines are exhausted may become hypotensive.",
                "Repeated misuse damages the bladder and bile ducts.",
            ],
        },
        "interactions": [
            "Benzodiazepines, opioids, alcohol and other depressants deepen sedation and depress breathing.",
            "Theophylline and aminophylline with ketamine lower the seizure threshold.",
            "Sympathomimetics and thyroid hormones increase hypertension and tachycardia.",
            "Inhibitors and inducers of CYP3A4 or CYP2B6 change its level.",
        ],
        "contra": [
            "Do not give it to a patient in whom a sharp rise in blood pressure would be dangerous.",
            "Do not give it to a patient with hypersensitivity to ketamine or an excipient.",
        ],
        "cautions": [
            "In raised intracranial pressure the label advises monitoring. Control ventilation and carbon dioxide.",
            "Take care in psychosis or schizophrenia.",
            "Take care in uncontrolled hypertension, ischaemic heart disease and aortic dissection.",
            "It is a controlled drug, so keep it locked and record its use.",
        ],
        "boxed": [],
        "admin": [
            "It is supplied as 10, 50 and 100 mg/mL. Dilute the 100 mg/mL strength before IV use.",
            "Give an IV induction dose over about 60 seconds.",
            "A small dose of midazolam can reduce unpleasant dreams on waking in adults.",
            "Let the patient recover in a quiet place.",
        ],
        "monitor": [
            "Watch blood pressure, heart rate and ECG.",
            "Watch the airway, oxygen saturation and end-tidal carbon dioxide.",
            "Repeat neurological checks when intracranial pressure is raised.",
        ],
        "refs": ["ga_ketalar", "ga_cohen2015", "d02_green2011", "ncs_se"],
        "check": ["Refractory status ketamine dosing is from guideline tables and case series, not the label", "Adult procedural sedation 1 mg/kg rests on ACEP and general teaching"],
    },

    # ------------------------------------------------------------------ etomidate
    "etomidate": {
        "summary": "Short-acting IV hypnotic with outstanding haemodynamic stability, used for induction and RSI when blood pressure must be protected, including head injury. A single dose suppresses adrenal steroid synthesis for hours.",
        "adult": [
            {"for": "Induction of anaesthesia or RSI", "routes": [
                {"route": "IV", "lines": ["0.2 to 0.6 mg/kg over 30 to 60 seconds; usual dose 0.3 mg/kg", "Lower doses in older patients; blood pressure can still fall in hypertension"]},
            ]},
        ],
        "paeds": [
            {"for": "Induction (over 10 years)", "routes": [
                {"route": "IV", "lines": ["0.2 to 0.6 mg/kg, usually 0.3 mg/kg, as in adults"]},
            ]},
        ],
        "paeds_note": "US label: not recommended under 10 years for lack of data, although 0.3 mg/kg is widely used for paediatric RSI.",
        "renal": ["No set adjustment; lower protein binding in uraemia may increase free drug, so titrate"],
        "hepatic": ["Cirrhosis prolongs half-life; recovery may be slower"],
        "pregnancy": ["Limited human data; use if the benefit justifies the risk"],
        "lactation": ["Unknown passage into milk; breastfeeding can usually resume after recovery"],
        "moa": "Imidazole hypnotic that enhances GABA-A receptor function with no analgesic effect. Lowers cerebral blood flow and oxygen use and moderately lowers ICP, with little change in cardiac output or blood pressure.",
        "adverse": {
            "common": ["Musculoskeletal: myoclonus and involuntary movements (about a third)", "Local: pain on injection", "Gastrointestinal: postoperative nausea and vomiting"],
            "serious": ["Adrenal suppression: cortisol and aldosterone fall for about 6 to 8 hours after one dose", "Apnoea, hypoventilation or laryngospasm", "Seizure-like activity in patients with epilepsy"],
        },
        "interactions": ["Opioids, benzodiazepines and other sedatives: additive sedation and apnoea", "Antihypertensives and other anaesthetics: additive hypotension"],
        "contra": ["Hypersensitivity to etomidate"],
        "cautions": ["Septic shock or adrenal insufficiency: weigh the adrenal effect; consider steroid cover", "Never use as a long-term infusion", "Pre-existing epilepsy: myoclonus can be mistaken for seizures"],
        "boxed": [],
        "admin": ["Give into a large vein over 30 to 60 seconds", "Formulations: 2 mg/mL in propylene glycol, or a lipid emulsion that hurts less on injection", "An opioid or benzodiazepine before induction reduces myoclonus"],
        "monitor": ["Blood pressure and heart rate", "Airway and oxygen saturation", "Consider adrenal insufficiency if shock persists after a dose"],
        "refs": ["ga_etomidate"],
        "check": ["Renal and hepatic statements rest on general pharmacokinetic teaching, not the label", "Paediatric use under 10 years is off-label practice"],
    },

    # ------------------------------------------------------------------ thiopental
    "thiopental": {
        "summary": "Thiopental is an ultra-short-acting barbiturate used for IV induction. In a ventilated patient it also lowers intracranial pressure and stops seizures that nothing else has controlled. A single dose wears off quickly because the drug moves into other tissues. An infusion saturates them, and waking may then take days. It is still widely used in India, where pentobarbital is hard to obtain.",
        "adult": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "IV (2 to 2.5% solution)", "lines": ["4 to 6 mg/kg, after a 25 to 75 mg test dose", "Inject slowly, 50 to 75 mg every 20 to 40 seconds to effect", "Lower doses in older patients and after opioid premedication"]},
            ]},
            {"for": "Raised ICP with controlled ventilation", "routes": [
                {"route": "IV bolus", "lines": ["1.5 to 3 mg/kg, repeated as needed"]},
                {"route": "IV infusion (barbiturate coma)", "lines": ["Local protocols commonly load 3 to 5 mg/kg, then 1 to 5 mg/kg/h titrated to burst suppression"]},
            ]},
            {"for": "Refractory convulsions", "routes": [
                {"route": "IV", "lines": ["75 to 125 mg (3 to 5 mL of 2.5%) as soon as possible", "Refractory status (intubated, continuous EEG): load 2 to 7 mg/kg at no more than 50 mg/min", "Then 0.5 to 5 mg/kg/h, titrated to EEG", "Breakthrough seizures: 1 to 2 mg/kg bolus, then step the infusion up"]},
            ]},
        ],
        "paeds": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "IV", "lines": ["Newborns: 3 to 4 mg/kg", "Infants: 5 to 8 mg/kg; children: 5 to 6 mg/kg", "Further 1 mg/kg doses as needed"]},
            ]},
            {"for": "Convulsions", "routes": [
                {"route": "IV", "lines": ["2 mg/kg, titrated to effect; maximum 5 mg/kg/h"]},
            ]},
        ],
        "paeds_note": "Safety in raised ICP in children is not established in the SmPC.",
        "renal": ["Use caution; reduce doses in severe kidney disease"],
        "hepatic": ["Reduce the dose: mainly metabolised by the liver"],
        "pregnancy": ["Has been used in pregnancy without harm; use when the benefit outweighs the risk", "Crosses the placenta; may depress the newborn"],
        "lactation": ["It passes into milk", "Express milk before, or suspend breastfeeding for at least 12 hours after, induction"],
        "moa": "Barbiturate that prolongs GABA-A channel opening. Highly lipid-soluble, so it reaches the brain in one arm-brain time, then redistributes. Lowers cerebral metabolic rate, blood flow and ICP.",
        "adverse": {
            "common": [
                "Hypotension and depression of the heart are expected.",
                "Apnoea, cough and hiccup may occur at induction.",
                "Waking is delayed after repeated doses or an infusion.",
            ],
            "serious": [
                "Laryngospasm and bronchospasm can occur.",
                "Injection into an artery causes severe spasm and gangrene, and leakage outside the vein causes necrosis.",
                "Potassium falls during an infusion, and can rise dangerously when it stops.",
                "Prolonged coma suppresses immunity and leads to infection.",
                "Anaphylactoid reactions are rare.",
            ],
        },
        "interactions": [
            "Opioids add to the respiratory depression, so reduce the dose.",
            "Midazolam and probenecid increase its effect.",
            "Beta blockers and calcium-channel blockers cause a larger fall in blood pressure.",
            "A long infusion induces liver enzymes and lowers the levels of other drugs.",
        ],
        "contra": [
            "Do not give it in porphyria, or to a patient with hypersensitivity to barbiturates.",
            "Do not give it in respiratory obstruction, acute asthma or severe shock.",
            "Do not give it in myotonic dystrophy.",
        ],
        "cautions": [
            "In raised intracranial pressure or asthma, use a smaller dose and inject it slowly.",
            "Take care in constrictive pericarditis, poor cardiac reserve and older age.",
        ],
        "boxed": [],
        "admin": [
            "For a bolus, reconstitute it to 2 to 2.5%. A weaker solution in water causes haemolysis.",
            "Give an infusion of 0.2 or 0.4% only through a central line.",
            "The pH is 10 to 11. Confirm that the cannula is in a vein, and stop if the patient feels pain in the limb.",
            "Do not mix it with acidic drugs such as suxamethonium.",
            "Use it within 6 hours at room temperature, or 24 hours in a refrigerator.",
        ],
        "monitor": [
            "Use invasive blood pressure, intracranial pressure and cerebral perfusion pressure monitoring during an infusion.",
            "Use continuous EEG during barbiturate coma.",
            "Check potassium during the infusion and after it stops.",
            "Look for infection every day, because fever may be absent.",
        ],
        "refs": ["ncs_se", "ga_thiopental_uk", "btf4"],
        "check": ["Thiopental infusion dosing for barbiturate coma varies by unit; not in the SmPC", "Indian availability of thiopental brands: confirm current supply"],
    },

    # ------------------------------------------------------------------ sevoflurane
    "sevoflurane": {
        "summary": "Sweet-smelling, non-irritant volatile anaesthetic, the agent of choice for gas induction in children and widely used for maintenance. Below 1 MAC it causes the least cerebral vasodilation of the volatiles.",
        "adult": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "Inhaled", "lines": ["Up to 8% inspired, stepwise or as a single breath technique", "Surgical anaesthesia usually within 2 minutes"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "Inhaled", "lines": ["0.5 to 3% end-tidal, with or without nitrous oxide", "MAC in oxygen about 2.1% at 40 years, lower with age and opioids", "Neurosurgery: keep at or below about 1 MAC and add measures to lower ICP"]},
            ]},
            {"for": "Fresh gas flow (compound A)", "routes": [
                {"route": "Circle system", "lines": ["At 1 to 2 L/min, limit exposure to 2 MAC-hours (US label)", "Flows under 1 L/min are not recommended in the US label"]},
            ]},
        ],
        "paeds": [
            {"for": "Induction and maintenance", "routes": [
                {"route": "Inhaled", "lines": ["Induction up to 8% inspired", "MAC is highest in infants (about 3%) and about 2.5% in young children", "Emergence agitation is common in preschool children"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Use with caution in kidney impairment (compound A and fluoride exposure)", "Avoid low fresh gas flows in kidney disease"],
        "hepatic": ["No dose change; rare postoperative hepatitis reported with halogenated agents"],
        "pregnancy": ["Relaxes the uterus; can increase bleeding at caesarean section at high concentrations", "Repeated or long third-trimester exposure: FDA class warning on fetal brain development"],
        "lactation": ["Very little reaches the infant; breastfeeding can resume once the mother is awake"],
        "moa": "Enhances GABA-A and glycine receptors and inhibits NMDA and some potassium channels. Lowers cerebral metabolic rate; at or below 1 MAC autoregulation and CO2 reactivity are largely preserved.",
        "adverse": {
            "common": ["Cardiovascular: dose-related hypotension, bradycardia", "Postoperative nausea, vomiting and shivering", "Emergence agitation, especially in children", "Cough"],
            "serious": ["Malignant hyperthermia in susceptible patients", "Hyperkalaemia and arrhythmia in children with neuromuscular disease", "QT prolongation and torsades (rare)", "Epileptiform EEG and seizure-like movements at high concentrations", "Raised ICP at high concentrations"],
        },
        "interactions": ["Opioids, benzodiazepines and nitrous oxide: lower MAC", "Non-depolarising neuromuscular blockers: potentiated", "Adrenaline: arrhythmias, less than with halothane", "QT-prolonging drugs: additive risk", "Desiccated CO2 absorbents: heat and compound A formation"],
        "contra": ["Known or suspected susceptibility to malignant hyperthermia", "Hypersensitivity to sevoflurane or halogenated agents"],
        "cautions": ["Raised ICP: give with hyperventilation and ICP-lowering measures", "Long QT syndrome", "Epilepsy: avoid high concentrations with hyperventilation", "Dantrolene must be available"],
        "boxed": [],
        "admin": ["Use an agent-specific calibrated vaporiser", "Replace dried CO2 absorbent", "Scavenge waste gas"],
        "monitor": ["End-tidal agent concentration and MAC", "Blood pressure, ECG, end-tidal CO2 and temperature", "Watch for malignant hyperthermia: rising end-tidal CO2, tachycardia, rigidity"],
        "refs": ["ga_ultane", "ga_sevo_uk", "ga_matta1999", "p3_hopkins2021"],
        "check": ["Age-specific MAC values quoted from the label table: verify the current version"],
    },

    # ------------------------------------------------------------------ isoflurane
    "isoflurane": {
        "summary": "Inexpensive volatile anaesthetic used for maintenance; pungent, so IV induction is usual. Widely used in Indian theatres. Above about 1 MAC it dilates cerebral vessels and can raise ICP.",
        "adult": [
            {"for": "Induction (uncommon)", "routes": [
                {"route": "Inhaled", "lines": ["1.5 to 3% inspired gives surgical anaesthesia in 7 to 10 minutes", "Cough, breath holding and laryngospasm are common"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "Inhaled", "lines": ["1 to 2.5% with nitrous oxide; add 0.5 to 1% when given with oxygen alone", "MAC in oxygen about 1.15% in middle age, lower with age", "Neurosurgery: keep at or below about 1 MAC with mild hyperventilation"]},
            ]},
        ],
        "paeds": [
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "Inhaled", "lines": ["After IV or sevoflurane induction; MAC is higher in infants (about 1.6 to 1.9%)", "Not suited to mask induction because of airway irritation"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change; minimal metabolism to fluoride"],
        "hepatic": ["Contraindicated after unexplained hepatitis with a previous halogenated anaesthetic", "Otherwise no dose change"],
        "pregnancy": ["Relaxes the uterus at higher concentrations", "FDA class warning on repeated or long third-trimester exposure"],
        "lactation": ["Very little enters milk, and breastfeeding can resume once the mother is awake"],
        "moa": "Enhances GABA-A and glycine receptor function and inhibits excitatory channels. Lowers cerebral metabolic rate; cerebral vasodilation increases above about 1 MAC.",
        "adverse": {
            "common": ["Cardiovascular: hypotension from vasodilation, reflex tachycardia", "Respiratory: dose-related depression; airway irritation at induction", "Shivering, nausea and vomiting, emergence delirium"],
            "serious": ["Malignant hyperthermia in susceptible patients", "Postoperative hepatitis (rare, occasionally fatal)", "Hyperkalaemia in children with neuromuscular disease", "QT prolongation", "Raised ICP at high concentrations"],
        },
        "interactions": ["Neuromuscular blockers: potentiated", "Nitrous oxide, opioids and benzodiazepines: lower MAC", "Calcium-channel blockers: marked hypotension; beta blockers: exaggerated effects", "Adrenaline: myocardial sensitisation"],
        "contra": ["Known or suspected susceptibility to malignant hyperthermia", "Sensitivity to isoflurane or other halogenated agents", "Hepatitis or unexplained liver dysfunction after a previous halogenated anaesthetic"],
        "cautions": ["Raised ICP", "Coronary disease: avoid tachycardia", "Dantrolene must be available"],
        "boxed": [],
        "admin": ["Agent-specific calibrated vaporiser", "Scavenge waste gas"],
        "monitor": ["End-tidal agent and MAC", "Blood pressure, ECG, end-tidal CO2, temperature"],
        "refs": ["r3a_forane", "p3_hopkins2021"],
        "check": ["Age-specific MAC values: verify against the current Forane label table"],
    },

    # ------------------------------------------------------------------ desflurane
    "desflurane": {
        "summary": "Least soluble volatile anaesthetic, giving the fastest wake-up, useful in obese patients and long cases. Pungent, so not for mask induction in children. Has a very high climate impact.",
        "adult": [
            {"for": "Induction by mask (uncommon)", "routes": [
                {"route": "Inhaled", "lines": ["Start about 3%, increase by 0.5 to 1% every 2 to 3 breaths", "End-tidal 4 to 11% gives anaesthesia in 2 to 4 minutes"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "Inhaled", "lines": ["2.5 to 8.5% with or without nitrous oxide", "MAC in oxygen about 6% in middle age", "Avoid rapid increases: they cause tachycardia and hypertension"]},
            ]},
            {"for": "Intracranial lesions", "routes": [
                {"route": "Inhaled", "lines": ["0.8 MAC or less, with barbiturate induction and hyperventilation until the dura is open (label)"]},
            ]},
        ],
        "paeds": [
            {"for": "Maintenance in intubated children", "routes": [
                {"route": "Inhaled", "lines": ["After IV or sevoflurane induction; MAC is higher in infants", "Not for maintenance via mask or laryngeal mask in non-intubated children (airway events)"]},
            ]},
        ],
        "paeds_note": "Contraindicated for induction in children.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Avoid after unexplained liver dysfunction with a previous halogenated anaesthetic"],
        "pregnancy": ["Uterine relaxation at higher concentrations", "FDA class warning on repeated or long third-trimester exposure"],
        "lactation": ["Very little enters milk, and breastfeeding can resume once the mother is awake"],
        "moa": "Volatile ether acting on GABA-A, glycine and NMDA receptors. Very low blood solubility gives fast onset and offset. Causes dose-related cerebral vasodilation and rise in CSF pressure.",
        "adverse": {
            "common": ["Respiratory: cough, breath holding, laryngospasm with mask use", "Postoperative nausea and vomiting", "Tachycardia and hypertension with rapid concentration rises"],
            "serious": ["Malignant hyperthermia", "Hyperkalaemia in children with neuromuscular disease", "Rise in CSF pressure", "QT prolongation and torsades (reported)", "Carbon monoxide formation with dry CO2 absorbent"],
        },
        "interactions": ["Opioids and benzodiazepines: lower MAC", "Nitrous oxide: lowers MAC", "Neuromuscular blockers: lower doses needed"],
        "contra": ["Known or suspected susceptibility to malignant hyperthermia", "Induction of anaesthesia in children", "Sensitivity to halogenated agents", "Unexplained liver dysfunction after a previous halogenated anaesthetic"],
        "cautions": ["Coronary disease: avoid tachycardia", "Raised ICP", "Dantrolene must be available"],
        "boxed": [],
        "admin": ["Needs a heated, pressurised desflurane vaporiser", "Use fresh CO2 absorbent", "Use low fresh gas flows and scavenging to limit environmental release"],
        "monitor": ["End-tidal agent and MAC", "Heart rate and blood pressure during concentration changes", "End-tidal CO2 and temperature"],
        "refs": ["r3a_suprane", "p3_hopkins2021"],
        "check": ["Age-specific MAC values: verify against the current Suprane label", "Environmental phase-out policies differ by country; India has no national restriction confirmed"],
    },

    # ------------------------------------------------------------------ nitrous oxide
    "nitrous-oxide": {
        "summary": "Inhaled gas with analgesic and weak anaesthetic effect, used as a carrier in general anaesthesia and as 50% Entonox for short procedures. Expands air spaces and raises CBF, so avoid in pneumocephalus.",
        "adult": [
            {"for": "General anaesthesia (adjunct)", "routes": [
                {"route": "Inhaled", "lines": ["50 to 70% in oxygen, often 66% with oxygen 33%", "Always give with at least 30% oxygen"]},
            ]},
            {"for": "Analgesia or sedation", "routes": [
                {"route": "Inhaled (Entonox 50:50)", "lines": ["Self-administered via demand valve; effect within 1 to 2 minutes", "Do not exceed 70 to 75% nitrous oxide"]},
            ]},
            {"for": "Duration", "routes": [
                {"route": "Limit", "lines": ["Up to 6 hours without blood checks in patients with no risk factors", "Longer or repeated use: check B12 status and blood count"]},
            ]},
        ],
        "paeds": [
            {"for": "Procedural analgesia", "routes": [
                {"route": "Inhaled", "lines": ["Self-administered 50:50 mixture in cooperative children, usually over about 5 years", "Concentrations as in adults with continuous supervision"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change; eliminated unchanged by the lungs"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Avoid in early pregnancy unless needed; widely used in labour as Entonox", "Inactivates B12 and can impair folate metabolism"],
        "lactation": ["Eliminated within minutes; no interruption of breastfeeding needed"],
        "moa": "Antagonises NMDA receptors and releases endogenous opioids. MAC is about 104%, so it cannot give anaesthesia alone at normal pressure. Oxidises vitamin B12, inhibiting methionine synthase.",
        "adverse": {
            "common": ["Gastrointestinal: nausea and vomiting", "Neurological: dizziness, euphoria, light-headedness", "Ear pain from middle ear pressure"],
            "serious": ["Expansion of air spaces: pneumothorax, pneumocephalus, bowel distension, air embolism", "Diffusion hypoxaemia after stopping high concentrations", "Megaloblastic anaemia and subacute combined degeneration with prolonged use or B12 deficiency", "Raised cerebral blood flow and ICP", "Recreational abuse and myeloneuropathy"],
        },
        "interactions": ["Inhaled anaesthetics, opioids and benzodiazepines: additive effects", "Methotrexate: increased antifolate toxicity", "Vitamin B12: inactivated"],
        "contra": ["Pneumothorax, pneumopericardium, bullous emphysema, air embolism", "Pneumocephalus, recent craniotomy, severe head injury or raised ICP", "Recent intraocular gas injection, diving, bowel obstruction or distension", "B12 or folate deficiency, or inherited defects of this pathway", "Reduced consciousness when used for analgesia"],
        "cautions": ["Middle ear surgery and recent tympanoplasty", "Heart failure", "Occupational exposure: scavenge"],
        "boxed": [],
        "admin": ["Deliver through equipment that prevents oxygen falling below 21% (30% in anaesthesia)", "Give 100% oxygen for 3 to 5 minutes after stopping high concentrations", "Store Entonox cylinders above 10 degrees C to stop the gases separating"],
        "monitor": ["Oxygen saturation", "Level of consciousness during analgesia", "B12 status and blood count with repeated or prolonged exposure"],
        "refs": ["r3a_n2o"],
        "check": ["Age for self-administered Entonox in children rests on general teaching", "Entonox cylinder storage temperature: confirm with the local gas supplier"],
    },

    # ------------------------------------------------------------------ morphine
    "morphine": {
        "summary": "Reference full mu-opioid agonist for moderate to severe pain, given IV, SC, IM or orally. Its active metabolites build up in kidney failure, and it can mask pupil and conscious-level signs in brain injury.",
        "adult": [
            {"for": "Acute severe pain", "routes": [
                {"route": "IV", "lines": ["2.5 to 15 mg titrated to response, no more often than every 4 hours (UK SmPC)", "US label: 0.1 to 0.2 mg/kg every 4 hours, injected slowly", "In practice, titrate 1 to 2 mg every 5 minutes with monitoring"]},
                {"route": "SC or IM", "lines": ["10 mg every 4 hours if needed (range 5 to 20 mg)"]},
            ]},
            {"for": "Patient-controlled analgesia", "routes": [
                {"route": "IV PCA", "lines": ["Typical bolus 1 mg with 5-minute lockout; no background infusion in opioid-naive patients"]},
            ]},
        ],
        "paeds": [
            {"for": "Acute pain (1 to 12 years)", "routes": [
                {"route": "IV", "lines": ["100 to 200 micrograms/kg every 4 hours, over at least 5 minutes", "Infusion of 20 micrograms/kg/h may follow"]},
                {"route": "SC or IM", "lines": ["1 to 5 years: 2.5 to 5 mg every 4 hours", "6 to 12 years: 5 to 10 mg every 4 hours"]},
            ]},
            {"for": "Acute pain (13 to 17 years)", "routes": [
                {"route": "IV", "lines": ["2.5 to 10 mg over at least 5 minutes; infusion 20 micrograms/kg/h may follow"]},
                {"route": "SC or IM", "lines": ["10 mg every 4 hours if needed"]},
            ]},
        ],
        "paeds_note": "Martindale SmPC does not recommend this injection under 1 year; neonatal and infant dosing is specialist only.",
        "renal": ["Morphine-6-glucuronide accumulates: prolonged sedation and respiratory depression", "Reduce maintenance doses in moderate to severe impairment", "Children: 75% dose if CrCl 10 to 50, 50% if under 10 mL/min/1.73 m2", "Prefer fentanyl in severe kidney failure"],
        "hepatic": ["Can precipitate hepatic encephalopathy: avoid or reduce dose", "Start low and extend the dosing interval"],
        "pregnancy": ["Crosses the placenta; avoid in labour where possible (neonatal respiratory depression)", "Long-term use causes neonatal opioid withdrawal syndrome"],
        "lactation": ["Small amounts in milk; occasional doses are compatible", "Watch the infant for drowsiness and poor feeding with repeated doses"],
        "moa": "Full agonist at mu-opioid receptors in the brain, spinal cord and gut, reducing pain transmission and perception. Releases histamine, causing itch and vasodilation.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation", "Neurological: sedation, confusion in older adults, miosis", "Skin: itch, flushing", "Urinary retention"],
            "serious": ["Respiratory depression, worse with sedatives and kidney failure", "Hypotension and bradycardia", "Raised ICP from hypercapnia in non-ventilated brain injury", "Dependence, tolerance and addiction"],
        },
        "interactions": ["Benzodiazepines, gabapentinoids, propofol and alcohol: profound sedation and respiratory depression", "MAOIs: contraindicated", "Serotonergic drugs: serotonin syndrome reported", "Buprenorphine and other mixed agonist-antagonists: reduced analgesia or withdrawal", "Rifampicin: lower morphine levels"],
        "contra": ["Significant respiratory depression", "Acute or severe asthma in an unmonitored setting", "Paralytic ileus or GI obstruction", "MAOI use now or within 14 days", "UK SmPC: head injury, coma or raised ICP (masks neurological signs)"],
        "cautions": ["Non-ventilated brain injury: hypercapnia raises ICP", "Older adults, hypothyroidism, adrenal insufficiency", "Biliary colic, prostatic enlargement"],
        "boxed": [OPIOID_BOX, "US class warning: risk with benzodiazepines or other CNS depressants", "US class warning: neonatal opioid withdrawal syndrome with prolonged use in pregnancy"],
        "admin": ["Dilute to 1 mg/mL for IV titration; inject over 4 to 5 minutes", "Keep naloxone at the bedside", "In India, prescribe under NDPS rules; recognised medical institutions can stock morphine"],
        "monitor": ["Respiratory rate, sedation score and oxygen saturation", "Pain score", "Pupils and GCS in brain-injured patients", "Kidney function with repeated dosing"],
        "refs": ["d02_morphine_uk", "op_morphine_us", "op_morphine_uk", "op_padis"],
        "check": ["PCA settings and 1 to 2 mg titration rest on general practice, not the label", "NDPS recognised medical institution rules: confirm current Indian notification"],
    },

    # ------------------------------------------------------------------ fentanyl
    "fentanyl": {
        "summary": "Potent, short-acting synthetic opioid for anaesthesia, procedural analgesia and ICU analgosedation. No active metabolites, so it suits kidney failure. Doses are in micrograms.",
        "adult": [
            {"for": "Analgesia with spontaneous breathing", "routes": [
                {"route": "IV", "lines": ["50 to 200 micrograms initially, supplements of 50 micrograms", "Doses above 200 micrograms only where ventilation can be supported"]},
            ]},
            {"for": "Adjunct to general anaesthesia", "routes": [
                {"route": "IV", "lines": ["Minor procedures: about 2 micrograms/kg", "Major surgery: 2 to 20 micrograms/kg total", "Ventilated patients (UK): 300 to 3500 micrograms, supplements 100 to 200 micrograms"]},
            ]},
            {"for": "ICU analgosedation", "routes": [
                {"route": "IV infusion", "lines": ["0.7 to 10 micrograms/kg/h (PADIS), titrated to pain and sedation scores", "Bolus 0.35 to 0.5 micrograms/kg as needed"]},
            ]},
            {"for": "Premedication or with regional anaesthesia", "routes": [
                {"route": "IM or slow IV", "lines": ["50 to 100 micrograms, 30 to 60 minutes before surgery (IM)"]},
            ]},
        ],
        "paeds": [
            {"for": "Anaesthesia and analgesia (2 to 11 years)", "routes": [
                {"route": "IV", "lines": ["Spontaneous breathing: 1 to 3 micrograms/kg, supplements 1 microgram/kg (UK)", "Ventilated: 1 to 3 micrograms/kg, supplements 1 to 1.25 micrograms/kg", "US label: 2 to 3 micrograms/kg for induction and maintenance"]},
            ]},
        ],
        "paeds_note": "Neonatal and infant dosing is specialist; fentanyl with propofol can cause severe bradycardia in children.",
        "renal": ["No active metabolites; preferred opioid in kidney failure", "Reduce and titrate doses; monitor for accumulation with infusions"],
        "hepatic": ["Clearance falls in severe liver disease; titrate carefully"],
        "pregnancy": ["Crosses the placenta; can cause neonatal respiratory depression if given near delivery", "Prolonged use: neonatal opioid withdrawal syndrome"],
        "lactation": ["Passes into milk in small amounts; anaesthetic doses are compatible", "Watch the infant after repeated doses"],
        "moa": "Highly lipid-soluble phenylpiperidine mu-opioid agonist, about 100 times as potent as morphine. Fast onset; short effect after single doses by redistribution, but accumulates with prolonged infusion.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation", "Neurological: sedation, dizziness", "Cardiovascular: bradycardia, mild hypotension"],
            "serious": ["Respiratory depression and apnoea, sometimes delayed", "Chest wall rigidity with rapid or large IV doses, impairing ventilation", "Serotonin syndrome with serotonergic drugs", "Tolerance and withdrawal after prolonged infusion"],
        },
        "interactions": ["CYP3A4 inhibitors (clarithromycin, azoles, ritonavir, diltiazem): higher levels and fatal respiratory depression", "CYP3A4 inducers (rifampicin, carbamazepine, phenytoin): loss of effect; stopping them raises levels", "Benzodiazepines, propofol and other CNS depressants: profound sedation and hypotension", "Serotonergic drugs (SSRIs, SNRIs, linezolid): serotonin syndrome", "MAOIs: avoid"],
        "contra": ["Hypersensitivity to fentanyl", "Respiratory-depressant doses where ventilation cannot be supported"],
        "cautions": ["Brain injury without ventilation: hypercapnia raises ICP", "Bradyarrhythmias", "Obesity: dose on ideal body weight", "Older adults: lower doses"],
        "boxed": [OPIOID_BOX, "US class warning: risk with benzodiazepines or other CNS depressants", "US class warning: CYP3A4 inhibitors can cause fatal overdose"],
        "admin": ["50 micrograms/mL; inject IV over 1 to 2 minutes to reduce rigidity", "Infusions commonly 10 or 50 micrograms/mL", "Rigidity: give a neuromuscular blocker and ventilate", "Keep naloxone at the bedside"],
        "monitor": ["Respiratory rate, end-tidal CO2 and oxygen saturation", "Heart rate and blood pressure", "Pain and sedation scores", "Withdrawal signs when weaning infusions"],
        "refs": ["op_fentanyl_us", "op_fentanyl_uk", "op_padis"],
        "check": ["PADIS bolus of 0.35 to 0.5 micrograms/kg: confirm in the 2018 guideline table"],
    },

    # ------------------------------------------------------------------ remifentanil
    "remifentanil": {
        "summary": "Ultra-short-acting opioid broken down by blood and tissue esterases, so its effect ends within minutes whatever the duration. Ideal for neuroanaesthesia when a fast neurological assessment is needed.",
        "adult": [
            {"for": "Induction of anaesthesia", "routes": [
                {"route": "IV infusion", "lines": ["0.5 to 1 microgram/kg/min with a hypnotic", "Optional bolus 1 microgram/kg over at least 30 seconds"]},
            ]},
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "IV infusion", "lines": ["Start 0.25 micrograms/kg/min with propofol or isoflurane", "Range 0.05 to 2 micrograms/kg/min; boluses 0.5 to 1 microgram/kg"]},
            ]},
            {"for": "Ventilated ICU patients", "routes": [
                {"route": "IV infusion", "lines": ["Start 0.1 to 0.15 micrograms/kg/min", "Titrate by 0.025 micrograms/kg/min at least 5 minutes apart; usual maximum 0.74", "Add a sedative if 0.2 micrograms/kg/min is not enough; no boluses"]},
            ]},
        ],
        "paeds": [
            {"for": "Maintenance of anaesthesia", "routes": [
                {"route": "IV infusion", "lines": ["1 to 12 years: 0.25 micrograms/kg/min, range 0.05 to 1.3 micrograms/kg/min (US label)", "Birth to 2 months: 0.4 micrograms/kg/min with nitrous oxide, range 0.4 to 1 microgram/kg/min (US label)"]},
            ]},
        ],
        "paeds_note": "UK SmPCs restrict use in young infants; follow local paediatric anaesthetic guidance.",
        "renal": ["No dose change: esterase metabolism; the acid metabolite has negligible activity"],
        "hepatic": ["No dose change; patients with severe liver disease may be more sensitive to respiratory depression"],
        "pregnancy": ["Crosses the placenta; used in labour PCA in some units with one-to-one monitoring"],
        "lactation": ["Unknown passage into milk, but very short half-life; breastfeeding can resume after recovery"],
        "moa": "Selective mu-opioid agonist with an ester link hydrolysed by non-specific esterases. Context-sensitive half-time stays about 3 to 4 minutes regardless of infusion length.",
        "adverse": {
            "common": ["Cardiovascular: bradycardia, hypotension", "Gastrointestinal: nausea and vomiting", "Shivering on emergence"],
            "serious": ["Respiratory depression and apnoea", "Muscle rigidity with boluses", "Rebound pain and opioid-induced hyperalgesia without transition analgesia", "Acute tolerance with high-dose infusions"],
        },
        "interactions": ["Propofol, volatile agents and benzodiazepines: additive respiratory depression and hypotension; reduce doses", "Beta blockers and calcium-channel blockers: more bradycardia and hypotension"],
        "contra": ["Epidural or intrathecal use (contains glycine)", "Sole agent for induction", "Hypersensitivity to remifentanil or fentanyl analogues"],
        "cautions": ["Plan longer-acting analgesia before stopping", "Older adults: halve starting doses", "Obesity: dose on ideal body weight"],
        "boxed": [OPIOID_BOX, "US class warning: risk with benzodiazepines or other CNS depressants"],
        "admin": ["Reconstitute and dilute to 20 to 250 micrograms/mL; often 50 micrograms/mL in adults", "Give by infusion pump into a fast-flowing line close to the cannula", "Flush or remove the line after stopping to avoid an accidental bolus", "Check concentration and pump units: rates are in micrograms/kg/min"],
        "monitor": ["Continuous ECG, blood pressure, oxygen saturation and end-tidal CO2", "Pain on emergence", "Muscle rigidity after boluses"],
        "refs": ["op_remi_us", "op_remi_uk", "op_padis"],
        "check": ["Paediatric doses from the US label; UK age limits differ by product"],
    },

    # ------------------------------------------------------------------ tramadol
    "tramadol": {
        "summary": "Weak opioid that also blocks serotonin and noradrenaline reuptake. Widely used for postoperative and musculoskeletal pain in India, but lowers the seizure threshold and causes serotonin syndrome, so use cautiously in neuro patients.",
        "adult": [
            {"for": "Moderate to severe acute pain", "routes": [
                {"route": "IV, IM or SC", "lines": ["50 to 100 mg every 4 to 6 hours", "IV slowly over 2 to 3 minutes or by infusion", "Maximum 400 mg daily"]},
                {"route": "Oral immediate release", "lines": ["50 to 100 mg every 4 to 6 hours as needed; maximum 400 mg daily", "Starting at 25 mg daily and titrating improves tolerance"]},
            ]},
            {"for": "Older adults", "routes": [
                {"route": "Any route", "lines": ["Over 75 years: maximum 300 mg daily; consider longer intervals"]},
            ]},
        ],
        "paeds": [
            {"for": "Acute pain (UK SmPC, 1 to 12 years)", "routes": [
                {"route": "IV, IM or SC", "lines": ["1 to 2 mg/kg per dose", "Maximum 8 mg/kg or 400 mg daily, whichever is lower"]},
            ]},
        ],
        "paeds_note": "US label: contraindicated under 12 years and under 18 after tonsillectomy or adenoidectomy, because ultra-rapid CYP2D6 metabolisers can stop breathing. Not for under 1 year.",
        "renal": ["CrCl under 30 mL/min: every 12 hours, maximum 200 mg daily (US)", "Dialysis removes little; avoid extended-release products"],
        "hepatic": ["Cirrhosis: 50 mg every 12 hours (US)", "UK: lengthen the dosing interval"],
        "pregnancy": ["UK SmPC: avoid; crosses the placenta", "Prolonged use causes neonatal withdrawal"],
        "lactation": ["UK SmPC: avoid, or stop breastfeeding during repeated treatment; a single dose usually needs no interruption", "US: not recommended"],
        "moa": "Racemic drug: the parent compound inhibits serotonin and noradrenaline reuptake, and the CYP2D6 metabolite O-desmethyltramadol (M1) is a mu-opioid agonist. Analgesia depends on CYP2D6 activity.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation, dry mouth", "Neurological: dizziness, drowsiness, headache", "Sweating"],
            "serious": ["Seizures, especially above 400 mg daily, in epilepsy, head injury or with other proconvulsants", "Serotonin syndrome", "Respiratory depression, especially in CYP2D6 ultra-rapid metabolisers", "Hyponatraemia (SIADH) and hypoglycaemia", "Dependence and misuse"],
        },
        "interactions": ["SSRIs, SNRIs, tricyclics, triptans, linezolid, MAOIs: serotonin syndrome and seizures", "CYP2D6 inhibitors (fluoxetine, paroxetine, bupropion): less analgesia, more serotonergic toxicity", "Carbamazepine: lowers levels and adds seizure risk; avoid", "Benzodiazepines and other CNS depressants: respiratory depression", "Warfarin: INR may rise", "Ondansetron may reduce its analgesic effect"],
        "contra": ["MAOI use now or within 14 days", "Uncontrolled epilepsy", "Acute intoxication with alcohol, hypnotics, opioids or psychotropics", "Significant respiratory depression; paralytic ileus", "US: under 12 years; under 18 after tonsillectomy or adenoidectomy"],
        "cautions": ["Recent head injury, raised ICP, brain tumour or craniotomy: lowers seizure threshold", "Patients on antidepressants", "In India tramadol is a psychotropic substance under the NDPS Act; watch for misuse"],
        "boxed": [OPIOID_BOX, "US class warning: ultra-rapid CYP2D6 metabolism has caused child deaths", "US class warning: CYP2D6 and CYP3A4 interactions; risk with benzodiazepines; neonatal withdrawal"],
        "admin": ["IV: inject over 2 to 3 minutes or infuse; rapid injection causes nausea", "Give an antiemetic with the first IV doses"],
        "monitor": ["Pain score, sedation and respiratory rate", "Seizures in neurosurgical and epileptic patients", "Sodium and glucose in older adults", "Serotonin syndrome features"],
        "refs": ["op_tramadol_us", "op_tramadol_uk"],
        "check": ["Ondansetron interaction rests on small studies", "Indian NDPS scheduling of tramadol (2018 notification): confirm current status"],
    },

    # ------------------------------------------------------------------ tapentadol
    "tapentadol": {
        "summary": "Oral opioid with added noradrenaline reuptake inhibition, used for moderate to severe acute pain and, as a prolonged-release form, for chronic and neuropathic pain. Less nausea and constipation than equianalgesic oxycodone.",
        "adult": [
            {"for": "Moderate to severe acute pain", "routes": [
                {"route": "Oral immediate release", "lines": ["50 to 100 mg every 4 to 6 hours as needed", "On day 1 a second dose may follow 1 hour after the first", "Maximum 700 mg on day 1, then 600 mg daily"]},
            ]},
            {"for": "Chronic pain including diabetic neuropathic pain", "routes": [
                {"route": "Oral prolonged release", "lines": ["Start 50 mg twice daily, titrate in steps of 50 mg twice daily every 3 days", "Maximum 500 mg daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not recommended in children in the cited label; specialist only.",
        "renal": ["Mild or moderate impairment: no change", "Severe impairment: not recommended"],
        "hepatic": ["Moderate impairment: start 50 mg no more than every 8 hours, maximum 3 doses daily", "Severe impairment: not recommended"],
        "pregnancy": ["Prolonged use causes neonatal opioid withdrawal; avoid unless clearly needed"],
        "lactation": ["It is not recommended during breastfeeding"],
        "moa": "Single molecule that is a mu-opioid agonist and a noradrenaline reuptake inhibitor, adding descending spinal inhibition. No active metabolites; mainly glucuronidated.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation", "Neurological: dizziness, somnolence, headache", "Itch, dry mouth"],
            "serious": ["Respiratory depression", "Seizures in predisposed patients", "Serotonin syndrome with serotonergic drugs", "Dependence, misuse and withdrawal"],
        },
        "interactions": ["MAOIs: contraindicated", "SSRIs, SNRIs, tricyclics, triptans: serotonin syndrome", "Benzodiazepines, gabapentinoids, alcohol: respiratory depression and death", "Alcohol with prolonged-release tablets: risk of faster release"],
        "contra": ["Significant respiratory depression", "Acute or severe asthma in an unmonitored setting", "Paralytic ileus or GI obstruction", "MAOI use now or within 14 days", "Hypersensitivity to tapentadol"],
        "cautions": ["Seizure disorders, head injury or raised ICP", "Older adults", "Misuse potential"],
        "boxed": [OPIOID_BOX, "US class warning: accidental ingestion, neonatal withdrawal and risk with benzodiazepines"],
        "admin": ["Take with or without food", "Swallow prolonged-release tablets whole", "Taper gradually after regular use"],
        "monitor": ["Pain score, sedation and breathing", "Bowel function", "Signs of misuse"],
        "refs": ["op_tapentadol"],
        "check": ["Prolonged-release dosing and 500 mg ceiling: confirm in a current Nucynta ER or Palexia SR label", "Paediatric approval status in the US was not confirmed"],
    },

    # ------------------------------------------------------------------ naloxone
    "naloxone": {
        "summary": "Pure opioid antagonist that reverses opioid-induced respiratory depression and coma within minutes. Its effect is shorter than most opioids, so re-sedation is common and repeat doses or an infusion may be needed.",
        "adult": [
            {"for": "Suspected opioid overdose", "routes": [
                {"route": "IV", "lines": ["0.4 to 2 mg, repeated every 2 to 3 minutes as needed", "If no response after 10 mg, reconsider the diagnosis", "In opioid-dependent patients start lower (for example 0.04 to 0.1 mg) to avoid violent withdrawal"]},
                {"route": "IM or SC", "lines": ["0.4 mg, repeated every 2 to 3 minutes; slower onset"]},
                {"route": "Intranasal", "lines": ["4 mg spray into one nostril; repeat in the other nostril after 2 to 3 minutes if needed"]},
            ]},
            {"for": "Postoperative opioid depression", "routes": [
                {"route": "IV", "lines": ["0.1 to 0.2 mg every 2 to 3 minutes until breathing and alertness are adequate without severe pain", "Further doses may be needed at 1 to 2 hour intervals"]},
            ]},
            {"for": "Re-sedation after long-acting opioids", "routes": [
                {"route": "IV infusion", "lines": ["For example 2 mg in 500 mL (4 micrograms/mL), titrated to response", "A common start is two-thirds of the effective bolus dose per hour"]},
            ]},
        ],
        "paeds": [
            {"for": "Opioid overdose", "routes": [
                {"route": "IV, IM or SC", "lines": ["0.01 mg/kg; if no response give 0.1 mg/kg (US label)"]},
            ]},
            {"for": "Postoperative opioid depression", "routes": [
                {"route": "IV", "lines": ["0.005 to 0.01 mg/kg every 2 to 3 minutes until breathing recovers"]},
            ]},
            {"for": "Neonatal opioid depression", "routes": [
                {"route": "IV, IM or SC", "lines": ["0.01 mg/kg, repeat every 2 to 3 minutes", "Avoid in babies of opioid-dependent mothers: can cause neonatal seizures"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed. Titrate to effect"],
        "hepatic": ["No dose change; clearance may be slower in liver disease"],
        "pregnancy": ["Use when needed to save the mother's life", "Can precipitate fetal withdrawal in opioid-dependent mothers; titrate"],
        "lactation": ["Poorly absorbed orally by the infant; compatible with breastfeeding"],
        "moa": "Competitive antagonist with high affinity at mu, kappa and delta opioid receptors, displacing agonists. Onset IV within 2 minutes; effect lasts about 30 to 90 minutes.",
        "adverse": {
            "common": ["Acute withdrawal: agitation, sweating, vomiting, tachycardia, yawning", "Return of pain after surgery", "Nausea and vomiting"],
            "serious": ["Pulmonary oedema, hypertension, ventricular arrhythmias and cardiac arrest after abrupt reversal", "Seizures, especially after tramadol overdose", "Re-sedation and respiratory arrest when naloxone wears off"],
        },
        "interactions": ["Opioid analgesics: reverses analgesia", "Buprenorphine: high and repeated doses may be needed; reversal may be incomplete", "Tramadol overdose: may increase seizure risk"],
        "contra": ["Hypersensitivity to naloxone"],
        "cautions": ["Opioid dependence: titrate small doses", "Heart disease or cardiotoxic drugs", "Observe for at least 2 hours, longer after long-acting or prolonged-release opioids"],
        "boxed": [],
        "admin": ["Ventilate with bag and mask while waiting for effect", "IV is fastest in hospital; IM or intranasal without access", "Dilute infusions in sodium chloride 0.9% or glucose 5%; use within 24 hours"],
        "monitor": ["Respiratory rate, oxygen saturation and conscious level", "Re-sedation for several hours", "Withdrawal symptoms and pain"],
        "refs": ["op_naloxone"],
        "check": ["Low starting dose in dependence and the two-thirds infusion rule rest on toxicology teaching", "Intranasal 4 mg dose is from the Narcan spray label, not the cited injection label"],
    },

    # ------------------------------------------------------------------ oxycodone
    "oxycodone": {
        "summary": "Oral full mu-opioid agonist available as immediate-release and prolonged-release tablets, about 1.5 to 2 times as potent as oral morphine. Used for severe acute and cancer pain.",
        "adult": [
            {"for": "Severe pain, immediate release", "routes": [
                {"route": "Oral", "lines": ["Opioid-naive: 5 mg every 4 to 6 hours", "Titrate carefully, as often as daily if needed"]},
            ]},
            {"for": "Persistent severe pain, prolonged release", "routes": [
                {"route": "Oral", "lines": ["Opioid-naive: 10 mg every 12 hours (5 mg in some)", "Increase in 25 to 50% steps; not for as-needed use", "Swallow whole; never crush or chew"]},
            ]},
            {"for": "Switching from morphine", "routes": [
                {"route": "Oral", "lines": ["Oral oxycodone 10 mg is about equal to oral morphine 20 mg; a guide only"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "UK products are not recommended under 12 years; US prolonged-release use from 11 years is only in opioid-tolerant patients under specialists.",
        "renal": ["Reduce the starting dose by 50% and titrate (UK)", "Metabolites accumulate; monitor sedation"],
        "hepatic": ["Mild impairment: start at 50% of the usual dose", "UK SmPC contraindicates moderate to severe impairment"],
        "pregnancy": ["Avoid where possible; prolonged use causes neonatal withdrawal", "Use near delivery can depress neonatal breathing"],
        "lactation": ["Passes into milk; UK advises against breastfeeding", "If used, give the lowest dose briefly and watch the infant for sedation"],
        "moa": "Full mu-opioid agonist with some kappa activity, metabolised by CYP3A4 to noroxycodone and by CYP2D6 to oxymorphone. High oral bioavailability (60 to 87%).",
        "adverse": {
            "common": ["Gastrointestinal: constipation, nausea, vomiting", "Neurological: sedation, dizziness, confusion in older people", "Itch, sweating"],
            "serious": ["Respiratory depression", "Fatal overdose if prolonged-release tablets are crushed or chewed", "Dependence, addiction and misuse", "Hypotension"],
        },
        "interactions": ["CYP3A4 inhibitors (clarithromycin, azoles, ritonavir): higher levels and fatal respiratory depression", "CYP3A4 inducers (rifampicin, carbamazepine, phenytoin): loss of analgesia; stopping them raises levels", "Benzodiazepines, gabapentinoids, alcohol: profound sedation and death", "Serotonergic drugs: serotonin syndrome reported", "MAOIs: avoid"],
        "contra": ["Severe respiratory depression or hypercapnia", "Paralytic ileus, acute abdomen, delayed gastric emptying", "Severe COPD, cor pulmonale, severe asthma", "Moderate to severe hepatic impairment (UK)", "Hypersensitivity"],
        "cautions": ["Head injury or raised ICP", "Older and frail patients", "History of substance misuse"],
        "boxed": [OPIOID_BOX, "US class warning: accidental ingestion, neonatal withdrawal, CYP3A4 interactions and benzodiazepines", "Swallow prolonged-release tablets whole: crushing can release a fatal dose"],
        "admin": ["Prescribe by brand and release form", "Give a laxative regularly", "Taper gradually after regular use"],
        "monitor": ["Pain, sedation and respiratory rate", "Bowel function", "Signs of misuse or diversion"],
        "refs": ["pn_oxynorm_uk", "pn_oxycontin_uk", "pn_oxycontin_us", "pn_cdc2022"],
        "check": ["Breastfeeding advice in the UK SmPC: confirm wording"],
    },

    # ------------------------------------------------------------------ hydromorphone
    "hydromorphone": {
        "summary": "High-potency full mu-opioid agonist, roughly 5 times as potent as morphine by mouth and more by injection. Useful in opioid tolerance; mix-ups with morphine cause serious overdoses.",
        "adult": [
            {"for": "Acute pain", "routes": [
                {"route": "IV", "lines": ["0.2 to 1 mg every 2 to 3 hours, injected slowly over 2 to 3 minutes", "Start at 0.2 mg in opioid-naive, older or frail patients"]},
                {"route": "SC or IM", "lines": ["1 to 2 mg every 2 to 3 hours as needed"]},
            ]},
            {"for": "Severe pain, oral immediate release", "routes": [
                {"route": "Oral", "lines": ["1.3 mg every 4 hours, increased as needed (UK)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "UK capsules are not for children under 12 years; US injection safety in children is not established. Specialist use only.",
        "renal": ["Start at one-quarter to one-half of the usual dose and titrate", "Metabolite (H3G) can accumulate and cause neuroexcitation"],
        "hepatic": ["Start at one-quarter to one-half of the usual dose", "UK oral product: contraindicated in hepatic impairment"],
        "pregnancy": ["Prolonged use causes neonatal withdrawal; avoid near delivery"],
        "lactation": ["Passes into milk; not recommended during breastfeeding"],
        "moa": "Semi-synthetic hydrogenated ketone of morphine and full mu-opioid agonist, glucuronidated to hydromorphone-3-glucuronide without active opioid metabolites.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation", "Neurological: sedation, dizziness", "Itch, sweating"],
            "serious": ["Respiratory depression", "Hypotension", "Myoclonus or neurotoxicity from metabolite accumulation in kidney failure", "Dependence and misuse"],
        },
        "interactions": ["Benzodiazepines, gabapentinoids and other CNS depressants: profound sedation and death", "MAOIs: contraindicated (UK)", "Mixed agonist-antagonists: withdrawal", "Serotonergic drugs: serotonin syndrome reported"],
        "contra": ["Significant respiratory depression", "Paralytic ileus or GI obstruction", "Acute or severe asthma unmonitored", "Coma (UK)", "Hepatic impairment (UK oral)", "MAOI use within 2 weeks (UK)", "Sulfite hypersensitivity (US injection)"],
        "cautions": ["Head injury and raised ICP", "Older adults", "High-potency injections only in opioid-tolerant patients"],
        "boxed": [OPIOID_BOX, "US class warning: medication errors with high-potency formulations; confirm the concentration", "US class warning: benzodiazepines and neonatal withdrawal"],
        "admin": ["Check the strength before every dose; never substitute mg for mg with morphine", "IV slowly over 2 to 3 minutes", "Keep naloxone available"],
        "monitor": ["Respiratory rate, sedation and oxygen saturation", "Pain score", "Myoclonus in kidney impairment"],
        "refs": ["pn_dilaudid_us", "pn_palladone_uk"],
        "check": ["Not widely available in India: confirm local availability"],
    },

    # ------------------------------------------------------------------ buprenorphine
    "buprenorphine": {
        "summary": "Partial mu-opioid agonist with a ceiling on respiratory depression. Used as a 7-day patch for chronic pain and sublingually for opioid use disorder. Its strong receptor binding blunts other opioids and naloxone.",
        "adult": [
            {"for": "Chronic pain, 7-day transdermal patch", "routes": [
                {"route": "Transdermal", "lines": ["Opioid-naive: 5 micrograms/hour, worn for 7 days", "From under 30 mg oral morphine daily: 5 micrograms/hour; from 30 to 80 mg: taper, then 10 micrograms/hour (US)", "Adjust no sooner than every 3 days", "Maximum 20 micrograms/hour (US, QTc); 40 micrograms/hour as two patches (UK)"]},
            ]},
            {"for": "Opioid use disorder", "routes": [
                {"route": "Sublingual", "lines": ["Specialist initiation once withdrawal has begun, then titrate to a daily maintenance dose", "In India, offered through government opioid substitution therapy centres"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Patches are not recommended under 18 years.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Mild to moderate impairment: no change; monitor", "Severe impairment: use with caution, if at all", "CYP3A4 metabolism; can raise liver enzymes"],
        "pregnancy": ["Prolonged use causes neonatal withdrawal, often milder than with methadone", "Sublingual buprenorphine is a standard choice for opioid use disorder in pregnancy"],
        "lactation": ["Passes into milk in small amounts with poor oral absorption", "UK patch SmPC advises against breastfeeding; in opioid use disorder breastfeeding is usually encouraged"],
        "moa": "High-affinity partial mu agonist and kappa antagonist with slow dissociation from the receptor. Gives analgesia with a ceiling on respiratory depression and blocks full agonists.",
        "adverse": {
            "common": ["Skin: patch-site itch and redness", "Gastrointestinal: nausea, constipation", "Neurological: dizziness, somnolence, headache"],
            "serious": ["Respiratory depression, mainly with benzodiazepines, alcohol or in the opioid-naive", "QTc prolongation above 20 micrograms/hour (US)", "Precipitated withdrawal if started in patients on full agonists", "Hepatitis (rare)"],
        },
        "interactions": ["CYP3A4 inhibitors raise and inducers lower levels", "Benzodiazepines, gabapentinoids and alcohol: respiratory depression and death", "Full agonists: competition at the receptor; extra opioid may work less well", "QT-prolonging drugs: additive risk", "Naloxone: larger, repeated doses may be needed"],
        "contra": ["Significant respiratory depression", "Paralytic ileus or GI obstruction", "Acute or severe asthma unmonitored", "UK patch: opioid dependence treatment, myasthenia gravis, delirium tremens, MAOIs within 2 weeks", "Hypersensitivity"],
        "cautions": ["Fever or external heat increase absorption from the patch", "Head injury and raised ICP", "Long QT"],
        "boxed": [OPIOID_BOX, "US class warning: accidental exposure, neonatal withdrawal and risk with benzodiazepines"],
        "admin": ["Apply to clean, hairless skin on the upper arm, upper chest, upper back or side of chest", "Rotate sites; do not reuse a site for 3 to 4 weeks", "Avoid heat pads and hot baths over the patch", "Fold used patches sticky side in before disposal"],
        "monitor": ["Pain, sedation and breathing after starting or increasing", "Patch site", "ECG if at risk of QT prolongation"],
        "refs": ["pn_butrans_us", "pn_butrans_uk", "pn_cdc2022"],
        "check": ["Sublingual dosing for opioid use disorder is not covered by the cited patch labels", "Indian opioid substitution therapy programme details: confirm with NACO or MoHFW"],
    },

    # ------------------------------------------------------------------ codeine
    "codeine": {
        "summary": "Weak opioid prodrug converted to morphine by CYP2D6, so effect varies widely between people. Used briefly for mild to moderate pain; ultra-rapid metabolisers can develop fatal respiratory depression.",
        "adult": [
            {"for": "Acute mild to moderate pain", "routes": [
                {"route": "Oral", "lines": ["30 to 60 mg up to every 6 hours (UK); maximum 240 mg daily", "Limit treatment to 3 days where possible", "US label allows 15 to 60 mg every 4 hours, maximum 360 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Acute moderate pain (12 to 18 years, UK)", "routes": [
                {"route": "Oral", "lines": ["30 to 60 mg every 6 hours as needed; maximum 240 mg daily", "Only when paracetamol or ibuprofen are not enough; limit to 3 days"]},
            ]},
        ],
        "paeds_note": "Contraindicated under 12 years and under 18 after tonsillectomy or adenoidectomy.",
        "renal": ["Avoid or reduce the dose; morphine metabolites accumulate"],
        "hepatic": ["Avoid or reduce the dose", "Start lower or at longer intervals (US)"],
        "pregnancy": ["Avoid regular use, especially near term (neonatal withdrawal and respiratory depression)"],
        "lactation": ["UK: contraindicated during breastfeeding", "Infant deaths occurred with maternal ultra-rapid metabolism"],
        "moa": "Prodrug: about 5 to 10% is O-demethylated by CYP2D6 to morphine, which provides most of the analgesia. Poor metabolisers get little effect; ultra-rapid metabolisers get high morphine levels.",
        "adverse": {
            "common": ["Gastrointestinal: constipation, nausea, vomiting", "Neurological: drowsiness, dizziness"],
            "serious": ["Respiratory depression, particularly in ultra-rapid metabolisers and children", "Medication-overuse headache with frequent use", "Dependence and misuse"],
        },
        "interactions": ["CYP2D6 inhibitors (fluoxetine, paroxetine, bupropion): less analgesia; stopping them raises morphine", "CYP3A4 inhibitors: more codeine shunted to morphine; risk of fatal respiratory depression", "Benzodiazepines and other CNS depressants: respiratory depression", "Other opioids: additive effects"],
        "contra": ["Children under 12 years", "Under 18 after tonsillectomy or adenoidectomy", "Known CYP2D6 ultra-rapid metabolisers", "Breastfeeding (UK)", "Significant respiratory depression; paralytic ileus"],
        "cautions": ["Head injury or raised ICP", "Older adults: lower doses", "Migraine and chronic headache: avoid regular use"],
        "boxed": [OPIOID_BOX, "US class warning: ultra-rapid CYP2D6 metabolism has caused child deaths", "US class warning: CYP interactions, benzodiazepines and neonatal withdrawal"],
        "admin": ["Take with food or milk if nausea", "Give a laxative if used for more than a few days"],
        "monitor": ["Pain relief (poor metabolisers may get none)", "Sedation and breathing", "Frequency of use in headache patients"],
        "refs": ["pn_codeine_uk", "pn_codeine_us", "pn_cdc2022"],
        "check": ["UK 12 to 18 year dosing: confirm in the current codeine SmPC section 4.2"],
    },
}
