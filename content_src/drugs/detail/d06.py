# -*- coding: utf-8 -*-
"""Batch d06: neuroendocrine drugs (pegvisomant to levothyroxine) and antimicrobials.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d06_cefazolin_pi": "Cefazolin for Injection USP pharmacy bulk package prescribing information, Civica (manufactured by Hikma Farmaceutica), revised Nov 2025 (DailyMed setid c24e604f-16ca-4945-8e9d-277cc67a8c68).",
    "d06_levo_inj_pi": "Levothyroxine Sodium for Injection prescribing information, Fresenius Kabi USA, revised Jun 2017, DailyMed listing updated Oct 2024 (setid 152d071f-d4aa-46d2-b397-61c1cabdd86d).",
    "d06_metro_smpc": "Metronidazole 500 mg/100 ml Intravenous Infusion SmPC (Baxter Healthcare Ltd), electronic Medicines Compendium, text revised 2 Apr 2026.",
    "d06_nih_cmv": "Panel on Guidelines for the Prevention and Treatment of Opportunistic Infections in Adults and Adolescents With HIV. Cytomegalovirus disease. National Institutes of Health, clinicalinfo.hiv.gov; updated 14 Jul 2025.",
}

DETAIL = {
    # ------------------------------------------------------------------ neuroendocrine
    "pegvisomant": {
        "summary": "Pegvisomant is a growth hormone receptor antagonist given as a daily SC injection for acromegaly. It is used when pituitary surgery did not cure the disease or a somatostatin analogue does not control IGF-1.",
        "adult": [
            {"for": "Acromegaly", "routes": [
                {"route": "SC injection", "lines": ["Loading dose 40 mg SC, given under supervision", "Then 10 mg SC once daily from the next day", "Adjust by 5 mg every 4 to 6 weeks to keep IGF-1 in the normal range", "Usual range 10 to 30 mg daily; maximum 30 mg daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established. Only specialists should use it.",
        "renal": [
            "It has not been studied in kidney impairment, and the label gives no dose guidance.",
        ],
        "hepatic": [
            "It has not been studied. Check liver tests before starting.",
            "If baseline ALT or AST is above 3 times normal, find the cause before starting.",
            "On treatment, at 3 to under 5 times normal it may continue with weekly tests. Stop it at 5 times or more, or at 3 times with raised bilirubin.",
        ],
        "pregnancy": [
            "Human data are too few to judge the risk. High doses were toxic to the fetus in rabbits.",
            "Fertility may return as IGF-1 falls, so advise contraception.",
        ],
        "lactation": [
            "In one case report it was not detected in milk. Its effects on the infant are unknown.",
        ],
        "moa": "It is a modified GH molecule that binds the GH receptor but stops the two halves pairing, which signalling needs. IGF-1 therefore falls. It does not act on the tumour, and measured GH rises.",
        "adverse": {
            "common": [
                "The injection site may react, and fat may build up there.",
                "Nausea and diarrhoea may occur.",
                "Flu-like symptoms, infection and pain may occur.",
                "Transaminases may rise.",
            ],
            "serious": [
                "The liver can be injured, rarely with transaminases above 20 times normal and jaundice.",
                "In treated diabetes blood glucose can fall too low as glucose tolerance improves.",
                "Growth of the GH-secreting adenoma is uncommon.",
                "Systemic hypersensitivity reactions can occur.",
            ],
        },
        "interactions": [
            "Insulin and oral hypoglycaemic drugs may need lower doses.",
            "Patients on opioids often need higher doses of it.",
            "It cross-reacts in GH assays, so GH reads falsely high. Set the dose by IGF-1 only.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to pegvisomant or its excipients.",
        ],
        "cautions": [
            "Take care in existing liver disease.",
            "Take care in diabetes treated with insulin or sulfonylureas.",
            "If a large tumour lies near the optic chiasm, watch its size.",
            "It is expensive and not always stocked in India, so secure a supply before starting.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute it only with the supplied diluent. Swirl it gently and do not shake it.",
            "Inject it SC at once into the upper arm, thigh, abdomen or buttock.",
            "Rotate sites every day to stop fat building up.",
        ],
        "monitor": [
            "While titrating check IGF-1 every 4 to 6 weeks.",
            "Check liver tests every month for 6 months, every 3 months for the next 6 months, and then twice a year.",
            "Do a pituitary MRI at intervals.",
            "Check glucose in diabetes.",
        ],
        "refs": ["ne_somavert_pi", "ne_katznelson2014"],
        "check": [],
    },
    "pasireotide": {
        "summary": "Pasireotide is a somatostatin analogue for Cushing's disease when pituitary surgery is not possible or has failed. A monthly depot treats acromegaly. High blood glucose is the main effect that limits it.",
        "adult": [
            {"for": "Cushing's disease", "routes": [
                {"route": "SC injection", "lines": ["0.6 mg or 0.9 mg SC twice daily to start", "Range 0.3 to 0.9 mg twice daily, titrated by urine free cortisol", "Reduce by 0.3 mg steps for adverse effects"]},
                {"route": "Depot IM (UK)", "lines": ["10 mg deep IM every 4 weeks", "Maximum 40 mg every 4 weeks"]},
            ]},
            {"for": "Acromegaly", "routes": [
                {"route": "Depot IM (UK)", "lines": ["40 mg deep IM every 4 weeks", "May rise to 60 mg every 4 weeks if GH or IGF-1 is still high after 3 months"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "Child-Pugh A: no change",
            "Child-Pugh B (SC): start 0.3 mg twice daily, maximum 0.6 mg twice daily",
            "Child-Pugh B (depot): acromegaly 20 mg, maximum 40 mg; Cushing's 10 mg, maximum 20 mg every 4 weeks",
            "Child-Pugh C: avoid",
        ],
        "pregnancy": [
            "Human data are insufficient, and it delayed development in rabbits.",
            "Controlling cortisol may improve fertility, so advise contraception.",
        ],
        "lactation": [
            "There are no human data, and it passes into rat milk. Weigh the benefit against the risk.",
        ],
        "moa": "It binds somatostatin receptor subtypes 1, 2, 3 and especially 5, which corticotroph adenomas express. It lowers ACTH and cortisol, and GH and IGF-1, but it also strongly suppresses insulin and incretins.",
        "adverse": {
            "common": [
                "High blood glucose and new diabetes are common.",
                "Diarrhoea, nausea and abdominal pain are common.",
                "Gallstones may form.",
                "Headache and tiredness may occur.",
            ],
            "serious": [
                "Low cortisol and adrenal insufficiency can occur.",
                "Blood glucose can rise severely, more often with HbA1c above 8%.",
                "Bradycardia and QT prolongation can occur.",
                "Liver enzymes can rise, rarely with jaundice.",
                "Other pituitary hormones can be suppressed.",
            ],
        },
        "interactions": [
            "Drugs that prolong the QT interval add to its effect.",
            "Beta-blockers, calcium channel blockers and other drugs that slow the heart add to bradycardia.",
            "Ciclosporin levels may fall.",
            "Bromocriptine levels may rise, so consider a lower dose.",
            "Antidiabetic treatment often needs starting or increasing.",
        ],
        "contra": [
            "Do not give it in severe hepatic impairment (Child-Pugh C).",
            "Do not give it after hypersensitivity to pasireotide or its excipients.",
        ],
        "cautions": [
            "If diabetes is poorly controlled, improve it first with endocrine advice.",
            "Take care in heart disease, bradycardia or long QT.",
            "After pituitary surgery or radiotherapy other hormone axes may fail.",
            "Availability and cost may limit its use in India.",
        ],
        "boxed": [],
        "admin": [
            "Inject it SC into the top of the thigh or the abdomen, and rotate sites.",
            "A health professional gives the depot as a deep IM gluteal injection every 4 weeks.",
            "If an SC dose is missed, give the next at the usual time and do not double it.",
        ],
        "monitor": [
            "Check fasting glucose and HbA1c before starting. Check glucose every week for 2 to 3 months and after dose rises.",
            "Check the ECG before starting, and correct potassium and magnesium first.",
            "Check liver tests at 1 to 2 weeks, every month for 3 months, and then every 6 months.",
            "Do a gallbladder ultrasound before starting and periodically.",
            "Check urine free cortisol, TSH and free T4, and ask about symptoms of adrenal insufficiency.",
        ],
        "refs": ["ne_signifor_pi", "ne_signifor_lar_smpc", "ne_nieman2015", "ne_katznelson2014"],
        "check": [],
    },
    "metyrapone": {
        "summary": "Metyrapone is an oral 11-beta-hydroxylase inhibitor that lowers cortisol within hours. It controls Cushing's syndrome before surgery, after surgery that did not cure it or while awaiting radiotherapy. It is also a test of ACTH reserve.",
        "adult": [
            {"for": "Cushing's syndrome", "routes": [
                {"route": "Oral", "lines": ["Start 250 to 1500 mg a day in 3 to 4 doses, by severity (about 750 mg a day for moderate disease)", "Maintenance usually 500 mg to 6 g a day in 3 to 4 doses", "Adjust every few days by cortisol, weekly at first", "Block-and-replace: once cortisol is normal, block fully and add physiological glucocorticoid"]},
            ]},
            {"for": "Test of pituitary ACTH reserve", "routes": [
                {"route": "Oral, single-dose test", "lines": ["30 mg/kg (maximum 3 g) at midnight with milk or yoghurt", "Blood for 11-deoxycortisol and cortisol early next morning; keep suspected adrenal insufficiency in hospital overnight"]},
            ]},
        ],
        "paeds": [
            {"for": "Test of pituitary ACTH reserve", "routes": [
                {"route": "Oral", "lines": ["Single-dose test: 30 mg/kg, as for adults", "Multiple-dose test: 15 mg/kg (minimum 250 mg) every 4 hours for 6 doses, in hospital"]},
            ]},
        ],
        "paeds_note": "No fixed dose for paediatric Cushing's syndrome. Individualise by cortisol under specialist care.",
        "renal": [
            "The UK label gives no specific guidance. Titrate by cortisol, and watch potassium.",
        ],
        "hepatic": [
            "In cirrhosis cortisol is cleared more slowly, so the response may be slower.",
        ],
        "pregnancy": [
            "Human data are limited. Use it only if the benefit outweighs the risk, and watch blood pressure.",
            "It crosses the placenta, so check cortisol and electrolytes in the newborn.",
        ],
        "lactation": [
            "Stop breastfeeding during treatment, because milk data are insufficient.",
        ],
        "moa": "It blocks 11-beta-hydroxylase, the last step of cortisol synthesis. The precursors (11-deoxycortisol, 11-deoxycorticosterone and androgens) build up, and in long use they cause hypertension, hypokalaemia and hirsutism.",
        "adverse": {
            "common": [
                "Nausea, vomiting and abdominal pain are common, mostly during titration.",
                "Dizziness, sedation and headache may occur.",
                "Longer use may cause hirsutism and acne.",
                "Potassium may fall.",
            ],
            "serious": [
                "Adrenal insufficiency can cause weakness, vomiting and hypotension.",
                "Precursors that act like mineralocorticoids can cause hypertension.",
                "The QTc can lengthen.",
                "In severe Cushing's syndrome Pneumocystis pneumonia can occur.",
                "Liver enzymes can rise. Low blood counts are rare.",
            ],
        },
        "interactions": [
            "It may make paracetamol more toxic.",
            "Antiseizure medicines, antidepressants, antipsychotics and corticosteroids change test results.",
            "With antihypertensives and diuretics that lower potassium watch blood pressure and potassium.",
        ],
        "contra": [
            "Do not give it in primary adrenal insufficiency.",
            "Do not give it after hypersensitivity to metyrapone or its excipients (parabens).",
        ],
        "cautions": [
            "In reduced adrenal reserve or hypopituitarism acute adrenal crisis can occur.",
            "Take care in heart disease or electrolyte disturbance (QTc).",
            "It causes dizziness, so the patient should not drive until this settles.",
            "Do not confuse it with metyrosine.",
        ],
        "boxed": [],
        "admin": [
            "Take it with milk or after food to reduce nausea.",
            "When block-and-replace is used, give the patient a steroid emergency card and sick-day rules.",
            "In severe hypercortisolism start it in hospital.",
        ],
        "monitor": [
            "While titrating check serum or urine cortisol every week, and then every 1 to 2 months.",
            "Use an assay that does not cross-react with 11-deoxycortisol (LC-MS/MS or a specific immunoassay).",
            "Check potassium before starting and during treatment.",
            "Check blood pressure, and the ECG in heart disease.",
        ],
        "refs": ["ne_metyrapone_smpc", "ne_nieman2015", "ismp_lasa"],
        "check": ["Kidney dosing: no statement found in the SmPC"],
    },
    "osilodrostat": {
        "summary": "Osilodrostat is a potent oral 11-beta-hydroxylase inhibitor for adults with Cushing's syndrome, including Cushing's disease, when surgery is not possible or did not cure it.",
        "adult": [
            {"for": "Cushing's syndrome or disease", "routes": [
                {"route": "Oral", "lines": ["Start 2 mg twice daily", "Increase by 1 to 2 mg twice daily, no more often than every 2 weeks", "Usual maintenance 2 to 7 mg twice daily; maximum 30 mg twice daily", "Correct potassium and magnesium and take a baseline ECG first"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": [
            "No dose change is needed.",
            "In moderate to severe impairment urine free cortisol is harder to interpret.",
        ],
        "hepatic": [
            "Child-Pugh A: no change",
            "Child-Pugh B: start 1 mg twice daily",
            "Child-Pugh C: start 1 mg once daily in the evening",
            "Check cortisol more often.",
        ],
        "pregnancy": [
            "There are no human data. High exposure harmed the embryo and fetus in animals.",
            "Untreated Cushing's syndrome is itself a risk to the mother and fetus.",
        ],
        "lactation": [
            "Do not breastfeed during treatment or for 1 week after the last dose.",
        ],
        "moa": "It inhibits CYP11B1 (11-beta-hydroxylase), which blocks the final step of cortisol synthesis, and also aldosterone synthase. Precursors and androgens rise.",
        "adverse": {
            "common": [
                "Tiredness, oedema and poor appetite may occur.",
                "Nausea and diarrhoea may occur.",
                "Joints and muscles may hurt.",
                "Headache may occur.",
                "Women may develop hirsutism, hypertrichosis and acne.",
            ],
            "serious": [
                "Adrenal insufficiency can occur at any dose and can persist after stopping.",
                "The QTc can lengthen.",
                "Precursors that build up can cause hypokalaemia and hypertension.",
            ],
        },
        "interactions": [
            "With clarithromycin, itraconazole or another strong CYP3A4 inhibitor halve the dose.",
            "With carbamazepine, phenytoin, phenobarbital or rifampicin, which strongly induce CYP3A4 and CYP2B6, it may need a higher dose. Reduce it when the inducer stops.",
            "Take care with theophylline, tizanidine and other narrow-range substrates of CYP1A2 or CYP2C19.",
            "Other drugs that prolong the QT interval add to the risk.",
        ],
        "contra": [
            "The US label lists no contraindication. Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "If the QTc is above 480 ms consider pausing it.",
            "Take care in hepatic impairment.",
            "Supply and cost may limit it in India, so confirm them before planning.",
        ],
        "boxed": [],
        "admin": [
            "Take it with or without food, at about the same times each day.",
            "Teach the symptoms of adrenal insufficiency. If they occur, give glucocorticoid and hold the dose.",
        ],
        "monitor": [
            "While titrating check urine free cortisol and serum cortisol every 1 to 2 weeks, and then every 1 to 2 months.",
            "Check the ECG before starting, within 1 week, and as needed.",
            "Check potassium, magnesium and blood pressure.",
            "After stopping check cortisol, because suppression can persist.",
        ],
        "refs": ["ne_isturisa_pi", "ne_nieman2015"],
        "check": [],
    },
    "levothyroxine": {
        "summary": "Levothyroxine is synthetic T4 for primary hypothyroidism, and for central hypothyroidism after pituitary surgery, radiotherapy or apoplexy. In hypopituitarism replace cortisol first.",
        "adult": [
            {"for": "Central hypothyroidism after pituitary surgery, radiotherapy or apoplexy", "routes": [
                {"route": "Oral", "lines": ["Average about 1.6 micrograms/kg a day", "Titrate by free T4 to the mid or upper half of the range; TSH is unreliable", "Replace cortisol first, or give empirical glucocorticoid, before starting", "Recheck free T4 about 6 to 8 weeks after pituitary surgery"]},
            ]},
            {"for": "Primary hypothyroidism", "routes": [
                {"route": "Oral", "lines": ["Full replacement about 1.6 micrograms/kg a day", "Titrate by 12.5 to 25 micrograms every 4 to 6 weeks by TSH", "Older or cardiac patients: start lower and titrate every 6 to 8 weeks"]},
            ]},
            {"for": "Myxoedema coma", "routes": [
                {"route": "IV injection", "lines": ["Loading dose 300 to 500 micrograms IV", "Then 50 to 100 micrograms IV once daily until able to take oral", "Use the lower end in older or cardiac patients; boluses above 500 micrograms risk cardiac events", "Give stress-dose hydrocortisone first unless adrenal function is known to be normal"]},
            ]},
            {"for": "Hypothyroidism in pregnancy", "routes": [
                {"route": "Oral", "lines": ["Existing treatment with raised TSH: increase by 12.5 to 25 micrograms a day, check TSH every 4 weeks", "New diagnosis: 1.6 micrograms/kg a day if TSH is 10 or more, 1 microgram/kg if below 10", "Return to the pre-pregnancy dose after delivery"]},
            ]},
        ],
        "paeds": [
            {"for": "Congenital and acquired hypothyroidism", "routes": [
                {"route": "Oral (daily dose by age)", "lines": ["0 to 3 months: 10 to 15 micrograms/kg", "3 to 6 months: 8 to 10 micrograms/kg; 6 to 12 months: 6 to 8 micrograms/kg", "1 to 5 years: 5 to 6 micrograms/kg; 6 to 12 years: 4 to 5 micrograms/kg", "Over 12 years, growth incomplete: 2 to 3 micrograms/kg; growth complete: 1.6 micrograms/kg", "Start at once in congenital hypothyroidism; lower start in infants at risk of heart failure"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "No dose change is needed. Titrate by thyroid tests.",
        ],
        "pregnancy": [
            "Continue it. The dose needed usually rises.",
            "Check TSH and free T4 when pregnancy is confirmed and at least once each trimester.",
        ],
        "lactation": [
            "Small amounts pass into milk, and no harm has been reported. Continue it.",
        ],
        "moa": "Tissues convert it to T3, which acts on nuclear thyroid hormone receptors to regulate metabolism, heart rate and growth.",
        "adverse": {
            "common": [
                "Too high a dose causes palpitations, tremor, poor sleep, heat intolerance and weight loss.",
                "The heart may beat fast.",
                "Infants may be overactive when they start on the full dose.",
            ],
            "serious": [
                "Atrial fibrillation, angina or myocardial infarction can occur, mainly in older or cardiac patients.",
                "If glucocorticoid deficiency is not treated, adrenal crisis can occur.",
                "Too high a dose over a long time causes bone loss.",
                "In hypopituitarism it can unmask diabetes insipidus.",
            ],
        },
        "interactions": [
            "Separate it from calcium, iron, antacids and phosphate binders by at least 4 hours.",
            "Proton pump inhibitors and sucralfate reduce its absorption.",
            "Rifampicin and phenobarbital speed its clearance. Phenytoin and carbamazepine lower T4.",
            "The effect of warfarin rises as thyroid function returns to normal, so check the INR.",
            "Needs for insulin and oral hypoglycaemic drugs may change.",
        ],
        "contra": [
            "Do not give it in uncorrected adrenal insufficiency.",
            "Do not give it for obesity or weight loss.",
        ],
        "cautions": [
            "In heart disease and older age start low.",
            "In hypopituitarism test and replace cortisol before thyroxine.",
            "Indian tablets come in many strengths (for example Thyronorm, Eltroxin), so check the strength in micrograms.",
        ],
        "boxed": [
            "It is not for obesity or weight loss. Large doses can cause serious or fatal toxicity, especially with sympathomimetic amines.",
        ],
        "admin": [
            "Take the oral dose once daily on an empty stomach, 30 to 60 minutes before breakfast.",
            "For infants crush the tablet into 5 to 10 mL water and give it at once, but not with soya formula.",
            "For IV use reconstitute it with 5 mL sodium chloride 0.9%, and give it alone, not added to other fluids.",
            "Oral levothyroxine is not advised for myxoedema coma.",
        ],
        "monitor": [
            "In primary hypothyroidism check TSH 6 to 8 weeks after each change.",
            "In central hypothyroidism check free T4.",
            "In infants check TSH and T4 at 2 and 4 weeks, and then every 3 to 12 months.",
            "In older or cardiac patients check the heart rate and ask about angina.",
        ],
        "refs": ["ne_synthroid_pi", "d06_levo_inj_pi", "ne_fleseriu2016", "ismp_lasa"],
        "check": [],
    },
    # ------------------------------------------------------------------ antimicrobials
    "cefazolin": {
        "summary": "Cefazolin is a first-generation cephalosporin and the standard antibiotic to prevent infection in craniotomy, shunt and spinal surgery. It also treats MSSA and streptococcal infection. It does not reach the CSF well enough for meningitis.",
        "adult": [
            {"for": "Neurosurgical prophylaxis (craniotomy, shunt, spine)", "routes": [
                {"route": "IV", "lines": ["2 g IV within 60 minutes before incision; 3 g if 120 kg or more", "Redose every 4 hours during surgery and after major blood loss", "Stop within 24 hours; a single dose is often enough"]},
            ]},
            {"for": "MSSA and streptococcal infection (skin, bone, joint, bacteraemia)", "routes": [
                {"route": "IV", "lines": ["Moderate to severe: 500 mg to 1 g every 6 to 8 hours", "Severe or life-threatening: 1 to 1.5 g every 6 hours (label); 2 g every 8 hours widely used", "Maximum 12 g a day"]},
            ]},
        ],
        "paeds": [
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["30 mg/kg IV (maximum adult dose) within 60 minutes before incision", "Redose every 4 hours during long surgery"]},
            ]},
            {"for": "Infection (over 1 month)", "routes": [
                {"route": "IV", "lines": ["25 to 50 mg/kg a day in 3 to 4 divided doses", "Severe infection: up to 100 mg/kg a day"]},
            ]},
        ],
        "paeds_note": "It is not recommended in premature infants or neonates by the label.",
        "renal": [
            "Give a normal first dose, then adjust by CrCl.",
            "CrCl 35 to 54 mL/min: full dose, at least 8-hourly",
            "CrCl 11 to 34 mL/min: half dose every 12 hours",
            "CrCl 10 mL/min or less: half dose every 18 to 24 hours",
            "For prophylaxis the single dose is unchanged, but lengthen the interval before redosing.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It is widely used, including at caesarean section, with no harm shown to the fetus.",
        ],
        "lactation": [
            "Very low levels enter milk, so it is compatible with breastfeeding.",
        ],
        "moa": "It binds penicillin-binding proteins and blocks cell-wall synthesis, which kills the bacteria. It covers MSSA and streptococci. It does not cover MRSA, enterococci or most Gram-negative hospital organisms.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea may occur.",
                "Rash and itching may occur.",
                "Phlebitis and pain at the injection site may occur.",
            ],
            "serious": [
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
                "High doses that are not reduced for kidney failure can cause seizures.",
                "Long courses can cause neutropenia or a positive Coombs test.",
            ],
        },
        "interactions": [
            "Probenecid raises its level.",
            "With warfarin the INR may rise.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to a cephalosporin.",
        ],
        "cautions": [
            "After a severe immediate reaction to penicillin the risk of a cross-reaction is low, because its side chain is different. Still take a careful history.",
            "Reduce treatment doses in kidney impairment.",
            "It is not for meningitis or ventriculitis.",
        ],
        "boxed": [],
        "admin": [
            "Inject it IV over 3 to 5 minutes, or infuse it in 50 to 100 mL.",
            "Time the prophylactic dose so that the infusion ends before incision.",
            "Where cefazolin is unavailable, Indian units often use cefuroxime by local policy.",
        ],
        "monitor": [
            "Ask about allergy before the first dose.",
            "Check kidney function on treatment courses.",
            "Check the blood count on long courses.",
        ],
        "refs": ["d06_cefazolin_pi", "bratzler"],
        "check": ["2 g every 8 hours for MSSA bacteraemia rests on clinical practice, not the label"],
    },
    "ceftriaxone": {
        "summary": "Ceftriaxone is a third-generation cephalosporin and the basis of treatment for community-acquired bacterial meningitis. The dose for the central nervous system, 2 g every 12 hours, is double the usual one, so write the indication on the prescription. It does not cover Pseudomonas, and is not enough alone for infection after neurosurgery or of a shunt.",
        "adult": [
            {"for": "Bacterial meningitis (CNS dose)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 12 hours (4 g a day)", "Add vancomycin where penicillin-resistant pneumococci are a concern", "Add ampicillin or amoxicillin if over 50 or immunocompromised (Listeria)", "Usual course 7 to 14 days by organism"]},
            ]},
            {"for": "Brain abscess (community-acquired, off-label)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 12 hours with metronidazole", "Usually 6 to 8 weeks guided by imaging"]},
            ]},
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["2 g IV single dose before incision (guideline); label 1 g", "Cefazolin is preferred for neurosurgery"]},
            ]},
            {"for": "Other serious infection (pneumonia, sepsis, pyelonephritis)", "routes": [
                {"route": "IV or IM", "lines": ["1 to 2 g once daily, or divided 12-hourly; maximum 4 g a day"]},
            ]},
        ],
        "paeds": [
            {"for": "Bacterial meningitis", "routes": [
                {"route": "IV", "lines": ["100 mg/kg first dose (maximum 4 g)", "Then 100 mg/kg a day (maximum 4 g) once daily or 12-hourly", "Not in premature or jaundiced neonates; use cefotaxime there"]},
            ]},
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["50 to 75 mg/kg single dose (maximum 2 g)"]},
            ]},
            {"for": "Other serious infection", "routes": [
                {"route": "IV or IM", "lines": ["50 to 75 mg/kg a day in 1 or 2 doses; maximum 2 g a day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No change is needed in kidney failure alone.",
            "Neurotoxicity has been reported in severe kidney impairment, so consider a lower dose.",
            "Dialysis does not remove it, so no extra dose is needed.",
        ],
        "hepatic": [
            "No change is needed in liver impairment alone.",
            "When both kidney and liver are impaired give no more than 2 g a day.",
        ],
        "pregnancy": [
            "It is widely used, with no harm shown to the fetus. Avoid it near term only if jaundice in the newborn is a concern.",
        ],
        "lactation": ["Levels in milk are low, and it is compatible with breastfeeding"],
        "moa": "It binds penicillin-binding proteins and blocks cell-wall synthesis. It covers pneumococci, meningococci, Haemophilus and many Enterobacterales, and penetrates inflamed meninges. It has no useful activity against Listeria, Pseudomonas, enterococci or MRSA.",
        "adverse": {
            "common": [
                "Diarrhoea and rash are common.",
                "Eosinophils and liver enzymes may rise.",
                "An IM injection hurts.",
            ],
            "serious": [
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
                "Sludge or stones of calcium ceftriaxone may form in the gallbladder and, rarely, in the kidney.",
                "Immune haemolytic anaemia is rare.",
                "Encephalopathy, myoclonus and non-convulsive status epilepticus occur, mostly in kidney failure.",
            ],
        },
        "interactions": [
            "Never mix it with IV fluids that contain calcium, or run them together in one line. In adults give them one after the other, with a flush between.",
            "The INR on warfarin may rise.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to a cephalosporin.",
            "Do not give it to a premature newborn up to 41 weeks postmenstrual age, or to a newborn with jaundice, because it displaces bilirubin.",
            "Do not give it to a newborn of 28 days or less who needs IV calcium, including parenteral nutrition.",
        ],
        "cautions": [
            "Take care after a severe immediate reaction to penicillin.",
            "It does not cover Pseudomonas, so do not rely on it alone after neurosurgery or for a shunt.",
            "Write \"meningitis\" on the prescription, so that nobody halves the dose.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it over 30 minutes, and over 60 minutes in newborns.",
            "Do not dilute it in Ringer's or Hartmann's solution.",
            "For IM use it may be mixed with lidocaine. Never give that solution IV.",
        ],
        "monitor": [
            "Follow the clinical response, temperature and, where indicated, the CSF.",
            "On long courses check blood count and liver tests.",
            "In kidney failure watch the mental state.",
            "Abdominal pain on a long course suggests biliary sludge.",
        ],
        "refs": ["tunkel", "ab_nice_men", "ab_ceftriaxone_pi", "ab_ceftriaxone_smpc", "bratzler", "ismp_lasa"],
        "check": ["Brain abscess regimen and duration rest on general teaching, not a primary label"],
    },
    "cefuroxime": {
        "summary": "Cefuroxime is a second-generation cephalosporin for surgical prophylaxis and for respiratory, skin and urinary infections. Indian units widely use it for neurosurgical prophylaxis where cefazolin is unavailable. It is not a first choice for meningitis.",
        "adult": [
            {"for": "Surgical prophylaxis (including neurosurgery by local policy)", "routes": [
                {"route": "IV", "lines": ["1.5 g IV 30 to 60 minutes before incision", "Redose every 4 hours during long surgery", "Stop within 24 hours"]},
            ]},
            {"for": "Bacterial meningitis (not first choice)", "routes": [
                {"route": "IV", "lines": ["Up to 3 g every 8 hours (label maximum)", "Ceftriaxone is preferred: slower CSF sterilisation reported with cefuroxime"]},
            ]},
            {"for": "Other infection (pneumonia, skin, urinary, bone)", "routes": [
                {"route": "IV or IM", "lines": ["750 mg to 1.5 g every 8 hours", "Life-threatening infection: 1.5 g every 6 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["50 mg/kg single dose (maximum 1.5 g)"]},
            ]},
            {"for": "Infection (over 3 months)", "routes": [
                {"route": "IV", "lines": ["50 to 100 mg/kg a day in divided doses every 6 to 8 hours", "Bone and joint: 150 mg/kg a day every 8 hours", "Meningitis (label, not preferred): 200 to 240 mg/kg a day every 6 to 8 hours"]},
            ]},
        ],
        "paeds_note": "It is not established under 3 months of age.",
        "renal": [
            "CrCl above 20 mL/min: usual dose",
            "CrCl 10 to 20 mL/min: 750 mg every 12 hours",
            "CrCl under 10 mL/min: 750 mg every 24 hours",
            "On haemodialysis give an extra dose after each session.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Neither animal studies nor wide clinical use has shown harm to the fetus. Use it when it is needed.",
        ],
        "lactation": [
            "It passes into milk in small amounts and is generally compatible with breastfeeding.",
        ],
        "moa": "It binds penicillin-binding proteins and inhibits cell-wall synthesis. It covers MSSA, streptococci, Haemophilus and some Enterobacterales. It does not cover Pseudomonas, anaerobes, enterococci or MRSA.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea may occur.",
                "A rash may appear.",
                "Eosinophils and liver enzymes may rise for a time.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
                "Hearing loss has been reported in children treated for meningitis.",
                "High doses in kidney failure can cause seizures.",
            ],
        },
        "interactions": [
            "Probenecid raises its level.",
            "With loop diuretics and aminoglycosides watch kidney function at high doses.",
            "Do not mix it in the same bag as aminoglycosides.",
        ],
        "contra": [
            "Do not give it in allergy to cephalosporins.",
        ],
        "cautions": [
            "Take care after a severe immediate reaction to penicillin.",
            "Adjust the dose in kidney impairment.",
        ],
        "boxed": [],
        "admin": [
            "Inject it IV over 3 to 5 minutes, or infuse it.",
            "The reconstituted solution lasts 24 hours at room temperature.",
        ],
        "monitor": [
            "Ask about allergy before the first dose.",
            "Check kidney function to choose the dose.",
        ],
        "refs": ["ab_cefuroxime_pi", "bratzler", "ismp_lasa"],
        "check": ["Neurosurgical use in Indian units is local practice, not a guideline recommendation"],
    },
    "cefepime": {
        "summary": "Cefepime is a fourth-generation cephalosporin that covers Pseudomonas. With vancomycin it is used for empirical treatment of meningitis, ventriculitis and drain infections after neurosurgery.",
        "adult": [
            {"for": "Healthcare-associated ventriculitis or meningitis, shunt or drain infection (CNS dose)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 8 hours (6 g a day), with vancomycin", "Not a US-labelled indication; dose from the Infectious Diseases Society of America 2017 guideline", "Remove infected hardware where possible"]},
            ]},
            {"for": "Febrile neutropenia (empirical)", "routes": [
                {"route": "IV", "lines": ["2 g every 8 hours"]},
            ]},
            {"for": "Pneumonia or complicated intra-abdominal infection", "routes": [
                {"route": "IV", "lines": ["1 to 2 g every 8 to 12 hours; 2 g every 8 hours for Pseudomonas", "Intra-abdominal: with metronidazole"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis or ventriculitis", "routes": [
                {"route": "IV", "lines": ["50 mg/kg every 8 hours (150 mg/kg a day); maximum 2 g a dose"]},
            ]},
            {"for": "Febrile neutropenia or Pseudomonas pneumonia (2 months to 16 years)", "routes": [
                {"route": "IV", "lines": ["50 mg/kg every 8 hours; maximum adult dose"]},
            ]},
            {"for": "Pneumonia, urinary or skin infection", "routes": [
                {"route": "IV", "lines": ["50 mg/kg every 12 hours"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "These changes are for the regimen of 2 g every 8 hours.",
            "CrCl 30 to 60 mL/min: 2 g every 12 hours",
            "CrCl 11 to 29 mL/min: 2 g every 24 hours",
            "CrCl under 11 mL/min: 1 g every 24 hours",
            "On haemodialysis give 1 g every 24 hours, after dialysis on dialysis days.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Cephalosporins have shown no increased risk. Use it when it is needed.",
        ],
        "lactation": [
            "Very small amounts enter milk, so it is compatible with breastfeeding.",
        ],
        "moa": "It inhibits cell-wall synthesis and resists many beta-lactamases better than third-generation drugs. It covers Pseudomonas, Enterobacterales and MSSA. It does not cover MRSA, enterococci, Listeria or anaerobes.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea may occur.",
                "A rash may appear.",
                "The Coombs test may be positive, and liver enzymes may rise.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Neurotoxicity can cause encephalopathy, aphasia, myoclonus, seizures and non-convulsive status epilepticus, and is sometimes fatal.",
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
            ],
        },
        "interactions": [
            "Aminoglycosides and loop diuretics add to kidney toxicity.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to a cephalosporin, penicillin or other beta-lactam.",
        ],
        "cautions": [
            "The risk of neurotoxicity is highest in kidney impairment and older age.",
            "If a patient becomes confused or drowsy on cefepime, think of neurotoxicity or NCSE and get an EEG.",
            "Gram-negatives resistant to carbapenems are common in Indian ICUs, so choose by the local antibiogram.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it IV over about 30 minutes.",
            "Some ICUs use an extended infusion by local protocol.",
        ],
        "monitor": [
            "Check kidney function before and during treatment.",
            "Follow mental state, and get an EEG for confusion or reduced consciousness.",
            "In ventriculitis follow CSF cultures.",
        ],
        "refs": ["ab_idsa2017", "tunkel", "ab_cefepime_pi"],
        "check": [],
    },
    "ceftazidime": {
        "summary": "Ceftazidime is a third-generation cephalosporin that covers Pseudomonas. It is used with vancomycin for meningitis and ventriculitis after neurosurgery, and for Pseudomonas meningitis.",
        "adult": [
            {"for": "Healthcare-associated ventriculitis or meningitis, Pseudomonas meningitis (CNS dose)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 8 hours (6 g a day)", "Combine with vancomycin for empirical cover (weak Gram-positive activity)"]},
            ]},
            {"for": "Other serious infection (pneumonia, neutropenic fever, intra-abdominal)", "routes": [
                {"route": "IV", "lines": ["Usual 1 g every 8 to 12 hours", "Severe or life-threatening: 2 g every 8 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis or ventriculitis", "routes": [
                {"route": "IV", "lines": ["Neonates 0 to 7 days: 100 to 150 mg/kg a day every 8 to 12 hours", "Neonates 8 to 28 days: 150 mg/kg a day every 8 hours", "Infants and children: 150 to 200 mg/kg a day every 8 hours; maximum 6 g a day"]},
            ]},
            {"for": "Other infection", "routes": [
                {"route": "IV", "lines": ["Neonates: 30 mg/kg every 12 hours", "1 month to 12 years: 30 to 50 mg/kg every 8 hours; maximum 6 g a day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Consider a loading dose of 1 g.",
            "CrCl 31 to 50 mL/min: 1 g every 12 hours",
            "CrCl 16 to 30 mL/min: 1 g every 24 hours",
            "CrCl 6 to 15 mL/min: 500 mg every 24 hours; under 5 mL/min every 48 hours",
            "On haemodialysis give 1 g after each session.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It caused no harm in animal studies. Use it when it is clearly needed.",
        ],
        "lactation": ["Levels in milk are low, and it is compatible with breastfeeding"],
        "moa": "It inhibits cell-wall synthesis and is strong against Pseudomonas and Enterobacterales. It is weak against Gram-positives, and does not act on MRSA, enterococci, Listeria or anaerobes.",
        "adverse": {
            "common": [
                "Diarrhoea may occur.",
                "A rash may appear.",
                "Eosinophils may rise, and the Coombs test may be positive.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "High levels in kidney impairment can cause seizures, encephalopathy, myoclonus and non-convulsive status.",
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
            ],
        },
        "interactions": [
            "Aminoglycosides and loop diuretics add to kidney toxicity.",
            "Chloramphenicol may oppose it.",
            "Do not mix it with aminoglycosides or vancomycin in the same bag. Flush the line between them.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to a cephalosporin.",
        ],
        "cautions": [
            "Reduce the dose in kidney impairment to avoid neurotoxicity.",
            "Many ESBL organisms are resistant, so check susceptibility.",
        ],
        "boxed": [],
        "admin": [
            "Inject it IV over 3 to 5 minutes, or infuse it over 15 to 30 minutes.",
            "Reconstitution releases gas, so vent the vial as directed.",
        ],
        "monitor": [
            "Check kidney function to choose the dose.",
            "In kidney impairment follow mental state.",
            "In ventriculitis follow CSF cultures.",
        ],
        "refs": ["ab_idsa2017", "tunkel", "ab_ceftazidime_pi", "ismp_lasa"],
        "check": [],
    },
    "meropenem": {
        "summary": "Meropenem is a carbapenem that covers most Gram-negative, Gram-positive and anaerobic bacteria. It is used for meningitis and ventriculitis after neurosurgery and for organisms that produce ESBL. It makes the valproate level collapse within a day, and seizures may break through. Change the antiseizure medicine, because a higher dose of valproate does not help. Keep the drug for resistant organisms.",
        "adult": [
            {"for": "Bacterial meningitis and ventriculitis (CNS dose)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 8 hours (6 g a day)", "With vancomycin for empirical healthcare-associated ventriculitis", "Usually infused over 30 minutes; extended infusion by local protocol"]},
            ]},
            {"for": "Brain abscess after neurosurgery or with resistant organisms", "routes": [
                {"route": "IV", "lines": ["2 g IV every 8 hours, with vancomycin if MRSA is possible"]},
            ]},
            {"for": "Other serious infection (intra-abdominal, pneumonia, sepsis)", "routes": [
                {"route": "IV", "lines": ["1 g every 8 hours", "Complicated skin infection: 500 mg every 8 hours (1 g if Pseudomonas)"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis or ventriculitis (3 months and older)", "routes": [
                {"route": "IV", "lines": ["40 mg/kg every 8 hours; maximum 2 g a dose", "Over 50 kg: 2 g every 8 hours"]},
            ]},
            {"for": "Intra-abdominal infection", "routes": [
                {"route": "IV", "lines": ["3 months and older: 20 mg/kg every 8 hours (maximum 1 g)", "Neonates under 32 weeks gestation: 20 mg/kg every 12 hours if under 2 weeks old, every 8 hours after", "Neonates 32 weeks or more: 20 mg/kg every 8 hours under 2 weeks old, 30 mg/kg every 8 hours after"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "CrCl 26 to 50 mL/min: full dose every 12 hours",
            "CrCl 10 to 25 mL/min: half dose every 12 hours",
            "CrCl under 10 mL/min: half dose every 24 hours",
            "Data on dialysis are limited. Give the dose after haemodialysis.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Human data are insufficient, and it caused no malformations in animals. Use it when it is clearly needed.",
        ],
        "lactation": [
            "It passes into milk. Weigh the benefit, and watch the infant for diarrhoea.",
        ],
        "moa": "It inhibits cell-wall synthesis and resists most ESBLs and AmpC enzymes. It covers Pseudomonas, Enterobacterales, anaerobes and some Acinetobacter. It does not cover MRSA, Enterococcus faecium or bacteria that make carbapenemase.",
        "adverse": {
            "common": [
                "Diarrhoea, nausea, rash and itching may occur.",
                "Liver enzymes and platelets may rise.",
                "The injection site may be inflamed.",
            ],
            "serious": [
                "Seizures occur mainly in brain disease, meningitis or kidney impairment.",
                "Seizures may break through in a patient on valproate.",
                "Anaphylaxis and severe skin reactions can occur.",
                "Clostridioides difficile infection can follow.",
            ],
        },
        "interactions": [
            "Valproate levels fall rapidly. Avoid the combination and switch the antiseizure medicine.",
            "Probenecid raises the meropenem level.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to a carbapenem or a severe reaction to another beta-lactam.",
        ],
        "cautions": [
            "Reserve it for resistant organisms. Resistance to carbapenems is a major problem in Indian intensive care units.",
            "Adjust the dose in kidney impairment and older age.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it over 15 to 30 minutes. A 1 g dose may be given as a bolus over 3 to 5 minutes.",
            "An infusion in saline is stable for only about 1 hour at room temperature.",
            "Do not mix it with other drugs.",
        ],
        "monitor": [
            "Check kidney function to choose the dose.",
            "Watch for seizures, above all in brain disease.",
            "If valproate could not be avoided, check its level and seizure control.",
        ],
        "refs": ["ab_idsa2017", "tunkel", "ab_nice_men", "ab_meropenem_pi", "ab_meropenem_smpc"],
        "check": ["Meropenem for post-neurosurgical brain abscess rests on general teaching"],
    },
    "piperacillin-tazobactam": {
        "summary": "Piperacillin-tazobactam is a penicillin with a beta-lactamase inhibitor that covers Pseudomonas. It treats hospital pneumonia and intra-abdominal and soft tissue infection. It is not recommended for meningitis or ventriculitis.",
        "adult": [
            {"for": "CNS infection", "routes": [
                {"route": "It is not recommended", "lines": ["Not among Infectious Diseases Society of America 2017 agents for meningitis or ventriculitis; use cefepime, ceftazidime or meropenem"]},
            ]},
            {"for": "Hospital-acquired pneumonia", "routes": [
                {"route": "IV", "lines": ["4.5 g every 6 hours, infused over 30 minutes", "Extended 4-hour infusion of 4.5 g every 8 hours is used by many ICUs"]},
            ]},
            {"for": "Intra-abdominal, skin and other infection", "routes": [
                {"route": "IV", "lines": ["3.375 g every 6 hours, or 4.5 g every 8 hours", "Usual course 7 to 10 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Appendicitis or peritonitis (up to 40 kg)", "routes": [
                {"route": "IV", "lines": ["2 to 9 months: 90 mg/kg (80 mg piperacillin) every 8 hours", "Over 9 months: 112.5 mg/kg (100 mg piperacillin) every 8 hours"]},
            ]},
            {"for": "Hospital-acquired pneumonia (up to 40 kg)", "routes": [
                {"route": "IV", "lines": ["2 to 9 months: 90 mg/kg every 6 hours", "Over 9 months: 112.5 mg/kg every 6 hours", "Over 40 kg: adult dose"]},
            ]},
        ],
        "paeds_note": "No paediatric kidney dosing has been set.",
        "renal": [
            "CrCl 20 to 40 mL/min: 2.25 g every 6 hours (pneumonia 3.375 g every 6 hours)",
            "CrCl under 20 mL/min: 2.25 g every 8 hours (pneumonia 2.25 g every 6 hours)",
            "On haemodialysis give 2.25 g every 12 hours (every 8 hours in pneumonia), plus 0.75 g after each session.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It crosses the placenta, and human data are limited. Penicillins are generally used when needed.",
        ],
        "lactation": [
            "Small amounts of piperacillin pass into milk, and it is generally compatible with breastfeeding.",
        ],
        "moa": "Piperacillin blocks cell-wall synthesis, and tazobactam inhibits many beta-lactamases. The pair covers Pseudomonas, Enterobacterales, anaerobes and ampicillin-sensitive enterococci. It is unreliable for ESBL bacteraemia.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea are common.",
                "A rash may appear.",
                "Potassium may fall, and liver enzymes may rise.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Anaphylaxis and severe skin reactions can occur.",
                "Clostridioides difficile infection can follow.",
                "High doses in kidney impairment can cause seizures or overexcite nerve and muscle.",
                "Long courses can cause bleeding, leukopenia or neutropenia.",
                "Acute kidney injury can occur in critical illness, more often with vancomycin.",
                "Haemophagocytic lymphohistiocytosis is rare.",
            ],
        },
        "interactions": [
            "Vancomycin adds to acute kidney injury.",
            "It prolongs the block from non-depolarising neuromuscular blockers such as vecuronium.",
            "It reduces methotrexate clearance.",
            "With heparin and oral anticoagulants check coagulation more often.",
            "Aminoglycosides are inactivated if they are mixed in the same bag.",
        ],
        "contra": [
            "Do not give it in allergy to penicillins, cephalosporins or beta-lactamase inhibitors.",
        ],
        "cautions": [
            "It carries 2.84 mmol of sodium per gram of piperacillin.",
            "It is very widely used in Indian hospitals, so choose by the local antibiogram.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it IV over 30 minutes, or longer by local protocol.",
            "Give aminoglycosides separately.",
        ],
        "monitor": [
            "Check kidney function, especially with vancomycin.",
            "Check the blood count on courses over 21 days.",
            "Check electrolytes, including potassium and sodium.",
        ],
        "refs": ["ab_piptaz_pi", "ab_idsa2017", "bratzler"],
        "check": ["Extended-infusion 4.5 g every 8 hours is practice-based, not in the US label"],
    },
    "vancomycin": {
        "summary": "Vancomycin kills Gram-positive bacteria, including methicillin-resistant Staphylococcus aureus and coagulase-negative staphylococci, which cause most shunt and drain infections. It is added to ceftriaxone in meningitis where resistant pneumococci are a concern. It enters CSF poorly, so ventriculitis may need an intraventricular dose as well. Kidney injury is the main risk, and dosing has to follow levels.",
        "adult": [
            {"for": "Meningitis and ventriculitis (CNS dose)", "routes": [
                {"route": "IV", "lines": ["30 to 60 mg/kg a day IV in 2 to 3 divided doses (every 8 to 12 hours)", "Keep trough 15 to 20 mg/L (Infectious Diseases Society of America 2017)", "Combine with ceftriaxone (community) or cefepime, ceftazidime or meropenem (healthcare-associated)"]},
                {"route": "Intraventricular (specialist)", "lines": ["10 to 20 mg once daily via the drain, with IV therapy, preservative-free", "Clamp the drain 15 to 60 minutes after the dose", "Adjust by CSF levels and drain output"]},
            ]},
            {"for": "Neurosurgical prophylaxis (MRSA carrier or severe beta-lactam allergy)", "routes": [
                {"route": "IV", "lines": ["15 mg/kg IV, starting within 120 minutes before incision", "Infuse over 1 to 2 hours; no intraoperative redose usually needed"]},
            ]},
            {"for": "Serious MRSA infection (bacteraemia, pneumonia, osteomyelitis)", "routes": [
                {"route": "IV", "lines": ["Loading 20 to 35 mg/kg (actual body weight, maximum 3 g) in the critically ill", "Then 15 to 20 mg/kg every 8 to 12 hours, aiming for AUC 400 to 600 mg·h/L", "Obesity: loading 20 to 25 mg/kg actual weight, maximum 3 g; most need no more than 4.5 g a day"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis and ventriculitis", "routes": [
                {"route": "IV", "lines": ["Neonates 0 to 7 days: 20 to 30 mg/kg a day every 8 to 12 hours", "Neonates 8 to 28 days: 30 to 45 mg/kg a day every 6 to 8 hours", "Infants and children: 60 mg/kg a day every 6 hours"]},
            ]},
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["15 mg/kg within 120 minutes before incision"]},
            ]},
            {"for": "Other serious infection", "routes": [
                {"route": "IV", "lines": ["Suspected serious MRSA, 3 months to under 12 years: 60 to 80 mg/kg a day every 6 hours, maximum 3.6 g a day (2020 consensus)", "Suspected serious MRSA, 12 years and over: 60 to 70 mg/kg a day every 6 to 8 hours, maximum 3.6 g a day", "Most children need no more than 3 g a day; check levels early above 2 g", "1 month and older: 10 mg/kg every 6 hours (label); adjust by levels", "Neonates: 15 mg/kg first dose, then 10 mg/kg every 12 hours in week 1, every 8 hours to 1 month"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Give a first dose of at least 15 mg/kg whatever the kidney function.",
            "Then adjust the dose and interval to levels.",
            "In anuria give about 15 mg/kg, then repeat by level.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Data from the second and third trimesters show no harm. Use it when it is needed and monitor levels.",
        ],
        "lactation": [
            "It passes into milk, but the infant absorbs little by mouth, so it is generally compatible.",
        ],
        "moa": "It binds the D-alanyl-D-alanine end of cell-wall precursors and blocks cell-wall synthesis. It works only against Gram-positive organisms, including MRSA. It penetrates CSF poorly unless the meninges are inflamed.",
        "adverse": {
            "common": [
                "A fast infusion causes flushing, itching and hypotension.",
                "Phlebitis and rash may occur.",
            ],
            "serious": [
                "Acute kidney injury is more likely with high troughs.",
                "Hearing may be damaged.",
                "White cells and platelets may fall, and recover when it stops.",
                "DRESS and other severe skin reactions can occur.",
                "Clostridioides difficile infection can follow.",
            ],
        },
        "interactions": [
            "Piperacillin-tazobactam with it causes more kidney injury.",
            "Aminoglycosides, amphotericin B, colistin and contrast add to the damage to kidneys and hearing.",
            "With anaesthetic drugs there is more flushing and hypotension. Finish the infusion before induction.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity to vancomycin.",
        ],
        "cautions": [
            "Take care in kidney impairment, older age and existing hearing loss.",
            "Flushing during the infusion is not an allergy. Slow the rate.",
        ],
        "boxed": [],
        "admin": [
            "Infuse each dose over at least 60 minutes, at 10 mg/minute or slower.",
            "Dilute it to 5 mg/mL, or up to 10 mg/mL when fluid is restricted.",
            "Use a solution without preservative for an intraventricular dose.",
        ],
        "monitor": [
            "For infection of the central nervous system, take a trough before the 4th dose and aim for 15 to 20 mg/L.",
            "For other serious staphylococcal infection, use the AUC, from software or from two levels.",
            "Check creatinine at least every 2 to 3 days.",
            "On long courses check blood count and hearing.",
        ],
        "refs": ["ab_idsa2017", "tunkel", "ab_vanco2020", "bratzler", "ab_vancomycin_pi"],
        "check": ["Intraventricular dose range 10 to 20 mg is from the Infectious Diseases Society of America 2017 table. Confirm against the full guideline before use"],
    },
    "linezolid": {
        "summary": "Linezolid is active against MRSA, VRE and other resistant Gram-positive bacteria. It enters CSF well and is well absorbed by mouth. It is an alternative to vancomycin for staphylococcal ventriculitis and shunt infection.",
        "adult": [
            {"for": "Ventriculitis, meningitis or shunt infection (CNS dose, off-label)", "routes": [
                {"route": "IV or oral", "lines": ["600 mg every 12 hours", "Use when vancomycin fails, cannot be used or the MIC is high"]},
            ]},
            {"for": "Brain abscess with MRSA (off-label)", "routes": [
                {"route": "IV or oral", "lines": ["600 mg every 12 hours; watch counts and vision on long courses"]},
            ]},
            {"for": "Pneumonia, complicated skin infection, VRE infection", "routes": [
                {"route": "IV or oral", "lines": ["600 mg every 12 hours for 10 to 14 days", "VRE: 14 to 28 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis, ventriculitis and other serious infection", "routes": [
                {"route": "IV or oral", "lines": ["Birth to 11 years: 10 mg/kg every 8 hours", "Preterm under 34 weeks, under 7 days old: start 10 mg/kg every 12 hours; all neonates 8-hourly by day 7", "12 years and older: 600 mg every 12 hours"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Metabolites accumulate in severe impairment.",
            "On haemodialysis give the dose after dialysis.",
            "Thrombocytopenia is more frequent in severe kidney impairment.",
        ],
        "hepatic": [
            "No dose change is needed. Thrombocytopenia is more frequent in moderate to severe liver impairment.",
        ],
        "pregnancy": [
            "Case reports have shown no birth defects from it. Use it if needed.",
        ],
        "lactation": [
            "It passes into milk, and the infant receives about 6 to 9% of an infant dose. Watch for diarrhoea and vomiting.",
        ],
        "moa": "It binds the 50S ribosomal subunit and stops the initiation complex forming, so bacteria cannot make proteins. It stops staphylococci and enterococci growing without killing them. It is also a weak, reversible MAO inhibitor.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea are common.",
                "Headache may occur.",
                "Liver enzymes may rise.",
            ],
            "serious": [
                "Platelets and haemoglobin can fall, more often after 2 weeks.",
                "Peripheral and optic neuropathy can occur, mainly beyond 28 days.",
                "Serotonin syndrome can occur with serotonergic drugs.",
                "Lactic acidosis can occur.",
                "Seizures, hyponatraemia (SIADH) and, in diabetes, hypoglycaemia can occur.",
            ],
        },
        "interactions": [
            "SSRIs, SNRIs, tricyclics, triptans, pethidine and methylene blue can cause serotonin syndrome with it.",
            "With sympathomimetics and vasopressors (pseudoephedrine, dopamine and adrenaline) blood pressure rises, so titrate them carefully.",
            "Large amounts of food rich in tyramine can raise blood pressure.",
            "Rifampicin lowers its level.",
            "With insulin and oral hypoglycaemic drugs glucose can fall too low.",
        ],
        "contra": [
            "Do not give it with an MAO inhibitor or within 2 weeks of one.",
            "Do not give it to a patient with known hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in existing myelosuppression.",
            "Take care in uncontrolled hypertension, phaeochromocytoma, carcinoid and thyrotoxicosis.",
            "Check vision in courses over 28 days.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it IV over 30 to 120 minutes. The dose stays the same when changing to oral.",
            "Do not add other drugs to the bag, and flush shared lines.",
        ],
        "monitor": [
            "Check the full blood count every week.",
            "Check visual acuity and colour vision on courses beyond 28 days.",
            "Check sodium, glucose and lactate when there is a reason.",
            "With serotonergic drugs look for signs of serotonin toxicity.",
        ],
        "refs": ["ab_idsa2017", "ab_linezolid_pi", "ismp_lasa"],
        "check": ["Use for MRSA brain abscess rests on general teaching"],
    },
    "metronidazole": {
        "summary": "Metronidazole kills anaerobic bacteria and enters abscesses and CSF well. With a cephalosporin it is standard treatment for a brain abscess. Nearly all of an oral dose is absorbed, so change to tablets when the patient can swallow. On the long courses that an abscess needs, watch for unsteadiness, slurred speech and numbness, which are signs of toxicity.",
        "adult": [
            {"for": "Brain abscess and other anaerobic CNS infection", "routes": [
                {"route": "IV", "lines": ["Label: 15 mg/kg loading, then 7.5 mg/kg every 6 hours (about 500 mg), each over 1 hour", "UK practice: 500 mg every 8 hours", "Maximum 4 g a day; combine with ceftriaxone or cefotaxime", "Switch to oral (same dose) when absorbing"]},
            ]},
            {"for": "Surgical prophylaxis (contaminated surgery, with a cephalosporin)", "routes": [
                {"route": "IV", "lines": ["500 mg IV before incision (guideline); UK SmPC allows 1 to 1.5 g", "No redose needed for most procedures"]},
            ]},
            {"for": "Intra-abdominal infection and Clostridioides difficile (oral)", "routes": [
                {"route": "IV or oral", "lines": ["500 mg every 8 hours IV or orally, usually 7 to 10 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Anaerobic infection including brain abscess", "routes": [
                {"route": "IV", "lines": ["8 weeks to 12 years: 7.5 mg/kg every 8 hours; up to 40 mg/kg a day in severe infection", "Under 8 weeks: 15 mg/kg once daily or 7.5 mg/kg every 12 hours", "Under 4 months (US label): 15 mg/kg load, then 7.5 mg/kg every 6 to 12 hours by postmenstrual age"]},
            ]},
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["15 mg/kg before incision (guideline); UK SmPC 20 to 30 mg/kg under 12 years", "Newborns under 40 weeks gestation: 10 mg/kg single dose"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No routine reduction is needed, even in anuria.",
            "On haemodialysis give the dose after the session.",
        ],
        "hepatic": [
            "In severe impairment or hepatic encephalopathy reduce the dose, and monitor levels if available.",
            "In Cockayne syndrome it has caused severe and sometimes fatal liver failure.",
        ],
        "pregnancy": [
            "It crosses the placenta, with no malformations shown. Use it when it is clearly needed.",
        ],
        "lactation": [
            "Milk levels are similar to those in plasma. The UK label advises stopping either breastfeeding or the drug.",
        ],
        "moa": "Inside anaerobic cells it is reduced to reactive intermediates that break DNA. It kills anaerobic bacteria and protozoa and has no activity against aerobes.",
        "adverse": {
            "common": [
                "A metallic taste, nausea and loss of appetite are common.",
                "The urine may turn dark, which is harmless.",
                "Headache and dizziness may occur.",
            ],
            "serious": [
                "Encephalopathy, often cerebellar, shows as a signal change in the dentate nuclei on MRI.",
                "Long courses can damage peripheral nerves and the optic nerve.",
                "Seizures and aseptic meningitis are reported.",
                "Severe liver injury occurs in Cockayne syndrome.",
                "White cells may fall on long courses.",
            ],
        },
        "interactions": [
            "Alcohol causes flushing, vomiting and palpitations. Avoid it during treatment and for 3 days after.",
            "Disulfiram with it can cause psychosis.",
            "The INR on warfarin rises.",
            "Levels of lithium and busulfan may rise.",
            "Phenytoin and phenobarbital lower its level, and it may raise that of phenytoin.",
        ],
        "contra": [
            "Do not give it within 2 weeks of disulfiram.",
            "Do not give it in Cockayne syndrome.",
            "Do not give it to a patient with hypersensitivity to nitroimidazoles.",
        ],
        "cautions": [
            "On courses longer than 10 days, as in brain abscess, watch for unsteadiness, neuropathy and confusion.",
            "Take care in active disease of the brain, epilepsy and severe liver disease.",
        ],
        "boxed": [
            "It causes cancer in mice and rats, so avoid unnecessary use and keep to recognised indications.",
        ],
        "admin": [
            "Infuse 500 mg in 100 mL over 20 to 60 minutes. No dilution is needed.",
            "Do not add other drugs to the bag.",
        ],
        "monitor": [
            "On long courses ask about unsteadiness, slurred speech and numbness, and check the blood count.",
            "Check liver tests in liver disease.",
            "Check the INR in a patient on warfarin.",
        ],
        "refs": ["ab_metronidazole_pi", "d06_metro_smpc", "bratzler", "ismp_lasa"],
        "check": ["Brain abscess duration and combination follow general teaching. No primary label covers it"],
    },
    "ampicillin": {
        "summary": "Ampicillin is an aminopenicillin. In empirical treatment of meningitis it covers Listeria in neonates, adults over 50 and the immunocompromised. It is also first line for Listeria and enterococcal infection.",
        "adult": [
            {"for": "Bacterial meningitis including Listeria (CNS dose)", "routes": [
                {"route": "IV", "lines": ["2 g IV every 4 hours (12 g a day)", "Label weight-based: 150 to 200 mg/kg a day divided every 3 to 4 hours", "Listeria: at least 21 days; consider adding gentamicin"]},
            ]},
            {"for": "Surgical prophylaxis (selected procedures)", "routes": [
                {"route": "IV", "lines": ["2 g IV before incision; redose every 2 hours"]},
            ]},
            {"for": "Other infection (respiratory, urinary, soft tissue)", "routes": [
                {"route": "IV or IM", "lines": ["40 kg or more: 250 to 500 mg every 6 hours; higher for severe infection"]},
            ]},
        ],
        "paeds": [
            {"for": "Meningitis and sepsis", "routes": [
                {"route": "IV", "lines": ["Neonates 0 to 7 days: 150 mg/kg a day every 8 hours", "Neonates 8 to 28 days: 200 mg/kg a day every 6 to 8 hours", "Infants and children: 300 to 400 mg/kg a day every 6 hours; maximum 12 g a day"]},
            ]},
            {"for": "Surgical prophylaxis", "routes": [
                {"route": "IV", "lines": ["50 mg/kg (maximum 2 g)"]},
            ]},
            {"for": "Other infection (under 40 kg)", "routes": [
                {"route": "IV or IM", "lines": ["25 to 50 mg/kg a day in divided doses every 6 to 8 hours"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The US label gives no kidney table. In severe impairment reduce it with advice from pharmacy.",
            "Haemodialysis removes it, so give it after the session.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It is widely used, with no harm shown to the fetus. It is the first choice for Listeria in pregnancy.",
        ],
        "lactation": [
            "Trace amounts enter milk, so it is compatible with breastfeeding.",
        ],
        "moa": "It binds penicillin-binding proteins and blocks cell-wall synthesis. It covers Listeria, enterococci, streptococci and some Gram-negatives. Beta-lactamases destroy it.",
        "adverse": {
            "common": [
                "Diarrhoea and nausea may occur.",
                "A maculopapular rash may appear, and is very common in infectious mononucleosis.",
                "Eosinophils may rise.",
            ],
            "serious": [
                "Anaphylaxis can occur.",
                "Clostridioides difficile infection can follow.",
                "Rapid injection, or very high doses in kidney failure, can cause seizures.",
                "Interstitial nephritis is rare.",
            ],
        },
        "interactions": [
            "Allopurinol makes rashes more frequent.",
            "Probenecid delays its excretion.",
            "It is often combined with aminoglycosides, but never mix them in the same bag or line.",
            "It reduces methotrexate clearance.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to any penicillin.",
        ],
        "cautions": [
            "In penicillin allergy co-trimoxazole is the usual alternative for Listeria. Ask for infection advice.",
            "In meningitis keep strictly to a dose every 4 hours.",
            "UK practice uses IV amoxicillin interchangeably.",
        ],
        "boxed": [],
        "admin": [
            "Inject doses of 1 to 2 g IV over at least 10 to 15 minutes. A rapid injection can cause seizures.",
            "Or dilute and infuse it. In most fluids use it within 1 hour of preparation.",
            "It is not stable in glucose for long, so prefer sodium chloride 0.9%.",
        ],
        "monitor": [
            "Ask about allergy.",
            "Check kidney function on high-dose courses.",
            "Check the blood count on long courses.",
        ],
        "refs": ["tunkel", "ab_idsa2017", "ab_nice_men", "ab_ampicillin_pi", "bratzler"],
        "check": ["Adding gentamicin for Listeria meningitis is guideline-optional. Local practice varies"],
    },
    "aciclovir": {
        "summary": "Aciclovir must be started at once whenever herpes simplex encephalitis is suspected, before the scan and the lumbar puncture. Treatment has brought mortality down sharply, and delay leaves survivors with memory loss. It also treats encephalitis from varicella-zoster virus. It can crystallise in the kidneys, so keep the patient well hydrated and infuse each dose over an hour.",
        "adult": [
            {"for": "Herpes simplex encephalitis (suspected or proven)", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg every 8 hours, each over at least 1 hour", "14 to 21 days (Infectious Diseases Society of America 2008); label gives 10 days", "Dose on ideal body weight in obesity", "Keep well hydrated"]},
            ]},
            {"for": "Varicella-zoster encephalitis or disseminated zoster", "routes": [
                {"route": "IV infusion", "lines": ["10 to 15 mg/kg every 8 hours for 10 to 14 days (Infectious Diseases Society of America 2008)", "Immunocompromised zoster (label): 10 mg/kg every 8 hours for 7 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Herpes simplex encephalitis (3 months to 12 years)", "routes": [
                {"route": "IV infusion", "lines": ["20 mg/kg every 8 hours, each over 1 hour, in the US label. The UK label uses 500 mg/m2 every 8 hours", "Some children's hospitals use 10 to 15 mg/kg every 8 hours, because kidney injury is more frequent at the higher dose. Follow your unit and keep the child well hydrated", "The label gives 10 days, and guidelines give 14 to 21 days"]},
            ]},
            {"for": "Neonatal herpes simplex", "routes": [
                {"route": "IV infusion", "lines": ["Postmenstrual age 34 weeks or more: 20 mg/kg every 8 hours for 21 days", "Under 34 weeks: 20 mg/kg every 12 hours for 21 days"]},
            ]},
            {"for": "Varicella-zoster in immunocompromised children (under 12 years)", "routes": [
                {"route": "IV infusion", "lines": ["20 mg/kg every 8 hours for 7 days"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["CrCl 25 to 50 mL/min: full dose every 12 hours", "CrCl 10 to 25 mL/min: full dose every 24 hours", "CrCl under 10 mL/min: half dose every 24 hours", "Haemodialysis: give the dose after each session"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Registry data show no rise in birth defects. Give it when it is indicated, because herpes simplex encephalitis is life-threatening.",
        ],
        "lactation": [
            "It passes into milk at low doses for the infant and is generally compatible with breastfeeding.",
        ],
        "moa": "Viral thymidine kinase and then host enzymes phosphorylate it to aciclovir triphosphate, which blocks viral DNA polymerase and ends the DNA chain. It therefore acts mainly in infected cells.",
        "adverse": {
            "common": [
                "Nausea, vomiting and rash may occur.",
                "Phlebitis is common at the infusion site.",
                "Creatinine often rises a little.",
            ],
            "serious": [
                "Crystals can cause acute kidney injury, more often after a bolus or with dehydration.",
                "Confusion, tremor, hallucinations and seizures occur, more often in kidney failure.",
                "The solution is alkaline, with a pH of about 11, and damages tissue if it leaks.",
                "Thrombotic microangiopathy has occurred in immunocompromised patients.",
            ],
        },
        "interactions": [
            "Aminoglycosides, vancomycin, contrast, NSAIDs and ciclosporin add to the risk of kidney injury.",
            "Probenecid and cimetidine raise its level.",
            "With mycophenolate both levels rise in kidney impairment.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to aciclovir or valaciclovir.",
        ],
        "cautions": [
            "In obesity use ideal body weight.",
            "Correct dehydration, and adjust the dose in kidney impairment.",
            "Toxicity causes confusion and can look like worsening encephalitis.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it to 7 mg/mL or less and infuse it over at least 1 hour.",
            "Never give it as a bolus, IM or SC.",
            "Use each diluted dose within 24 hours. Do not refrigerate it, because crystals form.",
        ],
        "monitor": [
            "Check creatinine every day during IV treatment.",
            "Record fluid balance and urine output.",
            "Watch the mental state and the infusion site.",
        ],
        "refs": ["ab_idsa_enceph", "ab_nice_men", "ab_aciclovir_pi", "ismp_lasa"],
        "check": [],
    },
    "colistin": {
        "summary": "Colistin is a polymyxin, given as colistimethate. It is reserved for carbapenem-resistant Gram-negative infection such as Acinetobacter. It penetrates CSF poorly, so in ventriculitis it is given into the ventricle as well as IV.",
        "adult": [
            {"for": "Carbapenem-resistant ventriculitis or meningitis (with IV therapy)", "routes": [
                {"route": "Intraventricular (specialist)", "lines": ["125,000 IU once daily (European Medicines Agency). This equals about 10 mg of colistimethate sodium, or 4 mg of colistin base activity", "The 2017 guideline of the Infectious Diseases Society of America writes the dose as 10 mg of colistin. Prescribe in international units, because the two milligram figures are easily confused", "Use a product without preservative, and clamp the drain for 15 to 60 minutes after the dose", "Continue until CSF cultures are negative, with IV colistin"]},
                {"route": "IV", "lines": ["Give the systemic regimen below with the intraventricular doses"]},
            ]},
            {"for": "Systemic carbapenem-resistant Gram-negative infection", "routes": [
                {"route": "IV", "lines": ["Loading 9 million IU (300 mg CBA) over 30 to 60 minutes", "Maintenance 9 million IU a day in 2 to 3 doses (UK); consensus 300 to 360 mg CBA a day in 2 doses", "First maintenance dose 12 to 24 hours after the load", "Combine with at least one other active drug for invasive CRE"]},
            ]},
        ],
        "paeds": [
            {"for": "Systemic infection (40 kg or less)", "routes": [
                {"route": "IV", "lines": ["75,000 to 150,000 IU/kg a day in 3 divided doses, by lean body weight", "Over 40 kg: adult dosing", "No data on a loading dose or kidney dosing in children"]},
            ]},
        ],
        "paeds_note": "No paediatric intraventricular dose is given in the SmPC. Specialist microbiology advice only.",
        "renal": [
            "Give the full loading dose whatever the kidney function.",
            "CrCl 30 to 49 mL/min: 5.5 to 7.5 million IU a day",
            "CrCl 10 to 29 mL/min: 4.5 to 5.5 million IU a day; under 10 mL/min: 3.5 million IU a day",
            "On haemodialysis or CRRT follow the polymyxin consensus doses, and give it after dialysis.",
        ],
        "hepatic": ["There are no data, so use it with care"],
        "pregnancy": [
            "It crosses the placenta and may harm the fetus, so use it only for life-threatening infection.",
        ],
        "lactation": [
            "It passes into milk, so use it only if it is clearly needed.",
        ],
        "moa": "It is a positively charged peptide that binds lipopolysaccharide and breaks up the outer and inner membranes of Gram-negative bacteria. Colistimethate is an inactive prodrug that is slowly converted to colistin.",
        "adverse": {
            "common": [
                "Creatinine often rises.",
                "The mouth and limbs may tingle, and dizziness may occur.",
                "The injection site may hurt.",
            ],
            "serious": [
                "Acute kidney injury occurs in about 20 to 50%. It depends on the dose and usually reverses.",
                "Neuromuscular block with apnoea can occur, more often in kidney impairment and myasthenia.",
                "Confusion, slurred speech, visual disturbance and psychosis can occur.",
                "Intraventricular use can cause chemical ventriculitis.",
                "Pseudo-Bartter syndrome can occur.",
            ],
        },
        "interactions": [
            "Neuromuscular blockers can cause a prolonged block and apnoea with it.",
            "Avoid aminoglycosides, which add to toxicity to the kidney and neuromuscular junction.",
            "Vancomycin, amphotericin B, contrast and cephalosporins add to kidney injury.",
            "In myasthenia take care with macrolides and fluoroquinolones.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to colistimethate or polymyxin B.",
        ],
        "cautions": [
            "Use it with great caution in myasthenia gravis.",
            "Units cause errors. The UK, EU and India use million IU, and the US uses mg CBA. 1 million IU is about 33 mg CBA.",
            "Never prescribe it in mg of colistimethate sodium.",
            "Prefer polymyxin B for systemic use where it is available, and colistin for lower urinary infection.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it IV over 30 to 60 minutes in 50 mL of sodium chloride 0.9%.",
            "A bolus of up to 2 million IU over 5 minutes is allowed only through an implanted port.",
            "For intraventricular use trained staff give a small volume of a preservative-free product with aseptic technique.",
        ],
        "monitor": [
            "Check creatinine and urine output every day.",
            "Check neurological symptoms, muscle power and breathing effort.",
            "Check electrolytes.",
            "During intraventricular treatment follow CSF cultures and cell counts.",
        ],
        "refs": ["v42_ema_colistin", "nm_colomycin", "nm_colymycin", "nm_tsuji", "ab_idsa2017"],
        "check": ["Intraventricular dose: SmPC 125,000 IU differs from the Infectious Diseases Society of America 2017 table figure (about 10 mg CBA). Follow local microbiology protocol"],
    },
    "amphotericin-b-liposomal": {
        "summary": "Liposomal amphotericin B treats cryptococcal meningitis, mucormycosis (including rhino-orbito-cerebral disease), CNS candidiasis and other invasive fungal infection. Its doses in mg are not interchangeable with those of conventional amphotericin.",
        "adult": [
            {"for": "Cryptococcal meningitis in HIV (WHO preferred induction)", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg as a single dose on day 1", "Plus flucytosine 25 mg/kg orally 6-hourly and fluconazole 1200 mg daily for 14 days", "Alternative: 3 to 4 mg/kg daily with flucytosine for 2 weeks (US label 6 mg/kg daily)"]},
            ]},
            {"for": "Mucormycosis, including rhino-orbito-cerebral", "routes": [
                {"route": "IV infusion", "lines": ["5 mg/kg daily; 10 mg/kg daily with CNS involvement", "With urgent surgical debridement"]},
            ]},
            {"for": "CNS candidiasis (meningitis, ventriculitis, shunt infection)", "routes": [
                {"route": "IV infusion", "lines": ["5 mg/kg daily, with or without flucytosine 25 mg/kg 6-hourly", "Remove infected drains and shunts where possible"]},
            ]},
            {"for": "Other invasive fungal infection and febrile neutropenia", "routes": [
                {"route": "IV infusion", "lines": ["Systemic Aspergillus, Candida, Cryptococcus: 3 to 5 mg/kg daily", "Empirical in febrile neutropenia: 3 mg/kg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "All indications (1 month and older)", "routes": [
                {"route": "IV infusion", "lines": ["Same mg/kg doses as adults", "CNS infection: 3 to 5 mg/kg daily (Infectious Diseases Society of America 2017)", "Cryptococcal meningitis: WHO single 10 mg/kg regimen also covers children"]},
            ]},
        ],
        "paeds_note": "It is not established under 1 month of age.",
        "renal": [
            "There is no set adjustment. It is used in kidney impairment with close monitoring.",
            "It injures the kidney less than conventional amphotericin.",
        ],
        "hepatic": ["There is no set dose change"],
        "pregnancy": [
            "There are no adequate human studies, but amphotericin is the preferred antifungal for serious infection in pregnancy.",
        ],
        "lactation": [
            "It is not known whether it enters milk. The label advises stopping either breastfeeding or the drug.",
        ],
        "moa": "It binds ergosterol in the fungal cell membrane and forms pores that leak ions, so the cell dies. The liposome carries it to infected tissue with less exposure of the kidney.",
        "adverse": {
            "common": [
                "Fever, chills, rigors, flushing and back or chest pain may occur during the infusion.",
                "Potassium and magnesium may fall.",
                "Nausea and vomiting may occur.",
                "Creatinine and liver enzymes may rise.",
            ],
            "serious": [
                "Anaphylaxis is rare.",
                "Acute kidney injury can occur.",
                "Severe hypokalaemia can cause arrhythmia.",
                "Anaemia can develop.",
            ],
        },
        "interactions": [
            "Nephrotoxic drugs (aminoglycosides, colistin, vancomycin, ciclosporin and contrast) add to kidney injury.",
            "Corticosteroids add to hypokalaemia.",
            "Hypokalaemia strengthens digoxin and neuromuscular blockers.",
            "It makes flucytosine more toxic.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to amphotericin B or its components, unless the benefit clearly outweighs the risk.",
        ],
        "cautions": [
            "Never give conventional amphotericin at liposomal doses, because it causes fatal cardiac arrest.",
            "Mucormycosis is common in India. Start a full dose and surgery early.",
            "Hydrate first with 500 to 1000 mL of sodium chloride 0.9%.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute it with sterile water only. Dilute it in glucose 5% to 1 to 2 mg/mL, or 0.2 to 0.5 mg/mL in small children.",
            "Flush lines with glucose 5%, and do not mix it with saline.",
            "Infuse it over 2 hours, and shorten this to 1 hour if tolerated. An in-line filter must be at least 1 micron.",
        ],
        "monitor": [
            "Check creatinine, potassium and magnesium every day during induction.",
            "Check the blood count.",
            "Follow fluid balance.",
            "Watch for infusion reactions with the early doses.",
        ],
        "refs": ["nm_ambisome", "nm_who_crypto", "nm_hiv_oi", "nm_cornely", "nm_idsa_cand", "ab_idsa2017", "ismp_lasa"],
        "check": [],
    },
    "fluconazole": {
        "summary": "Fluconazole is a triazole antifungal. It treats cryptococcal meningitis, with amphotericin and flucytosine at first and then alone for consolidation and maintenance. It is also used for candidaemia and as step-down treatment in CNS candidiasis. It raises phenytoin and carbamazepine levels.",
        "adult": [
            {"for": "Cryptococcal meningitis", "routes": [
                {"route": "Oral or IV", "lines": ["Induction: 1200 mg daily for 14 days with liposomal amphotericin and flucytosine (WHO)", "Consolidation: 800 mg daily for at least 8 weeks", "Maintenance: 200 mg daily until immune recovery on ART", "US label: 400 mg day 1, then 200 to 400 mg daily for 10 to 12 weeks after negative CSF culture"]},
            ]},
            {"for": "CNS candidiasis, step-down after response", "routes": [
                {"route": "Oral or IV", "lines": ["400 to 800 mg (6 to 12 mg/kg) daily", "Continue until CSF, symptoms and imaging have resolved"]},
            ]},
            {"for": "Candidaemia (alternative or step-down)", "routes": [
                {"route": "Oral or IV", "lines": ["800 mg (12 mg/kg) load, then 400 mg (6 mg/kg) daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Cryptococcal meningitis and CNS candidiasis", "routes": [
                {"route": "Oral or IV", "lines": ["12 mg/kg once daily (Infectious Diseases Society of America 2017)", "WHO cryptococcal induction: 12 mg/kg daily, maximum 800 mg"]},
            ]},
            {"for": "Systemic candidiasis", "routes": [
                {"route": "Oral or IV", "lines": ["3 months and older: 25 mg/kg day 1 (maximum 800 mg), then 12 mg/kg daily (maximum 400 mg)", "Under 3 months: 25 mg/kg day 1, then 12 mg/kg daily (9 mg/kg if under 30 weeks gestation)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Give the usual loading dose.",
            "CrCl 50 mL/min or less: 50% of the usual dose",
            "On haemodialysis give a full dose after each session.",
        ],
        "hepatic": [
            "There is no set adjustment. Stop it if clinical liver disease develops.",
        ],
        "pregnancy": [
            "Avoid it unless the infection is life-threatening. High doses in the first trimester are linked to birth defects.",
            "Women on 400 to 800 mg a day need contraception during treatment and for 1 week after.",
        ],
        "lactation": [
            "Levels are low after single doses. There are no data for high doses, so use it with caution.",
        ],
        "moa": "It inhibits fungal lanosterol 14-alpha-demethylase (CYP51), which stops ergosterol synthesis. It stops Candida and Cryptococcus growing without killing them, and enters CSF well. It also inhibits human CYP2C9, 2C19 and 3A4.",
        "adverse": {
            "common": [
                "Nausea, abdominal pain and diarrhoea may occur.",
                "Headache may occur.",
                "A rash may appear.",
                "Liver enzymes may rise.",
            ],
            "serious": [
                "The liver can be injured, rarely fatally.",
                "QT prolongation and torsades de pointes can occur.",
                "Exfoliative skin reactions can occur.",
                "Anaphylaxis is rare.",
                "Adrenal insufficiency is rare.",
            ],
        },
        "interactions": [
            "It raises the phenytoin level, so check it.",
            "It raises the carbamazepine level, which can become toxic.",
            "It raises clobazam and other CYP2C19 substrates.",
            "It raises midazolam and prolongs sedation.",
            "With warfarin the INR rises.",
            "It raises ciclosporin and tacrolimus levels.",
            "Rifampicin lowers its level.",
            "Other drugs that prolong the QT interval add to the risk.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to fluconazole or another azole.",
            "Do not give it with CYP3A4 substrates that prolong the QT interval, such as erythromycin, pimozide and quinidine.",
        ],
        "cautions": [
            "Review antiseizure medicines before starting it.",
            "Alone it is not enough for induction in cryptococcal meningitis.",
            "Take care in liver disease, heart disease and electrolyte disturbance.",
        ],
        "boxed": [],
        "admin": [
            "Oral and IV doses are the same, because over 90% is absorbed.",
            "Infuse it IV no faster than about 10 mL per minute.",
        ],
        "monitor": [
            "Check liver tests on long courses.",
            "Check the ECG and potassium with other drugs that prolong the QT interval.",
            "Check phenytoin and carbamazepine levels.",
            "Check kidney function to choose the dose.",
        ],
        "refs": ["nm_diflucan", "nm_who_crypto", "nm_hiv_oi", "nm_idsa_cand", "ab_idsa2017", "ismp_lasa"],
        "check": ["IV infusion rate of 10 mL per minute is from general teaching"],
    },
    "co-trimoxazole": {
        "summary": "Co-trimoxazole combines trimethoprim with sulfamethoxazole. In neurology it treats Toxoplasma encephalitis, Listeria meningitis in penicillin allergy, and Nocardia brain abscess. It also treats and prevents Pneumocystis pneumonia.",
        "adult": [
            {"for": "Toxoplasma encephalitis", "routes": [
                {"route": "IV or oral", "lines": ["Trimethoprim 5 mg/kg with sulfamethoxazole 25 mg/kg twice daily", "At least 6 weeks, then secondary prophylaxis"]},
            ]},
            {"for": "Listeria meningitis (penicillin allergy)", "routes": [
                {"route": "IV", "lines": ["Trimethoprim 10 to 20 mg/kg a day in divided doses every 6 to 12 hours", "At least 21 days"]},
            ]},
            {"for": "Nocardia brain abscess (specialist)", "routes": [
                {"route": "IV or oral", "lines": ["High-dose regimen (trimethoprim about 15 mg/kg a day) with a second agent; long courses", "No consensus dose in the SmPC; follow infection advice"]},
            ]},
            {"for": "Pneumocystis pneumonia and standard infections", "routes": [
                {"route": "IV or oral", "lines": ["PCP treatment: trimethoprim 15 to 20 mg/kg a day in divided doses for 14 to 21 days", "Standard IV dose: 960 mg every 12 hours", "PCP and Toxoplasma prophylaxis: one 960 mg tablet daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Listeria meningitis", "routes": [
                {"route": "IV", "lines": ["Trimethoprim 10 to 20 mg/kg a day every 6 to 12 hours"]},
            ]},
            {"for": "Standard infection (6 weeks to 12 years)", "routes": [
                {"route": "IV", "lines": ["About trimethoprim 6 mg/kg a day in 2 doses", "6 weeks to 5 months: 120 mg every 12 hours; 6 months to 5 years: 240 mg; 6 to 12 years: 480 mg", "Severe infection: up to 50% more"]},
            ]},
            {"for": "Pneumocystis pneumonia", "routes": [
                {"route": "IV or oral", "lines": ["Trimethoprim 15 to 20 mg/kg a day in 2 or more doses"]},
            ]},
        ],
        "paeds_note": "Avoid in infants under 6 weeks (kernicterus risk).",
        "renal": [
            "CrCl 15 to 30 mL/min: half dose",
            "CrCl under 15 mL/min: not recommended unless levels can be monitored",
            "In kidney impairment measure sulfamethoxazole levels every 2 to 3 days.",
        ],
        "hepatic": [
            "It is contraindicated in severe hepatic impairment.",
        ],
        "pregnancy": [
            "It is contraindicated in the first trimester, because it is a folate antagonist.",
            "Avoid it near term, because the newborn can become jaundiced. Give folic acid if it is used.",
        ],
        "lactation": [
            "It passes into milk. Avoid it if the infant is under 8 weeks, jaundiced or G6PD deficient.",
        ],
        "moa": "Sulfamethoxazole blocks dihydropteroate synthase and trimethoprim blocks dihydrofolate reductase, which are two steps in bacterial folate synthesis. Together they work better than either alone, and are active against Toxoplasma, Pneumocystis, Listeria and Nocardia.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common.",
                "Rash and itching are common.",
                "Potassium may rise and sodium may fall.",
                "Creatinine may rise, because the kidney secretes less of it.",
            ],
            "serious": [
                "Stevens-Johnson syndrome, TEN and DRESS can occur, most often in the first weeks.",
                "The marrow can be suppressed, and megaloblastic anaemia can occur.",
                "In G6PD deficiency it can cause haemolysis.",
                "Aseptic meningitis can occur.",
                "Hepatitis can occur.",
            ],
        },
        "interactions": [
            "It can make methotrexate seriously toxic.",
            "With warfarin the INR rises.",
            "It raises the phenytoin level.",
            "ACE inhibitors, ARBs and spironolactone add to hyperkalaemia.",
            "Pyrimethamine above 25 mg a week can cause megaloblastic anaemia with it.",
            "With ciclosporin kidney function worsens.",
            "In older people digoxin levels rise.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to a sulfonamide or trimethoprim.",
            "Do not give it in severe liver impairment.",
            "Do not give it in severe kidney impairment unless levels are monitored.",
            "Do not give it if either component has caused immune thrombocytopenia before.",
            "Do not give it in acute porphyria.",
            "Do not give it in the first trimester of pregnancy.",
        ],
        "cautions": [
            "Adverse reactions are more frequent in HIV.",
            "Take care in G6PD deficiency, which is common in parts of India.",
            "Take care in older people and in folate deficiency.",
        ],
        "boxed": [],
        "admin": [
            "For IV use dilute 5 mL in 125 mL or 10 mL in 250 mL, and infuse it over 60 to 90 minutes.",
            "When fluid is restricted, dilute 5 mL in 75 mL of glucose 5% and give it over up to 1 hour.",
            "Discard it if it becomes cloudy or crystals form.",
        ],
        "monitor": [
            "Check potassium and sodium.",
            "Check the full blood count on long courses.",
            "Check kidney function, and drug levels in kidney impairment.",
            "Look for a rash, especially in the first weeks.",
        ],
        "refs": ["r3n_cotrimoxazole", "r3n_nih_toxo", "tunkel", "ab_idsa2017"],
        "check": ["Nocardia brain abscess dosing rests on general teaching. The SmPC states no consensus dose"],
    },
    "ganciclovir": {
        "summary": "Ganciclovir is an antiviral for CMV disease. In neurology it is used with foscarnet for CMV encephalitis, ventriculitis and polyradiculopathy in immunocompromised patients.",
        "adult": [
            {"for": "CMV encephalitis, ventriculitis or polyradiculopathy", "routes": [
                {"route": "IV infusion", "lines": ["5 mg/kg every 12 hours, with foscarnet (NIH OI guideline)", "At least 21 days, guided by response", "Start ART within 2 weeks in HIV"]},
            ]},
            {"for": "CMV disease (retinitis, colitis) and pre-emptive therapy", "routes": [
                {"route": "IV infusion", "lines": ["Induction 5 mg/kg every 12 hours for 14 to 21 days (7 to 14 days pre-emptive)", "Maintenance 5 mg/kg daily 7 days a week, or 6 mg/kg daily 5 days a week"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The UK SmPC gives no treatment dose under 12 years. Prophylaxis uses a BSA and creatinine clearance formula. Congenital CMV and CNS disease need specialist dosing.",
        "renal": [
            "CrCl 50 to 69 mL/min: induction 2.5 mg/kg every 12 hours; maintenance 2.5 mg/kg daily",
            "CrCl 25 to 49 mL/min: induction 2.5 mg/kg daily; maintenance 1.25 mg/kg daily",
            "CrCl 10 to 24 mL/min: induction 1.25 mg/kg daily; maintenance 0.625 mg/kg daily",
            "Under 10 mL/min: 1.25 mg/kg (induction) or 0.625 mg/kg three times a week after dialysis",
        ],
        "hepatic": [
            "It has not been studied, so there is no set adjustment.",
        ],
        "pregnancy": [
            "It causes malformations in animals. Avoid it unless the mother's need outweighs the risk to the fetus.",
            "Women need contraception for 30 days after treatment, and men barrier contraception for 90 days after.",
        ],
        "lactation": [
            "It is contraindicated. Stop breastfeeding during treatment.",
        ],
        "moa": "A CMV kinase (UL97) and then host enzymes phosphorylate it to ganciclovir triphosphate, which inhibits viral DNA polymerase. It also affects dividing human cells, which explains its marrow toxicity.",
        "adverse": {
            "common": [
                "Neutrophils, haemoglobin and platelets often fall.",
                "Fever may occur.",
                "Diarrhoea and nausea may occur.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Severe neutropenia and thrombocytopenia can occur.",
                "Kidney function can worsen.",
                "Seizures, confusion and other CNS effects can occur.",
                "It can impair fertility, harm the fetus and may cause cancer.",
            ],
        },
        "interactions": [
            "Avoid imipenem-cilastatin, which can cause seizures with it.",
            "Mycophenolate, zidovudine, co-trimoxazole and other marrow-suppressing drugs add to its toxicity.",
            "Ciclosporin, tacrolimus, amphotericin B and foscarnet add to kidney injury.",
            "Probenecid raises its level.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to ganciclovir or valganciclovir.",
            "Do not give it during breastfeeding.",
        ],
        "cautions": [
            "Do not start it if neutrophils are under 500 per microlitre, platelets under 25,000 per microlitre or haemoglobin under 8 g/dL.",
            "Adjust the dose in kidney impairment.",
            "Handle it as a cytotoxic drug, and keep the powder and solution off the skin.",
        ],
        "boxed": [
            "The US label warns of blood toxicity, impaired fertility, harm to the fetus, mutations and cancer.",
        ],
        "admin": [
            "Infuse it IV over 1 hour at no more than 10 mg/mL, in at least 100 mL.",
            "Never give it as a rapid bolus, IM or SC, because its pH is about 11.",
            "Use a large vein with good flow.",
        ],
        "monitor": [
            "Check the white cell count every 2 days for the first 14 days, and every day if it is low or the kidney is impaired.",
            "Check the full blood count, including platelets, throughout.",
            "Check creatinine to adjust the dose.",
            "CSF CMV PCR guides treatment of CNS disease.",
        ],
        "refs": ["r3n_cymevene", "d06_nih_cmv"],
        "check": [],
    },
    "voriconazole": {
        "summary": "Voriconazole is a triazole antifungal and the primary treatment for CNS aspergillosis. It is not active against Mucorales, and is contraindicated with carbamazepine and phenobarbital.",
        "adult": [
            {"for": "CNS aspergillosis and other invasive aspergillosis", "routes": [
                {"route": "IV", "lines": ["6 mg/kg every 12 hours for 2 doses, then 4 mg/kg every 12 hours", "Reduce to 3 mg/kg every 12 hours if not tolerated", "Combine with surgery where feasible; guide by trough levels"]},
                {"route": "Oral", "lines": ["40 kg or more: 400 mg every 12 hours for 2 doses, then 200 mg every 12 hours (up to 300 mg)", "Under 40 kg: 200 mg every 12 hours for 2 doses, then 100 mg every 12 hours (up to 150 mg)"]},
            ]},
            {"for": "With phenytoin (avoid if possible)", "routes": [
                {"route": "IV or oral", "lines": ["Maintenance 5 mg/kg IV or 400 mg orally every 12 hours", "Monitor phenytoin levels"]},
            ]},
        ],
        "paeds": [
            {"for": "Invasive aspergillosis (2 to under 12 years; 12 to 14 years under 50 kg)", "routes": [
                {"route": "IV", "lines": ["Loading 9 mg/kg every 12 hours for the first 24 hours", "Then 8 mg/kg every 12 hours; adjust in 1 mg/kg steps"]},
                {"route": "Oral", "lines": ["9 mg/kg every 12 hours (maximum 350 mg), only after clear improvement on IV"]},
            ]},
        ],
        "paeds_note": "It is not established under 2 years. 12 to 14 years weighing 50 kg or more, and 15 years and older, take adult doses.",
        "renal": [
            "CrCl under 50 mL/min: IV vehicle (SBECD) accumulates; prefer oral unless IV is justified",
            "Oral dosing needs no adjustment for the kidney. Haemodialysis removes too little of it to change the dose.",
        ],
        "hepatic": [
            "Child-Pugh A or B: usual loading dose, then halve the maintenance dose",
            "Child-Pugh C: not studied; use only if benefit outweighs risk",
        ],
        "pregnancy": [
            "It is toxic to reproduction in animals, so avoid it unless the benefit clearly outweighs the risk.",
            "Use effective contraception during treatment.",
        ],
        "lactation": [
            "Stop breastfeeding during treatment.",
        ],
        "moa": "It inhibits fungal CYP51, which blocks ergosterol synthesis. It kills Aspergillus and is active against Candida, Scedosporium and Fusarium. It penetrates the CNS well. It also inhibits human CYP2C19, 2C9 and 3A4.",
        "adverse": {
            "common": [
                "Vision may blur, colours may change and light may hurt. This usually passes.",
                "A rash and sensitivity to sunlight may occur.",
                "Headache and hallucinations may occur.",
                "Liver enzymes may rise.",
            ],
            "serious": [
                "The liver can be injured.",
                "QTc prolongation and torsades de pointes can occur.",
                "Severe skin reactions can occur. Long-term sensitivity to light can lead to squamous cell carcinoma.",
                "Long courses can cause periostitis, with high fluoride.",
                "Adrenal insufficiency can occur, especially with corticosteroids.",
            ],
        },
        "interactions": [
            "It is contraindicated with carbamazepine, phenobarbital, rifampicin and St John's wort, because its level collapses.",
            "Phenytoin lowers its level, and it raises the phenytoin level.",
            "Halve the ciclosporin dose and cut tacrolimus to one third, and check levels.",
            "It raises midazolam and other CYP3A4 substrates.",
            "If the omeprazole dose is 40 mg or more, halve it.",
            "Take care with other drugs that prolong the QT interval.",
        ],
        "contra": [
            "Do not give it with rifampicin, carbamazepine, phenobarbital or St John's wort.",
            "Do not give it with high-dose ritonavir, or at standard doses with efavirenz 400 mg or more a day.",
            "Do not give it with pimozide, quinidine, ivabradine, ergot alkaloids, sirolimus or the other CYP3A4 substrates that the label lists.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Change neurosurgical patients on carbamazepine or phenobarbital to another drug, such as levetiracetam, before starting it.",
            "It is not for rhino-orbito-cerebral mucormycosis. Use liposomal amphotericin.",
            "Avoid sunlight on long courses.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it IV over 1 to 3 hours, no faster than 3 mg/kg per hour, and never as a bolus.",
            "Take the oral form at least 1 hour before or after food.",
            "Change from IV to oral when it is clinically appropriate.",
        ],
        "monitor": [
            "Check liver tests at baseline, every week for the first month, and then every month.",
            "Check potassium, magnesium and calcium, and the ECG if QT prolongation is a risk.",
            "Check trough levels where available.",
            "Ask about vision, and look at the skin.",
        ],
        "refs": ["r3n_vfend", "r3n_idsa_asp", "ab_idsa2017"],
        "check": ["Switching to levetiracetam to avoid the interaction is general teaching"],
    },
    "erythromycin": {
        "summary": "Erythromycin is a macrolide antibiotic that also stimulates motilin receptors. The neuro ICU mainly uses it in short courses to empty the stomach when feeds are not tolerated. It raises carbamazepine and midazolam levels.",
        "adult": [
            {"for": "Prokinetic for gastric feed intolerance (ICU)", "routes": [
                {"route": "IV infusion", "lines": ["100 to 250 mg three times a day for 24 to 48 hours (European Society for Clinical Nutrition and Metabolism 2023)", "Stop after about 3 days: tachyphylaxis", "Consider post-pyloric feeding if intolerance persists"]},
            ]},
            {"for": "Severe infection (for example Legionella, when IV needed)", "routes": [
                {"route": "IV infusion", "lines": ["15 to 20 mg/kg a day, up to 4 g a day", "Continuous infusion, or a quarter of the daily dose no more often than 6-hourly", "Switch to oral as soon as possible"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe infection", "routes": [
                {"route": "IV infusion", "lines": ["15 to 20 mg/kg a day, by continuous or 6-hourly infusion"]},
            ]},
        ],
        "paeds_note": "Prokinetic use in children is off-label and specialist only. Infantile hypertrophic pyloric stenosis is reported after use in young infants.",
        "renal": [
            "There is no set adjustment. High doses are more likely to cause hearing loss in kidney failure.",
            "Dialysis does not remove it.",
        ],
        "hepatic": [
            "Use it with care and monitor liver tests. High doses are more likely to cause hearing loss.",
        ],
        "pregnancy": [
            "It crosses the placenta at low levels. Use it when it is clearly needed.",
        ],
        "lactation": [
            "It passes into milk and is generally compatible. Watch the infant for diarrhoea.",
        ],
        "moa": "It binds the 50S ribosomal subunit and blocks protein synthesis. Separately it stimulates motilin receptors, which makes the antrum contract and the stomach empty faster.",
        "adverse": {
            "common": [
                "Nausea, cramps and diarrhoea are common.",
                "The vein may be irritated, with phlebitis.",
                "Liver enzymes may rise.",
            ],
            "serious": [
                "QT prolongation and torsades de pointes can occur.",
                "Cholestatic hepatitis can occur.",
                "High doses, or kidney or liver failure, can cause reversible hearing loss.",
                "Clostridioides difficile infection can follow.",
                "Weakness can worsen in myasthenia gravis.",
            ],
        },
        "interactions": [
            "Carbamazepine, valproate and phenytoin levels may rise. Carbamazepine toxicity is common.",
            "Midazolam, ciclosporin and theophylline levels rise.",
            "Simvastatin, lovastatin and colchicine can become toxic.",
            "With warfarin the INR rises. Digoxin levels rise.",
            "Other drugs that prolong the QT interval, including fluconazole, add to the risk.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to a macrolide.",
            "Do not give it with terfenadine, astemizole, cisapride, pimozide, ergotamine or dihydroergotamine.",
            "Do not give it with lovastatin or simvastatin.",
        ],
        "cautions": [
            "Take care in long QT and when potassium or magnesium is low.",
            "Take care in myasthenia gravis.",
            "Keep prokinetic courses short to limit resistance.",
        ],
        "boxed": [],
        "admin": [
            "Never give it as an IV push.",
            "Reconstitute it with 10 mL of sterile water, then dilute it in sodium chloride 0.9% to 1 to 5 mg/mL.",
            "Give intermittent doses over 20 to 60 minutes, and use them within 8 hours.",
        ],
        "monitor": [
            "Check the QTc on an ECG before and during treatment.",
            "Check gastric residual volume and how well feeds are tolerated.",
            "Check levels of carbamazepine and other antiseizure medicines that interact.",
            "Check liver tests on longer courses.",
        ],
        "refs": ["r3a_espen2023", "r3a_erythro_iv"],
        "check": [],
    },
}
