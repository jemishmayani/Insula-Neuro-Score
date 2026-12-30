# -*- coding: utf-8 -*-
"""Batch d07: aminoglycosides, doxycycline, azithromycin, first-line TB drugs, antiparasitics, artesunate,
immunoglobulins, pyridostigmine, immunosuppressants and MS disease-modifying therapies.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d07_amikacin_uk": "Amikacin 250 mg/ml solution for injection/infusion SmPC, hameln pharma ltd, electronic Medicines Compendium, text revised 17 Jul 2025.",
    "d07_gentamicin_uk": "Gentamicin 40 mg/ml solution for injection or infusion SmPC, Wockhardt UK Ltd, electronic Medicines Compendium, text revised 2 Apr 2024.",
    "d07_ntep_stw": "Department of Health Research and Indian Council of Medical Research, Ministry of Health and Family Welfare, Government of India. Standard Treatment Workflow guidelines for drug-sensitive TB treatment as per NTEP. March 2022.",
    "d07_icmr_ptbm": "Indian Council of Medical Research and Department of Health Research, Ministry of Health and Family Welfare, Government of India. Standard Treatment Workflow for the management of paediatric tubercular meningitis. March 2022.",
    "d07_ntep_paed": "Central TB Division, Ministry of Health and Family Welfare, Government of India (National TB Elimination Programme). Paediatric TB Management Guideline 2022 (draft version dated 22 Aug 2022).",
    "d07_who_tb5": "World Health Organization. WHO operational handbook on tuberculosis. Module 5: management of tuberculosis in children and adolescents. Geneva: WHO; 2022 (section 5.2, treatment regimens and dosing for TB meningitis).",
    "d07_harvest": "Meya DB, Cresswell FV, Dai B, et al.; HARVEST Trial Team. Trial of high-dose oral rifampin in adults with tuberculous meningitis. N Engl J Med. 2025;393:2434-2446.",
    "d07_nvbdcp2013": "National Vector Borne Disease Control Programme, Directorate General of Health Services, Ministry of Health and Family Welfare, Government of India. National Drug Policy on Malaria 2013.",
    "d07_privigen_ema": "Privigen 100 mg/ml solution for infusion (human normal immunoglobulin) summary of product characteristics, CSL Behring GmbH. European Medicines Agency product information (authorisation renewed 28 Nov 2017; current version accessed Dec 2026).",
    "d07_vyvgart_sc": "Vyvgart 1000 mg solution for injection in pre-filled syringe (efgartigimod alfa) SmPC, argenx BV, electronic Medicines Compendium, text revised 15 Sep 2025.",
    "d07_avonex": "AVONEX 30 micrograms/0.5 ml solution for injection (interferon beta-1a) SmPC, Biogen Netherlands B.V., electronic Medicines Compendium, text revised 29 Apr 2026.",
    "d07_aubagio_ema": "Aubagio 7 mg and 14 mg film-coated tablets (teriflunomide) summary of product characteristics, Sanofi Winthrop Industrie. European Medicines Agency product information (current version accessed Dec 2026).",
}

_TB_STEROID = "Add dexamethasone 0.4 mg/kg/day IV in 3 to 4 doses while in hospital, then a tapering oral steroid for 8 to 12 weeks in all (ICMR, NTEP)"

DETAIL = {
    # ------------------------------------------------------------------ aminoglycosides
    "amikacin": {
        "summary": "Amikacin is an aminoglycoside antibiotic for serious Gram-negative infection, including Pseudomonas and Acinetobacter resistant to gentamicin. Neurosurgical units use it for Gram-negative meningitis and ventriculitis, sometimes with doses into the ventricle.",
        "adult": [
            {"for": "Serious Gram-negative infection", "routes": [
                {"route": "IV or IM", "lines": ["15 mg/kg once daily, or 7.5 mg/kg every 12 hours", "Maximum 1.5 g a day; usual course 7 to 10 days", "Use twice-daily dosing in endocarditis and febrile neutropenia"]},
            ]},
            {"for": "Gram-negative meningitis or ventriculitis", "routes": [
                {"route": "IV", "lines": ["15 mg/kg a day in 3 doses (every 8 hours), with peak and trough levels (Infectious Diseases Society of America 2017)"]},
                {"route": "Intraventricular (specialist)", "lines": ["Usually 30 mg once daily (range 5 to 50 mg), given with IV therapy", "Clamp the drain for 15 to 60 minutes after each dose", "Adjust dose and interval to CSF levels, ventricle size and drain output"]},
            ]},
            {"for": "Drug-resistant tuberculosis", "routes": [
                {"route": "IV or IM", "lines": ["Specialist regimens only; injectable agents are now rarely used in WHO and NTEP regimens"]},
            ]},
        ],
        "paeds": [
            {"for": "Serious infection, 4 weeks to 12 years", "routes": [
                {"route": "IV or IM", "lines": ["15 to 20 mg/kg a day, once daily or as 7.5 mg/kg every 12 hours", "Avoid once-daily dosing if creatinine clearance is below 20 mL/min/1.73 m2"]},
            ]},
            {"for": "Neonates", "routes": [
                {"route": "IV", "lines": ["Term: 10 mg/kg first dose, then 7.5 mg/kg every 12 hours", "Preterm: 7.5 mg/kg every 12 hours"]},
            ]},
            {"for": "Meningitis or ventriculitis, infants and children", "routes": [
                {"route": "IV", "lines": ["22.5 mg/kg a day in 3 doses (every 8 hours), with levels (Infectious Diseases Society of America 2017)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Give a normal first dose of 7.5 mg/kg, then cut maintenance doses in line with creatinine clearance.",
            "Lengthen the interval by the trough level. Avoid once-daily dosing below 20 mL/min.",
            "On haemodialysis 5 mg/kg after each session is a common regimen.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It crosses the placenta, and aminoglycosides have caused irreversible congenital deafness.",
            "Use it only for serious infection with no safer option, and tell the patient of the risk.",
        ],
        "lactation": [
            "It is not known whether it enters breast milk. The label advises stopping either breastfeeding or the drug.",
        ],
        "moa": "It binds the bacterial 30S ribosomal subunit, so mRNA is misread and bacteria die. Higher concentrations kill faster. Its side chain protects it from many enzymes that inactivate gentamicin and tobramycin.",
        "adverse": {
            "common": [
                "Creatinine may rise, and usually falls again on stopping.",
                "Tinnitus, high-frequency hearing loss, vertigo or unsteadiness may occur.",
                "A rash or pain at the injection site may occur.",
            ],
            "serious": [
                "The cochlea or vestibular system can be damaged permanently. High levels, long courses and the m.1555A>G mitochondrial variant raise the risk.",
                "Acute kidney injury can occur.",
                "Neuromuscular block and apnoea can occur, especially after anaesthesia or neuromuscular blockers.",
                "Some products contain a sulfite preservative, which can cause severe allergy or bronchospasm.",
                "Clostridioides difficile diarrhoea can follow.",
            ],
        },
        "interactions": [
            "Avoid it with vancomycin, colistin, polymyxin B, amphotericin B, ciclosporin, tacrolimus or cisplatin, which add to damage to the kidney and ear.",
            "Loop diuretics such as furosemide add to ototoxicity, especially when given IV quickly.",
            "Neuromuscular blockers and anaesthetics cause a prolonged block and respiratory depression with it.",
            "Cephalosporins add to nephrotoxicity.",
            "Penicillins inactivate it if they are mixed, so give them separately.",
            "Bisphosphonates add to hypocalcaemia.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to amikacin.",
            "Do not give it after a serious reaction to any aminoglycoside.",
            "Do not give products that contain sodium metabisulfite in sulfite allergy.",
        ],
        "cautions": [
            "It may worsen weakness in myasthenia gravis or parkinsonism.",
            "Choose another drug if the patient has the m.1555A>G variant or a family history of aminoglycoside deafness.",
            "Take care in older age, dehydration, kidney impairment and courses over 7 days.",
        ],
        "boxed": [
            "The US label warns of ototoxicity, nephrotoxicity and neuromuscular block with respiratory paralysis. Avoid other neurotoxic or nephrotoxic drugs and potent diuretics.",
        ],
        "admin": [
            "Dilute the IV dose in 100 to 200 mL of saline or 5% glucose, and infuse it over 30 to 60 minutes. In infants infuse it over 1 to 2 hours.",
            "The IM dose is the same as the IV dose.",
            "Never mix it in the same bag or line with a beta-lactam.",
            "For intraventricular use only a preservative-free product is allowed, given by a trained clinician.",
        ],
        "monitor": [
            "Check the trough before the next dose, and the peak where it is used. The US label advises against peaks above 35 mg/L and troughs above 10 mg/L.",
            "Check creatinine and urine output at least every 2 to 3 days.",
            "Check hearing and balance, with audiometry for courses beyond a week.",
            "Check CSF levels when it is given into the ventricle.",
        ],
        "refs": ["r3a_amikacin", "d07_amikacin_uk", "ab_idsa2017", "pi"],
        "check": ["Intraventricular dose (30 mg, range 5 to 50 mg) is from the IDSA dosing table as usually quoted. Confirm against the full guideline and local protocol"],
    },

    "gentamicin": {
        "summary": "Gentamicin is an aminoglycoside antibiotic for serious Gram-negative and staphylococcal infection, and works together with beta-lactams. It can damage the kidney, the ear and the neuromuscular junction, so watch levels and kidney function. Avoid it in myasthenia gravis.",
        "adult": [
            {"for": "Serious systemic infection", "routes": [
                {"route": "IV or IM, divided doses", "lines": ["3 to 5 mg/kg a day in 3 doses (every 8 hours)", "Reduce to 3 mg/kg a day as soon as the clinical picture allows", "Usual course 7 to 10 days"]},
                {"route": "IV, once daily (extended interval)", "lines": ["5 to 7 mg/kg once daily using a local nomogram based on levels"]},
            ]},
            {"for": "Gram-negative meningitis or ventriculitis", "routes": [
                {"route": "IV", "lines": ["5 mg/kg a day in 3 doses (every 8 hours) (Infectious Diseases Society of America 2017)"]},
                {"route": "Intraventricular (specialist)", "lines": ["4 to 8 mg once daily, with IV therapy; clamp the drain 15 to 60 minutes", "Adjust to CSF levels and drain output"]},
            ]},
        ],
        "paeds": [
            {"for": "Serious infection", "routes": [
                {"route": "IV or IM", "lines": ["1 year and over: 3 to 6 mg/kg a day, preferably as one dose", "Infants over 1 month: 4.5 to 7.5 mg/kg a day, preferably as one dose", "Neonates: 4 to 7 mg/kg once daily"]},
            ]},
            {"for": "Meningitis or ventriculitis, infants and children", "routes": [
                {"route": "IV", "lines": ["7.5 mg/kg a day in 3 doses (every 8 hours) (Infectious Diseases Society of America 2017)"]},
                {"route": "Intraventricular (specialist)", "lines": ["1 to 2 mg once daily"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Reduce the dose or lengthen the interval by creatinine clearance, as in the UK label table. For example, give 80 mg every 12 hours at 30 to 70 mL/min.",
            "As a shortcut, the US label takes the interval in hours as about serum creatinine (mg/dL) x 8.",
            "On haemodialysis give a dose after each session, guided by levels.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It crosses the placenta and can damage the fetal ear and kidney.",
            "Use it only for life-threatening infection. Monitor levels in the mother, and check the baby's hearing.",
        ],
        "lactation": [
            "It passes into milk, but infant levels are usually low.",
            "Watch the baby for diarrhoea, thrush and bloody stools.",
        ],
        "moa": "It binds the 30S ribosomal subunit, so bacteria make faulty proteins. It kills Gram-negative bacilli quickly, and faster at higher concentrations. It keeps working after the level falls, which supports once-daily dosing.",
        "adverse": {
            "common": [
                "Creatinine may rise.",
                "Tinnitus, dizziness and vertigo may occur.",
                "Numbness, tingling and muscle twitching may occur.",
            ],
            "serious": [
                "Hearing or balance can be lost permanently. The risk is higher with the m.1555A>G variant.",
                "Acute kidney injury can occur.",
                "Neuromuscular block and respiratory paralysis can occur, and myasthenia gravis can worsen.",
                "Seizures are rare.",
                "Clostridioides difficile colitis can follow. Stevens-Johnson syndrome is rare.",
            ],
        },
        "interactions": [
            "Loop diuretics (furosemide and etacrynic acid) add to ototoxicity.",
            "Amphotericin B, cisplatin, ciclosporin, vancomycin and cephalosporins add to nephrotoxicity.",
            "Neuromuscular blockers and botulinum toxin cause a deeper and longer block with it.",
            "It opposes the effect of neostigmine and pyridostigmine.",
            "In neonates indometacin raises its level.",
            "Do not mix it with beta-lactams or heparin in the same syringe or bag.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to gentamicin.",
            "The UK label contraindicates it in myasthenia gravis. The US label lists this as a caution.",
        ],
        "cautions": [
            "Take care in parkinsonism and other causes of muscle weakness.",
            "Take care in older age and dehydration. In obesity calculate the dose on adjusted weight and check levels.",
            "Take care if the patient has the m.1555A>G variant or a family history of aminoglycoside deafness.",
        ],
        "boxed": [
            "The US label warns of nephrotoxicity, irreversible ototoxicity and other neurotoxicity. Monitor levels, and avoid potent diuretics and other nephrotoxic drugs.",
        ],
        "admin": [
            "Inject it IV over at least 3 minutes, or infuse it in up to 100 mL of saline or 5% glucose.",
            "IM and IV doses are the same.",
            "For intraventricular use only a preservative-free product is allowed.",
        ],
        "monitor": [
            "Check the peak 1 hour after a dose. It should be below 10 mg/L (UK label).",
            "The trough should be below 2 mg/L with divided dosing, and below 1 mg/L with once-daily dosing.",
            "Check creatinine and urine output.",
            "Check hearing and balance before, during and after treatment.",
        ],
        "refs": ["r3a_gentamicin", "d07_gentamicin_uk", "ab_idsa2017", "pi"],
        "check": ["Once-daily 5 to 7 mg/kg dosing follows local nomograms rather than the cited labels", "Intraventricular doses (4 to 8 mg adults, 1 to 2 mg children) are as usually quoted from the IDSA table. Confirm against the full guideline"],
    },

    # ------------------------------------------------------------------ doxycycline, azithromycin
    "doxycycline": {
        "summary": "Doxycycline is a tetracycline antibiotic and the first-line treatment in India for scrub typhus and other rickettsial infections, including meningoencephalitis. Start it on suspicion. Do not wait for test results.",
        "adult": [
            {"for": "Scrub typhus or other rickettsial disease, uncomplicated", "routes": [
                {"route": "Oral", "lines": ["100 mg twice daily for 7 days (adults over 45 kg)"]},
            ]},
            {"for": "Severe disease, including meningoencephalitis", "routes": [
                {"route": "IV, then oral", "lines": ["100 mg IV every 12 hours, then oral to complete 7 to 15 days", "If IV doxycycline is unavailable, give oral or nasogastric doxycycline, or IV azithromycin", "Alternative: chloramphenicol 50 to 100 mg/kg a day IV in 4 doses (DHR-ICMR)"]},
            ]},
            {"for": "Other infections (label)", "routes": [
                {"route": "Oral", "lines": ["200 mg on day 1 (100 mg every 12 hours), then 100 mg daily", "Use 100 mg every 12 hours throughout for severe infection"]},
            ]},
        ],
        "paeds": [
            {"for": "Rickettsial disease, children under 45 kg", "routes": [
                {"route": "Oral or IV", "lines": ["4.5 mg/kg a day in 2 doses (DHR-ICMR)", "Over 45 kg: adult dose", "Short courses are accepted at any age for suspected rickettsial disease"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "Use it with care in liver disease or with other drugs that harm the liver.",
        ],
        "pregnancy": [
            "DHR-ICMR lists it as contraindicated, so use azithromycin.",
            "Tetracyclines given after mid-pregnancy can stain the baby's teeth.",
        ],
        "lactation": [
            "Small amounts enter milk. A short course is unlikely to harm the infant, but avoid long courses.",
        ],
        "moa": "It binds the 30S ribosomal subunit and stops aminoacyl-tRNA attaching, which stops bacterial protein synthesis. It is fat-soluble and reaches organisms inside cells, such as Orientia and Rickettsia.",
        "adverse": {
            "common": [
                "Nausea, vomiting and upper abdominal pain are common.",
                "It irritates the oesophagus if swallowed lying down or with little water.",
                "The skin burns easily in the sun, and a rash may appear.",
            ],
            "serious": [
                "Idiopathic intracranial hypertension causes headache, blurred vision and papilloedema.",
                "The oesophagus can ulcerate.",
                "Severe skin reactions include Stevens-Johnson syndrome and DRESS.",
                "Clostridioides difficile diarrhoea can follow.",
                "Repeated courses before age 8 can discolour teeth permanently.",
            ],
        },
        "interactions": [
            "Antacids, calcium, magnesium, iron, zinc and bismuth reduce its absorption, so separate them by 2 to 3 hours.",
            "Carbamazepine, phenytoin and barbiturates shorten its half-life.",
            "The effect of warfarin may rise, so check the INR.",
            "Avoid isotretinoin and other retinoids, because of intracranial hypertension.",
            "It may blunt the killing effect of penicillins.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to any tetracycline.",
            "DHR-ICMR lists pregnancy as a contraindication.",
        ],
        "cautions": [
            "Take care with long or repeated courses in children under 8.",
            "Avoid strong sun.",
            "Take care in liver disease.",
        ],
        "boxed": [],
        "admin": [
            "Swallow it with a full glass of water, sitting up, and not at bedtime. Food reduces nausea.",
            "Infuse the IV form slowly, as the product label directs, and protect it from light.",
            "In an unconscious patient it can be crushed and given by nasogastric tube.",
        ],
        "monitor": [
            "Fever should settle within about 48 hours. If it does not, reconsider the diagnosis.",
            "Ask about headache or visual symptoms, which suggest intracranial hypertension.",
            "Check liver tests in severe disease.",
        ],
        "refs": ["r3a_icmr_rick", "r3a_doryx", "pi"],
        "check": ["DHR-ICMR describes IV doxycycline over about 30 minutes. Most product labels advise a slower infusion. Follow the product in use", "Nasogastric use and short-course safety in young children rest on general teaching"],
    },

    "azithromycin": {
        "summary": "Azithromycin is a macrolide antibiotic with a very long half-life in tissue. It treats community-acquired pneumonia, and is the choice for scrub typhus in pregnancy and young children. It can worsen myasthenia gravis and prolong the QT interval.",
        "adult": [
            {"for": "Scrub typhus or other rickettsial disease", "routes": [
                {"route": "Oral", "lines": ["500 mg once daily for 5 days (DHR-ICMR)"]},
                {"route": "IV, severe disease", "lines": ["500 mg in 250 mL saline over 1 hour once daily for 1 to 2 days, then oral to complete 5 days"]},
            ]},
            {"for": "Community-acquired pneumonia", "routes": [
                {"route": "IV, then oral", "lines": ["500 mg IV once daily for at least 2 days, then 500 mg orally daily to complete 7 to 10 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Rickettsial disease", "routes": [
                {"route": "Oral", "lines": ["10 mg/kg once daily for 5 days (DHR-ICMR); maximum 500 mg a dose"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Use it with care if GFR is below 10 mL/min.",
        ],
        "hepatic": [
            "Avoid it in severe liver disease, and stop it if hepatitis develops.",
        ],
        "pregnancy": [
            "It is the preferred drug for rickettsial disease in pregnancy (DHR-ICMR).",
            "It is widely used in pregnancy without a clear signal of harm.",
        ],
        "lactation": [
            "Small amounts enter milk. Watch the infant for diarrhoea, thrush and vomiting.",
        ],
        "moa": "It binds the 50S ribosomal subunit and blocks translocation, which stops bacterial protein synthesis. It concentrates in cells and tissues and is released slowly, so short courses work.",
        "adverse": {
            "common": [
                "Nausea, diarrhoea and abdominal pain are common.",
                "The IV site may be painful and inflamed.",
                "Headache and dizziness may occur.",
            ],
            "serious": [
                "QT prolongation and torsades de pointes can occur.",
                "Hepatitis and cholestatic jaundice can occur.",
                "Severe skin reactions include Stevens-Johnson syndrome, TEN and DRESS.",
                "Myasthenia gravis can worsen or show itself for the first time.",
                "Clostridioides difficile diarrhoea can follow. Young infants can develop pyloric stenosis.",
            ],
        },
        "interactions": [
            "Other drugs that prolong the QT interval (haloperidol, ondansetron, quinolones and amiodarone) add to the risk.",
            "With warfarin the INR may rise.",
            "Digoxin and colchicine levels may rise.",
            "Take oral azithromycin apart from antacids with aluminium or magnesium.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to azithromycin, erythromycin or any macrolide.",
            "Do not give it if azithromycin has caused cholestatic jaundice or liver dysfunction before.",
        ],
        "cautions": [
            "In a myasthenic crisis avoid it where there is an alternative.",
            "Take care in long QT, low potassium or magnesium, and bradycardia.",
            "Take care in liver disease.",
        ],
        "boxed": [],
        "admin": [
            "For IV use dilute it to 1 mg/mL and give it over 3 hours, or to 2 mg/mL and give it over 1 hour.",
            "Never give it as an IV bolus or IM.",
            "Give the oral form with or without food.",
        ],
        "monitor": [
            "Record an ECG when there are risk factors for QT prolongation.",
            "In myasthenia gravis check limb and bulbar strength.",
            "Check liver tests if symptoms develop.",
        ],
        "refs": ["r3a_icmr_rick", "r3a_azithro_iv", "pi"],
        "check": ["Breastfeeding advice rests on general teaching"],
    },

    # ------------------------------------------------------------------ TB drugs
    "isoniazid": {
        "summary": "Isoniazid is a first-line TB drug that kills bacilli and enters the CSF well, so it is central to treating tuberculous meningitis. Always give it with other TB drugs, and give pyridoxine to prevent neuropathy.",
        "adult": [
            {"for": "Tuberculosis, all forms", "routes": [
                {"route": "Oral, daily", "lines": ["5 mg/kg (range 4 to 6) once daily; maximum 300 mg (WHO, NTEP)", "India: 4-drug FDC tablets (H 75, R 150, Z 400, E 275 mg) by weight band", "FDC tablets: 25 to 34 kg 2; 35 to 49 kg 3; 50 to 64 kg 4; 65 to 75 kg 5; over 75 kg 6"]},
            ]},
            {"for": "Tuberculous meningitis", "routes": [
                {"route": "WHO and ATS/CDC/IDSA", "lines": ["2 months of HRZE, then HR for 10 months (12 months in all); ATS allows 9 to 12 months"]},
                {"route": "India, national tuberculosis workflow 2022", "lines": ["2 months of HRZE, then HRE for at least 10 months, using FDCs by weight band"]},
                {"route": "India, ICMR adult national tuberculous meningitis workflow 2022", "lines": ["2 months of HRZE (or HRZS), then HRZ for at least 10 months; ethambutol is dropped for toxicity"]},
                {"route": "Corticosteroids", "lines": [_TB_STEROID, "WHO: dexamethasone or prednisolone tapered over 6 to 8 weeks"]},
            ]},
            {"for": "TB preventive treatment", "routes": [
                {"route": "Oral", "lines": ["300 mg (5 mg/kg) daily for 6 months (6H)"]},
            ]},
        ],
        "paeds": [
            {"for": "Tuberculosis, including the 12-month TBM regimen", "routes": [
                {"route": "Oral, daily", "lines": ["10 mg/kg (range 7 to 15) once daily; maximum 300 mg (WHO, NTEP)", "India: dispersible FDC HRZ 50/75/150 mg with ethambutol 100 mg by weight band", "TBM in India: 2HRZE then 10HRE; prednisolone 2 mg/kg/day for 4 weeks, then taper over 4 weeks"]},
            ]},
            {"for": "Tuberculous meningitis, short intensive regimen (WHO 2022)", "routes": [
                {"route": "Oral, daily for 6 months", "lines": ["About 20 mg/kg (15 to 20); maximum 400 mg, with high-dose rifampicin, pyrazinamide and ethionamide", "Not for children with HIV or with suspected drug resistance"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed.",
            "On haemodialysis give it after the session.",
            "Give pyridoxine, because kidney failure raises the risk of neuropathy.",
        ],
        "hepatic": [
            "Avoid it in acute liver disease.",
            "In stable chronic liver disease use it with frequent liver tests, or choose a regimen with fewer drugs that harm the liver.",
            "Stop it if ALT is above 3 times normal with symptoms or jaundice, or above 5 times without symptoms.",
        ],
        "pregnancy": [
            "It is safe and recommended. Give pyridoxine with it.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. Give the mother pyridoxine, and watch the infant for jaundice.",
        ],
        "moa": "It is a prodrug that mycobacterial KatG activates. The active form blocks InhA and stops mycolic acid synthesis, which kills actively dividing bacilli. The body clears it by acetylation, at a speed that depends on genotype.",
        "adverse": {
            "common": [
                "Transaminases often rise without symptoms.",
                "Hands and feet may tingle or feel numb.",
                "Nausea and discomfort in the upper abdomen may occur.",
                "A rash or acne may appear.",
            ],
            "serious": [
                "Hepatitis can occur and is sometimes fatal. The risk is higher with age, alcohol, slow acetylation, HIV and malnutrition.",
                "Peripheral neuropathy can occur.",
                "Seizures can occur, especially in overdose. Treat them with pyridoxine.",
                "Optic neuritis is rare. Drug-induced lupus can occur.",
                "Severe skin reactions include Stevens-Johnson syndrome, TEN and DRESS.",
            ],
        },
        "interactions": [
            "It slows phenytoin metabolism, so phenytoin becomes toxic.",
            "Carbamazepine levels can rise markedly, so monitor and reduce it.",
            "With valproate liver injury is more likely, so monitor liver tests.",
            "Rifampicin adds to liver injury.",
            "Disulfiram with it can change behaviour and coordination.",
            "Levels of azole antifungals fall.",
            "Regular high doses of paracetamol are more toxic to the liver.",
            "Foods rich in tyramine and histamine can cause flushing, headache and palpitations.",
        ],
        "contra": [
            "Do not give it if isoniazid has injured the liver before.",
            "Do not give it in acute liver disease.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in alcohol misuse, HIV, diabetes, malnutrition and kidney failure.",
            "In epilepsy it interacts strongly with phenytoin and carbamazepine.",
            "Take care in older age.",
        ],
        "boxed": [
            "The US label warns of severe and sometimes fatal hepatitis. The risk rises with age and daily alcohol use.",
        ],
        "admin": [
            "Give it on an empty stomach, 1 hour before or 2 hours after food, at the same time each day.",
            "Give pyridoxine 10 mg daily (NTEP).",
            "In an unconscious patient crush the fixed-dose combination (FDC) and give it by nasogastric tube.",
        ],
        "monitor": [
            "Check liver tests at baseline and whenever symptoms occur, and regularly in high-risk patients.",
            "Ask about symptoms of neuropathy.",
            "Check antiseizure medicine levels.",
            "Check weight each month to adjust the FDC band.",
        ],
        "refs": ["r3n_isoniazid", "r3n_ats_tb2016", "r3n_who_tb4", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "d07_icmr_ptbm", "r3n_icmr_tbm", "pi"],
        "check": ["The WHO module 4 chapter gives no separate adult TBM duration. The 12-month figure follows older WHO advice and ATS", "Nasogastric administration of crushed FDCs is general teaching", "The UK SmPC allows up to 10 mg/kg in early TBM. WHO and NTEP use standard doses in adults"],
    },

    "rifampicin": {
        "summary": "Rifampicin kills TB bacilli and is the core of every first-line TB regimen, including for tuberculous meningitis. It is a strong enzyme inducer, so check every other drug the patient takes, including antiseizure medicines, steroids, nimodipine and anticoagulants.",
        "adult": [
            {"for": "Tuberculosis, including tuberculous meningitis", "routes": [
                {"route": "Oral, daily", "lines": ["10 mg/kg (range 8 to 12) once daily; maximum 600 mg (WHO, NTEP)", "Label: 450 mg if under 50 kg; 600 mg if 50 kg or more", "India: given within HRZE and HRE FDCs by weight band", "TBM regimens and durations: see isoniazid"]},
                {"route": "High-dose rifampicin in TBM", "lines": ["Not recommended routinely: HARVEST (2025) found no survival benefit with 35 mg/kg and more liver injury"]},
                {"route": "IV (where available)", "lines": ["Same dose as oral, as an infusion over 2 to 3 hours, for patients who cannot take oral drugs"]},
            ]},
            {"for": "Meningococcal prophylaxis in contacts", "routes": [
                {"route": "Oral", "lines": ["600 mg every 12 hours for 2 days"]},
            ]},
            {"for": "Serious staphylococcal infection", "routes": [
                {"route": "Oral or IV", "lines": ["600 to 1200 mg a day in 2 to 4 doses, always with another active antibiotic"]},
            ]},
        ],
        "paeds": [
            {"for": "Tuberculosis, including the 12-month TBM regimen", "routes": [
                {"route": "Oral, daily", "lines": ["15 mg/kg (range 10 to 20) once daily; maximum 600 mg (WHO, NTEP)"]},
            ]},
            {"for": "Tuberculous meningitis, short intensive regimen (WHO 2022)", "routes": [
                {"route": "Oral, daily for 6 months", "lines": ["About 20 mg/kg (22.5 to 30 mg/kg when using HR 50/75 mg tablets); maximum 600 mg"]},
            ]},
            {"for": "Meningococcal prophylaxis", "routes": [
                {"route": "Oral", "lines": ["Under 1 month: 5 mg/kg every 12 hours for 2 days", "1 month and over: 10 mg/kg (maximum 600 mg) every 12 hours for 2 days"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "It is contraindicated in jaundice.",
            "In other liver impairment give no more than 8 mg/kg a day, and check liver tests often.",
        ],
        "pregnancy": [
            "Use it as part of standard TB treatment.",
            "If it is given in the last weeks, give vitamin K to the mother and newborn to prevent bleeding.",
        ],
        "lactation": [
            "Small amounts enter milk, and it is compatible with breastfeeding.",
        ],
        "moa": "It blocks the beta subunit of bacterial DNA-dependent RNA polymerase, which stops transcription. It kills both active and semi-dormant bacilli. It strongly induces CYP3A4, other CYP enzymes, UGT and P-glycoprotein.",
        "adverse": {
            "common": [
                "Urine, sweat, tears and sputum turn orange-red, and soft contact lenses stain.",
                "Nausea, poor appetite and abdominal pain may occur.",
                "Flushing, itching and rash may occur.",
                "Bilirubin or liver enzymes may rise for a time.",
            ],
            "serious": [
                "Hepatitis can occur and has been fatal.",
                "Thrombocytopenia and purpura can occur, mainly with intermittent dosing.",
                "Intermittent dosing can also cause a flu-like syndrome, haemolysis, kidney injury or anaphylaxis.",
                "Severe skin reactions include DRESS, Stevens-Johnson syndrome and TEN.",
                "Thrombotic microangiopathy, and bleeding from low vitamin K, can occur.",
            ],
        },
        "interactions": [
            "Phenytoin, carbamazepine, lamotrigine and valproate levels fall.",
            "Dexamethasone and prednisolone levels fall, so consider higher steroid doses in TBM.",
            "The nimodipine level falls sharply, so avoid them together.",
            "Warfarin and direct oral anticoagulants lose their effect. Avoid DOACs.",
            "Hormonal contraceptives fail, so use non-hormonal methods.",
            "Ciclosporin, tacrolimus, azole and methadone levels fall.",
            "Many antiretrovirals are weakened or contraindicated.",
            "Isoniazid and pyrazinamide add to liver injury.",
        ],
        "contra": [
            "Do not give it in jaundice.",
            "Do not give it after hypersensitivity to a rifamycin.",
            "Do not give it with saquinavir and ritonavir, or with the other antivirals that the label lists.",
        ],
        "cautions": [
            "Take care in liver disease, alcohol misuse and older age.",
            "Early in treatment TBM can worsen paradoxically, with new tuberculomas or hydrocephalus. This is not drug failure.",
            "Enzyme induction lasts about 2 weeks after stopping.",
        ],
        "boxed": [],
        "admin": [
            "Give it on an empty stomach, at least 30 minutes before or 2 hours after food.",
            "Give antacids at least 1 hour after the dose.",
            "Warn the patient about orange body fluids.",
        ],
        "monitor": [
            "Check liver tests at baseline and when symptoms appear.",
            "Check the full blood count.",
            "At every new prescription review all medicines for interactions.",
            "Check antiseizure medicine levels.",
        ],
        "refs": ["r3n_rifadin", "r3n_ats_tb2016", "r3n_who_tb4", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "d07_harvest", "ismp_lasa", "pi"],
        "check": ["IV rifampicin is not widely stocked in India. Confirm local availability", "The nimodipine and DOAC interactions are from those drugs' labels, not the rifampicin label cited", "Steroid dose increase with rifampicin is general teaching. No fixed adjustment is given"],
    },

    "pyrazinamide": {
        "summary": "Pyrazinamide is a first-line TB drug that kills semi-dormant bacilli in acidic sites, which allows shorter regimens. Every TB meningitis regimen uses it in the intensive phase. Indian guidance differs on whether to continue it beyond 2 months.",
        "adult": [
            {"for": "Tuberculosis, intensive phase", "routes": [
                {"route": "Oral, daily", "lines": ["25 mg/kg (range 20 to 30) once daily for 2 months; maximum 2 g (WHO, NTEP)", "India: given within the HRZE FDC (Z 400 mg per tablet) by weight band", "ATS by weight: 40 to 55 kg 1000 mg; 56 to 75 kg 1500 mg; 76 to 90 kg 2000 mg"]},
            ]},
            {"for": "Tuberculous meningitis", "routes": [
                {"route": "Oral", "lines": ["WHO, ATS and NTEP STW: first 2 months only", "ICMR adult national tuberculous meningitis workflow 2022: continue with HR for at least 10 more months"]},
            ]},
        ],
        "paeds": [
            {"for": "Tuberculosis, including the 12-month TBM regimen", "routes": [
                {"route": "Oral, daily", "lines": ["35 mg/kg (range 30 to 40) once daily; maximum 2 g (WHO, NTEP)"]},
            ]},
            {"for": "Tuberculous meningitis, short intensive regimen (WHO 2022)", "routes": [
                {"route": "Oral, daily for 6 months", "lines": ["40 mg/kg; maximum 2 g"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Creatinine clearance below 30 mL/min or haemodialysis: 25 to 35 mg/kg three times a week, after dialysis (ATS)"],
        "hepatic": [
            "It is contraindicated in severe liver impairment or recent hepatitis.",
            "It is often left out of regimens in chronic liver disease.",
        ],
        "pregnancy": [
            "WHO and NTEP regimens use it in pregnancy. US guidance is more cautious, because data are limited.",
        ],
        "lactation": [
            "The UK label lists breastfeeding as a contraindication. WHO regards first-line TB drugs as compatible with breastfeeding.",
        ],
        "moa": "It is a prodrug that the bacillus converts to pyrazinoic acid. In an acidic environment this disrupts membrane energy and other targets. It kills semi-dormant organisms that other drugs miss.",
        "adverse": {
            "common": [
                "Joints may hurt.",
                "Uric acid rises.",
                "Nausea and poor appetite may occur.",
                "A rash and sensitivity to sunlight may occur.",
            ],
            "serious": [
                "Liver toxicity is the main risk and depends on the dose.",
                "Acute gout can occur.",
                "Severe hypersensitivity is rare.",
            ],
        },
        "interactions": [
            "Isoniazid and rifampicin add to liver injury.",
            "It opposes the uric acid lowering effect of probenecid and sulfinpyrazone.",
            "With antidiabetic drugs check glucose more often.",
            "Avoid alcohol.",
        ],
        "contra": [
            "Do not give it in severe liver impairment or acute liver disease, or within 6 months of hepatitis.",
            "Do not give it in acute porphyria.",
            "Do not give it in acute gout or marked hyperuricaemia.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in diabetes.",
            "Take care in a patient with a history of gout.",
            "Take care in kidney impairment.",
        ],
        "boxed": [],
        "admin": [
            "Give it once daily, with or without food.",
            "In India it is part of the fixed-dose combination of the intensive phase.",
        ],
        "monitor": [
            "Check liver tests at baseline and when symptoms appear, and every 2 to 4 weeks in high-risk patients.",
            "Check uric acid if joint pain develops.",
            "Check glucose in diabetes.",
        ],
        "refs": ["r3n_pyrazinamide", "r3n_ats_tb2016", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "r3n_icmr_tbm", "pi"],
        "check": ["WHO view on breastfeeding is general teaching. Not from a cited document"],
    },

    "ethambutol": {
        "summary": "Ethambutol is a first-line TB drug that protects the other drugs from resistance. Its main risk is optic neuropathy, which is hard to detect in unconscious patients with TB meningitis and in young children.",
        "adult": [
            {"for": "Tuberculosis", "routes": [
                {"route": "Oral, daily", "lines": ["15 mg/kg (range 12 to 18) once daily (NTEP); maximum 1.6 g (ATS weight bands)", "India: in HRZE and HRE FDCs (E 275 mg per tablet) by weight band", "ATS by weight: 40 to 55 kg 800 mg; 56 to 75 kg 1200 mg; 76 to 90 kg 1600 mg"]},
            ]},
            {"for": "Tuberculous meningitis", "routes": [
                {"route": "Oral", "lines": ["WHO and ATS: first 2 months only", "national tuberculosis workflow 2022: continued as HRE for at least 10 months", "ICMR adult national tuberculous meningitis workflow 2022: dropped after 2 months because of toxicity"]},
            ]},
        ],
        "paeds": [
            {"for": "Tuberculosis, including the 12-month TBM regimen", "routes": [
                {"route": "Oral, daily", "lines": ["20 mg/kg (range 15 to 25) once daily; maximum 1.5 g (NTEP)", "India: 100 mg tablets alongside the dispersible paediatric FDC"]},
            ]},
            {"for": "Tuberculous meningitis, short intensive regimen (WHO 2022)", "routes": [
                {"route": "Oral", "lines": ["Not used: ethionamide 20 mg/kg (maximum 750 mg) replaces it, as it enters the CSF better"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The kidney clears it, so toxicity is more likely in impairment.",
            "Creatinine clearance below 30 mL/min or haemodialysis: 15 to 25 mg/kg three times a week, after dialysis (ATS)",
        ],
        "hepatic": [
            "No dose change is needed. It is useful in regimens for patients with liver disease.",
        ],
        "pregnancy": ["It is safe in pregnancy"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "It inhibits mycobacterial arabinosyl transferases and so blocks arabinogalactan synthesis in the cell wall. It mainly stops bacilli growing. It enters CSF only when the meninges are inflamed.",
        "adverse": {
            "common": [
                "Nausea and abdominal pain may occur.",
                "Uric acid may rise.",
                "Headache and dizziness may occur.",
            ],
            "serious": [
                "Optic neuropathy causes blurred vision, a central scotoma and loss of red-green colour vision. It depends on dose and duration.",
                "Peripheral neuropathy can occur.",
                "Hypersensitivity and rash can occur. Thrombocytopenia is rare.",
            ],
        },
        "interactions": [
            "Aluminium hydroxide antacids reduce its absorption, so separate the doses.",
        ],
        "contra": [
            "Do not give it in existing optic neuritis, unless the benefit clearly outweighs the risk.",
            "Do not give it to a patient who cannot report a change in vision, unless the benefit clearly outweighs the risk.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in kidney impairment.",
            "Take care in young children and unconscious patients.",
            "Take care in diabetic or other existing eye disease.",
        ],
        "boxed": [],
        "admin": [
            "Give it once daily, with food if it upsets the stomach.",
            "Tell patients to stop it and report at once if their vision changes.",
        ],
        "monitor": [
            "At baseline check acuity, colour vision (Ishihara), fields and fundi, one eye at a time.",
            "Ask about vision at every visit. At higher doses or in kidney impairment repeat the tests every month.",
            "Check kidney function.",
        ],
        "refs": ["r3n_ethambutol", "r3n_ats_tb2016", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "r3n_icmr_tbm", "pi"],
        "check": ["Monthly eye checks at higher doses or in kidney impairment is general teaching"],
    },

    # ------------------------------------------------------------------ antiparasitics
    "albendazole": {
        "summary": "Albendazole is an anthelmintic for viable parenchymal neurocysticercosis, given with corticosteroids, and for hydatid disease. Never start it before raised intracranial pressure is controlled.",
        "adult": [
            {"for": "Neurocysticercosis, 1 or 2 viable parenchymal cysts", "routes": [
                {"route": "Oral", "lines": ["15 mg/kg a day in 2 doses with food, for 10 to 14 days; maximum 1200 mg a day (Infectious Diseases Society of America 2017)", "US label: 400 mg twice daily (60 kg and over) for 8 to 30 days", "Start corticosteroids before the first dose"]},
            ]},
            {"for": "Neurocysticercosis, more than 2 viable cysts", "routes": [
                {"route": "Oral", "lines": ["Albendazole 15 mg/kg a day (maximum 1200 mg a day) plus praziquantel 50 mg/kg a day for 10 to 14 days"]},
            ]},
            {"for": "Subarachnoid or ventricular neurocysticercosis", "routes": [
                {"route": "Oral", "lines": ["Specialist only: longer courses, often with neuroendoscopic removal or CSF diversion"]},
            ]},
            {"for": "Cystic hydatid disease", "routes": [
                {"route": "Oral", "lines": ["400 mg twice daily (15 mg/kg a day if under 60 kg) for 28 days, then 14 days off; up to 3 cycles"]},
            ]},
        ],
        "paeds": [
            {"for": "Neurocysticercosis", "routes": [
                {"route": "Oral", "lines": ["15 mg/kg a day in 2 doses with food for 10 to 14 days; maximum 800 mg a day (label) or 1200 mg (Infectious Diseases Society of America)", "Give with corticosteroids, as in adults"]},
            ]},
            {"for": "Intestinal worms (deworming)", "routes": [
                {"route": "Oral, single dose", "lines": ["1 to 2 years: 200 mg; 2 years and over: 400 mg (India's National Deworming Day)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is described.",
        ],
        "hepatic": [
            "Levels are higher and liver toxicity is more likely. Check liver tests closely, and stop it if enzymes rise markedly.",
        ],
        "pregnancy": [
            "Avoid it, because it causes malformations in animals.",
            "Do a pregnancy test before treatment, and use effective contraception during and after it.",
        ],
        "lactation": [
            "Small amounts enter milk. A single deworming dose is acceptable, and longer courses need a specialist's judgement.",
        ],
        "moa": "It binds parasite beta-tubulin and blocks the assembly of microtubules, so the parasite cannot take up glucose and dies. Its active metabolite, albendazole sulfoxide, reaches the brain and cysts.",
        "adverse": {
            "common": [
                "Headache and dizziness are common, often from inflammation around the cysts.",
                "Abdominal pain and nausea may occur.",
                "Liver enzymes may rise.",
                "Hair may thin with long courses and grows back.",
            ],
            "serious": [
                "As cysts die, seizures, raised intracranial pressure or a new deficit can occur.",
                "Bone marrow suppression (agranulocytosis and pancytopenia) can occur and has been fatal.",
                "Hepatitis can occur.",
                "The retina can be damaged when it holds cysts.",
                "Severe skin reactions are rare.",
            ],
        },
        "interactions": [
            "Dexamethasone raises albendazole sulfoxide levels by about 56%.",
            "Praziquantel raises exposure to the sulfoxide by about 50%.",
            "Cimetidine raises levels in bile and cyst fluid.",
            "Carbamazepine, phenytoin and phenobarbital may lower its level.",
            "Check theophylline levels.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to a benzimidazole.",
            "Do not give it for neurocysticercosis with untreated hydrocephalus or diffuse cerebral oedema (Infectious Diseases Society of America).",
        ],
        "cautions": [
            "Take care in liver disease.",
            "Take care when blood counts are low.",
            "Examine the fundi first. Cysts in the eye need surgery.",
        ],
        "boxed": [],
        "admin": [
            "Take it with a fatty meal, which improves absorption.",
            "Tablets may be crushed or chewed for children.",
            "Continue the antiseizure medicine throughout.",
        ],
        "monitor": [
            "Examine the fundi before treatment.",
            "Check the full blood count and liver tests at the start, and every 2 weeks on long courses.",
            "Follow neurological status and seizures during treatment.",
            "Repeat the MRI at about 6 months to judge whether the cysts have resolved.",
        ],
        "refs": ["r3n_albenza", "r3n_idsa_ncc", "pi"],
        "check": ["Deworming doses follow India's National Deworming Day practice, not a cited source", "Contraception duration after the last dose varies between label versions. Check the current label", "Repeat MRI at about 6 months is general teaching"],
    },

    "praziquantel": {
        "summary": "Praziquantel treats schistosomiasis and liver flukes. It is used off-label with albendazole in neurocysticercosis with more than 2 viable cysts. Rifampicin and other enzyme inducers can make it ineffective.",
        "adult": [
            {"for": "Neurocysticercosis, more than 2 viable parenchymal cysts", "routes": [
                {"route": "Oral", "lines": ["50 mg/kg a day in 3 doses with albendazole 15 mg/kg a day, for 10 to 14 days (Infectious Diseases Society of America 2017)", "Give corticosteroids from before the first dose"]},
            ]},
            {"for": "Schistosomiasis", "routes": [
                {"route": "Oral", "lines": ["20 mg/kg three times in one day, 4 to 6 hours apart"]},
            ]},
            {"for": "Clonorchiasis and opisthorchiasis", "routes": [
                {"route": "Oral", "lines": ["25 mg/kg three times in one day"]},
            ]},
        ],
        "paeds": [
            {"for": "Neurocysticercosis and schistosomiasis", "routes": [
                {"route": "Oral", "lines": ["Same mg/kg doses as adults"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "In moderate or severe impairment (Child-Pugh B or C) exposure is higher and longer, so use it with care.",
        ],
        "pregnancy": [
            "Human data are limited. WHO supports treating schistosomiasis in pregnancy.",
            "Treatment of neurocysticercosis is usually left until after delivery.",
        ],
        "lactation": [
            "It enters milk. Older labels advise not breastfeeding on the day of treatment and for 72 hours after.",
        ],
        "moa": "It lets more calcium into the parasite's cells, which causes spastic paralysis and damages its outer surface, so host immunity can attack it.",
        "adverse": {
            "common": [
                "Headache, dizziness and drowsiness are common.",
                "Abdominal pain and nausea may occur.",
                "Malaise, fever and urticaria may occur.",
            ],
            "serious": [
                "In cysticercosis neurological symptoms can worsen, with seizures and raised pressure.",
                "Arrhythmias such as bradycardia and heart block can occur.",
                "Hypersensitivity reactions can occur.",
            ],
        },
        "interactions": [
            "It is contraindicated with rifampicin, because its level may become undetectable.",
            "Phenytoin, carbamazepine, phenobarbital and efavirenz lower its level. Avoid them, or expect a weaker effect.",
            "Dexamethasone may lower its level.",
            "Cimetidine, ketoconazole, itraconazole, erythromycin and grapefruit juice raise its level.",
        ],
        "contra": [
            "Do not give it in ocular cysticercosis, because the eye can be damaged permanently.",
            "Do not give it with a strong CYP3A inducer such as rifampicin.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in liver impairment.",
            "Take care in arrhythmia.",
            "Treat patients with epilepsy or cerebral cysticercosis in hospital.",
        ],
        "boxed": [],
        "admin": [
            "Swallow it whole with water during a meal, because the tablets taste bitter.",
            "Space doses 4 to 6 hours apart.",
            "Do not drive or use machinery on the day of treatment and the next day.",
        ],
        "monitor": [
            "During treatment of neurocysticercosis follow neurological status in hospital.",
            "Monitor heart rhythm in patients with heart disease.",
        ],
        "refs": ["r3n_biltricide", "r3n_idsa_ncc", "pi"],
        "check": ["The lower age limit for paediatric use differs between labels. Check the product", "Dexamethasone lowering praziquantel levels rests on pharmacokinetic studies, not the cited label"],
    },

    "pyrimethamine": {
        "summary": "Pyrimethamine is a folate antagonist for cerebral toxoplasmosis, mostly in people with HIV. It is given with sulfadiazine (or clindamycin) and folinic acid. Folinic acid protects the marrow, and folic acid does not.",
        "adult": [
            {"for": "Toxoplasma encephalitis, acute", "routes": [
                {"route": "Oral", "lines": ["200 mg once, then 50 mg daily (60 kg or less) or 75 mg daily (over 60 kg)", "Give with sulfadiazine 1 g (60 kg or less) or 1.5 g (over 60 kg) every 6 hours", "Add leucovorin 10 to 25 mg daily; treat for at least 6 weeks"]},
                {"route": "Sulfonamide allergy", "lines": ["Pyrimethamine and leucovorin with clindamycin 600 mg IV or orally every 6 hours; add separate PCP prophylaxis"]},
            ]},
            {"for": "Maintenance after toxoplasma encephalitis", "routes": [
                {"route": "Oral", "lines": ["25 to 50 mg daily with sulfadiazine 2 to 4 g a day and leucovorin 10 to 25 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Toxoplasma encephalitis in children with HIV", "routes": [
                {"route": "Oral", "lines": ["2 mg/kg (maximum 50 mg) daily for 2 to 3 days, then 1 mg/kg (maximum 25 mg) daily", "With sulfadiazine and leucovorin, for at least 6 weeks"]},
            ]},
        ],
        "paeds_note": "Congenital toxoplasmosis is treated by paediatric infectious disease specialists.",
        "renal": [
            "There is no specific dose change. Sulfadiazine needs a dose adjustment and good hydration.",
        ],
        "hepatic": [
            "Use it with care in liver impairment.",
        ],
        "pregnancy": [
            "It causes malformations in animals, so avoid it in the first trimester where possible.",
            "Toxoplasmosis in pregnancy needs specialist care. Always give leucovorin.",
        ],
        "lactation": [
            "It enters breast milk. Weigh the benefit, and watch the infant for effects on the marrow.",
        ],
        "moa": "It inhibits protozoal dihydrofolate reductase. With a sulfonamide it blocks two steps of folate synthesis and kills Toxoplasma tachyzoites. At treatment doses it also blocks human use of folate.",
        "adverse": {
            "common": [
                "Macrocytic anaemia and low white cells and platelets are common.",
                "Nausea, poor appetite and a sore tongue may occur.",
                "A rash may appear.",
            ],
            "serious": [
                "Severe bone marrow suppression can occur.",
                "Severe skin reactions can occur, mostly from the sulfonamide given with it.",
                "Seizures can occur, especially in overdose or epilepsy.",
            ],
        },
        "interactions": [
            "Sulfonamides, co-trimoxazole, zidovudine, methotrexate and proguanil add to marrow suppression.",
            "Mild liver toxicity has been reported with lorazepam.",
            "Folic acid can reduce its effect, so use folinic acid.",
        ],
        "contra": [
            "Do not give it in megaloblastic anaemia from folate deficiency.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In seizure disorders start with a smaller dose.",
            "Take care in possible folate deficiency and in kidney or liver impairment.",
            "Take care in G6PD deficiency when sulfadiazine is given too.",
        ],
        "boxed": [],
        "admin": [
            "Take it with food to reduce nausea.",
            "With sulfadiazine drink plenty of fluid to prevent crystals in the urine.",
            "Pyrimethamine alone is hard to obtain in India, and co-trimoxazole is often used instead.",
        ],
        "monitor": [
            "At high doses check the full blood count twice a week.",
            "With sulfadiazine check creatinine and urine.",
            "Judge the clinical and imaging response at 2 to 3 weeks.",
        ],
        "refs": ["r3n_pyrimethamine", "r3n_nih_toxo", "pi"],
        "check": ["Paediatric doses are from the NIH paediatric opportunistic infection guideline, not a cited source", "Availability of single-agent pyrimethamine in India is from practice reports"],
    },

    "artesunate": {
        "summary": "Injectable artesunate is the first-line treatment for severe and cerebral malaria in adults, children and pregnancy. Follow it with a full course of oral artemisinin combination therapy.",
        "adult": [
            {"for": "Severe or cerebral malaria", "routes": [
                {"route": "IV or IM", "lines": ["2.4 mg/kg at 0, 12 and 24 hours, then once daily until oral treatment is possible", "Give at least 24 hours (3 doses) of parenteral treatment", "Then a full 3-day oral ACT: AS+SP in most of India; artemether-lumefantrine in north-eastern states (NVBDCP)"]},
                {"route": "If artesunate is unavailable (NVBDCP)", "lines": ["Artemether 3.2 mg/kg IM, then 1.6 mg/kg daily", "Or quinine 20 mg/kg salt loading dose, then 10 mg/kg every 8 hours; not faster than 5 mg/kg an hour"]},
            ]},
            {"for": "Uncomplicated falciparum malaria (India)", "routes": [
                {"route": "Oral (AS+SP)", "lines": ["Artesunate 4 mg/kg daily for 3 days, with sulfadoxine 25 mg/kg and pyrimethamine 1.25 mg/kg on day 1", "Primaquine 0.75 mg/kg on day 2 (not in pregnancy or infancy)"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe or cerebral malaria", "routes": [
                {"route": "IV or IM", "lines": ["Under 20 kg: 3 mg/kg a dose (WHO 2023)", "20 kg and over: 2.4 mg/kg a dose", "Same timing as adults, then a full oral ACT"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Use it for severe malaria in any trimester, and do not delay treatment.",
            "For uncomplicated malaria in the first trimester, the national malaria guideline of 2013 advises oral quinine for 7 days.",
        ],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "It is quickly converted to dihydroartemisinin. Its endoperoxide bridge reacts with haem iron to form free radicals, which kill blood-stage parasites faster than quinine, including young ring forms.",
        "adverse": {
            "common": [
                "Haemoglobin falls, and the reticulocyte count is low early on.",
                "Nausea and vomiting may occur.",
                "Dizziness and rash may occur.",
            ],
            "serious": [
                "Delayed haemolysis can follow 7 or more days after starting.",
                "Hypersensitivity, including anaphylaxis, can occur.",
                "In trials of severe malaria acute kidney injury, haemoglobinuria and jaundice occurred.",
            ],
        },
        "interactions": [
            "Strong UGT inducers, ritonavir and nevirapine may lower dihydroartemisinin levels.",
            "Strong UGT inhibitors may raise them.",
        ],
        "contra": [
            "Do not give it after serious hypersensitivity to artesunate.",
        ],
        "cautions": [
            "Check G6PD before giving primaquine.",
            "Hypoglycaemia is common in cerebral malaria, and with quinine, so check glucose often.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute the US 110 mg vial to 10 mg/mL. Give it as a slow IV bolus over 1 to 2 minutes, and use it within 1.5 hours.",
            "Dissolve the 60 mg vial (WHO and Indian products) in 1 mL of 5% sodium bicarbonate, then dilute it with saline or 5% glucose.",
            "Do not give it as a continuous infusion.",
        ],
        "monitor": [
            "Check haemoglobin every week for 4 weeks after treatment (CDC).",
            "Check the parasite count every 12 to 24 hours.",
            "In cerebral malaria check glucose, kidney function and conscious level.",
        ],
        "refs": ["r3n_artesunate", "r3n_who_malaria", "r3n_cdc_malaria", "d07_nvbdcp2013", "pi"],
        "check": ["60 mg vial reconstitution steps follow the WHO-prequalified product insert as usually described. Check the insert of the product in use", "WHO now also allows artemether-lumefantrine in the first trimester. National malaria guideline 2013 has not been checked for an update"],
    },

    # ------------------------------------------------------------------ immunoglobulins
    "ivig": {
        "summary": "Intravenous immunoglobulin is pooled human IgG. It is used for Guillain-Barré syndrome, myasthenic crisis, chronic inflammatory demyelinating polyneuropathy (CIDP), multifocal motor neuropathy and autoimmune encephalitis. In Guillain-Barré syndrome and myasthenic crisis it works as well as plasma exchange and is easier to give. It thickens the blood and brings a large volume, so check kidney function and the risk of thrombosis first, and hydrate the patient.",
        "adult": [
            {"for": "Guillain-Barré syndrome", "routes": [
                {"route": "IV infusion", "lines": ["0.4 g/kg a day for 5 days (2 g/kg total)", "For patients unable to walk unaided, within 2 weeks of onset (European Academy of Neurology 2023)", "A second course is not recommended for poor response"]},
            ]},
            {"for": "Myasthenic crisis or severe exacerbation", "routes": [
                {"route": "IV infusion", "lines": ["2 g/kg total over 2 to 5 days", "Also used to optimise strength before thymectomy"]},
            ]},
            {"for": "CIDP and multifocal motor neuropathy", "routes": [
                {"route": "IV infusion", "lines": ["Loading: 2 g/kg over 2 to 5 days", "CIDP maintenance: 1 g/kg every 3 weeks over 1 to 2 days", "MMN maintenance: 1 g/kg every 2 to 4 weeks or 2 g/kg every 4 to 8 weeks", "Review response each cycle; stop if no benefit"]},
            ]},
            {"for": "Autoimmune encephalitis", "routes": [
                {"route": "IV infusion", "lines": ["2 g/kg over 5 days as first-line therapy, often with high-dose steroids (Abboud 2021)"]},
            ]},
        ],
        "paeds": [
            {"for": "Neurological indications (GBS, myasthenia, CIDP)", "routes": [
                {"route": "IV infusion", "lines": ["Same weight-based doses as adults (2 g/kg over 2 to 5 days)"]},
            ]},
            {"for": "Kawasaki disease", "routes": [
                {"route": "IV infusion", "lines": ["2 g/kg as a single dose with aspirin"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Use a sucrose-free product at the slowest practical rate.",
            "Keep the patient well hydrated, and avoid loop diuretics.",
            "Check creatinine before and after each course.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It is widely used. IgG crosses the placenta mainly in the third trimester.",
            "From clinical experience no harm is expected.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. Immunoglobulin in milk may protect the infant.",
        ],
        "moa": "It saturates the neonatal Fc receptor, so harmful IgG is broken down faster. It also blocks Fc receptors on immune cells, neutralises autoantibodies and inhibits complement.",
        "adverse": {
            "common": [
                "Headache, fever, chills, flushing, muscle pain and nausea are common during the infusion. Slow the rate.",
                "Blood pressure may change.",
                "Tiredness and headache may last for a day or two, and an eczema-like rash can appear.",
            ],
            "serious": [
                "Stroke, heart attack, deep vein thrombosis and pulmonary embolism can occur.",
                "Acute kidney injury occurs mainly with products that contain sucrose.",
                "Aseptic meningitis causes headache and neck stiffness within 2 days, more often after 2 g/kg and fast rates.",
                "Haemolysis is more likely in blood groups A, B and AB.",
                "Fluid overload and lung injury can occur.",
                "Anaphylaxis can occur, above all in IgA deficiency with antibodies.",
            ],
        },
        "interactions": [
            "Delay live vaccines (measles, mumps, rubella, varicella) for 3 months. The response to measles vaccine may be weak for up to a year.",
            "Avoid loop diuretics during the infusion.",
            "Antibodies in the product can give false positive blood tests, including the Coombs test.",
            "Efgartigimod and immunoglobulin weaken each other, so plan their timing.",
        ],
        "contra": [
            "Do not give it after anaphylaxis to human immunoglobulin.",
            "Do not give it to a patient with IgA deficiency who has antibodies to IgA.",
            "Do not give products stabilised with proline, such as Privigen, in hyperprolinaemia.",
        ],
        "cautions": [
            "Thrombosis is more likely with older age, obesity, immobility, previous thrombosis, thick blood and oestrogens.",
            "Kidney injury is more likely with kidney disease, diabetes and dehydration.",
            "The volume can precipitate heart failure.",
        ],
        "boxed": [
            "US labels warn that thrombosis may occur. Kidney dysfunction and failure may also occur, mainly with products that contain sucrose. In patients at risk use the minimum dose and rate.",
        ],
        "admin": [
            "Follow the rates of the product. For 10% Privigen, start at 0.3 mL/kg/h for 30 minutes, and increase to 4.8 mL/kg/h at most.",
            "Indian products come as 5% and 10%, and their rates differ.",
            "Hydrate the patient first. After an earlier reaction, give paracetamol and an antihistamine before the infusion.",
            "In obesity calculate the dose on adjusted body weight.",
        ],
        "monitor": [
            "Check pulse, blood pressure and temperature during the infusion.",
            "Check creatinine before each course and within a few days after it.",
            "After high doses check haemoglobin at 2 to 4 days.",
            "In Guillain-Barré syndrome and myasthenia follow vital capacity and swallowing.",
        ],
        "refs": ["ean_gbs", "mg_consensus", "sa_ean_cidp", "p3_abboud2021", "d07_privigen_ema", "pi"],
        "check": ["Adjusted body weight dosing in obesity and premedication practice rest on general teaching", "Haemoglobin timing after high doses is general teaching"],
    },

    "tetanus-immunoglobulin": {
        "summary": "Tetanus immunoglobulin is human antitoxin given IM. It is for tetanus-prone wounds in people who are not fully immunised, and it is part of the treatment of tetanus itself. It neutralises only circulating toxin, not toxin already bound to nerves.",
        "adult": [
            {"for": "Prophylaxis of tetanus-prone wounds", "routes": [
                {"route": "Deep IM", "lines": ["250 units once, with tetanus toxoid (Td) at the same time in a different limb", "Complete a primary Td series if the vaccination history is uncertain"]},
            ]},
            {"for": "Established tetanus", "routes": [
                {"route": "Deep IM", "lines": ["500 units as a single dose (CDC); seems as effective as 3000 to 6000 units with less pain", "If TIG is unavailable: IV immunoglobulin 200 to 400 mg/kg (CDC, not FDA-approved for this)", "Plus wound debridement, metronidazole, spasm control and airway support"]},
            ]},
        ],
        "paeds": [
            {"for": "Prophylaxis", "routes": [
                {"route": "Deep IM", "lines": ["Under 7 years: 4 units/kg, though the full 250-unit dose is suggested regardless of size", "7 years and over: 250 units", "Give DT or DPT in a different limb"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Give it if it is clearly needed. There are no animal studies, but human immunoglobulins have long been used in pregnancy.",
        ],
        "lactation": [
            "There is no known risk to the breastfed infant.",
        ],
        "moa": "It supplies ready-made human IgG that binds and neutralises circulating tetanospasmin before it enters nerve terminals. The passive immunity lasts about 3 to 4 weeks.",
        "adverse": {
            "common": [
                "The injection site may hurt, feel tender or stiffen.",
                "A low fever may occur.",
            ],
            "serious": [
                "Anaphylaxis is rare.",
                "If it is given IV by mistake severe hypotension and a reaction like anaphylaxis can occur.",
            ],
        },
        "interactions": [
            "After it wait about 3 months before live viral vaccines (measles, mumps, rubella).",
            "Tetanus toxoid can be given at the same visit at a different site.",
        ],
        "contra": [
            "The label lists no known contraindication.",
        ],
        "cautions": [
            "In severe thrombocytopenia or a coagulation disorder use it only if the benefit outweighs the risk.",
            "Take care after a systemic reaction to human immunoglobulin.",
        ],
        "boxed": [],
        "admin": [
            "Give it IM only, into the deltoid or lateral thigh. Avoid the buttock because of the sciatic nerve.",
            "Aspirate first to avoid a vessel.",
            "Use a separate syringe and limb from the toxoid.",
            "Where the human product is not available, some Indian centres still use equine antitetanus serum after a sensitivity test.",
        ],
        "monitor": [
            "In tetanus watch spasms, the airway and autonomic instability.",
            "Look at the injection site.",
        ],
        "refs": ["r3a_hypertet", "r3a_cdc_tetanus", "pi"],
        "check": ["Intrathecal TIG has been studied in India and elsewhere but is not standard. It is not covered here", "Equine antitetanus serum use and dosing in India rests on practice, not a cited source"],
    },

    # ------------------------------------------------------------------ myasthenia and immunotherapy
    "pyridostigmine": {
        "summary": "Pyridostigmine slows the breakdown of acetylcholine and relieves the weakness of myasthenia gravis for a few hours. It treats the symptoms and not the disease. The dose is adjusted to strength and side effects. If a patient becomes weaker on a high dose, with sweating, small pupils and diarrhoea, think of cholinergic crisis before you give more.",
        "adult": [
            {"for": "Myasthenia gravis", "routes": [
                {"route": "Oral", "lines": ["Start 30 to 60 mg 3 to 4 times a day and titrate", "Usual 30 to 120 mg a dose; total commonly 300 to 1200 mg a day (UK SmPC)", "Time doses before meals when bulbar weakness affects eating"]},
                {"route": "Nil by mouth (ICU or perioperative)", "lines": ["Switch to parenteral neostigmine: 60 mg oral pyridostigmine is roughly 0.5 mg IV or 1.5 mg IM neostigmine", "Many units hold pyridostigmine while the patient is ventilated, to reduce secretions"]},
            ]},
            {"for": "Paralytic ileus or postoperative urinary retention", "routes": [
                {"route": "Oral", "lines": ["60 to 240 mg a day"]},
            ]},
        ],
        "paeds": [
            {"for": "Myasthenia gravis", "routes": [
                {"route": "Oral", "lines": ["Under 6 years: start 30 mg; 6 to 12 years: start 60 mg", "Increase by 15 to 30 mg a day to best response", "Total usually 30 to 360 mg a day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "The kidney excretes most of it unchanged, so lower doses may be needed. Titrate to effect.",
        ],
        "hepatic": [
            "No dose change is described.",
        ],
        "pregnancy": [
            "No harm to pregnancy has been seen in myasthenia. Avoid excessive doses.",
            "Late in pregnancy IV anticholinesterases can trigger uterine contractions.",
            "Watch the newborn for transient neonatal myasthenia.",
        ],
        "lactation": [
            "Only negligible amounts enter milk, and it is compatible with breastfeeding.",
        ],
        "moa": "It reversibly inhibits acetylcholinesterase at the neuromuscular junction, so acetylcholine lasts longer and activates more of the remaining receptors. It is a quaternary amine and does not cross into the brain.",
        "adverse": {
            "common": [
                "Diarrhoea, abdominal cramps, nausea, salivation and sweating are common.",
                "Bronchial secretions increase.",
                "Muscles may cramp or twitch.",
            ],
            "serious": [
                "Overdose causes cholinergic crisis, with weakness, respiratory failure, a slow heart and small pupils.",
                "Bradycardia and heart block can occur.",
            ],
        },
        "interactions": [
            "It opposes non-depolarising muscle relaxants and prolongs the effect of suxamethonium.",
            "Aminoglycosides, magnesium and some anaesthetics weaken neuromuscular transmission.",
            "Atropine and similar drugs oppose its effects on the gut and glands.",
            "Myasthenia may worsen for some days when a corticosteroid is started.",
            "Beta blockers add to the bradycardia.",
        ],
        "contra": [
            "Do not give it with mechanical obstruction of the bowel or urinary tract.",
            "Do not give it to a patient with hypersensitivity to pyridostigmine or bromides.",
        ],
        "cautions": [
            "It can cause bronchospasm in asthma or chronic lung disease.",
            "Take care in bradycardia, heart block or a recent heart attack.",
            "Take care in epilepsy, parkinsonism, peptic ulcer, hyperthyroidism and kidney impairment.",
        ],
        "boxed": [],
        "admin": [
            "Give it at the patient's own times, in hospital too. A missed dose causes weakness.",
            "Food reduces the effects on the gut.",
            "The standard tablet in India is 60 mg.",
        ],
        "monitor": [
            "Compare bulbar and limb strength with the times of the doses.",
            "Measure vital capacity if weakness increases.",
            "Follow the heart rate and effects on the gut.",
        ],
        "refs": ["r3n_mestinon", "mg_consensus", "r3n_mg2016", "pi"],
        "check": ["The oral pyridostigmine to neostigmine conversion is general teaching. Check against local guidance", "Starting dose of 30 to 60 mg 3 to 4 times daily and holding during ventilation are general teaching"],
    },

    "azathioprine": {
        "summary": "Azathioprine is an oral purine antimetabolite that spares steroids in myasthenia gravis, NMOSD and other neuroimmune disease. Its full effect takes 6 to 18 months. Check TPMT and monitor blood counts.",
        "adult": [
            {"for": "Myasthenia gravis, NMOSD and other neuroimmune disease (off-label)", "routes": [
                {"route": "Oral", "lines": ["Target 2 to 3 mg/kg a day; SmPC range for autoimmune disease 1 to 3 mg/kg a day", "Start 50 mg daily and increase by 50 mg every 1 to 2 weeks", "Keep steroids until it takes effect, then taper to the lowest effective dose"]},
                {"route": "TPMT result", "lines": ["Intermediate activity: start at a reduced dose", "Very low or absent activity: avoid"]},
                {"route": "With allopurinol", "lines": ["Cut azathioprine to one quarter of the usual dose"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Used by paediatric specialists at similar mg/kg doses. No neurological licence.",
        "renal": [
            "Consider a lower dose, and monitor blood counts closely.",
        ],
        "hepatic": [
            "Consider a lower dose, and check liver tests often.",
        ],
        "pregnancy": [
            "It crosses the placenta. Use it only if the benefit outweighs the risk.",
            "In autoimmune disease it is often continued in pregnancy under specialist care.",
        ],
        "lactation": [
            "A small amount of metabolite enters milk. It is often considered compatible. If you are concerned, check the infant's blood count.",
        ],
        "moa": "It is a prodrug of 6-mercaptopurine. Its thioguanine nucleotides block purine synthesis and kill activated T and B lymphocytes, so fewer autoantibodies are made.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common, so take it with food.",
                "White cells may fall.",
                "In the first weeks a flu-like hypersensitivity may cause fever, rash and muscle pain.",
            ],
            "serious": [
                "The marrow can be suppressed, and aplastic anaemia can occur.",
                "Serious infections can occur, including viral and opportunistic ones.",
                "The liver can be injured, and portal hypertension can occur without cirrhosis.",
                "Pancreatitis can occur.",
                "Long-term use can lead to skin cancer and lymphoma.",
                "Progressive multifocal leukoencephalopathy is very rare.",
            ],
        },
        "interactions": [
            "Allopurinol and febuxostat cause severe myelosuppression. With allopurinol reduce the dose to 25%, and avoid febuxostat.",
            "Other myelosuppressants and co-trimoxazole add to marrow toxicity.",
            "With mesalazine and sulfasalazine the azathioprine dose may need to be lower.",
            "The effect of warfarin may fall.",
            "It opposes non-depolarising neuromuscular blockers and strengthens suxamethonium.",
            "Avoid live vaccines during treatment and for 3 months after.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to azathioprine or 6-mercaptopurine.",
        ],
        "cautions": [
            "Take care when TPMT or NUDT15 activity is low.",
            "Take care in hepatitis B carriers and patients without immunity to varicella.",
            "Protect the skin from the sun.",
        ],
        "boxed": [
            "The US label warns that long-term immunosuppression raises the risk of malignancy, including lymphoma and hepatosplenic T-cell lymphoma.",
        ],
        "admin": [
            "Take it with or after food. Swallow it whole and do not split it.",
            "Handle it as a cytotoxic drug.",
        ],
        "monitor": [
            "Check the full blood count every week for 8 weeks, and then at least every 3 months.",
            "Check liver tests regularly.",
            "Check TPMT, and NUDT15 where available, before starting.",
            "Check the skin in long-term use.",
        ],
        "refs": ["r3n_azathioprine", "r3n_mg2016", "mg_consensus", "p3_kumpfel2023", "pi"],
        "check": ["Starting dose and titration steps are general teaching", "TPMT-based dose reduction amounts follow pharmacogenetic guidance not cited here", "Breastfeeding compatibility rests on secondary sources"],
    },

    "mycophenolate-mofetil": {
        "summary": "Mycophenolate mofetil is an oral immunosuppressant. It is used off-label to spare steroids in myasthenia gravis, NMOSD and other neuroimmune disease. It often causes birth defects, so strict contraception is essential.",
        "adult": [
            {"for": "Myasthenia gravis, NMOSD and other neuroimmune disease (off-label)", "routes": [
                {"route": "Oral", "lines": ["Start 500 mg twice daily and increase over 2 to 4 weeks", "Usual target 1 to 1.5 g twice daily", "Full effect may take 6 to 12 months; keep steroids meanwhile"]},
            ]},
            {"for": "Transplantation (licensed)", "routes": [
                {"route": "Oral", "lines": ["Kidney: 1 g twice daily", "Heart or liver: 1.5 g twice daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Kidney transplantation (licensed, 2 to 18 years)", "routes": [
                {"route": "Oral", "lines": ["600 mg/m2 twice daily; maximum 2 g a day"]},
            ]},
        ],
        "paeds_note": "Neurological use in children is specialist only.",
        "renal": [
            "GFR below 25 mL/min/1.73 m2: avoid more than 1 g twice daily",
        ],
        "hepatic": [
            "No change is needed in stable liver disease, but monitor the patient.",
        ],
        "pregnancy": [
            "It is contraindicated, because it causes miscarriage and major malformations of the ear, face and heart.",
            "Before starting, have two negative pregnancy tests 8 to 10 days apart.",
        ],
        "lactation": [
            "It is contraindicated.",
        ],
        "moa": "Its active form, mycophenolic acid, inhibits inosine monophosphate dehydrogenase. Lymphocytes depend on this pathway to make guanine, so T and B cells multiply less.",
        "adverse": {
            "common": [
                "Diarrhoea, nausea, vomiting and abdominal pain are common.",
                "White cells and haemoglobin may fall.",
                "Urinary, respiratory and herpes infections may occur.",
            ],
            "serious": [
                "Serious and opportunistic infections can occur, including CMV.",
                "Progressive multifocal leukoencephalopathy can occur.",
                "Pure red cell aplasia and severe neutropenia can occur.",
                "Immunoglobulins can fall, and bronchiectasis can follow.",
                "Lymphoma and skin cancer can occur.",
            ],
        },
        "interactions": [
            "Do not combine it with azathioprine.",
            "With aciclovir, ganciclovir and valganciclovir both levels rise.",
            "Proton pump inhibitors and antacids lower its exposure.",
            "Colestyramine and sevelamer reduce its absorption.",
            "Rifampicin lowers its exposure.",
            "Avoid live vaccines.",
        ],
        "contra": [
            "Do not give it in pregnancy unless there is no suitable alternative.",
            "Do not give it during breastfeeding.",
            "Do not give it to a woman who could become pregnant without highly effective contraception.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in active gut disease.",
            "Take care in hepatitis B or C carriers.",
            "Take care in recurrent infection.",
        ],
        "boxed": [
            "The US label warns of harm to the embryo and fetus, malignancies and serious infections.",
        ],
        "admin": [
            "Take it at regular 12-hour intervals, and do not crush the tablets.",
            "Women need highly effective contraception before, during and for 6 weeks after treatment. Men or their partners need it for 90 days after.",
            "Do not donate blood during treatment or for 6 weeks after.",
        ],
        "monitor": [
            "Check the full blood count every week for a month, twice a month for 2 months, and then every month in year 1.",
            "Do pregnancy tests.",
            "Check immunoglobulins if infections recur.",
            "Look for new neurological symptoms, which may be PML.",
        ],
        "refs": ["r3n_cellcept", "mg_consensus", "r3n_mg2016", "p3_kumpfel2023", "pi"],
        "check": ["Neurological starting dose and titration are general teaching", "Hepatic advice is general teaching"],
    },

    "rituximab": {
        "summary": "Rituximab is an anti-CD20 monoclonal antibody that depletes B cells. In neurology it is used off-label for NMOSD, MuSK and refractory myasthenia gravis, and autoimmune encephalitis. Screen for hepatitis B first.",
        "adult": [
            {"for": "NMOSD (AQP4 antibody)", "routes": [
                {"route": "IV infusion", "lines": ["1000 mg twice, 2 weeks apart, or 375 mg/m2 weekly for 4 weeks", "Repeat about every 6 months, or when B cells repopulate (NEMOS)"]},
            ]},
            {"for": "Myasthenia gravis (MuSK or refractory)", "routes": [
                {"route": "IV infusion", "lines": ["Same induction regimens as above; early option in MuSK disease (consensus 2020)", "Refractory AChR disease: benefit uncertain, an option after other drugs fail"]},
            ]},
            {"for": "Autoimmune encephalitis, second line", "routes": [
                {"route": "IV infusion", "lines": ["375 mg/m2 weekly for 4 weeks, or 1000 mg twice 2 weeks apart (Abboud 2021)"]},
            ]},
            {"for": "Licensed autoimmune uses", "routes": [
                {"route": "IV infusion", "lines": ["Rheumatoid arthritis: 1000 mg, repeated after 2 weeks", "GPA and MPA induction: 375 mg/m2 weekly for 4 weeks"]},
            ]},
        ],
        "paeds": [
            {"for": "GPA and MPA (licensed, 2 years and over)", "routes": [
                {"route": "IV infusion", "lines": ["375 mg/m2 weekly for 4 weeks, with steroids"]},
            ]},
        ],
        "paeds_note": "Neurological use in children (NMOSD, autoimmune encephalitis) follows specialist protocols.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "There are no data. If hepatitis B reactivates, fulminant hepatitis can follow.",
        ],
        "pregnancy": [
            "Avoid it. Use effective contraception during treatment and for 12 months after the last dose.",
            "Exposed newborns may have few B cells, so delay their live vaccines.",
        ],
        "lactation": [
            "Small amounts of IgG pass into milk and are poorly absorbed. Data are limited.",
        ],
        "moa": "It binds CD20 on pre-B and mature B cells and kills them by complement, antibody-dependent cytotoxicity and apoptosis. Plasma cells lack CD20, so existing antibody levels fall only slowly.",
        "adverse": {
            "common": [
                "Infusion reactions cause fever, rigors, rash and hypotension, mostly with the first dose.",
                "Respiratory and urinary infections may occur.",
                "Neutrophils may fall.",
            ],
            "serious": [
                "Severe infusion reactions, bronchospasm and cardiac events can occur.",
                "Hepatitis B can reactivate.",
                "Progressive multifocal leukoencephalopathy can occur.",
                "Neutrophils can fall late, and immunoglobulins can fall.",
                "Severe mucocutaneous reactions are rare. Interstitial lung disease can occur.",
            ],
        },
        "interactions": [
            "Avoid live vaccines. Give non-live vaccines at least 4 weeks before the first dose.",
            "Consider holding antihypertensives for 12 hours before the infusion.",
            "Other immunosuppressants add to infection.",
        ],
        "contra": [
            "Do not give it in active severe infection.",
            "Do not give it to a severely immunocompromised patient.",
            "Do not give it in severe heart failure (NYHA IV) or uncontrolled heart disease.",
            "Do not give it after hypersensitivity to rituximab or mouse proteins.",
        ],
        "cautions": [
            "If hepatitis B core antibody is positive, give antiviral prophylaxis.",
            "Take care when immunoglobulins are low before treatment.",
            "Take care in heart disease.",
        ],
        "boxed": [
            "The US label warns of fatal infusion reactions, severe mucocutaneous reactions, hepatitis B reactivation and progressive multifocal leukoencephalopathy.",
        ],
        "admin": [
            "Premedicate with paracetamol, an antihistamine and methylprednisolone 100 mg IV, finished 30 minutes before.",
            "Start the first infusion at 50 mg/h, and increase it by 50 mg/h every 30 minutes to 400 mg/h.",
            "Start later infusions at 100 mg/h, and increase them by 100 mg/h every 30 minutes to 400 mg/h.",
            "In India several biosimilars are available and widely used.",
        ],
        "monitor": [
            "Check hepatitis B surface antigen and core antibody before treatment.",
            "Check immunoglobulins before each course.",
            "Observe the patient during the infusion.",
            "In NMOSD use CD19 B-cell counts to time the next dose.",
            "Check neutrophils if fever develops.",
        ],
        "refs": ["r3n_mabthera", "mg_consensus", "p3_kumpfel2023", "p3_abboud2021", "pi"],
        "check": ["Lower-dose regimens (for example 100 to 500 mg) used in some Indian centres for NMOSD or myasthenia rest on observational studies, not on cited guidance"],
    },

    "efgartigimod": {
        "summary": "Efgartigimod blocks the neonatal Fc receptor and so lowers IgG, including harmful autoantibodies. It is licensed for AChR antibody positive generalised myasthenia gravis and, as a subcutaneous product, for CIDP.",
        "adult": [
            {"for": "Generalised myasthenia gravis (AChR antibody positive)", "routes": [
                {"route": "IV infusion", "lines": ["10 mg/kg over 1 hour once weekly for 4 weeks (one cycle); 1200 mg per infusion if 120 kg or more", "Further cycles by clinical response; earliest 7 weeks after the first dose of the last cycle"]},
                {"route": "Subcutaneous (1000 mg syringe)", "lines": ["1000 mg once weekly for 4 weeks per cycle", "First cycle and first dose of the second cycle under supervision"]},
            ]},
            {"for": "CIDP", "routes": [
                {"route": "Subcutaneous", "lines": ["1000 mg once weekly; may move to every other week if stable", "Assess response at 3 to 6 months"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established.",
        "renal": [
            "No change is needed in mild impairment. Data are very limited in moderate or severe impairment.",
        ],
        "hepatic": ["There are no data"],
        "pregnancy": [
            "There are no human data. Use it only if the benefit outweighs the risk.",
            "After exposure in the third trimester expect the newborn to have less antibody protection from the mother.",
        ],
        "lactation": [
            "There are no human data. Use it only if the benefit outweighs the risk.",
        ],
        "moa": "It is a modified IgG1 Fc fragment that binds the neonatal Fc receptor and stops it recycling IgG. IgG, including autoantibodies, is then broken down faster, and levels fall by about 60 to 70%.",
        "adverse": {
            "common": [
                "The subcutaneous injection site may react.",
                "Upper respiratory infection, urinary infection and bronchitis may occur.",
                "Headache, nausea and muscle pain may occur.",
            ],
            "serious": [
                "Hypersensitivity can occur, including anaphylaxis.",
                "Serious infection can occur.",
            ],
        },
        "interactions": [
            "It lowers the levels of IVIg and IgG monoclonal antibodies. Start them at least 2 weeks after its last dose.",
            "Plasma exchange and immunoadsorption remove it.",
            "Live vaccines are not recommended. Give them at least 4 weeks before or 2 weeks after treatment.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to efgartigimod or its excipients.",
        ],
        "cautions": [
            "In active serious infection consider delaying it.",
            "It has not been studied in myasthenic crisis (MGFA class V).",
            "When you reduce other myasthenia treatment, monitor closely.",
        ],
        "boxed": [],
        "admin": [
            "For IV use dilute it in saline and infuse it over 1 hour through a 0.2 micron filter.",
            "For subcutaneous use inject it over 20 to 30 seconds into the abdomen, and never IV.",
            "After early doses observe for 30 to 60 minutes.",
            "Check whether it is available and approved in India.",
        ],
        "monitor": [
            "Look for signs of infection.",
            "Watch for hypersensitivity during and after each dose.",
            "Use myasthenia or INCAT scores to time further cycles.",
        ],
        "refs": ["r3n_vyvgart", "d07_vyvgart_sc", "pi"],
        "check": ["The in-line filter detail and the size of IgG reduction are from general product information, not confirmed in the cited SmPC text"],
    },

    "cyclophosphamide": {
        "summary": "Cyclophosphamide is an alkylating agent. It is given as IV pulses for severe or refractory neuroimmune disease, such as autoimmune encephalitis, CNS vasculitis and neuropsychiatric lupus. It is cytotoxic and can harm the marrow, bladder and fertility.",
        "adult": [
            {"for": "Severe autoimmune disease (UK SmPC)", "routes": [
                {"route": "IV pulse", "lines": ["500 to 1000 mg/m2 once a month"]},
            ]},
            {"for": "Refractory autoimmune encephalitis", "routes": [
                {"route": "IV pulse", "lines": ["750 mg/m2 monthly, usually for 3 to 6 months (Abboud 2021)"]},
            ]},
            {"for": "Dose changes before each pulse", "routes": [
                {"route": "By blood counts", "lines": ["Full dose if white cells above 4000/microlitre and platelets above 100,000", "Half dose if white cells 2500 to 4000 or platelets 50,000 to 100,000", "Withhold below these values"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Paediatric neuroimmune use follows specialist protocols only.",
        "renal": [
            "GFR below 10 mL/min: reduce dose by half",
            "Dialysis removes it, so give it after haemodialysis.",
        ],
        "hepatic": [
            "When bilirubin is 3.1 to 5 mg/dL reduce the dose by a quarter.",
            "Severe impairment may reduce its activation.",
        ],
        "pregnancy": [
            "It causes malformations and is toxic to the fetus. Avoid it, especially in the first trimester.",
            "Women need contraception for 12 months after treatment, and men for 6 months.",
        ],
        "lactation": [
            "It is contraindicated.",
        ],
        "moa": "It is a prodrug that the liver turns into phosphoramide mustard, which cross-links DNA and kills dividing cells. Lymphocytes, especially B cells, are very sensitive, which gives strong immunosuppression.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common.",
                "Hair may fall out.",
                "White cells fall and are lowest at 1 to 2 weeks.",
                "Periods may stop.",
            ],
            "serious": [
                "Serious infection can occur, including Pneumocystis.",
                "Haemorrhagic cystitis can occur, and bladder cancer can follow later.",
                "Both sexes can become infertile.",
                "Hyponatraemia (SIADH) can occur.",
                "High doses can damage the heart. The lungs can also be damaged.",
                "Second cancers can occur, including leukaemia.",
            ],
        },
        "interactions": [
            "Allopurinol, azathioprine and other myelosuppressants add to marrow toxicity.",
            "Azole antifungals, ciprofloxacin and CYP inducers or inhibitors change its activation.",
            "Suxamethonium can cause prolonged apnoea if it is given within 10 days.",
            "Anthracyclines add to damage to the heart.",
            "Avoid live vaccines.",
        ],
        "contra": [
            "Do not give it in acute infection or urinary tract infection.",
            "Do not give it in existing marrow failure.",
            "Do not give it in urinary outflow obstruction or acute urothelial toxicity.",
            "Do not give it during breastfeeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in diabetes and in kidney or liver impairment.",
            "Take care after radiotherapy or cardiotoxic drugs.",
            "Counsel about fertility, and offer to preserve sperm or oocytes.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it in saline over 30 minutes to 2 hours, preferably in the morning.",
            "Hydrate well before it and for 24 hours after, and empty the bladder often.",
            "Give mesna and antiemetics by local protocol.",
            "Prepare and handle it as a cytotoxic drug.",
        ],
        "monitor": [
            "Check the full blood count before each pulse and at 10 to 14 days.",
            "Check urine for blood.",
            "Check sodium, creatinine and liver tests.",
            "Look for signs of infection.",
        ],
        "refs": ["r3n_cyclophosphamide", "p3_abboud2021", "ismp_high", "pi"],
        "check": ["Nadir blood count timing and Pneumocystis prophylaxis practice rest on general teaching"],
    },

    # ------------------------------------------------------------------ MS disease-modifying therapies
    "interferon-beta-1a": {
        "summary": "Interferon beta-1a is an injected cytokine that modulates immunity in relapsing multiple sclerosis. It is long established and modestly effective, and it is safe in pregnancy and breastfeeding.",
        "adult": [
            {"for": "Relapsing MS: Rebif (subcutaneous)", "routes": [
                {"route": "Subcutaneous", "lines": ["44 micrograms three times a week, on the same days, at least 48 hours apart", "Titrate: 8.8 micrograms for 2 weeks, 22 micrograms for 2 weeks, then 44 micrograms", "22 micrograms three times a week if the higher dose is not tolerated"]},
            ]},
            {"for": "Relapsing MS: Avonex (intramuscular)", "routes": [
                {"route": "Intramuscular", "lines": ["30 micrograms once a week", "Optional titration in quarter-dose steps to full dose by week 4"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No dosing recommendation under 18 years. Adolescent safety data look similar to adults.",
        "renal": [
            "Use it with care in severe kidney impairment, and check kidney function.",
        ],
        "hepatic": [
            "Use it with care in liver disease, and check liver tests.",
        ],
        "pregnancy": [
            "Registry data show no rise in major malformations. It may be used if it is clinically needed.",
        ],
        "lactation": [
            "Negligible amounts enter milk, and it can be used while breastfeeding.",
        ],
        "moa": "It binds type I interferon receptors and shifts immune responses. There are fewer pro-inflammatory cytokines, T cells are less active, and fewer immune cells cross the blood-brain barrier.",
        "adverse": {
            "common": [
                "Flu-like symptoms are common after an injection, mostly in the first months.",
                "The injection site may react (Rebif).",
                "Liver enzymes may rise, and white cells may fall.",
                "Headache and depression may occur.",
            ],
            "serious": [
                "Severe liver injury is rare.",
                "Depression and suicidal thoughts can occur.",
                "Thrombotic microangiopathy and nephrotic syndrome can occur.",
                "The thyroid can be affected.",
                "The injection site can die, seizures can occur, and heart failure can worsen.",
            ],
        },
        "interactions": [
            "Other drugs that harm the liver add to liver injury.",
            "Drugs that suppress the marrow add to low blood counts.",
            "In epilepsy treated with antiseizure medicines use it with care.",
        ],
        "contra": [
            "Do not give it in current severe depression or suicidal ideation.",
            "Do not give it after hypersensitivity to interferon beta.",
        ],
        "cautions": [
            "Take care after depression or seizures.",
            "Take care in heart disease.",
            "Take care in thyroid, liver or kidney disease.",
        ],
        "boxed": [],
        "admin": [
            "Take paracetamol or ibuprofen before each injection and for 24 hours after.",
            "Inject it in the evening, so that the patient sleeps through flu-like effects.",
            "Rotate sites, and let the syringe reach room temperature first.",
        ],
        "monitor": [
            "Check blood counts and liver tests at 1, 3 and 6 months, and then periodically.",
            "Check thyroid function at baseline, and every 6 to 12 months if it is abnormal.",
            "Check kidney function, urine protein and blood pressure.",
            "Ask about mood.",
        ],
        "refs": ["r3n_rebif", "d07_avonex", "nice_ms", "pi"],
        "check": ["Evening injection advice is general teaching"],
    },

    "glatiramer": {
        "summary": "Glatiramer acetate is a synthetic polypeptide injected SC for relapsing multiple sclerosis. It has no important drug interactions and can be used in pregnancy and breastfeeding.",
        "adult": [
            {"for": "Relapsing MS", "routes": [
                {"route": "Subcutaneous (40 mg/mL)", "lines": ["40 mg three times a week, at least 48 hours apart"]},
                {"route": "Subcutaneous (20 mg/mL)", "lines": ["20 mg once daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended under 12 years. Limited data in adolescents suggest a safety profile similar to adults.",
        "renal": [
            "It has not been studied. In impairment monitor kidney function.",
        ],
        "hepatic": [
            "It has not been studied. Stop it if significant liver injury occurs.",
        ],
        "pregnancy": [
            "It can be used if it is clinically needed (UK label).",
        ],
        "lactation": [
            "It can be used while breastfeeding (UK label).",
        ],
        "moa": "It is a random polymer of four amino acids and resembles myelin basic protein. It shifts T cells towards a regulatory type that dampens inflammation in the CNS.",
        "adverse": {
            "common": [
                "The injection site may redden, hurt, itch or form lumps.",
                "Just after an injection flushing, chest tightness, palpitations and breathlessness may occur for minutes.",
                "Fat may be lost at injection sites.",
                "Rash and anxiety may occur.",
            ],
            "serious": [
                "Anaphylaxis can occur, even months to years after starting.",
                "The skin can die at injection sites.",
                "Liver injury is rare.",
            ],
        },
        "interactions": [
            "No important pharmacokinetic interactions are described.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to glatiramer acetate or mannitol.",
        ],
        "cautions": [
            "Take care after a severe reaction to an earlier injection.",
            "Take care in heart disease, because the reaction after an injection can look like angina.",
            "Take care in liver disease.",
        ],
        "boxed": [],
        "admin": [
            "Rotate sites (abdomen, thigh, arm, hip), and let the syringe warm first.",
            "Tell patients that the reaction after an injection passes by itself. Stop the drug if it is severe.",
        ],
        "monitor": [
            "Look at the injection sites.",
            "If symptoms suggest liver injury check liver tests.",
            "In kidney impairment check kidney function.",
        ],
        "refs": ["r3n_copaxone", "nice_ms", "pi"],
        "check": ["Hepatic and renal advice beyond monitoring rests on general teaching"],
    },

    "dimethyl-fumarate": {
        "summary": "Dimethyl fumarate is an oral treatment that reduces relapses in multiple sclerosis. Flushing and gut upset are common early on. Low lymphocytes raise the risk of progressive multifocal leukoencephalopathy.",
        "adult": [
            {"for": "Relapsing-remitting MS", "routes": [
                {"route": "Oral", "lines": ["120 mg twice daily for 7 days, then 240 mg twice daily", "If not tolerated: 120 mg twice daily for up to 1 month, then back to 240 mg twice daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Relapsing-remitting MS, 13 years and over", "routes": [
                {"route": "Oral", "lines": ["Same as adults: 120 mg twice daily for 7 days, then 240 mg twice daily", "No dose can be recommended for ages 10 to 12"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Use it with care in severe impairment.",
            "Check kidney function before starting, at 3 and 6 months, and then every 6 to 12 months.",
        ],
        "hepatic": [
            "No dose change is needed. Use it with care in severe impairment.",
        ],
        "pregnancy": [
            "Preferably avoid it. Use it only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Choose between stopping breastfeeding and stopping the drug.",
        ],
        "moa": "It is converted to monomethyl fumarate, which activates the Nrf2 antioxidant pathway and the HCA2 receptor. Immune cells become less inflammatory, and lymphocyte counts fall.",
        "adverse": {
            "common": [
                "Flushing is common, mostly in the first month.",
                "Diarrhoea, nausea and abdominal pain are common.",
                "Lymphocytes may fall.",
                "Liver enzymes may rise, and protein may appear in the urine.",
            ],
            "serious": [
                "Progressive multifocal leukoencephalopathy can occur, especially when lymphocytes stay low.",
                "Herpes zoster and other serious infections can occur.",
                "The liver can be injured.",
                "Anaphylaxis and angioedema can occur. Fanconi syndrome is rare.",
            ],
        },
        "interactions": [
            "Avoid other fumaric acid derivatives.",
            "Aminoglycosides, diuretics, NSAIDs, lithium and other nephrotoxic drugs add to its effects on the kidney.",
            "Live vaccines are generally not recommended.",
            "Strong alcohol within an hour of a dose adds to gut upset.",
        ],
        "contra": [
            "Do not give it in suspected or confirmed progressive multifocal leukoencephalopathy.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Do not start it in severe lymphopenia.",
            "Take care in severe kidney or liver impairment.",
            "Take care in severe active gut disease.",
        ],
        "boxed": [],
        "admin": [
            "Take it with food, and swallow the capsules whole.",
            "A short course of 75 mg non-enteric-coated aspirin before doses may reduce flushing.",
        ],
        "monitor": [
            "Check the full blood count with lymphocytes before starting and every 3 months.",
            "Stop it if lymphocytes stay below 0.5 x 10^9/L for over 6 months.",
            "Check kidney and liver tests.",
            "Do a baseline MRI within 3 months before starting.",
        ],
        "refs": ["r3n_tecfidera", "nice_ms", "pi"],
    },

    "teriflunomide": {
        "summary": "Teriflunomide is a once-daily oral treatment that reduces relapses in multiple sclerosis, and it is widely used in India. It causes birth defects and stays in the body for up to 2 years unless it is washed out.",
        "adult": [
            {"for": "Relapsing MS", "routes": [
                {"route": "Oral", "lines": ["14 mg once daily, with or without food"]},
            ]},
            {"for": "Accelerated elimination (pregnancy, toxicity, switching)", "routes": [
                {"route": "Oral, for 11 days", "lines": ["Colestyramine 8 g three times daily (4 g if not tolerated)", "Or activated charcoal 50 g every 12 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "Relapsing MS, 10 years and over", "routes": [
                {"route": "Oral", "lines": ["Over 40 kg: 14 mg once daily", "40 kg or less: 7 mg once daily; move to 14 mg once weight is stable above 40 kg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No change is needed if the patient is not on dialysis.",
            "It is contraindicated in severe kidney impairment on dialysis.",
        ],
        "hepatic": [
            "No dose change is needed in mild or moderate impairment.",
            "It is contraindicated in severe impairment (Child-Pugh C).",
        ],
        "pregnancy": [
            "It is contraindicated. Exclude pregnancy before starting, and use reliable contraception.",
            "Before conception confirm a plasma level below 0.02 mg/L on 2 tests 14 days apart, or do accelerated elimination.",
        ],
        "lactation": [
            "It is contraindicated.",
        ],
        "moa": "The active metabolite of leflunomide. It inhibits dihydroorotate dehydrogenase, blocking de novo pyrimidine synthesis, so rapidly dividing activated T and B cells proliferate less.",
        "adverse": {
            "common": [
                "ALT may rise.",
                "Hair may thin, mostly in the first 6 months.",
                "Diarrhoea and nausea are common.",
                "Blood pressure may rise, and tingling may occur.",
            ],
            "serious": [
                "The liver can be injured.",
                "Peripheral neuropathy can occur.",
                "Interstitial lung disease can occur.",
                "Severe skin reactions include Stevens-Johnson syndrome, TEN and DRESS.",
                "Serious infections can occur, and TB can reactivate.",
            ],
        },
        "interactions": [
            "Rifampicin and other strong inducers lower its exposure by about 40%.",
            "With warfarin the INR falls, so monitor it.",
            "Halve the rosuvastatin dose.",
            "It raises hormone levels from oral contraceptives.",
            "Do not combine it with leflunomide.",
            "Colestyramine and charcoal lower its level, so avoid them unless washout is intended.",
        ],
        "contra": [
            "Do not give it in pregnancy, or to a woman who does not use reliable contraception.",
            "Do not give it during breastfeeding.",
            "Do not give it in severe liver impairment.",
            "Do not give it in severe immunodeficiency, marked cytopenias or severe active infection.",
            "Do not give it in severe kidney impairment on dialysis or in severe hypoproteinaemia.",
        ],
        "cautions": [
            "Screen for latent TB and treat it first.",
            "Take care in hypertension.",
            "Take care in diabetes or other causes of neuropathy.",
        ],
        "boxed": [
            "The US label warns of toxicity to the liver, embryo and fetus.",
        ],
        "admin": [
            "Take it once daily at the same time.",
            "After stopping it wait about 3.5 months before another disease-modifying drug, unless accelerated elimination is used.",
        ],
        "monitor": [
            "Check ALT every 4 weeks for the first 6 months, and then regularly.",
            "Check blood pressure.",
            "Check the full blood count before starting and as needed.",
            "Screen for latent TB before starting.",
        ],
        "refs": ["r3n_teriflunomide", "d07_aubagio_ema", "nice_ms", "pi"],
    },
}
