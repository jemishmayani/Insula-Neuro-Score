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
        "summary": "Temozolomide is an oral alkylating drug that crosses the blood-brain barrier. It is the standard drug for glioblastoma, given with radiotherapy and then as maintenance (the Stupp protocol).",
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
        "paeds_note": "It is not licensed for children in the US. Paediatric neuro-oncology protocols set the dose.",
        "renal": [
            "No dose change is needed for creatinine clearance above 36 mL/min. It has not been studied in severe impairment or dialysis.",
        ],
        "hepatic": [
            "No change is needed in mild to moderate impairment. Use it with caution in severe impairment.",
        ],
        "pregnancy": [
            "It can harm the fetus, so avoid it. Women and men need effective contraception during treatment and for months afterwards.",
        ],
        "lactation": [
            "Stop breastfeeding during treatment and for at least a week after the last dose.",
        ],
        "moa": "It breaks down without enzymes into MTIC, which methylates guanine in DNA. Unrepaired O6-methylguanine triggers cell death, so tumours that cannot repair it (MGMT promoter methylated) respond better.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Tiredness, headache and hair loss may occur.",
                "Lymphocytes may fall.",
            ],
            "serious": [
                "Platelets and neutrophils can fall.",
                "Pneumocystis pneumonia can occur.",
                "The liver can be injured.",
                "Myelodysplasia and secondary leukaemia can occur.",
            ],
        },
        "interactions": [
            "Valproate slightly reduces its clearance.",
            "Other drugs that suppress the marrow add to toxicity.",
            "Avoid live vaccines.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to temozolomide or dacarbazine.",
        ],
        "cautions": [
            "Marrow toxicity is more frequent in older patients and women.",
            "Long steroid courses raise the risk of infection.",
        ],
        "boxed": [],
        "admin": [
            "Take it on an empty stomach at the same time each day, often at bedtime.",
            "Give an antiemetic before each dose.",
            "Swallow capsules whole, and do not open or chew them.",
        ],
        "monitor": [
            "Check the blood count every week during the concurrent phase and before each cycle.",
            "Check liver tests before and during treatment.",
        ],
        "refs": ["r4_temodar", "p4_stupp2005", "p4_perry2017", "d11_lactmed"],
    },
    "bevacizumab": {
        "summary": "Bevacizumab is an anti-VEGF monoclonal antibody given IV. In neurological practice it treats recurrent glioblastoma and, off-label, symptomatic radiation necrosis.",
        "adult": [
            {"for": "Recurrent glioblastoma", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg every 2 weeks", "First infusion over 90 minutes, then 60 and 30 minutes if tolerated"]},
            ]},
            {"for": "Symptomatic radiation necrosis (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["7.5 mg/kg every 3 weeks for 4 doses (Levin 2011 trial regimen)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not licensed for children. Safety not established.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It can harm the fetus, so avoid it. Use contraception during treatment and for 6 months after.",
        ],
        "lactation": [
            "Advise against breastfeeding during treatment and for 6 months after the last dose.",
        ],
        "moa": "It binds VEGF-A so that it cannot activate its receptors. Fewer new vessels grow and they leak less, which reduces contrast enhancement and oedema around tumours and necrosis.",
        "adverse": {
            "common": [
                "Blood pressure often rises.",
                "Protein may appear in the urine.",
                "Tiredness, headache and nosebleeds may occur.",
            ],
            "serious": [
                "The gastrointestinal tract can perforate.",
                "Wounds can heal poorly.",
                "Haemorrhage can occur, including intracranial.",
                "Arterial thromboembolism can occur.",
                "Posterior reversible encephalopathy syndrome can occur.",
            ],
        },
        "interactions": [
            "Anticoagulants and antiplatelets add to bleeding.",
            "Neutropenia is more frequent with chemotherapy combinations.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to bevacizumab.",
        ],
        "cautions": [
            "Take care after recent surgery or with unhealed wounds.",
            "Take care in uncontrolled hypertension.",
            "Take care after recent arterial thrombosis or bleeding.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it in 0.9% sodium chloride, and do not mix it with glucose solutions.",
            "Stop it 28 days before elective surgery, and wait 28 days after surgery.",
        ],
        "monitor": [
            "Check blood pressure before each infusion.",
            "Check urine protein.",
            "Look for neurological signs of bleeding or PRES.",
        ],
        "refs": ["r4_avastin", "r4_levin2011"],
    },
    "methotrexate": {
        "summary": "Methotrexate is an antifolate. High IV doses treat primary CNS lymphoma, and intrathecal doses treat leptomeningeal disease. Once a week it is an immunosuppressant. Giving it daily by mistake has been fatal.",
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
        "renal": [
            "The kidneys clear it, so reduce or avoid it in impairment. High-dose treatment needs normal kidney function.",
            "If levels are toxic and the kidneys fail, give glucarpidase.",
        ],
        "hepatic": [
            "For uses other than cancer avoid it in significant liver disease.",
        ],
        "pregnancy": [
            "For uses other than cancer it is contraindicated, because it causes fetal death and malformations. Women and men need effective contraception.",
        ],
        "lactation": ["It is contraindicated during breastfeeding"],
        "moa": "It inhibits dihydrofolate reductase, so cells cannot make thymidine and purines and stop dividing. Leucovorin (folinic acid) bypasses the block and rescues normal cells after high doses.",
        "adverse": {
            "common": [
                "Nausea and mouth ulcers are common.",
                "Transaminases may rise.",
                "Tiredness may occur.",
            ],
            "serious": [
                "The marrow can be suppressed.",
                "High doses can cause acute kidney injury.",
                "Pneumonitis can occur.",
                "Hepatic fibrosis can occur.",
                "Leukoencephalopathy and acute neurotoxicity can occur. Intrathecal use can cause arachnoiditis.",
                "Severe skin reactions can occur.",
            ],
        },
        "interactions": [
            "NSAIDs, proton pump inhibitors, penicillins and probenecid slow its clearance.",
            "Co-trimoxazole and trimethoprim add to marrow suppression.",
            "Alcohol and other drugs that harm the liver add to liver injury.",
        ],
        "contra": [
            "For uses other than cancer do not give it in pregnancy or breastfeeding.",
            "For uses other than cancer do not give it in alcoholism, chronic liver disease, immunodeficiency or blood dyscrasias.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Pleural effusion or ascites delays its clearance.",
            "With high doses dehydration and acidic urine raise toxicity.",
        ],
        "boxed": [
            "Serious and sometimes fatal toxicity can affect the marrow, liver, lungs, kidneys, skin and gut.",
            "It is toxic to the embryo and fetus.",
            "For intrathecal and high-dose use give only preservative-free products.",
        ],
        "admin": [
            "On weekly prescriptions write the day of the week.",
            "Give high doses through a protocol with urine pH checks and timed levels.",
        ],
        "monitor": [
            "Check the blood count, creatinine and liver tests.",
            "After high doses check levels at 24, 48 and 72 hours.",
        ],
        "refs": ["r4_mtx", "p4_eano_pcnsl", "ismp_high", "d11_lactmed"],
    },
    "aminolevulinic-acid": {
        "summary": "Aminolevulinic acid (5-ALA) is a drink taken before surgery for suspected high-grade glioma. Tumour cells turn it into a pigment that glows under blue light, which helps the surgeon remove more tumour.",
        "adult": [
            {"for": "Fluorescence-guided resection of suspected high-grade glioma", "routes": [
                {"route": "Oral solution", "lines": ["20 mg/kg dissolved in 50 mL of water", "Take 3 hours (range 2 to 4 hours) before induction of anaesthesia"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It has not been studied in children. It is not licensed below 18 years.",
        "renal": ["It has not been studied, so use it with caution"],
        "hepatic": [
            "It has not been studied. Liver enzymes often rise for a short time, so use it with caution in liver disease.",
        ],
        "pregnancy": [
            "There are no adequate human data. Use it only if it is clearly needed.",
        ],
        "lactation": [
            "Stop breastfeeding for 24 hours after the dose.",
        ],
        "moa": "Cells take it up and convert it to protoporphyrin IX, which builds up in malignant glioma cells. Under blue-violet light the pigment glows red and shows tumour against normal brain.",
        "adverse": {
            "common": [
                "Nausea and vomiting may occur.",
                "Liver enzymes may rise.",
                "The skin becomes sensitive to light.",
            ],
            "serious": [
                "Strong light can cause burns.",
                "Blood pressure can fall.",
                "New neurological deficit can follow resection near eloquent areas.",
            ],
        },
        "interactions": [
            "Avoid tetracyclines, sulfonamides, fluoroquinolones, St John's wort and other drugs that sensitise to light for 24 hours.",
            "Avoid drugs that harm the liver for 24 hours.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to aminolevulinic acid or porphyrins.",
            "Do not give it in acute or chronic porphyria.",
        ],
        "cautions": [
            "Take care in heart disease or hypotension.",
        ],
        "boxed": [],
        "admin": [
            "Prepare the solution just before use.",
            "Avoid strong light, including direct sunlight and bright room light, for 24 hours.",
        ],
        "monitor": [
            "Check blood pressure in theatre.",
            "Check liver tests after surgery.",
            "Check that the skin is protected from light for the first 24 hours.",
        ],
        "refs": ["r4_gleolan", "p4_stummer2006", "d11_lactmed"],
    },
    "indocyanine-green": {
        "summary": "Indocyanine green is a dye given IV that fluoresces in near-infrared light. In neurosurgery it shows flow in vessels during aneurysm and AVM surgery (ICG videoangiography).",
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
        "renal": [
            "No dose change is needed, because it is excreted in bile.",
        ],
        "hepatic": [
            "Liver disease slows its clearance, so images may persist longer.",
        ],
        "pregnancy": [
            "There are no adequate data. Use it only if needed.",
        ],
        "lactation": [
            "A meaningful amount is unlikely to reach the infant, and short use is generally acceptable.",
        ],
        "moa": "It binds plasma proteins and stays in the vessels. Under near-infrared light it glows, and a camera in the microscope records it. This shows whether vessels and branches fill and whether the aneurysm sac is excluded.",
        "adverse": {
            "common": [
                "The pulse oximetry reading may fall for a short time.",
            ],
            "serious": [
                "Anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "Wait at least a week before radioactive iodine uptake studies.",
            "Some heparin products with sodium bisulfite change its absorption peak.",
        ],
        "contra": [
            "Do not give it in allergy to indocyanine green or iodide.",
        ],
        "cautions": [
            "Take care after a reaction to iodinated contrast.",
        ],
        "boxed": [],
        "admin": [
            "Dissolve it in the supplied sterile water just before use.",
            "Warn the anaesthetist before injecting it.",
        ],
        "monitor": [
            "Check blood pressure and oxygen saturation after the injection.",
        ],
        "refs": ["r4_icg", "r4_raabe2003"],
        "check": ["The neurosurgical dose range comes from published series (Raabe 2003 and later), not the label"],
    },
    "adenosine": {
        "summary": "Adenosine is an ultra-short-acting antiarrhythmic given as a rapid IV bolus. It converts supraventricular tachycardia. In larger doses it gives seconds of asystole, which softens an aneurysm during clipping.",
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
        "pregnancy": [
            "The body makes it naturally. It is used for SVT in pregnancy when needed.",
        ],
        "lactation": [
            "Its half-life is very short, so no special precautions are needed.",
        ],
        "moa": "It activates A1 receptors in the AV node, which briefly blocks conduction, and A2A receptors on vessels, which dilates them. Blood clears it within seconds.",
        "adverse": {
            "common": [
                "Flushing, chest tightness and breathlessness are common.",
                "Headache and light-headedness may occur.",
                "Patients may briefly feel that they are about to die, so warn them.",
            ],
            "serious": [
                "Asystole or heart block can be prolonged.",
                "Bronchospasm can occur.",
                "Atrial fibrillation or a ventricular arrhythmia can occur.",
            ],
        },
        "interactions": [
            "Dipyridamole greatly strengthens its effect.",
            "Theophylline and caffeine block its effect.",
            "Carbamazepine adds to heart block.",
        ],
        "contra": [
            "Do not give it in second- or third-degree AV block or sick sinus syndrome without a pacemaker.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in asthma or COPD with bronchospasm.",
            "Heart transplant recipients are very sensitive to it.",
        ],
        "boxed": [],
        "admin": [
            "Give it as fast as possible into a large vein, then flush with 20 mL of saline.",
            "Record a rhythm strip during the dose.",
        ],
        "monitor": [
            "Monitor the ECG continuously.",
            "Check blood pressure.",
            "Have a defibrillator and pacing ready.",
        ],
        "refs": ["r4_adenosine", "p4_guinn2011"],
    },
    "papaverine": {
        "summary": "Papaverine relaxes smooth muscle directly. Neurosurgeons apply it to cerebral arteries in spasm during surgery. Intra-arterial use for vasospasm after SAH has largely given way to calcium channel blockers.",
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
        "hepatic": [
            "It can cause hypersensitivity in the liver, so use it with caution.",
        ],
        "pregnancy": [
            "Its safety has not been established.",
        ],
        "lactation": ["There are no data, so avoid it unless it is needed"],
        "moa": "It inhibits phosphodiesterase in smooth muscle, which raises cyclic AMP and GMP, so arteries dilate directly. The effect lasts only hours.",
        "adverse": {
            "common": [
                "Flushing, sweating and nausea may occur.",
                "Blood pressure may fall.",
            ],
            "serious": [
                "A rapid IV injection can cause arrhythmia.",
                "Hypersensitivity in the liver can cause jaundice.",
                "Intra-arterial use can raise ICP and cause seizures, mydriasis, visual loss and brainstem depression.",
            ],
        },
        "interactions": [
            "It may reduce the effect of levodopa.",
            "Antihypertensives add to hypotension.",
        ],
        "contra": [
            "Do not give it IV in complete AV block.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in glaucoma.",
            "Take care after a recent myocardial infarction and in conduction disease.",
        ],
        "boxed": [],
        "admin": [
            "Do not mix it with lactated Ringer's, because it precipitates.",
            "Inject it IV slowly.",
        ],
        "monitor": [
            "Monitor blood pressure and ECG.",
            "Monitor ICP and neurological state during intra-arterial use.",
        ],
        "refs": ["r4_papaverine", "aha_sah"],
        "check": ["Intra-arterial and topical regimens are practice from case series, not the label"],
    },
    "tirofiban": {
        "summary": "Tirofiban is a short-acting IV blocker of platelet glycoprotein IIb/IIIa. It is licensed for acute coronary syndrome, and used off-label as rescue for thrombus during neurointervention.",
        "adult": [
            {"for": "Non-ST-elevation acute coronary syndrome (label)", "routes": [
                {"route": "IV", "lines": ["25 mcg/kg over 5 minutes or less", "Then 0.15 mcg/kg/min for up to 18 hours"]},
            ]},
            {"for": "Rescue during neurointervention (off-label)", "routes": [
                {"route": "Intra-arterial or IV", "lines": ["Bolus and infusion doses vary between centres; follow the local protocol"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established in children.",
        "renal": [
            "Creatinine clearance 60 mL/min or less: keep the bolus, halve the infusion to 0.075 mcg/kg/min",
            "Haemodialysis removes it.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Human data are limited, so use it only if needed.",
        ],
        "lactation": [
            "There are no data. Avoid breastfeeding during the infusion.",
        ],
        "moa": "It blocks the platelet glycoprotein IIb/IIIa receptor, so fibrinogen cannot link platelets and aggregation stops whatever the trigger. The block reverses within hours of stopping.",
        "adverse": {
            "common": [
                "Access sites may bleed slightly.",
                "Bradycardia and dizziness may occur.",
            ],
            "serious": [
                "Major and intracranial bleeding can occur.",
                "Platelets can fall suddenly and severely.",
            ],
        },
        "interactions": [
            "Heparin, antiplatelets, thrombolytics and anticoagulants add to bleeding.",
        ],
        "contra": [
            "Do not give it during active bleeding or in a patient with a bleeding tendency.",
            "Do not give it within a month of major surgery or severe trauma.",
            "Do not give it if a glycoprotein IIb/IIIa blocker has caused thrombocytopenia before.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care after a recent stroke or intracranial haemorrhage.",
            "Take care in severe uncontrolled hypertension.",
        ],
        "boxed": [],
        "admin": [
            "Use the premixed bag, and calculate the dose by weight.",
            "Give the bolus from the infusion bag or vial, not by mixing.",
        ],
        "monitor": [
            "Check the platelet count within 6 hours and every day.",
            "Check haemoglobin.",
            "With heparin check the ACT or aPTT.",
        ],
        "refs": ["r4_aggrastat", "ismp_high"],
        "check": ["Neurointerventional use rests on case series and Asian trials. Doses vary"],
    },
    "sufentanil": {
        "summary": "Sufentanil is a potent short-acting opioid used IV in balanced and total IV anaesthesia, including neuroanaesthesia, and by the epidural route in labour.",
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
        "hepatic": [
            "Clearance falls in severe impairment, so titrate carefully.",
        ],
        "pregnancy": [
            "It can depress the newborn's breathing after use in labour, so have naloxone ready.",
        ],
        "lactation": [
            "Small amounts pass into milk. A single dose around surgery is acceptable.",
        ],
        "moa": "It is a strong mu-opioid agonist, about 5 to 10 times as potent as fentanyl. It is very fat-soluble, so it acts within minutes. After infusions of a few hours it wears off faster than fentanyl.",
        "adverse": {
            "common": [
                "Respiratory depression is common.",
                "Nausea and vomiting may occur.",
                "Bradycardia and hypotension may occur.",
                "The skin may itch.",
            ],
            "serious": [
                "Apnoea can occur.",
                "The chest wall can become rigid with large, rapid doses.",
                "Serotonin syndrome can occur with serotonergic drugs.",
            ],
        },
        "interactions": [
            "CYP3A4 inhibitors raise its level.",
            "Benzodiazepines and other depressants can cause profound respiratory depression with it.",
            "Take care with MAO inhibitors and serotonergic drugs.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not use it without airway support and monitoring.",
        ],
        "cautions": [
            "When ICP is raised and the patient breathes unaided, a rising CO2 raises it further.",
            "Take care in older and obese patients.",
        ],
        "boxed": [
            "It can cause life-threatening respiratory depression. CYP3A4 inhibitors and benzodiazepines add to the danger. It can also lead to addiction and misuse.",
        ],
        "admin": [
            "It is dosed in micrograms, so label the syringes clearly.",
            "Give bolus doses slowly to reduce rigidity.",
        ],
        "monitor": [
            "Monitor respiratory rate, SpO2 and end-tidal CO2.",
            "Check heart rate and blood pressure.",
        ],
        "refs": ["r4_sufenta", "ismp_high", "d11_lactmed"],
        "check": ["Infusion rates are common practice, not from the label"],
    },
    "eculizumab": {
        "summary": "Eculizumab is a complement C5 inhibitor given by IV infusion. It treats refractory AChR-antibody-positive generalised myasthenia gravis and AQP4-positive NMOSD. It carries a serious risk of meningococcal infection.",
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
        "pregnancy": [
            "Human IgG crosses the placenta, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "Very little is likely to reach the infant, and it is usually acceptable.",
        ],
        "moa": "It binds complement protein C5 and stops it splitting into C5a and C5b. The membrane attack complex then cannot form and damage the neuromuscular junction or astrocytes.",
        "adverse": {
            "common": [
                "Headache is common.",
                "Upper respiratory and urinary infections may occur.",
                "Nausea and diarrhoea may occur.",
            ],
            "serious": [
                "Meningococcal sepsis and meningitis can occur.",
                "Disseminated gonococcal infection can occur.",
                "Infusion reactions can occur.",
            ],
        },
        "interactions": [
            "Plasma exchange and IVIg lower its level.",
        ],
        "contra": [
            "Do not give it in unresolved meningococcal infection.",
            "Do not give it to a patient who is not vaccinated against meningococcus, unless delay is riskier.",
        ],
        "cautions": [
            "Take care in any active systemic infection.",
        ],
        "boxed": [
            "Life-threatening and fatal meningococcal infections have occurred. Vaccinate at least 2 weeks before the first dose, and watch for early signs.",
        ],
        "admin": [
            "Dilute it to 5 mg/mL and infuse it over 35 minutes in adults.",
            "Observe the patient for an hour after the infusion.",
        ],
        "monitor": [
            "Treat fever, headache, neck stiffness or a rash as meningococcal infection.",
            "Watch myasthenia symptoms if doses are delayed or stopped.",
        ],
        "refs": ["r4_soliris", "mg_consensus", "d11_lactmed"],
    },
    "tacrolimus": {
        "summary": "Tacrolimus is a calcineurin inhibitor that prevents transplant rejection. It also spares steroids in myasthenia gravis, which is off-label outside Japan. It is a classic cause of PRES and tremor.",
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
        "renal": [
            "Clearance does not change, but it harms the kidney. Reduce or stop it if creatinine rises.",
        ],
        "hepatic": [
            "Severe impairment raises levels. Give lower doses and check troughs more closely.",
        ],
        "pregnancy": [
            "It is used in transplant pregnancies when needed. Preterm birth and high potassium in the newborn can occur.",
        ],
        "lactation": [
            "Small amounts pass into milk. Many transplant units allow breastfeeding and monitor the infant.",
        ],
        "moa": "It binds FKBP-12 inside T cells, and together they block calcineurin. The transcription factor NFAT is then not activated and interleukin-2 is not made, which stops T-cell activation.",
        "adverse": {
            "common": [
                "Tremor and headache are common.",
                "Blood pressure may rise.",
                "Blood glucose may rise.",
                "Diarrhoea may occur.",
                "Potassium may rise and magnesium may fall.",
            ],
            "serious": [
                "The kidney can be injured.",
                "Posterior reversible encephalopathy syndrome and seizures can occur.",
                "Serious infections and lymphoma can occur.",
                "The QT interval can lengthen.",
            ],
        },
        "interactions": [
            "Azoles, macrolides, diltiazem and grapefruit raise its level.",
            "Rifampicin, carbamazepine, phenytoin and phenobarbital lower its level.",
            "Take care with other nephrotoxic drugs, which add to kidney injury, and with potassium-sparing diuretics, which raise potassium.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to tacrolimus. Do not give the IV product to a patient sensitive to castor oil derivatives.",
        ],
        "cautions": [
            "Take care in long QT.",
            "Take care in diabetes.",
            "Take care in existing kidney disease.",
        ],
        "boxed": [
            "It can cause malignancies and serious infections. Prescribe it only with experience in immunosuppression.",
        ],
        "admin": [
            "Take it at the same times each day, always with or always without food.",
            "Do not change brand or formulation without monitoring.",
        ],
        "monitor": [
            "Check trough levels.",
            "Check creatinine, potassium, magnesium and glucose.",
            "Check blood pressure.",
        ],
        "refs": ["r4_prograf", "mg_consensus", "d11_lactmed"],
        "check": ["The myasthenia gravis dose is from Japanese practice and published series, not a US label"],
    },
    "amifampridine": {
        "summary": "Amifampridine is a potassium channel blocker that increases acetylcholine release. It treats the symptoms of Lambert-Eaton myasthenic syndrome.",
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
        "renal": [
            "Start at the lowest dose and titrate slowly.",
        ],
        "hepatic": [
            "Start at the lowest dose and titrate slowly.",
        ],
        "pregnancy": ["Data are limited, so use it only if it is clearly needed"],
        "lactation": ["There are no data, so weigh the benefit against the risk"],
        "moa": "It blocks presynaptic voltage-gated potassium channels, which prolongs the action potential at the nerve terminal. More calcium then enters through the remaining channels, and more acetylcholine is released.",
        "adverse": {
            "common": [
                "The lips, mouth and limbs may tingle.",
                "Upper respiratory infection may occur.",
                "Abdominal pain, nausea and diarrhoea may occur.",
                "Headache may occur.",
            ],
            "serious": [
                "Seizures can occur.",
                "Severe hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "Drugs that lower the seizure threshold add to the risk of seizures.",
            "Cholinergic and anticholinergic drugs interact with it.",
            "Drugs that prolong the QT interval add to the risk.",
        ],
        "contra": [
            "Do not give it to a patient who has had seizures.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Slow NAT2 acetylators have higher levels.",
            "Take care in long QT.",
        ],
        "boxed": [],
        "admin": [
            "Take it with or without food, with the doses spread through the day.",
        ],
        "monitor": [
            "Check muscle strength and side effects.",
            "Check the ECG at baseline and periodically.",
        ],
        "refs": ["r4_firdapse"],
        "check": ["Search for small cell lung cancer in LEMS is general teaching"],
    },
    "deflazacort": {
        "summary": "Deflazacort is an oral glucocorticoid licensed in the US for Duchenne muscular dystrophy from age 2. It slows the loss of muscle strength.",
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
        "hepatic": [
            "No change is needed in mild to moderate impairment. Severe impairment has not been studied.",
        ],
        "pregnancy": [
            "Corticosteroids may affect the fetus, so use it only if needed.",
        ],
        "lactation": [
            "Corticosteroids pass into milk, so use the lowest dose.",
        ],
        "moa": "It is a prodrug. The active glucocorticoid binds its receptor and dampens inflammation and fibre damage in dystrophic muscle. About 6 mg is equivalent to 5 mg of prednisolone.",
        "adverse": {
            "common": [
                "Weight increases and the face becomes Cushingoid.",
                "The child may be irritable or behave differently.",
                "Hair growth and redness of the skin may increase.",
                "Patients pass urine often.",
            ],
            "serious": [
                "The adrenal glands can be suppressed.",
                "Cataract can form.",
                "Osteoporosis and vertebral fractures can occur.",
                "Growth can be suppressed.",
                "Serious skin reactions are rare.",
            ],
        },
        "interactions": [
            "With strong or moderate CYP3A4 inhibitors give one third of the dose.",
            "Avoid strong or moderate enzyme inducers.",
            "Avoid live vaccines during treatment.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in infection.",
            "Take care in diabetes.",
            "Take care in a child with behaviour problems.",
        ],
        "boxed": [],
        "admin": [
            "Give it once daily with or without food. Tablets can be crushed into applesauce.",
        ],
        "monitor": [
            "Follow height, weight and blood pressure.",
            "Check glucose.",
            "Have the eyes checked for cataract.",
            "Check bone health.",
        ],
        "refs": ["r4_emflaza", "r4_birnkrant2018"],
    },
    "corticotropin": {
        "summary": "Corticotropin (ACTH) is given by injection. Its main use in neurology is infantile spasms. Outside the US the form used is tetracosactide depot.",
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
        "renal": [
            "There is no specific guidance. Watch for fluid and sodium retention.",
        ],
        "hepatic": ["There is no specific guidance"],
        "pregnancy": [
            "It can harm the fetus in animal studies, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Weigh the benefit against the risk.",
        ],
        "moa": "It stimulates the adrenal cortex to make cortisol, corticosterone and androgens. It may also act directly on melanocortin receptors in the brain, which may explain its effect on spasms.",
        "adverse": {
            "common": [
                "The child may be irritable and sleep badly.",
                "Blood pressure may rise.",
                "Weight increases and the face becomes Cushingoid.",
                "Glucose may rise.",
            ],
            "serious": [
                "Serious infection can occur.",
                "Potassium can fall.",
                "The heart muscle can thicken in infants.",
                "The adrenal glands can be suppressed.",
                "Gastrointestinal bleeding can occur.",
            ],
        },
        "interactions": [
            "Avoid live vaccines during treatment.",
            "It raises glucose, so antidiabetic drugs may need adjusting.",
            "Diuretics add to hypokalaemia.",
        ],
        "contra": [
            "Never give it IV.",
            "Do not give it in scleroderma, osteoporosis, systemic fungal infection or ocular herpes simplex.",
            "Do not give it after recent surgery, or in peptic ulcer, heart failure or uncontrolled hypertension.",
            "Do not give it in primary adrenal insufficiency or overactivity.",
            "Do not give it to an infant with suspected congenital infection.",
            "Do not give Acthar in sensitivity to porcine protein.",
        ],
        "cautions": [
            "Take care in diabetes.",
            "Take care in psychiatric illness.",
            "Take care in hypothyroidism.",
        ],
        "boxed": [],
        "admin": [
            "Warm the gel to room temperature before injecting it.",
            "Never give it intravenously.",
        ],
        "monitor": [
            "Check blood pressure, glucose and electrolytes.",
            "Follow weight.",
            "Look for signs of infection.",
            "In infantile spasms follow the EEG response.",
        ],
        "refs": ["r4_acthar", "p4_iciss"],
    },
    "apomorphine": {
        "summary": "Apomorphine is an injected dopamine agonist that rescues 'off' periods in advanced Parkinson's disease within minutes. It is also given as a continuous subcutaneous infusion.",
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
        "renal": [
            "In mild to moderate impairment start with a 1 mg test dose (US label).",
        ],
        "hepatic": [
            "In mild to moderate impairment exposure is higher, so use it with caution.",
        ],
        "pregnancy": [
            "Data are limited, so avoid it unless it is needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. It may suppress prolactin and the milk supply.",
        ],
        "moa": "It stimulates D1 and D2 receptors directly and so bypasses the failing nigrostriatal neurones. Given subcutaneously it acts in about 10 minutes and lasts about an hour.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common.",
                "Yawning and sleepiness may occur.",
                "Dizziness and a fall in blood pressure on standing may occur.",
                "Nodules may form at the injection site.",
                "Dyskinesia may occur.",
            ],
            "serious": [
                "Blood pressure can fall profoundly with 5-HT3 antagonists.",
                "Sudden sleep attacks can occur.",
                "Hallucinations and impulse control disorders can occur.",
                "The QT interval can lengthen.",
                "Haemolytic anaemia can occur with infusion.",
            ],
        },
        "interactions": [
            "Ondansetron and other 5-HT3 antagonists are contraindicated.",
            "Antihypertensives and nitrates add to the fall in blood pressure.",
            "Dopamine antagonists reduce its effect.",
        ],
        "contra": [
            "Do not give it with a 5-HT3 antagonist.",
            "Do not give it to a patient with hypersensitivity to it or to sulfite.",
        ],
        "cautions": [
            "Take care in heart disease and long QT.",
            "Take care in psychosis or dementia.",
        ],
        "boxed": [],
        "admin": [
            "Rotate the injection sites.",
            "Before the first doses start an antiemetic that is not a dopamine antagonist.",
        ],
        "monitor": [
            "Check blood pressure lying and standing.",
            "Check the ECG.",
            "On a long-term infusion check the blood count and Coombs test.",
        ],
        "refs": ["r4_apokyn", "nm_nice_ng71"],
        "check": ["Infusion starting rates are UK practice, not from the US label"],
    },
    "primidone": {
        "summary": "Primidone is an older barbiturate antiseizure drug that is partly metabolised to phenobarbital. It is now used mainly at low doses for essential tremor.",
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
        "renal": [
            "Phenobarbital accumulates, so reduce the dose or lengthen the interval in impairment.",
        ],
        "hepatic": [
            "Use it with caution. It can bring on encephalopathy in severe disease.",
        ],
        "pregnancy": [
            "It raises the risk of malformations, and the newborn can have bleeding and withdrawal. Give folic acid before conception and vitamin K to the newborn.",
        ],
        "lactation": [
            "It passes into milk. Watch the infant for sedation and poor feeding.",
        ],
        "moa": "Primidone and its metabolites phenobarbital and phenylethylmalonamide reduce neuronal excitability. Phenobarbital prolongs GABA-A channel opening. The mechanism in tremor is unclear.",
        "adverse": {
            "common": [
                "Sedation, dizziness and ataxia are common.",
                "Nausea may occur.",
                "The first dose can cause an acute toxic reaction.",
            ],
            "serious": [
                "Megaloblastic anaemia can occur.",
                "Long use can cause osteomalacia.",
                "Suicidal thoughts can occur.",
                "Serious skin reactions can occur.",
                "Stopping it can cause withdrawal seizures.",
            ],
        },
        "interactions": [
            "It induces enzymes, so it lowers the levels of contraceptives, warfarin, DOACs, steroids and other antiseizure drugs.",
            "Valproate and phenytoin raise the phenobarbital level.",
            "Alcohol and other CNS depressants add to the sedation.",
        ],
        "contra": [
            "Do not give it in porphyria.",
            "Do not give it after hypersensitivity to phenobarbital.",
        ],
        "cautions": [
            "Take care in respiratory disease and in depression.",
            "Older patients are prone to falls.",
        ],
        "boxed": [],
        "admin": [
            "Start it at bedtime.",
            "Do not stop it suddenly.",
        ],
        "monitor": [
            "Check primidone and phenobarbital levels when needed.",
            "Check the blood count.",
            "Ask about mood.",
        ],
        "refs": ["r4_mysoline", "r4_zesiewicz2011", "d11_lactmed"],
    },
    "penicillamine": {
        "summary": "Penicillamine is an oral copper chelator for Wilson disease, and also treats cystinuria. It has many immune side effects and can worsen neurological symptoms early in treatment.",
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
        "renal": [
            "Avoid it in significant kidney impairment. Stop it if proteinuria becomes heavy.",
        ],
        "hepatic": [
            "No dose change is needed, and it is used in Wilson liver disease.",
        ],
        "pregnancy": [
            "In Wilson disease continue the lowest effective dose, often reduced by 25 to 50% in the third trimester. Otherwise it is contraindicated.",
        ],
        "lactation": [
            "The manufacturer does not recommend it, and guidelines differ.",
        ],
        "moa": "Its thiol group binds copper and forms a soluble complex that is excreted in urine. It may also induce metallothionein. It also binds cystine and changes immune function.",
        "adverse": {
            "common": [
                "Taste may be lost.",
                "Nausea and poor appetite may occur.",
                "A rash and early hypersensitivity with fever and swollen lymph nodes may occur.",
            ],
            "serious": [
                "Aplastic anaemia, agranulocytosis and thrombocytopenia can occur.",
                "Proteinuria, nephrotic syndrome and Goodpasture syndrome can occur.",
                "It can cause myasthenia and lupus.",
                "Pemphigus and elastosis perforans serpiginosa can occur.",
                "In Wilson disease neurological signs can worsen early.",
            ],
        },
        "interactions": [
            "Separate it from iron, zinc and antacids by 2 hours.",
            "Gold, antimalarials and cytotoxics add to marrow toxicity.",
        ],
        "contra": [
            "Do not give it after aplastic anaemia or agranulocytosis from penicillamine.",
            "Do not give it in pregnancy, except in Wilson disease and cystinuria.",
            "Do not give it in rheumatoid arthritis with kidney impairment.",
        ],
        "cautions": [
            "In penicillin allergy the patient may react to it.",
            "In neurological Wilson disease start low.",
        ],
        "boxed": [
            "Prescribers should know its toxicity well, and patients need close supervision.",
        ],
        "admin": [
            "Take it on an empty stomach, 1 hour before or 2 hours after food.",
        ],
        "monitor": [
            "Check the blood count and urinalysis every 2 weeks for 6 months, and then every month.",
            "Check 24-hour urinary copper.",
            "Check liver tests.",
        ],
        "refs": ["r4_cuprimine", "p4_aasld_wilson", "p4_easl_wilson"],
        "check": ["Paediatric dose and pregnancy dose reduction come from the AASLD and EASL guidance"],
    },
    "trientine": {
        "summary": "Trientine is a copper chelator for Wilson disease. It is better tolerated than penicillamine and is often preferred in neurological disease.",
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
        "pregnancy": [
            "In Wilson disease continue the lowest effective dose, because stopping risks liver failure.",
        ],
        "lactation": ["There are few data, so weigh the benefit against the risk"],
        "moa": "It is a polyamine that binds copper and increases its excretion in urine. It may also reduce copper absorption from the gut.",
        "adverse": {
            "common": [
                "Nausea may occur.",
                "Iron may become deficient.",
            ],
            "serious": [
                "Neurological signs can worsen early.",
                "Colitis can occur.",
                "Reactions like lupus can occur.",
                "Hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "Separate it from iron and mineral supplements by 2 hours.",
            "Take zinc at a different time.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in iron deficiency.",
            "In neurological Wilson disease start low.",
        ],
        "boxed": [],
        "admin": [
            "Take it on an empty stomach.",
            "Swallow the capsules whole.",
            "The hydrochloride and tetrahydrochloride salts have different doses.",
        ],
        "monitor": [
            "Check 24-hour urinary copper and non-caeruloplasmin copper.",
            "Check the blood count and iron studies.",
        ],
        "refs": ["r4_syprine", "p4_aasld_wilson", "p4_easl_wilson"],
    },
    "zinc-acetate": {
        "summary": "Zinc by mouth blocks copper absorption from the gut. It maintains treatment in Wilson disease and is given to relatives who have the disease but no symptoms.",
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
        "pregnancy": [
            "It is considered safe, so continue it in Wilson disease.",
        ],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "It induces metallothionein in the cells that line the gut. This binds copper from food and secretions, and the copper is lost in faeces when the cells are shed.",
        "adverse": {
            "common": [
                "The stomach may be irritated, with nausea.",
            ],
            "serious": [
                "Amylase and lipase can rise, usually without pancreatitis.",
                "Too much treatment can cause copper deficiency, with anaemia and myelopathy.",
            ],
        },
        "interactions": [
            "Separate it from chelators by at least 1 hour.",
            "It reduces the absorption of tetracyclines, quinolones and iron.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Do not use it alone as the first treatment of severe symptomatic liver disease.",
        ],
        "boxed": [],
        "admin": [
            "Zinc sulfate, the form in India, is dosed by elemental zinc.",
            "A small protein snack can ease nausea.",
        ],
        "monitor": [
            "Check 24-hour urinary copper. On stable treatment it is below about 75 µg/day.",
            "Check non-caeruloplasmin copper, liver tests and the blood count.",
        ],
        "refs": ["r4_galzin", "p4_aasld_wilson", "p4_easl_wilson"],
        "check": ["Copper deficiency myelopathy from over-treatment is reported in case series"],
    },
}
