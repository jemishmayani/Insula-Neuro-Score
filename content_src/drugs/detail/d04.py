# -*- coding: utf-8 -*-
"""Batch d04: vasoactive and antihypertensive infusions, antiarrhythmics, reversal agents and blood components.
Every line is written in our own words from the cited labels and guidelines."""

SOURCES = {
    "d04_nymalize": "Nymalize (nimodipine) oral solution prescribing information, Azurity Pharmaceuticals, revised Aug 2024 (DailyMed setid e660fa26-b5c4-4d6d-8887-9e22b6666a10).",
    "d04_nimotop_iv": "Nimotop 0.02% Solution for Infusion (nimodipine) SmPC, Laboratoire XO, electronic Medicines Compendium, revised 2 May 2025.",
    "d04_labetalol_iv": "Labetalol Hydrochloride Injection USP prescribing information, Hikma Pharmaceuticals USA, text revised Jan 2020, label updated Jul 2024 (DailyMed setid 30f9fdef-8781-4327-9a8d-812cb31ff041).",
    "d04_nicardipine_iv": "Nicardipine Hydrochloride Injection prescribing information (vials and premixed bags), Hikma Pharmaceuticals USA, revised Aug 2024 (DailyMed setid 18fb1c2b-0c1e-436c-a5b6-d4840b5da228).",
    "d04_phytonadione": "Phytonadione Injectable Emulsion USP 10 mg/mL prescribing information, Gland Pharma, revised Jun 2024 (DailyMed setid c375bfab-5a4b-40f3-a783-8372158af860).",
    "d04_kcentra": "Kcentra (prothrombin complex concentrate, human) prescribing information, CSL Behring, revised May 2023 (FDALabel setid eee1afb8-324c-42e4-8bf0-f0c9da5e6d42).",
    "d04_praxbind_uk": "Praxbind (idarucizumab) 2.5 g/50 mL solution for injection or infusion SmPC, Boehringer Ingelheim, electronic Medicines Compendium, revised Jan 2025.",
    "d04_andexxa_us": "Andexxa (coagulation factor Xa, recombinant, inactivated-zhzo) prescribing information, AstraZeneca (Alexion), revised May 2025 (DailyMed setid 2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c).",
    "d04_fda_andexxa": "US Food and Drug Administration. Update on safety of Andexxa: FDA safety communication, 18 Dec 2025 (US sales ended 22 Dec 2025).",
    "d04_ondexxya_uk": "Ondexxya (andexanet alfa) 200 mg powder for solution for infusion SmPC, AstraZeneca, electronic Medicines Compendium, revised 19 Feb 2026.",
    "d04_protamine": "Protamine Sulfate Injection USP 10 mg/mL prescribing information, Fresenius Kabi USA, effective Feb 2025 (FDALabel setid e1964129-33f4-4e4e-86e3-8e6a4e65bd83).",
    "d04_ddavp_us": "Desmopressin Acetate Injection 4 micrograms/mL prescribing information, Armas Pharmaceuticals (manufactured by Caplin Steriles), revised Jun 2026 (DailyMed setid 673cd9ab-b714-49ee-9ce7-c99be605c30e).",
    "d04_ddavp_uk": "DDAVP/Desmopressin Injection 4 micrograms/mL SmPC, Ferring Pharmaceuticals, electronic Medicines Compendium, revised 2 Sep 2026.",
    "d04_cyklo_us": "Cyklokapron (tranexamic acid) injection prescribing information, Pfizer, revised Aug 2025.",
    "d04_cyklo_uk": "Cyklokapron 100 mg/mL solution for injection or infusion SmPC, Pfizer, electronic Medicines Compendium, revised Aug 2025.",
    "d04_who_pph": "World Health Organization. WHO recommendation on tranexamic acid for the treatment of postpartum haemorrhage. Geneva: WHO; 2017.",
    "d04_primacor_uk": "Primacor (milrinone) 1 mg/mL solution for injection SmPC, Sanofi, electronic Medicines Compendium, revised 17 Sep 2019.",
    "d04_aap_htn": "Flynn JT, Kaelber DC, Baker-Smith CM, et al. Clinical practice guideline for screening and management of high blood pressure in children and adolescents. Pediatrics. 2017;140(3):e20171904.",
    "d04_aha_pals": "Part 8: Pediatric Advanced Life Support. 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care, with the 2025 pediatric cardiac arrest algorithm.",
    "d04_acog767": "American College of Obstetricians and Gynecologists. Committee Opinion No. 767: Emergent therapy for acute-onset, severe hypertension during pregnancy and the postpartum period. Obstet Gynecol. 2019;133(2):e174-e180.",
    "d04_cbs_peds": "Lau W. Neonatal and pediatric transfusion. Chapter 13 in: Clinical Guide to Transfusion. Ottawa: Canadian Blood Services; 2017, last updated 2024.",
}

DETAIL = {
    # ------------------------------------------------------------------ milrinone
    "milrinone": {
        "summary": "Milrinone is a phosphodiesterase-3 inhibitor that raises cardiac output and dilates vessels (an inodilator). It is used short term for low output heart failure and after cardiac surgery. It often lowers blood pressure.",
        "adult": [
            {"for": "Acute decompensated heart failure or low cardiac output", "routes": [
                {"route": "IV loading dose", "lines": ["50 micrograms/kg over 10 minutes", "Many omit or halve the load when blood pressure is low"]},
                {"route": "IV infusion", "lines": ["0.375 to 0.75 micrograms/kg/min; standard 0.5 micrograms/kg/min", "Maximum 1.13 mg/kg per day", "Titrate to response; slow or stop if blood pressure falls too far"]},
            ]},
            {"for": "Low output in the neuro ICU (for example stunned myocardium after SAH)", "routes": [
                {"route": "IV infusion", "lines": ["Same doses as above, without a load if blood pressure or CPP is borderline", "Have a vasopressor running or ready to protect perfusion pressure"]},
            ]},
        ],
        "paeds": [
            {"for": "Low cardiac output, including after congenital heart surgery (UK licence)", "routes": [
                {"route": "IV loading dose", "lines": ["50 to 75 micrograms/kg over 30 to 60 minutes"]},
                {"route": "IV infusion", "lines": ["0.25 to 0.75 micrograms/kg/min for up to 35 hours", "Not recommended in children with kidney impairment (no data)", "Preterm infants clear it slowly; use lower doses"]},
            ]},
        ],
        "paeds_note": "It is not licensed for children in the US.",
        "renal": [
            "The loading dose is unchanged. Reduce the infusion by creatinine clearance.",
            "CrCl 50: 0.43; 40: 0.38; 30: 0.33; 20: 0.28; 10: 0.23; 5: 0.20 micrograms/kg/min",
            "Its effects last many hours after stopping in kidney failure.",
        ],
        "hepatic": [
            "The labels give no adjustment. The kidney clears most of it unchanged.",
        ],
        "pregnancy": [
            "Animal data show no malformations, and human data are lacking.",
            "Use it only if the benefit clearly outweighs the risk.",
        ],
        "lactation": [
            "It is not known whether it enters breast milk. Weigh the need for treatment against breastfeeding.",
        ],
        "moa": "It blocks phosphodiesterase type III in heart and vascular muscle, so cAMP rises. The heart contracts and relaxes better, and vessels dilate. It works without beta receptors.",
        "adverse": {
            "common": [
                "Hypotension is common, and ventricular ectopy with non-sustained VT occurs in about 12% overall.",
                "Supraventricular arrhythmias may occur.",
                "Headache may occur.",
                "Potassium may fall.",
            ],
            "serious": [
                "Sustained VT and VF can occur, and torsades de pointes is rare.",
                "Profound hypotension can lower cerebral perfusion pressure.",
                "Platelets can fall, more often in children and with longer infusions.",
                "Bronchospasm and anaphylaxis are rare.",
            ],
        },
        "interactions": [
            "Furosemide precipitates when it is injected into a milrinone line.",
            "Other vasodilators and sedatives add to hypotension.",
            "Catecholamines add to its effect on the heart and to the risk of arrhythmia.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to milrinone.",
            "The UK label excludes severe hypovolaemia.",
            "Do not use it in place of surgery for severe obstructive aortic or pulmonary valve disease.",
        ],
        "cautions": [
            "In atrial flutter or fibrillation the ventricular rate may rise.",
            "When ICP is raised, a fall in blood pressure can drop CPP.",
            "Long-term oral use increased deaths in heart failure, so keep infusions short.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it in 0.45% or 0.9% saline or 5% glucose, commonly to 200 micrograms/mL.",
            "Give the infusion by pump, and correct potassium first.",
            "Do not give furosemide through the same line.",
        ],
        "monitor": [
            "Monitor the ECG continuously.",
            "Monitor blood pressure, ideally with an arterial line.",
            "Check potassium, magnesium and kidney function.",
            "Check platelets during longer infusions.",
        ],
        "refs": ["va_milrinone", "d04_primacor_uk", "ismp_high"],
        "check": ["Use for cerebral vasospasm after SAH is off-label and has no agreed dose", "Omitting the load in low blood pressure is common practice, not a label instruction"],
    },

    # ------------------------------------------------------------------ ephedrine
    "ephedrine": {
        "summary": "Ephedrine is given as IV boluses to treat hypotension during anaesthesia. It stimulates the sympathetic system both directly and indirectly. It raises heart rate as well as blood pressure, so it suits hypotension with a slow pulse.",
        "adult": [
            {"for": "Hypotension during general or neuraxial anaesthesia", "routes": [
                {"route": "IV bolus (5 mg/mL)", "lines": ["5 to 10 mg by slow injection", "Repeat as needed to a total of 50 mg", "Switch to another pressor if the response fades"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established in the US labels. Paediatric dosing is specialist practice.",
        "renal": [
            "There is no set dose change.",
            "Elimination slows in kidney impairment, so watch for a longer effect after the first bolus.",
        ],
        "hepatic": [
            "The label gives no dosing advice.",
        ],
        "pregnancy": [
            "It is widely used for hypotension after spinal anaesthesia at caesarean section.",
            "It crosses the placenta. Acidosis in the newborn has been reported, so check cord gases if large doses were needed.",
        ],
        "lactation": [
            "A single report found it in breast milk. A few anaesthetic doses are unlikely to harm the infant.",
        ],
        "moa": "It stimulates alpha and beta receptors directly and releases noradrenaline from nerve endings. Blood pressure rises through a higher cardiac output and vascular tone. Repeated doses empty the noradrenaline stores, so the effect fades (tachyphylaxis).",
        "adverse": {
            "common": [
                "Tachycardia, palpitations and reactive hypertension are common.",
                "Nausea and vomiting may occur.",
                "Dizziness and restlessness may occur.",
            ],
            "serious": [
                "Ventricular ectopy and arrhythmias can occur.",
                "With ergot oxytocics, severe postpartum hypertension or stroke can occur.",
                "When its effect fades, hypotension can remain untreated.",
            ],
        },
        "interactions": [
            "Oxytocin, ergometrine, MAO inhibitors, clonidine, propofol and atropine strengthen its pressor effect.",
            "Alpha and beta blockers and reserpine weaken its effect.",
            "Digoxin adds to arrhythmias.",
            "Theophylline adds to nausea and nervousness.",
            "Rocuronium acts faster when ephedrine is given at induction.",
        ],
        "contra": [
            "The US labels list no contraindication.",
            "General teaching is to avoid it where tachycardia would be harmful, such as in severe coronary disease.",
        ],
        "cautions": [
            "Two strengths exist, and the 50 mg/mL one must be diluted to 5 mg/mL.",
            "Confusion with epinephrine (adrenaline) has caused errors.",
            "Giving it to prevent hypotension causes more hypertension than treating as needed.",
        ],
        "boxed": [],
        "admin": [
            "Use the 5 mg/mL ready-to-use syringes undiluted.",
            "Dilute 50 mg/mL vials. Adding 1 mL to 9 mL of saline or 5% glucose gives 5 mg/mL.",
            "Give it by slow IV injection.",
        ],
        "monitor": [
            "Check blood pressure and heart rate after every bolus.",
            "Monitor the ECG in patients with heart disease.",
        ],
        "refs": ["va_ephedrine", "ismp_lasa"],
        "check": ["Indian vials are often 30 mg/mL or 50 mg/mL. Confirm strength and dilution locally"],
    },

    # ------------------------------------------------------------------ levosimendan
    "levosimendan": {
        "summary": "Levosimendan makes the heart more sensitive to calcium and dilates vessels. It is given as a 24 hour infusion for acutely decompensated heart failure. Active metabolites keep its effect going for days. It is not licensed in the US.",
        "adult": [
            {"for": "Acutely decompensated severe chronic heart failure", "routes": [
                {"route": "IV loading dose", "lines": ["6 to 12 micrograms/kg over 10 minutes", "Use 6 micrograms/kg if already on IV vasodilators or inotropes", "Many omit the load when systolic pressure is low"]},
                {"route": "IV infusion", "lines": ["0.1 micrograms/kg/min for 24 hours", "Reduce to 0.05 or stop for hypotension or tachycardia", "Increase to 0.2 micrograms/kg/min if tolerated and more effect is needed"]},
            ]},
            {"for": "Neurogenic stunned myocardium after SAH (off-label)", "routes": [
                {"route": "IV infusion", "lines": ["Same infusion, usually without a load", "Keep a vasopressor ready to protect CPP"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended under 18 years because experience is very limited.",
        "renal": [
            "Use caution in mild to moderate impairment, and monitor for at least 5 days.",
            "It is contraindicated when CrCl is below 30 mL/min, because metabolites accumulate.",
        ],
        "hepatic": [
            "Use caution in mild to moderate impairment, and monitor for at least 5 days.",
            "It is contraindicated in severe liver impairment.",
        ],
        "pregnancy": [
            "There are no human data. Animal studies show reproductive toxicity.",
            "Use it only if the benefit outweighs the risk.",
        ],
        "lactation": [
            "It passes into milk in animals. Do not breastfeed during treatment or while metabolites persist.",
        ],
        "moa": "It binds cardiac troponin C and makes it more sensitive to calcium, so contraction improves without more calcium entering the cell. It also opens ATP-sensitive potassium channels in vessels, which dilates them.",
        "adverse": {
            "common": [
                "Hypotension, headache, tachycardia, atrial fibrillation and extrasystoles are common.",
                "Potassium may fall.",
                "Nausea, vomiting and diarrhoea may occur.",
                "Haemoglobin may fall.",
            ],
            "serious": [
                "Ventricular tachycardia is very common, and VF is rare.",
                "Myocardial ischaemia can occur.",
                "Hypotension can last for days and reduce cerebral perfusion.",
            ],
        },
        "interactions": [
            "Isosorbide mononitrate and other vasodilators can cause marked hypotension with it.",
            "Other drugs that prolong the QT interval add to the effect.",
            "Avoid sensitive CYP2C8 substrates (pioglitazone and repaglinide) where possible.",
        ],
        "contra": [
            "Do not give it in severe hypotension and tachycardia.",
            "Do not give it when ventricular filling or outflow is mechanically obstructed.",
            "Do not give it when CrCl is below 30 mL/min, or in severe liver impairment.",
            "Do not give it after torsades de pointes.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Correct hypovolaemia and potassium before starting.",
            "Take care when QTc is long, AF is rapid or ischaemia is ongoing.",
            "Take care in anaemia with ischaemic heart disease.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it only in 5% glucose. Adding 10 mL to 500 mL gives 0.05 mg/mL, and 5 mL in 500 mL gives 0.025 mg/mL.",
            "Infuse it by pump through a peripheral or central line.",
            "Use it within 24 hours of dilution.",
        ],
        "monitor": [
            "Monitor ECG, blood pressure and heart rate for at least 3 days after the infusion.",
            "Check potassium and QTc.",
            "Follow urine output.",
        ],
        "refs": ["r3a_simdax"],
        "check": ["Use in stunned myocardium after SAH rests on case series, not trials", "Confirm local availability. Marketed in India, not in the US"],
    },

    # ------------------------------------------------------------------ nimodipine
    "nimodipine": {
        "summary": "Nimodipine is a calcium-channel blocker given for 21 days after aneurysmal subarachnoid haemorrhage. It reduces infarction from delayed cerebral ischaemia and improves outcome, although it does little to the vasospasm seen on an angiogram. Hypotension is its main problem. Giving half the dose twice as often keeps the daily total and is better than missing doses.",
        "adult": [
            {"for": "Aneurysmal SAH, prevention of delayed cerebral ischaemia", "routes": [
                {"route": "Oral or nasogastric", "lines": ["60 mg every 4 hours for 21 days, started within 96 hours", "Give 1 hour before or 2 hours after feeds", "If blood pressure falls, give 30 mg every 2 hours (same daily dose)"]},
                {"route": "IV infusion (0.02%, central line)", "lines": ["1 mg/h (about 15 micrograms/kg/h) for 2 hours", "Then 2 mg/h if blood pressure is stable", "Start at 0.5 mg/h if under 70 kg or blood pressure is unstable", "Give for 5 to 14 days; oral plus IV course no longer than 21 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy under 18 years are not established.",
        "renal": [
            "No dose change is needed. Under 1% is excreted unchanged.",
            "With the IV form, monitor kidney function if the patient is on nephrotoxic drugs.",
        ],
        "hepatic": [
            "In cirrhosis give 30 mg every 4 hours by mouth.",
            "Monitor blood pressure and pulse closely.",
        ],
        "pregnancy": [
            "Animal studies show fetal harm, and there are no adequate human data.",
            "Use it only when the benefit to the mother justifies it. In SAH it usually does.",
        ],
        "lactation": [
            "It passes into milk at levels near those in the mother's plasma.",
            "UK advice is not to breastfeed during treatment.",
        ],
        "moa": "It blocks L-type calcium channels and acts more on brain arteries, because it is fat-soluble. It improves outcome after SAH without reliably reversing vasospasm on angiography, so it probably works by protecting neurons.",
        "adverse": {
            "common": [
                "Hypotension (about 5%), flushing and headache are the usual effects.",
                "Nausea, diarrhoea and a rise in liver enzymes may occur.",
            ],
            "serious": [
                "Hypotension can itself cause cerebral ischaemia.",
                "Cardiac arrest and death have followed IV injection of capsule contents.",
                "Paralytic ileus is rare.",
                "Low platelets are uncommon and occur with the IV form.",
            ],
        },
        "interactions": [
            "Phenytoin, carbamazepine, phenobarbital and rifampicin lower its level sharply. Choose another antiseizure medicine, such as levetiracetam.",
            "Clarithromycin, ketoconazole and ritonavir can cause severe hypotension. Avoid them.",
            "Diltiazem, verapamil, fluconazole and erythromycin raise its level, so watch blood pressure.",
            "Valproate, cimetidine and grapefruit juice also raise its level.",
            "Other antihypertensive drugs add to the hypotension.",
        ],
        "contra": [
            "The US label for the oral form lists no contraindication.",
            "Avoid it with strong inducers or inhibitors of CYP3A4.",
            "Do not use the IV form within a month of a heart attack or unstable angina.",
            "Never inject the contents of a capsule or tablet into a vein. Deaths have occurred.",
        ],
        "cautions": [
            "Take care when systolic pressure is below 100 mmHg.",
            "Take care with cerebral oedema or a very high intracranial pressure.",
            "The IV form contains about 24% ethanol and reacts with PVC tubing.",
        ],
        "boxed": [],
        "admin": [
            "Measure liquid doses only in oral (enteral) syringes, so that they cannot be connected to an IV line.",
            "Through a feeding tube, give the dose and then flush with 10 to 20 mL of saline.",
            "Give the IV form through a central line by pump, with another infusion at about 40 mL/h, in polyethylene tubing only.",
            "In India the standard tablet is 30 mg, so a 60 mg dose is two tablets.",
        ],
        "monitor": [
            "Measure blood pressure before and after each dose.",
            "Repeat neurological checks for delayed ischaemia.",
            "Check liver enzymes, and platelets with the IV form.",
        ],
        "refs": ["d04_nymalize", "d04_nimotop_iv", "aha_sah", "ismp_lasa"],
        "check": ["The 30 mg every 2 hours schedule is common practice, not a label dose", "Confirm Indian IV and tablet strengths stocked locally"],
    },

    # ------------------------------------------------------------------ labetalol
    "labetalol": {
        "summary": "Labetalol blocks alpha-1 and beta receptors, so it lowers blood pressure without a fast heart rate and without raising intracranial pressure. It is a first-line IV drug for blood pressure in stroke, intracerebral haemorrhage and pre-eclampsia. Asthma, heart block and heart failure are the reasons to choose another drug.",
        "adult": [
            {"for": "Acute stroke and ICH (blood pressure lowering)", "routes": [
                {"route": "IV bolus", "lines": ["10 to 20 mg over 1 to 2 minutes; may repeat once", "Before thrombolysis aim for below 185/110 mmHg; after, keep below 180/105 mmHg", "ICH: aim for systolic 130 to 140 mmHg within 30 to 60 minutes, avoiding below 130, with smooth control"]},
                {"route": "IV infusion", "lines": ["2 to 8 mg/min after a bolus, titrated to target"]},
            ]},
            {"for": "Severe hypertension (label)", "routes": [
                {"route": "Repeated IV injection", "lines": ["20 mg over 2 minutes", "Then 40 or 80 mg every 10 minutes until controlled", "Maximum cumulative dose 300 mg"]},
                {"route": "IV infusion", "lines": ["2 mg/min, adjusted to response", "Usual total 50 to 200 mg; up to 300 mg"]},
                {"route": "Switch to oral", "lines": ["Start when diastolic pressure begins to rise: 200 mg, then 200 to 400 mg 6 to 12 hours later", "Titrate daily up to 2,400 mg per day in 2 or 3 doses"]},
            ]},
            {"for": "Severe hypertension in pregnancy or postpartum", "routes": [
                {"route": "IV bolus", "lines": ["20 mg over 2 minutes; recheck in 10 minutes", "If still 160/110 or higher, give 40 mg, then 80 mg, 10 minutes apart", "Switch agent if not controlled; hold if maternal heart rate below 60"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe hypertension with symptoms (specialist)", "routes": [
                {"route": "IV bolus", "lines": ["0.2 to 1 mg/kg per dose, maximum 40 mg"]},
                {"route": "IV infusion", "lines": ["0.25 to 3 mg/kg/h", "Lower pressure by no more than 25% of the planned fall in the first 8 hours"]},
            ]},
        ],
        "paeds_note": "It is not licensed for children. Doses are from the American Academy of Pediatrics 2017 guideline.",
        "renal": [
            "No dose change is needed. The half-life does not change, and dialysis removes under 1%.",
            "Urea and creatinine can rise for a short time.",
        ],
        "hepatic": [
            "Metabolism is reduced, so use it with caution.",
            "Severe liver cell injury is rare. Stop it if jaundice or raised transaminases appear.",
        ],
        "pregnancy": [
            "It is a first-line drug for severe hypertension in pregnancy.",
            "The newborn may have bradycardia, hypotension, hypoglycaemia and depressed breathing, so observe the baby after birth.",
        ],
        "lactation": [
            "Very small amounts enter milk, so it is compatible with breastfeeding.",
        ],
        "moa": "It blocks alpha-1 receptors, which dilates vessels, and beta-1 and beta-2 receptors, which prevents a reflex tachycardia. IV, the ratio of beta to alpha effect is about 7 to 1. It hardly affects cerebral blood flow and ICP.",
        "adverse": {
            "common": [
                "Blood pressure falls on standing, very often after an IV dose, and causes dizziness.",
                "Nausea and vomiting may occur.",
                "Tingling of the scalp, sweating and flushing are harmless.",
            ],
            "serious": [
                "Bradycardia and heart block can occur.",
                "Bronchospasm can occur in asthma or chronic lung disease.",
                "Heart failure may worsen.",
                "Severe liver injury is rare.",
                "Too great a fall in pressure can cause infarction of the brain or optic nerve.",
            ],
        },
        "interactions": [
            "Verapamil, diltiazem, amiodarone and digoxin add to bradycardia and heart block.",
            "Inhaled anaesthetics add to the hypotension.",
            "It hides the symptoms of hypoglycaemia in patients on insulin or a sulfonylurea.",
            "Beta agonists work less well.",
            "It precipitates with furosemide or bicarbonate in the same line.",
        ],
        "contra": [
            "Do not give it in asthma or bronchospasm.",
            "Do not give it in overt heart failure or cardiogenic shock.",
            "Do not give it in heart block of more than first degree, or in severe bradycardia.",
            "Do not give it in severe, prolonged hypotension.",
        ],
        "cautions": [
            "In phaeochromocytoma, blood pressure may rise instead of falling.",
            "In diabetes it can hide the warning signs of low glucose.",
            "Keep the patient lying flat for 3 hours after an IV dose.",
        ],
        "boxed": [],
        "admin": [
            "Give a bolus undiluted over 2 minutes, and check blood pressure 5 and 10 minutes later.",
            "For an infusion dilute it to 1 mg/mL (200 mg in 200 mL) and use a pump.",
        ],
        "monitor": [
            "Measure blood pressure every 5 to 15 minutes while you adjust the dose.",
            "Watch the heart rate and ECG.",
            "Check liver tests if treatment continues.",
        ],
        "refs": ["d04_labetalol_iv", "aha_ich26", "aha_ais2019", "d04_acog767", "d04_aap_htn", "ismp_high"],
        "check": ["Pregnancy dosing read from a protocol reproducing the ACOG algorithm, not the ACOG text itself"],
    },

    # ------------------------------------------------------------------ nicardipine
    "nicardipine": {
        "summary": "Nicardipine is a calcium-channel blocker given by infusion. It lowers blood pressure smoothly, and the rate can be adjusted every few minutes. This suits intracerebral haemorrhage, thrombolysis and the care of a secured aneurysm. The IV form is not available in many Indian hospitals, where labetalol is the usual alternative.",
        "adult": [
            {"for": "Acute stroke, ICH and SAH blood pressure control", "routes": [
                {"route": "IV infusion", "lines": ["Start 5 mg/h", "Increase by 2.5 mg/h every 5 to 15 minutes, maximum 15 mg/h", "Reduce to 3 mg/h once at target"]},
            ]},
            {"for": "Short-term treatment of hypertension (label)", "routes": [
                {"route": "IV infusion", "lines": ["Start 5 mg/h; raise by 2.5 mg/h every 15 minutes (or every 5 minutes for faster control)", "Maximum 15 mg/h", "For hypotension or tachycardia stop, then restart at 3 to 5 mg/h"]},
                {"route": "Switch to oral", "lines": ["Oral 20, 30 or 40 mg every 8 hours equals about 0.5, 1.2 or 2.2 mg/h", "Give the first capsule 1 hour before stopping the infusion"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe hypertension with symptoms (specialist)", "routes": [
                {"route": "IV infusion", "lines": ["Optional bolus 30 micrograms/kg, maximum 2 mg", "Start 0.5 to 1 micrograms/kg/min; titrate to a maximum of 4 micrograms/kg/min"]},
            ]},
        ],
        "paeds_note": "It is not licensed under 18 years. Doses are from the American Academy of Pediatrics 2017 guideline.",
        "renal": [
            "Exposure rises in moderate impairment, so titrate carefully.",
        ],
        "hepatic": [
            "The liver metabolises most of it, so consider lower doses.",
            "Use caution in portal hypertension.",
        ],
        "pregnancy": [
            "It caused loss of embryos in animals, and human data are limited.",
            "Some units use it for severe pre-eclampsia. Use it only if the benefit outweighs the risk.",
        ],
        "lactation": [
            "Very little passes into milk. The US label advises against breastfeeding during treatment.",
        ],
        "moa": "It blocks L-type calcium channels, more in vascular than in cardiac muscle. Systemic vascular resistance and blood pressure fall, with little loss of contractility.",
        "adverse": {
            "common": [
                "Headache occurs in about 13%.",
                "Hypotension and a fast heart rate are common.",
                "Nausea and vomiting may occur.",
                "Phlebitis is common at peripheral sites.",
            ],
            "serious": [
                "Too great a fall in blood pressure harms the brain in acute stroke or haemorrhage.",
                "Angina or heart failure may worsen.",
                "Heart block and low platelets are rare.",
            ],
        },
        "interactions": [
            "CYP3A4 inhibitors and cimetidine raise its level.",
            "It raises the levels of ciclosporin and tacrolimus, so monitor them.",
            "Other antihypertensive drugs and sedatives add to the hypotension.",
            "It can be combined with a beta blocker, but watch for heart failure.",
        ],
        "contra": [
            "Do not give it in advanced aortic stenosis.",
            "Do not give it to a patient with hypersensitivity.",
        ],
        "cautions": [
            "Heart failure may worsen.",
            "It does not protect a patient whose beta blocker has been stopped suddenly.",
            "A dilute solution brings a large volume of fluid.",
        ],
        "boxed": [],
        "admin": [
            "Dilute a 25 mg vial in 240 mL to 0.1 mg/mL, or use a premixed bag.",
            "Use a central line or a large peripheral vein, and change a peripheral site every 12 hours.",
            "Give it only by infusion pump.",
        ],
        "monitor": [
            "Measure blood pressure every 5 to 15 minutes while you adjust the rate.",
            "Watch the heart rate, infusion site and fluid balance.",
        ],
        "refs": ["d04_nicardipine_iv", "aha_ich26", "aha_ais2019", "d04_aap_htn"],
        "check": ["Availability of IV nicardipine in India is limited. Confirm local stock"],
    },

    # ------------------------------------------------------------------ amiodarone
    "amiodarone": {
        "summary": "Amiodarone is a broad-spectrum antiarrhythmic. It is given IV for VF or pulseless VT that resists shocks, and for unstable ventricular and atrial tachyarrhythmias. Its half-life is very long, so its effects and interactions last for weeks.",
        "adult": [
            {"for": "Cardiac arrest with shock-refractory VF or pulseless VT", "routes": [
                {"route": "IV or IO bolus", "lines": ["300 mg as the first dose", "A second dose of 150 mg may follow if VF or VT persists"]},
            ]},
            {"for": "Recurrent VF or unstable VT (US label)", "routes": [
                {"route": "IV infusion", "lines": ["150 mg over 10 minutes", "Then 1 mg/min for 6 hours, then 0.5 mg/min for 18 hours (about 1,000 mg in 24 hours)", "Breakthrough: extra 150 mg over 10 minutes", "Continue 0.5 mg/min; usually 48 to 96 hours"]},
            ]},
            {"for": "Atrial fibrillation or flutter with fast rate, including after neurosurgery (UK licence)", "routes": [
                {"route": "IV infusion", "lines": ["5 mg/kg over 20 minutes to 2 hours", "Then up to 1,200 mg per 24 hours"]},
                {"route": "Switch to oral", "lines": ["After under 1 week IV: 800 to 1,600 mg per day", "After 1 to 3 weeks IV: 600 to 800 mg per day; after over 3 weeks: 400 mg per day"]},
            ]},
        ],
        "paeds": [
            {"for": "Shock-refractory VF or pulseless VT", "routes": [
                {"route": "IV or IO bolus", "lines": ["5 mg/kg, maximum 300 mg", "May repeat up to 3 doses in total; later doses maximum 150 mg", "Lidocaine 1 mg/kg is the alternative"]},
            ]},
        ],
        "paeds_note": "Outside arrest, IV use in children is not licensed in the US and is specialist only.",
        "renal": [
            "No adjustment is needed. Kidney disease does not change its kinetics.",
            "Dialysis does not remove it.",
        ],
        "hepatic": [
            "There is no set dose change.",
            "Monitor liver enzymes, and stop it if they keep rising.",
        ],
        "pregnancy": [
            "Avoid it unless the arrhythmia is life-threatening.",
            "It can cause hypothyroidism, goitre and bradycardia in the newborn.",
        ],
        "lactation": [
            "It enters milk in significant amounts, so do not breastfeed.",
        ],
        "moa": "It mainly blocks potassium channels, which prolongs repolarisation and refractoriness in all cardiac tissue. It also blocks sodium and calcium channels and beta receptors, which slows AV conduction.",
        "adverse": {
            "common": [
                "Hypotension occurs during the infusion in about 16%, and bradycardia is common.",
                "Liver enzymes may rise.",
                "Nausea may occur.",
                "An infusion into a peripheral vein can cause phlebitis.",
            ],
            "serious": [
                "AV block and asystole can occur.",
                "QT prolongation and torsades de pointes occur in under 2%.",
                "Fast loading at a high concentration can cause acute liver injury.",
                "ARDS and lung toxicity can occur.",
                "The thyroid can become overactive or underactive.",
                "Long-term use can cause optic neuropathy.",
            ],
        },
        "interactions": [
            "The INR rises with warfarin, so cut the warfarin dose by a third to a half.",
            "The digoxin level rises, so halve the digoxin dose.",
            "High doses of simvastatin and atorvastatin can cause myopathy with it.",
            "Sofosbuvir regimens can cause severe bradycardia with it.",
            "Other drugs that prolong the QT interval (haloperidol, ondansetron, macrolides and quetiapine) can cause torsades with it.",
            "Beta blockers, verapamil and diltiazem add to bradycardia and heart block.",
            "Ciclosporin and tacrolimus levels rise.",
        ],
        "contra": [
            "Do not give it in cardiogenic shock.",
            "Do not give it in marked sinus bradycardia, or in second or third degree AV block without a pacemaker.",
            "Do not give it after hypersensitivity to iodine or amiodarone.",
            "The UK label excludes thyroid dysfunction for oral and non-emergency use.",
        ],
        "cautions": [
            "Correct potassium and magnesium first.",
            "During surgery patients on it are more sensitive to inhalational anaesthetics.",
            "The injection contains benzyl alcohol, and leaches DEHP from PVC.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it in 5% glucose only.",
            "Concentrations above 2 mg/mL need a central line.",
            "Use a volumetric pump and an in-line filter.",
            "For infusions over 2 hours use glass or polyolefin containers.",
        ],
        "monitor": [
            "Monitor ECG, blood pressure and QTc continuously during loading.",
            "Check liver function at baseline and during treatment.",
            "Check thyroid function at baseline.",
            "Take a chest X-ray for new breathlessness or cough.",
            "Check the INR in a patient on warfarin.",
        ],
        "refs": ["icu_amio_us", "icu_amio_uk", "va_aha_als2025", "d04_aha_pals", "ismp_high"],
        "check": ["Adult arrest timing (after which shock) differs between AHA and ERC algorithms. Follow the local algorithm"],
    },

    # ------------------------------------------------------------------ esmolol
    "esmolol": {
        "summary": "Esmolol is an ultra-short-acting cardioselective beta blocker given by infusion. It controls heart rate and blood pressure minute by minute and wears off within 10 to 20 minutes, which is useful when a patient wakes from craniotomy.",
        "adult": [
            {"for": "Perioperative tachycardia and hypertension, including emergence after craniotomy", "routes": [
                {"route": "IV, immediate control", "lines": ["1 mg/kg over 30 seconds", "Then 150 micrograms/kg/min if needed; titrate"]},
                {"route": "IV, gradual control", "lines": ["500 micrograms/kg over 1 minute, then 50 micrograms/kg/min for 4 minutes", "Then titrate as below"]},
            ]},
            {"for": "AF or flutter rate control, sinus tachycardia", "routes": [
                {"route": "IV infusion", "lines": ["Optional 500 micrograms/kg over 1 minute", "Start 50 micrograms/kg/min; raise in steps to a maximum of 200 micrograms/kg/min", "Hypertension may need 250 to 300 micrograms/kg/min"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe hypertension with symptoms (specialist)", "routes": [
                {"route": "IV infusion", "lines": ["100 to 500 micrograms/kg/min", "Lower pressure by no more than 25% of the planned fall in the first 8 hours"]},
            ]},
        ],
        "paeds_note": "It is not licensed for children. Doses are from the American Academy of Pediatrics 2017 guideline.",
        "renal": [
            "No adjustment is needed for short infusions.",
            "Its inactive acid metabolite accumulates in end-stage kidney disease, with a half-life of about 48 hours.",
        ],
        "hepatic": [
            "No adjustment is needed, because red cell esterases break it down.",
        ],
        "pregnancy": [
            "Animal data show fetal loss at high doses.",
            "Use near delivery has caused persistent fetal bradycardia.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Its very short half-life limits exposure.",
        ],
        "moa": "It selectively blocks beta-1 receptors, which slows heart rate and AV conduction and lowers blood pressure. Red cell esterases hydrolyse it, so its half-life is about 9 minutes.",
        "adverse": {
            "common": [
                "Hypotension is common, and causes no symptoms in about 25%.",
                "The infusion site may become inflamed.",
                "Nausea, dizziness and sleepiness may occur.",
            ],
            "serious": [
                "Bradycardia, heart block and cardiac arrest can occur.",
                "Acute heart failure can occur.",
                "Bronchospasm can occur.",
                "Leakage outside the vein can cause skin necrosis.",
                "It can mask hypoglycaemia.",
            ],
        },
        "interactions": [
            "Cardiac arrest has been reported with IV verapamil or diltiazem, so do not give them close together.",
            "With digoxin it causes bradycardia, and the digoxin level rises.",
            "It slightly prolongs the block from suxamethonium.",
            "Do not use esmolol to treat a tachycardia caused by vasopressors.",
            "When stopping both it and clonidine, stop the beta blocker first.",
        ],
        "contra": [
            "Do not give it in severe bradycardia, heart block above first degree or sick sinus syndrome.",
            "Do not give it in decompensated heart failure or cardiogenic shock.",
            "Do not give it in pulmonary hypertension.",
            "Do not give it soon after IV verapamil.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In reactive airways use the lowest effective dose.",
            "Do not use it in phaeochromocytoma without alpha blockade.",
            "In hypovolaemia a reflex tachycardia may be protecting the patient.",
        ],
        "boxed": [],
        "admin": [
            "Use premixed bags of 10 mg/mL or 20 mg/mL where possible.",
            "Avoid small veins and butterfly needles.",
            "Do not mix it with bicarbonate or furosemide.",
        ],
        "monitor": [
            "Monitor blood pressure, heart rate and ECG continuously.",
            "Look at the infusion site.",
            "Check glucose in fasting or diabetic patients.",
        ],
        "refs": ["icu_brevibloc", "aha_ich26", "d04_aap_htn", "ismp_high", "ismp_lasa"],
        "check": [],
    },

    # ------------------------------------------------------------------ hydralazine
    "hydralazine": {
        "summary": "Hydralazine is a direct arteriolar vasodilator given by IV bolus or IM. It is a standard drug for severe hypertension in pregnancy. In brain injury it is second line, because boluses act unpredictably.",
        "adult": [
            {"for": "Severe hypertension in pregnancy or postpartum", "routes": [
                {"route": "IV bolus", "lines": ["5 to 10 mg over 2 minutes; recheck in 20 minutes", "If still 160/110 or higher, give 10 mg", "Switch agent if not controlled after 20 mg"]},
            ]},
            {"for": "Severe hypertension when titratable infusions are not available", "routes": [
                {"route": "Slow IV (UK)", "lines": ["5 to 10 mg, repeated after 20 to 30 minutes if needed"]},
                {"route": "IV or IM (US)", "lines": ["20 to 40 mg, repeated as needed", "Use lower doses with marked kidney damage"]},
                {"route": "IV infusion (UK)", "lines": ["Start 200 to 300 micrograms/min", "Maintenance usually 50 to 150 micrograms/min"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe hypertension (specialist)", "routes": [
                {"route": "IV bolus", "lines": ["0.1 to 0.2 mg/kg, up to 0.4 mg/kg per dose, every 4 hours (American Academy of Pediatrics 2017)", "US label: 1.7 to 3.5 mg/kg per day in 4 to 6 divided doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Its half-life lengthens greatly when CrCl is below 20 mL/min.",
            "Lower the dose or widen the interval.",
        ],
        "hepatic": [
            "The UK label advises adjusting the dose or interval to the response.",
        ],
        "pregnancy": [
            "It has long been used for severe hypertension in pregnancy.",
            "It may cause maternal hypotension and fetal distress, so monitor the fetus.",
        ],
        "lactation": [
            "It enters milk in small amounts and is generally regarded as compatible with breastfeeding.",
        ],
        "moa": "It relaxes arteriolar smooth muscle directly, probably by altering how the cells handle calcium. Peripheral resistance falls, which triggers a reflex tachycardia and a rise in cardiac output.",
        "adverse": {
            "common": [
                "Reflex tachycardia, palpitations, headache and flushing are common.",
                "Nausea and vomiting may occur.",
                "Fluid may be retained.",
            ],
            "serious": [
                "Blood pressure can overshoot downwards and reduce blood flow to the brain or placenta.",
                "Angina and myocardial ischaemia can occur.",
                "Long use can cause drug-induced lupus.",
                "Blood dyscrasias and peripheral neuritis are rare.",
            ],
        },
        "interactions": [
            "Other antihypertensives and diazoxide can cause profound hypotension with it.",
            "Use it with caution with MAO inhibitors.",
            "Beta blockers blunt the reflex tachycardia.",
        ],
        "contra": [
            "The US label excludes coronary artery disease and rheumatic mitral valve disease.",
            "The UK label excludes dissecting aortic aneurysm, severe tachycardia and outflow obstruction.",
            "The UK label also excludes idiopathic SLE and porphyria.",
        ],
        "cautions": [
            "In raised ICP or recent stroke a fall in pressure may worsen ischaemia.",
            "It may dilate cerebral vessels, and data in brain injury are poor.",
            "Slow acetylators have a higher risk of lupus.",
        ],
        "boxed": [],
        "admin": [
            "Use it promptly after drawing it up.",
            "Discard it if it is discoloured, and keep it away from metal.",
            "Most patients can change to oral treatment within 24 to 48 hours.",
        ],
        "monitor": [
            "Check blood pressure every 5 to 15 minutes after each dose.",
            "Check heart rate.",
            "Monitor the fetal heart rate in pregnancy.",
            "Check the full blood count and ANA during prolonged use.",
        ],
        "refs": ["icu_hydralazine_us", "icu_hydralazine_uk", "d04_acog767", "d04_aap_htn", "aha_ich26", "ismp_lasa"],
        "check": ["Pregnancy dosing read from a protocol reproducing the ACOG algorithm"],
    },

    # ------------------------------------------------------------------ clonidine
    "clonidine": {
        "summary": "Clonidine is a central alpha-2 agonist that lowers sympathetic outflow. In the UK the injection is licensed for hypertensive crisis. In the ICU it is also used off-label for sedation and withdrawal.",
        "adult": [
            {"for": "Hypertensive crisis (UK licence)", "routes": [
                {"route": "Slow IV injection", "lines": ["150 to 300 micrograms over 10 to 15 minutes", "May repeat up to 750 micrograms in 24 hours"]},
            ]},
            {"for": "Adjunct sedation or alcohol or opioid withdrawal (off-label)", "routes": [
                {"route": "IV or enteral", "lines": ["No licensed dose; follow local ICU protocol"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The injection is contraindicated in children in the UK SmPC.",
        "renal": [
            "Its half-life can reach 41 hours in severe impairment, so adjust the dose to the response.",
            "Dialysis removes little of it, so no supplementary dose is needed.",
        ],
        "hepatic": [
            "There is no specific advice. Abnormal liver tests and hepatitis are rare.",
        ],
        "pregnancy": [
            "Data are limited, and it may slow the fetal heart rate.",
            "Use it only if essential, and monitor mother and baby.",
        ],
        "lactation": [
            "It passes into milk and is not recommended while breastfeeding.",
        ],
        "moa": "It stimulates alpha-2 receptors in the brainstem, which cuts sympathetic outflow, heart rate and blood pressure. A rapid IV injection can briefly raise pressure by stimulating peripheral alpha receptors.",
        "adverse": {
            "common": [
                "Sedation, dizziness and headache are common.",
                "Blood pressure may fall on standing.",
                "Dry mouth, constipation and nausea may occur.",
            ],
            "serious": [
                "Bradycardia and AV block can occur.",
                "Stopping it suddenly after regular use can cause rebound hypertension.",
                "Depression and hallucinations are rare.",
            ],
        },
        "interactions": [
            "Beta blockers and digoxin add to bradycardia and heart block.",
            "In a patient who also takes a beta blocker, stop the beta blocker days before tapering clonidine.",
            "Tricyclics and antipsychotics that block alpha receptors weaken its effect and cause hypotension on standing.",
            "Mirtazapine may abolish its effect.",
            "Alcohol and CNS depressants add to the sedation.",
        ],
        "contra": [
            "Do not give it in severe bradyarrhythmia from sick sinus syndrome, or in second or third degree AV block.",
            "Do not give the injection to children.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Avoid sudden large falls in pressure in cerebrovascular or coronary disease.",
            "Take care in depression, polyneuropathy and Raynaud's.",
            "Its sedation and bradycardia can cloud the neurological assessment.",
        ],
        "boxed": [],
        "admin": [
            "Give it slowly, over 10 to 15 minutes.",
            "It is compatible with 0.9% saline and 5% glucose.",
            "After prolonged use taper it. Do not stop it suddenly.",
        ],
        "monitor": [
            "Check blood pressure and heart rate.",
            "Record a sedation score and examine the nervous system.",
            "Check blood pressure for 24 to 48 hours after stopping.",
        ],
        "refs": ["r3a_clonidine_uk", "r3a_metoprolol_iv"],
        "check": ["No primary source gives ICU sedation or withdrawal doses. Follow local protocol", "Indian injection availability varies. Confirm local product"],
    },

    # ------------------------------------------------------------------ glyceryl trinitrate
    "glyceryl-trinitrate": {
        "summary": "Glyceryl trinitrate is an organic nitrate given by IV infusion for hypertension around surgery, acute heart failure and angina. It is contraindicated when intracranial pressure is raised, so it is rarely used in brain injury.",
        "adult": [
            {"for": "Perioperative hypertension, acute heart failure, unstable angina", "routes": [
                {"route": "IV infusion", "lines": ["Start 5 micrograms/min with non-absorbing tubing", "Increase by 5 micrograms/min every 3 to 5 minutes", "If no response at 20, use steps of 10 to 20 micrograms/min", "Once responding, make smaller and less frequent changes"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety not established in children. Published studies used 0.5 to 5 micrograms/kg/min (specialist use only).",
        "renal": [
            "There is no set adjustment. Watch the total volume of fluid.",
        ],
        "hepatic": [
            "There is no set adjustment. Use caution in severe disease.",
        ],
        "pregnancy": [
            "There are no adequate studies, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. A short infusion is unlikely to matter.",
        ],
        "moa": "It releases nitric oxide, which relaxes vascular smooth muscle. Veins dilate more than arteries, so preload falls. Arterioles and coronary arteries dilate as well. Cerebral vessels also dilate, which can raise ICP.",
        "adverse": {
            "common": [
                "Headache is the most common effect.",
                "Hypotension, tachycardia and light-headedness may occur.",
                "The skin may flush.",
            ],
            "serious": [
                "Severe hypotension and syncope can occur, sometimes with paradoxical bradycardia.",
                "Intracranial pressure can rise.",
                "Methaemoglobinaemia is rare.",
                "Hypertension and angina can rebound when it is stopped.",
            ],
        },
        "interactions": [
            "It is contraindicated with PDE5 inhibitors (sildenafil, tadalafil and vardenafil) and riociguat, which cause profound hypotension with it.",
            "Other antihypertensives and calcium channel blockers add to hypotension.",
            "Higher doses may reduce the effect of heparin.",
        ],
        "contra": [
            "Do not give it when intracranial pressure is raised.",
            "Do not give it in pericardial tamponade, restrictive cardiomyopathy or constrictive pericarditis.",
            "Do not give it with a PDE5 inhibitor or riociguat.",
            "Do not give it in nitrate allergy.",
        ],
        "cautions": [
            "Take care in hypovolaemia or low blood pressure.",
            "Tolerance develops after 24 to 48 hours of continuous use.",
            "The diluent contains glucose, so take care in diabetes.",
        ],
        "boxed": [],
        "admin": [
            "Use glass or non-PVC bags and non-absorbing tubing, because PVC absorbs 20 to 60% of it.",
            "Flush the line when you change the concentration.",
            "Give it only by infusion pump, and do not add other drugs.",
        ],
        "monitor": [
            "Check blood pressure every 5 to 15 minutes while titrating.",
            "Check heart rate.",
            "Follow neurological status if there is any intracranial pathology.",
            "Check methaemoglobin if oxygenation worsens unexpectedly.",
        ],
        "refs": ["r3a_gtn"],
        "check": [],
    },

    # ------------------------------------------------------------------ sodium nitroprusside
    "sodium-nitroprusside": {
        "summary": "Sodium nitroprusside is a potent dilator of arteries and veins that starts and stops working within minutes. It is used for hypertensive crisis and controlled hypotension. Cyanide and thiocyanate toxicity limit its dose and duration.",
        "adult": [
            {"for": "Hypertensive crisis", "routes": [
                {"route": "IV infusion", "lines": ["Start 0.3 micrograms/kg/min", "Increase every few minutes to effect; average 3 micrograms/kg/min", "Maximum 10 micrograms/kg/min for no more than 10 minutes", "Stop if pressure is not controlled after 10 minutes at the maximum"]},
            ]},
            {"for": "Controlled hypotension during surgery", "routes": [
                {"route": "IV infusion", "lines": ["Same titration; correct anaemia and hypovolaemia first", "Not for patients with poor cerebral circulation"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypertensive crisis (US licence)", "routes": [
                {"route": "IV infusion", "lines": ["Start 0.3 micrograms/kg/min; maximum 10 micrograms/kg/min", "Children under 10 kg may need lower rates", "Same cyanide limits as adults"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Thiocyanate accumulates. Its half-life of about 3 days doubles or triples in kidney failure.",
            "In anuria limit prolonged infusions to 1 microgram/kg/min.",
            "Dialysis removes thiocyanate but not cyanide.",
        ],
        "hepatic": [
            "The liver clears cyanide, so use it with caution.",
        ],
        "pregnancy": [
            "It crosses the placenta, and in animals the fetus is at risk of cyanide toxicity.",
            "Use it only briefly, and only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Choose between the drug and breastfeeding.",
        ],
        "moa": "It reacts with haemoglobin to release nitric oxide, which relaxes arterial and venous smooth muscle. Preload and afterload fall within a minute. The reaction also releases cyanide, which the body converts to thiocyanate using thiosulfate.",
        "adverse": {
            "common": [
                "Blood pressure can fall too far, with a reflex tachycardia.",
                "When pressure falls fast, nausea, sweating, headache, restlessness and muscle twitching occur.",
            ],
            "serious": [
                "Cyanide toxicity causes lactic acidosis, high venous oxygen, confusion and death.",
                "Thiocyanate toxicity causes tinnitus, confusion and seizures.",
                "Intracranial pressure can rise.",
                "Methaemoglobinaemia can occur.",
                "A sudden fall in pressure can cause irreversible ischaemia.",
            ],
        },
        "interactions": [
            "Other antihypertensives and inhalational anaesthetics add to hypotension.",
            "Sildenafil and other PDE5 inhibitors can cause marked hypotension with it.",
            "Sodium thiosulfate may slightly strengthen its effect.",
        ],
        "contra": [
            "Do not give it in compensatory hypertension, as in coarctation or an arteriovenous shunt.",
            "Do not use it for controlled hypotension when cerebral circulation is inadequate.",
            "Do not give it in Leber's optic atrophy or tobacco amblyopia.",
            "Do not give it in acute heart failure with low systemic resistance.",
        ],
        "cautions": [
            "Use it with extreme caution when ICP is raised.",
            "Older patients and those on other antihypertensives are more sensitive.",
            "Take care in B12 deficiency and hypothyroidism.",
        ],
        "boxed": [
            "Never inject it undiluted. Dilute it in 5% glucose.",
            "Blood pressure can drop suddenly, so monitor it continuously.",
            "Above 2 micrograms/kg/min it produces cyanide. Give the maximum rate for no more than 10 minutes.",
        ],
        "admin": [
            "Dilute 50 mg in 250 to 1,000 mL of 5% glucose.",
            "Protect the bag from light. The tubing need not be covered.",
            "Discard a blue, green or red solution, and use it within 24 hours.",
            "Use a volumetric pump only, ideally with an arterial line.",
        ],
        "monitor": [
            "Monitor arterial blood pressure continuously.",
            "Check lactate, acid-base balance and venous oxygen saturation.",
            "Check the thiocyanate level if it is infused for more than 2 to 3 days, or in kidney failure.",
            "Follow neurological status, and ICP where it is measured.",
        ],
        "refs": ["r3a_snp", "d04_aap_htn"],
        "check": [],
    },

    # ------------------------------------------------------------------ clevidipine
    "clevidipine": {
        "summary": "Clevidipine is an ultra-short-acting IV dihydropyridine in a lipid emulsion. It lowers blood pressure within minutes and wears off in 5 to 15 minutes, so it is easy to titrate in stroke and ICH.",
        "adult": [
            {"for": "Acute stroke and ICH blood pressure control", "routes": [
                {"route": "IV infusion", "lines": ["Start 1 to 2 mg/h", "Double every 2 to 5 minutes until target; maximum 21 mg/h"]},
            ]},
            {"for": "Hypertension when oral therapy is not possible (label)", "routes": [
                {"route": "IV infusion", "lines": ["Start 1 to 2 mg/h; double every 90 seconds initially", "Near target, smaller steps every 5 to 10 minutes", "Usual 4 to 6 mg/h; most need 16 mg/h or less; up to 32 mg/h briefly", "No more than 1,000 mL (about 21 mg/h average) per 24 hours"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy under 18 years are not established.",
        "renal": [
            "No adjustment is needed, because blood esterases clear it.",
            "Start at 1 to 2 mg/h.",
        ],
        "hepatic": [
            "No adjustment is needed, because blood esterases clear it.",
            "Start at 1 to 2 mg/h.",
        ],
        "pregnancy": [
            "Animal studies show fetal harm and prolonged labour.",
            "Use it only if the benefit justifies the risk.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Its half-life is very short.",
        ],
        "moa": "It blocks L-type calcium channels in arterial smooth muscle, which lowers resistance without reducing venous return. Esterases in blood and tissue hydrolyse it, so its terminal half-life is about 15 minutes.",
        "adverse": {
            "common": [
                "Headache, nausea and vomiting may occur.",
                "The heart rate rises by reflex, and atrial fibrillation can occur around surgery.",
            ],
            "serious": [
                "Blood pressure can fall too far.",
                "It weakens contraction and can worsen heart failure.",
                "Acute kidney injury occurred in trials around surgery.",
                "The lipid load can cause high triglycerides and pancreatitis.",
            ],
        },
        "interactions": [
            "Other antihypertensives add to hypotension.",
            "Count the total lipid when propofol or parenteral nutrition is also given.",
            "It does not replace a beta blocker that is being stopped.",
        ],
        "contra": [
            "Do not give it in soy or egg allergy.",
            "Do not give it in defective lipid metabolism, such as pathological hyperlipidaemia or acute pancreatitis with hyperlipidaemia.",
            "Do not give it in severe aortic stenosis.",
        ],
        "cautions": [
            "Take care in heart failure.",
            "Treat reflex tachycardia by lowering the dose, not with a beta blocker.",
            "Watch for rebound hypertension after long infusions.",
        ],
        "boxed": [],
        "admin": [
            "Give it undiluted through a dedicated peripheral or central line.",
            "Use strict asepsis, and discard an opened vial after 12 hours.",
            "Invert it gently before use. Do not use it if it has separated.",
        ],
        "monitor": [
            "Check blood pressure every 5 to 15 minutes while titrating.",
            "Check heart rate.",
            "Check triglycerides with infusions over 24 hours.",
        ],
        "refs": ["r3a_cleviprex", "aha_ais2019", "aha_ich26"],
        "check": ["Clevidipine is not marketed in India. Confirm availability"],
    },

    # ------------------------------------------------------------------ metoprolol
    "metoprolol": {
        "summary": "Metoprolol is a cardioselective beta-1 blocker. It is given IV in small boluses for acute myocardial infarction and, off-label, to control the rate of atrial fibrillation. The blood pressure must be stable first.",
        "adult": [
            {"for": "Acute myocardial infarction (label)", "routes": [
                {"route": "IV bolus", "lines": ["5 mg, repeated twice at about 2 minute intervals (15 mg total)", "Monitor blood pressure, heart rate and ECG between doses"]},
                {"route": "Switch to oral", "lines": ["If tolerated, 50 mg orally every 6 hours for 48 hours, starting 15 minutes after the last IV dose"]},
            ]},
            {"for": "Rate control of atrial fibrillation or flutter (off-label)", "routes": [
                {"route": "IV bolus", "lines": ["2.5 to 5 mg over 2 minutes, repeated up to 3 doses", "Avoid in hypotension or decompensated heart failure"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and effectiveness of IV metoprolol in children are not established.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "The liver does most of the metabolism (CYP2D6), so start at lower doses in impairment.",
        ],
        "pregnancy": [
            "There is no clear link with malformations. Data on growth restriction are mixed.",
            "The newborn may have bradycardia, hypotension and hypoglycaemia.",
        ],
        "lactation": [
            "Small amounts enter milk. It is compatible with breastfeeding, but watch the infant for bradycardia.",
        ],
        "moa": "It blocks beta-1 receptors, which slows the sinus rate and AV conduction and reduces contractility and oxygen demand. It loses its selectivity at high concentrations.",
        "adverse": {
            "common": [
                "Hypotension, bradycardia and first degree heart block are common.",
                "Tiredness and dizziness may occur.",
            ],
            "serious": [
                "Second or third degree heart block can occur.",
                "Heart failure can worsen.",
                "Bronchospasm can occur.",
                "It can mask hypoglycaemia.",
                "In coronary disease angina can rebound if it is stopped suddenly.",
            ],
        },
        "interactions": [
            "CYP2D6 inhibitors such as fluoxetine, paroxetine and quinidine roughly double its level.",
            "Verapamil, diltiazem, digoxin and amiodarone add to bradycardia and heart block.",
            "Stop metoprolol days before tapering clonidine.",
            "Reserpine and MAO inhibitors add to hypotension.",
            "Adrenaline works less well in anaphylaxis.",
        ],
        "contra": [
            "Do not give it when the heart rate is below 45/min.",
            "Do not give it in second or third degree block, or when the PR interval is 0.24 s or more, unless the patient is paced.",
            "Do not give it when systolic pressure is below 100 mmHg.",
            "Do not give it in decompensated heart failure.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In phaeochromocytoma give an alpha blocker first.",
            "In bronchospastic disease use it cautiously, with a bronchodilator ready.",
            "The heart can be stunned after SAH, so check cardiac function first.",
        ],
        "boxed": [],
        "admin": [
            "Give it undiluted by slow IV injection over 1 to 2 minutes.",
            "Check blood pressure and heart rate before each dose.",
        ],
        "monitor": [
            "Monitor blood pressure, heart rate and ECG.",
            "Look for signs of heart failure.",
            "Check glucose in diabetic patients.",
        ],
        "refs": ["r3a_metoprolol_iv", "ismp_high"],
        "check": ["Oral follow-on regimen is from the oral metoprolol label, not read for this page", "AF rate-control bolus dose is general teaching from AF guidelines, not the IV label"],
    },

    # ------------------------------------------------------------------ vitamin K
    "vitamin-k": {
        "summary": "Vitamin K1 (phytomenadione) allows the liver to make factors II, VII, IX and X again. It takes hours to work. In intracranial bleeding on warfarin, prothrombin complex concentrate corrects the INR at once and vitamin K keeps it down. It is also given to every newborn to prevent bleeding.",
        "adult": [
            {"for": "Warfarin or other VKA-associated intracranial haemorrhage", "routes": [
                {"route": "Slow IV", "lines": ["10 mg, together with PCC", "PCC corrects the INR at once; vitamin K sustains it", "Recheck INR at 6 to 8 hours and repeat if needed"]},
            ]},
            {"for": "Anticoagulant-induced prothrombin deficiency (label)", "routes": [
                {"route": "SC preferred; IV or IM if unavoidable", "lines": ["2.5 to 10 mg, up to 25 mg; rarely 50 mg", "Repeat if PT has not shortened 6 to 8 hours later"]},
            ]},
            {"for": "Hypoprothrombinaemia from other causes", "routes": [
                {"route": "SC, IV or IM", "lines": ["2.5 to 25 mg depending on severity", "Remove interfering drugs where possible"]},
            ]},
        ],
        "paeds": [
            {"for": "Prevention of vitamin K deficiency bleeding of the newborn", "routes": [
                {"route": "IM", "lines": ["0.5 to 1 mg once, within 1 hour of birth", "Indian national practice: 1 mg, or 0.5 mg if under 1,000 g"]},
            ]},
            {"for": "Treatment of bleeding in the newborn", "routes": [
                {"route": "SC or IM", "lines": ["1 mg; higher doses if the mother took oral anticoagulants"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed.",
            "The product contains aluminium, so avoid long courses in kidney failure.",
        ],
        "hepatic": [
            "The response may be poor in severe liver disease.",
            "Do not repeat large doses if the first dose fails.",
        ],
        "pregnancy": ["There are no animal studies, so use it only if it is clearly needed"],
        "lactation": [
            "It is not known whether it enters milk. Use it with caution, though harm is unlikely.",
        ],
        "moa": "It is a cofactor for the liver enzyme that activates factors II, VII, IX and X and proteins C and S. Its effect starts in 1 to 2 hours, and the INR may become normal in 12 to 14 hours.",
        "adverse": {
            "common": [
                "The injection site may be painful and swollen.",
                "Flushing, a change in taste and dizziness may occur.",
            ],
            "serious": [
                "Anaphylactoid reactions with shock and cardiac arrest have occurred, mostly after IV doses.",
                "Too large a dose causes haemolysis and jaundice in newborns.",
                "Full correction brings back the risk of a clot.",
            ],
        },
        "interactions": [
            "After a large dose, warfarin may not work well for some days.",
            "It does not reverse heparin.",
            "Salicylates and some antibiotics worsen the deficiency, so stop them where possible.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to the product.",
        ],
        "cautions": [
            "Use the IV route only when the benefit justifies the risk of anaphylaxis, as in intracranial haemorrhage.",
            "Use diluents without preservative in newborns, because benzyl alcohol is toxic to them.",
            "In a patient who still needs warfarin use the lowest effective dose.",
        ],
        "boxed": [
            "Severe and fatal hypersensitivity reactions have followed IV and IM injection, even when it was diluted. Give it SC when that is feasible.",
        ],
        "admin": [
            "For IV use dilute it in saline or glucose 5%, and give it no faster than 1 mg/min.",
            "Use the diluted solution at once.",
            "Tablets are an option when the INR is too high but there is no bleeding.",
        ],
        "monitor": [
            "Check the INR at 6 to 8 hours and then every day.",
            "Watch blood pressure and breathing during an IV injection.",
            "Check bilirubin in newborns who receive higher doses.",
        ],
        "refs": ["d04_phytonadione", "frontera2016", "aha_ich26", "r3a_warfarin"],
        "check": ["Indian newborn dosing by birth weight read from a secondary report of the national guideline", "Oral vitamin K for non-bleeding overanticoagulation is general teaching"],
    },

    # ------------------------------------------------------------------ PCC
    "pcc": {
        "summary": "Four-factor prothrombin complex concentrate contains factors II, VII, IX and X with proteins C and S. It is the first choice for reversing warfarin in intracranial haemorrhage. It is faster than plasma, needs a small volume and does not have to be thawed. It is also the usual choice for haemorrhage on apixaban or rivaroxaban. Give vitamin K with it when you reverse warfarin, because its effect wears off within a day.",
        "adult": [
            {"for": "Warfarin or other VKA reversal with major bleeding (Kcentra label)", "routes": [
                {"route": "IV infusion", "lines": ["INR 2 to under 4: 25 units/kg (maximum 2,500 units)", "INR 4 to 6: 35 units/kg (maximum 3,500 units)", "INR above 6: 50 units/kg (maximum 5,000 units)", "Give vitamin K 10 mg IV at the same time", "Repeat dosing is not recommended"]},
            ]},
            {"for": "VKA-associated ICH (guidelines)", "routes": [
                {"route": "IV infusion", "lines": ["INR 2.0 or more: PCC preferred over plasma", "INR 1.3 to 1.9: PCC is reasonable", "Recheck INR 15 to 60 minutes after the dose"]},
            ]},
            {"for": "Factor Xa inhibitor (apixaban, rivaroxaban) or dabigatran ICH when specific antidote unavailable", "routes": [
                {"route": "IV infusion", "lines": ["50 units/kg", "Give activated charcoal if the last dose was within 2 hours"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been studied. Dosing is specialist only.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "No dose change is needed. In liver disease the INR may not reflect the risk of bleeding.",
        ],
        "pregnancy": [
            "There are no human or animal data, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "There are no data, so use it only if it is clearly needed.",
        ],
        "moa": "It directly replaces the clotting factors that depend on vitamin K and that warfarin depletes, and corrects the INR within minutes. Factor VII lasts about 5 hours, so vitamin K is needed to keep the effect.",
        "adverse": {
            "common": [
                "Headache, nausea and vomiting may occur.",
                "Hypotension, a fast heart rate and low potassium are reported.",
            ],
            "serious": [
                "Stroke, heart attack, pulmonary embolism and deep vein thrombosis can occur.",
                "Hypersensitivity and anaphylaxis can occur.",
                "Products with heparin can cause heparin-induced thrombocytopenia.",
            ],
        },
        "interactions": [
            "Tranexamic acid and other antifibrinolytics add to the risk of thrombosis.",
            "Do not combine it with factor VIIa or andexanet.",
            "Do not mix it with other drugs in the line.",
        ],
        "contra": [
            "Do not give it in disseminated intravascular coagulation.",
            "Do not give a product that contains heparin to a patient with heparin-induced thrombocytopenia.",
            "Do not give it after anaphylaxis to the product.",
        ],
        "cautions": [
            "Take care after thrombosis, a heart attack, stroke or unstable angina in the past 3 months.",
            "Some products contain three factors and others four. Read the vial.",
            "It is made from human plasma and carries a very small risk of infection.",
        ],
        "boxed": [
            "Fatal and non-fatal arterial and venous thromboembolism has occurred. Weigh the benefit of reversal against the risk of thrombosis.",
        ],
        "admin": [
            "Reconstitute it and start within 4 hours.",
            "Infuse it at 0.12 mL/kg/min (about 3 units/kg/min), to a maximum of 210 units/min.",
            "The dose is in units of factor IX. Use the actual weight, up to 100 kg.",
        ],
        "monitor": [
            "Check the INR 15 to 60 minutes after the dose, and again at 6 to 8 hours.",
            "Repeat the CT to see whether the haematoma has grown.",
            "Look for signs of thrombosis.",
        ],
        "refs": ["d04_kcentra", "frontera2016", "aha_ich26"],
        "check": ["Several hospitals use fixed doses (for example 1,500 to 2,000 units). Follow local protocol", "Confirm which PCC products and strengths are stocked in India"],
    },

    # ------------------------------------------------------------------ idarucizumab
    "idarucizumab": {
        "summary": "Idarucizumab is an antibody fragment that binds dabigatran and reverses its effect within minutes. Use it for intracranial haemorrhage or urgent surgery in a patient on dabigatran. The dose is the same for every adult. It has no effect on heparin, warfarin, apixaban, rivaroxaban or edoxaban.",
        "adult": [
            {"for": "Dabigatran reversal for life-threatening bleeding or urgent surgery", "routes": [
                {"route": "IV", "lines": ["5 g as two 2.5 g vials, given back to back", "Each vial over 5 to 10 minutes as an infusion, or as a bolus", "A second 5 g may be considered if bleeding recurs with prolonged clotting times"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy under 18 years are not established in the UK SmPC.",
        "renal": [
            "No dose change is needed.",
            "Kidney impairment raises dabigatran levels, so the effect is more likely to rebound. Check clotting again.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "There are no data. It may be used if the expected benefit outweighs the risk.",
        ],
        "lactation": ["It is not known whether it enters milk"],
        "moa": "It binds dabigatran and its active metabolites about 300 times more tightly than dabigatran binds thrombin, and neutralises it at once. It has no effect on other anticoagulants.",
        "adverse": {
            "common": [
                "The trials found no side effect that was clearly due to the drug.",
                "Protein may appear in the urine for a short time and does not mean kidney damage.",
            ],
            "serious": [
                "Once anticoagulation is reversed, the underlying condition can cause a clot.",
                "Hypersensitivity is rare.",
            ],
        },
        "interactions": [
            "It does not reverse heparins, factor Xa inhibitors or warfarin.",
            "Do not mix it with other drugs in the line.",
        ],
        "contra": [
            "There are no contraindications.",
        ],
        "cautions": [
            "The dose contains 4 g of sorbitol, which is dangerous in hereditary fructose intolerance.",
            "It contains 50 mg of sodium.",
        ],
        "boxed": [],
        "admin": [
            "Flush the line with sodium chloride 0.9% before and after, and run nothing else in it during the dose.",
            "If the patient is stable, dabigatran can restart after 24 hours, and other anticoagulants at any time.",
        ],
        "monitor": [
            "Check the aPTT with a dilute thrombin time or ecarin clotting time, before and after the dose.",
            "Repeat the clotting tests if bleeding continues, because dabigatran may return from the tissues.",
            "Repeat the CT to follow the haematoma.",
        ],
        "refs": ["d04_praxbind_uk", "reverse_ad", "frontera2016", "aha_ich26", "r3a_pradaxa"],
        "check": ["Confirm local stock in India. Available through the dabigatran manufacturer"],
    },

    # ------------------------------------------------------------------ andexanet
    "andexanet": {
        "summary": "Andexanet alfa is a decoy form of factor Xa that binds apixaban and rivaroxaban. In intracranial haemorrhage on a factor Xa inhibitor it improved haemostasis but caused more thrombosis. It was withdrawn from the US in December 2025.",
        "adult": [
            {"for": "Life-threatening bleeding on apixaban or rivaroxaban (UK licence)", "routes": [
                {"route": "Low dose", "lines": ["400 mg IV bolus at about 30 mg/min", "Then 4 mg/min for 120 minutes (480 mg)", "For apixaban 5 mg or less, or rivaroxaban 10 mg or less"]},
                {"route": "High dose", "lines": ["800 mg IV bolus at about 30 mg/min", "Then 8 mg/min for 120 minutes (960 mg)", "For higher doses of apixaban or rivaroxaban"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It has not been studied in children.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["There are no data, and it is not recommended"],
        "lactation": [
            "It is not known whether it enters milk. Stop breastfeeding during treatment.",
        ],
        "moa": "It is a modified, inactive factor Xa that soaks up factor Xa inhibitors. It also binds tissue factor pathway inhibitor, which adds a clotting effect of its own.",
        "adverse": {
            "common": [
                "Fever may occur.",
                "Mild infusion reactions may occur.",
                "Urinary tract infection and pneumonia occurred in the bleeding trials.",
            ],
            "serious": [
                "Ischaemic stroke, MI, DVT or PE occurs in about 10 to 15%.",
                "Cardiac arrest and sudden death have occurred.",
                "The patient can become unresponsive to heparin.",
            ],
        },
        "interactions": [
            "Unfractionated heparin given afterwards may not work, so avoid andexanet before heparinisation.",
            "Avoid PCC, factor VIIa and plasma with it unless they are essential.",
            "It is not for edoxaban, enoxaparin or other heparins.",
        ],
        "contra": [
            "Do not give it in hypersensitivity to it or to hamster proteins.",
        ],
        "cautions": [
            "Do not use it as preparation for urgent surgery.",
            "When the dose or timing of the anticoagulant is unknown, the UK label gives no dose.",
            "Anti-Xa assays underestimate the reversal.",
        ],
        "boxed": [
            "Thromboembolism, ischaemic events, cardiac arrest and sudden death can occur. Restart anticoagulation as soon as it is safe.",
        ],
        "admin": [
            "Reconstitute each 200 mg vial with 20 mL of water, and give it undiluted.",
            "Use a 0.2 or 0.22 micron in-line filter.",
            "Start the infusion within 2 minutes of the bolus.",
        ],
        "monitor": [
            "Judge haemostasis clinically, and look for growth of the haematoma.",
            "Look for signs of thrombosis for weeks.",
            "Restart anticoagulation when it is safe. The effect lasts about 2 hours.",
        ],
        "refs": ["d04_ondexxya_uk", "d04_andexxa_us", "d04_fda_andexxa", "annexa_i", "ncs_rev26", "aha_ich"],
        "check": ["It is not approved in India. The 2026 NCS/SCCM update suggests 4-factor PCC over andexanet", "Check whether it is still marketed in your country after the 2025 US withdrawal"],
    },

    # ------------------------------------------------------------------ protamine
    "protamine": {
        "summary": "Protamine is a strongly basic protein that binds heparin and neutralises it within minutes. It reverses unfractionated heparin fully and enoxaparin only in part. Give it slowly, because a fast injection can cause severe hypotension and collapse. Too much of it can itself cause bleeding.",
        "adult": [
            {"for": "Unfractionated heparin reversal", "routes": [
                {"route": "Slow IV injection", "lines": ["1 mg per 100 units of heparin given in the previous 2 to 3 hours", "Maximum single dose 50 mg", "If 30 minutes have passed since heparin, half the dose may be enough"]},
            ]},
            {"for": "Enoxaparin reversal (partial)", "routes": [
                {"route": "Slow IV injection", "lines": ["Within 8 hours: 1 mg per 1 mg enoxaparin", "After 8 hours or for a second dose: 0.5 mg per 1 mg", "Neutralises about 60% of anti-Xa activity"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety in children is not established in the label. In practice the same heparin-based calculation is used under specialist advice.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["There are no animal studies, so use it only if it is clearly needed"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Protamine is positively charged and heparin is negatively charged, so they bind and form an inactive salt. It acts within 5 minutes. Excess protamine has a weak anticoagulant effect of its own.",
        "adverse": {
            "common": [
                "Blood pressure may fall suddenly, with a slow heart rate.",
                "Flushing, warmth, breathlessness, nausea and vomiting may occur.",
            ],
            "serious": [
                "Anaphylaxis and circulatory collapse can occur.",
                "Severe constriction of the pulmonary vessels can cause right heart failure.",
                "Pulmonary oedema can occur without heart failure.",
                "The effect of heparin can return 30 minutes to 18 hours later.",
            ],
        },
        "interactions": [
            "Patients who use NPH or protamine zinc insulin are at higher risk of allergy.",
            "It is incompatible with several penicillins and cephalosporins in the line.",
            "It does not reverse fondaparinux or direct oral anticoagulants.",
        ],
        "contra": [
            "Do not give it after a previous reaction to protamine.",
            "Do not give it for bleeding when heparin has not been used.",
        ],
        "cautions": [
            "Allergy is more likely in people with fish allergy, after vasectomy, in infertile men and after earlier exposure to protamine.",
            "Take care in severe left ventricular dysfunction or pulmonary hypertension.",
            "Avoid more than 50 mg in a short time.",
        ],
        "boxed": [
            "It can cause severe hypotension, collapse, pulmonary oedema and pulmonary hypertension. Have vasopressors and resuscitation ready.",
        ],
        "admin": [
            "Give it over about 10 minutes, and no faster than 5 mg/min.",
            "It may be diluted in saline or glucose 5%, but not stored.",
            "Let the aPTT or activated clotting time guide a further dose.",
        ],
        "monitor": [
            "Watch blood pressure, heart rate and oxygen saturation during the injection.",
            "Check the aPTT or activated clotting time 5 to 15 minutes after the dose.",
            "Watch for a return of bleeding for 18 hours.",
        ],
        "refs": ["d04_protamine", "icu_lovenox", "frontera2016"],
        "check": [],
    },

    # ------------------------------------------------------------------ desmopressin
    "desmopressin": {
        "summary": "Desmopressin acts on the kidney like vasopressin but has almost no effect on blood pressure. It treats central diabetes insipidus after pituitary surgery or brain injury, and it also releases factor VIII and von Willebrand factor. In acute diabetes insipidus give a dose only when polyuria returns, because regular doses can cause a dangerous fall in sodium.",
        "adult": [
            {"for": "Central diabetes insipidus", "routes": [
                {"route": "IV, SC or IM", "lines": ["US: 2 to 4 micrograms daily in 1 or 2 doses", "UK: 1 to 4 micrograms once daily", "Titrate to urine output and sodium; give the next dose when polyuria returns"]},
            ]},
            {"for": "Antiplatelet-associated ICH", "routes": [
                {"route": "IV infusion", "lines": ["0.4 micrograms/kg once (2016 guideline)", "Benefit is uncertain: the 2026 NCS/SCCM update makes no recommendation"]},
            ]},
            {"for": "Haemophilia A or type 1 von Willebrand disease", "routes": [
                {"route": "IV infusion", "lines": ["0.3 to 0.4 micrograms/kg over 15 to 30 minutes; US maximum 20 micrograms", "Give 30 minutes before surgery; may repeat every 12 hours", "Response falls with repeated doses"]},
            ]},
        ],
        "paeds": [
            {"for": "Central diabetes insipidus", "routes": [
                {"route": "IV, SC or IM (UK)", "lines": ["Start 0.4 micrograms once daily in children and infants", "Strict fluid restriction and sodium checks"]},
            ]},
            {"for": "Haemophilia A or type 1 von Willebrand disease (from 3 months)", "routes": [
                {"route": "IV infusion", "lines": ["0.3 micrograms/kg in 10 mL saline (10 kg or less) or 50 mL (over 10 kg)", "Give over 15 to 30 minutes"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The US label contraindicates it when CrCl is below 50 mL/min.",
            "The UK label advises caution, because the antidiuretic effect lasts longer.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Long experience shows no clear harm.",
            "Monitor blood pressure, because a risk of pre-eclampsia has been noted.",
        ],
        "lactation": [
            "A negligible amount passes into milk, so it is compatible with breastfeeding.",
        ],
        "moa": "It stimulates V2 receptors in the collecting duct, which increases water reabsorption. It also releases factor VIII and von Willebrand factor from endothelium, which improves platelet adhesion. It hardly raises blood pressure.",
        "adverse": {
            "common": [
                "Headache, flushing, abdominal cramps and nausea may occur.",
                "Water is retained.",
            ],
            "serious": [
                "A low sodium can cause seizures, coma and death.",
                "Thrombosis can occur when it is used for bleeding.",
                "Blood pressure may fall with a fast heart rate, or rise.",
                "Anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "SSRIs, tricyclic antidepressants, carbamazepine, oxcarbazepine, lamotrigine, opioids, thiazides and NSAIDs increase the risk of a low sodium.",
            "The US label contraindicates it with loop diuretics and glucocorticoids. A patient on hydrocortisone after pituitary surgery needs close checks of sodium.",
            "Other vasoconstrictors may need a lower dose.",
        ],
        "contra": [
            "Do not give it in hyponatraemia, present or past, or in SIADH.",
            "Do not give it to a patient with habitual or psychogenic polydipsia.",
            "Do not give it in heart failure or another condition that needs a diuretic.",
            "Do not use it for bleeding in type 2B von Willebrand disease.",
            "The US label excludes a creatinine clearance below 50 mL/min.",
        ],
        "cautions": [
            "In raised intracranial pressure, retained water may worsen the swelling.",
            "Infants and older adults are at higher risk of a low sodium.",
            "Take care in coronary and hypertensive heart disease.",
        ],
        "boxed": [
            "It can cause severe hyponatraemia. Confirm a normal sodium before starting, and check it within 7 days and from time to time after that.",
        ],
        "admin": [
            "For diabetes insipidus give it undiluted, IV or SC.",
            "For bleeding dilute it in 50 mL of saline and infuse it over 15 to 30 minutes.",
            "Restrict fluid from 1 hour before to 8 hours after a dose.",
        ],
        "monitor": [
            "Check sodium every 6 to 12 hours in acute diabetes insipidus.",
            "Record urine output, urine osmolality and fluid balance.",
            "Measure blood pressure during an infusion.",
            "Check factor VIII and von Willebrand factor when doses are repeated for bleeding.",
        ],
        "refs": ["d04_ddavp_us", "d04_ddavp_uk", "frontera2016", "ncs_rev26", "aha_ich26"],
        "check": [],
    },

    # ------------------------------------------------------------------ tranexamic acid
    "tranexamic-acid": {
        "summary": "Tranexamic acid stops the breakdown of clots. It is given within 3 hours of trauma, including mild to moderate head injury with bleeding on CT, for postpartum haemorrhage and to reduce surgical bleeding. The CRASH-3 trial suggests that earlier is better and that there is no benefit after 3 hours. It is not used for aneurysmal subarachnoid haemorrhage. Never let it near a spinal needle, because an intrathecal dose causes seizures and death.",
        "adult": [
            {"for": "Traumatic brain injury within 3 hours (CRASH-3)", "routes": [
                {"route": "IV", "lines": ["1 g over 10 minutes", "Then 1 g infused over 8 hours", "Earlier is better; no benefit shown after 3 hours"]},
            ]},
            {"for": "Postpartum haemorrhage (WHO)", "routes": [
                {"route": "IV", "lines": ["1 g over 10 minutes, within 3 hours of birth", "Second 1 g if bleeding continues after 30 minutes or restarts within 24 hours"]},
            ]},
            {"for": "Local or general fibrinolysis, surgical bleeding (UK licence)", "routes": [
                {"route": "Slow IV", "lines": ["Local: 0.5 to 1 g two or three times daily", "General: 1 g (about 15 mg/kg) every 6 to 8 hours"]},
            ]},
            {"for": "Thrombolysis-related ICH when cryoprecipitate is unavailable", "routes": [
                {"route": "IV", "lines": ["10 to 15 mg/kg over 20 minutes"]},
            ]},
        ],
        "paeds": [
            {"for": "Bleeding in licensed indications (from 1 year, UK)", "routes": [
                {"route": "IV", "lines": ["About 20 mg/kg per day in divided doses", "Cardiac surgery: 10 mg/kg after induction, then 10 mg/kg/h (literature)"]},
            ]},
        ],
        "paeds_note": "CRASH-3 enrolled adults only. Paediatric trauma dosing follows local protocol.",
        "renal": ["Creatinine 120 to 249 micromol/L: 10 mg/kg every 12 hours", "250 to 500: 10 mg/kg every 24 hours", "Above 500: 5 mg/kg every 24 hours"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It crosses the placenta, and levels in cord blood match the mother's.",
            "It is standard treatment for postpartum haemorrhage.",
        ],
        "lactation": [
            "It is present in milk at low levels, and short courses are compatible with breastfeeding.",
        ],
        "moa": "It blocks the lysine binding sites on plasminogen, so plasmin cannot bind and break down fibrin, and clots stay stable. More than 95% is excreted unchanged in urine. Its half-life is about 2 hours.",
        "adverse": {
            "common": [
                "Nausea, vomiting and diarrhoea may occur.",
                "A rapid injection causes hypotension and dizziness.",
            ],
            "serious": [
                "Seizures occur with high doses or kidney failure.",
                "Clots can form in arteries or veins.",
                "Accidental intrathecal injection causes fatal seizures and arrhythmia.",
                "Vision or colour vision may change.",
                "Anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "Prothrombin complex concentrate, factor IX complex and combined hormonal contraceptives add to the risk of thrombosis.",
            "Do not mix it with blood products or penicillins in the line.",
        ],
        "contra": [
            "Never give it by the intrathecal, epidural, intraventricular or intracerebral route.",
            "Do not give it in subarachnoid haemorrhage. Cerebral oedema and infarction have been reported.",
            "Do not give it with active arterial or venous thrombosis.",
            "The UK label also excludes a history of seizures.",
            "Do not give it to a patient with hypersensitivity.",
        ],
        "cautions": [
            "In disseminated intravascular coagulation use it only when fibrinolysis dominates and bleeding is severe.",
            "When bleeding comes from the upper urinary tract, clots may obstruct the ureter.",
            "Reduce the dose in kidney impairment.",
        ],
        "boxed": [
            "Give it IV only. Injection into the spine by mistake has caused seizures, arrhythmias and death.",
        ],
        "admin": [
            "Give it no faster than 1 mL/min (100 mg/min).",
            "Dilute an infusion in sodium chloride 0.9% or glucose 5%.",
            "Label each syringe \"IV only\" and keep it away from spinal anaesthetic drugs.",
        ],
        "monitor": [
            "Watch for seizures, above all in kidney impairment.",
            "Look for signs of thrombosis.",
            "Check creatinine before you repeat it.",
        ],
        "refs": ["crash3", "d04_cyklo_us", "d04_cyklo_uk", "d04_who_pph", "ultra", "frontera2016", "ismp_txa"],
        "check": [],
    },

    # ------------------------------------------------------------------ fresh frozen plasma
    "fresh-frozen-plasma": {
        "summary": "Fresh frozen plasma is frozen soon after donation and contains all the clotting factors. It is used for bleeding when several factors are low, as in massive haemorrhage, DIC or liver disease, and no specific concentrate is available.",
        "adult": [
            {"for": "Bleeding with clotting factor deficiency, massive haemorrhage, DIC", "routes": [
                {"route": "IV transfusion", "lines": ["10 to 15 mL/kg (about 3 to 4 units in an adult)", "Reassess bleeding and repeat clotting tests after each dose"]},
            ]},
            {"for": "Warfarin-associated ICH when PCC is unavailable or contraindicated", "routes": [
                {"route": "IV transfusion", "lines": ["10 to 15 mL/kg with vitamin K 10 mg IV", "Large volumes are slow and correct the INR less fully than PCC"]},
            ]},
        ],
        "paeds": [
            {"for": "Bleeding or procedure with clotting factor deficiency", "routes": [
                {"route": "IV transfusion", "lines": ["10 to 15 mL/kg", "Expected to raise factor activity by about 20% in an infant", "Smaller divided units exist for neonates"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed.",
            "Watch for circulatory overload (TACO) in kidney failure.",
        ],
        "hepatic": [
            "Do not give it to correct an abnormal INR before a procedure in a patient who is not bleeding.",
            "The INR overstates the risk of bleeding in liver disease.",
        ],
        "pregnancy": [
            "It is used in obstetric haemorrhage and DIC, with no specific restriction.",
        ],
        "lactation": ["There is no restriction"],
        "moa": "It replaces all the soluble clotting factors, including factors V and VIII, fibrinogen and natural anticoagulants. A dose of 10 to 15 mL/kg aims for at least 30% of normal factor levels.",
        "adverse": {
            "common": [
                "Allergic reactions cause urticaria and itching.",
                "Febrile non-haemolytic reactions may occur.",
            ],
            "serious": [
                "Transfusion-associated circulatory overload (TACO) can occur.",
                "Transfusion-related acute lung injury (TRALI) can occur.",
                "Anaphylaxis can occur, especially in IgA deficiency.",
                "Infection can be transmitted, though rarely.",
            ],
        },
        "interactions": [
            "Fluids that contain calcium, such as Ringer's lactate, may clot the citrated plasma in the line.",
            "In massive transfusion the citrate lowers ionised calcium.",
            "It does not reverse direct oral anticoagulants.",
        ],
        "contra": [
            "Do not use it only to replace volume.",
            "Do not use it to correct abnormal tests in a patient who is not bleeding and not having a procedure.",
            "Do not use it to reverse warfarin when PCC is available.",
            "Do not use it to reverse direct oral anticoagulants.",
        ],
        "cautions": [
            "It can overload the circulation in heart or kidney failure.",
            "Take care in IgA deficiency with anti-IgA antibodies.",
            "Thawing takes 20 to 30 minutes, so ask for it early in massive haemorrhage.",
        ],
        "boxed": [],
        "admin": [
            "It must be ABO compatible. Rh D need not match.",
            "Thaw it at 37 degrees. Give it soon after, or keep it refrigerated for up to 5 days.",
            "Use a standard blood giving set with a filter, and run only 0.9% saline in the line.",
            "The usual rate is about 10 to 20 mL/kg/h when bleeding is not brisk.",
        ],
        "monitor": [
            "Check PT, INR, aPTT and fibrinogen after each dose.",
            "Record temperature, pulse, blood pressure and breathing at the start, at 15 minutes and at the end.",
            "Follow oxygen saturation and fluid balance to detect TACO or TRALI.",
        ],
        "refs": ["r3a_nice_ng24", "r3a_cbs_guide", "d04_cbs_peds", "frontera2016"],
        "check": ["Indian FFP units are often about 200 to 250 mL. Confirm local unit volume", "Infusion rate is general transfusion teaching, not from the cited guidelines"],
    },

    # ------------------------------------------------------------------ cryoprecipitate
    "cryoprecipitate": {
        "summary": "Cryoprecipitate is the fibrinogen-rich part of plasma, made by thawing it slowly. It corrects a low fibrinogen in bleeding, including intracranial haemorrhage after thrombolysis, obstetric bleeding and massive transfusion.",
        "adult": [
            {"for": "Bleeding with fibrinogen below 1.5 g/L (below 2 g/L in obstetric or cardiac bleeding)", "routes": [
                {"route": "IV transfusion", "lines": ["2 pools (about 10 units) per transfusion", "Or about 1 unit per 10 kg as a first dose", "Recheck fibrinogen and repeat as needed"]},
            ]},
            {"for": "ICH after alteplase or tenecteplase", "routes": [
                {"route": "IV transfusion", "lines": ["10 units at once", "Give more if fibrinogen stays below 1.5 g/L", "Use tranexamic acid if cryoprecipitate is unavailable or contraindicated"]},
            ]},
        ],
        "paeds": [
            {"for": "Bleeding with low fibrinogen", "routes": [
                {"route": "IV transfusion", "lines": ["About 1 unit per 10 kg as a first dose, then by fibrinogen level"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, because the volume is small.",
        ],
        "hepatic": [
            "Do not give it to raise fibrinogen before a procedure in a patient who is not bleeding.",
        ],
        "pregnancy": [
            "It is a key treatment in obstetric haemorrhage. Aim for a fibrinogen above 2 g/L.",
        ],
        "lactation": ["There is no restriction"],
        "moa": "Each unit holds about 300 to 370 mg of fibrinogen in about 10 to 15 mL, with factor VIII, von Willebrand factor, factor XIII and fibronectin. Ten units give about 3 to 4 g of fibrinogen.",
        "adverse": {
            "common": [
                "Allergic and febrile reactions may occur.",
            ],
            "serious": [
                "TRALI and anaphylaxis are rare.",
                "Large doses can cause thrombosis.",
                "Infection can be transmitted, though rarely. Pools come from several donors.",
            ],
        },
        "interactions": [
            "Antifibrinolytics complement its effect, so watch for thrombosis.",
            "Fibrinogen concentrate is an alternative. Do not give both in full dose.",
            "Run only 0.9% saline in the same line.",
        ],
        "contra": [
            "Do not use it to raise fibrinogen in a patient who is not bleeding and is not having a high-risk procedure.",
            "Do not use it for factor VIII deficiency or von Willebrand disease when specific concentrates are available.",
        ],
        "cautions": [
            "Give ABO-compatible units where possible, especially in children.",
            "A pooled product exposes the patient to several donors.",
        ],
        "boxed": [],
        "admin": [
            "Thaw it and give it within 4 hours. Do not refrigerate it after thawing.",
            "Use a standard blood giving set with a filter.",
            "Infuse each pool over about 30 minutes.",
        ],
        "monitor": [
            "Check fibrinogen (Clauss) before and after each dose.",
            "Use viscoelastic tests where available.",
            "Record transfusion observations at the start, at 15 minutes and at the end.",
        ],
        "refs": ["r3a_nice_ng24", "r3a_cbs_guide", "frontera2016"],
        "check": ["Thrombolysis-related ICH dose is from the Neurocritical Care Society 2016 guideline as summarised elsewhere", "Paediatric dose uses the generic CBS rule. A paediatric guideline was not read", "Indian blood banks may issue single units. Confirm local pooling"],
    },

    # ------------------------------------------------------------------ platelets
    "platelet-transfusion": {
        "summary": "Platelets are pooled from whole blood or collected by apheresis. They prevent or treat bleeding when the count is low or platelets work poorly. Neurosurgery and intracranial bleeding need the highest threshold.",
        "adult": [
            {"for": "Thresholds for prophylactic transfusion", "routes": [
                {"route": "IV transfusion, one adult dose", "lines": ["Neurosurgery, ICH or severe TBI: keep above 100 x 10^9/L", "Lumbar puncture: 40 x 10^9/L; epidural insertion or removal: 80 x 10^9/L", "Major surgery: 50 x 10^9/L; central line: 20 x 10^9/L"]},
            ]},
            {"for": "Active bleeding or stable thrombocytopenia", "routes": [
                {"route": "IV transfusion", "lines": ["One adult dose (one apheresis or pooled unit), then recheck", "Each dose should raise the count by about 15 to 25 x 10^9/L", "Reversible marrow failure without bleeding: threshold 10 x 10^9/L"]},
            ]},
            {"for": "Antiplatelet-associated ICH", "routes": [
                {"route": "IV transfusion", "lines": ["Suggested only for spontaneous ICH on aspirin going for neurosurgery (Neurocritical Care Society 2026)", "Traumatic bleeding: no recommendation either way", "Routine transfusion in non-surgical ICH worsened outcome (PATCH)"]},
            ]},
        ],
        "paeds": [
            {"for": "Bleeding or procedure, infants and children", "routes": [
                {"route": "IV transfusion", "lines": ["5 to 10 mL/kg", "Expected rise in a term infant 50 to 100 x 10^9/L", "Neonatal thresholds: below 20 if stable, 50 if bleeding or for a procedure"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The platelet defect of uraemia responds poorly, so consider desmopressin and dialysis first.",
            "Watch for volume overload.",
        ],
        "hepatic": [
            "In portal hypertension the spleen traps platelets, so the count rises less.",
        ],
        "pregnancy": [
            "Give Rh D negative platelets to Rh D negative women of childbearing age, or give anti-D.",
        ],
        "lactation": ["There is no restriction"],
        "moa": "They replace working platelets, which form the primary haemostatic plug. They circulate for a few days. The count rises less in fever, sepsis, DIC, splenomegaly or when HLA antibodies are present.",
        "adverse": {
            "common": [
                "Febrile non-haemolytic reactions may occur.",
                "Allergic reactions cause urticaria and itching.",
            ],
            "serious": [
                "Bacterial sepsis can occur, because platelets are stored warm.",
                "TRALI and TACO can occur.",
                "Anaphylaxis can occur.",
                "HLA antibodies can make the patient refractory to platelets.",
            ],
        },
        "interactions": [
            "Ticagrelor that is still circulating inactivates transfused platelets.",
            "Within hours of the last dose of clopidogrel or prasugrel, platelets work less well.",
            "Run only 0.9% saline in the same line.",
        ],
        "contra": [
            "Do not give them in TTP unless bleeding is life-threatening.",
            "Do not give them in heparin-induced or immune thrombocytopenia without serious bleeding.",
            "Do not give routine prophylaxis in chronic marrow failure.",
            "Do not give them for the effect of antiplatelet drugs without severe bleeding or surgery.",
        ],
        "cautions": [
            "Use ABO-compatible platelets where possible.",
            "Match Rh D in girls and in women of childbearing age.",
            "Give irradiated products to patients at risk.",
        ],
        "boxed": [],
        "admin": [
            "Do not refrigerate them. Store them at 20 to 24 degrees with agitation.",
            "Give them through a fresh blood or platelet giving set over about 30 minutes.",
            "Check the count 10 to 60 minutes after transfusion.",
        ],
        "monitor": [
            "Check the platelet count 10 to 60 minutes after transfusion.",
            "Record temperature, pulse and blood pressure at the start, at 15 minutes and at the end.",
            "Look for signs of sepsis during the transfusion and soon after.",
        ],
        "refs": ["r3a_bsh_plt", "r3a_nice_ng24", "r3a_cbs_guide", "d04_cbs_peds", "frontera2016", "r3a_brilinta"],
        "check": ["PATCH trial result is general teaching. The trial was not read for this page", "In India, one random donor unit per 10 kg is common practice. Confirm local products", "Rh D advice is general transfusion teaching"],
    },
}
