# -*- coding: utf-8 -*-
"""Batch d08: MS disease-modifying therapies, motor neurone disease, Parkinson's and movement disorders,
dementia, and migraine drugs. Written in our own words from the cited sources."""

SOURCES = {
    "d08_ebixa": "Ebixa 10 mg film-coated tablets (memantine hydrochloride) SmPC, Lundbeck Limited, electronic Medicines Compendium, text revised 1 Jan 2021.",
    "d08_maxalt_uk": "Maxalt Melt 10 mg oral lyophilisates (rizatriptan benzoate) SmPC, Organon Pharma (UK) Limited, electronic Medicines Compendium, text revised 18 Dec 2024.",
    "d08_imigran_uk": "Imigran 100 mg tablets (sumatriptan succinate) SmPC, GlaxoSmithKline UK, electronic Medicines Compendium, text revised 15 Oct 2025.",
    "d08_ropinirole_uk": "Ropinirole 0.25 mg film-coated tablets SmPC, Viatris UK, electronic Medicines Compendium, text revised Nov 2026.",
    "d08_edavon_in": "Edavon (edaravone 1.5 mg/mL injection) abbreviated prescribing information, Torrent Pharmaceuticals Ltd, Ahmedabad, India, Feb 2015.",
    "d08_meyfroidt2017": "Meyfroidt G, Baguley IJ, Menon DK. Paroxysmal sympathetic hyperactivity: the storm after acute brain injury. Lancet Neurol. 2017;16(9):721-729.",
    "d08_giacino2012": "Giacino JT, Whyte J, Bagiella E, et al. Placebo-controlled trial of amantadine for severe traumatic brain injury. N Engl J Med. 2012;366(9):819-826.",
}

DETAIL = {
    # ------------------------------------------------------------------ MS disease-modifying therapies
    "fingolimod": {
        "summary": "Fingolimod is an oral sphingosine 1-phosphate receptor modulator that keeps lymphocytes in lymph nodes. It treats highly active relapsing-remitting multiple sclerosis. The first dose needs cardiac monitoring.",
        "adult": [
            {"for": "Highly active relapsing-remitting multiple sclerosis", "routes": [
                {"route": "Oral capsule", "lines": ["0.5 mg once daily, with or without food", "ECG and blood pressure before the first dose; hourly pulse and blood pressure for 6 hours, ideally continuous ECG", "Monitor overnight if at 6 hours the heart rate is under 45/min, there is new second-degree or higher AV block, or QTc is 500 ms or more"]},
                {"route": "Restarting after a gap", "lines": ["Repeat first-dose monitoring after a gap of 1 day or more in weeks 1 to 2, more than 7 days in weeks 3 to 4, or more than 2 weeks after month 1"]},
            ]},
        ],
        "paeds": [
            {"for": "Relapsing-remitting multiple sclerosis, 10 years and over", "routes": [
                {"route": "Oral capsule", "lines": ["40 kg or less: 0.25 mg once daily", "Over 40 kg: 0.5 mg once daily", "Repeat first-dose monitoring when switching from 0.25 mg to 0.5 mg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Pharmacology studies suggest no dose change in mild to severe impairment.",
        ],
        "hepatic": [
            "It is contraindicated in severe impairment (Child-Pugh C).",
            "In mild or moderate impairment no dose change is needed, but start with caution.",
        ],
        "pregnancy": [
            "It is contraindicated. Major malformations of the heart, kidney and skeleton were about twice as frequent in postmarketing data.",
            "Stop it 2 months before a planned pregnancy. Use effective contraception during treatment and for 2 months after.",
        ],
        "lactation": [
            "Do not breastfeed, because it passes into milk in animals.",
        ],
        "moa": "It is converted to fingolimod phosphate, which removes S1P1 receptors from lymphocytes. They then stay in lymph nodes and fewer enter the CNS. S1P receptors on atrial cells explain why the first dose slows heart rate and AV conduction.",
        "adverse": {
            "common": [
                "After the first dose the heart may slow for a short time.",
                "Transaminases may rise.",
                "Respiratory infections, influenza and herpes may occur.",
                "Headache, diarrhoea, back pain and cough may occur.",
            ],
            "serious": [
                "After the first dose second- or third-degree AV block can occur.",
                "Macular oedema can occur, mostly in the first 3 to 4 months. Diabetes or uveitis raises the risk.",
                "Opportunistic infection includes cryptococcal meningitis, PML and disseminated zoster.",
                "Skin cancers can occur, especially basal cell carcinoma.",
                "Posterior reversible encephalopathy syndrome can occur.",
                "After stopping it MS can rebound severely.",
            ],
        },
        "interactions": [
            "Class Ia and III antiarrhythmics are contraindicated.",
            "Beta-blockers, verapamil, diltiazem, ivabradine, digoxin and cholinesterase inhibitors add to bradycardia. Ask for cardiology advice.",
            "When starting it avoid drugs that prolong the QT interval.",
            "Ketoconazole raises its exposure about 1.7 times.",
            "Carbamazepine and other strong inducers lower its exposure.",
            "Avoid live vaccines during treatment and for 2 months after.",
            "Other immunosuppressants and antineoplastics add to immune suppression.",
        ],
        "contra": [
            "Do not give it within 6 months of MI, unstable angina, stroke, TIA or decompensated heart failure, or in NYHA III or IV heart failure.",
            "Do not give it in Mobitz II or third-degree AV block or sick sinus syndrome without a pacemaker, or when QTc is 500 ms or more.",
            "Do not give it in immunodeficiency, severe active or chronic infection, or suspected PML.",
            "Do not give it in active malignancy.",
            "Do not give it in severe liver impairment.",
            "Do not give it in pregnancy or without effective contraception.",
        ],
        "cautions": [
            "In diabetes or uveitis macular oedema is more likely.",
            "In severe respiratory disease FEV1 may fall.",
            "There are few data in adults over 65.",
            "If the patient has no varicella antibody, vaccinate and wait 1 month before starting.",
        ],
        "boxed": [],
        "admin": [
            "Give the first dose where the ECG can be monitored.",
            "Swallow the capsule whole, and do not open it.",
            "If the first dose causes symptoms from bradycardia, treat them, for example with atropine.",
        ],
        "monitor": [
            "After the first dose monitor the ECG, pulse and blood pressure for at least 6 hours.",
            "Examine the eyes 3 to 4 months after starting.",
            "Check liver tests at months 1, 3, 6, 9 and 12, and then periodically.",
            "Check the full blood count. Interrupt it if lymphocytes are confirmed below 0.2 x 10^9/L.",
            "Check the skin every 6 to 12 months.",
        ],
        "refs": ["r3n_gilenya", "nice_ms"],
        "check": [],
    },
    "natalizumab": {
        "summary": "Natalizumab is a humanised antibody against alpha-4 integrin that stops leucocytes entering the CNS. It is a very effective treatment for highly active relapsing-remitting MS. The key risk is progressive multifocal leukoencephalopathy.",
        "adult": [
            {"for": "Highly active or rapidly evolving severe relapsing-remitting MS", "routes": [
                {"route": "IV infusion", "lines": ["300 mg every 4 weeks, diluted in 100 mL sodium chloride 0.9%, infused over about 1 hour", "Never give as a bolus", "Reassess if no benefit after 6 months, and again after 2 years because PML risk rises"]},
                {"route": "Extended interval dosing", "lines": ["Every 6 weeks has been suggested to lower PML risk in anti-JCV positive patients; efficacy is not established"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy under 18 years are not established.",
        "renal": [
            "It has not been studied. Population pharmacokinetics suggest no dose change.",
        ],
        "hepatic": [
            "It has not been studied, and no dose change is expected.",
            "Stop it if significant liver injury develops.",
        ],
        "pregnancy": [
            "If pregnancy occurs consider stopping it, and weigh the risk that MS returns.",
            "Exposure late in pregnancy can cause thrombocytopenia and anaemia in the newborn, so check the baby's blood count.",
        ],
        "lactation": [
            "It passes into breast milk. The UK label advises stopping breastfeeding during treatment.",
        ],
        "moa": "It binds the alpha-4 subunit of integrins on leucocytes and blocks their attachment to VCAM-1 on brain endothelium. Far fewer immune cells then cross into the CNS.",
        "adverse": {
            "common": [
                "Urinary and nasopharyngeal infections may occur.",
                "Headache, tiredness, dizziness and joint pain may occur.",
                "Urticaria and mild infusion reactions may occur.",
            ],
            "serious": [
                "Progressive multifocal leukoencephalopathy can occur up to about 6 months after the last dose.",
                "Herpes encephalitis, meningitis and acute retinal necrosis can occur.",
                "Anaphylaxis can occur, usually within 2 hours of the infusion.",
                "The liver can be injured.",
                "Platelets can fall.",
                "Neutralising antibodies can persist and make it stop working.",
            ],
        },
        "interactions": [
            "Other disease-modifying, immunosuppressive or antineoplastic drugs are contraindicated.",
            "Short courses of corticosteroids for relapses are acceptable.",
            "Avoid live vaccines.",
            "IVIg or plasma exchange can disturb anti-JCV antibody results.",
        ],
        "contra": [
            "Do not give it in PML.",
            "Do not give it when opportunistic infection is more likely, as in immunocompromise.",
            "Do not combine it with other disease-modifying drugs for MS.",
            "Do not give it in active malignancy, except basal cell carcinoma.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Past immunosuppressants and anti-JCV antibodies raise the risk of PML.",
            "It is not recommended over 65, because there are no data.",
            "If it is restarted after 6 months off, return to full observation for the next 12 infusions.",
        ],
        "boxed": [
            "Progressive multifocal leukoencephalopathy can occur. The risk rises with anti-JCV antibodies, treatment beyond 2 years and past immunosuppressants (US label).",
        ],
        "admin": [
            "Dilute 300 mg (15 mL) in 100 mL sodium chloride 0.9%. Mix it gently and do not shake it.",
            "Infuse it over about 1 hour.",
            "Observe the patient during each of the first 12 infusions and for 1 hour after.",
        ],
        "monitor": [
            "While the anti-JCV antibody test is negative repeat it every 6 months.",
            "Do an MRI at baseline and at least once a year. When PML risk is higher do an abbreviated MRI every 3 to 6 months.",
            "Check liver tests.",
            "Ask about new neurological, cognitive or visual symptoms.",
        ],
        "refs": ["r3n_tysabri", "nice_ms", "pi"],
        "check": ["Extended interval dosing is not in the licence. Check local MS service protocol"],
    },
    "ocrelizumab": {
        "summary": "Ocrelizumab is an anti-CD20 antibody that depletes B cells. It is given every 6 months for active relapsing MS and early primary progressive MS.",
        "adult": [
            {"for": "Relapsing MS or early primary progressive MS", "routes": [
                {"route": "IV infusion, first dose", "lines": ["600 mg as two 300 mg infusions 2 weeks apart", "Each 300 mg in 250 mL: start 30 mL/h, raise by 30 mL/h every 30 minutes to 180 mL/h (about 2.5 hours)"]},
                {"route": "IV infusion, later doses", "lines": ["600 mg every 6 months, at least 5 months apart", "Standard: 600 mg in 500 mL, start 40 mL/h, raise by 40 mL/h every 30 minutes to 200 mL/h (about 3.5 hours)", "Short 2-hour schedule only if no previous serious infusion reaction"]},
                {"route": "Premedication", "lines": ["Methylprednisolone 100 mg IV about 30 minutes before", "Antihistamine 30 to 60 minutes before; consider paracetamol"]},
                {"route": "Subcutaneous product", "lines": ["A separate 920 mg subcutaneous product is given every 6 months; the IV doses above do not apply to it"]},
            ]},
        ],
        "paeds": [
            {"for": "Relapsing MS, 10 years and over (UK SmPC)", "routes": [
                {"route": "IV infusion", "lines": ["Under 35 kg: first dose two 150 mg infusions 2 weeks apart, then 300 mg every 6 months", "35 kg or more: adult dosing", "Premedicate with methylprednisolone 2 mg/kg if under 40 kg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "It has not been formally studied. The body breaks it down like a protein, so no dose change is expected.",
        ],
        "hepatic": [
            "It has not been formally studied, and no dose change is expected.",
        ],
        "pregnancy": [
            "Avoid it unless the benefit outweighs the risk. It crosses the placenta and can deplete B cells in the infant.",
            "Use contraception during treatment and for 4 months after the last dose (UK). The US label says 6 months.",
            "In exposed infants delay live vaccines until B cells recover.",
        ],
        "lactation": [
            "The UK label allows it from a few days after birth, because very little enters milk.",
        ],
        "moa": "It binds CD20 on pre-B and mature B cells and removes them by antibody-dependent cytotoxicity and complement. Stem cells and plasma cells lack CD20, so some immunoglobulin is still made.",
        "adverse": {
            "common": [
                "Infusion reactions with itch, rash, throat irritation and flushing may occur up to 24 hours after.",
                "Upper respiratory infection and herpes may occur.",
                "IgM and IgG may fall over time.",
            ],
            "serious": [
                "Severe infusion reaction or anaphylaxis can occur.",
                "Hepatitis B can reactivate.",
                "Serious infection can occur when immunoglobulins are low.",
                "Neutrophils can fall late.",
                "PML is rare.",
                "Malignancy can occur, including breast cancer.",
            ],
        },
        "interactions": [
            "Do not give live vaccines during treatment or until B cells recover. Give non-live vaccines at least 6 weeks before starting.",
            "Consider holding antihypertensives for 12 hours before and during infusions.",
            "Other immunosuppressants add to infection.",
        ],
        "contra": [
            "Do not give it in active infection.",
            "Do not give it in active hepatitis B.",
            "Do not give it in severe immunocompromise.",
            "Do not give it in known active malignancy.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care when immunoglobulins are low and infections recur.",
            "After other immunosuppressive treatment let its effect fade first.",
        ],
        "boxed": [],
        "admin": [
            "Dilute it in sodium chloride 0.9%, and give it through its own line with a 0.2 or 0.22 micron in-line filter.",
            "Never give it as a push or bolus.",
            "In a mild reaction halve the rate. In a severe one stop, and restart at half the rate once it settles. In a life-threatening one stop for good.",
            "Observe for at least 1 hour after each infusion.",
        ],
        "monitor": [
            "Check hepatitis B serology before starting.",
            "Check immunoglobulins at baseline and if infections recur.",
            "If infection occurs check neutrophils.",
            "Follow routine breast cancer screening.",
        ],
        "refs": ["r3n_ocrevus", "nice_ms"],
        "check": ["Subcutaneous 920 mg product details (premedication, site) not taken from a label here. Check before use"],
    },
    "cladribine": {
        "summary": "Cladribine is an oral purine analogue that lowers B and T lymphocytes for a long time. For highly active relapsing MS it is given as two short courses a year apart, with no treatment in years 3 and 4.",
        "adult": [
            {"for": "Highly active relapsing MS", "routes": [
                {"route": "Oral tablet (10 mg)", "lines": ["Cumulative 3.5 mg/kg over 2 years: 1.75 mg/kg in each treatment year", "Each year: two treatment weeks, at the start of month 1 and month 2", "Each treatment week: 10 or 20 mg once daily for 4 to 5 days, by weight band"]},
                {"route": "Weight bands (tablets per week, week 1 then week 2)", "lines": ["40 to under 50 kg: 4 and 4", "50 to under 60 kg: 5 and 5; 60 to under 70 kg: 6 and 6; 70 to under 80 kg: 7 and 7", "80 to under 90 kg: 8 and 7; 90 to under 100 kg: 9 and 8", "100 to under 110 kg: 10 and 9; 110 kg and over: 10 and 10"]},
                {"route": "Before each treatment year", "lines": ["Lymphocytes normal before year 1 and at least 800 cells/mm3 before year 2", "Year 2 may be delayed up to 6 months for lymphocytes to recover"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established under 18 years.",
        "renal": [
            "CrCl 60 to 89 mL/min: no dose change",
            "CrCl under 60 mL/min: contraindicated",
        ],
        "hepatic": [
            "It is not recommended in moderate or severe impairment (Child-Pugh above 6).",
        ],
        "pregnancy": [
            "It is contraindicated, because it causes malformations in animals.",
            "Exclude pregnancy before each treatment year.",
            "Women need contraception for at least 6 months after the last dose, and men for 3 months.",
        ],
        "lactation": [
            "It is contraindicated during treatment and for 1 week after the last dose.",
        ],
        "moa": "It is a deoxyadenosine analogue that is phosphorylated inside lymphocytes, which have high deoxycytidine kinase activity. The active nucleotide builds up and kills the cells. B and T cells fall for a long time and then slowly recover.",
        "adverse": {
            "common": [
                "Lymphocytes often fall to grade 3 levels for months.",
                "Shingles and oral herpes may occur.",
                "Rash and hair loss may occur.",
            ],
            "serious": [
                "Lymphocytes can fall severely, below 200 cells/mm3.",
                "Opportunistic infection can occur, and tuberculosis can reactivate.",
                "Malignancy can occur.",
                "The liver can be injured.",
                "Hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "On treatment days take other oral medicines at least 3 hours apart.",
            "On treatment days avoid eltrombopag, nifedipine, ciclosporin and other ENT1, CNT3 or BCRP inhibitors.",
            "Rifampicin, St John's wort and other strong BCRP or P-gp inducers may lower its exposure.",
            "Interferon beta and other immunosuppressants add to lymphopenia.",
            "Do not give live vaccines within 4 to 6 weeks before treatment or while white cells are low.",
        ],
        "contra": [
            "Do not give it in HIV infection.",
            "Do not give it in active chronic infection such as TB or hepatitis.",
            "Do not give it in active malignancy.",
            "Do not start it in an immunocompromised patient.",
            "Do not give it when CrCl is under 60 mL/min.",
            "Do not give it in pregnancy or breastfeeding.",
        ],
        "cautions": [
            "In present or past malignancy weigh the risk carefully.",
            "If the patient has no varicella antibody, vaccinate first.",
            "For transfusion irradiate cellular blood products.",
        ],
        "boxed": [
            "It can cause malignancy and birth defects (US label).",
        ],
        "admin": [
            "Swallow it whole with water, with or without food, and do not chew it.",
            "Handle it with dry hands, and wash them afterwards.",
            "If a dose is missed, take it the same day if remembered. Otherwise extend the treatment week by one day.",
        ],
        "monitor": [
            "Check lymphocytes before each year, and at 2 and 6 months after each course.",
            "Before years 1 and 2 screen for TB and hepatitis B and C, and check liver tests.",
            "Check varicella antibodies.",
            "If lymphocytes fall below 200 cells/mm3, consider herpes prophylaxis.",
        ],
        "refs": ["r3n_mavenclad", "nice_ms", "pi"],
        "check": [],
    },
    # ------------------------------------------------------------------ Motor neurone disease
    "riluzole": {
        "summary": "Riluzole reduces glutamate release. In amyotrophic lateral sclerosis it modestly extends survival or the time to ventilation. Motor neurone disease specialists start it.",
        "adult": [
            {"for": "Amyotrophic lateral sclerosis", "routes": [
                {"route": "Oral tablet", "lines": ["50 mg every 12 hours (100 mg/day)", "Higher doses add no useful benefit", "Oral suspension and dissolving film forms exist for patients with dysphagia"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended in children: no safety or efficacy data.",
        "renal": [
            "It is not recommended, because repeated doses have not been studied.",
        ],
        "hepatic": [
            "It is contraindicated in liver disease or when baseline transaminases are above 3 times the upper limit.",
            "Stop it if ALT reaches 5 times the upper limit.",
        ],
        "pregnancy": [
            "The UK label contraindicates it. There are no human data.",
        ],
        "lactation": [
            "It is contraindicated. It is not known whether it passes into milk.",
        ],
        "moa": "It is thought to reduce glutamate release, block voltage-gated sodium channels and interfere with the effects of excitatory amino acids. This lessens excitotoxic injury to motor neurones.",
        "adverse": {
            "common": [
                "Weakness is common.",
                "Nausea, abdominal pain and diarrhoea may occur.",
                "ALT may rise, usually in the first 3 months.",
                "Dizziness, tingling around the mouth and sleepiness may occur.",
            ],
            "serious": [
                "Hepatitis and a marked rise in transaminases can occur.",
                "Severe neutropenia is rare.",
                "Interstitial lung disease can occur.",
                "Pancreatitis is rare.",
            ],
        },
        "interactions": [
            "Fluvoxamine, ciprofloxacin, theophylline and high doses of caffeine inhibit CYP1A2 and may raise its level.",
            "Smoking, rifampicin, omeprazole and charcoal-grilled food induce CYP1A2 and may lower its level.",
            "Drugs that harm the liver add to the risk.",
        ],
        "contra": [
            "Do not give it in liver disease or when baseline transaminases are above 3 times the upper limit.",
            "Do not give it in pregnancy or breastfeeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care after abnormal liver tests.",
            "In fever check the white count for neutropenia.",
            "For a new dry cough or breathlessness image the chest.",
        ],
        "boxed": [],
        "admin": [
            "Take it at the same times each day.",
            "The US label says at least 1 hour before or 2 hours after a meal. High-fat food lowers its absorption.",
        ],
        "monitor": [
            "Check ALT every month for 3 months, every 3 months for the rest of year 1, and then periodically.",
            "In fever check the white cell count.",
            "If respiratory symptoms appear image the chest.",
        ],
        "refs": ["r3n_riluzole", "pi"],
        "check": ["Meal timing advice is from the US label. The UK SmPC gives none"],
    },
    "edaravone": {
        "summary": "Edaravone removes free radicals. It is given in cycles to slow the loss of function in a selected group with amyotrophic lateral sclerosis. In India and Japan an IV form is also marketed for acute ischaemic stroke.",
        "adult": [
            {"for": "Amyotrophic lateral sclerosis (US label)", "routes": [
                {"route": "IV infusion", "lines": ["60 mg over 60 minutes", "Cycle 1: daily for 14 days, then 14 days off", "Later cycles: daily on 10 of 14 days, then 14 days off"]},
                {"route": "Oral suspension", "lines": ["105 mg (5 mL) each morning on the same cycle schedule", "Take fasting overnight and wait 1 hour before eating"]},
            ]},
            {"for": "Acute ischaemic stroke (Indian label)", "routes": [
                {"route": "IV infusion", "lines": ["30 mg diluted in saline over 30 minutes, twice daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety in children is not established.",
        "renal": [
            "No dose change is needed for the degrees of impairment studied (US label).",
        ],
        "hepatic": [
            "No dose change is needed for mild or moderate impairment (US label).",
        ],
        "pregnancy": [
            "There are no adequate human data. High doses were toxic to development in animals.",
            "Use it only if the benefit clearly outweighs the risk.",
        ],
        "lactation": [
            "It passes into animal milk, but this is not known in humans. Weigh the benefit to the mother against the risk to the infant.",
        ],
        "moa": "It removes hydroxyl and peroxyl radicals and inhibits lipid peroxidation. This reduces the oxidative stress thought to damage motor neurones and ischaemic brain tissue.",
        "adverse": {
            "common": [
                "The skin may bruise.",
                "Difficulty walking and headache may occur.",
                "Eczema and contact dermatitis may occur.",
            ],
            "serious": [
                "Hypersensitivity and anaphylaxis can occur.",
                "The IV product contains sodium bisulfite. Sulfite allergy can occur, more often in asthma.",
                "With the stroke regimen acute kidney injury and liver dysfunction have been reported.",
            ],
        },
        "interactions": [
            "The US label lists no clinically important interactions.",
            "With the stroke regimen take care with nephrotoxic drugs.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to edaravone or its excipients.",
        ],
        "cautions": [
            "Take care in asthma or sulfite sensitivity.",
            "When it is used for stroke take care in kidney impairment.",
        ],
        "boxed": [],
        "admin": [
            "For ALS give the two 30 mg bags one after the other over a total of 60 minutes.",
            "If hypersensitivity appears stop the infusion at once.",
            "Shake the oral suspension well. It may be given through a nasogastric or PEG tube.",
        ],
        "monitor": [
            "Watch for hypersensitivity during and after the infusion.",
            "With the stroke regimen check kidney and liver function.",
            "Follow functional ALS rating scores.",
        ],
        "refs": ["r3n_radicava", "d08_edavon_in", "pi"],
        "check": ["Stroke use (start within 24 hours, up to 14 days) reflects Japanese practice. It is not FDA approved for stroke", "Kidney and liver injury with stroke use is from Japanese postmarketing reports, not the US label"],
    },
    # ------------------------------------------------------------------ Parkinson's and movement disorders
    "levodopa-carbidopa": {
        "summary": "Levodopa is a dopamine precursor, given with carbidopa, which stops it breaking down before it reaches the brain. It is the most effective symptomatic treatment for Parkinson's disease. Doses must be given on time. Never stop it suddenly, even around surgery.",
        "adult": [
            {"for": "Parkinson's disease", "routes": [
                {"route": "Oral tablet (25/100)", "lines": ["Start one tablet three times daily", "Increase by one tablet every day or every other day as needed, up to eight tablets a day", "Give at least 70 to 100 mg carbidopa a day to block peripheral decarboxylase"]},
                {"route": "Oral tablet (10/100)", "lines": ["One tablet three or four times daily, up to eight a day", "Often supplies too little carbidopa; swap for 25/100 if nausea persists"]},
            ]},
            {"for": "Perioperative and nil by mouth in neuro-ICU", "routes": [
                {"route": "Oral or nasogastric", "lines": ["Continue usual doses at usual times; oral doses allowed with clear fluids up to 2 hours before surgery", "If nil by mouth, give dispersible levodopa by nasogastric tube; get specialist advice on the equivalent dose", "No enteral route: ask the Parkinson's team about a rotigotine patch"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established under 18 years. Low doses are used by specialists for dopa-responsive dystonia.",
        "renal": [
            "There is no specific dose change. Use it with caution in severe impairment.",
        ],
        "hepatic": [
            "There is no specific dose change. Use it with caution in severe impairment.",
        ],
        "pregnancy": [
            "Human data are limited, and it caused malformations in animals.",
            "Use it only if the benefit outweighs the risk. In established Parkinson's disease it is usually continued.",
        ],
        "lactation": [
            "Levodopa passes into milk and may suppress lactation. Weigh the benefit against the risk.",
        ],
        "moa": "Levodopa crosses the blood-brain barrier and is converted to dopamine, which replaces the striatal dopamine lost in Parkinson's disease. Carbidopa blocks dopa decarboxylase outside the brain only, so more levodopa reaches the brain with less nausea.",
        "adverse": {
            "common": [
                "Nausea and poor appetite are common.",
                "Dyskinesia may occur, and each dose may wear off early.",
                "Blood pressure may fall on standing.",
                "Vivid dreams and confusion may occur.",
            ],
            "serious": [
                "Hallucinations and psychosis can occur.",
                "Sleep can come on suddenly.",
                "Impulse control disorders and dopamine dysregulation syndrome can occur.",
                "Missed, reduced or stopped doses can cause parkinsonism-hyperpyrexia syndrome, which looks like neuroleptic malignant syndrome.",
                "A link with melanoma is uncertain, but skin checks are advised.",
            ],
        },
        "interactions": [
            "Metoclopramide, prochlorperazine, haloperidol and risperidone block dopamine. They reduce its effect and can cause severe deterioration.",
            "Non-selective MAO inhibitors are contraindicated, because they cause a hypertensive crisis.",
            "Reserpine and tetrabenazine oppose its effect.",
            "Antihypertensives add to the fall in blood pressure on standing.",
            "Iron salts reduce its absorption.",
            "High-protein meals compete with it for absorption.",
            "Isoniazid may reduce its effect.",
        ],
        "contra": [
            "Do not give it with a non-selective MAO inhibitor or within 2 weeks of stopping one.",
            "Do not give it in narrow-angle glaucoma.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in severe cardiovascular or pulmonary disease, asthma and peptic ulcer.",
            "Take care in psychosis or past impulse control problems.",
            "In open-angle glaucoma monitor eye pressure.",
            "Warn drivers about sudden sleep.",
        ],
        "boxed": [],
        "admin": [
            "Give it at the exact prescribed times, and mark it as time-critical on the chart.",
            "Do not crush or split modified-release tablets.",
            "For nausea use domperidone, ondansetron or cyclizine, not metoclopramide or prochlorperazine.",
            "In India co-careldopa 10/100, 25/100 and 25/250 tablets are widely available. Co-beneldopa is an alternative.",
        ],
        "monitor": [
            "Check that doses are given on time.",
            "After surgery check rigidity, swallowing and conscious level.",
            "After missed doses check temperature and creatine kinase.",
            "Check blood pressure lying and standing.",
            "Ask about hallucinations, sleepiness and impulse control.",
        ],
        "refs": ["nm_sinemet", "nm_pduk_emerg", "nm_nice_ng71"],
        "check": [],
    },
    "donepezil": {
        "summary": "Donepezil is a long-acting acetylcholinesterase inhibitor that modestly helps the symptoms of Alzheimer's dementia. It prolongs suxamethonium block and can slow the heart.",
        "adult": [
            {"for": "Alzheimer's dementia, mild to severe", "routes": [
                {"route": "Oral tablet or orally disintegrating tablet", "lines": ["5 mg once daily at bedtime", "After 4 to 6 weeks, increase to 10 mg once daily if tolerated", "US label: 23 mg once daily may follow at least 3 months on 10 mg in moderate to severe disease"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric indication.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "In mild to moderate impairment no change is needed, so titrate by tolerance. Clearance is about 20% lower in cirrhosis.",
            "There are no data in severe impairment.",
        ],
        "pregnancy": [
            "There are no adequate human data. It is not recommended unless it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it passes into milk, so avoid breastfeeding.",
        ],
        "moa": "It reversibly inhibits acetylcholinesterase, which raises acetylcholine at cortical synapses. It does not slow the underlying disease. Its vagal effects outside the brain can slow the heart rate and AV conduction.",
        "adverse": {
            "common": [
                "Nausea, diarrhoea, vomiting and poor appetite are common, more so at higher doses.",
                "Poor sleep and vivid dreams may occur.",
                "Muscle cramps and tiredness may occur.",
            ],
            "serious": [
                "Bradycardia, heart block, syncope and falls can occur.",
                "Peptic ulcer and gastrointestinal bleeding can occur, more often with NSAIDs and at 23 mg.",
                "Seizures are rare.",
                "QT prolongation and torsades de pointes can occur.",
                "Neuroleptic malignant syndrome and rhabdomyolysis are rare.",
            ],
        },
        "interactions": [
            "Suxamethonium block is exaggerated and prolonged.",
            "Anticholinergic drugs and donepezil oppose each other.",
            "Beta-blockers, digoxin and calcium channel blockers that slow the heart add to bradycardia.",
            "Ketoconazole and quinidine (CYP3A4 and CYP2D6 inhibitors) raise its level.",
            "Rifampicin, phenytoin and carbamazepine lower its level.",
            "Take care with drugs that prolong the QT interval.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to donepezil or piperidine derivatives.",
        ],
        "cautions": [
            "Take care in sick sinus syndrome or conduction disease.",
            "Take care with past peptic ulcer or NSAID use.",
            "Take care in asthma or obstructive airways disease.",
            "Take care in a seizure disorder.",
            "Take care in bladder outflow obstruction.",
        ],
        "boxed": [],
        "admin": [
            "Give it in the evening, with or without food.",
            "Swallow the 23 mg tablet whole.",
            "Tell the anaesthetist, because the effect can last days after the last dose.",
        ],
        "monitor": [
            "Check the pulse, and ask about falls and syncope.",
            "Check weight and gut symptoms.",
            "Check the ECG in conduction disease or with drugs that prolong the QT interval.",
        ],
        "refs": ["nm_aricept", "nm_donepezil_gen", "r3n_nice_ng97"],
        "check": [],
    },
    "memantine": {
        "summary": "Memantine is an NMDA receptor antagonist for moderate to severe Alzheimer's dementia, alone or with a cholinesterase inhibitor. The kidney clears most of it unchanged.",
        "adult": [
            {"for": "Moderate to severe Alzheimer's dementia", "routes": [
                {"route": "Oral tablet, UK schedule", "lines": ["Week 1: 5 mg once daily; week 2: 10 mg; week 3: 15 mg", "From week 4: 20 mg once daily at the same time each day"]},
                {"route": "Oral tablet, US schedule", "lines": ["5 mg once daily, rising by 5 mg weekly", "Target 10 mg twice daily", "Extended-release capsules: 7 mg rising weekly to 28 mg once daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric indication or data.",
        "renal": [
            "CrCl 50 to 80 mL/min: no change",
            "CrCl 30 to 49: 10 mg daily; may rise to 20 mg after 7 days if tolerated (UK)",
            "CrCl 5 to 29: 10 mg daily (UK) or 5 mg twice daily (US)",
        ],
        "hepatic": [
            "Child-Pugh A or B: no change",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Use it only if it is clearly needed. It reduced fetal growth in animals.",
        ],
        "lactation": [
            "It probably passes into milk, and women who take it should not breastfeed.",
        ],
        "moa": "It is an uncompetitive antagonist at NMDA glutamate receptors with low to moderate affinity. It is thought to damp a constant low level of glutamate activity while normal signals still pass.",
        "adverse": {
            "common": [
                "Dizziness, headache and sleepiness may occur.",
                "Constipation may occur.",
                "Blood pressure may rise.",
                "Breathlessness may occur.",
            ],
            "serious": [
                "Confusion, agitation and hallucinations can occur.",
                "Seizures are uncommon.",
                "Venous thromboembolism is uncommon.",
                "Heart failure is uncommon.",
            ],
        },
        "interactions": [
            "Drugs that make urine alkaline (acetazolamide, sodium bicarbonate) reduce its clearance, so it accumulates.",
            "Amantadine, ketamine and dextromethorphan are also NMDA antagonists, and together they can be toxic to the CNS.",
            "Cimetidine, ranitidine, quinidine and nicotine share its route through the kidney and may raise levels.",
            "With warfarin check the INR.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in epilepsy or after previous seizures.",
            "Take care after a recent MI, and in uncontrolled hypertension or heart failure.",
            "Take care when urine pH is raised, as in renal tubular acidosis or a strict vegetarian diet.",
        ],
        "boxed": [],
        "admin": [
            "Give it with or without food.",
            "An oral solution is available for patients who cannot swallow tablets.",
        ],
        "monitor": [
            "Check creatinine clearance to set the dose.",
            "After each dose increase watch for confusion or agitation.",
            "Check blood pressure.",
        ],
        "refs": ["d08_ebixa", "nm_namenda", "r3n_nice_ng97"],
        "check": [],
    },
    "pramipexole": {
        "summary": "Pramipexole is a non-ergot dopamine agonist for Parkinson's disease, alone or with levodopa. It also treats restless legs syndrome at much lower doses. The kidney excretes it unchanged.",
        "adult": [
            {"for": "Parkinson's disease", "routes": [
                {"route": "Immediate-release tablet (doses as base)", "lines": ["Start 0.088 mg three times daily", "Week 2: 0.18 mg three times daily; week 3: 0.35 mg three times daily", "Then raise by 0.54 mg/day weekly; maximum 3.3 mg/day"]},
                {"route": "Prolonged-release tablet (doses as base)", "lines": ["0.26 mg once daily, doubled every 5 to 7 days as needed", "Maximum 3.15 mg once daily", "Switch from immediate release overnight at the same total daily dose"]},
            ]},
            {"for": "Restless legs syndrome", "routes": [
                {"route": "Immediate-release tablet (doses as base)", "lines": ["0.088 mg once daily 2 to 3 hours before bed", "Raise every 4 to 7 days if needed; maximum 0.54 mg/day"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended under 18 years.",
        "renal": [
            "Parkinson's, CrCl 20 to 50 mL/min: 0.088 mg twice daily to start, maximum 1.57 mg/day",
            "CrCl under 20 mL/min: once daily, maximum 1.1 mg/day",
            "Reduce it further if kidney function falls during treatment.",
        ],
        "hepatic": [
            "No dose change is expected, because the liver metabolises little of it.",
        ],
        "pregnancy": [
            "Use it only if it is clearly needed. There are no adequate human data.",
        ],
        "lactation": [
            "It suppresses prolactin and may stop lactation, so avoid it.",
        ],
        "moa": "It is a full agonist at D2-family dopamine receptors, with highest affinity for D3. It stimulates striatal receptors directly, without needing the degenerating neurones to convert it.",
        "adverse": {
            "common": [
                "Nausea and constipation are common.",
                "Sleepiness or poor sleep may occur.",
                "Blood pressure may fall on standing, and the ankles may swell.",
                "With levodopa dyskinesia may occur.",
            ],
            "serious": [
                "Sleep can come on suddenly.",
                "Impulse control disorders can cause gambling, shopping, overeating or hypersexuality.",
                "Hallucinations and psychosis can occur.",
                "In restless legs syndrome symptoms can become worse with treatment (augmentation).",
                "Stopping it suddenly can cause a dopamine agonist withdrawal syndrome or one like neuroleptic malignant syndrome.",
            ],
        },
        "interactions": [
            "Antipsychotics and metoclopramide oppose its effect.",
            "Cimetidine, amantadine and other drugs that the kidney tubules secrete raise its level.",
            "Reduce levodopa when adding it.",
            "Sedatives and alcohol add to sleepiness.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in psychosis or past impulse control problems.",
            "In severe cardiovascular disease watch for a fall in blood pressure on standing.",
            "Take care with driving or hazardous work.",
        ],
        "boxed": [],
        "admin": [
            "Give it with or without food. Food may reduce nausea.",
            "Swallow prolonged-release tablets whole.",
            "State on each prescription whether the dose is base or salt. 0.088 mg of base equals 0.125 mg of salt.",
            "When stopping, taper by 0.54 mg/day to 0.54 mg/day, and then by 0.264 mg/day.",
        ],
        "monitor": [
            "Ask about sleepiness and driving.",
            "At each review ask the patient and carers about impulse control.",
            "Check blood pressure lying and standing.",
            "Check kidney function.",
        ],
        "refs": ["r3n_mirapexin", "nm_nice_ng71"],
        "check": [],
    },
    "ropinirole": {
        "summary": "Ropinirole is a non-ergot dopamine agonist for Parkinson's disease, alone or with levodopa, and for restless legs syndrome. CYP1A2 metabolises it, so ciprofloxacin and smoking change its level.",
        "adult": [
            {"for": "Parkinson's disease", "routes": [
                {"route": "Immediate-release tablet", "lines": ["Week 1: 0.25 mg three times daily; week 2: 0.5 mg; week 3: 0.75 mg; week 4: 1 mg three times daily", "Then raise by 0.5 to 1 mg three times daily each week; response usually at 3 to 9 mg/day", "Maximum 24 mg/day"]},
                {"route": "Prolonged-release tablet", "lines": ["2 mg once daily for 1 week, then 4 mg once daily", "Raise by 2 mg at intervals of at least 1 week; maximum 24 mg/day"]},
            ]},
            {"for": "Restless legs syndrome", "routes": [
                {"route": "Immediate-release tablet", "lines": ["Days 1 to 2: 0.25 mg once daily up to 3 hours before bed; rest of week 1: 0.5 mg", "Week 2: 1 mg; then by 0.5 mg weekly to 2 mg", "Maximum 4 mg once daily; review need at 12 weeks"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended under 18 years.",
        "renal": [
            "CrCl 30 to 50 mL/min: no change",
            "CrCl under 30 mL/min without dialysis: contraindicated",
            "On haemodialysis for Parkinson's disease start with 0.25 mg three times daily, up to 18 mg/day. For restless legs the maximum is 3 mg/day.",
        ],
        "hepatic": [
            "The UK label lists hepatic impairment as a contraindication.",
        ],
        "pregnancy": [
            "Avoid it unless the benefit outweighs the risk. Levels rise during pregnancy.",
        ],
        "lactation": [
            "Do not use it, because it may inhibit lactation.",
        ],
        "moa": "It stimulates D2 and D3 dopamine receptors in the striatum directly.",
        "adverse": {
            "common": [
                "Nausea, vomiting and abdominal pain are common.",
                "Sleepiness may occur.",
                "Blood pressure may fall on standing, and the legs may swell.",
                "With levodopa dyskinesia may occur.",
            ],
            "serious": [
                "Sleep can come on suddenly.",
                "Impulse control disorders can occur.",
                "Hallucinations and psychosis can occur.",
                "In restless legs syndrome symptoms can become worse with treatment (augmentation).",
                "Stopping it suddenly can cause a withdrawal syndrome or one like neuroleptic malignant syndrome.",
            ],
        },
        "interactions": [
            "Ciprofloxacin and fluvoxamine (CYP1A2 inhibitors) raise its level. Ciprofloxacin raises exposure (AUC) by 84%.",
            "Oestrogens and HRT raise its level.",
            "Starting or stopping smoking may call for a dose change.",
            "Antipsychotics and metoclopramide oppose its effect.",
            "When adding it reduce levodopa by about 20%.",
        ],
        "contra": [
            "Do not give it when CrCl is under 30 mL/min without regular haemodialysis.",
            "Do not give it in hepatic impairment.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in severe cardiovascular disease.",
            "Take care in psychosis or past impulse control problems.",
            "Take care with driving.",
        ],
        "boxed": [],
        "admin": [
            "In Parkinson's disease take it preferably with meals to reduce nausea.",
            "Swallow prolonged-release tablets whole.",
            "Titrate again after a gap of 1 day or more, or of a few days in restless legs.",
            "Taper it over 1 week when stopping.",
        ],
        "monitor": [
            "Ask about sleepiness and driving.",
            "Ask about impulse control.",
            "Check blood pressure.",
        ],
        "refs": ["d08_ropinirole_uk", "r3n_requip", "nm_nice_ng71"],
        "check": [],
    },
    "rasagiline": {
        "summary": "Rasagiline is an irreversible, selective MAO-B inhibitor for Parkinson's disease. It is used alone in early disease, or with levodopa when each dose wears off. Check every new drug for serotonergic and sympathomimetic interactions.",
        "adult": [
            {"for": "Parkinson's disease", "routes": [
                {"route": "Oral tablet", "lines": ["1 mg once daily, alone or with levodopa", "US label: adjunct may start at 0.5 mg once daily", "With ciprofloxacin or other strong CYP1A2 inhibitors: 0.5 mg daily (US)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric indication.",
        "renal": ["No dose change is needed"],
        "hepatic": [
            "In mild impairment take care. The US label gives 0.5 mg daily. Stop it if impairment becomes moderate.",
            "In moderate or severe impairment avoid it, because exposure can be several times higher.",
        ],
        "pregnancy": [
            "Avoid it as a precaution, because there are no adequate human data.",
        ],
        "lactation": [
            "It may suppress prolactin and lactation, so use it with caution.",
        ],
        "moa": "It irreversibly inhibits monoamine oxidase B in the brain, which slows dopamine breakdown and prolongs the effect of natural and levodopa-derived dopamine. At high doses it is no longer selective for MAO-B.",
        "adverse": {
            "common": [
                "Headache and dizziness may occur.",
                "Joints and the neck may hurt.",
                "With levodopa dyskinesia, low blood pressure on standing and falls may occur.",
                "Indigestion and nausea may occur.",
            ],
            "serious": [
                "Interacting drugs can cause serotonin syndrome.",
                "Sympathomimetics or a very high tyramine intake can cause a hypertensive reaction.",
                "Impulse control disorders can occur.",
                "Sleep can come on suddenly.",
                "Hallucinations can occur.",
                "It may be linked to melanoma.",
            ],
        },
        "interactions": [
            "Other MAO inhibitors and pethidine are contraindicated. Allow 14 days after rasagiline.",
            "Avoid fluoxetine and fluvoxamine. Wait 5 weeks after stopping fluoxetine.",
            "With SSRIs, SNRIs and tricyclics use the lowest doses, with caution.",
            "Tramadol, methadone and dextromethorphan can cause serotonin toxicity with it.",
            "Ephedrine, pseudoephedrine and other sympathomimetics are not recommended.",
            "Ciprofloxacin raises rasagiline exposure (AUC) by 83%.",
            "The levodopa dose may need to be lower.",
        ],
        "contra": [
            "Do not give it with another MAO inhibitor, St John's wort or pethidine.",
            "Do not give it in moderate or severe hepatic impairment.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Avoid large amounts of foods very high in tyramine, such as aged cheese, cured meats and soy sauce.",
            "Take care after melanoma or with suspicious skin lesions.",
            "Take care in psychosis.",
        ],
        "boxed": [],
        "admin": [
            "Give it once daily, with or without food.",
            "Write on the chart and anaesthetic record that pethidine is to be avoided and tramadol used with caution.",
        ],
        "monitor": [
            "Look for skin lesions.",
            "Check blood pressure.",
            "Ask about impulse control.",
        ],
        "refs": ["r3n_azilect", "nm_nice_ng71", "pi"],
        "check": [],
    },
    "amantadine": {
        "summary": "Amantadine is a weak NMDA antagonist that also raises dopamine. It treats Parkinson's disease and the dyskinesia caused by levodopa. It is also used off-label to speed recovery in disorders of consciousness after traumatic brain injury.",
        "adult": [
            {"for": "Parkinson's disease and dyskinesia", "routes": [
                {"route": "Oral capsule or tablet", "lines": ["100 mg once daily for 1 week, then 100 mg twice daily", "Increase at intervals of at least 1 week; maximum 400 mg/day", "Over 65 years: lowest effective dose"]},
            ]},
            {"for": "Disorders of consciousness after severe TBI (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["Trial regimen: 100 mg twice daily for 2 weeks", "If no improvement: 150 mg twice daily in week 3, 200 mg twice daily in week 4"]},
            ]},
            {"for": "Influenza A and herpes zoster (UK licence)", "routes": [
                {"route": "Oral", "lines": ["Influenza: 100 mg daily for 4 to 5 days; prophylaxis 100 mg daily, usually up to 6 weeks", "Herpes zoster: 100 mg twice daily for 14 days, a further 14 days if pain persists"]},
            ]},
            {"for": "Neuroleptic malignant syndrome, moderate or severe (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["100 mg every 8 hours", "Alternative to bromocriptine; stop the causal drug and give supportive care"]},
            ]},
        ],
        "paeds": [
            {"for": "Influenza A, over 10 years (UK)", "routes": [
                {"route": "Oral", "lines": ["100 mg daily for the same duration as adults", "Under 10 years: dose not established"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "CrCl above 35 mL/min: usual dose",
            "CrCl 15 to 35 mL/min: 100 mg every 2 to 3 days",
            "CrCl under 15 mL/min: contraindicated; not removed by dialysis",
        ],
        "hepatic": [
            "There is no specific dose change. Use it with caution.",
        ],
        "pregnancy": [
            "The UK label lists pregnancy as a contraindication, and also includes women who are trying to conceive.",
        ],
        "lactation": [
            "It passes into milk and has affected infants, so do not breastfeed.",
        ],
        "moa": "It increases dopamine release and blocks its reuptake. It also blocks NMDA glutamate receptors, which explains its benefit in levodopa-induced dyskinesia. In influenza A it blocks the M2 ion channel.",
        "adverse": {
            "common": [
                "The skin may show livedo reticularis.",
                "Ankles may swell, and blood pressure may fall on standing.",
                "Dizziness, poor sleep and nightmares may occur.",
                "Dry mouth and constipation may occur.",
            ],
            "serious": [
                "Hallucinations, confusion and psychosis can occur, especially in older people and kidney impairment.",
                "Seizures can occur.",
                "The cornea can swell and blur vision.",
                "Impulse control disorders and suicidal thoughts can occur.",
                "Stopping it suddenly can cause a syndrome like neuroleptic malignant syndrome.",
            ],
        },
        "interactions": [
            "Anticholinergics and levodopa add to confusion and hallucinations.",
            "Memantine and other NMDA antagonists add to toxicity in the CNS.",
            "Antipsychotics may worsen psychosis.",
            "Hydrochlorothiazide with triamterene or amiloride raises amantadine levels.",
            "Alcohol and other CNS depressants add to its effects.",
        ],
        "contra": [
            "Do not give it in epilepsy or after previous convulsions.",
            "Do not give it after a gastric ulcer.",
            "Do not give it in severe kidney disease (CrCl under 15 mL/min).",
            "Do not give it in pregnancy.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "It accumulates in older adults and in kidney impairment.",
            "Take care in untreated angle-closure glaucoma.",
            "Take care in heart failure or peripheral oedema.",
            "Take care with a psychiatric history.",
        ],
        "boxed": [],
        "admin": [
            "Give the last dose by mid-afternoon to limit insomnia.",
            "Withdraw it gradually, for example by halving the dose each week.",
            "In Parkinson's disease its effect may fade after some months.",
        ],
        "monitor": [
            "Check creatinine clearance to set the dose.",
            "Watch for confusion and hallucinations.",
            "Look for oedema and skin changes.",
            "After brain injury score the level of consciousness.",
        ],
        "refs": ["p3_strawn2007", "r3n_amantadine", "nm_nice_ng71", "d08_giacino2012"],
        "check": ["TBI regimen is from a single trial and American Academy of Neurology 2018 guidance. It is not licensed", "Adamantane-resistant influenza is now common. Check current national advice before antiviral use"],
    },
    "entacapone": {
        "summary": "Entacapone is a COMT inhibitor that acts outside the brain. It is taken with every levodopa dose to prolong its effect in Parkinson's disease when each dose wears off too soon.",
        "adult": [
            {"for": "Parkinson's disease with end-of-dose fluctuations", "routes": [
                {"route": "Oral tablet", "lines": ["200 mg with each levodopa dose", "Maximum 200 mg ten times a day (2000 mg/day)", "Reduce levodopa by about 10 to 30% over the first days to weeks"]},
                {"route": "Combined tablet", "lines": ["Levodopa, carbidopa and entacapone tablets replace separate tablets at matching strengths"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric indication.",
        "renal": [
            "No dose change is needed. On dialysis a longer interval between doses may be needed.",
        ],
        "hepatic": [
            "It is contraindicated in hepatic impairment.",
        ],
        "pregnancy": [
            "It is not recommended, because there are no adequate human data.",
        ],
        "lactation": [
            "It passes into milk in animals, so avoid breastfeeding.",
        ],
        "moa": "It reversibly inhibits catechol-O-methyltransferase in the gut and other tissues, so less levodopa becomes 3-O-methyldopa. More levodopa reaches the brain for longer, and its effect is smoother.",
        "adverse": {
            "common": [
                "Dyskinesia is common.",
                "Nausea, diarrhoea and abdominal pain may occur.",
                "Urine may turn reddish-brown, which is harmless.",
                "Poor sleep or sleepiness may occur.",
            ],
            "serious": [
                "Severe persistent diarrhoea and colitis can occur.",
                "Hallucinations and confusion can occur.",
                "Stopping it suddenly can cause neuroleptic malignant syndrome or rhabdomyolysis.",
                "Hepatitis can occur.",
                "Impulse control disorders can occur.",
            ],
        },
        "interactions": [
            "Non-selective MAO inhibitors are contraindicated with it.",
            "Avoid selegiline above 10 mg a day.",
            "It may strengthen adrenaline, noradrenaline, dopamine, isoprenaline and apomorphine.",
            "Separate it from iron by at least 2 to 3 hours.",
            "With warfarin check the INR.",
        ],
        "contra": [
            "Do not give it in hepatic impairment.",
            "Do not give it in phaeochromocytoma.",
            "Do not give it with a non-selective MAO inhibitor.",
            "Do not give it after neuroleptic malignant syndrome or rhabdomyolysis that was not due to injury.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in ischaemic heart disease.",
            "Take care with poor appetite, weight loss or ongoing diarrhoea.",
        ],
        "boxed": [],
        "admin": [
            "Take it at the same time as each levodopa dose, with or without food.",
            "Taper it rather than stopping suddenly.",
        ],
        "monitor": [
            "Watch for dyskinesia and adjust the levodopa dose.",
            "Follow weight and bowel habit.",
            "Check liver tests if the patient loses weight or appetite.",
        ],
        "refs": ["r3n_entacapone", "nm_nice_ng71"],
        "check": [],
    },
    "trihexyphenidyl": {
        "summary": "Trihexyphenidyl is an antimuscarinic that acts in the brain. It treats tremor-predominant parkinsonism, dystonia and extrapyramidal symptoms caused by drugs. Avoid it in older people, because it causes confusion.",
        "adult": [
            {"for": "Parkinsonism", "routes": [
                {"route": "Oral tablet or syrup", "lines": ["Start 1 to 2 mg daily; increase by 2 mg every 3 to 5 days", "Usual 6 to 10 mg/day in 3 divided doses with meals (US label)", "Maximum 20 mg/day (UK)"]},
            ]},
            {"for": "Drug-induced extrapyramidal symptoms", "routes": [
                {"route": "Oral", "lines": ["Start 1 mg; usual 5 to 15 mg/day in divided doses (US label)", "Review the need after the causative drug is reduced"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended in children (UK SmPC). Specialists use it for dystonia, including cerebral palsy, under close supervision.",
        "renal": [
            "There is no dose guidance, so follow the patient closely.",
        ],
        "hepatic": [
            "There is no dose guidance, so follow the patient closely.",
        ],
        "pregnancy": [
            "Avoid it unless it is clearly needed, because human data are inadequate.",
        ],
        "lactation": [
            "Do not use it, because infants are sensitive to antimuscarinics.",
        ],
        "moa": "It blocks muscarinic receptors in the brain, which restores the balance between striatal acetylcholine and dopamine. It helps tremor and dystonia most, and bradykinesia little.",
        "adverse": {
            "common": [
                "Dry mouth, constipation and blurred vision are common.",
                "Passing urine may be slow to start.",
                "The heart may beat fast.",
                "Dizziness and nervousness may occur.",
            ],
            "serious": [
                "Confusion, hallucinations and memory loss can occur, especially in older people.",
                "Urine can be retained.",
                "Acute angle-closure glaucoma can occur.",
                "Reduced sweating can lead to heat stroke.",
                "Some people misuse it for euphoria.",
                "Tardive dyskinesia can worsen.",
            ],
        },
        "interactions": [
            "Phenothiazines, tricyclics, antihistamines, clozapine and amantadine add to its antimuscarinic effects.",
            "It opposes the gut effects of metoclopramide and domperidone.",
            "It may reduce levodopa absorption.",
            "Cholinesterase inhibitors oppose it.",
            "Use it with caution with MAO inhibitors.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it in untreated narrow-angle glaucoma (general teaching).",
        ],
        "cautions": [
            "In older adults the risk of confusion usually outweighs the benefit.",
            "Take care in glaucoma, prostatic enlargement and gut obstruction.",
            "Avoid it in myasthenia gravis.",
            "Take care in heart, liver or kidney disease.",
            "It is not recommended in tardive dyskinesia.",
        ],
        "boxed": [],
        "admin": [
            "Give it with meals in divided doses.",
            "Avoid stopping it suddenly.",
            "In India 2 mg tablets are widely used.",
        ],
        "monitor": [
            "Check cognition and look for confusion.",
            "Ask about bladder and bowel function.",
            "Ask about eye pain or blurred vision.",
        ],
        "refs": ["r3n_trihexyphenidyl", "pi"],
        "check": ["Titration steps and usual ranges are from the US label. The UK SmPC gives only a 2 mg start and 20 mg maximum", "Narrow-angle glaucoma as a contraindication is general teaching. The UK SmPC lists caution only"],
    },
    "tetrabenazine": {
        "summary": "Tetrabenazine is a VMAT2 inhibitor that empties dopamine from nerve endings. It treats Huntington's chorea, other hyperkinetic disorders and tardive dyskinesia. It can cause depression and suicidal thoughts.",
        "adult": [
            {"for": "Huntington's chorea and other hyperkinetic disorders", "routes": [
                {"route": "Oral tablet, UK schedule", "lines": ["12.5 to 25 mg/day to start, increased every 4 to 7 days", "Split into two or three doses once titrating", "Maximum 200 mg/day; no benefit at maximum within 7 days makes response unlikely"]},
                {"route": "Oral tablet, US schedule", "lines": ["12.5 mg once daily for 1 week, then twice daily, rising by 12.5 mg weekly", "Genotype CYP2D6 before exceeding 50 mg/day", "Maximum 100 mg/day (37.5 mg per dose); poor metabolisers 50 mg/day"]},
            ]},
            {"for": "Tardive dyskinesia", "routes": [
                {"route": "Oral tablet", "lines": ["12.5 mg/day to start, titrated to response", "Stop if no clear benefit or side effects are not tolerated"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": [
            "It has not been studied, so titrate with care.",
        ],
        "hepatic": [
            "It is contraindicated in any hepatic impairment, because metabolism falls and the half-life lengthens.",
        ],
        "pregnancy": [
            "It is not recommended, because it was toxic to reproduction in animals.",
            "Women who could become pregnant should use contraception.",
        ],
        "lactation": [
            "It is contraindicated.",
        ],
        "moa": "It reversibly inhibits vesicular monoamine transporter 2, so dopamine, serotonin and noradrenaline are not stored in vesicles and are broken down. The loss of dopamine reduces chorea.",
        "adverse": {
            "common": [
                "Sedation and drowsiness are common.",
                "Depression, anxiety and poor sleep may occur.",
                "Parkinsonism and akathisia may occur.",
                "Nausea may occur.",
            ],
            "serious": [
                "Depression and suicidal thoughts can occur.",
                "Neuroleptic malignant syndrome can occur.",
                "Swallowing can fail and cause aspiration pneumonia.",
                "The QTc can lengthen.",
                "Blood pressure can fall on standing and cause falls.",
            ],
        },
        "interactions": [
            "MAO inhibitors are contraindicated. Allow at least 14 days.",
            "Paroxetine, fluoxetine and quinidine strongly inhibit CYP2D6, so halve the dose. The US maximum is then 50 mg/day.",
            "Antipsychotics and other dopamine antagonists add to parkinsonism, neuroleptic malignant syndrome and QT effects.",
            "It reduces the effect of levodopa.",
            "Take care with drugs that prolong the QT interval.",
            "Alcohol and sedatives add to sedation.",
        ],
        "contra": [
            "Do not give it to a patient with active suicidal thoughts or poorly controlled depression.",
            "Do not give it with an MAO inhibitor.",
            "Do not give it in hepatic impairment.",
            "Do not give it in parkinsonism or hypokinetic-rigid syndromes.",
            "Do not give it during breastfeeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In Huntington's disease depression is already common.",
            "Take care in congenital long QT or arrhythmia.",
            "Reduce the dose if akathisia, parkinsonism, depression or excessive sedation appears.",
        ],
        "boxed": [
            "It can cause depression and suicidal thoughts, especially in Huntington's disease (US label).",
        ],
        "admin": [
            "Give it with or without food.",
            "After more than 5 days off it, restart at 12.5 mg twice daily for 7 days, and then titrate.",
        ],
        "monitor": [
            "Ask about mood and suicidal thoughts at every visit.",
            "Check swallowing.",
            "Watch for parkinsonism and akathisia.",
            "Check the ECG if there are other QT risks.",
        ],
        "refs": ["r3n_xenazine", "pi"],
        "check": [],
    },
    "rivastigmine": {
        "summary": "Rivastigmine inhibits acetylcholinesterase and butyrylcholinesterase. It treats mild to moderate Alzheimer's dementia and Parkinson's disease dementia, as capsules or a daily patch.",
        "adult": [
            {"for": "Alzheimer's dementia or Parkinson's disease dementia", "routes": [
                {"route": "Oral capsule", "lines": ["1.5 mg twice daily with meals", "Raise by 1.5 mg twice daily at intervals of at least 2 weeks", "Maintenance 3 to 6 mg twice daily; maximum 6 mg twice daily"]},
                {"route": "Transdermal patch (Alzheimer's)", "lines": ["4.6 mg/24 h; after at least 4 weeks raise to 9.5 mg/24 h", "13.3 mg/24 h only after 6 months on 9.5 mg with meaningful decline"]},
                {"route": "Switching oral to patch", "lines": ["3 or 6 mg/day: 4.6 mg/24 h", "9 mg/day: 9.5 mg/24 h if well tolerated, otherwise 4.6", "12 mg/day: 9.5 mg/24 h; apply first patch the day after the last oral dose"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric indication.",
        "renal": [
            "No dose change is needed, but titrate carefully by tolerance.",
        ],
        "hepatic": [
            "In mild to moderate impairment titrate carefully. The patient may tolerate only lower doses.",
            "It has not been studied in severe impairment, so use it with great caution.",
        ],
        "pregnancy": [
            "Use it only if it is clearly needed. There are no human data.",
        ],
        "lactation": [
            "It passes into animal milk, so do not breastfeed.",
        ],
        "moa": "It is a carbamate that inhibits acetylcholinesterase and butyrylcholinesterase almost irreversibly, which raises acetylcholine in the brain. The cholinesterases themselves break it down, with little work for the liver.",
        "adverse": {
            "common": [
                "Nausea, vomiting, diarrhoea and poor appetite are common and depend on the dose.",
                "Weight may fall.",
                "Dizziness, headache and tremor may occur.",
                "The skin under the patch may redden and itch.",
            ],
            "serious": [
                "Bradycardia, heart block and syncope can occur.",
                "Severe vomiting can cause dehydration and sometimes rupture of the oesophagus.",
                "In Parkinson's disease dementia parkinsonism can worsen.",
                "Seizures are rare.",
                "Allergic contact dermatitis can spread beyond the patch.",
            ],
        },
        "interactions": [
            "Block from suxamethonium-type relaxants may be exaggerated.",
            "Do not combine it with other cholinomimetics.",
            "Oxybutynin, tolterodine and other anticholinergics oppose it.",
            "Beta-blockers and other drugs that slow the heart can cause bradycardia and syncope with it.",
            "Avoid metoclopramide, which adds to extrapyramidal effects.",
            "Take care with drugs that prolong the QT interval.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to rivastigmine or other carbamates.",
            "Do not give it after allergic contact dermatitis from the patch.",
        ],
        "cautions": [
            "Take care in sick sinus syndrome or conduction disease.",
            "Take care in peptic ulcer.",
            "Take care in asthma or COPD.",
            "Take care in a seizure disorder.",
            "Below 50 kg adverse effects are more frequent.",
        ],
        "boxed": [],
        "admin": [
            "Take capsules with morning and evening meals, and swallow them whole.",
            "Apply the patch to clean, dry, hairless skin on the back, upper arm or chest, and replace it every 24 hours.",
            "Remove the old patch first, and do not reuse the same site within 14 days.",
            "After more than 3 days off it, restart at the lowest dose.",
        ],
        "monitor": [
            "Check weight.",
            "Check the pulse.",
            "Watch for tremor and parkinsonism.",
            "Look at the skin at patch sites.",
        ],
        "refs": ["r3n_rivastigmine_caps", "r3n_exelon_patch", "r3n_nice_ng97"],
        "check": [],
    },
    # ------------------------------------------------------------------ Migraine and headache
    "sumatriptan": {
        "summary": "Sumatriptan is a serotonin 5-HT1B/1D agonist for acute migraine and, by injection or nasal spray, for acute cluster headache. The SC injection is one of the standard migraine treatments in the emergency department.",
        "adult": [
            {"for": "Acute migraine", "routes": [
                {"route": "Oral tablet", "lines": ["50 to 100 mg; 25 mg in the US label", "Repeat after at least 2 hours only if the headache returns after a response", "Maximum 200 mg in 24 hours (US) or 300 mg (UK)"]},
                {"route": "Subcutaneous injection", "lines": ["6 mg; a second dose after at least 1 hour only if the first helped", "Maximum 12 mg in 24 hours"]},
                {"route": "Nasal spray", "lines": ["5, 10 or 20 mg into one nostril; repeat after at least 2 hours", "Maximum 40 mg in 24 hours"]},
            ]},
            {"for": "Acute cluster headache", "routes": [
                {"route": "Subcutaneous injection", "lines": ["6 mg at attack onset; repeat after 1 hour if needed; maximum 12 mg in 24 hours", "NICE also lists nasal triptans and high-flow oxygen"]},
            ]},
        ],
        "paeds": [
            {"for": "Acute migraine, 12 to 17 years", "routes": [
                {"route": "Nasal spray", "lines": ["10 mg into one nostril", "NICE prefers a nasal triptan to an oral one at this age"]},
            ]},
        ],
        "paeds_note": "Oral tablets are not recommended under 18 in the UK. It is not established under 12.",
        "renal": [
            "Use it with caution. There is no set dose change.",
        ],
        "hepatic": [
            "In mild to moderate impairment the maximum single oral dose is 50 mg.",
            "It is contraindicated in severe impairment.",
        ],
        "pregnancy": [
            "Registry data from many first-trimester exposures show no clear rise in malformations.",
            "Use it if the benefit outweighs the risk.",
        ],
        "lactation": [
            "Small amounts pass into milk. The UK advice is to avoid breastfeeding for 12 hours after a dose and discard the milk.",
        ],
        "moa": "It activates 5-HT1B receptors on cranial blood vessels, which constricts them. It also activates 5-HT1D receptors on trigeminal nerve endings, which blocks the release of CGRP and other inflammatory neuropeptides.",
        "adverse": {
            "common": [
                "Tingling, warmth and flushing may occur.",
                "The chest, throat, neck or jaw may feel tight. This is usually not from the heart.",
                "Dizziness and drowsiness may occur.",
                "The injection site may hurt, and the nasal spray may taste bad.",
            ],
            "serious": [
                "Myocardial ischaemia, infarction and arrhythmias can occur, rarely in people without known heart disease.",
                "Stroke and cerebral haemorrhage can occur.",
                "Serotonin syndrome can occur.",
                "Seizures can occur.",
                "Use on 10 or more days a month can cause medication-overuse headache.",
            ],
        },
        "interactions": [
            "MAO-A inhibitors are contraindicated, because they raise its level sharply.",
            "Ergotamine, dihydroergotamine or another triptan within 24 hours adds to vasospasm.",
            "SSRIs, SNRIs, tricyclics, tramadol and linezolid can cause serotonin syndrome with it.",
            "Lithium may cause serotonin toxicity with it.",
        ],
        "contra": [
            "Do not give it in ischaemic heart disease or coronary vasospasm.",
            "Do not give it after a stroke or TIA.",
            "Do not give it in peripheral vascular disease or ischaemic bowel.",
            "Do not give it in uncontrolled hypertension.",
            "Do not give it in hemiplegic migraine or migraine with brainstem aura.",
            "Do not give it in Wolff-Parkinson-White or another arrhythmia with an accessory pathway.",
            "Do not give it within 2 weeks of an MAO-A inhibitor, or within 24 hours of an ergot or another triptan.",
            "Do not give it in severe hepatic impairment.",
        ],
        "cautions": [
            "Assess cardiovascular risk factors before the first dose.",
            "Take care in epilepsy.",
            "Take care in sulfonamide allergy.",
            "Over 65 years it is not recommended in the UK.",
        ],
        "boxed": [],
        "admin": [
            "Take it when the headache starts, not during the aura.",
            "Inject it into the thigh or upper arm.",
            "Combine an oral triptan with an NSAID or paracetamol, and add an antiemetic (NICE).",
            "If the headache is new or has changed, exclude a secondary cause before treating it as migraine.",
        ],
        "monitor": [
            "Assess cardiovascular risk before the first dose.",
            "Count days of acute medicine use each month.",
            "In hypertension check blood pressure.",
        ],
        "refs": ["d08_imigran_uk", "mi_imitrex_tab", "mi_imitrex_inj", "mi_imitrex_ns", "mi_nice_cg150", "mi_orr2016"],
        "check": ["Adolescent 10 mg nasal dose rests on NICE CG150 and UK nasal spray licensing. Confirm product licence locally"],
    },
    "rizatriptan": {
        "summary": "Rizatriptan is an oral 5-HT1B/1D agonist for acute migraine, as a tablet or a wafer that dissolves in the mouth. Propranolol raises its level, so the dose is halved.",
        "adult": [
            {"for": "Acute migraine", "routes": [
                {"route": "Tablet or orally disintegrating tablet", "lines": ["10 mg; 5 mg in the US label is also an option", "Repeat after at least 2 hours if the headache returns", "Maximum 2 doses in 24 hours (UK) or 30 mg (US)"]},
                {"route": "Patients taking propranolol", "lines": ["5 mg per dose, at least 2 hours after propranolol", "US maximum 15 mg in 24 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "Acute migraine, 6 to 17 years (US label)", "routes": [
                {"route": "Tablet or orally disintegrating tablet", "lines": ["Under 40 kg: 5 mg", "40 kg or more: 10 mg", "Single dose; a second dose in 24 hours was not studied", "On propranolol: 5 mg only if 40 kg or more; avoid if under 40 kg"]},
            ]},
        ],
        "paeds_note": "It is not established under 18 in the UK SmPC.",
        "renal": [
            "In mild to moderate impairment give 5 mg (UK).",
            "It is contraindicated in severe impairment (UK).",
        ],
        "hepatic": [
            "In mild to moderate impairment give 5 mg (UK).",
            "It is contraindicated in severe impairment (UK).",
        ],
        "pregnancy": [
            "It can be considered if it is clinically needed. Data in the later trimesters are limited.",
        ],
        "lactation": [
            "Low levels pass into milk. Avoid breastfeeding for 12 hours after a dose (UK).",
        ],
        "moa": "It activates 5-HT1B receptors on cranial vessels, which constricts them. It also activates 5-HT1D receptors on trigeminal nerve endings, which blocks neuropeptide release.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness and tingling may occur.",
                "Tiredness and tightness in the chest or throat may occur.",
                "Dry mouth and nausea may occur.",
            ],
            "serious": [
                "Myocardial ischaemia and arrhythmia are rare.",
                "Stroke is rare.",
                "Serotonin syndrome can occur.",
                "Angioedema and anaphylaxis are rare.",
                "Frequent use can cause medication-overuse headache.",
            ],
        },
        "interactions": [
            "Propranolol raises its level by about 70%, so use 5 mg.",
            "MAO-A inhibitors are contraindicated.",
            "An ergot drug or another triptan within 24 hours adds to vasospasm.",
            "SSRIs, SNRIs and other serotonergic drugs can cause serotonin syndrome with it.",
        ],
        "contra": [
            "Do not give it in ischaemic heart disease, coronary vasospasm or other significant cardiovascular disease.",
            "Do not give it after a stroke or TIA.",
            "Do not give it in uncontrolled hypertension.",
            "Do not give it in peripheral vascular disease.",
            "Do not give it in hemiplegic migraine or migraine with brainstem aura.",
            "Do not give it within 2 weeks of an MAO-A inhibitor, or within 24 hours of an ergot or triptan.",
            "Do not give it in severe renal or hepatic impairment (UK).",
        ],
        "cautions": [
            "Take care with cardiovascular risk factors.",
            "In phenylketonuria note that the wafers contain aspartame.",
            "It has not been studied systematically over 65.",
        ],
        "boxed": [],
        "admin": [
            "Place the wafer on the tongue to dissolve. No water is needed, but it is absorbed slightly more slowly.",
            "Do not take a second dose for an attack that did not respond to the first.",
        ],
        "monitor": [
            "Assess cardiovascular risk before the first use.",
            "Count days of acute medicine use each month.",
        ],
        "refs": ["d08_maxalt_uk", "mi_maxalt", "mi_nice_cg150"],
        "check": [],
    },
    "metoclopramide": {
        "summary": "Metoclopramide is a dopamine D2 antagonist that stops vomiting and speeds gastric emptying. It is given IV for acute migraine in the emergency department and for nausea after surgery. Extrapyramidal effects limit it to short courses.",
        "adult": [
            {"for": "Acute migraine in the emergency department", "routes": [
                {"route": "IV", "lines": ["10 mg by slow injection over at least 3 minutes, or infused over 15 to 20 minutes", "20 or 40 mg gave no extra benefit in a dose-finding trial"]},
            ]},
            {"for": "Nausea and vomiting, including postoperative", "routes": [
                {"route": "IV, IM or oral", "lines": ["10 mg up to three times daily, at least 6 hours apart", "Maximum 30 mg or 0.5 mg/kg in 24 hours, for up to 5 days", "Postoperative: 10 mg single dose (UK)"]},
            ]},
        ],
        "paeds": [
            {"for": "Second line: delayed chemotherapy nausea or established postoperative nausea, 1 to 18 years", "routes": [
                {"route": "IV", "lines": ["0.1 to 0.15 mg/kg up to three times daily; maximum 0.5 mg/kg in 24 hours", "10 to 14 kg: 1 mg; 15 to 19 kg: 2 mg; 20 to 29 kg: 2.5 mg", "30 to 60 kg: 5 mg; over 60 kg: 10 mg", "Maximum 48 hours for postoperative and 5 days for chemotherapy nausea"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "CrCl 15 to 60 mL/min: halve the dose",
            "CrCl 15 mL/min or less: reduce the daily dose by 75%",
        ],
        "hepatic": [
            "In severe impairment halve the dose.",
        ],
        "pregnancy": [
            "A large data set shows no malformation risk, and it can be used if needed.",
            "Avoid it near term, because the newborn can have extrapyramidal effects.",
        ],
        "lactation": [
            "Low levels enter milk. The UK label does not recommend it.",
        ],
        "moa": "It blocks D2 receptors in the chemoreceptor trigger zone and gut, and 5-HT3 receptors at higher doses. It also increases acetylcholine release in the upper gut, which speeds gastric emptying.",
        "adverse": {
            "common": [
                "Drowsiness and restlessness are common.",
                "Akathisia may occur, more so with a fast IV injection.",
                "Diarrhoea may occur.",
                "Blood pressure may fall.",
            ],
            "serious": [
                "Acute dystonia and oculogyric crisis can occur, mainly in young adults and children.",
                "Longer use can cause tardive dyskinesia, which may not reverse.",
                "Neuroleptic malignant syndrome can occur.",
                "IV use can cause bradycardia, heart block, QT prolongation and cardiac arrest.",
                "Methaemoglobinaemia can occur.",
            ],
        },
        "interactions": [
            "Levodopa and dopamine agonists are contraindicated, because each opposes the other.",
            "Antipsychotics, including prochlorperazine, add to extrapyramidal effects and neuroleptic malignant syndrome.",
            "It may prolong the block from suxamethonium and mivacurium.",
            "Serotonin syndrome has been reported with SSRIs.",
            "Alcohol and other CNS depressants add to sedation.",
            "Drugs that prolong the QT interval add to arrhythmia.",
        ],
        "contra": [
            "Do not give it in gut haemorrhage, obstruction or perforation.",
            "Do not give it in phaeochromocytoma.",
            "Do not give it after tardive dyskinesia or dystonia from neuroleptics.",
            "Do not give it in epilepsy.",
            "Do not give it in Parkinson's disease, or with levodopa or a dopamine agonist.",
            "Do not give it after methaemoglobinaemia from metoclopramide or in NADH cytochrome b5 reductase deficiency.",
            "Do not give it to children under 1 year.",
        ],
        "cautions": [
            "Take care in conduction disease, electrolyte disturbance or bradycardia.",
            "In older adults tardive dyskinesia is a risk.",
            "Reduce the dose in kidney or severe liver impairment.",
        ],
        "boxed": ["Tardive dyskinesia, which may be irreversible. Avoid use beyond 12 weeks (US label)"],
        "admin": [
            "Give it IV over at least 3 minutes, because a fast injection causes anxiety and restlessness.",
            "Treat acute dystonia with an anticholinergic such as procyclidine or benzatropine, or with diphenhydramine.",
            "In India 10 mg tablets and a 10 mg/2 mL injection are widely used.",
        ],
        "monitor": [
            "Watch for akathisia and dystonia during and after the dose.",
            "With IV use check heart rate and blood pressure.",
            "Add up the total daily dose, and keep the course short.",
        ],
        "refs": ["mi_mcp_uk", "mi_reglan_inj", "mi_mhra_mcp", "mi_friedman2011", "mi_orr2016", "mi_nice_cg150"],
        "check": [],
    },
    "prochlorperazine": {
        "summary": "Prochlorperazine is a phenothiazine that blocks D2 receptors. It treats severe nausea and vertigo and, IV or IM, acute migraine in the emergency department. It can cause dystonia and akathisia, and long courses can cause parkinsonism.",
        "adult": [
            {"for": "Acute migraine in the emergency department", "routes": [
                {"route": "IV", "lines": ["10 mg by slow injection, no faster than 5 mg/min", "Keep the patient lying down and watch for hypotension and akathisia"]},
            ]},
            {"for": "Severe nausea and vomiting", "routes": [
                {"route": "IM", "lines": ["5 to 10 mg deep IM every 3 to 4 hours if needed; maximum 40 mg/day"]},
                {"route": "IV", "lines": ["2.5 to 10 mg slowly, no faster than 5 mg/min; maximum 10 mg per dose, 40 mg/day"]},
                {"route": "Oral", "lines": ["Treatment: 20 mg, then 10 mg 2 hours later if needed", "Prevention: 5 to 10 mg two or three times daily"]},
            ]},
            {"for": "Vertigo and Meniere's disease", "routes": [
                {"route": "Oral", "lines": ["5 mg three times daily, up to 30 mg/day", "After several weeks, reduce gradually to 5 to 10 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Nausea and vomiting, only if unavoidable", "routes": [
                {"route": "Oral (UK)", "lines": ["0.25 mg/kg two or three times daily", "Not for children under 1 year or under 10 kg"]},
                {"route": "IM (US label)", "lines": ["2 years and over, 9 kg or more: 0.132 mg/kg deep IM", "IV not recommended in children"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Avoid it in renal dysfunction (UK label). If it is needed, use low doses.",
        ],
        "hepatic": [
            "Avoid it in liver dysfunction (UK label), because it can cause cholestatic jaundice.",
        ],
        "pregnancy": [
            "Avoid it unless the benefit outweighs the risk. There is no signal of malformations.",
            "After exposure in the third trimester monitor the newborn for extrapyramidal and withdrawal signs.",
        ],
        "lactation": [
            "Phenothiazines pass into milk, so stop breastfeeding while taking it.",
        ],
        "moa": "It blocks D2 receptors in the chemoreceptor trigger zone and vomiting centre, and also has antihistamine, antimuscarinic and alpha-blocking effects. In migraine it is thought to work by blocking dopamine in the brain.",
        "adverse": {
            "common": [
                "Akathisia and acute dystonia may occur.",
                "Drowsiness is common.",
                "Blood pressure may fall after an injection.",
                "Dry mouth and blurred vision may occur.",
            ],
            "serious": [
                "Prolonged use can cause parkinsonism, especially in older people.",
                "Tardive dyskinesia can occur.",
                "Neuroleptic malignant syndrome can occur.",
                "QT prolongation and torsades de pointes can occur.",
                "Agranulocytosis and cholestatic jaundice are rare.",
                "Mortality is higher in older people with dementia.",
            ],
        },
        "interactions": [
            "Alcohol, opioids and other CNS depressants add to sedation.",
            "Metoclopramide and other antipsychotics add to extrapyramidal effects.",
            "Levodopa and dopamine agonists oppose it, and it opposes them.",
            "Drugs that prolong the QT interval, and hypokalaemia, can cause torsades de pointes with it.",
            "Antihypertensives add to hypotension.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to phenothiazines.",
            "Do not give it in coma or marked CNS depression.",
            "Do not inject it in children under 2 years (US label).",
        ],
        "cautions": [
            "Avoid it in Parkinson's disease.",
            "Take care in epilepsy.",
            "In older adults use lower doses and short courses.",
            "Do not use it for behavioural symptoms of dementia.",
            "Take care in cardiovascular disease or QT risk.",
        ],
        "boxed": [
            "Mortality is higher in older patients with dementia-related psychosis (US label).",
        ],
        "admin": [
            "After an injection keep the patient lying flat for at least 30 minutes.",
            "In India Stemetil 5 mg tablets and an injection are common. Check the strength on the ampoule.",
            "In some countries buccal 3 mg tablets exist for vomiting.",
        ],
        "monitor": [
            "Check blood pressure after an injection.",
            "Watch for extrapyramidal signs.",
            "If neuroleptic malignant syndrome is suspected check temperature and rigidity.",
        ],
        "refs": ["mi_stemetil", "mi_pcz_inj", "mi_orr2016", "mi_nice_cg150", "mi_sign155"],
        "check": ["Indian Stemetil injection is commonly 12.5 mg/mL, unlike the 5 mg/mL US product. Confirm on the pack before dosing"],
    },
    "propranolol": {
        "summary": "Propranolol is a non-selective beta-blocker used first line to prevent migraine and to treat essential tremor. In neuro-ICU it is used off-label for paroxysmal sympathetic hyperactivity after brain injury.",
        "adult": [
            {"for": "Migraine prophylaxis", "routes": [
                {"route": "Oral", "lines": ["40 mg two or three times daily, increased weekly", "Usual 80 to 160 mg/day; long-acting once-daily forms suit adherence", "Allow at least 8 weeks at a target dose before judging"]},
            ]},
            {"for": "Essential tremor", "routes": [
                {"route": "Oral", "lines": ["40 mg two or three times daily, increased weekly", "Usual 80 to 160 mg/day"]},
            ]},
            {"for": "Paroxysmal sympathetic hyperactivity after brain injury (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["Reported doses: 20 to 60 mg every 4 to 6 hours", "Titrate to heart rate and blood pressure"]},
            ]},
            {"for": "Other indications", "routes": [
                {"route": "Oral", "lines": ["Hypertension: 80 mg twice daily, usual 160 to 320 mg/day", "Angina: 40 mg two or three times daily, usual 120 to 240 mg/day", "Arrhythmia, thyrotoxicosis, anxiety: 10 to 40 mg three or four times daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Migraine prophylaxis", "routes": [
                {"route": "Oral", "lines": ["Under 12 years: 20 mg two or three times daily", "12 years and over: adult dose"]},
            ]},
            {"for": "Arrhythmia, phaeochromocytoma, thyrotoxicosis", "routes": [
                {"route": "Oral", "lines": ["0.25 to 0.5 mg/kg three or four times daily, adjusted to response"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "Its half-life may lengthen, so start low and titrate carefully.",
        ],
        "hepatic": [
            "Its half-life lengthens, so start low.",
            "Take care in decompensated cirrhosis or portal hypertension, because it may bring on encephalopathy.",
        ],
        "pregnancy": [
            "Use it only if it is essential. It does not cause malformations, but it can reduce placental flow and fetal growth.",
            "Watch the newborn for bradycardia and hypoglycaemia.",
        ],
        "lactation": [
            "It passes into milk. The UK label does not recommend breastfeeding, though the infant receives low doses.",
        ],
        "moa": "It blocks beta-1 and beta-2 adrenoceptors, which slows the heart and reduces sympathetic drive. It is fat-soluble and enters the brain. In migraine it may act on cortical excitability and thalamic signalling.",
        "adverse": {
            "common": [
                "A slow pulse, cold hands and dizziness on standing may occur.",
                "Tiredness, poor sleep and vivid dreams may occur.",
                "Nausea and diarrhoea may occur.",
            ],
            "serious": [
                "Bronchospasm can occur in asthma or COPD.",
                "Heart block can occur, and heart failure can worsen.",
                "It can hide the signs of hypoglycaemia, especially in diabetes and in fasting children.",
                "Stopping it suddenly can cause rebound angina or arrhythmia.",
                "Depression can occur.",
            ],
        },
        "interactions": [
            "Verapamil and diltiazem can cause severe bradycardia, hypotension and heart failure with it.",
            "It raises rizatriptan levels by about 70%, so use rizatriptan 5 mg.",
            "Amiodarone and class I antiarrhythmics add to conduction block.",
            "If clonidine is stopped first, blood pressure can rebound.",
            "With insulin and sulfonylureas it can hide hypoglycaemia.",
            "NSAIDs weaken its effect on blood pressure.",
            "It raises lidocaine levels.",
        ],
        "contra": [
            "Do not give it in asthma or after bronchospasm.",
            "Do not give it in bradycardia, hypotension, cardiogenic shock or metabolic acidosis.",
            "Do not give it in second- or third-degree heart block or sick sinus syndrome.",
            "Do not give it in uncontrolled heart failure or Prinzmetal's angina.",
            "Do not give it in untreated phaeochromocytoma.",
            "Do not give it in severe peripheral arterial disease.",
            "Do not give it during prolonged fasting.",
        ],
        "cautions": [
            "Take care in diabetes.",
            "Take care in first-degree heart block.",
            "Patients with previous anaphylaxis may respond poorly to adrenaline.",
            "Take care in myasthenia gravis.",
            "Psoriasis may worsen.",
        ],
        "boxed": [],
        "admin": [
            "Taper it over 7 to 14 days when stopping.",
            "If it is stopped before surgery, stop it at least 24 hours before.",
            "In India 10, 20 and 40 mg tablets and long-acting 40 and 80 mg capsules are common.",
        ],
        "monitor": [
            "During titration check heart rate and blood pressure.",
            "Follow a headache diary.",
            "In diabetes explain that it can hide low glucose.",
            "In sympathetic storms check heart rate and blood pressure every hour.",
        ],
        "refs": ["mi_propranolol_uk", "mi_nice_cg150", "mi_sign155", "d08_meyfroidt2017"],
        "check": ["Paroxysmal sympathetic hyperactivity doses come from a review of published practice, not a trial or licence"],
    },
    "flunarizine": {
        "summary": "Flunarizine is a calcium-entry blocker with antihistamine action, widely used in India to prevent migraine. It is not licensed in the UK or US. It can cause weight gain, depression and parkinsonism.",
        "adult": [
            {"for": "Migraine prophylaxis", "routes": [
                {"route": "Oral", "lines": ["18 to 64 years: 10 mg once daily at night", "65 years and over: 5 mg once daily at night", "Stop if no clear benefit after 2 months"]},
                {"route": "Maintenance", "lines": ["Same daily dose with two drug-free days each week", "Interrupt after 6 months; restart only if migraine returns"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not licensed for children in the cited Irish and Canadian labels. Specialists in India sometimes use 5 mg at night for paediatric migraine.",
        "renal": [
            "Under 1% is excreted unchanged in urine, so no dose change is expected.",
        ],
        "hepatic": [
            "The liver metabolises it (CYP2D6). Use it with caution and consider a lower dose.",
        ],
        "pregnancy": [
            "There are no adequate human data, so avoid it unless it is clearly needed.",
        ],
        "lactation": [
            "It passes into animal milk, so avoid breastfeeding.",
        ],
        "moa": "It blocks calcium entry into cells and so protects them from calcium overload. It also blocks histamine and, weakly, dopamine, which explains the sedation and extrapyramidal effects.",
        "adverse": {
            "common": [
                "Weight gain and increased appetite are common.",
                "Drowsiness and tiredness are common.",
                "Nausea and heartburn may occur.",
                "Sleep may be poor.",
            ],
            "serious": [
                "Depression can occur, especially in women who have had it before.",
                "Extrapyramidal symptoms and parkinsonism can occur, mainly in older people.",
                "Milk discharge from the breast is rare.",
            ],
        },
        "interactions": [
            "Alcohol, hypnotics and sedatives add to drowsiness.",
            "Antipsychotics and metoclopramide add to extrapyramidal effects.",
            "Carbamazepine and phenytoin induce enzymes and lower its level.",
        ],
        "contra": [
            "Do not give it in current depression or after recurrent depression.",
            "Do not give it in parkinsonism or another extrapyramidal disorder.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In older adults start at 5 mg and watch for parkinsonism.",
            "With repeated doses it has a long half-life, so do not exceed the recommended dose.",
            "It sedates, so take care with driving.",
        ],
        "boxed": [],
        "admin": [
            "Give it at night, so that sedation helps sleep.",
            "In India 5 and 10 mg tablets are widely available.",
        ],
        "monitor": [
            "Ask about mood at each review.",
            "Watch for tremor, rigidity and slowness, especially over 65.",
            "Check weight.",
            "Judge the response at 2 months, and whether it is still needed at 6 months.",
        ],
        "refs": ["mi_flunarizine_ie", "mi_flunarizine_ca", "mi_nice_esuom33", "mi_sign155"],
        "check": ["Pregnancy, lactation and hepatic advice summarised from general label teaching. Confirm in the Irish SmPC", "Paediatric 5 mg dose reflects Indian practice, not a label"],
    },
    "candesartan": {
        "summary": "Candesartan is an angiotensin II receptor blocker for hypertension and heart failure. It is also used off-label to prevent migraine, especially when beta-blockers are unsuitable. It is contraindicated in pregnancy.",
        "adult": [
            {"for": "Migraine prophylaxis (off-label)", "routes": [
                {"route": "Oral", "lines": ["Target 16 mg once daily (SIGN 155)", "Often started at 8 mg for 1 week to limit dizziness"]},
            ]},
            {"for": "Hypertension", "routes": [
                {"route": "Oral", "lines": ["8 to 16 mg once daily to start", "Range 8 to 32 mg/day in one or two doses"]},
            ]},
            {"for": "Heart failure with reduced ejection fraction", "routes": [
                {"route": "Oral", "lines": ["4 mg once daily, doubled about every 2 weeks", "Target 32 mg once daily as tolerated"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypertension, 1 to 17 years (US label)", "routes": [
                {"route": "Oral", "lines": ["1 to under 6 years: 0.20 mg/kg once daily (suspension); range 0.05 to 0.4 mg/kg/day", "6 to 17 years, under 50 kg: 4 to 8 mg; range 2 to 16 mg/day", "6 to 17 years, 50 kg or more: 8 to 16 mg; range 4 to 32 mg/day"]},
            ]},
        ],
        "paeds_note": "It is not for children under 1 year: kidney development may be harmed.",
        "renal": [
            "In moderate to severe impairment or dialysis start low (4 mg in the UK).",
            "After starting check creatinine and potassium.",
        ],
        "hepatic": [
            "In moderate impairment the US label starts with 8 mg. The UK starts with 4 mg in mild to moderate impairment.",
            "In severe impairment or cholestasis avoid it.",
        ],
        "pregnancy": [
            "It is contraindicated in the second and third trimesters. Avoid it in the first.",
            "Stop it as soon as pregnancy is detected.",
        ],
        "lactation": ["It is not recommended, because there are no human data"],
        "moa": "It blocks the AT1 receptor, so angiotensin II cannot constrict vessels or release aldosterone. How it helps migraine is unclear.",
        "adverse": {
            "common": [
                "Dizziness and low blood pressure may occur, especially at the start.",
                "Potassium may rise.",
                "Creatinine may rise.",
                "Upper respiratory infection may occur.",
            ],
            "serious": [
                "Acute kidney injury can occur, especially with volume depletion, NSAIDs or renal artery stenosis.",
                "Potassium can rise severely.",
                "Angioedema is rare.",
                "In pregnancy it can injure or kill the fetus.",
            ],
        },
        "interactions": [
            "Aliskiren and ACE inhibitors can cause hypotension, hyperkalaemia and kidney injury with it.",
            "Potassium supplements, potassium-sparing diuretics and trimethoprim add to hyperkalaemia.",
            "It raises lithium levels.",
            "NSAIDs reduce its effect and add to kidney injury.",
            "With diuretics the first dose can cause hypotension.",
        ],
        "contra": [
            "Do not give it in pregnancy.",
            "Do not give it with aliskiren in diabetes or when eGFR is under 60 mL/min.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "Correct volume or salt depletion first.",
            "Take care in renal artery stenosis.",
            "Take care in aortic or mitral stenosis and hypertrophic cardiomyopathy.",
            "Migraine patients with normal blood pressure may feel dizzy.",
        ],
        "boxed": [
            "It is toxic to the fetus. Stop it as soon as pregnancy is detected (US label).",
        ],
        "admin": [
            "Give it once daily, with or without food.",
            "Discuss contraception before starting in women who could become pregnant.",
        ],
        "monitor": [
            "Check blood pressure.",
            "Check potassium and creatinine at baseline, 1 to 2 weeks after starting or a dose rise, and then periodically.",
            "Ask about pregnancy.",
            "In migraine follow the response with a headache diary.",
        ],
        "refs": ["mi_candesartan", "mi_sign155", "pi"],
        "check": ["8 mg starting step for migraine reflects trial practice, not SIGN text", "UK 4 mg renal and hepatic starting doses taken from general SmPC teaching. Confirm in a UK candesartan SmPC"],
    },
}
