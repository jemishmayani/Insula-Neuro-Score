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

OPIOID_BOX = "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression."
BENZO_OPIOID = "Taken with an opioid, a benzodiazepine can cause profound sedation, respiratory depression, coma and death (US class warning)."
BENZO_ABUSE = "Benzodiazepines can lead to abuse, misuse and addiction. Dependence develops, and stopping suddenly can cause life-threatening withdrawal (US class warning)."

DETAIL = {
    # ------------------------------------------------------------------ cenobamate
    "cenobamate": {
        "summary": "Cenobamate is a newer oral add-on medicine for drug-resistant focal seizures in adults. It is highly effective, but the dose must be raised slowly every two weeks, because DRESS occurred with faster schedules.",
        "adult": [
            {"for": "Focal-onset seizures, add-on (adults)", "routes": [
                {"route": "Oral, once daily", "lines": ["12.5 mg daily for weeks 1 and 2", "25 mg for weeks 3 and 4, then 50 mg for weeks 5 and 6", "100 mg for weeks 7 and 8, 150 mg for weeks 9 and 10", "Target 200 mg once daily from week 11", "If needed, raise by 50 mg every 2 weeks to a maximum of 400 mg daily"]},
                {"route": "Crushed tablet or nasogastric tube", "lines": ["Tablets can be crushed, mixed with about 25 mL water and swallowed or given down an NG tube (US label)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not licensed under 18 years. Safety and efficacy in children are not established.",
        "renal": [
            "In mild to severe impairment use it with caution and consider a lower dose.",
            "The UK product information suggests a maximum of 300 mg daily in kidney impairment.",
            "It is not recommended in end-stage kidney disease on dialysis.",
        ],
        "hepatic": [
            "In mild or moderate impairment (Child-Pugh A or B) give no more than 200 mg daily, and consider less.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Animal data suggest possible harm to the fetus, and there are no adequate human data.",
            "It is not recommended in women who could become pregnant unless they use effective contraception.",
            "Enrol an exposed pregnancy in an antiseizure drug pregnancy registry.",
        ],
        "lactation": [
            "There are no human milk data, but it passes into milk in animals.",
            "Weigh the benefit of breastfeeding against the need for treatment, and watch the infant for sleepiness.",
        ],
        "moa": "It reduces the persistent (late) sodium current that sustains repetitive firing. It also enhances GABA-A receptors at a site separate from that of the benzodiazepines.",
        "adverse": {
            "common": [
                "Sleepiness and fatigue are common and depend on the dose. Dizziness, headache and unsteady gait also occur.",
                "Vision may be double or blurred.",
                "Nausea and constipation may occur.",
            ],
            "serious": [
                "DRESS or multi-organ hypersensitivity can occur, mainly when the dose is raised fast.",
                "It shortens the QT interval as the dose rises.",
                "Suicidal thoughts or behaviour can occur.",
                "Liver enzymes can rise.",
            ],
        },
        "interactions": [
            "It raises the phenytoin level. Lower phenytoin gradually, by up to 50%, during titration.",
            "It raises phenobarbital and the active metabolite of clobazam, so consider lowering their doses.",
            "It lowers lamotrigine and carbamazepine levels, so their doses may need to rise.",
            "Hormonal contraceptives may fail. Add a non-hormonal method.",
            "Levels of CYP3A4 and CYP2B6 substrates fall, and those of CYP2C19 substrates rise.",
            "Alcohol and other CNS depressants add to the sedation.",
            "Take care with other drugs that shorten the QT interval.",
        ],
        "contra": [
            "Do not give it in familial short QT syndrome.",
            "Do not give it to a patient with hypersensitivity to cenobamate.",
        ],
        "cautions": [
            "Never speed up the titration.",
            "Advise against driving until its effect is known.",
            "Stop it at once if a rash comes with fever, swollen lymph nodes or organ involvement.",
        ],
        "boxed": [],
        "admin": [
            "Take it once daily at the same time, with or without food.",
            "Taper it over at least 2 weeks when stopping.",
        ],
        "monitor": [
            "Watch for rash and fever, and check liver tests, during titration.",
            "Record an ECG if the patient takes other drugs that shorten the QT interval.",
            "Check phenytoin, phenobarbital and clobazam levels when starting it.",
            "Ask about mood and suicidal thoughts.",
        ],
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
        "paeds_note": "US label: efficacy in paediatric status epilepticus not established. Guideline dosing is shown.",
        "renal": [
            "No change is needed for single doses.",
            "The label does not recommend it in kidney failure.",
            "Propylene glycol and polyethylene glycol in the vehicle can accumulate with repeated doses or infusions.",
        ],
        "hepatic": [
            "It is cleared by glucuronidation, with no CYP metabolism and no active metabolite, so it is often preferred in liver disease.",
            "Use lower doses in severe impairment. The label advises against its use in hepatic failure.",
            "It can bring on hepatic encephalopathy.",
        ],
        "pregnancy": [
            "Use late in pregnancy can cause sedation, floppiness and withdrawal in the newborn.",
            "The injection is not recommended in labour, but status epilepticus in pregnancy should still be treated.",
        ],
        "lactation": [
            "It passes into milk.",
            "Single doses are compatible with breastfeeding. With repeated doses, watch the infant for sedation and poor feeding.",
        ],
        "moa": "It enhances the action of GABA at GABA-A receptors, so the chloride channel opens more often and neurons are harder to excite. It is less fat-soluble than diazepam, which keeps it in the brain longer.",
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
        "pregnancy": [
            "It crosses the placenta and is not recommended for obstetric sedation.",
            "Exposure late in pregnancy can cause sedation and withdrawal in the newborn.",
            "Treat status epilepticus in pregnancy without delay.",
        ],
        "lactation": [
            "It passes into milk in small amounts.",
            "After a single dose, breastfeeding can usually resume once the mother is alert. Take care with repeated doses.",
        ],
        "moa": "It enhances the action of GABA at GABA-A receptors. It is water-soluble at the acidic pH of the vial and fat-soluble at body pH, so muscle and mucosa absorb it well and it enters the brain quickly.",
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
        "boxed": [
            "The US label says to give it only where breathing and circulation are continuously monitored and resuscitation is possible.",
            "Taken with an opioid, a benzodiazepine can cause profound sedation, respiratory depression, coma and death (US class warning).",
            "In neonates avoid rapid IV injection, which can cause severe hypotension and seizures.",
        ],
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
        "renal": [
            "Its active metabolites leave through the kidney, so use caution and lower the repeated doses.",
            "Propylene glycol in the injection can accumulate in kidney impairment.",
        ],
        "hepatic": [
            "It is metabolised by CYP2C19 and CYP3A4, and its half-life rises sharply in cirrhosis.",
            "Reduce the dose, and avoid it in severe impairment, where it can bring on encephalopathy.",
        ],
        "pregnancy": [
            "Use late in pregnancy can cause low tone, hypothermia, sedation and withdrawal in the newborn.",
            "Treat status epilepticus in pregnancy without delay.",
        ],
        "lactation": [
            "It passes into milk, and its long half-life lets it build up in the infant.",
            "The US label advises against breastfeeding during treatment. Single doses are less of a concern.",
        ],
        "moa": "It enhances the action of GABA at GABA-A receptors. It is very fat-soluble, so it enters the brain fast and then moves into fat, which ends the clinical effect within about 30 minutes despite a half-life of 20 to 100 hours.",
        "adverse": {
            "common": [
                "Drowsiness, ataxia and amnesia are common.",
                "IV injection can cause pain and thrombophlebitis.",
                "Muscles may feel weak.",
            ],
            "serious": [
                "Respiratory depression and apnoea can occur.",
                "Blood pressure can fall.",
                "Its metabolite desmethyldiazepam accumulates in older adults and in liver disease, and prolongs sedation.",
                "Dependence develops with long use, and stopping can cause withdrawal seizures.",
            ],
        },
        "interactions": [
            "Opioids and other sedatives add to respiratory depression.",
            "CYP2C19 or CYP3A4 inhibitors such as omeprazole, fluconazole and fluvoxamine raise its level.",
            "Enzyme inducers such as rifampicin, carbamazepine and phenytoin lower its level.",
            "Valproate displaces it from protein and raises its free level.",
            "Alcohol adds to CNS depression.",
        ],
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
        "admin": [
            "Inject it undiluted into a large vein, no faster than 5 mg (1 mL) per minute.",
            "Do not mix or dilute it with other drugs or fluids, because it precipitates.",
            "Avoid small hand veins, and never inject it into an artery.",
            "IM absorption is slow and erratic, so prefer the IV or rectal route.",
            "It adsorbs to PVC tubing, so avoid prolonged infusions through PVC.",
        ],
        "monitor": [
            "Watch the airway, breathing and oxygen saturation.",
            "Check blood pressure.",
            "Watch for seizures returning after 20 to 30 minutes.",
        ],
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
        "paeds_note": "It is not licensed for prolonged ICU sedation in children: higher mortality and PRIS were reported. Fentanyl with propofol can cause marked bradycardia in children.",
        "renal": [
            "No dose change is needed.",
            "Some products contain EDTA, which at high doses rarely damages the renal tubules. Check the urine in patients at risk.",
        ],
        "hepatic": [
            "No dose change is needed. Titrate to effect.",
            "Long-term use in liver failure has not been studied.",
        ],
        "pregnancy": [
            "It crosses the placenta and can depress the newborn.",
            "Human data show no signal of birth defects, and it is safe for anaesthesia that is indicated.",
        ],
        "lactation": [
            "Small amounts pass into milk, with no reported harm.",
            "Breastfeeding can resume once the mother is awake.",
        ],
        "moa": "It strengthens chloride currents through GABA-A receptors. It lowers the cerebral metabolic rate, and cerebral blood flow and ICP fall with it. At anaesthetic doses it stops seizures.",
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
        "check": ["PRIS threshold: US label cites over 5 mg/kg/h for over 48 hours. Many protocols use 4 mg/kg/h", "Valproate interaction and lidocaine for injection pain rest on general teaching"],
    },

    # ------------------------------------------------------------------ pentobarbital
    "pentobarbital": {
        "summary": "Pentobarbital is a barbiturate given by infusion to induce burst suppression in refractory status epilepticus and refractory raised ICP. It is effective, but causes marked hypotension and very prolonged sedation. It is often unavailable in India, where thiopental is used.",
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
        "renal": [
            "The label advises a lower dose in kidney impairment.",
        ],
        "hepatic": [
            "Reduce the dose and start low in liver disease.",
            "Do not give it when there are signs of impending hepatic coma.",
        ],
        "pregnancy": [
            "Barbiturates can harm the fetus and cause withdrawal and respiratory depression in the newborn.",
            "Use it only for life-threatening indications.",
        ],
        "lactation": [
            "Small amounts pass into milk, so use caution.",
        ],
        "moa": "It keeps the GABA-A channel open for longer and at high doses opens it directly. It suppresses EEG activity and the cerebral metabolic rate as the dose rises, which lowers cerebral blood flow and ICP.",
        "adverse": {
            "common": [
                "Blood pressure often falls enough to need vasopressors.",
                "Ileus and feed intolerance are common.",
                "Body temperature may fall.",
            ],
            "serious": [
                "Myocardial depression and cardiovascular collapse can occur.",
                "Immunity is suppressed, and pneumonia can follow.",
                "Coma can last very long after it is stopped, which delays brain-death testing and prognosis.",
                "Leakage outside the vein or injection into an artery can cause tissue necrosis or gangrene.",
                "Liver dysfunction and hypokalaemia can occur.",
            ],
        },
        "interactions": [
            "It is a potent enzyme inducer. It lowers warfarin, corticosteroids, doxycycline, hormonal contraceptives and many antiseizure drugs.",
            "Valproate slows the metabolism of barbiturates.",
            "Phenytoin levels change unpredictably.",
            "Alcohol and other CNS depressants add to its effect.",
            "MAO inhibitors prolong the effect of barbiturates.",
        ],
        "contra": [
            "Do not give it in current or past porphyria.",
            "Do not give it after hypersensitivity to a barbiturate.",
        ],
        "cautions": [
            "The patient needs intubation, ventilation, an arterial line and vasopressor support.",
            "Correct shock and hypovolaemia first.",
        ],
        "boxed": [],
        "admin": [
            "It is highly alkaline, so give it into a large or central vein.",
            "Inject it no faster than 50 mg/min.",
            "Stop at once if the patient reports limb pain during the injection.",
            "Do not use it if a precipitate is visible.",
        ],
        "monitor": [
            "Monitor the EEG continuously, aiming for burst suppression.",
            "Monitor invasive blood pressure, CPP and ICP.",
            "Check temperature, infection markers and bowel function.",
            "Check serum levels where available.",
        ],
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
        "renal": [
            "No dose change is needed. Severe kidney impairment does not alter its pharmacokinetics.",
        ],
        "hepatic": [
            "Clearance falls as liver disease worsens, by about half in severe impairment, so consider a lower dose.",
        ],
        "pregnancy": [
            "Human data are limited, and it crosses the placenta.",
            "Use it only if the benefit justifies the risk.",
        ],
        "lactation": [
            "Small amounts pass into milk, and data are limited.",
            "Watch the infant if the mother breastfeeds during a continued infusion.",
        ],
        "moa": "It activates central alpha-2A receptors in the locus coeruleus, which reduces noradrenergic output and gives sleep-like, rousable sedation with mild analgesia. Its peripheral alpha-2 effects lower heart rate and blood pressure.",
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
        "check": ["Awake craniotomy dosing varies by centre. No labelled regimen"],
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
        "hepatic": [
            "The liver metabolises it (CYP2B6 and CYP3A4), so use caution and titrate.",
            "Repeated or long-term use can cause cholestatic liver injury.",
        ],
        "pregnancy": [
            "Human data are limited.",
            "Repeated or prolonged anaesthetic exposure in the third trimester may affect fetal brain development (FDA class warning).",
        ],
        "lactation": [
            "There are no adequate data. Breastfeeding can usually resume once the mother has recovered from anaesthesia.",
        ],
        "moa": "It is a non-competitive NMDA receptor antagonist that gives dissociative anaesthesia and strong analgesia. It indirectly stimulates the sympathetic system, which raises heart rate and blood pressure. When catecholamines are depleted, its direct depression of the heart shows instead.",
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
        "summary": "Etomidate is a short-acting IV hypnotic that keeps blood pressure very stable. It is used for induction and rapid sequence intubation when blood pressure must be protected, including in head injury. A single dose suppresses adrenal steroid synthesis for hours.",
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
        "renal": [
            "There is no set adjustment. Protein binding falls in uraemia and may raise the free drug, so titrate the dose.",
        ],
        "hepatic": [
            "Cirrhosis prolongs its half-life, so recovery may be slower.",
        ],
        "pregnancy": [
            "Human data are limited. Use it if the benefit justifies the risk.",
        ],
        "lactation": [
            "It is not known whether it passes into milk. Breastfeeding can usually resume after recovery.",
        ],
        "moa": "It is an imidazole hypnotic that enhances GABA-A receptor function and has no analgesic effect. It lowers cerebral blood flow and oxygen use and moderately lowers ICP, with little change in cardiac output or blood pressure.",
        "adverse": {
            "common": [
                "Myoclonus and involuntary movements occur in about a third of patients.",
                "The injection may be painful.",
                "Nausea and vomiting may follow surgery.",
            ],
            "serious": [
                "Cortisol and aldosterone fall for about 6 to 8 hours after one dose, because it suppresses the adrenal glands.",
                "Apnoea, hypoventilation or laryngospasm can occur.",
                "Seizure-like activity can occur in patients with epilepsy.",
            ],
        },
        "interactions": [
            "Opioids, benzodiazepines and other sedatives add to sedation and apnoea.",
            "Antihypertensives and other anaesthetics add to hypotension.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to etomidate.",
        ],
        "cautions": [
            "In septic shock or adrenal insufficiency weigh its effect on the adrenal glands, and consider steroid cover.",
            "Never use it as a long-term infusion.",
            "In a patient with epilepsy the myoclonus can be mistaken for seizures.",
        ],
        "boxed": [],
        "admin": [
            "Give it into a large vein over 30 to 60 seconds.",
            "It comes as 2 mg/mL in propylene glycol, or as a lipid emulsion that hurts less on injection.",
            "An opioid or a benzodiazepine before induction reduces the myoclonus.",
        ],
        "monitor": [
            "Watch blood pressure and heart rate.",
            "Watch the airway and oxygen saturation.",
            "Consider adrenal insufficiency if shock persists after a dose.",
        ],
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
        "renal": [
            "Use caution, and reduce doses in severe kidney disease.",
        ],
        "hepatic": [
            "Reduce the dose, because the liver does most of the metabolism.",
        ],
        "pregnancy": [
            "It has been used in pregnancy without harm. Use it when the benefit outweighs the risk.",
            "It crosses the placenta and may depress the newborn.",
        ],
        "lactation": [
            "It passes into milk.",
            "Express milk before induction, or suspend breastfeeding for at least 12 hours after it.",
        ],
        "moa": "It is a barbiturate that keeps the GABA-A channel open for longer. It is very fat-soluble, so it reaches the brain in one arm-brain time and then redistributes. It lowers the cerebral metabolic rate, blood flow and ICP.",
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
        "check": ["Thiopental infusion dosing for barbiturate coma varies by unit. Not in the SmPC", "Indian availability of thiopental brands: confirm current supply"],
    },

    # ------------------------------------------------------------------ sevoflurane
    "sevoflurane": {
        "summary": "Sevoflurane is a sweet-smelling, non-irritant volatile anaesthetic. It is the agent of choice for gas induction in children and is widely used for maintenance. Below 1 MAC it dilates cerebral vessels less than the other volatile agents.",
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
        "renal": [
            "Use it with caution in kidney impairment, because of exposure to compound A and fluoride.",
            "Avoid low fresh gas flows in kidney disease.",
        ],
        "hepatic": [
            "No dose change is needed. Hepatitis after surgery is a rare report with halogenated agents.",
        ],
        "pregnancy": [
            "It relaxes the uterus, and at high concentrations can increase bleeding at caesarean section.",
            "The FDA warns that repeated or long exposure in the third trimester may affect fetal brain development.",
        ],
        "lactation": [
            "Very little reaches the infant, and breastfeeding can resume once the mother is awake.",
        ],
        "moa": "It enhances GABA-A and glycine receptors and inhibits NMDA and some potassium channels. It lowers the cerebral metabolic rate. At or below 1 MAC, autoregulation and the response to CO2 are largely preserved.",
        "adverse": {
            "common": [
                "Hypotension and bradycardia occur as the dose rises.",
                "Nausea, vomiting and shivering may follow surgery.",
                "Patients, especially children, may be agitated on waking.",
                "Cough may occur.",
            ],
            "serious": [
                "It can trigger malignant hyperthermia in susceptible patients.",
                "Hyperkalaemia and arrhythmia can occur in children with neuromuscular disease.",
                "QT prolongation and torsades are rare.",
                "High concentrations can cause epileptiform EEG activity and seizure-like movements.",
                "ICP can rise at high concentrations.",
            ],
        },
        "interactions": [
            "Opioids, benzodiazepines and nitrous oxide lower its MAC.",
            "It strengthens the effect of non-depolarising neuromuscular blockers.",
            "Adrenaline can cause arrhythmias with it, though less than with halothane.",
            "Other drugs that prolong the QT interval add to the risk.",
            "Dried-out CO2 absorbents produce heat and compound A.",
        ],
        "contra": [
            "Do not give it to a patient with known or suspected susceptibility to malignant hyperthermia.",
            "Do not give it after hypersensitivity to sevoflurane or another halogenated agent.",
        ],
        "cautions": [
            "When ICP is raised, give it with hyperventilation and other measures that lower ICP.",
            "Take care in long QT syndrome.",
            "In epilepsy avoid high concentrations together with hyperventilation.",
            "Dantrolene must be available.",
        ],
        "boxed": [],
        "admin": [
            "Use a calibrated vaporiser made for sevoflurane.",
            "Replace CO2 absorbent that has dried out.",
            "Scavenge the waste gas.",
        ],
        "monitor": [
            "Monitor the end-tidal agent and MAC.",
            "Monitor blood pressure, ECG, end-tidal CO2 and temperature.",
            "Watch for malignant hyperthermia. The signs are a rising end-tidal CO2, tachycardia and rigidity.",
        ],
        "refs": ["ga_ultane", "ga_sevo_uk", "ga_matta1999", "p3_hopkins2021"],
        "check": ["Age-specific MAC values quoted from the label table: verify the current version"],
    },

    # ------------------------------------------------------------------ isoflurane
    "isoflurane": {
        "summary": "Isoflurane is an inexpensive volatile anaesthetic for maintenance, and is widely used in Indian theatres. It is pungent, so induction is usually IV. Above about 1 MAC it dilates cerebral vessels and can raise ICP.",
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
        "renal": [
            "No dose change is needed, because little of it is metabolised to fluoride.",
        ],
        "hepatic": [
            "It is contraindicated after unexplained hepatitis with a previous halogenated anaesthetic.",
            "Otherwise no dose change is needed.",
        ],
        "pregnancy": [
            "It relaxes the uterus at higher concentrations.",
            "The FDA warns about repeated or long anaesthetic exposure in the third trimester.",
        ],
        "lactation": ["Very little enters milk, and breastfeeding can resume once the mother is awake"],
        "moa": "It enhances GABA-A and glycine receptor function and inhibits excitatory channels. It lowers the cerebral metabolic rate. Cerebral vasodilation increases above about 1 MAC.",
        "adverse": {
            "common": [
                "Vasodilation causes hypotension and a reflex tachycardia.",
                "Breathing is depressed as the dose rises, and the airway is irritated at induction.",
                "Shivering, nausea, vomiting and delirium may occur on waking.",
            ],
            "serious": [
                "It can trigger malignant hyperthermia in susceptible patients.",
                "Hepatitis after surgery is rare and occasionally fatal.",
                "Hyperkalaemia can occur in children with neuromuscular disease.",
                "The QT interval may lengthen.",
                "ICP can rise at high concentrations.",
            ],
        },
        "interactions": [
            "It strengthens the effect of neuromuscular blockers.",
            "Nitrous oxide, opioids and benzodiazepines lower its MAC.",
            "Calcium-channel blockers can cause marked hypotension with it, and the effects of beta blockers are exaggerated.",
            "It sensitises the heart to adrenaline.",
        ],
        "contra": [
            "Do not give it to a patient with known or suspected susceptibility to malignant hyperthermia.",
            "Do not give it after sensitivity to isoflurane or another halogenated agent.",
            "Do not give it after hepatitis or unexplained liver dysfunction with a previous halogenated anaesthetic.",
        ],
        "cautions": [
            "Take care when intracranial pressure is raised.",
            "Avoid tachycardia in coronary disease.",
            "Dantrolene must be available.",
        ],
        "boxed": [],
        "admin": [
            "Use a calibrated vaporiser made for isoflurane.",
            "Scavenge the waste gas.",
        ],
        "monitor": [
            "Monitor the end-tidal agent and MAC.",
            "Monitor blood pressure, ECG, end-tidal CO2 and temperature.",
        ],
        "refs": ["r3a_forane", "p3_hopkins2021"],
        "check": ["Age-specific MAC values: verify against the current Forane label table"],
    },

    # ------------------------------------------------------------------ desflurane
    "desflurane": {
        "summary": "Desflurane is the least soluble of the volatile anaesthetics, so patients wake fastest from it. This is useful in obese patients and long cases. It is pungent, so it is not used for mask induction in children. It has a very high climate impact.",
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
        "hepatic": [
            "Avoid it after unexplained liver dysfunction with a previous halogenated anaesthetic.",
        ],
        "pregnancy": [
            "It relaxes the uterus at higher concentrations.",
            "The FDA warns about repeated or long anaesthetic exposure in the third trimester.",
        ],
        "lactation": ["Very little enters milk, and breastfeeding can resume once the mother is awake"],
        "moa": "It is a volatile ether that acts on GABA-A, glycine and NMDA receptors. Its very low blood solubility gives fast onset and offset. It dilates cerebral vessels and raises CSF pressure as the dose rises.",
        "adverse": {
            "common": [
                "Used by mask, it causes cough, breath holding and laryngospasm.",
                "Nausea and vomiting may follow surgery.",
                "A rapid rise in concentration causes tachycardia and hypertension.",
            ],
            "serious": [
                "It can trigger malignant hyperthermia.",
                "Hyperkalaemia can occur in children with neuromuscular disease.",
                "CSF pressure can rise.",
                "QT prolongation and torsades have been reported.",
                "Dry CO2 absorbent can produce carbon monoxide.",
            ],
        },
        "interactions": [
            "Opioids and benzodiazepines lower its MAC.",
            "Nitrous oxide lowers its MAC.",
            "Neuromuscular blockers are needed in lower doses.",
        ],
        "contra": [
            "Do not give it to a patient with known or suspected susceptibility to malignant hyperthermia.",
            "Do not use it to induce anaesthesia in children.",
            "Do not give it after sensitivity to a halogenated agent.",
            "Do not give it after unexplained liver dysfunction with a previous halogenated anaesthetic.",
        ],
        "cautions": [
            "Avoid tachycardia in coronary disease.",
            "Take care when intracranial pressure is raised.",
            "Dantrolene must be available.",
        ],
        "boxed": [],
        "admin": [
            "It needs a heated, pressurised desflurane vaporiser.",
            "Use fresh CO2 absorbent.",
            "Use low fresh gas flows and scavenging to limit release into the environment.",
        ],
        "monitor": [
            "Monitor the end-tidal agent and MAC.",
            "Watch heart rate and blood pressure while the concentration changes.",
            "Monitor end-tidal CO2 and temperature.",
        ],
        "refs": ["r3a_suprane", "p3_hopkins2021"],
        "check": ["Age-specific MAC values: verify against the current Suprane label", "Environmental phase-out policies differ by country. India has no national restriction confirmed"],
    },

    # ------------------------------------------------------------------ nitrous oxide
    "nitrous-oxide": {
        "summary": "Nitrous oxide is an inhaled gas with an analgesic and a weak anaesthetic effect. It is used as a carrier in general anaesthesia and as 50% Entonox for short procedures. It expands air spaces and raises cerebral blood flow, so avoid it in pneumocephalus.",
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
        "renal": [
            "No dose change is needed, because the lungs remove it unchanged.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Avoid it in early pregnancy unless it is needed. It is widely used in labour as Entonox.",
            "It inactivates B12 and can impair folate metabolism.",
        ],
        "lactation": [
            "It is gone within minutes, so breastfeeding need not be interrupted.",
        ],
        "moa": "It blocks NMDA receptors and releases the body's own opioids. Its MAC is about 104%, so it cannot give anaesthesia alone at normal pressure. It oxidises vitamin B12, which inhibits methionine synthase.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common.",
                "Dizziness, euphoria and light-headedness may occur.",
                "Pressure in the middle ear can cause ear pain.",
            ],
            "serious": [
                "It expands air spaces, which worsens pneumothorax, pneumocephalus, bowel distension and air embolism.",
                "Oxygen saturation can fall after high concentrations are stopped (diffusion hypoxaemia).",
                "Prolonged use or B12 deficiency can lead to megaloblastic anaemia and subacute combined degeneration.",
                "Cerebral blood flow and ICP can rise.",
                "It is abused recreationally, and this can cause myeloneuropathy.",
            ],
        },
        "interactions": [
            "Its effects add to those of inhaled anaesthetics, opioids and benzodiazepines.",
            "It increases the antifolate toxicity of methotrexate.",
            "It inactivates vitamin B12.",
        ],
        "contra": [
            "Do not give it in pneumothorax, pneumopericardium, bullous emphysema or air embolism.",
            "Do not give it in pneumocephalus, after recent craniotomy, in severe head injury or when ICP is raised.",
            "Do not give it after a recent intraocular gas injection or diving, or in bowel obstruction or distension.",
            "Do not give it in B12 or folate deficiency, or in inherited defects of this pathway.",
            "Do not use it for analgesia when consciousness is reduced.",
        ],
        "cautions": [
            "Take care in middle ear surgery and after recent tympanoplasty.",
            "Take care in heart failure.",
            "Scavenge the gas to protect staff.",
        ],
        "boxed": [],
        "admin": [
            "Deliver it through equipment that stops oxygen falling below 21% (30% in anaesthesia).",
            "Give 100% oxygen for 3 to 5 minutes after stopping high concentrations.",
            "Store Entonox cylinders above 10 degrees C, so that the gases do not separate.",
        ],
        "monitor": [
            "Monitor oxygen saturation.",
            "Watch the level of consciousness during analgesia.",
            "Check B12 and the blood count with repeated or prolonged exposure.",
        ],
        "refs": ["r3a_n2o"],
        "check": ["Age for self-administered Entonox in children rests on general teaching", "Entonox cylinder storage temperature: confirm with the local gas supplier"],
    },

    # ------------------------------------------------------------------ morphine
    "morphine": {
        "summary": "Morphine is the reference full mu-opioid agonist for moderate to severe pain. It is given IV, SC, IM or by mouth. Its active metabolites build up in kidney failure. In brain injury it can mask the pupils and the level of consciousness.",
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
        "paeds_note": "Martindale SmPC does not recommend this injection under 1 year. Neonatal and infant dosing is specialist only.",
        "renal": [
            "Morphine-6-glucuronide accumulates and prolongs sedation and respiratory depression.",
            "Reduce maintenance doses in moderate to severe impairment.",
            "Children: 75% dose if CrCl 10 to 50, 50% if under 10 mL/min/1.73 m2",
            "Prefer fentanyl in severe kidney failure.",
        ],
        "hepatic": [
            "It can bring on hepatic encephalopathy, so avoid it or reduce the dose.",
            "Start low and lengthen the dosing interval.",
        ],
        "pregnancy": [
            "It crosses the placenta. Avoid it in labour where possible, because it can depress the newborn's breathing.",
            "Long-term use causes neonatal opioid withdrawal syndrome.",
        ],
        "lactation": [
            "Small amounts pass into milk, and occasional doses are compatible with breastfeeding.",
            "With repeated doses, watch the infant for drowsiness and poor feeding.",
        ],
        "moa": "It is a full agonist at mu-opioid receptors in the brain, spinal cord and gut, and reduces both the transmission and the perception of pain. It releases histamine, which causes itching and vasodilation.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Sedation occurs, the pupils become small, and older adults may be confused.",
                "The skin may itch and flush.",
                "Urine may be retained.",
            ],
            "serious": [
                "Respiratory depression can occur, and is worse with sedatives and in kidney failure.",
                "Hypotension and bradycardia can occur.",
                "In brain injury without ventilation, a rising CO2 raises ICP.",
                "Tolerance, dependence and addiction can develop.",
            ],
        },
        "interactions": [
            "Benzodiazepines, gabapentinoids, propofol and alcohol can cause profound sedation and respiratory depression with it.",
            "It is contraindicated with MAO inhibitors.",
            "Serotonin syndrome has been reported with serotonergic drugs.",
            "Buprenorphine and other mixed agonist-antagonists reduce its pain relief or bring on withdrawal.",
            "Rifampicin lowers its level.",
        ],
        "contra": [
            "Do not give it in significant respiratory depression.",
            "Do not give it in acute or severe asthma where the patient is not monitored.",
            "Do not give it in paralytic ileus or gastrointestinal obstruction.",
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "The UK label excludes head injury, coma and raised ICP, because it masks neurological signs.",
        ],
        "cautions": [
            "In brain injury without ventilation, a rising CO2 raises ICP.",
            "Take care in older adults, hypothyroidism and adrenal insufficiency.",
            "Take care in biliary colic and prostatic enlargement.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "Benzodiazepines and other CNS depressants add to the danger (US class warning).",
            "Prolonged use in pregnancy causes neonatal opioid withdrawal syndrome (US class warning).",
        ],
        "admin": [
            "Dilute it to 1 mg/mL for IV titration, and inject it over 4 to 5 minutes.",
            "Keep naloxone at the bedside.",
            "In India prescribe it under the NDPS rules. Recognised medical institutions can stock morphine.",
        ],
        "monitor": [
            "Monitor respiratory rate, sedation score and oxygen saturation.",
            "Record a pain score.",
            "Check pupils and GCS in brain-injured patients.",
            "Check kidney function during repeated dosing.",
        ],
        "refs": ["d02_morphine_uk", "op_morphine_us", "op_morphine_uk", "op_padis"],
        "check": ["PCA settings and 1 to 2 mg titration rest on general practice, not the label", "NDPS recognised medical institution rules: confirm current Indian notification"],
    },

    # ------------------------------------------------------------------ fentanyl
    "fentanyl": {
        "summary": "Fentanyl is a potent, short-acting synthetic opioid for anaesthesia, procedural analgesia and sedation based on analgesia in intensive care. It has no active metabolites, so it suits kidney failure. Doses are in micrograms.",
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
        "paeds_note": "Neonatal and infant dosing is specialist. Fentanyl with propofol can cause severe bradycardia in children.",
        "renal": [
            "It has no active metabolites and is the preferred opioid in kidney failure.",
            "Reduce and titrate doses, and watch for accumulation during infusions.",
        ],
        "hepatic": [
            "Clearance falls in severe liver disease, so titrate carefully.",
        ],
        "pregnancy": [
            "It crosses the placenta, and near delivery it can depress the newborn's breathing.",
            "Prolonged use causes neonatal opioid withdrawal syndrome.",
        ],
        "lactation": [
            "It passes into milk in small amounts, and anaesthetic doses are compatible with breastfeeding.",
            "Watch the infant after repeated doses.",
        ],
        "moa": "It is a very fat-soluble mu-opioid agonist, about 100 times as potent as morphine. It acts fast. A single dose wears off quickly as the drug redistributes, but it accumulates during a prolonged infusion.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Sedation and dizziness may occur.",
                "Bradycardia and mild hypotension may occur.",
            ],
            "serious": [
                "Respiratory depression and apnoea can occur, and are sometimes delayed.",
                "Rapid or large IV doses can make the chest wall rigid, which impairs ventilation.",
                "Serotonin syndrome can occur with serotonergic drugs.",
                "Tolerance and withdrawal follow a prolonged infusion.",
            ],
        },
        "interactions": [
            "CYP3A4 inhibitors such as clarithromycin, azoles, ritonavir and diltiazem raise its level and can cause fatal respiratory depression.",
            "CYP3A4 inducers such as rifampicin, carbamazepine and phenytoin reduce its effect. Stopping them raises its level.",
            "Benzodiazepines, propofol and other CNS depressants can cause profound sedation and hypotension with it.",
            "Serotonergic drugs such as SSRIs, SNRIs and linezolid can cause serotonin syndrome with it.",
            "Avoid it with MAO inhibitors.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to fentanyl.",
            "Do not give doses that depress breathing where ventilation cannot be supported.",
        ],
        "cautions": [
            "In an unventilated patient with brain injury, a rising CO2 raises ICP.",
            "Take care in bradyarrhythmias.",
            "In obesity calculate the dose on ideal body weight.",
            "Use lower doses in older adults.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "Benzodiazepines and other CNS depressants add to the danger (US class warning).",
            "CYP3A4 inhibitors can cause a fatal overdose (US class warning).",
        ],
        "admin": [
            "The ampoule contains 50 micrograms/mL. Inject it IV over 1 to 2 minutes to reduce rigidity.",
            "Infusions are commonly 10 or 50 micrograms/mL.",
            "If rigidity occurs, give a neuromuscular blocker and ventilate.",
            "Keep naloxone at the bedside.",
        ],
        "monitor": [
            "Monitor respiratory rate, end-tidal CO2 and oxygen saturation.",
            "Check heart rate and blood pressure.",
            "Record pain and sedation scores.",
            "Look for signs of withdrawal when weaning an infusion.",
        ],
        "refs": ["op_fentanyl_us", "op_fentanyl_uk", "op_padis"],
        "check": ["PADIS bolus of 0.35 to 0.5 micrograms/kg: confirm in the 2018 guideline table"],
    },

    # ------------------------------------------------------------------ remifentanil
    "remifentanil": {
        "summary": "Remifentanil is an ultra-short-acting opioid that esterases in blood and tissue break down, so its effect ends within minutes however long the infusion has run. This makes it ideal for neuroanaesthesia when the patient must be examined soon after waking.",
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
        "paeds_note": "UK SmPCs restrict use in young infants. Follow local paediatric anaesthetic guidance.",
        "renal": [
            "No dose change is needed. Esterases break it down, and its acid metabolite has negligible activity.",
        ],
        "hepatic": [
            "No dose change is needed, but patients with severe liver disease may be more sensitive to respiratory depression.",
        ],
        "pregnancy": [
            "It crosses the placenta. Some units use it for patient-controlled analgesia in labour with one-to-one monitoring.",
        ],
        "lactation": [
            "It is not known whether it passes into milk, but its half-life is very short. Breastfeeding can resume after recovery.",
        ],
        "moa": "It is a selective mu-opioid agonist with an ester link that non-specific esterases hydrolyse. Its context-sensitive half-time stays at about 3 to 4 minutes whatever the length of the infusion.",
        "adverse": {
            "common": [
                "Bradycardia and hypotension are common.",
                "Nausea and vomiting may occur.",
                "Patients may shiver on waking.",
            ],
            "serious": [
                "Respiratory depression and apnoea can occur.",
                "A bolus can cause muscle rigidity.",
                "Pain rebounds, with opioid-induced hyperalgesia, if no longer-acting analgesic is given before it stops.",
                "High-dose infusions can cause acute tolerance.",
            ],
        },
        "interactions": [
            "Propofol, volatile agents and benzodiazepines add to respiratory depression and hypotension, so reduce the doses.",
            "Beta blockers and calcium-channel blockers add to bradycardia and hypotension.",
        ],
        "contra": [
            "Never give it by the epidural or intrathecal route, because it contains glycine.",
            "Do not use it as the only agent for induction.",
            "Do not give it after hypersensitivity to remifentanil or a fentanyl analogue.",
        ],
        "cautions": [
            "Plan longer-acting pain relief before stopping it.",
            "Halve the starting dose in older adults.",
            "In obesity calculate the dose on ideal body weight.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "Benzodiazepines and other CNS depressants add to the danger (US class warning).",
        ],
        "admin": [
            "Reconstitute it and dilute it to 20 to 250 micrograms/mL. Adults often receive 50 micrograms/mL.",
            "Give it by infusion pump into a fast-flowing line close to the cannula.",
            "Flush or remove the line after stopping, so that no bolus is given by accident.",
            "Check the concentration and the pump units. Rates are in micrograms/kg/min.",
        ],
        "monitor": [
            "Monitor ECG, blood pressure, oxygen saturation and end-tidal CO2 continuously.",
            "Ask about pain on waking.",
            "Look for muscle rigidity after a bolus.",
        ],
        "refs": ["op_remi_us", "op_remi_uk", "op_padis"],
        "check": ["Paediatric doses from the US label. UK age limits differ by product"],
    },

    # ------------------------------------------------------------------ tramadol
    "tramadol": {
        "summary": "Tramadol is a weak opioid that also blocks the reuptake of serotonin and noradrenaline. It is widely used in India for pain after surgery and in muscles and joints. It lowers the seizure threshold and can cause serotonin syndrome, so use it cautiously in neuro patients.",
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
        "renal": [
            "CrCl under 30 mL/min: every 12 hours, maximum 200 mg daily (US)",
            "Dialysis removes little of it, so avoid extended-release products.",
        ],
        "hepatic": [
            "In cirrhosis the US label gives 50 mg every 12 hours.",
            "The UK label advises lengthening the dosing interval.",
        ],
        "pregnancy": [
            "The UK label advises avoiding it, because it crosses the placenta.",
            "Prolonged use causes neonatal withdrawal.",
        ],
        "lactation": [
            "The UK label advises avoiding it, or stopping breastfeeding during repeated treatment. A single dose usually needs no interruption.",
            "The US label does not recommend it.",
        ],
        "moa": "It is a racemic drug. The parent compound blocks the reuptake of serotonin and noradrenaline, and its CYP2D6 metabolite O-desmethyltramadol (M1) is a mu-opioid agonist. Its pain relief therefore depends on CYP2D6 activity.",
        "adverse": {
            "common": [
                "Nausea, vomiting, constipation and a dry mouth are common.",
                "Dizziness, drowsiness and headache may occur.",
                "Patients may sweat.",
            ],
            "serious": [
                "Seizures can occur, especially above 400 mg daily, in epilepsy or head injury, or with other drugs that promote seizures.",
                "Serotonin syndrome can occur.",
                "Respiratory depression can occur, especially in CYP2D6 ultra-rapid metabolisers.",
                "Hyponatraemia (through SIADH) and hypoglycaemia can occur.",
                "Dependence and misuse can occur.",
            ],
        },
        "interactions": [
            "SSRIs, SNRIs, tricyclics, triptans, linezolid and MAO inhibitors can cause serotonin syndrome and seizures with it.",
            "CYP2D6 inhibitors such as fluoxetine, paroxetine and bupropion reduce its pain relief and add to serotonergic toxicity.",
            "Carbamazepine lowers its level and adds to the risk of seizures, so avoid the combination.",
            "Benzodiazepines and other CNS depressants add to respiratory depression.",
            "With warfarin the INR may rise.",
            "Ondansetron may reduce its pain relief.",
        ],
        "contra": [
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it in uncontrolled epilepsy.",
            "Do not give it in acute intoxication with alcohol, hypnotics, opioids or psychotropic drugs.",
            "Do not give it in significant respiratory depression or paralytic ileus.",
            "The US label excludes children under 12 years, and anyone under 18 after tonsillectomy or adenoidectomy.",
        ],
        "cautions": [
            "It lowers the seizure threshold after recent head injury or craniotomy, and in raised ICP or brain tumour.",
            "Take care in patients on antidepressants.",
            "In India tramadol is a psychotropic substance under the NDPS Act, so watch for misuse.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "Children with ultra-rapid CYP2D6 metabolism have died (US class warning).",
            "The US label also warns of CYP2D6 and CYP3A4 interactions, the danger with benzodiazepines, and neonatal withdrawal.",
        ],
        "admin": [
            "Inject it IV over 2 to 3 minutes, or infuse it. A rapid injection causes nausea.",
            "Give an antiemetic with the first IV doses.",
        ],
        "monitor": [
            "Follow the pain score, sedation and respiratory rate.",
            "Watch for seizures in neurosurgical and epileptic patients.",
            "Check sodium and glucose in older adults.",
            "Look for features of serotonin syndrome.",
        ],
        "refs": ["op_tramadol_us", "op_tramadol_uk"],
        "check": ["Ondansetron interaction rests on small studies", "Indian NDPS scheduling of tramadol (2018 notification): confirm current status"],
    },

    # ------------------------------------------------------------------ tapentadol
    "tapentadol": {
        "summary": "Tapentadol is an oral opioid that also blocks noradrenaline reuptake. It is used for moderate to severe acute pain and, in a prolonged-release form, for chronic and neuropathic pain. It causes less nausea and constipation than an equivalent dose of oxycodone.",
        "adult": [
            {"for": "Moderate to severe acute pain", "routes": [
                {"route": "Oral immediate release", "lines": ["50 to 100 mg every 4 to 6 hours as needed", "On day 1 a second dose may follow 1 hour after the first", "Maximum 700 mg on day 1, then 600 mg daily"]},
            ]},
            {"for": "Chronic pain including diabetic neuropathic pain", "routes": [
                {"route": "Oral prolonged release", "lines": ["Start 50 mg twice daily, titrate in steps of 50 mg twice daily every 3 days", "Maximum 500 mg daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended in children in the cited label. Specialist only.",
        "renal": [
            "No change is needed in mild or moderate impairment.",
            "It is not recommended in severe impairment.",
        ],
        "hepatic": [
            "In moderate impairment start at 50 mg no more than every 8 hours, with at most 3 doses daily.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Prolonged use causes neonatal opioid withdrawal, so avoid it unless it is clearly needed.",
        ],
        "lactation": ["It is not recommended during breastfeeding"],
        "moa": "It is a single molecule that acts as a mu-opioid agonist and also blocks noradrenaline reuptake, which strengthens descending inhibition in the spinal cord. It is mainly glucuronidated and has no active metabolites.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Dizziness, sleepiness and headache may occur.",
                "Itching and a dry mouth may occur.",
            ],
            "serious": [
                "Respiratory depression can occur.",
                "Seizures can occur in patients prone to them.",
                "Serotonin syndrome can occur with serotonergic drugs.",
                "Dependence, misuse and withdrawal can occur.",
            ],
        },
        "interactions": [
            "It is contraindicated with MAO inhibitors.",
            "SSRIs, SNRIs, tricyclics and triptans can cause serotonin syndrome with it.",
            "Benzodiazepines, gabapentinoids and alcohol can cause respiratory depression and death with it.",
            "Alcohol may make prolonged-release tablets release the drug faster.",
        ],
        "contra": [
            "Do not give it in significant respiratory depression.",
            "Do not give it in acute or severe asthma where the patient is not monitored.",
            "Do not give it in paralytic ileus or gastrointestinal obstruction.",
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it after hypersensitivity to tapentadol.",
        ],
        "cautions": [
            "Take care in seizure disorders, head injury and raised ICP.",
            "Take care in older adults.",
            "It can be misused.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "It also warns of accidental ingestion, neonatal withdrawal and the danger with benzodiazepines.",
        ],
        "admin": [
            "Take it with or without food.",
            "Swallow prolonged-release tablets whole.",
            "Taper it gradually after regular use.",
        ],
        "monitor": [
            "Follow the pain score, sedation and breathing.",
            "Ask about the bowels.",
            "Look for signs of misuse.",
        ],
        "refs": ["op_tapentadol"],
        "check": ["Prolonged-release dosing and 500 mg ceiling: confirm in a current Nucynta ER or Palexia SR label", "Paediatric approval status in the US was not confirmed"],
    },

    # ------------------------------------------------------------------ naloxone
    "naloxone": {
        "summary": "Naloxone is a pure opioid antagonist that reverses respiratory depression and coma from opioids within minutes. It wears off sooner than most opioids, so sedation often returns, and repeat doses or an infusion may be needed.",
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
        "hepatic": [
            "No dose change is needed, but clearance may be slower in liver disease.",
        ],
        "pregnancy": [
            "Use it when it is needed to save the mother's life.",
            "In a mother dependent on opioids it can bring on withdrawal in the fetus, so titrate it.",
        ],
        "lactation": [
            "The infant absorbs little by mouth, so it is compatible with breastfeeding.",
        ],
        "moa": "It binds mu, kappa and delta opioid receptors with high affinity and displaces the agonist. IV it acts within 2 minutes, and the effect lasts about 30 to 90 minutes.",
        "adverse": {
            "common": [
                "Acute withdrawal causes agitation, sweating, vomiting, tachycardia and yawning.",
                "Pain returns after surgery.",
                "Nausea and vomiting may occur.",
            ],
            "serious": [
                "Abrupt reversal can cause pulmonary oedema, hypertension, ventricular arrhythmias and cardiac arrest.",
                "Seizures can occur, especially after tramadol overdose.",
                "Sedation and respiratory arrest can return when naloxone wears off.",
            ],
        },
        "interactions": [
            "It reverses the pain relief of opioids.",
            "Buprenorphine may need high and repeated doses, and reversal may be incomplete.",
            "In tramadol overdose it may increase the risk of seizures.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to naloxone.",
        ],
        "cautions": [
            "In opioid dependence titrate it in small doses.",
            "Take care in heart disease and with cardiotoxic drugs.",
            "Observe the patient for at least 2 hours, and longer after long-acting or prolonged-release opioids.",
        ],
        "boxed": [],
        "admin": [
            "Ventilate with a bag and mask while waiting for it to work.",
            "IV is fastest in hospital. Give it IM or intranasally when there is no access.",
            "Dilute an infusion in sodium chloride 0.9% or glucose 5%, and use it within 24 hours.",
        ],
        "monitor": [
            "Monitor respiratory rate, oxygen saturation and conscious level.",
            "Watch for returning sedation for several hours.",
            "Look for withdrawal symptoms and pain.",
        ],
        "refs": ["op_naloxone"],
        "check": ["Low starting dose in dependence and the two-thirds infusion rule rest on toxicology teaching", "Intranasal 4 mg dose is from the Narcan spray label, not the cited injection label"],
    },

    # ------------------------------------------------------------------ oxycodone
    "oxycodone": {
        "summary": "Oxycodone is an oral full mu-opioid agonist, about 1.5 to 2 times as potent as oral morphine. It comes as immediate-release and prolonged-release tablets, and is used for severe acute pain and cancer pain.",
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
        "paeds_note": "UK products are not recommended under 12 years. US prolonged-release use from 11 years is only in opioid-tolerant patients under specialists.",
        "renal": [
            "The UK label advises reducing the starting dose by 50% and titrating.",
            "Metabolites accumulate, so watch sedation.",
        ],
        "hepatic": [
            "In mild impairment start at 50% of the usual dose.",
            "The UK label contraindicates it in moderate to severe impairment.",
        ],
        "pregnancy": [
            "Avoid it where possible, because prolonged use causes neonatal withdrawal.",
            "Given near delivery, it can depress the newborn's breathing.",
        ],
        "lactation": [
            "It passes into milk, and the UK advises against breastfeeding.",
            "If it is used, give the lowest dose briefly and watch the infant for sedation.",
        ],
        "moa": "It is a full mu-opioid agonist with some kappa activity. CYP3A4 metabolises it to noroxycodone and CYP2D6 to oxymorphone. Its oral bioavailability is high (60 to 87%).",
        "adverse": {
            "common": [
                "Constipation, nausea and vomiting are common.",
                "Sedation and dizziness occur, and older people may be confused.",
                "Itching and sweating may occur.",
            ],
            "serious": [
                "Respiratory depression can occur.",
                "Crushing or chewing a prolonged-release tablet can cause a fatal overdose.",
                "Dependence, addiction and misuse can occur.",
                "Blood pressure can fall.",
            ],
        },
        "interactions": [
            "CYP3A4 inhibitors such as clarithromycin, azoles and ritonavir raise its level and can cause fatal respiratory depression.",
            "CYP3A4 inducers such as rifampicin, carbamazepine and phenytoin reduce its pain relief. Stopping them raises its level.",
            "Benzodiazepines, gabapentinoids and alcohol can cause profound sedation and death with it.",
            "Serotonin syndrome has been reported with serotonergic drugs.",
            "Avoid it with MAO inhibitors.",
        ],
        "contra": [
            "Do not give it in severe respiratory depression or hypercapnia.",
            "Do not give it in paralytic ileus, acute abdomen or delayed gastric emptying.",
            "Do not give it in severe COPD, cor pulmonale or severe asthma.",
            "The UK label excludes moderate to severe hepatic impairment.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in head injury or raised ICP.",
            "Take care in older and frail patients.",
            "Take care in a patient with a history of substance misuse.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "It also warns of accidental ingestion, neonatal withdrawal, CYP3A4 interactions and the danger with benzodiazepines.",
            "Prolonged-release tablets must be swallowed whole, because crushing can release a fatal dose.",
        ],
        "admin": [
            "Prescribe it by brand and release form.",
            "Give a laxative regularly.",
            "Taper it gradually after regular use.",
        ],
        "monitor": [
            "Follow pain, sedation and respiratory rate.",
            "Ask about the bowels.",
            "Look for signs of misuse or diversion.",
        ],
        "refs": ["pn_oxynorm_uk", "pn_oxycontin_uk", "pn_oxycontin_us", "pn_cdc2022"],
        "check": ["Breastfeeding advice in the UK SmPC: confirm wording"],
    },

    # ------------------------------------------------------------------ hydromorphone
    "hydromorphone": {
        "summary": "Hydromorphone is a full mu-opioid agonist, roughly 5 times as potent as morphine by mouth and more so by injection. It is useful in patients tolerant to opioids. Mix-ups with morphine cause serious overdoses.",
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
        "paeds_note": "UK capsules are not for children under 12 years. US injection safety in children is not established. Only specialists should use it.",
        "renal": [
            "Start at one-quarter to one-half of the usual dose and titrate.",
            "Its metabolite (H3G) can accumulate and overexcite the nervous system.",
        ],
        "hepatic": [
            "Start at one-quarter to one-half of the usual dose.",
            "The UK oral product is contraindicated in hepatic impairment.",
        ],
        "pregnancy": [
            "Prolonged use causes neonatal withdrawal. Avoid it near delivery.",
        ],
        "lactation": [
            "It passes into milk and is not recommended during breastfeeding.",
        ],
        "moa": "It is a semi-synthetic relative of morphine and a full mu-opioid agonist. It is glucuronidated to hydromorphone-3-glucuronide, and has no active opioid metabolites.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Sedation and dizziness may occur.",
                "Itching and sweating may occur.",
            ],
            "serious": [
                "Respiratory depression can occur.",
                "Blood pressure can fall.",
                "In kidney failure its metabolite can accumulate and cause myoclonus or neurotoxicity.",
                "Dependence and misuse can occur.",
            ],
        },
        "interactions": [
            "Benzodiazepines, gabapentinoids and other CNS depressants can cause profound sedation and death with it.",
            "The UK label contraindicates it with MAO inhibitors.",
            "Mixed agonist-antagonists can bring on withdrawal.",
            "Serotonin syndrome has been reported with serotonergic drugs.",
        ],
        "contra": [
            "Do not give it in significant respiratory depression.",
            "Do not give it in paralytic ileus or gastrointestinal obstruction.",
            "Do not give it in acute or severe asthma without monitoring.",
            "The UK label also excludes coma, MAO inhibitor use within 2 weeks and, for the oral product, hepatic impairment.",
            "The US injection is contraindicated in sulfite hypersensitivity.",
        ],
        "cautions": [
            "Take care in head injury and raised ICP.",
            "Take care in older adults.",
            "Give high-potency injections only to patients tolerant to opioids.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "High-potency products have caused medication errors, so confirm the concentration.",
            "The US label also warns of the danger with benzodiazepines and of neonatal withdrawal.",
        ],
        "admin": [
            "Check the strength before every dose. Never replace morphine with it milligram for milligram.",
            "Inject it IV slowly, over 2 to 3 minutes.",
            "Keep naloxone available.",
        ],
        "monitor": [
            "Monitor respiratory rate, sedation and oxygen saturation.",
            "Record a pain score.",
            "Look for myoclonus in kidney impairment.",
        ],
        "refs": ["pn_dilaudid_us", "pn_palladone_uk"],
        "check": ["Not widely available in India: confirm local availability"],
    },

    # ------------------------------------------------------------------ buprenorphine
    "buprenorphine": {
        "summary": "Buprenorphine is a partial mu-opioid agonist with a ceiling on respiratory depression. It is used as a 7-day patch for chronic pain and under the tongue for opioid use disorder. It binds its receptor so strongly that other opioids and naloxone work less well.",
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
        "hepatic": [
            "No change is needed in mild to moderate impairment, but monitor the patient.",
            "Use it with caution, if at all, in severe impairment.",
            "CYP3A4 metabolises it, and it can raise liver enzymes.",
        ],
        "pregnancy": [
            "Prolonged use causes neonatal withdrawal, often milder than with methadone.",
            "Under the tongue, it is a standard choice for opioid use disorder in pregnancy.",
        ],
        "lactation": [
            "Small amounts pass into milk, and the infant absorbs little by mouth.",
            "The UK patch label advises against breastfeeding. In opioid use disorder breastfeeding is usually encouraged.",
        ],
        "moa": "It is a partial mu agonist and a kappa antagonist that binds tightly and leaves the receptor slowly. It relieves pain with a ceiling on respiratory depression, and blocks full agonists.",
        "adverse": {
            "common": [
                "The skin under the patch may itch and redden.",
                "Nausea and constipation are common.",
                "Dizziness, sleepiness and headache may occur.",
            ],
            "serious": [
                "Breathing can be depressed, mainly with benzodiazepines or alcohol, or in patients new to opioids.",
                "Above 20 micrograms/hour the QTc interval can lengthen (US label).",
                "Starting it in a patient on a full agonist can bring on withdrawal.",
                "Hepatitis is rare.",
            ],
        },
        "interactions": [
            "CYP3A4 inhibitors raise its level, and inducers lower it.",
            "Benzodiazepines, gabapentinoids and alcohol can cause respiratory depression and death with it.",
            "It competes with full agonists at the receptor, so extra opioid may work less well.",
            "Other drugs that prolong the QT interval add to the risk.",
            "Naloxone may be needed in larger and repeated doses.",
        ],
        "contra": [
            "Do not give it in significant respiratory depression.",
            "Do not give it in paralytic ileus or gastrointestinal obstruction.",
            "Do not give it in acute or severe asthma without monitoring.",
            "The UK patch label also excludes treatment of opioid dependence, myasthenia gravis, delirium tremens and MAO inhibitors within 2 weeks.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Fever or external heat increases absorption from the patch.",
            "Take care in head injury and raised ICP.",
            "Take care in long QT syndrome.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "It also warns of accidental exposure, neonatal withdrawal and the danger with benzodiazepines.",
        ],
        "admin": [
            "Apply the patch to clean, hairless skin on the upper arm, upper chest, upper back or side of the chest.",
            "Rotate sites, and do not use the same site again for 3 to 4 weeks.",
            "Keep heat pads and hot baths away from the patch.",
            "Fold a used patch with the sticky side in before throwing it away.",
        ],
        "monitor": [
            "Follow pain, sedation and breathing after starting or increasing it.",
            "Look at the patch site.",
            "Record an ECG if the patient is at risk of QT prolongation.",
        ],
        "refs": ["pn_butrans_us", "pn_butrans_uk", "pn_cdc2022"],
        "check": ["Sublingual dosing for opioid use disorder is not covered by the cited patch labels", "Indian opioid substitution therapy programme details: confirm with NACO or MoHFW"],
    },

    # ------------------------------------------------------------------ codeine
    "codeine": {
        "summary": "Codeine is a weak opioid that CYP2D6 converts to morphine, so its effect varies widely between people. It is used briefly for mild to moderate pain. Ultra-rapid metabolisers can develop fatal respiratory depression.",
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
        "renal": [
            "Avoid it or reduce the dose, because morphine metabolites accumulate.",
        ],
        "hepatic": [
            "Avoid it or reduce the dose.",
            "The US label advises starting lower or at longer intervals.",
        ],
        "pregnancy": [
            "Avoid regular use, especially near term, because the newborn can have withdrawal and respiratory depression.",
        ],
        "lactation": [
            "The UK contraindicates it during breastfeeding.",
            "Infants of mothers who were ultra-rapid metabolisers have died.",
        ],
        "moa": "It is a prodrug. CYP2D6 converts about 5 to 10% of it to morphine, which gives most of the pain relief. Poor metabolisers get little effect, and ultra-rapid metabolisers get high morphine levels.",
        "adverse": {
            "common": [
                "Constipation, nausea and vomiting are common.",
                "Drowsiness and dizziness may occur.",
            ],
            "serious": [
                "Respiratory depression can occur, particularly in ultra-rapid metabolisers and children.",
                "Frequent use can cause medication-overuse headache.",
                "Dependence and misuse can occur.",
            ],
        },
        "interactions": [
            "CYP2D6 inhibitors such as fluoxetine, paroxetine and bupropion reduce its pain relief. Stopping them raises morphine.",
            "CYP3A4 inhibitors shunt more codeine to morphine, with a risk of fatal respiratory depression.",
            "Benzodiazepines and other CNS depressants add to respiratory depression.",
            "Other opioids add to its effects.",
        ],
        "contra": [
            "Do not give it to children under 12 years.",
            "Do not give it to anyone under 18 after tonsillectomy or adenoidectomy.",
            "Do not give it to a known CYP2D6 ultra-rapid metaboliser.",
            "The UK contraindicates it in breastfeeding.",
            "Do not give it in significant respiratory depression or paralytic ileus.",
        ],
        "cautions": [
            "Take care in head injury or raised ICP.",
            "Use lower doses in older adults.",
            "Avoid regular use in migraine and chronic headache.",
        ],
        "boxed": [
            "The US label of every opioid warns of addiction, abuse and misuse, and of life-threatening respiratory depression.",
            "Children with ultra-rapid CYP2D6 metabolism have died (US class warning).",
            "The US label also warns of CYP interactions, the danger with benzodiazepines, and neonatal withdrawal.",
        ],
        "admin": [
            "Take it with food or milk if it causes nausea.",
            "Give a laxative if it is used for more than a few days.",
        ],
        "monitor": [
            "Check pain relief. Poor metabolisers may get none.",
            "Watch sedation and breathing.",
            "In a headache patient, ask how often it is used.",
        ],
        "refs": ["pn_codeine_uk", "pn_codeine_us", "pn_cdc2022"],
        "check": ["UK 12 to 18 year dosing: confirm in the current codeine SmPC section 4.2"],
    },
}
