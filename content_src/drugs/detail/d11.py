# -*- coding: utf-8 -*-
"""Full drug pages, batch 11: the viva medicines added in more_r4_viva.py (temozolomide, bevacizumab, methotrexate,
5-aminolevulinic acid, indocyanine green, adenosine, papaverine, tirofiban, sufentanil, eculizumab, tacrolimus, amifampridine,
deflazacort, corticotropin, apomorphine, primidone, penicillamine, trientine and zinc). Written in our own words from the cited
labels, guidelines and trials; points from general teaching or secondary sources are listed under "check". Pending pharmacist review."""

SOURCES = {
    "d11_lactmed": "Drugs and Lactation Database (LactMed). Bethesda (MD): National Institute of Child Health and Human Development; entries for the named medicines.",
}

DETAIL = {
    "temozolomide": {
        "summary": "Oral alkylating chemotherapy that crosses the blood-brain barrier. It is the standard drug given with radiotherapy and then as maintenance for glioblastoma (the Stupp protocol).",
        "adult": [
            {"for": "Newly diagnosed glioblastoma, with radiotherapy", "routes": [
                {"route": "Oral", "lines": ["75 mg/m2 once daily for 42 days (up to 49) during radiotherapy 60 Gy in 30 fractions", "Give Pneumocystis prophylaxis during this phase"]},
            ]},
            {"for": "Glioblastoma, maintenance after a 4-week break", "routes": [
                {"route": "Oral", "lines": ["Cycle 1: 150 mg/m2 once daily on days 1 to 5 of a 28-day cycle", "Cycles 2 to 6: 200 mg/m2 if the blood count allowed it", "Start each cycle only with ANC at least 1.5 x 10^9/L and platelets at least 100 x 10^9/L"]},
            ]},
            {"for": "Refractory anaplastic astrocytoma", "routes": [
                {"route": "Oral", "lines": ["150 mg/m2 once daily on days 1 to 5 of a 28-day cycle, adjusted by blood counts"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not licensed for children in the US; paediatric neuro-oncology protocols set the dose.",
        "renal": ["No dose change for creatinine clearance above 36 mL/min; not studied in severe impairment or dialysis"],
        "hepatic": ["No change in mild to moderate impairment; use with caution in severe impairment"],
        "pregnancy": ["Can harm the fetus: avoid, and use effective contraception during treatment and for months afterwards (women and men)"],
        "lactation": ["Stop breastfeeding during treatment and for at least a week after the last dose"],
        "moa": "Breaks down without enzymes into MTIC, which methylates guanine in DNA. Unrepaired O6-methylguanine triggers cell death, so tumours that cannot repair it (MGMT promoter methylated) respond better.",
        "adverse": {
            "common": ["Gut: nausea, vomiting, constipation", "General: fatigue, headache, alopecia", "Blood: lymphopenia"],
            "serious": ["Thrombocytopenia and neutropenia", "Pneumocystis pneumonia", "Hepatotoxicity", "Myelodysplasia and secondary leukaemia"],
        },
        "interactions": ["Valproate slightly reduces clearance", "Other marrow-suppressing drugs add to toxicity", "Avoid live vaccines"],
        "contra": ["Hypersensitivity to temozolomide or dacarbazine"],
        "cautions": ["Older patients and women have more marrow toxicity", "Long steroid courses raise the infection risk"],
        "boxed": [],
        "admin": ["Take on an empty stomach at the same time each day, often at bedtime", "Give an antiemetic before each dose", "Swallow capsules whole; do not open or chew them"],
        "monitor": ["Blood count weekly during the concurrent phase and before each cycle", "Liver function before and during treatment"],
        "refs": ["r4_temodar", "p4_stupp2005", "p4_perry2017", "d11_lactmed"],
    },
    "bevacizumab": {
        "summary": "Anti-VEGF monoclonal antibody given intravenously. In neuro practice it is used for recurrent glioblastoma and, off-label, for symptomatic radiation necrosis.",
        "adult": [
            {"for": "Recurrent glioblastoma", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg every 2 weeks", "First infusion over 90 minutes, then 60 and 30 minutes if tolerated"]},
            ]},
            {"for": "Symptomatic radiation necrosis (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["7.5 mg/kg every 3 weeks for 4 doses (Levin 2011 trial regimen)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not licensed for children; safety not established.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Can cause fetal harm; avoid. Use contraception during treatment and for 6 months after"],
        "lactation": ["Advise against breastfeeding during treatment and for 6 months after the last dose"],
        "moa": "Binds VEGF-A so it cannot activate its receptors. New vessel growth and leakiness fall, which reduces contrast enhancement and oedema around tumours and necrosis.",
        "adverse": {
            "common": ["Cardiovascular: hypertension", "Kidney: proteinuria", "General: fatigue, headache, epistaxis"],
            "serious": ["Gastrointestinal perforation", "Poor wound healing", "Haemorrhage, including intracranial", "Arterial thromboembolism", "Posterior reversible encephalopathy syndrome"],
        },
        "interactions": ["Anticoagulants and antiplatelets: more bleeding", "Chemotherapy combinations: more neutropenia"],
        "contra": ["Hypersensitivity to bevacizumab"],
        "cautions": ["Recent surgery or unhealed wounds", "Uncontrolled hypertension", "Recent arterial thrombosis or bleeding"],
        "boxed": [],
        "admin": ["Dilute in 0.9% sodium chloride; do not mix with glucose solutions", "Stop 28 days before elective surgery and wait 28 days after surgery"],
        "monitor": ["Blood pressure before each infusion", "Urine protein", "Neurological signs of bleeding or PRES"],
        "refs": ["r4_avastin", "r4_levin2011"],
    },
    "methotrexate": {
        "summary": "Antifolate used at high doses intravenously for primary CNS lymphoma, intrathecally for leptomeningeal disease, and once weekly as an immunosuppressant. Daily dosing in error has been fatal.",
        "adult": [
            {"for": "Primary CNS lymphoma (specialist protocols)", "routes": [
                {"route": "IV infusion", "lines": ["3 to 8 g/m2 over 2 to 4 hours every 2 to 3 weeks, usually with other drugs", "Hydrate and alkalinise urine (pH above 7) before and after", "Leucovorin rescue starting about 24 hours after the start, guided by levels"]},
            ]},
            {"for": "Immunosuppression (steroid-sparing)", "routes": [
                {"route": "Oral or SC", "lines": ["7.5 to 25 mg ONCE A WEEK on the same day", "Folic acid 5 mg on another day of the week"]},
            ]},
            {"for": "Leptomeningeal disease", "routes": [
                {"route": "Intrathecal (preservative-free)", "lines": ["12 mg per dose on a specialist schedule"]},
            ]},
        ],
        "paeds": [
            {"for": "Leukaemia, lymphoma and juvenile arthritis", "routes": [
                {"route": "Oral, SC, IV or intrathecal", "lines": ["Dose set by protocol and body surface area; intrathecal dose by age"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Cleared by the kidneys: reduce or avoid in impairment; high-dose therapy needs normal kidney function", "Toxic levels with kidney failure: glucarpidase"],
        "hepatic": ["Avoid in significant liver disease for non-cancer uses"],
        "pregnancy": ["Contraindicated for non-cancer uses: causes fetal death and malformations. Effective contraception for women and men"],
        "lactation": ["It is contraindicated during breastfeeding"],
        "moa": "Inhibits dihydrofolate reductase, so cells cannot make thymidine and purines and stop dividing. Leucovorin (folinic acid) bypasses the block and rescues normal cells after high doses.",
        "adverse": {
            "common": ["Gut: nausea, mouth ulcers", "Liver: raised transaminases", "General: fatigue"],
            "serious": ["Bone marrow suppression", "Acute kidney injury with high doses", "Pneumonitis", "Hepatic fibrosis", "Leukoencephalopathy and acute neurotoxicity; arachnoiditis after intrathecal use", "Severe skin reactions"],
        },
        "interactions": ["NSAIDs, proton pump inhibitors, penicillins and probenecid slow clearance", "Co-trimoxazole and trimethoprim: marrow suppression", "Alcohol and other hepatotoxic drugs"],
        "contra": ["Pregnancy and breastfeeding for non-cancer uses", "Alcoholism, chronic liver disease, immunodeficiency or blood dyscrasias (non-cancer uses)", "Hypersensitivity"],
        "cautions": ["Pleural effusion or ascites delay clearance", "Dehydration and acidic urine raise toxicity with high doses"],
        "boxed": ["Serious and sometimes fatal toxicity to marrow, liver, lungs, kidneys, skin and gut", "Embryo-fetal toxicity", "Use only preservative-free products for intrathecal and high-dose use"],
        "admin": ["Write the weekday on weekly prescriptions", "High dose: give through a protocol with urine pH checks and timed levels"],
        "monitor": ["Blood count, creatinine and liver function", "Methotrexate levels at 24, 48 and 72 hours after high doses"],
        "refs": ["r4_mtx", "p4_eano_pcnsl", "ismp_high", "d11_lactmed"],
    },
    "aminolevulinic-acid": {
        "summary": "Oral drink taken before surgery for suspected high-grade glioma. Tumour cells turn it into a fluorescent pigment that glows under blue light, helping the surgeon remove more tumour.",
        "adult": [
            {"for": "Fluorescence-guided resection of suspected high-grade glioma", "routes": [
                {"route": "Oral solution", "lines": ["20 mg/kg dissolved in 50 mL of water", "Take 3 hours (range 2 to 4 hours) before induction of anaesthesia"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not studied in children; not licensed below 18 years.",
        "renal": ["It has not been studied, so use it with caution"],
        "hepatic": ["Not studied; transient rise in liver enzymes is common, so use with caution in liver disease"],
        "pregnancy": ["No adequate human data; use only if clearly needed"],
        "lactation": ["Stop breastfeeding for 24 hours after the dose"],
        "moa": "Taken up by cells and converted to protoporphyrin IX, which builds up in malignant glioma cells. Under blue-violet light the pigment fluoresces red, showing tumour against normal brain.",
        "adverse": {
            "common": ["Gut: nausea, vomiting", "Liver: raised enzymes", "Skin: sensitivity to light"],
            "serious": ["Phototoxic burns with strong light", "Hypotension", "New neurological deficit after resection near eloquent areas"],
        },
        "interactions": ["Photosensitising drugs (tetracyclines, sulfonamides, fluoroquinolones, St John's wort): avoid for 24 hours", "Hepatotoxic drugs: avoid for 24 hours"],
        "contra": ["Hypersensitivity to aminolevulinic acid or porphyrins", "Acute or chronic porphyria"],
        "cautions": ["Pre-existing heart disease or hypotension"],
        "boxed": [],
        "admin": ["Prepare the solution just before use", "Avoid strong light, including direct sunlight and bright room light, for 24 hours"],
        "monitor": ["Blood pressure in theatre", "Liver function after surgery", "Skin exposure in the first 24 hours"],
        "refs": ["r4_gleolan", "p4_stummer2006", "d11_lactmed"],
    },
    "indocyanine-green": {
        "summary": "Near-infrared fluorescent dye injected intravenously. In neurosurgery it shows flow in vessels during aneurysm and AVM surgery (ICG videoangiography).",
        "adult": [
            {"for": "Videoangiography in aneurysm or AVM surgery", "routes": [
                {"route": "IV bolus", "lines": ["0.2 to 0.5 mg/kg, often 25 mg, through a central or large peripheral line", "Can be repeated after a few minutes", "Keep the total below about 2 mg/kg per day"]},
            ]},
            {"for": "Ophthalmic angiography (label)", "routes": [
                {"route": "IV bolus", "lines": ["Up to 40 mg in 2 mL of the supplied diluent"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Used in children in some procedures, but no labelled neurosurgical dose.",
        "renal": ["No dose change: excreted in bile"],
        "hepatic": ["Clearance is slower in liver disease; images may persist longer"],
        "pregnancy": ["No adequate data; use only if needed"],
        "lactation": ["Unlikely to reach the infant in meaningful amounts; short use is generally acceptable"],
        "moa": "Binds plasma proteins and stays in the vessels. Under near-infrared light it emits fluorescence that a microscope camera records, showing whether vessels and branches fill and whether the aneurysm sac is excluded.",
        "adverse": {
            "common": ["Transient fall in pulse oximetry reading"],
            "serious": ["Anaphylaxis (rare)"],
        },
        "interactions": ["Radioactive iodine uptake studies: wait at least a week", "Some heparin products with sodium bisulfite alter its absorption peak"],
        "contra": ["Allergy to indocyanine green or iodide"],
        "cautions": ["Previous reaction to iodinated contrast"],
        "boxed": [],
        "admin": ["Reconstitute with the supplied sterile water just before use", "Warn the anaesthetist before injection"],
        "monitor": ["Blood pressure and oxygen saturation after injection"],
        "refs": ["r4_icg", "r4_raabe2003"],
        "check": ["The neurosurgical dose range comes from published series (Raabe 2003 and later), not the label"],
    },
    "adenosine": {
        "summary": "Ultra-short-acting antiarrhythmic given as a rapid IV bolus. It converts supraventricular tachycardia and, in larger doses, gives seconds of asystole to soften an aneurysm during clipping.",
        "adult": [
            {"for": "Paroxysmal supraventricular tachycardia", "routes": [
                {"route": "Rapid IV bolus", "lines": ["6 mg followed at once by a saline flush", "If no response in 1 to 2 minutes, 12 mg; may repeat 12 mg once", "Use smaller doses (about 3 mg) through a central line"]},
            ]},
            {"for": "Flow arrest during aneurysm clipping (off-label)", "routes": [
                {"route": "Rapid IV bolus, central line", "lines": ["About 0.3 to 0.4 mg/kg ideal body weight", "A median of 0.34 mg/kg gave about 57 seconds of profound hypotension (Guinn 2011)", "External pacing pads on before the first dose"]},
            ]},
        ],
        "paeds": [
            {"for": "Supraventricular tachycardia", "routes": [
                {"route": "Rapid IV bolus", "lines": ["Under 50 kg: 0.05 to 0.1 mg/kg, increased by 0.05 to 0.1 mg/kg steps to a maximum single dose of 0.3 mg/kg (label)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Endogenous compound; used for SVT in pregnancy when needed"],
        "lactation": ["Very short half-life; no special precautions"],
        "moa": "Activates A1 receptors in the AV node, briefly blocking conduction, and A2A receptors on vessels, causing vasodilation. Cleared from blood within seconds.",
        "adverse": {
            "common": ["Flushing, chest tightness, dyspnoea", "Headache, light-headedness", "Brief sense of impending doom"],
            "serious": ["Prolonged asystole or heart block", "Bronchospasm", "Atrial fibrillation or ventricular arrhythmia"],
        },
        "interactions": ["Dipyridamole: greatly enhances effect", "Theophylline and caffeine: block effect", "Carbamazepine: more heart block"],
        "contra": ["Second- or third-degree AV block or sick sinus syndrome without a pacemaker", "Hypersensitivity"],
        "cautions": ["Asthma or COPD with bronchospasm", "Heart transplant recipients are very sensitive"],
        "boxed": [],
        "admin": ["Give as fast as possible into a large vein, then flush with 20 mL saline", "Record a rhythm strip during the dose"],
        "monitor": ["Continuous ECG", "Blood pressure", "Defibrillator and pacing ready"],
        "refs": ["r4_adenosine", "p4_guinn2011"],
    },
    "papaverine": {
        "summary": "Direct smooth muscle relaxant. Neurosurgeons apply it topically to cerebral arteries in spasm during surgery; intra-arterial use for vasospasm after SAH has largely given way to calcium channel blockers.",
        "adult": [
            {"for": "Arterial spasm (label)", "routes": [
                {"route": "IV (slow) or IM", "lines": ["30 to 120 mg, repeated every 3 hours as needed", "Inject IV over 1 to 2 minutes"]},
            ]},
            {"for": "Cerebral vasospasm after SAH (off-label, endovascular)", "routes": [
                {"route": "Intra-arterial infusion", "lines": ["Diluted (commonly 0.3%) and infused slowly into the affected artery", "Totals of up to about 300 mg per vascular territory are reported"]},
            ]},
            {"for": "Topical use in surgery", "routes": [
                {"route": "Topical on cotton patties", "lines": ["Diluted solution applied to the vessel for a few minutes"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No established paediatric dose.",
        "renal": ["There is no specific guidance"],
        "hepatic": ["Use with caution; can cause hepatic hypersensitivity"],
        "pregnancy": ["Safety has not been established"],
        "lactation": ["There are no data, so avoid it unless it is needed"],
        "moa": "Inhibits phosphodiesterase in smooth muscle, raising cyclic AMP and GMP, so arteries dilate directly. The effect lasts only hours.",
        "adverse": {
            "common": ["Flushing, sweating, nausea", "Hypotension"],
            "serious": ["Arrhythmia with rapid IV injection", "Hepatic hypersensitivity with jaundice", "After intra-arterial use: raised ICP, seizures, mydriasis, visual loss, brainstem depression"],
        },
        "interactions": ["Levodopa: effect may be reduced", "Antihypertensives: more hypotension"],
        "contra": ["Complete AV block (IV use)", "Hypersensitivity"],
        "cautions": ["Glaucoma", "Recent myocardial infarction or conduction disease"],
        "boxed": [],
        "admin": ["Do not mix with lactated Ringer's (precipitates)", "Inject IV slowly"],
        "monitor": ["Blood pressure and ECG", "ICP and neurological state during intra-arterial use"],
        "refs": ["r4_papaverine", "aha_sah"],
        "check": ["Intra-arterial and topical regimens are practice from case series, not the label"],
    },
    "tirofiban": {
        "summary": "Short-acting IV glycoprotein IIb/IIIa platelet blocker. Licensed for acute coronary syndrome; used off-label as rescue for thrombus during neurointervention.",
        "adult": [
            {"for": "Non-ST-elevation acute coronary syndrome (label)", "routes": [
                {"route": "IV", "lines": ["25 mcg/kg over 5 minutes or less", "Then 0.15 mcg/kg/min for up to 18 hours"]},
            ]},
            {"for": "Rescue during neurointervention (off-label)", "routes": [
                {"route": "Intra-arterial or IV", "lines": ["Bolus and infusion doses vary between centres; follow the local protocol"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not established in children.",
        "renal": ["Creatinine clearance 60 mL/min or less: keep the bolus, halve the infusion to 0.075 mcg/kg/min", "Haemodialysis removes it"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Limited human data; use only if needed"],
        "lactation": ["No data; avoid breastfeeding during infusion"],
        "moa": "Blocks the platelet glycoprotein IIb/IIIa receptor so fibrinogen cannot link platelets, stopping aggregation whatever the trigger. The block reverses within hours of stopping.",
        "adverse": {
            "common": ["Minor bleeding at access sites", "Bradycardia, dizziness"],
            "serious": ["Major and intracranial bleeding", "Acute profound thrombocytopenia"],
        },
        "interactions": ["Heparin, antiplatelets, thrombolytics and anticoagulants: more bleeding"],
        "contra": ["Active bleeding or bleeding diathesis", "Major surgery or severe trauma in the past month", "Thrombocytopenia with previous glycoprotein IIb/IIIa exposure", "Hypersensitivity"],
        "cautions": ["Recent stroke or intracranial haemorrhage", "Severe uncontrolled hypertension"],
        "boxed": [],
        "admin": ["Use the premixed bag; calculate by weight", "Bolus from the infusion bag or vial, not by mixing"],
        "monitor": ["Platelet count within 6 hours and daily", "Haemoglobin", "ACT or aPTT with heparin"],
        "refs": ["r4_aggrastat", "ismp_high"],
        "check": ["Neurointerventional use rests on case series and Asian trials; doses vary"],
    },
    "sufentanil": {
        "summary": "Potent short-acting opioid used intravenously in balanced anaesthesia and TIVA, including neuroanaesthesia, and epidurally in labour.",
        "adult": [
            {"for": "Analgesic adjunct in balanced anaesthesia", "routes": [
                {"route": "IV", "lines": ["1 to 2 mcg/kg at induction", "10 to 25 mcg increments as needed"]},
            ]},
            {"for": "Infusion during TIVA (practice)", "routes": [
                {"route": "IV infusion", "lines": ["About 0.2 to 0.5 mcg/kg/h after a loading dose", "Stop 30 to 60 minutes before the end of surgery"]},
            ]},
            {"for": "Labour analgesia", "routes": [
                {"route": "Epidural", "lines": ["10 to 15 mcg with bupivacaine (label)"]},
            ]},
        ],
        "paeds": [
            {"for": "Anaesthesia for cardiovascular surgery (label)", "routes": [
                {"route": "IV", "lines": ["10 to 25 mcg/kg with 100% oxygen; maintenance 25 to 50 mcg increments"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed. Titrate to effect"],
        "hepatic": ["Clearance falls in severe impairment: titrate carefully"],
        "pregnancy": ["Neonatal respiratory depression after labour use; have naloxone ready"],
        "lactation": ["Small amounts pass into milk; a single perioperative dose is acceptable"],
        "moa": "Strong mu-opioid agonist about 5 to 10 times as potent as fentanyl. Highly lipid soluble, so it acts within minutes and, after infusions of a few hours, wears off faster than fentanyl.",
        "adverse": {
            "common": ["Respiratory depression", "Nausea and vomiting", "Bradycardia and hypotension", "Pruritus"],
            "serious": ["Apnoea", "Chest wall rigidity with large rapid doses", "Serotonin syndrome with serotonergic drugs"],
        },
        "interactions": ["CYP3A4 inhibitors raise levels", "Benzodiazepines and other depressants: profound respiratory depression", "MAO inhibitors and serotonergic drugs"],
        "contra": ["Hypersensitivity", "Use without airway support and monitoring"],
        "cautions": ["Raised ICP with spontaneous breathing (hypercapnia)", "Elderly and obese patients"],
        "boxed": ["Life-threatening respiratory depression; risks with CYP3A4 inhibitors and with benzodiazepines; addiction and misuse"],
        "admin": ["Dosed in micrograms; label syringes clearly", "Give rapid boluses slowly to reduce rigidity"],
        "monitor": ["Respiratory rate, SpO2 and end-tidal CO2", "Heart rate and blood pressure"],
        "refs": ["r4_sufenta", "ismp_high", "d11_lactmed"],
        "check": ["Infusion rates are common practice, not from the label"],
    },
    "eculizumab": {
        "summary": "Complement C5 inhibitor given by IV infusion for refractory AChR-antibody-positive generalised myasthenia gravis and AQP4-positive NMOSD. It carries a serious risk of meningococcal infection.",
        "adult": [
            {"for": "Generalised myasthenia gravis and NMOSD", "routes": [
                {"route": "IV infusion", "lines": ["900 mg weekly for 4 weeks", "1200 mg in week 5", "Then 1200 mg every 2 weeks"]},
            ]},
            {"for": "After plasma exchange or IVIg", "routes": [
                {"route": "IV infusion", "lines": ["Supplemental dose within the times set in the label, because these treatments remove the drug"]},
            ]},
        ],
        "paeds": [
            {"for": "Generalised myasthenia gravis, age 6 and over (label)", "routes": [
                {"route": "IV infusion", "lines": ["Weight-band dosing as set out in the label"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Human IgG crosses the placenta; use only if clearly needed"],
        "lactation": ["Very little is likely to reach the infant; usually acceptable"],
        "moa": "Binds complement protein C5 and stops it splitting into C5a and C5b, so the membrane attack complex cannot form and damage the neuromuscular junction or astrocytes.",
        "adverse": {
            "common": ["Headache", "Upper respiratory and urinary infections", "Nausea, diarrhoea"],
            "serious": ["Meningococcal sepsis and meningitis", "Disseminated gonococcal infection", "Infusion reactions"],
        },
        "interactions": ["Plasma exchange and IVIg lower levels"],
        "contra": ["Unresolved meningococcal infection", "Not vaccinated against meningococcus, unless delay is riskier"],
        "cautions": ["Any active systemic infection"],
        "boxed": ["Life-threatening and fatal meningococcal infections: vaccinate at least 2 weeks before the first dose and watch for early signs"],
        "admin": ["Dilute to 5 mg/mL and infuse over 35 minutes in adults", "Observe for an hour after the infusion"],
        "monitor": ["Fever, headache, neck stiffness or rash: treat as meningococcal infection", "Myasthenia symptoms if doses are delayed or stopped"],
        "refs": ["r4_soliris", "mg_consensus", "d11_lactmed"],
    },
    "tacrolimus": {
        "summary": "Calcineurin inhibitor used to prevent transplant rejection and, off-label outside Japan, as a steroid-sparing drug in myasthenia gravis. It is a classic cause of PRES and tremor.",
        "adult": [
            {"for": "Myasthenia gravis (off-label outside Japan)", "routes": [
                {"route": "Oral", "lines": ["About 3 mg once daily, or 0.1 mg/kg/day in two doses", "Adjust to trough level and response"]},
            ]},
            {"for": "Transplant rejection prophylaxis", "routes": [
                {"route": "Oral or IV", "lines": ["Weight-based dose by organ type, adjusted to whole-blood trough levels"]},
            ]},
        ],
        "paeds": [
            {"for": "Transplant rejection prophylaxis", "routes": [
                {"route": "Oral", "lines": ["Weight-based dose by organ, often higher per kg than adults, adjusted to trough level"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change for kinetics, but it is nephrotoxic: reduce or stop if creatinine rises"],
        "hepatic": ["Severe impairment raises levels: lower doses and closer trough monitoring"],
        "pregnancy": ["Used in transplant pregnancies when needed; risk of preterm birth and neonatal hyperkalaemia"],
        "lactation": ["Passes into milk in small amounts; many transplant units allow breastfeeding with infant monitoring"],
        "moa": "Binds FKBP-12 inside T cells; the complex blocks calcineurin, so the transcription factor NFAT is not activated and interleukin-2 is not made, halting T-cell activation.",
        "adverse": {
            "common": ["Tremor and headache", "Hypertension", "Hyperglycaemia", "Diarrhoea", "Hyperkalaemia and hypomagnesaemia"],
            "serious": ["Nephrotoxicity", "Posterior reversible encephalopathy syndrome and seizures", "Serious infections and lymphoma", "QT prolongation"],
        },
        "interactions": ["Azoles, macrolides, diltiazem and grapefruit raise levels", "Rifampicin, carbamazepine, phenytoin and phenobarbital lower levels", "Nephrotoxic drugs and potassium-sparing diuretics"],
        "contra": ["Hypersensitivity to tacrolimus; IV product with castor oil derivative sensitivity"],
        "cautions": ["Long QT", "Diabetes", "Existing kidney disease"],
        "boxed": ["Malignancies and serious infections; prescribe only with experience in immunosuppression"],
        "admin": ["Take at the same times each day, consistently with or without food", "Do not substitute brands or formulations without monitoring"],
        "monitor": ["Trough levels", "Creatinine, potassium, magnesium, glucose", "Blood pressure"],
        "refs": ["r4_prograf", "mg_consensus", "d11_lactmed"],
        "check": ["The myasthenia gravis dose is from Japanese practice and published series, not a US label"],
    },
    "amifampridine": {
        "summary": "Potassium channel blocker that increases acetylcholine release. It is the symptomatic treatment of Lambert-Eaton myasthenic syndrome.",
        "adult": [
            {"for": "Lambert-Eaton myasthenic syndrome", "routes": [
                {"route": "Oral", "lines": ["Start 15 to 30 mg daily in 3 to 4 doses", "Increase by 5 mg every 3 to 4 days", "Maximum 20 mg per dose and 100 mg per day"]},
            ]},
        ],
        "paeds": [
            {"for": "Lambert-Eaton myasthenic syndrome, age 6 and over (US label)", "routes": [
                {"route": "Oral", "lines": ["Under 45 kg: start 5 to 15 mg daily in divided doses, maximum 50 mg/day", "45 kg or more: adult dosing"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Start at the lowest dose and titrate slowly"],
        "hepatic": ["Start at the lowest dose and titrate slowly"],
        "pregnancy": ["Data are limited, so use it only if it is clearly needed"],
        "lactation": ["There are no data, so weigh the benefit against the risk"],
        "moa": "Blocks presynaptic voltage-gated potassium channels, prolonging the action potential at the nerve terminal so more calcium enters through the remaining channels and more acetylcholine is released.",
        "adverse": {
            "common": ["Perioral and limb tingling", "Upper respiratory infection", "Abdominal pain, nausea, diarrhoea", "Headache"],
            "serious": ["Seizures", "Severe hypersensitivity"],
        },
        "interactions": ["Drugs that lower seizure threshold", "Cholinergic and anticholinergic drugs", "QT-prolonging drugs"],
        "contra": ["History of seizures", "Hypersensitivity"],
        "cautions": ["Slow NAT2 acetylators have higher levels", "Long QT"],
        "boxed": [],
        "admin": ["Can be taken with or without food; spread doses through the day"],
        "monitor": ["Muscle strength and side effects", "ECG at baseline and periodically"],
        "refs": ["r4_firdapse"],
        "check": ["Search for small cell lung cancer in LEMS is general teaching"],
    },
    "deflazacort": {
        "summary": "Oral glucocorticoid licensed in the US for Duchenne muscular dystrophy from age 2. It slows loss of muscle strength.",
        "adult": [
            {"for": "Duchenne muscular dystrophy (older patients continuing treatment)", "routes": [
                {"route": "Oral", "lines": ["0.9 mg/kg once daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Duchenne muscular dystrophy, age 2 and over", "routes": [
                {"route": "Oral", "lines": ["0.9 mg/kg once daily", "Start before motor decline begins (care consensus)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No change in mild to moderate impairment; not studied in severe impairment"],
        "pregnancy": ["Corticosteroids may affect the fetus; use only if needed"],
        "lactation": ["Corticosteroids pass into milk; use the lowest dose"],
        "moa": "Prodrug of an active glucocorticoid that binds the glucocorticoid receptor and dampens inflammation and muscle fibre damage in dystrophic muscle. About 6 mg is equivalent to 5 mg prednisolone.",
        "adverse": {
            "common": ["Cushingoid appearance and weight gain", "Irritability and behaviour change", "Hirsutism, erythema", "Frequent urination"],
            "serious": ["Adrenal suppression", "Cataract", "Osteoporosis and vertebral fractures", "Growth suppression", "Serious skin reactions (rare)"],
        },
        "interactions": ["Strong or moderate CYP3A4 inhibitors: give one third of the dose", "Strong or moderate inducers: avoid", "Live vaccines"],
        "contra": ["Hypersensitivity"],
        "cautions": ["Infections", "Diabetes", "Behaviour problems"],
        "boxed": [],
        "admin": ["Give once daily with or without food; tablets can be crushed into applesauce"],
        "monitor": ["Height, weight and blood pressure", "Glucose", "Eye checks for cataract", "Bone health"],
        "refs": ["r4_emflaza", "r4_birnkrant2018"],
    },
    "corticotropin": {
        "summary": "ACTH preparation given by injection. Its main neuro use is infantile spasms; tetracosactide depot is the form used outside the US.",
        "adult": [
            {"for": "MS relapse (US label)", "routes": [
                {"route": "IM or SC", "lines": ["80 to 120 units daily for 2 to 3 weeks"]},
            ]},
        ],
        "paeds": [
            {"for": "Infantile spasms, under 2 years (US label)", "routes": [
                {"route": "IM", "lines": ["150 units/m2 per day in 2 divided doses for 2 weeks", "Then taper over 2 weeks"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No specific guidance; watch fluid and sodium retention"],
        "hepatic": ["There is no specific guidance"],
        "pregnancy": ["Can harm the fetus in animal studies; use only if clearly needed"],
        "lactation": ["Unknown; weigh benefit against risk"],
        "moa": "Stimulates the adrenal cortex to make cortisol, corticosterone and androgens, and may act directly on brain melanocortin receptors, which may explain its effect on spasms.",
        "adverse": {
            "common": ["Irritability and sleep disturbance", "Hypertension", "Weight gain and Cushingoid appearance", "Hyperglycaemia"],
            "serious": ["Serious infection", "Hypokalaemia", "Cardiac hypertrophy in infants", "Adrenal suppression", "GI bleeding"],
        },
        "interactions": ["Live vaccines", "Antidiabetic drugs", "Diuretics (hypokalaemia)"],
        "contra": ["IV use", "Scleroderma, osteoporosis, systemic fungal infection, ocular herpes simplex", "Recent surgery, peptic ulcer, heart failure, uncontrolled hypertension",
                   "Primary adrenal insufficiency or overactivity", "Suspected congenital infection in infants", "Porcine protein sensitivity (Acthar)"],
        "cautions": ["Diabetes", "Psychiatric illness", "Hypothyroidism"],
        "boxed": [],
        "admin": ["Warm the gel to room temperature before injecting", "Never give intravenously"],
        "monitor": ["Blood pressure, glucose and electrolytes", "Weight", "Infection signs", "EEG response in infantile spasms"],
        "refs": ["r4_acthar", "p4_iciss"],
    },
    "apomorphine": {
        "summary": "Injectable dopamine agonist that rescues 'off' periods in advanced Parkinson's disease within minutes; also given as a continuous subcutaneous infusion.",
        "adult": [
            {"for": "'Off' episodes in Parkinson's disease", "routes": [
                {"route": "SC injection (pen)", "lines": ["Test dose 2 mg under supervision with lying and standing BP", "Increase by 1 mg steps; usual 3 to 6 mg per dose", "Maximum 6 mg per dose and 20 mg per day (US label)"]},
            ]},
            {"for": "Severe motor fluctuations", "routes": [
                {"route": "Continuous SC infusion", "lines": ["Usually started at 1 mg/h during waking hours and adjusted by the specialist team"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not used in children.",
        "renal": ["Mild to moderate impairment: start with 1 mg test dose (US label)"],
        "hepatic": ["Mild to moderate impairment: use with caution; higher exposure"],
        "pregnancy": ["Data are limited, so avoid it unless it is needed"],
        "lactation": ["Unknown; may suppress prolactin and milk supply"],
        "moa": "Stimulates D1 and D2 receptors directly, bypassing the failing nigrostriatal neurones. Given subcutaneously it acts in about 10 minutes and lasts about an hour.",
        "adverse": {
            "common": ["Nausea and vomiting", "Yawning, somnolence", "Dizziness and orthostatic hypotension", "Injection-site nodules", "Dyskinesia"],
            "serious": ["Profound hypotension with 5-HT3 antagonists", "Sudden sleep attacks", "Hallucinations and impulse control disorders", "QT prolongation", "Haemolytic anaemia with infusion"],
        },
        "interactions": ["5-HT3 antagonists (ondansetron and others): contraindicated", "Antihypertensives and nitrates", "Dopamine antagonists reduce its effect"],
        "contra": ["Concomitant 5-HT3 antagonists", "Hypersensitivity, including to sulfite"],
        "cautions": ["Heart disease and long QT", "Psychosis or dementia"],
        "boxed": [],
        "admin": ["Rotate injection sites", "Start an antiemetic that is not a dopamine antagonist before the first doses"],
        "monitor": ["Lying and standing blood pressure", "ECG", "Blood count and Coombs test on long-term infusion"],
        "refs": ["r4_apokyn", "nm_nice_ng71"],
        "check": ["Infusion starting rates are UK practice, not from the US label"],
    },
    "primidone": {
        "summary": "Older barbiturate antiseizure drug, metabolised partly to phenobarbital. Now used mainly, at low doses, for essential tremor.",
        "adult": [
            {"for": "Focal and generalised tonic-clonic seizures", "routes": [
                {"route": "Oral", "lines": ["Days 1 to 3: 100 to 125 mg at bedtime", "Days 4 to 6: twice daily; days 7 to 9: three times daily", "Maintenance 250 mg three to four times daily; maximum 2 g/day"]},
            ]},
            {"for": "Essential tremor (off-label in many countries)", "routes": [
                {"route": "Oral", "lines": ["Start 12.5 to 25 mg at bedtime", "Increase slowly; usual 50 to 250 mg/day"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy, under 8 years (US label)", "routes": [
                {"route": "Oral", "lines": ["Start 50 mg at bedtime and increase over 10 days", "Maintenance 125 to 250 mg three times daily (10 to 25 mg/kg/day)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Phenobarbital accumulates: reduce dose or lengthen the interval in impairment"],
        "hepatic": ["Use with caution; can precipitate encephalopathy in severe disease"],
        "pregnancy": ["Raised risk of malformations; neonatal bleeding and withdrawal. Folic acid before conception and vitamin K for the newborn"],
        "lactation": ["Passes into milk; watch the infant for sedation and poor feeding"],
        "moa": "Primidone and its metabolites phenobarbital and phenylethylmalonamide reduce neuronal excitability; phenobarbital prolongs GABA-A channel opening. The mechanism in tremor is unclear.",
        "adverse": {
            "common": ["Sedation, dizziness, ataxia", "Nausea", "First-dose acute toxic reaction"],
            "serious": ["Megaloblastic anaemia", "Osteomalacia", "Suicidal thoughts", "Serious skin reactions", "Withdrawal seizures"],
        },
        "interactions": ["Enzyme inducer: lowers contraceptives, warfarin, DOACs, steroids and other antiseizure drugs", "Valproate and phenytoin raise phenobarbital", "Alcohol and CNS depressants"],
        "contra": ["Porphyria", "Hypersensitivity to phenobarbital"],
        "cautions": ["Respiratory disease", "Depression", "Older patients (falls)"],
        "boxed": [],
        "admin": ["Start at bedtime", "Do not stop suddenly"],
        "monitor": ["Primidone and phenobarbital levels when needed", "Blood count", "Mood"],
        "refs": ["r4_mysoline", "r4_zesiewicz2011", "d11_lactmed"],
    },
    "penicillamine": {
        "summary": "Oral copper chelator used for Wilson disease, and for cystinuria. It has many immune side effects and can worsen neurological symptoms early in treatment.",
        "adult": [
            {"for": "Wilson disease", "routes": [
                {"route": "Oral", "lines": ["Start 250 to 500 mg/day; increase by 250 mg every 4 to 7 days", "Target 1 to 1.5 g/day in 2 to 4 doses; maintenance about 750 to 1000 mg/day", "Maximum 2 g/day; give pyridoxine 25 to 50 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Wilson disease", "routes": [
                {"route": "Oral", "lines": ["About 20 mg/kg/day in 2 to 3 doses, rounded to the nearest 250 mg (guideline)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Avoid in significant kidney impairment; stop if proteinuria becomes heavy"],
        "hepatic": ["No dose change; used in Wilson liver disease"],
        "pregnancy": ["Continue in Wilson disease at the lowest effective dose (often reduced by 25 to 50% in the third trimester); otherwise contraindicated"],
        "lactation": ["Not recommended by the manufacturer; guideline opinion varies"],
        "moa": "Thiol group binds copper, forming a soluble complex excreted in urine; it may also induce metallothionein. It also binds cystine and alters immune function.",
        "adverse": {
            "common": ["Loss of taste", "Nausea, anorexia", "Rash and early hypersensitivity (fever, lymphadenopathy)"],
            "serious": ["Aplastic anaemia, agranulocytosis, thrombocytopenia", "Proteinuria, nephrotic syndrome, Goodpasture syndrome", "Drug-induced myasthenia and lupus", "Pemphigus and elastosis perforans serpiginosa", "Early neurological worsening in Wilson disease"],
        },
        "interactions": ["Iron, zinc and antacids: separate by 2 hours", "Gold, antimalarials, cytotoxics: more marrow toxicity"],
        "contra": ["Previous penicillamine-related aplastic anaemia or agranulocytosis", "Pregnancy, except Wilson disease and cystinuria", "Rheumatoid arthritis with kidney impairment"],
        "cautions": ["Penicillin allergy (possible cross-reactivity)", "Neurological Wilson disease (start low)"],
        "boxed": ["Physicians should be familiar with its toxicity; patients need close supervision"],
        "admin": ["Take on an empty stomach, 1 hour before or 2 hours after food"],
        "monitor": ["Blood count and urinalysis every 2 weeks for 6 months, then monthly", "24-hour urinary copper", "Liver function"],
        "refs": ["r4_cuprimine", "p4_aasld_wilson", "p4_easl_wilson"],
        "check": ["Paediatric dose and pregnancy dose reduction come from the AASLD and EASL guidance"],
    },
    "trientine": {
        "summary": "Copper chelator for Wilson disease, better tolerated than penicillamine and often preferred in neurological disease.",
        "adult": [
            {"for": "Wilson disease", "routes": [
                {"route": "Oral (trientine hydrochloride)", "lines": ["750 to 1250 mg/day in 2 to 4 doses; maximum 2 g/day (US label)", "Guidelines: 900 to 2700 mg/day initially, 900 to 1500 mg/day maintenance"]},
            ]},
        ],
        "paeds": [
            {"for": "Wilson disease (US label)", "routes": [
                {"route": "Oral", "lines": ["500 to 750 mg/day in divided doses; maximum 1500 mg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["There are few data, so use it with caution"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Continue in Wilson disease at the lowest effective dose; stopping risks liver failure"],
        "lactation": ["There are few data, so weigh the benefit against the risk"],
        "moa": "A polyamine that chelates copper and increases urinary copper excretion, and may reduce intestinal copper absorption.",
        "adverse": {
            "common": ["Nausea", "Iron deficiency"],
            "serious": ["Early neurological worsening", "Colitis", "Lupus-like reactions", "Hypersensitivity"],
        },
        "interactions": ["Iron and mineral supplements: separate by 2 hours", "Zinc: take at different times"],
        "contra": ["Hypersensitivity"],
        "cautions": ["Iron deficiency", "Neurological Wilson disease (start low)"],
        "boxed": [],
        "admin": ["Take on an empty stomach", "Swallow capsules whole", "Hydrochloride and tetrahydrochloride salts have different doses"],
        "monitor": ["24-hour urinary copper and non-caeruloplasmin copper", "Blood count and iron studies"],
        "refs": ["r4_syprine", "p4_aasld_wilson", "p4_easl_wilson"],
    },
    "zinc-acetate": {
        "summary": "Oral zinc that blocks copper absorption from the gut. It is used to maintain treatment in Wilson disease and for presymptomatic relatives.",
        "adult": [
            {"for": "Wilson disease, maintenance or presymptomatic", "routes": [
                {"route": "Oral", "lines": ["50 mg elemental zinc three times daily", "Take on an empty stomach, at least 1 hour away from food and chelators"]},
            ]},
        ],
        "paeds": [
            {"for": "Wilson disease", "routes": [
                {"route": "Oral", "lines": ["Age 10 and over: 50 mg elemental zinc three times daily", "Age 6 to 16 and under 57 kg: 25 mg three times daily (US label)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Considered safe; continue in Wilson disease"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "Induces metallothionein in gut lining cells; it binds copper from food and secretions, and the copper is lost in faeces when the cells are shed.",
        "adverse": {
            "common": ["Gastric irritation and nausea"],
            "serious": ["Raised amylase and lipase (usually without pancreatitis)", "Copper deficiency with over-treatment (anaemia, myelopathy)"],
        },
        "interactions": ["Chelators: separate by at least 1 hour", "Reduces absorption of tetracyclines, quinolones and iron"],
        "contra": ["Hypersensitivity"],
        "cautions": ["Not for initial treatment of severe symptomatic liver disease alone"],
        "boxed": [],
        "admin": ["Zinc sulfate, the form in India, is dosed by elemental zinc", "A small protein snack can ease nausea"],
        "monitor": ["24-hour urinary copper (below about 75 µg/day on stable treatment)", "Non-caeruloplasmin copper, liver function, blood count"],
        "refs": ["r4_galzin", "p4_aasld_wilson", "p4_easl_wilson"],
        "check": ["Copper deficiency myelopathy from over-treatment is reported in case series"],
    },
}
