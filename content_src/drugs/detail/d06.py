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
        "summary": "Growth hormone receptor antagonist given by daily subcutaneous injection for acromegaly. Used after non-curative pituitary surgery or when a somatostatin analogue does not control IGF-1.",
        "adult": [
            {"for": "Acromegaly", "routes": [
                {"route": "SC injection", "lines": ["Loading dose 40 mg SC, given under supervision", "Then 10 mg SC once daily from the next day", "Adjust by 5 mg every 4 to 6 weeks to keep IGF-1 in the normal range", "Usual range 10 to 30 mg daily; maximum 30 mg daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established; specialist use only.",
        "renal": ["Not studied in kidney impairment; no dose guidance in the label"],
        "hepatic": ["Not studied; check liver tests before starting", "Baseline ALT or AST above 3 times normal: find the cause before starting", "On treatment, 3 to under 5 times normal: may continue with weekly tests; 5 times or more, or 3 times with raised bilirubin: stop"],
        "pregnancy": ["Human data are too few to judge risk; fetotoxic in rabbits at high doses", "Fertility may return as IGF-1 falls: advise contraception"],
        "lactation": ["Not detected in milk in one case report; infant effects unknown"],
        "moa": "Modified GH molecule that binds the GH receptor but blocks the receptor dimerisation needed for signalling, so IGF-1 falls. It does not act on the tumour, and measured GH rises.",
        "adverse": {
            "common": ["Local: injection-site reactions and lipohypertrophy", "Gastrointestinal: nausea, diarrhoea", "General: flu-like symptoms, infection, pain", "Liver: raised transaminases"],
            "serious": ["Liver injury, rarely with transaminases above 20 times normal and jaundice", "Hypoglycaemia in treated diabetes as glucose tolerance improves", "Growth of the GH-secreting adenoma (uncommon)", "Systemic hypersensitivity reactions"],
        },
        "interactions": ["Insulin and oral hypoglycaemics: may need dose reduction", "Opioids: patients often need higher pegvisomant doses", "GH assays: pegvisomant cross-reacts, so GH reads falsely high; dose by IGF-1 only"],
        "contra": ["Hypersensitivity to pegvisomant or excipients"],
        "cautions": ["Existing liver disease", "Diabetes on insulin or sulfonylureas", "Large tumours near the optic chiasm: watch tumour size", "Expensive and not always stocked in India: secure supply before starting"],
        "boxed": [],
        "admin": ["Reconstitute only with the supplied diluent; swirl gently, do not shake", "Inject SC at once into upper arm, thigh, abdomen or buttock", "Rotate sites every day to prevent lipohypertrophy"],
        "monitor": ["IGF-1 every 4 to 6 weeks while titrating", "Liver tests monthly for 6 months, quarterly for the next 6 months, then twice yearly", "Pituitary MRI at intervals", "Glucose in diabetes"],
        "refs": ["ne_somavert_pi", "ne_katznelson2014"],
        "check": [],
    },
    "pasireotide": {
        "summary": "Multireceptor somatostatin analogue for Cushing's disease when pituitary surgery is not possible or has failed, and as a monthly depot for acromegaly. Hyperglycaemia is its main limiting effect.",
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
        "hepatic": ["Child-Pugh A: no change", "Child-Pugh B (SC): start 0.3 mg twice daily, maximum 0.6 mg twice daily", "Child-Pugh B (depot): acromegaly 20 mg, maximum 40 mg; Cushing's 10 mg, maximum 20 mg every 4 weeks", "Child-Pugh C: avoid"],
        "pregnancy": ["Human data are insufficient; developmental delay in rabbits", "Fertility may improve with cortisol control: advise contraception"],
        "lactation": ["No human data; passes into rat milk; weigh benefit against risk"],
        "moa": "Somatostatin analogue binding receptor subtypes 1, 2, 3 and especially 5, which corticotroph adenomas express. It lowers ACTH and cortisol, and GH and IGF-1, but strongly suppresses insulin and incretins.",
        "adverse": {
            "common": ["Metabolic: hyperglycaemia and new diabetes", "Gastrointestinal: diarrhoea, nausea, abdominal pain", "Hepatobiliary: gallstones", "General: headache, fatigue"],
            "serious": ["Hypocortisolism and adrenal insufficiency", "Severe hyperglycaemia, more with HbA1c above 8%", "Bradycardia and QT prolongation", "Raised liver enzymes, rarely with jaundice", "Suppression of other pituitary hormones"],
        },
        "interactions": ["QT-prolonging drugs: additive QT effect", "Bradycardic drugs (beta-blockers, calcium channel blockers): additive bradycardia", "Ciclosporin: levels may fall", "Bromocriptine: levels may rise; consider a lower dose", "Antidiabetic treatment often needs starting or increasing"],
        "contra": ["Severe hepatic impairment (Child-Pugh C)", "Hypersensitivity to pasireotide or excipients"],
        "cautions": ["Poorly controlled diabetes: optimise first with endocrine input", "Heart disease, bradycardia or long QT", "After pituitary surgery or radiotherapy: other axes may fail", "Availability and cost may limit use in India"],
        "boxed": [],
        "admin": ["SC into the top of the thigh or the abdomen; rotate sites", "Depot: deep IM gluteal injection by a health professional every 4 weeks", "Missed SC dose: give the next at the usual time, do not double"],
        "monitor": ["Fasting glucose and HbA1c before starting; glucose weekly for 2 to 3 months and after dose rises", "ECG before starting; correct potassium and magnesium first", "Liver tests at 1 to 2 weeks, monthly for 3 months, then 6-monthly", "Gallbladder ultrasound before and periodically", "Urine free cortisol, symptoms of adrenal insufficiency, TSH and free T4"],
        "refs": ["ne_signifor_pi", "ne_signifor_lar_smpc", "ne_nieman2015", "ne_katznelson2014"],
        "check": [],
    },
    "metyrapone": {
        "summary": "Oral 11-beta-hydroxylase inhibitor that lowers cortisol within hours. Used to control Cushing's syndrome before surgery, after non-curative surgery or while awaiting radiotherapy, and as a test of ACTH reserve.",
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
        "paeds_note": "No fixed dose for paediatric Cushing's syndrome; individualise by cortisol under specialist care.",
        "renal": ["No specific guidance in the SmPC; titrate by cortisol and watch potassium"],
        "hepatic": ["Response may be slower in cirrhosis because cortisol is cleared more slowly"],
        "pregnancy": ["Limited human data; use only if benefit outweighs risk and watch blood pressure", "Crosses the placenta: check neonatal cortisol and electrolytes"],
        "lactation": ["Stop breastfeeding during treatment; milk data are insufficient"],
        "moa": "Blocks 11-beta-hydroxylase, the last step of cortisol synthesis. Upstream precursors (11-deoxycortisol, 11-deoxycorticosterone, androgens) build up, causing hypertension, hypokalaemia and hirsutism with long use.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, abdominal pain, mostly during titration", "Nervous system: dizziness, sedation, headache", "Skin: hirsutism and acne with longer use", "Metabolic: hypokalaemia"],
            "serious": ["Adrenal insufficiency (weakness, vomiting, hypotension)", "Hypertension from mineralocorticoid precursors", "QTc prolongation", "Pneumocystis pneumonia in severe Cushing's syndrome", "Raised liver enzymes; rarely cytopenias"],
        },
        "interactions": ["Paracetamol: toxicity may be increased", "Antiseizure medicines, antidepressants, antipsychotics and corticosteroids: alter test results", "Antihypertensives and potassium-wasting diuretics: watch blood pressure and potassium"],
        "contra": ["Primary adrenal insufficiency", "Hypersensitivity to metyrapone or excipients (parabens)"],
        "cautions": ["Reduced adrenal reserve or hypopituitarism: risk of acute adrenal crisis", "Heart disease or electrolyte disturbance (QTc)", "Causes dizziness: no driving until it settles", "Do not confuse with metyrosine"],
        "boxed": [],
        "admin": ["Take with milk or after food to reduce nausea", "Give a steroid emergency card and sick-day rules when block-and-replace is used", "Start in hospital in severe hypercortisolism"],
        "monitor": ["Serum or urine cortisol weekly while titrating, then every 1 to 2 months", "Use an assay that does not cross-react with 11-deoxycortisol (LC-MS/MS or specific immunoassay)", "Potassium before starting and during treatment", "Blood pressure; ECG in heart disease"],
        "refs": ["ne_metyrapone_smpc", "ne_nieman2015", "ismp_lasa"],
        "check": ["Kidney dosing: no statement found in the SmPC"],
    },
    "osilodrostat": {
        "summary": "Potent oral 11-beta-hydroxylase inhibitor for adults with Cushing's syndrome, including Cushing's disease, when surgery is not possible or not curative.",
        "adult": [
            {"for": "Cushing's syndrome or disease", "routes": [
                {"route": "Oral", "lines": ["Start 2 mg twice daily", "Increase by 1 to 2 mg twice daily, no more often than every 2 weeks", "Usual maintenance 2 to 7 mg twice daily; maximum 30 mg twice daily", "Correct potassium and magnesium and take a baseline ECG first"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": ["No dose change is needed", "Urine free cortisol is harder to interpret in moderate to severe impairment"],
        "hepatic": ["Child-Pugh A: no change", "Child-Pugh B: start 1 mg twice daily", "Child-Pugh C: start 1 mg once daily in the evening", "Monitor cortisol more often"],
        "pregnancy": ["No human data; embryo-fetal harm in animals at high exposure", "Untreated Cushing's syndrome itself carries maternal and fetal risk"],
        "lactation": ["Do not breastfeed during treatment and for 1 week after the last dose"],
        "moa": "Inhibits CYP11B1 (11-beta-hydroxylase), blocking the final step of cortisol synthesis, and also aldosterone synthase. Precursors and androgens rise.",
        "adverse": {
            "common": ["General: fatigue, oedema, decreased appetite", "Gastrointestinal: nausea, diarrhoea", "Musculoskeletal: arthralgia, myalgia", "Nervous system: headache", "Skin in women: hirsutism, hypertrichosis, acne"],
            "serious": ["Adrenal insufficiency, which can occur at any dose and persist after stopping", "QTc prolongation", "Hypokalaemia and hypertension from precursor build-up"],
        },
        "interactions": ["Strong CYP3A4 inhibitors (clarithromycin, itraconazole): halve the dose", "Strong CYP3A4 and CYP2B6 inducers (carbamazepine, phenytoin, phenobarbital, rifampicin): may need a higher dose; reduce when the inducer stops", "Narrow-range CYP1A2 or CYP2C19 substrates (theophylline, tizanidine): use with care", "Other QT-prolonging drugs: additive risk"],
        "contra": ["None listed in the US label apart from hypersensitivity"],
        "cautions": ["QTc above 480 ms: consider pausing", "Hepatic impairment", "Supply and cost may be limiting in India: confirm before planning"],
        "boxed": [],
        "admin": ["Take with or without food, at about the same times each day", "Teach the symptoms of adrenal insufficiency; give glucocorticoid and hold the dose if they occur"],
        "monitor": ["Urine free cortisol and serum cortisol every 1 to 2 weeks while titrating, then every 1 to 2 months", "ECG before starting, within 1 week, and as needed", "Potassium, magnesium and blood pressure", "Cortisol after stopping, as suppression can persist"],
        "refs": ["ne_isturisa_pi", "ne_nieman2015"],
        "check": [],
    },
    "levothyroxine": {
        "summary": "Synthetic T4 for primary hypothyroidism and for central hypothyroidism after pituitary surgery, radiotherapy or apoplexy. In hypopituitarism, cortisol must be replaced first.",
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
        "hepatic": ["No dose change needed; titrate by thyroid tests"],
        "pregnancy": ["Continue; requirement usually rises", "Check TSH and free T4 when pregnancy is confirmed and at least each trimester"],
        "lactation": ["Passes into milk in small amounts; no harm reported; continue"],
        "moa": "Synthetic T4, converted in tissues to T3, which acts on nuclear thyroid hormone receptors to regulate metabolism, heart rate and growth.",
        "adverse": {
            "common": ["Over-replacement: palpitations, tremor, insomnia, heat intolerance, weight loss", "Cardiovascular: tachycardia", "Infants: hyperactivity when started at full dose"],
            "serious": ["Atrial fibrillation, angina or myocardial infarction, mainly in older or cardiac patients", "Adrenal crisis if glucocorticoid deficiency is untreated", "Bone loss with long-term over-treatment", "Unmasking of diabetes insipidus in hypopituitarism"],
        },
        "interactions": ["Calcium, iron, antacids and phosphate binders: separate by at least 4 hours", "Proton pump inhibitors and sucralfate: less absorption", "Rifampicin and phenobarbital speed clearance; phenytoin and carbamazepine lower T4", "Warfarin: effect rises as the patient becomes euthyroid; check INR", "Insulin and oral hypoglycaemics: needs may change"],
        "contra": ["Uncorrected adrenal insufficiency", "Not for obesity or weight loss"],
        "cautions": ["Heart disease and older age: start low", "Hypopituitarism: test and replace cortisol before thyroxine", "Indian tablets come in many strengths (for example Thyronorm, Eltroxin): check the strength in micrograms"],
        "boxed": ["Not for obesity or weight loss; large doses can cause serious or fatal toxicity, especially with sympathomimetic amines"],
        "admin": ["Oral: once daily on an empty stomach, 30 to 60 minutes before breakfast", "Infants: crush the tablet into 5 to 10 mL water and give at once; not with soya formula", "IV: reconstitute with 5 mL sodium chloride 0.9%; give alone, not added to other fluids", "Oral levothyroxine is not advised for myxoedema coma"],
        "monitor": ["Primary hypothyroidism: TSH 6 to 8 weeks after each change", "Central hypothyroidism: free T4", "Infants: TSH and T4 at 2 and 4 weeks, then every 3 to 12 months", "Heart rate and angina in older or cardiac patients"],
        "refs": ["ne_synthroid_pi", "d06_levo_inj_pi", "ne_fleseriu2016", "ismp_lasa"],
        "check": [],
    },
    # ------------------------------------------------------------------ antimicrobials
    "cefazolin": {
        "summary": "First-generation cephalosporin and the standard prophylactic antibiotic for craniotomy, shunt and spinal surgery. Also treats MSSA and streptococcal infection, but does not reach the CSF well enough for meningitis.",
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
        "paeds_note": "Not recommended in premature infants or neonates by the label.",
        "renal": ["Give a normal first dose, then:", "CrCl 35 to 54 mL/min: full dose, at least 8-hourly", "CrCl 11 to 34 mL/min: half dose every 12 hours", "CrCl 10 mL/min or less: half dose every 18 to 24 hours", "Prophylaxis: single dose unchanged; lengthen the redosing interval"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Widely used, including at caesarean section; no fetal harm shown"],
        "lactation": ["Very low levels in milk; compatible with breastfeeding"],
        "moa": "Binds penicillin-binding proteins and blocks cell-wall synthesis, killing the bacteria. Covers MSSA and streptococci; not MRSA, enterococci or most Gram-negative hospital organisms.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Skin: rash, itch", "Local: phlebitis, pain at injection site"],
            "serious": ["Anaphylaxis", "Clostridioides difficile infection", "Seizures with high doses not reduced for kidney failure", "Neutropenia or positive Coombs test with long courses"],
        },
        "interactions": ["Probenecid: raises levels", "Warfarin: INR may rise"],
        "contra": ["Anaphylaxis to cephalosporins"],
        "cautions": ["Severe immediate penicillin allergy: cross-reaction is low (distinct side chain) but take a careful history", "Kidney impairment: reduce treatment doses", "Not for meningitis or ventriculitis"],
        "boxed": [],
        "admin": ["IV injection over 3 to 5 minutes or infusion in 50 to 100 mL", "Time the prophylactic dose so infusion ends before incision", "Where cefazolin is unavailable, Indian units often use cefuroxime by local policy"],
        "monitor": ["Allergy history before the first dose", "Kidney function on treatment courses", "Blood count on long courses"],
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
        "renal": ["No change in kidney failure alone", "Severe kidney impairment: neurotoxicity reported; consider dose reduction", "Not removed by dialysis; no extra dose needed"],
        "hepatic": ["No change with liver impairment alone", "Combined kidney and liver impairment: maximum 2 g a day"],
        "pregnancy": ["Widely used; no fetal harm shown; avoid near term only if neonatal jaundice is a concern"],
        "lactation": ["Levels in milk are low, and it is compatible with breastfeeding"],
        "moa": "Binds penicillin-binding proteins and blocks cell-wall synthesis. Covers pneumococci, meningococci, Haemophilus and many Enterobacterales, and penetrates inflamed meninges. No useful activity against Listeria, Pseudomonas, enterococci or MRSA.",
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
        "summary": "Second-generation cephalosporin used for surgical prophylaxis and for respiratory, skin and urinary infections. Widely used for neurosurgical prophylaxis in Indian units where cefazolin is unavailable; not a first-choice drug for meningitis.",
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
        "paeds_note": "Not established under 3 months of age.",
        "renal": ["CrCl above 20 mL/min: usual dose", "CrCl 10 to 20 mL/min: 750 mg every 12 hours", "CrCl under 10 mL/min: 750 mg every 24 hours", "Haemodialysis: extra dose after each session"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No fetal harm in animals or wide clinical use; use when needed"],
        "lactation": ["Passes into milk in small amounts; generally compatible"],
        "moa": "Cell-wall synthesis inhibitor binding penicillin-binding proteins. Covers MSSA, streptococci, Haemophilus and some Enterobacterales; not Pseudomonas, anaerobes, enterococci or MRSA.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Skin: rash", "Laboratory: eosinophilia, transient raised liver enzymes", "Local: phlebitis"],
            "serious": ["Anaphylaxis", "Clostridioides difficile infection", "Hearing loss reported in children treated for meningitis", "Seizures with high doses in kidney failure"],
        },
        "interactions": ["Probenecid: raises levels", "Loop diuretics and aminoglycosides: watch kidney function at high doses", "Do not mix in the same bag as aminoglycosides"],
        "contra": ["Allergy to cephalosporins"],
        "cautions": ["Severe immediate penicillin allergy", "Kidney impairment: adjust dose"],
        "boxed": [],
        "admin": ["IV injection over 3 to 5 minutes, or infusion", "Reconstituted solution: 24 hours at room temperature"],
        "monitor": ["Allergy history before the first dose", "Kidney function for dosing"],
        "refs": ["ab_cefuroxime_pi", "bratzler", "ismp_lasa"],
        "check": ["Neurosurgical use in Indian units is local practice, not a guideline recommendation"],
    },
    "cefepime": {
        "summary": "Fourth-generation anti-pseudomonal cephalosporin. Paired with vancomycin for empirical treatment of postneurosurgical meningitis, ventriculitis and drain infections.",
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
        "renal": ["For the 2 g every 8 hours regimen:", "CrCl 30 to 60 mL/min: 2 g every 12 hours", "CrCl 11 to 29 mL/min: 2 g every 24 hours", "CrCl under 11 mL/min: 1 g every 24 hours", "Haemodialysis: 1 g every 24 hours, after dialysis on dialysis days"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No increased risk seen with cephalosporins; use when needed"],
        "lactation": ["Very small amounts in milk; compatible with breastfeeding"],
        "moa": "Cell-wall synthesis inhibitor more stable to many beta-lactamases than third-generation agents. Covers Pseudomonas, Enterobacterales and MSSA; not MRSA, enterococci, Listeria or anaerobes.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Skin: rash", "Laboratory: positive Coombs test, raised liver enzymes", "Local: phlebitis"],
            "serious": ["Neurotoxicity: encephalopathy, aphasia, myoclonus, seizures, non-convulsive status epilepticus, sometimes fatal", "Anaphylaxis", "Clostridioides difficile infection"],
        },
        "interactions": ["Aminoglycosides and loop diuretics: additive kidney toxicity"],
        "contra": ["Anaphylaxis to cephalosporins, penicillins or other beta-lactams"],
        "cautions": ["Kidney impairment and older age: highest neurotoxicity risk", "New confusion or drowsiness on cefepime: think drug neurotoxicity or NCSE and get an EEG", "Carbapenem-resistant Gram-negatives are common in Indian ICUs: choose by local antibiogram"],
        "boxed": [],
        "admin": ["IV infusion over about 30 minutes", "Extended infusion is used in some ICUs by local protocol"],
        "monitor": ["Kidney function before and during treatment", "Mental state; EEG if confusion or reduced consciousness", "CSF cultures in ventriculitis"],
        "refs": ["ab_idsa2017", "tunkel", "ab_cefepime_pi"],
        "check": [],
    },
    "ceftazidime": {
        "summary": "Third-generation anti-pseudomonal cephalosporin. Used with vancomycin for postneurosurgical meningitis and ventriculitis, and for Pseudomonas meningitis.",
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
        "renal": ["Consider a 1 g loading dose", "CrCl 31 to 50 mL/min: 1 g every 12 hours", "CrCl 16 to 30 mL/min: 1 g every 24 hours", "CrCl 6 to 15 mL/min: 500 mg every 24 hours; under 5 mL/min every 48 hours", "Haemodialysis: 1 g after each session"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No harm in animal studies; use when clearly needed"],
        "lactation": ["Levels in milk are low, and it is compatible with breastfeeding"],
        "moa": "Cell-wall synthesis inhibitor with strong activity against Pseudomonas and Enterobacterales. Weak against Gram-positives; no activity against MRSA, enterococci, Listeria or anaerobes.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea", "Skin: rash", "Laboratory: eosinophilia, positive Coombs test", "Local: phlebitis"],
            "serious": ["Seizures, encephalopathy, myoclonus and non-convulsive status when levels are high in kidney impairment", "Anaphylaxis", "Clostridioides difficile infection"],
        },
        "interactions": ["Aminoglycosides and loop diuretics: additive kidney toxicity", "Chloramphenicol: possible antagonism", "Do not mix with aminoglycosides or vancomycin in the same bag; flush between"],
        "contra": ["Anaphylaxis to cephalosporins"],
        "cautions": ["Kidney impairment: reduce dose to avoid neurotoxicity", "Many ESBL organisms are resistant: check susceptibility"],
        "boxed": [],
        "admin": ["IV injection over 3 to 5 minutes or infusion over 15 to 30 minutes", "Reconstitution releases gas; vent the vial as directed"],
        "monitor": ["Kidney function for dosing", "Mental state in kidney impairment", "CSF cultures in ventriculitis"],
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
        "renal": ["CrCl 26 to 50 mL/min: full dose every 12 hours", "CrCl 10 to 25 mL/min: half dose every 12 hours", "CrCl under 10 mL/min: half dose every 24 hours", "Dialysis data are limited; give the dose after haemodialysis"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Human data insufficient; no malformations in animals; use when clearly needed"],
        "lactation": ["Passes into milk; weigh benefit; watch the infant for diarrhoea"],
        "moa": "Cell-wall synthesis inhibitor stable to most ESBLs and AmpC enzymes. Covers Pseudomonas, Acinetobacter (variable), Enterobacterales and anaerobes; not MRSA, Enterococcus faecium or carbapenemase producers.",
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
        "summary": "Anti-pseudomonal penicillin with a beta-lactamase inhibitor for hospital pneumonia, intra-abdominal and soft tissue infection. Not recommended for meningitis or ventriculitis.",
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
        "renal": ["CrCl 20 to 40 mL/min: 2.25 g every 6 hours (pneumonia 3.375 g every 6 hours)", "CrCl under 20 mL/min: 2.25 g every 8 hours (pneumonia 2.25 g every 6 hours)", "Haemodialysis: 2.25 g every 12 hours (pneumonia every 8 hours) plus 0.75 g after each session"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Crosses the placenta; human data limited; penicillins are generally used when needed"],
        "lactation": ["Piperacillin passes into milk in small amounts; generally compatible"],
        "moa": "Piperacillin blocks cell-wall synthesis; tazobactam inhibits many beta-lactamases. Covers Pseudomonas, Enterobacterales, anaerobes and enterococci (ampicillin-sensitive); unreliable for ESBL bacteraemia.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Skin: rash", "Laboratory: hypokalaemia, raised liver enzymes", "Local: phlebitis"],
            "serious": ["Anaphylaxis and severe skin reactions", "Clostridioides difficile infection", "Seizures or neuromuscular excitability at high doses in kidney impairment", "Bleeding, leukopenia or neutropenia on long courses", "Acute kidney injury in critical illness, more with vancomycin", "Haemophagocytic lymphohistiocytosis (rare)"],
        },
        "interactions": ["Vancomycin: more acute kidney injury", "Non-depolarising neuromuscular blockers (vecuronium): prolonged block", "Methotrexate: reduced clearance", "Heparin and oral anticoagulants: check coagulation more often", "Aminoglycosides: inactivated if mixed in the same bag"],
        "contra": ["Allergy to penicillins, cephalosporins or beta-lactamase inhibitors"],
        "cautions": ["Sodium load: 2.84 mmol per gram of piperacillin", "Choose by local antibiogram; very widely used in Indian hospitals"],
        "boxed": [],
        "admin": ["IV infusion over 30 minutes; extended infusion by local protocol", "Give aminoglycosides separately"],
        "monitor": ["Kidney function, especially with vancomycin", "Blood count on courses over 21 days", "Electrolytes, including potassium and sodium"],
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
        "renal": ["First dose at least 15 mg/kg whatever the kidney function", "Then adjust dose and interval to levels", "Anuria: about 15 mg/kg, then redose by level"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No harm seen in second and third trimester data; use when needed and monitor levels"],
        "lactation": ["Passes into milk but poorly absorbed orally by the infant; generally compatible"],
        "moa": "Binds the D-alanyl-D-alanine end of cell-wall precursors and blocks cell-wall synthesis. Active only against Gram-positive organisms, including MRSA; penetrates CSF poorly unless meninges are inflamed.",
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
        "check": ["Intraventricular dose range 10 to 20 mg is from the Infectious Diseases Society of America 2017 table; confirm against the full guideline before use"],
    },
    "linezolid": {
        "summary": "Oxazolidinone active against MRSA, VRE and other resistant Gram-positives, with good CSF and oral penetration. An alternative to vancomycin for staphylococcal ventriculitis and shunt infection.",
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
        "renal": ["No dose change; metabolites accumulate in severe impairment", "Haemodialysis: give the dose after dialysis", "More thrombocytopenia in severe kidney impairment"],
        "hepatic": ["No dose change; more thrombocytopenia in moderate to severe liver impairment"],
        "pregnancy": ["No drug-related birth defects identified in case reports; use if needed"],
        "lactation": ["Passes into milk (about 6 to 9% of an infant dose); watch the infant for diarrhoea and vomiting"],
        "moa": "Binds the 50S ribosomal subunit and blocks formation of the initiation complex, stopping protein synthesis. Bacteriostatic against staphylococci and enterococci; a weak reversible MAO inhibitor.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Nervous system: headache", "Laboratory: raised liver enzymes"],
            "serious": ["Myelosuppression (thrombocytopenia, anaemia), more after 2 weeks", "Peripheral and optic neuropathy, mainly beyond 28 days", "Serotonin syndrome with serotonergic drugs", "Lactic acidosis", "Seizures, hyponatraemia (SIADH) and hypoglycaemia in diabetes"],
        },
        "interactions": ["SSRIs, SNRIs, tricyclics, triptans, pethidine, methylene blue: serotonin syndrome", "Sympathomimetics and vasopressors (pseudoephedrine, dopamine, adrenaline): blood pressure rise; titrate carefully", "Large amounts of tyramine-rich food: pressor response", "Rifampicin: lowers linezolid levels", "Insulin and oral hypoglycaemics: hypoglycaemia"],
        "contra": ["Taking an MAO inhibitor or within 2 weeks of one", "Known hypersensitivity"],
        "cautions": ["Existing myelosuppression", "Uncontrolled hypertension, phaeochromocytoma, carcinoid, thyrotoxicosis", "Courses over 28 days: check vision"],
        "boxed": [],
        "admin": ["IV over 30 to 120 minutes; no dose change when switching to oral", "Do not add other drugs to the bag; flush shared lines"],
        "monitor": ["Full blood count weekly", "Visual acuity and colour vision on courses beyond 28 days", "Sodium, glucose and lactate when indicated", "Signs of serotonin toxicity with serotonergic drugs"],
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
        "renal": ["No routine reduction, including anuria", "Haemodialysis: give the dose after the session"],
        "hepatic": ["Severe impairment or hepatic encephalopathy: reduce the dose and monitor levels if available", "Cockayne syndrome: severe, sometimes fatal liver failure"],
        "pregnancy": ["Crosses the placenta; no teratogenicity shown; use when clearly needed"],
        "lactation": ["Milk levels similar to plasma; the UK SmPC advises stopping breastfeeding or the drug"],
        "moa": "Reduced inside anaerobic cells to reactive intermediates that break DNA. Kills anaerobic bacteria and protozoa; no activity against aerobes.",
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
        "boxed": ["Carcinogenic in mice and rats: avoid unnecessary use and keep to recognised indications"],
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
        "check": ["Brain abscess duration and combination follow general teaching; no primary label covers it"],
    },
    "ampicillin": {
        "summary": "Aminopenicillin added to empirical meningitis treatment to cover Listeria in neonates, adults over 50 and the immunocompromised. Also first line for Listeria and enterococcal infection.",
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
        "renal": ["The US label gives no kidney table; reduce in severe impairment with pharmacy advice", "Removed by haemodialysis: give after the session"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Widely used; no fetal harm shown; first choice for Listeria in pregnancy"],
        "lactation": ["Trace amounts in milk; compatible with breastfeeding"],
        "moa": "Binds penicillin-binding proteins and blocks cell-wall synthesis. Covers Listeria, enterococci, streptococci and some Gram-negatives; destroyed by beta-lactamases.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, nausea", "Skin: maculopapular rash, very common in infectious mononucleosis", "Laboratory: eosinophilia"],
            "serious": ["Anaphylaxis", "Clostridioides difficile infection", "Seizures with rapid injection or very high doses in kidney failure", "Interstitial nephritis (rare)"],
        },
        "interactions": ["Allopurinol: more rashes", "Probenecid: delays excretion", "Aminoglycosides: often combined but never mixed in the same bag or line", "Methotrexate: reduced clearance"],
        "contra": ["Hypersensitivity to any penicillin"],
        "cautions": ["Penicillin allergy: co-trimoxazole is the usual Listeria alternative; seek infection advice", "Keep strictly to the 4-hourly schedule in meningitis", "Amoxicillin IV is used interchangeably in UK practice"],
        "boxed": [],
        "admin": ["1 to 2 g doses: IV injection over at least 10 to 15 minutes; rapid injection can cause seizures", "Or dilute and infuse; use within 1 hour of preparation in most fluids", "Stability is poor in glucose; prefer sodium chloride 0.9%"],
        "monitor": ["Allergy history", "Kidney function on high-dose courses", "Blood count on long courses"],
        "refs": ["tunkel", "ab_idsa2017", "ab_nice_men", "ab_ampicillin_pi", "bratzler"],
        "check": ["Adding gentamicin for Listeria meningitis is guideline-optional; local practice varies"],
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
        "pregnancy": ["Registry data show no rise in birth defects; give when indicated, as HSE is life-threatening"],
        "lactation": ["Passes into milk at low infant doses; generally compatible"],
        "moa": "Phosphorylated by viral thymidine kinase, then by host enzymes, to aciclovir triphosphate. This blocks viral DNA polymerase and ends the DNA chain, so it acts mainly in infected cells.",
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
        "summary": "Polymyxin (colistimethate) reserved for carbapenem-resistant Gram-negative infection such as Acinetobacter. For ventriculitis it is given intraventricularly as well as IV because CSF penetration is poor.",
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
        "paeds_note": "No paediatric intraventricular dose is given in the SmPC; specialist microbiology advice only.",
        "renal": ["Give the full loading dose whatever the kidney function", "CrCl 30 to 49 mL/min: 5.5 to 7.5 million IU a day", "CrCl 10 to 29 mL/min: 4.5 to 5.5 million IU a day; under 10 mL/min: 3.5 million IU a day", "Haemodialysis and CRRT: follow the polymyxin consensus doses and give after dialysis"],
        "hepatic": ["There are no data, so use it with care"],
        "pregnancy": ["Crosses the placenta; possible fetal toxicity; use only for life-threatening infection"],
        "lactation": ["Passes into milk; use only if clearly needed"],
        "moa": "Cationic polypeptide that binds lipopolysaccharide and disrupts the Gram-negative outer and inner membranes. Colistimethate is an inactive prodrug converted slowly to colistin.",
        "adverse": {
            "common": ["Kidney: rising creatinine", "Nervous system: perioral and limb paraesthesia, dizziness", "Local: pain at injection site"],
            "serious": ["Acute kidney injury (about 20 to 50%), dose-related and usually reversible", "Neuromuscular blockade with apnoea, more in kidney impairment and myasthenia", "Confusion, slurred speech, visual disturbance, psychosis", "Chemical ventriculitis with intraventricular use", "Pseudo-Bartter syndrome"],
        },
        "interactions": ["Neuromuscular blockers: prolonged block and apnoea", "Aminoglycosides: avoid; additive kidney and neuromuscular toxicity", "Vancomycin, amphotericin B, contrast, cephalosporins: more kidney injury", "Macrolides and fluoroquinolones: caution in myasthenia"],
        "contra": ["Hypersensitivity to colistimethate or polymyxin B"],
        "cautions": ["Myasthenia gravis: use with great caution", "Units cause errors: million IU (UK, EU, India) versus mg CBA (US); 1 million IU is about 33 mg CBA", "Never prescribe in mg of colistimethate sodium", "Polymyxin B is preferred for systemic use where available; colistin for lower urinary infection"],
        "boxed": [],
        "admin": ["IV infusion over 30 to 60 minutes in 50 mL sodium chloride 0.9%", "Bolus up to 2 million IU over 5 minutes only through an implanted port", "Intraventricular: preservative-free, small volume, aseptic technique, by trained staff"],
        "monitor": ["Creatinine and urine output daily", "Neurological symptoms, muscle power and breathing effort", "Electrolytes", "CSF cultures and cell counts during intraventricular therapy"],
        "refs": ["v42_ema_colistin", "nm_colomycin", "nm_colymycin", "nm_tsuji", "ab_idsa2017"],
        "check": ["Intraventricular dose: SmPC 125,000 IU differs from the Infectious Diseases Society of America 2017 table figure (about 10 mg CBA); follow local microbiology protocol"],
    },
    "amphotericin-b-liposomal": {
        "summary": "Lipid formulation of amphotericin B for cryptococcal meningitis, mucormycosis including rhino-orbito-cerebral disease, CNS candidiasis and other invasive fungal infection. Not interchangeable mg for mg with conventional amphotericin.",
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
        "paeds_note": "Not established under 1 month of age.",
        "renal": ["No set adjustment; used in kidney impairment with close monitoring", "Less nephrotoxic than conventional amphotericin"],
        "hepatic": ["There is no set dose change"],
        "pregnancy": ["No adequate human studies; amphotericin is the preferred antifungal for serious infection in pregnancy"],
        "lactation": ["Unknown whether it enters milk; the label advises stopping breastfeeding or the drug"],
        "moa": "Binds ergosterol in the fungal cell membrane, forming pores that leak ions so the cell dies. The liposome carries it to infected tissue with less kidney exposure.",
        "adverse": {
            "common": ["Infusion reactions: fever, chills, rigors, flushing, back or chest pain", "Electrolytes: hypokalaemia, hypomagnesaemia", "Gastrointestinal: nausea, vomiting", "Laboratory: raised creatinine and liver enzymes"],
            "serious": ["Anaphylaxis (rare)", "Acute kidney injury", "Severe hypokalaemia with arrhythmia", "Anaemia"],
        },
        "interactions": ["Nephrotoxic drugs (aminoglycosides, colistin, vancomycin, ciclosporin, contrast): more kidney injury", "Corticosteroids: more hypokalaemia", "Digoxin and neuromuscular blockers: effects increased by hypokalaemia", "Flucytosine: more flucytosine toxicity"],
        "contra": ["Hypersensitivity to amphotericin B or components, unless benefit clearly outweighs risk"],
        "cautions": ["Never substitute conventional amphotericin at liposomal doses: fatal cardiac arrest", "Mucormycosis is common in India: start a full dose and surgery early", "Prehydrate with 500 to 1000 mL sodium chloride 0.9%"],
        "boxed": [],
        "admin": ["Reconstitute with sterile water only; dilute in glucose 5% to 1 to 2 mg/mL (0.2 to 0.5 mg/mL in small children)", "Flush lines with glucose 5%; do not mix with saline", "Infuse over 2 hours, shortening to 1 hour if tolerated; in-line filter at least 1 micron"],
        "monitor": ["Creatinine, potassium and magnesium daily during induction", "Blood count", "Fluid balance", "Infusion reactions with early doses"],
        "refs": ["nm_ambisome", "nm_who_crypto", "nm_hiv_oi", "nm_cornely", "nm_idsa_cand", "ab_idsa2017", "ismp_lasa"],
        "check": [],
    },
    "fluconazole": {
        "summary": "Triazole antifungal for cryptococcal meningitis (with amphotericin and flucytosine), consolidation and maintenance, CNS candidiasis step-down and candidaemia. It raises phenytoin and carbamazepine levels.",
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
        "renal": ["Give the usual loading dose", "CrCl 50 mL/min or less: 50% of the usual dose", "Haemodialysis: full dose after each session"],
        "hepatic": ["No set adjustment; stop if clinical liver disease develops"],
        "pregnancy": ["Avoid unless life-threatening infection; high doses in the first trimester linked to birth defects", "Women on 400 to 800 mg a day: contraception during and for 1 week after"],
        "lactation": ["Low levels after single doses; no data for high doses; use with caution"],
        "moa": "Inhibits fungal lanosterol 14-alpha-demethylase (CYP51), stopping ergosterol synthesis. Fungistatic against Candida and Cryptococcus; good CSF penetration. Inhibits human CYP2C9, 2C19 and 3A4.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, abdominal pain, diarrhoea", "Nervous system: headache", "Skin: rash", "Laboratory: raised liver enzymes"],
            "serious": ["Hepatotoxicity, rarely fatal", "QT prolongation and torsade de pointes", "Exfoliative skin reactions", "Anaphylaxis (rare)", "Adrenal insufficiency (rare)"],
        },
        "interactions": ["Phenytoin: levels rise; check levels", "Carbamazepine: levels rise; risk of toxicity", "Clobazam and other CYP2C19 substrates: higher levels", "Midazolam: higher levels and longer sedation", "Warfarin: INR rises", "Ciclosporin and tacrolimus: levels rise", "Rifampicin: lowers fluconazole levels", "QT-prolonging drugs: additive risk"],
        "contra": ["Hypersensitivity to fluconazole or other azoles", "QT-prolonging CYP3A4 substrates: erythromycin, pimozide, quinidine"],
        "cautions": ["Review antiseizure medicines before starting", "Not adequate alone for cryptococcal induction", "Liver disease, heart disease or electrolyte disturbance"],
        "boxed": [],
        "admin": ["Oral and IV doses are the same (bioavailability over 90%)", "IV infusion no faster than about 10 mL per minute"],
        "monitor": ["Liver tests on long courses", "ECG and potassium with other QT-prolonging drugs", "Phenytoin and carbamazepine levels", "Kidney function for dosing"],
        "refs": ["nm_diflucan", "nm_who_crypto", "nm_hiv_oi", "nm_idsa_cand", "ab_idsa2017", "ismp_lasa"],
        "check": ["IV infusion rate of 10 mL per minute is from general teaching"],
    },
    "co-trimoxazole": {
        "summary": "Trimethoprim with sulfamethoxazole. Neuro uses include Toxoplasma encephalitis, Listeria meningitis in penicillin allergy and Nocardia brain abscess; it also treats and prevents Pneumocystis pneumonia.",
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
        "renal": ["CrCl 15 to 30 mL/min: half dose", "CrCl under 15 mL/min: not recommended unless levels can be monitored", "Measure sulfamethoxazole levels every 2 to 3 days in kidney impairment"],
        "hepatic": ["Contraindicated in severe hepatic impairment"],
        "pregnancy": ["Contraindicated in the first trimester (folate antagonist)", "Avoid near term (neonatal jaundice); give folic acid if used"],
        "lactation": ["Passes into milk; avoid if the infant is under 8 weeks, jaundiced or G6PD deficient"],
        "moa": "Sulfamethoxazole blocks dihydropteroate synthase and trimethoprim blocks dihydrofolate reductase, two steps in bacterial folate synthesis. The pair is synergistic and active against Toxoplasma, Pneumocystis, Listeria and Nocardia.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting", "Skin: rash, itch", "Electrolytes: hyperkalaemia, hyponatraemia", "Laboratory: rising creatinine from blocked secretion"],
            "serious": ["Stevens-Johnson syndrome, TEN and DRESS, highest in the first weeks", "Bone marrow suppression and megaloblastic anaemia", "Haemolysis in G6PD deficiency", "Aseptic meningitis", "Hepatitis"],
        },
        "interactions": ["Methotrexate: serious toxicity", "Warfarin: INR rises", "Phenytoin: levels rise", "ACE inhibitors, ARBs, spironolactone: hyperkalaemia", "Pyrimethamine above 25 mg a week: megaloblastic anaemia", "Ciclosporin: worse kidney function", "Digoxin: levels rise in older people"],
        "contra": ["Hypersensitivity to sulfonamides or trimethoprim", "Severe liver impairment", "Severe kidney impairment without level monitoring", "Previous drug-induced immune thrombocytopenia with either component", "Acute porphyria", "First trimester of pregnancy"],
        "cautions": ["HIV: adverse reactions are more frequent", "G6PD deficiency (common in parts of India)", "Older people and folate deficiency"],
        "boxed": [],
        "admin": ["Dilute IV: 5 mL in 125 mL, 10 mL in 250 mL; infuse over 60 to 90 minutes", "Fluid restriction: 5 mL in 75 mL glucose 5% over up to 1 hour", "Discard if cloudy or crystals form"],
        "monitor": ["Potassium and sodium", "Full blood count on long courses", "Kidney function; drug levels in kidney impairment", "Rash, especially in the first weeks"],
        "refs": ["r3n_cotrimoxazole", "r3n_nih_toxo", "tunkel", "ab_idsa2017"],
        "check": ["Nocardia brain abscess dosing rests on general teaching; the SmPC states no consensus dose"],
    },
    "ganciclovir": {
        "summary": "Guanosine analogue antiviral for CMV disease. In neurology it is used with foscarnet for CMV encephalitis, ventriculitis and polyradiculopathy in immunocompromised patients.",
        "adult": [
            {"for": "CMV encephalitis, ventriculitis or polyradiculopathy", "routes": [
                {"route": "IV infusion", "lines": ["5 mg/kg every 12 hours, with foscarnet (NIH OI guideline)", "At least 21 days, guided by response", "Start ART within 2 weeks in HIV"]},
            ]},
            {"for": "CMV disease (retinitis, colitis) and pre-emptive therapy", "routes": [
                {"route": "IV infusion", "lines": ["Induction 5 mg/kg every 12 hours for 14 to 21 days (7 to 14 days pre-emptive)", "Maintenance 5 mg/kg daily 7 days a week, or 6 mg/kg daily 5 days a week"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The UK SmPC gives no treatment dose under 12 years; prophylaxis uses a BSA and creatinine clearance formula. Congenital CMV and CNS disease need specialist dosing.",
        "renal": ["CrCl 50 to 69 mL/min: induction 2.5 mg/kg every 12 hours; maintenance 2.5 mg/kg daily", "CrCl 25 to 49 mL/min: induction 2.5 mg/kg daily; maintenance 1.25 mg/kg daily", "CrCl 10 to 24 mL/min: induction 1.25 mg/kg daily; maintenance 0.625 mg/kg daily", "Under 10 mL/min: 1.25 mg/kg (induction) or 0.625 mg/kg three times a week after dialysis"],
        "hepatic": ["Not studied; no set adjustment"],
        "pregnancy": ["Teratogenic in animals; avoid unless the mother's need outweighs fetal risk", "Women: contraception for 30 days after; men: barrier contraception for 90 days after"],
        "lactation": ["Contraindicated; stop breastfeeding during treatment"],
        "moa": "Phosphorylated first by a CMV kinase (UL97) and then by host enzymes to ganciclovir triphosphate, which inhibits viral DNA polymerase. It also affects dividing human cells, hence marrow toxicity.",
        "adverse": {
            "common": ["Blood: neutropenia, anaemia, thrombocytopenia", "General: fever", "Gastrointestinal: diarrhoea, nausea", "Local: phlebitis"],
            "serious": ["Severe neutropenia and thrombocytopenia", "Kidney impairment", "Seizures, confusion and other CNS effects", "Infertility, fetal toxicity and potential carcinogenicity"],
        },
        "interactions": ["Imipenem-cilastatin: seizures; avoid", "Mycophenolate, zidovudine, co-trimoxazole and other myelosuppressants: additive marrow toxicity", "Ciclosporin, tacrolimus, amphotericin B, foscarnet: more kidney injury", "Probenecid: raises ganciclovir levels"],
        "contra": ["Hypersensitivity to ganciclovir or valganciclovir", "Breastfeeding"],
        "cautions": ["Do not start if neutrophils under 500 per microlitre, platelets under 25,000 per microlitre or haemoglobin under 8 g/dL", "Kidney impairment: adjust dose", "Handle as a cytotoxic: avoid skin contact with powder or solution"],
        "boxed": ["Haematological toxicity, impaired fertility, fetal toxicity, mutagenesis and carcinogenesis (US label)"],
        "admin": ["IV infusion over 1 hour at no more than 10 mg/mL, in at least 100 mL", "Never as a rapid bolus, IM or SC (pH about 11)", "Use a large vein with good flow"],
        "monitor": ["White cell count every 2 days for the first 14 days, daily if low or kidney impairment", "Full blood count including platelets throughout", "Creatinine to adjust dose", "CSF CMV PCR to guide CNS treatment"],
        "refs": ["r3n_cymevene", "d06_nih_cmv"],
        "check": [],
    },
    "voriconazole": {
        "summary": "Triazole antifungal and primary treatment for CNS aspergillosis. Not active against Mucorales, and contraindicated with carbamazepine and phenobarbital.",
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
        "paeds_note": "Not established under 2 years. 12 to 14 years weighing 50 kg or more, and 15 years and older, take adult doses.",
        "renal": ["CrCl under 50 mL/min: IV vehicle (SBECD) accumulates; prefer oral unless IV is justified", "Oral dosing needs no kidney adjustment; not removed enough by haemodialysis to change dose"],
        "hepatic": ["Child-Pugh A or B: usual loading dose, then halve the maintenance dose", "Child-Pugh C: not studied; use only if benefit outweighs risk"],
        "pregnancy": ["Reproductive toxicity in animals; avoid unless benefit clearly outweighs risk", "Effective contraception during treatment"],
        "lactation": ["Stop breastfeeding during treatment"],
        "moa": "Inhibits fungal CYP51, blocking ergosterol synthesis. Fungicidal against Aspergillus and active against Candida, Scedosporium and Fusarium; good CNS penetration. Inhibits human CYP2C19, 2C9 and 3A4.",
        "adverse": {
            "common": ["Visual disturbance (blurring, altered colour, photophobia), usually transient", "Skin: rash, photosensitivity", "Nervous system: headache, hallucinations", "Laboratory: raised liver enzymes"],
            "serious": ["Hepatotoxicity", "QTc prolongation and torsade de pointes", "Severe skin reactions; squamous cell carcinoma with long-term phototoxicity", "Periostitis with high fluoride on long courses", "Adrenal insufficiency, especially with corticosteroids"],
        },
        "interactions": ["Carbamazepine, phenobarbital, rifampicin, St John's wort: contraindicated (voriconazole levels collapse)", "Phenytoin: lowers voriconazole and voriconazole raises phenytoin", "Ciclosporin: halve the dose; tacrolimus: one third; check levels", "Midazolam and other CYP3A4 substrates: higher levels", "Omeprazole 40 mg or more: halve omeprazole", "Other QT-prolonging drugs: caution"],
        "contra": ["Rifampicin, carbamazepine, phenobarbital or St John's wort", "High-dose ritonavir; efavirenz 400 mg or more a day at standard doses", "Pimozide, quinidine, ivabradine, ergot alkaloids, sirolimus and other listed CYP3A4 substrates", "Hypersensitivity"],
        "cautions": ["Neurosurgical patients on carbamazepine or phenobarbital: switch, for example to levetiracetam, before starting", "Not for rhino-orbito-cerebral mucormycosis: use liposomal amphotericin", "Avoid sunlight on long courses"],
        "boxed": [],
        "admin": ["IV infusion over 1 to 3 hours, no faster than 3 mg/kg per hour; not as a bolus", "Oral: take at least 1 hour before or after food", "Switch IV to oral when clinically appropriate"],
        "monitor": ["Liver tests at baseline, weekly for the first month, then monthly", "Potassium, magnesium and calcium; ECG if QT risk", "Trough levels where available", "Visual symptoms and skin"],
        "refs": ["r3n_vfend", "r3n_idsa_asp", "ab_idsa2017"],
        "check": ["Switching to levetiracetam to avoid the interaction is general teaching"],
    },
    "erythromycin": {
        "summary": "Macrolide antibiotic that also stimulates motilin receptors. In neuro ICU it is mainly used as a short-course prokinetic for feed intolerance; it raises carbamazepine and midazolam levels.",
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
        "renal": ["No set adjustment; hearing loss is more likely in kidney failure at high doses", "Dialysis does not remove it"],
        "hepatic": ["Use with care; monitor liver tests; hearing loss more likely at high doses"],
        "pregnancy": ["Crosses the placenta at low levels; use when clearly needed"],
        "lactation": ["Passes into milk; generally compatible; watch the infant for diarrhoea"],
        "moa": "Binds the 50S ribosomal subunit and blocks protein synthesis. Separately it acts as a motilin receptor agonist, triggering antral contractions and faster gastric emptying.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, cramps, diarrhoea", "Local: venous irritation and phlebitis", "Laboratory: raised liver enzymes"],
            "serious": ["QT prolongation and torsade de pointes", "Cholestatic hepatitis", "Reversible hearing loss at high doses or in kidney or liver failure", "Clostridioides difficile infection", "Worsening weakness in myasthenia gravis"],
        },
        "interactions": ["Carbamazepine, valproate, phenytoin: levels may rise; carbamazepine toxicity is common", "Midazolam, ciclosporin, theophylline: higher levels", "Simvastatin, lovastatin and colchicine: toxicity", "Warfarin: INR rises; digoxin levels rise", "QT-prolonging drugs (including fluconazole): additive risk"],
        "contra": ["Hypersensitivity to macrolides", "Terfenadine, astemizole, cisapride, pimozide, ergotamine or dihydroergotamine", "Lovastatin or simvastatin"],
        "cautions": ["Long QT, low potassium or magnesium", "Myasthenia gravis", "Keep prokinetic courses short to limit resistance"],
        "boxed": [],
        "admin": ["Never as an IV push", "Reconstitute with 10 mL sterile water, then dilute in sodium chloride 0.9% to 1 to 5 mg/mL", "Intermittent doses over 20 to 60 minutes; use within 8 hours"],
        "monitor": ["ECG (QTc) before and during treatment", "Gastric residual volume and feed tolerance", "Levels of carbamazepine and other interacting antiseizure medicines", "Liver tests on longer courses"],
        "refs": ["r3a_espen2023", "r3a_erythro_iv"],
        "check": [],
    },
}
