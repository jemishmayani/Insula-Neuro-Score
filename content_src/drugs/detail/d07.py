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
        "summary": "Aminoglycoside antibiotic for serious Gram-negative infection, including Pseudomonas and Acinetobacter resistant to gentamicin. In neurosurgical units it is used for Gram-negative meningitis and ventriculitis, sometimes with intraventricular doses.",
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
        "renal": ["Give a normal first dose of 7.5 mg/kg, then cut maintenance doses in line with creatinine clearance", "Lengthen the interval by trough level; avoid once-daily dosing below 20 mL/min", "Haemodialysis: 5 mg/kg after each session is a common regimen"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Crosses the placenta; aminoglycosides have caused irreversible congenital deafness", "Use only for serious infection with no safer option, and tell the patient of the risk"],
        "lactation": ["Not known whether it enters breast milk; the label advises stopping either breastfeeding or the drug"],
        "moa": "Binds the bacterial 30S ribosomal subunit and causes misreading of mRNA, killing bacteria in a concentration-dependent way. Its side chain protects it from many enzymes that inactivate gentamicin and tobramycin.",
        "adverse": {
            "common": ["Kidney: rise in creatinine, usually reversible on stopping", "Ear: tinnitus, high-frequency hearing loss, vertigo or unsteadiness", "Skin: rash, injection-site pain"],
            "serious": ["Permanent cochlear or vestibular damage, more likely with high levels, long courses or the m.1555A>G mitochondrial variant", "Acute kidney injury", "Neuromuscular block and apnoea, especially after anaesthesia or neuromuscular blockers", "Severe allergy or bronchospasm from the sulfite preservative in some products", "Clostridioides difficile diarrhoea"],
        },
        "interactions": ["Vancomycin, colistin, polymyxin B, amphotericin B, ciclosporin, tacrolimus, cisplatin: more kidney and ear toxicity; avoid together", "Loop diuretics (furosemide): more ototoxicity, especially when given IV quickly", "Neuromuscular blockers and anaesthetics: prolonged block and respiratory depression", "Cephalosporins: more nephrotoxicity", "Penicillins: inactivate amikacin if mixed; give separately", "Bisphosphonates: more hypocalcaemia"],
        "contra": ["Hypersensitivity to amikacin", "Previous serious reaction to any aminoglycoside", "Sulfite allergy, for products containing sodium metabisulfite"],
        "cautions": ["Myasthenia gravis or parkinsonism: may worsen weakness", "Known m.1555A>G variant or family history of aminoglycoside deafness: choose another drug", "Older age, dehydration, kidney impairment and courses over 7 days"],
        "boxed": ["US label: ototoxicity, nephrotoxicity and neuromuscular block with respiratory paralysis; avoid other neurotoxic or nephrotoxic drugs and potent diuretics"],
        "admin": ["IV: dilute in 100 to 200 mL saline or 5% glucose and infuse over 30 to 60 minutes; infants over 1 to 2 hours", "IM: same dose as IV", "Never mix in the same bag or line with beta-lactams", "Intraventricular: preservative-free product only, by a trained clinician"],
        "monitor": ["Trough level before the next dose and peak level where used; avoid peaks above 35 mg/L and troughs above 10 mg/L (US label)", "Creatinine and urine output at least every 2 to 3 days", "Hearing and balance; audiometry for courses beyond a week", "CSF levels when given intraventricularly"],
        "refs": ["r3a_amikacin", "d07_amikacin_uk", "ab_idsa2017", "pi"],
        "check": ["Intraventricular dose (30 mg, range 5 to 50 mg) is from the IDSA dosing table as usually quoted; confirm against the full guideline and local protocol"],
    },

    "gentamicin": {
        "summary": "Aminoglycoside antibiotic for serious Gram-negative and staphylococcal infection, and for synergy with beta-lactams. Kidney, ear and neuromuscular toxicity mean levels and kidney function must be watched; avoid in myasthenia gravis.",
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
        "renal": ["Reduce dose or lengthen interval by creatinine clearance (UK SmPC table), for example 80 mg every 12 hours at 30 to 70 mL/min", "US label shortcut: interval in hours about serum creatinine (mg/dL) x 8", "Haemodialysis: dose after each session, guided by levels"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Crosses the placenta and can damage the fetal ear and kidney", "Use only for life-threatening infection; monitor maternal levels and check the baby's hearing"],
        "lactation": ["Passes into milk but infant levels are usually low", "Watch the baby for diarrhoea, thrush and bloody stools"],
        "moa": "Binds the 30S ribosomal subunit, causing faulty protein synthesis and rapid, concentration-dependent killing of Gram-negative bacilli. It has a post-antibiotic effect, which supports once-daily dosing.",
        "adverse": {
            "common": ["Kidney: rising creatinine", "Ear: tinnitus, dizziness, vertigo", "Neurological: numbness, tingling, muscle twitching"],
            "serious": ["Irreversible hearing loss or vestibular failure, worse with the m.1555A>G variant", "Acute kidney injury", "Neuromuscular block and respiratory paralysis; worsening of myasthenia gravis", "Seizures (rare)", "Clostridioides difficile colitis; Stevens-Johnson syndrome (rare)"],
        },
        "interactions": ["Loop diuretics (furosemide, etacrynic acid): more ototoxicity", "Amphotericin B, cisplatin, ciclosporin, vancomycin, cephalosporins: more nephrotoxicity", "Neuromuscular blockers and botulinum toxin: deeper and longer block", "Neostigmine and pyridostigmine: their effect is opposed", "Indometacin in neonates: raises gentamicin levels", "Do not mix with beta-lactams or heparin in the same syringe or bag"],
        "contra": ["Hypersensitivity to gentamicin", "Myasthenia gravis (UK SmPC; the US label lists it as a caution)"],
        "cautions": ["Parkinsonism and other causes of muscle weakness", "Older age, dehydration, obesity (dose on adjusted weight and check levels)", "Known m.1555A>G variant or family history of aminoglycoside deafness"],
        "boxed": ["US label: nephrotoxicity, irreversible ototoxicity and other neurotoxicity; monitor levels and avoid potent diuretics and other nephrotoxic drugs"],
        "admin": ["IV injection over at least 3 minutes, or infusion in up to 100 mL saline or 5% glucose", "IM and IV doses are the same", "Intraventricular: preservative-free product only"],
        "monitor": ["Peak 1 hour after dose: below 10 mg/L (UK SmPC)", "Trough: below 2 mg/L with divided dosing, below 1 mg/L with once-daily dosing", "Creatinine and urine output", "Hearing and balance before, during and after treatment"],
        "refs": ["r3a_gentamicin", "d07_gentamicin_uk", "ab_idsa2017", "pi"],
        "check": ["Once-daily 5 to 7 mg/kg dosing follows local nomograms rather than the cited labels", "Intraventricular doses (4 to 8 mg adults, 1 to 2 mg children) are as usually quoted from the IDSA table; confirm against the full guideline"],
    },

    # ------------------------------------------------------------------ doxycycline, azithromycin
    "doxycycline": {
        "summary": "Tetracycline antibiotic and first-line treatment for scrub typhus and other rickettsial infections in India, including meningoencephalitis. Start it on suspicion rather than waiting for test results.",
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
        "hepatic": ["Use with care in liver disease or with other hepatotoxic drugs"],
        "pregnancy": ["DHR-ICMR lists it as contraindicated; use azithromycin instead", "Tetracyclines given after mid-pregnancy can stain the baby's teeth"],
        "lactation": ["Small amounts enter milk; a short course is unlikely to harm the infant, but avoid long courses"],
        "moa": "Binds the 30S ribosomal subunit and blocks aminoacyl-tRNA attachment, stopping bacterial protein synthesis. It is lipid-soluble and reaches intracellular organisms such as Orientia and Rickettsia.",
        "adverse": {
            "common": ["Gut: nausea, vomiting, epigastric pain", "Oesophagus: irritation if swallowed lying down or with little water", "Skin: photosensitivity, rash"],
            "serious": ["Idiopathic intracranial hypertension: headache, blurred vision, papilloedema", "Oesophageal ulcer", "Severe skin reactions (Stevens-Johnson syndrome, DRESS)", "Clostridioides difficile diarrhoea", "Permanent tooth discolouration with repeated courses before age 8"],
        },
        "interactions": ["Antacids, calcium, magnesium, iron, zinc and bismuth: reduce absorption; separate by 2 to 3 hours", "Carbamazepine, phenytoin and barbiturates: shorten its half-life", "Warfarin: effect may rise; check INR", "Isotretinoin and other retinoids: avoid (intracranial hypertension)", "Penicillins: may blunt their bactericidal effect"],
        "contra": ["Hypersensitivity to any tetracycline", "Pregnancy (DHR-ICMR)"],
        "cautions": ["Children under 8 for long or repeated courses", "Sun exposure", "Liver disease"],
        "boxed": [],
        "admin": ["Swallow with a full glass of water, sitting up, and not at bedtime; food reduces nausea", "IV: infuse slowly, as the product label directs, and protect from light", "Can be crushed and given by nasogastric tube in unconscious patients"],
        "monitor": ["Fever should settle within about 48 hours; if not, reconsider the diagnosis", "Headache or visual symptoms (intracranial hypertension)", "Liver tests in severe disease"],
        "refs": ["r3a_icmr_rick", "r3a_doryx", "pi"],
        "check": ["DHR-ICMR describes IV doxycycline over about 30 minutes; most product labels advise a slower infusion; follow the product in use", "Nasogastric use and short-course safety in young children rest on general teaching"],
    },

    "azithromycin": {
        "summary": "Macrolide (azalide) antibiotic with a very long tissue half-life. It treats community-acquired pneumonia and is the choice for scrub typhus in pregnancy and young children. It can worsen myasthenia gravis and prolong the QT interval.",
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
        "renal": ["No dose change; use with care if GFR is below 10 mL/min"],
        "hepatic": ["Avoid in severe liver disease; stop if hepatitis develops"],
        "pregnancy": ["Preferred drug for rickettsial disease in pregnancy (DHR-ICMR)", "Widely used in pregnancy without a clear signal of harm"],
        "lactation": ["Small amounts in milk; watch the infant for diarrhoea, thrush and vomiting"],
        "moa": "Binds the 50S ribosomal subunit and blocks translocation, stopping bacterial protein synthesis. It concentrates in cells and tissues and is released slowly, which allows short courses.",
        "adverse": {
            "common": ["Gut: nausea, diarrhoea, abdominal pain", "IV site: pain and inflammation", "Headache, dizziness"],
            "serious": ["QT prolongation and torsades de pointes", "Hepatitis and cholestatic jaundice", "Severe skin reactions (Stevens-Johnson syndrome, TEN, DRESS)", "Worsening or unmasking of myasthenia gravis", "Clostridioides difficile diarrhoea; pyloric stenosis in young infants"],
        },
        "interactions": ["QT-prolonging drugs (haloperidol, ondansetron, quinolones, amiodarone): additive risk", "Warfarin: INR may rise", "Digoxin and colchicine: levels may rise", "Aluminium or magnesium antacids: take oral azithromycin apart from them"],
        "contra": ["Hypersensitivity to azithromycin, erythromycin or any macrolide", "Past cholestatic jaundice or liver dysfunction with azithromycin"],
        "cautions": ["Myasthenia gravis: avoid in crisis where an alternative exists", "Long QT, low potassium or magnesium, bradycardia", "Liver disease"],
        "boxed": [],
        "admin": ["IV: dilute to 1 mg/mL over 3 hours or 2 mg/mL over 1 hour", "Never give as an IV bolus or IM", "Oral: with or without food"],
        "monitor": ["ECG when QT risk factors are present", "Muscle and bulbar strength in myasthenia gravis", "Liver tests if symptoms develop"],
        "refs": ["r3a_icmr_rick", "r3a_azithro_iv", "pi"],
        "check": ["Breastfeeding advice rests on general teaching"],
    },

    # ------------------------------------------------------------------ TB drugs
    "isoniazid": {
        "summary": "Bactericidal first-line TB drug that enters the CSF well, so it is central to tuberculous meningitis treatment. Always given with other TB drugs; give pyridoxine to prevent neuropathy.",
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
        "renal": ["No dose change is needed", "On haemodialysis, give after the session", "Give pyridoxine: kidney failure raises the neuropathy risk"],
        "hepatic": ["Avoid in acute liver disease", "In stable chronic liver disease, use with frequent liver tests or a regimen with fewer hepatotoxic drugs", "Stop if ALT is above 3 times normal with symptoms or jaundice, or above 5 times without symptoms"],
        "pregnancy": ["Safe and recommended; give pyridoxine with it"],
        "lactation": ["Compatible with breastfeeding; give the mother pyridoxine and watch the infant for jaundice"],
        "moa": "A prodrug activated by mycobacterial KatG. The active form blocks InhA and stops mycolic acid synthesis, killing actively dividing bacilli. It is metabolised by acetylation, which varies by genotype.",
        "adverse": {
            "common": ["Liver: asymptomatic rise in transaminases", "Nerves: tingling and numbness in hands and feet", "Gut: nausea, epigastric discomfort", "Skin: rash, acne"],
            "serious": ["Hepatitis, sometimes fatal; higher with age, alcohol, slow acetylation, HIV and malnutrition", "Peripheral neuropathy", "Seizures, especially in overdose (treat with pyridoxine)", "Optic neuritis (rare); drug-induced lupus", "Severe skin reactions (Stevens-Johnson syndrome, TEN, DRESS)"],
        },
        "interactions": ["Phenytoin: metabolism inhibited, toxicity", "Carbamazepine: levels can rise markedly; monitor and reduce", "Valproate: higher risk of liver injury (monitor liver tests)", "Rifampicin: more liver injury", "Disulfiram: behavioural and coordination changes", "Azole antifungals: azole levels fall", "Paracetamol in regular high doses: more hepatotoxicity", "Tyramine and histamine-rich foods: flushing, headache, palpitations"],
        "contra": ["Previous isoniazid-induced liver injury", "Acute liver disease", "Hypersensitivity"],
        "cautions": ["Alcohol misuse, HIV, diabetes, malnutrition, kidney failure", "Epilepsy: important interactions with phenytoin and carbamazepine", "Older age"],
        "boxed": ["US label: severe and sometimes fatal hepatitis; risk rises with age and daily alcohol use"],
        "admin": ["Give on an empty stomach, 1 hour before or 2 hours after food, at the same time each day", "Give pyridoxine 10 mg daily (NTEP)", "In unconscious patients, crush the FDC and give by nasogastric tube"],
        "monitor": ["Liver tests at baseline and whenever symptoms occur; regularly in high-risk patients", "Symptoms of neuropathy", "Antiseizure medicine levels", "Weight each month, to adjust the FDC band"],
        "refs": ["r3n_isoniazid", "r3n_ats_tb2016", "r3n_who_tb4", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "d07_icmr_ptbm", "r3n_icmr_tbm", "pi"],
        "check": ["The WHO module 4 chapter gives no separate adult TBM duration; the 12-month figure follows older WHO advice and ATS", "Nasogastric administration of crushed FDCs is general teaching", "The UK SmPC allows up to 10 mg/kg in early TBM; WHO and NTEP use standard doses in adults"],
    },

    "rifampicin": {
        "summary": "Bactericidal rifamycin, core to all first-line TB regimens including tuberculous meningitis. A strong enzyme inducer: check every co-prescribed drug, including antiseizure medicines, steroids, nimodipine and anticoagulants.",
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
        "hepatic": ["Contraindicated in jaundice", "In other liver impairment do not exceed 8 mg/kg a day and check liver tests often"],
        "pregnancy": ["Use as part of standard TB treatment", "If given in the last weeks, give vitamin K to mother and newborn to prevent bleeding"],
        "lactation": ["Small amounts enter milk; compatible with breastfeeding"],
        "moa": "Blocks the beta subunit of bacterial DNA-dependent RNA polymerase, stopping transcription. It kills both active and semi-dormant bacilli. It strongly induces CYP3A4, other CYP enzymes, UGT and P-glycoprotein.",
        "adverse": {
            "common": ["Orange-red urine, sweat, tears and sputum; stains soft contact lenses", "Gut: nausea, anorexia, abdominal pain", "Skin: flushing, itch, rash", "Liver: transient rise in bilirubin or enzymes"],
            "serious": ["Hepatitis, including fatal cases", "Thrombocytopenia and purpura, mainly with intermittent dosing", "Flu-like syndrome, haemolysis, kidney injury or anaphylaxis with intermittent dosing", "Severe skin reactions (DRESS, Stevens-Johnson syndrome, TEN)", "Thrombotic microangiopathy; vitamin K-dependent bleeding"],
        },
        "interactions": ["Phenytoin, carbamazepine, lamotrigine, valproate: levels fall", "Dexamethasone and prednisolone: levels fall; consider higher steroid doses in TBM", "Nimodipine: levels fall sharply; avoid together", "Warfarin and direct oral anticoagulants: effect lost; avoid DOACs", "Hormonal contraceptives: failure; use non-hormonal methods", "Ciclosporin, tacrolimus, azoles, methadone: levels fall", "Many antiretrovirals: reduced or contraindicated", "Isoniazid and pyrazinamide: more liver injury"],
        "contra": ["Jaundice", "Hypersensitivity to rifamycins", "Saquinavir with ritonavir, and several antivirals listed in the SmPC"],
        "cautions": ["Liver disease, alcohol misuse, older age", "Paradoxical worsening of TBM (new tuberculomas, hydrocephalus) early on is not drug failure", "Enzyme induction lasts about 2 weeks after stopping"],
        "boxed": [],
        "admin": ["Empty stomach, at least 30 minutes before or 2 hours after food", "Give antacids at least 1 hour after the dose", "Warn about orange body fluids"],
        "monitor": ["Liver tests at baseline and with symptoms", "Full blood count", "Review all medicines for interactions at every new prescription", "Antiseizure medicine levels"],
        "refs": ["r3n_rifadin", "r3n_ats_tb2016", "r3n_who_tb4", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "d07_harvest", "ismp_lasa", "pi"],
        "check": ["IV rifampicin is not widely stocked in India; confirm local availability", "The nimodipine and DOAC interactions are from those drugs' labels, not the rifampicin label cited", "Steroid dose increase with rifampicin is general teaching; no fixed adjustment is given"],
    },

    "pyrazinamide": {
        "summary": "First-line TB drug that kills semi-dormant bacilli in acidic sites, allowing shorter regimens. Used in the intensive phase of every TB meningitis regimen; Indian guidance differs on whether to continue it beyond 2 months.",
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
        "hepatic": ["Contraindicated in severe liver impairment or recent hepatitis", "Often left out of regimens in chronic liver disease"],
        "pregnancy": ["Used in pregnancy in WHO and NTEP regimens; US guidance is more cautious because data are limited"],
        "lactation": ["The UK SmPC lists breastfeeding as a contraindication; WHO regards first-line TB drugs as compatible with breastfeeding"],
        "moa": "A prodrug converted inside the bacillus to pyrazinoic acid, which disrupts membrane energy and other targets in an acidic environment. It sterilises semi-dormant organisms that other drugs miss.",
        "adverse": {
            "common": ["Joints: arthralgia", "Metabolic: raised uric acid", "Gut: nausea, anorexia", "Skin: rash, photosensitivity"],
            "serious": ["Hepatotoxicity, the main dose-related risk", "Acute gout", "Severe hypersensitivity (rare)"],
        },
        "interactions": ["Isoniazid and rifampicin: additive liver injury", "Probenecid and sulfinpyrazone: uricosuric effect opposed", "Antidiabetic drugs: check glucose more often", "Alcohol: avoid"],
        "contra": ["Severe liver impairment, acute liver disease, or hepatitis within the past 6 months", "Acute porphyria", "Acute gout or marked hyperuricaemia", "Hypersensitivity"],
        "cautions": ["Diabetes", "History of gout", "Kidney impairment"],
        "boxed": [],
        "admin": ["Once daily, with or without food", "Part of the intensive-phase FDC in India"],
        "monitor": ["Liver tests at baseline and with symptoms; every 2 to 4 weeks in high-risk patients", "Uric acid if joint pain develops", "Glucose in diabetes"],
        "refs": ["r3n_pyrazinamide", "r3n_ats_tb2016", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "r3n_icmr_tbm", "pi"],
        "check": ["WHO view on breastfeeding is general teaching; not from a cited document"],
    },

    "ethambutol": {
        "summary": "First-line TB drug used to protect the companion drugs from resistance. Its key risk is optic neuropathy, which is hard to detect in unconscious patients with TB meningitis and in young children.",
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
        "renal": ["Toxicity more likely as it is cleared by the kidney", "Creatinine clearance below 30 mL/min or haemodialysis: 15 to 25 mg/kg three times a week, after dialysis (ATS)"],
        "hepatic": ["No dose change; useful in regimens for patients with liver disease"],
        "pregnancy": ["It is safe in pregnancy"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "Inhibits mycobacterial arabinosyl transferases, blocking arabinogalactan synthesis in the cell wall. Mainly bacteriostatic; enters CSF only when the meninges are inflamed.",
        "adverse": {
            "common": ["Gut: nausea, abdominal pain", "Metabolic: raised uric acid", "Headache, dizziness"],
            "serious": ["Optic neuropathy: blurred vision, central scotoma, red-green colour loss; dose and duration related", "Peripheral neuropathy", "Hypersensitivity and rash; thrombocytopenia (rare)"],
        },
        "interactions": ["Aluminium hydroxide antacids: reduce absorption; separate doses"],
        "contra": ["Existing optic neuritis, unless benefit clearly outweighs risk", "Patients who cannot report visual change, unless benefit clearly outweighs risk", "Hypersensitivity"],
        "cautions": ["Kidney impairment", "Young children and unconscious patients", "Diabetic or other existing eye disease"],
        "boxed": [],
        "admin": ["Once daily, with food if it upsets the stomach", "Tell patients to stop and report at once if vision changes"],
        "monitor": ["Baseline acuity, colour vision (Ishihara), fields and fundi, each eye separately", "Ask about vision at every visit; repeat testing monthly at higher doses or in kidney impairment", "Kidney function"],
        "refs": ["r3n_ethambutol", "r3n_ats_tb2016", "d07_who_tb5", "d07_ntep_stw", "d07_ntep_paed", "r3n_icmr_tbm", "pi"],
        "check": ["Monthly eye checks at higher doses or in kidney impairment is general teaching"],
    },

    # ------------------------------------------------------------------ antiparasitics
    "albendazole": {
        "summary": "Benzimidazole anthelmintic used for viable parenchymal neurocysticercosis, given with corticosteroids, and for hydatid disease. Never start it before raised intracranial pressure is controlled.",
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
        "renal": ["No dose change is described"],
        "hepatic": ["Higher levels and more hepatotoxicity; check liver tests closely and stop if enzymes rise markedly"],
        "pregnancy": ["Avoid: teratogenic in animals", "Do a pregnancy test before treatment and use effective contraception during and after it"],
        "lactation": ["Small amounts enter milk; single deworming doses are acceptable, and longer courses need specialist judgement"],
        "moa": "Binds parasite beta-tubulin and blocks microtubule assembly, so glucose uptake fails and the parasite dies. Its active metabolite, albendazole sulfoxide, reaches the brain and cysts.",
        "adverse": {
            "common": ["Neurological: headache and dizziness, often from cyst inflammation", "Gut: abdominal pain, nausea", "Liver: raised enzymes", "Hair: reversible thinning with long courses"],
            "serious": ["Seizures, raised intracranial pressure or new deficit as cysts die", "Bone marrow suppression (agranulocytosis, pancytopenia), including fatal cases", "Hepatitis", "Retinal damage when retinal cysts are present", "Severe skin reactions (rare)"],
        },
        "interactions": ["Dexamethasone: albendazole sulfoxide levels about 56% higher", "Praziquantel: sulfoxide exposure about 50% higher", "Cimetidine: higher levels in bile and cyst fluid", "Carbamazepine, phenytoin and phenobarbital: may lower levels", "Theophylline: check levels"],
        "contra": ["Hypersensitivity to benzimidazoles", "Neurocysticercosis with untreated hydrocephalus or diffuse cerebral oedema (Infectious Diseases Society of America)"],
        "cautions": ["Liver disease", "Low blood counts", "Ocular cysticercosis: examine the fundi first; eye cysts need surgery"],
        "boxed": [],
        "admin": ["Take with a fatty meal to improve absorption", "Tablets may be crushed or chewed for children", "Continue antiseizure medicine throughout"],
        "monitor": ["Fundoscopy before treatment", "Full blood count and liver tests at the start and every 2 weeks on long courses", "Neurological status and seizures during treatment", "Repeat MRI at about 6 months to judge cyst resolution"],
        "refs": ["r3n_albenza", "r3n_idsa_ncc", "pi"],
        "check": ["Deworming doses follow India's National Deworming Day practice, not a cited source", "Contraception duration after the last dose varies between label versions; check the current label", "Repeat MRI at about 6 months is general teaching"],
    },

    "praziquantel": {
        "summary": "Anthelmintic for schistosomiasis and liver flukes, used off-label with albendazole in neurocysticercosis with more than 2 viable cysts. Rifampicin and enzyme-inducing drugs can make it ineffective.",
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
        "hepatic": ["Moderate or severe impairment (Child-Pugh B or C): higher, longer exposure; use with care"],
        "pregnancy": ["Limited human data; WHO supports treating schistosomiasis in pregnancy", "Neurocysticercosis treatment is usually deferred until after delivery"],
        "lactation": ["Enters milk; older labels advise not breastfeeding on the day of treatment and for 72 hours after"],
        "moa": "Increases calcium entry into parasite cells, causing spastic paralysis and damage to the outer tegument, which exposes the parasite to host immunity.",
        "adverse": {
            "common": ["Neurological: headache, dizziness, drowsiness", "Gut: abdominal pain, nausea", "General: malaise, fever, urticaria"],
            "serious": ["Worsening of neurological symptoms in cysticercosis (seizures, raised pressure)", "Arrhythmias such as bradycardia and heart block", "Hypersensitivity reactions"],
        },
        "interactions": ["Rifampicin: contraindicated; levels may become undetectable", "Phenytoin, carbamazepine, phenobarbital, efavirenz: lower levels; avoid or expect reduced effect", "Dexamethasone: may lower levels", "Cimetidine, ketoconazole, itraconazole, erythromycin, grapefruit juice: raise levels"],
        "contra": ["Ocular cysticercosis (risk of permanent eye damage)", "Taking strong CYP3A inducers such as rifampicin", "Hypersensitivity"],
        "cautions": ["Liver impairment", "Arrhythmia", "Epilepsy and cerebral cysticercosis: treat in hospital"],
        "boxed": [],
        "admin": ["Swallow whole with water during a meal; the tablets taste bitter", "Space doses 4 to 6 hours apart", "No driving or machinery on the day of treatment and the next day"],
        "monitor": ["Neurological status in hospital during neurocysticercosis treatment", "Heart rhythm in patients with heart disease"],
        "refs": ["r3n_biltricide", "r3n_idsa_ncc", "pi"],
        "check": ["The lower age limit for paediatric use differs between labels; check the product", "Dexamethasone lowering praziquantel levels rests on pharmacokinetic studies, not the cited label"],
    },

    "pyrimethamine": {
        "summary": "Folate antagonist given with sulfadiazine (or clindamycin) and folinic acid for cerebral toxoplasmosis, mostly in people with HIV. Folinic acid, not folic acid, protects the marrow.",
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
        "renal": ["No specific dose change; sulfadiazine needs dose adjustment and good hydration"],
        "hepatic": ["Use with care in liver impairment"],
        "pregnancy": ["Teratogenic in animals; avoid in the first trimester where possible", "Toxoplasmosis in pregnancy needs specialist care; always give leucovorin"],
        "lactation": ["Enters breast milk; weigh benefit, and watch the infant for marrow effects"],
        "moa": "Inhibits protozoal dihydrofolate reductase. With a sulfonamide it blocks two steps of folate synthesis, killing Toxoplasma tachyzoites. At treatment doses it also blocks human folate use.",
        "adverse": {
            "common": ["Blood: macrocytic anaemia, low white cells and platelets", "Gut: nausea, anorexia, glossitis", "Skin: rash"],
            "serious": ["Severe bone marrow suppression", "Severe skin reactions, mostly from the sulfonamide partner", "Seizures, especially in overdose or epilepsy"],
        },
        "interactions": ["Sulfonamides, co-trimoxazole, zidovudine, methotrexate, proguanil: more marrow suppression", "Lorazepam: mild hepatotoxicity reported", "Folic acid: can reduce efficacy; use folinic acid"],
        "contra": ["Megaloblastic anaemia from folate deficiency", "Hypersensitivity"],
        "cautions": ["Seizure disorders: start with a smaller dose", "Possible folate deficiency, kidney or liver impairment", "G6PD deficiency (with sulfadiazine)"],
        "boxed": [],
        "admin": ["Take with food to reduce nausea", "Drink plenty of fluid with sulfadiazine to prevent crystalluria", "Single-agent pyrimethamine is hard to obtain in India; co-trimoxazole is often used instead"],
        "monitor": ["Full blood count twice weekly at high doses", "Creatinine and urine (sulfadiazine)", "Clinical and imaging response at 2 to 3 weeks"],
        "refs": ["r3n_pyrimethamine", "r3n_nih_toxo", "pi"],
        "check": ["Paediatric doses are from the NIH paediatric opportunistic infection guideline, not a cited source", "Availability of single-agent pyrimethamine in India is from practice reports"],
    },

    "artesunate": {
        "summary": "Injectable artemisinin and first-line treatment for severe and cerebral malaria in adults, children and pregnancy. Follow with a full course of oral artemisinin combination therapy.",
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
        "pregnancy": ["Use for severe malaria in any trimester; do not delay treatment", "Uncomplicated malaria in the first trimester: national malaria guideline 2013 advises oral quinine for 7 days"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "Converted quickly to dihydroartemisinin. Its endoperoxide bridge reacts with haem iron to form free radicals that kill blood-stage parasites, including young ring forms, faster than quinine.",
        "adverse": {
            "common": ["Blood: fall in haemoglobin, low reticulocyte count early", "Gut: nausea, vomiting", "Dizziness, rash"],
            "serious": ["Delayed post-artesunate haemolysis, 7 or more days after starting", "Hypersensitivity, including anaphylaxis", "Acute kidney injury, haemoglobinuria and jaundice (in severe malaria trials)"],
        },
        "interactions": ["Strong UGT inducers, ritonavir and nevirapine: may lower dihydroartemisinin levels", "Strong UGT inhibitors: may raise dihydroartemisinin exposure"],
        "contra": ["Known serious hypersensitivity to artesunate"],
        "cautions": ["Check G6PD before primaquine", "Hypoglycaemia is common in cerebral malaria (and with quinine); check glucose often"],
        "boxed": [],
        "admin": ["US product: reconstitute 110 mg vial to 10 mg/mL; slow IV bolus over 1 to 2 minutes; use within 1.5 hours", "60 mg vial (WHO and Indian products): dissolve in 1 mL 5% sodium bicarbonate, then dilute with saline or 5% glucose", "Not as a continuous infusion"],
        "monitor": ["Haemoglobin weekly for 4 weeks after treatment (CDC)", "Parasite count every 12 to 24 hours", "Glucose, kidney function and conscious level in cerebral malaria"],
        "refs": ["r3n_artesunate", "r3n_who_malaria", "r3n_cdc_malaria", "d07_nvbdcp2013", "pi"],
        "check": ["60 mg vial reconstitution steps follow the WHO-prequalified product insert as usually described; check the insert of the product in use", "WHO now also allows artemether-lumefantrine in the first trimester; national malaria guideline 2013 has not been checked for an update"],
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
        "renal": ["Use a sucrose-free product at the slowest practical rate", "Ensure good hydration; avoid loop diuretics", "Check creatinine before and after each course"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Widely used; IgG crosses the placenta mainly in the third trimester", "No harmful effects are expected from clinical experience"],
        "lactation": ["Compatible; immunoglobulin in milk may protect the infant"],
        "moa": "Saturates the neonatal Fc receptor so pathogenic IgG is broken down faster. It also blocks Fc receptors on immune cells, neutralises autoantibodies through anti-idiotypes and inhibits complement.",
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
        "boxed": ["US labels: thrombosis may occur; kidney dysfunction and failure, mainly with sucrose-containing products; use the minimum dose and rate in at-risk patients"],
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
        "summary": "Human antitoxin given IM for tetanus-prone wounds in incompletely immunised people and as part of treatment of established tetanus. It neutralises circulating toxin only, not toxin already bound to nerves.",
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
        "pregnancy": ["Give if clearly needed; no animal studies, but human immunoglobulins have long use in pregnancy"],
        "lactation": ["No known risk to the breastfed infant"],
        "moa": "Supplies preformed human IgG antibodies that bind and neutralise circulating tetanospasmin before it enters nerve terminals. It gives passive immunity for about 3 to 4 weeks.",
        "adverse": {
            "common": ["Injection site: pain, tenderness, stiffness", "Low-grade fever"],
            "serious": ["Anaphylaxis (rare)", "Severe hypotension and anaphylaxis-like reaction if given IV by mistake"],
        },
        "interactions": ["Live viral vaccines (measles, mumps, rubella): defer for about 3 months", "Tetanus toxoid: can be given at the same visit at a different site"],
        "contra": ["None known (label)"],
        "cautions": ["Severe thrombocytopenia or coagulation disorder: use only if benefit outweighs risk", "Previous systemic reaction to human immunoglobulin"],
        "boxed": [],
        "admin": ["IM only, into the deltoid or lateral thigh; avoid the buttock (sciatic nerve)", "Aspirate first to avoid a vessel", "Use a separate syringe and limb from the toxoid", "Where human TIG is unavailable, some Indian centres still use equine antitetanus serum after a sensitivity test"],
        "monitor": ["In tetanus: spasms, airway, autonomic instability", "Injection site"],
        "refs": ["r3a_hypertet", "r3a_cdc_tetanus", "pi"],
        "check": ["Intrathecal TIG has been studied in India and elsewhere but is not standard; not covered here", "Equine antitetanus serum use and dosing in India rests on practice, not a cited source"],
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
        "renal": ["Excreted largely unchanged in urine: lower doses may be needed; titrate to effect"],
        "hepatic": ["No dose change is described"],
        "pregnancy": ["No harm to pregnancy seen in myasthenia; avoid excessive doses", "IV anticholinesterases can trigger uterine contractions late in pregnancy", "Watch the newborn for transient neonatal myasthenia"],
        "lactation": ["Only negligible amounts enter milk; compatible with breastfeeding"],
        "moa": "Reversibly inhibits acetylcholinesterase at the neuromuscular junction, so acetylcholine lasts longer and activates more of the remaining receptors. It is a quaternary amine and does not cross into the brain.",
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
        "check": ["The oral pyridostigmine to neostigmine conversion is general teaching; check against local guidance", "Starting dose of 30 to 60 mg 3 to 4 times daily and holding during ventilation are general teaching"],
    },

    "azathioprine": {
        "summary": "Oral purine antimetabolite used as a steroid-sparing immunosuppressant in myasthenia gravis, NMOSD and other neuroimmune disease. Full effect takes 6 to 18 months; check TPMT and monitor blood counts.",
        "adult": [
            {"for": "Myasthenia gravis, NMOSD and other neuroimmune disease (off-label)", "routes": [
                {"route": "Oral", "lines": ["Target 2 to 3 mg/kg a day; SmPC range for autoimmune disease 1 to 3 mg/kg a day", "Start 50 mg daily and increase by 50 mg every 1 to 2 weeks", "Keep steroids until it takes effect, then taper to the lowest effective dose"]},
                {"route": "TPMT result", "lines": ["Intermediate activity: start at a reduced dose", "Very low or absent activity: avoid"]},
                {"route": "With allopurinol", "lines": ["Cut azathioprine to one quarter of the usual dose"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Used by paediatric specialists at similar mg/kg doses; no neurological licence.",
        "renal": ["Consider a lower dose and monitor blood counts closely"],
        "hepatic": ["Consider a lower dose; check liver tests often"],
        "pregnancy": ["Crosses the placenta; use only if benefit outweighs risk", "Often continued in pregnancy for autoimmune disease under specialist care"],
        "lactation": ["Small amounts of metabolite enter milk; often considered compatible; check the infant's blood count if concerned"],
        "moa": "A prodrug of 6-mercaptopurine. Its thioguanine nucleotides block purine synthesis and induce apoptosis of activated T and B lymphocytes, reducing autoantibody production.",
        "adverse": {
            "common": ["Gut: nausea, vomiting (take with food)", "Blood: leucopenia", "Flu-like hypersensitivity: fever, rash, myalgia in the first weeks"],
            "serious": ["Bone marrow suppression, including aplastic anaemia", "Serious infections, including viral and opportunistic", "Hepatotoxicity, including non-cirrhotic portal hypertension", "Pancreatitis", "Skin cancer and lymphoma with long-term use", "Progressive multifocal leukoencephalopathy (very rare)"],
        },
        "interactions": ["Allopurinol and febuxostat: severe myelosuppression; reduce dose to 25% with allopurinol, avoid febuxostat", "Other myelosuppressants and co-trimoxazole: additive marrow toxicity", "Aminosalicylates (mesalazine, sulfasalazine): may need lower azathioprine doses", "Warfarin: effect may fall", "Non-depolarising neuromuscular blockers: effect opposed; suxamethonium potentiated", "Live vaccines: avoid during treatment and for 3 months after"],
        "contra": ["Hypersensitivity to azathioprine or 6-mercaptopurine"],
        "cautions": ["Low TPMT or NUDT15 activity", "Hepatitis B carriers and patients without varicella immunity", "Sun exposure: use sun protection"],
        "boxed": ["US label: long-term immunosuppression raises the risk of malignancy, including lymphoma and hepatosplenic T-cell lymphoma"],
        "admin": ["Take with or after food; swallow whole and do not split", "Handle as a cytotoxic drug"],
        "monitor": ["Full blood count weekly for 8 weeks, then at least every 3 months", "Liver tests regularly", "TPMT (and NUDT15 where available) before starting", "Skin checks with long-term use"],
        "refs": ["r3n_azathioprine", "r3n_mg2016", "mg_consensus", "p3_kumpfel2023", "pi"],
        "check": ["Starting dose and titration steps are general teaching", "TPMT-based dose reduction amounts follow pharmacogenetic guidance not cited here", "Breastfeeding compatibility rests on secondary sources"],
    },

    "mycophenolate-mofetil": {
        "summary": "Oral immunosuppressant used off-label as a steroid-sparing agent in myasthenia gravis, NMOSD and other neuroimmune disease. A major teratogen: strict contraception is essential.",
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
        "renal": ["GFR below 25 mL/min/1.73 m2: avoid more than 1 g twice daily"],
        "hepatic": ["No change needed in stable liver disease; monitor"],
        "pregnancy": ["Contraindicated: miscarriage and major malformations (ear, face, heart)", "Two negative pregnancy tests 8 to 10 days apart before starting"],
        "lactation": ["It is contraindicated"],
        "moa": "Its active form, mycophenolic acid, inhibits inosine monophosphate dehydrogenase. Lymphocytes depend on this pathway for guanine synthesis, so T and B cell proliferation is selectively reduced.",
        "adverse": {
            "common": ["Gut: diarrhoea, nausea, vomiting, abdominal pain", "Blood: leucopenia, anaemia", "Infections: urinary, respiratory, herpes"],
            "serious": ["Serious and opportunistic infections, including CMV", "Progressive multifocal leukoencephalopathy", "Pure red cell aplasia; severe neutropenia", "Hypogammaglobulinaemia and bronchiectasis", "Lymphoma and skin cancer"],
        },
        "interactions": ["Azathioprine: do not combine", "Aciclovir, ganciclovir and valganciclovir: both levels rise", "Proton pump inhibitors and antacids: lower exposure", "Colestyramine and sevelamer: reduce absorption", "Rifampicin: lowers exposure", "Live vaccines: avoid"],
        "contra": ["Pregnancy, unless no suitable alternative", "Breastfeeding", "Women of childbearing potential without highly effective contraception", "Hypersensitivity"],
        "cautions": ["Active gut disease", "Hepatitis B or C carriers", "Recurrent infection"],
        "boxed": ["US label: embryofetal toxicity, malignancies and serious infections"],
        "admin": ["Take at regular 12-hour intervals; do not crush tablets", "Highly effective contraception before, during and for 6 weeks after (women); men or partners for 90 days after", "No blood donation during and for 6 weeks after"],
        "monitor": ["Full blood count weekly for a month, twice monthly for 2 months, then monthly in year 1", "Pregnancy tests", "Immunoglobulins if infections recur", "New neurological symptoms (PML)"],
        "refs": ["r3n_cellcept", "mg_consensus", "r3n_mg2016", "p3_kumpfel2023", "pi"],
        "check": ["Neurological starting dose and titration are general teaching", "Hepatic advice is general teaching"],
    },

    "rituximab": {
        "summary": "Anti-CD20 monoclonal antibody that depletes B cells. In neurology it is used off-label for NMOSD, MuSK and refractory myasthenia gravis and autoimmune encephalitis. Screen for hepatitis B first.",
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
        "hepatic": ["No data; hepatitis B reactivation can cause fulminant hepatitis"],
        "pregnancy": ["Avoid; effective contraception during and for 12 months after the last dose", "Exposed newborns may have B-cell depletion; delay their live vaccines"],
        "lactation": ["IgG passes into milk in small amounts and is poorly absorbed; data are limited"],
        "moa": "Binds CD20 on pre-B and mature B cells and kills them by complement, antibody-dependent cytotoxicity and apoptosis. Plasma cells lack CD20, so existing antibody levels fall only slowly.",
        "adverse": {
            "common": ["Infusion reactions: fever, rigors, rash, hypotension, mostly with the first dose", "Infections: respiratory and urinary", "Blood: neutropenia"],
            "serious": ["Severe infusion reactions, bronchospasm, cardiac events", "Hepatitis B reactivation", "Progressive multifocal leukoencephalopathy", "Late-onset neutropenia; hypogammaglobulinaemia", "Severe mucocutaneous reactions (rare); interstitial lung disease"],
        },
        "interactions": ["Live vaccines: avoid; give non-live vaccines at least 4 weeks before the first dose", "Antihypertensives: consider holding for 12 hours before infusion", "Other immunosuppressants: additive infection risk"],
        "contra": ["Active severe infection", "Severely immunocompromised state", "Severe heart failure (NYHA IV) or uncontrolled heart disease", "Hypersensitivity to rituximab or murine proteins"],
        "cautions": ["Hepatitis B core antibody positive: give antiviral prophylaxis", "Low immunoglobulins before treatment", "Heart disease"],
        "boxed": ["US label: fatal infusion reactions, severe mucocutaneous reactions, hepatitis B reactivation and progressive multifocal leukoencephalopathy"],
        "admin": ["Premedicate with paracetamol, an antihistamine and methylprednisolone 100 mg IV, finished 30 minutes before", "First infusion: start 50 mg/h, increase by 50 mg/h every 30 minutes to 400 mg/h", "Later infusions: start 100 mg/h, increase by 100 mg/h every 30 minutes to 400 mg/h", "India: several biosimilars are available and widely used"],
        "monitor": ["Hepatitis B surface antigen and core antibody before treatment", "Immunoglobulins before each course", "Observations during infusion", "CD19 B-cell counts to time re-dosing in NMOSD", "Neutrophils if fever develops"],
        "refs": ["r3n_mabthera", "mg_consensus", "p3_kumpfel2023", "p3_abboud2021", "pi"],
        "check": ["Lower-dose regimens (for example 100 to 500 mg) used in some Indian centres for NMOSD or myasthenia rest on observational studies, not on cited guidance"],
    },

    "efgartigimod": {
        "summary": "Neonatal Fc receptor blocker that lowers IgG, including pathogenic autoantibodies. Licensed for AChR antibody positive generalised myasthenia gravis and, as a subcutaneous product, for CIDP.",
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
        "renal": ["No change in mild impairment; very limited data in moderate or severe impairment"],
        "hepatic": ["There are no data"],
        "pregnancy": ["No human data; use only if benefit outweighs risk", "Expect lower passive antibody protection in the newborn after third-trimester exposure"],
        "lactation": ["No human data; use only if benefit outweighs risk"],
        "moa": "A modified IgG1 Fc fragment that binds the neonatal Fc receptor and stops it recycling IgG. IgG, including autoantibodies, is then degraded faster; levels fall by about 60 to 70%.",
        "adverse": {
            "common": ["Injection site reactions (subcutaneous)", "Infections: upper respiratory, urinary, bronchitis", "Headache, nausea, myalgia"],
            "serious": ["Hypersensitivity, including anaphylaxis", "Serious infection"],
        },
        "interactions": ["IVIg and IgG monoclonal antibodies: their levels fall; start them at least 2 weeks after the last dose", "Plasma exchange and immunoadsorption: remove efgartigimod", "Live vaccines: not recommended; give at least 4 weeks before or 2 weeks after treatment"],
        "contra": ["Hypersensitivity to efgartigimod or excipients"],
        "cautions": ["Active serious infection: consider delaying", "Myasthenic crisis (MGFA class V): not studied", "Reducing other myasthenia treatments: monitor closely"],
        "boxed": [],
        "admin": ["IV: dilute in saline and infuse over 1 hour through a 0.2 micron filter", "Subcutaneous: inject over 20 to 30 seconds into the abdomen; never IV", "Observe for 30 to 60 minutes after early doses", "Check current availability and approval in India"],
        "monitor": ["Signs of infection", "Hypersensitivity during and after dosing", "Myasthenia or INCAT scores to time further cycles"],
        "refs": ["r3n_vyvgart", "d07_vyvgart_sc", "pi"],
        "check": ["The in-line filter detail and the size of IgG reduction are from general product information, not confirmed in the cited SmPC text"],
    },

    "cyclophosphamide": {
        "summary": "Alkylating agent used as IV pulse therapy for severe or refractory neuroimmune disease, such as autoimmune encephalitis, CNS vasculitis and neuropsychiatric lupus. It is cytotoxic, with marrow, bladder and fertility risks.",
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
        "renal": ["GFR below 10 mL/min: reduce dose by half", "Dialysable; give after haemodialysis"],
        "hepatic": ["Bilirubin 3.1 to 5 mg/dL: reduce dose by a quarter", "Severe impairment may reduce activation"],
        "pregnancy": ["Teratogenic and fetotoxic; avoid, especially in the first trimester", "Contraception for 12 months after treatment (women) and 6 months (men)"],
        "lactation": ["It is contraindicated"],
        "moa": "A prodrug activated in the liver to phosphoramide mustard, which cross-links DNA and kills dividing cells. Lymphocytes, especially B cells, are very sensitive, which gives strong immunosuppression.",
        "adverse": {
            "common": ["Gut: nausea and vomiting", "Hair: alopecia", "Blood: leucopenia, lowest at 1 to 2 weeks", "Amenorrhoea"],
            "serious": ["Serious infection, including Pneumocystis", "Haemorrhagic cystitis; bladder cancer later", "Infertility in both sexes", "Hyponatraemia (SIADH)", "Cardiotoxicity at high doses; pulmonary toxicity", "Secondary malignancy, including leukaemia"],
        },
        "interactions": ["Allopurinol, azathioprine and other myelosuppressants: more marrow toxicity", "Azole antifungals, ciprofloxacin and CYP inducers or inhibitors: change activation", "Suxamethonium: prolonged apnoea if given within 10 days", "Anthracyclines: more cardiotoxicity", "Live vaccines: avoid"],
        "contra": ["Acute infection or urinary tract infection", "Existing marrow failure", "Urinary outflow obstruction or acute urothelial toxicity", "Breastfeeding", "Hypersensitivity"],
        "cautions": ["Diabetes, kidney or liver impairment", "Previous radiotherapy or cardiotoxic drugs", "Fertility: counsel and offer sperm or oocyte preservation"],
        "boxed": [],
        "admin": ["Infuse in saline over 30 minutes to 2 hours, preferably in the morning", "Hydrate well before and for 24 hours after; empty the bladder often", "Give mesna and antiemetics per local protocol", "Prepare and handle as a cytotoxic"],
        "monitor": ["Full blood count before each pulse and at 10 to 14 days", "Urine for blood", "Sodium, creatinine and liver tests", "Signs of infection"],
        "refs": ["r3n_cyclophosphamide", "p3_abboud2021", "ismp_high", "pi"],
        "check": ["Nadir blood count timing and Pneumocystis prophylaxis practice rest on general teaching"],
    },

    # ------------------------------------------------------------------ MS disease-modifying therapies
    "interferon-beta-1a": {
        "summary": "Injected immunomodulatory cytokine for relapsing multiple sclerosis. A long-established, modestly effective option that is safe in pregnancy and breastfeeding.",
        "adult": [
            {"for": "Relapsing MS: Rebif (subcutaneous)", "routes": [
                {"route": "Subcutaneous", "lines": ["44 micrograms three times a week, on the same days, at least 48 hours apart", "Titrate: 8.8 micrograms for 2 weeks, 22 micrograms for 2 weeks, then 44 micrograms", "22 micrograms three times a week if the higher dose is not tolerated"]},
            ]},
            {"for": "Relapsing MS: Avonex (intramuscular)", "routes": [
                {"route": "Intramuscular", "lines": ["30 micrograms once a week", "Optional titration in quarter-dose steps to full dose by week 4"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No dosing recommendation under 18 years; adolescent safety data look similar to adults.",
        "renal": ["Use with care in severe kidney impairment; check kidney function"],
        "hepatic": ["Use with care in liver disease; check liver tests"],
        "pregnancy": ["Registry data show no rise in major malformations; may be used if clinically needed"],
        "lactation": ["Negligible amounts in milk; can be used while breastfeeding"],
        "moa": "Binds type I interferon receptors and shifts immune responses: fewer pro-inflammatory cytokines, less T cell activation and reduced migration of immune cells across the blood-brain barrier.",
        "adverse": {
            "common": ["Flu-like symptoms after injection, mostly in the first months", "Injection site reactions (Rebif)", "Raised liver enzymes, low white cells", "Headache, depression"],
            "serious": ["Severe liver injury (rare)", "Depression and suicidal thoughts", "Thrombotic microangiopathy and nephrotic syndrome", "Thyroid dysfunction", "Injection site necrosis; seizures; worsening heart failure"],
        },
        "interactions": ["Other hepatotoxic drugs: additive liver injury", "Myelosuppressive drugs: more cytopenias", "Antiseizure medicines: use with care in epilepsy"],
        "contra": ["Current severe depression or suicidal ideation", "Hypersensitivity to interferon beta"],
        "cautions": ["History of depression or seizures", "Heart disease", "Thyroid, liver or kidney disease"],
        "boxed": [],
        "admin": ["Take paracetamol or ibuprofen before each injection and for 24 hours after", "Inject in the evening to sleep through flu-like effects", "Rotate sites; let syringes reach room temperature first"],
        "monitor": ["Blood counts and liver tests at 1, 3 and 6 months, then periodically", "Thyroid function at baseline and every 6 to 12 months if abnormal", "Kidney function, urine protein and blood pressure", "Mood"],
        "refs": ["r3n_rebif", "d07_avonex", "nice_ms", "pi"],
        "check": ["Evening injection advice is general teaching"],
    },

    "glatiramer": {
        "summary": "Synthetic polypeptide injected subcutaneously for relapsing multiple sclerosis. It has no important drug interactions and can be used in pregnancy and breastfeeding.",
        "adult": [
            {"for": "Relapsing MS", "routes": [
                {"route": "Subcutaneous (40 mg/mL)", "lines": ["40 mg three times a week, at least 48 hours apart"]},
                {"route": "Subcutaneous (20 mg/mL)", "lines": ["20 mg once daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not recommended under 12 years; limited data in adolescents suggest a safety profile similar to adults.",
        "renal": ["Not studied; monitor kidney function in impairment"],
        "hepatic": ["Not studied; stop if significant liver injury occurs"],
        "pregnancy": ["Can be used if clinically needed (UK SmPC)"],
        "lactation": ["Can be used while breastfeeding (UK SmPC)"],
        "moa": "A random polymer of four amino acids resembling myelin basic protein. It shifts T cells towards a regulatory, anti-inflammatory type that dampens inflammation in the CNS.",
        "adverse": {
            "common": ["Injection site: redness, pain, lumps, itching", "Immediate post-injection reaction: flushing, chest tightness, palpitations, breathlessness for minutes", "Lipoatrophy at injection sites", "Rash, anxiety"],
            "serious": ["Anaphylaxis, which can occur months to years after starting", "Skin necrosis at injection sites", "Drug-induced liver injury (rare)"],
        },
        "interactions": ["No important pharmacokinetic interactions described"],
        "contra": ["Hypersensitivity to glatiramer acetate or mannitol"],
        "cautions": ["Previous severe post-injection reaction", "Heart disease (the post-injection reaction can mimic angina)", "Liver disease"],
        "boxed": [],
        "admin": ["Rotate sites (abdomen, thigh, arm, hip); let the syringe warm first", "Warn patients that the post-injection reaction is self-limiting; stop if it is severe"],
        "monitor": ["Injection sites", "Liver tests if symptoms suggest liver injury", "Kidney function in kidney impairment"],
        "refs": ["r3n_copaxone", "nice_ms", "pi"],
        "check": ["Hepatic and renal advice beyond monitoring rests on general teaching"],
    },

    "dimethyl-fumarate": {
        "summary": "Oral disease-modifying therapy for relapsing multiple sclerosis. Flushing and gut upset are common early; lymphopenia raises the risk of progressive multifocal leukoencephalopathy.",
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
        "renal": ["No dose change; use with care in severe impairment", "Check kidney function before starting, at 3 and 6 months, then every 6 to 12 months"],
        "hepatic": ["No dose change; use with care in severe impairment"],
        "pregnancy": ["Preferably avoid; use only if clearly needed"],
        "lactation": ["Unknown if it enters milk; choose between stopping breastfeeding or the drug"],
        "moa": "Converted to monomethyl fumarate, which activates the Nrf2 antioxidant pathway and the HCA2 receptor. It shifts immune cells to an anti-inflammatory profile and lowers lymphocyte counts.",
        "adverse": {
            "common": ["Flushing, mostly in the first month", "Gut: diarrhoea, nausea, abdominal pain", "Blood: lymphopenia", "Liver: raised enzymes; urine: proteinuria"],
            "serious": ["Progressive multifocal leukoencephalopathy, especially with prolonged lymphopenia", "Herpes zoster and other serious infections", "Drug-induced liver injury", "Anaphylaxis and angioedema; Fanconi syndrome (rare)"],
        },
        "interactions": ["Other fumaric acid derivatives: avoid", "Nephrotoxic drugs (aminoglycosides, diuretics, NSAIDs, lithium): more kidney effects", "Live vaccines: generally not recommended", "Strong alcohol within an hour of a dose: more gut upset"],
        "contra": ["Suspected or confirmed progressive multifocal leukoencephalopathy", "Hypersensitivity"],
        "cautions": ["Severe lymphopenia: do not start", "Severe kidney or liver impairment", "Severe active gut disease"],
        "boxed": [],
        "admin": ["Take with food; swallow capsules whole", "A short course of 75 mg non-enteric-coated aspirin before doses may reduce flushing"],
        "monitor": ["Full blood count with lymphocytes before starting and every 3 months", "Stop if lymphocytes stay below 0.5 x 10^9/L for over 6 months", "Kidney and liver tests", "Baseline MRI within 3 months before starting"],
        "refs": ["r3n_tecfidera", "nice_ms", "pi"],
    },

    "teriflunomide": {
        "summary": "Once-daily oral disease-modifying therapy for relapsing multiple sclerosis, widely used in India. It is teratogenic and stays in the body for up to 2 years unless washed out.",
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
        "renal": ["No change if not on dialysis", "Contraindicated in severe kidney impairment on dialysis"],
        "hepatic": ["No dose change is needed in mild or moderate impairment", "Contraindicated in severe impairment (Child-Pugh C)"],
        "pregnancy": ["Contraindicated; exclude pregnancy before starting and use reliable contraception", "Before conception, confirm plasma level below 0.02 mg/L on 2 tests 14 days apart, or do accelerated elimination"],
        "lactation": ["It is contraindicated"],
        "moa": "The active metabolite of leflunomide. It inhibits dihydroorotate dehydrogenase, blocking de novo pyrimidine synthesis, so rapidly dividing activated T and B cells proliferate less.",
        "adverse": {
            "common": ["Liver: raised ALT", "Hair thinning, mostly in the first 6 months", "Gut: diarrhoea, nausea", "Blood pressure rise; paraesthesia"],
            "serious": ["Drug-induced liver injury", "Peripheral neuropathy", "Interstitial lung disease", "Severe skin reactions (Stevens-Johnson syndrome, TEN, DRESS)", "Serious infections, including TB reactivation"],
        },
        "interactions": ["Rifampicin and other strong inducers: exposure about 40% lower", "Warfarin: INR falls; monitor", "Rosuvastatin: halve the dose", "Oral contraceptives: hormone levels rise", "Leflunomide: do not combine", "Colestyramine or charcoal: lower levels (unless washout is intended)"],
        "contra": ["Pregnancy, and women not using reliable contraception", "Breastfeeding", "Severe liver impairment", "Severe immunodeficiency, marked cytopenias or severe active infection", "Severe kidney impairment on dialysis; severe hypoproteinaemia"],
        "cautions": ["Latent TB: screen and treat first", "Hypertension", "Diabetes or other risk of neuropathy"],
        "boxed": ["US label: hepatotoxicity and embryofetal toxicity"],
        "admin": ["Once daily at the same time", "Wait about 3.5 months after stopping before another DMT, unless accelerated elimination is used"],
        "monitor": ["ALT every 4 weeks for the first 6 months, then regularly", "Blood pressure", "Full blood count before starting and as indicated", "Latent TB screening before starting"],
        "refs": ["r3n_teriflunomide", "d07_aubagio_ema", "nice_ms", "pi"],
    },
}
