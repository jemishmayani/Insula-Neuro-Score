# -*- coding: utf-8 -*-
"""Full drug pages, batch d10: statin, laxative, antiemetics, antiplatelets, H2 blocker, vitamins and antidotes.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d10_famotidine_inj": "Famotidine Injection USP prescribing information, Sagent Pharmaceuticals, revised Jul 2025 (FDA-approved labelling).",
    "d10_cilostazol_uk": "Cilostazol 100 mg tablets SmPC, Generics (UK) Limited (Viatris), electronic Medicines Compendium, text revised Apr 2026.",
    "d10_csps2": "Shinohara Y, Katayama Y, Uchiyama S, et al.; CSPS 2 group. Cilostazol for prevention of secondary stroke (CSPS 2): an aspirin-controlled, double-blind, randomised non-inferiority trial. Lancet Neurol. 2010;9(10):959-968.",
    "d10_cspscom": "Toyoda K, Uchiyama S, Yamaguchi T, et al.; CSPS.com Trial Investigators. Dual antiplatelet therapy using cilostazol for secondary prevention in patients with high-risk ischaemic stroke in Japan: a multicentre, open-label, randomised controlled trial. Lancet Neurol. 2019;18(6):539-548.",
    "d10_chance2": "Wang Y, Meng X, Wang A, et al.; CHANCE-2 Investigators. Ticagrelor versus clopidogrel in CYP2C19 loss-of-function carriers with stroke or TIA. N Engl J Med. 2021;385(27):2520-2530.",
    "d10_pawar2006": "Pawar KS, Bhoite RR, Pillay CP, Chavan SC, Malshikare DS, Garad SG. Continuous pralidoxime infusion versus repeated bolus injection to treat organophosphorus pesticide poisoning: a randomised controlled trial. Lancet. 2006;368(9553):2136-2141.",
    "d10_coughlin2021": "Coughlin CR 2nd, Tseng LA, Abdenur JE, et al. Consensus guidelines for the diagnosis and management of pyridoxine-dependent epilepsy due to alpha-aminoadipic semialdehyde dehydrogenase deficiency. J Inherit Metab Dis. 2021;44(1):178-192.",
    "d10_qpic_pyridoxine": "Queensland Poisons Information Centre. Pyridoxine: antidote stocking recommendation and dosing in isoniazid poisoning. Brisbane: Queensland Health; published Jul 2023.",
    "d10_dantrium_uk": "Dantrium IV 20 mg powder for solution for injection SmPC, Norgine Pharmaceuticals Limited, electronic Medicines Compendium, text revised 11 Mar 2025.",
    "d10_aoa_mh2021": "Association of Anaesthetists. Quick Reference Handbook 3-8: Malignant hyperthermia crisis, version 2. London: Association of Anaesthetists; 2021.",
    "d10_who_anc2016": "World Health Organization. WHO recommendations on antenatal care for a positive pregnancy experience. Geneva: WHO; 2016 (daily iron and folic acid recommendation).",
}

DETAIL = {
    "atorvastatin": {
        "summary": "Atorvastatin is a high-intensity statin. It prevents another event after ischaemic stroke or TIA, and is used for cardiovascular prevention and hyperlipidaemia. It is taken once daily at any time.",
        "adult": [
            {"for": "After ischaemic stroke or TIA of atherosclerotic origin", "routes": [
                {"route": "Oral", "lines": ["80 mg once daily, as used in SPARCL", "Aim for LDL cholesterol below 70 mg/dL; add ezetimibe if the target is not reached (American Heart Association 2021)", "Recheck lipids 4 to 12 weeks after starting or changing the dose"]},
            ]},
            {"for": "Hyperlipidaemia and cardiovascular prevention", "routes": [
                {"route": "Oral", "lines": ["Start 10 to 20 mg once daily; 40 mg if LDL needs to fall by more than 45%", "Range 10 to 80 mg once daily"]},
            ]},
            {"for": "Dose ceilings with interacting drugs (label)", "routes": [
                {"route": "Oral", "lines": ["Clarithromycin, itraconazole, letermovir, several boosted HIV protease inhibitors: maximum 20 mg daily", "Nelfinavir: maximum 40 mg daily", "Ciclosporin, gemfibrozil, tipranavir with ritonavir: avoid the combination"]},
            ]},
        ],
        "paeds": [
            {"for": "Heterozygous familial hypercholesterolaemia, age 10 and over", "routes": [
                {"route": "Oral", "lines": ["Start 10 mg once daily", "Maximum 20 mg once daily"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Kidney function does not affect its level.",
            "Haemodialysis does not remove it.",
            "Watch for myopathy, which is commoner in kidney impairment.",
        ],
        "hepatic": [
            "It is contraindicated in acute liver failure and decompensated cirrhosis.",
            "Exposure rises sharply in chronic alcoholic liver disease, so use it with care.",
            "Stop it if serious liver injury develops.",
        ],
        "pregnancy": [
            "Stop it once pregnancy is recognised, unless the patient's cardiovascular risk clearly needs continued treatment.",
            "Cohort data have not shown a clear rise in malformations, but they are limited.",
        ],
        "lactation": [
            "The label does not recommend breastfeeding during treatment.",
        ],
        "moa": "It blocks HMG-CoA reductase, the rate-limiting step in making cholesterol in the liver. Liver cells respond by making more LDL receptors, so they clear more LDL from blood. It also stabilises plaque, which adds to the benefit after stroke.",
        "adverse": {
            "common": [
                "Muscles, joints and limbs may ache.",
                "Diarrhoea and dyspepsia may occur.",
                "Nasopharyngitis and urinary infection were reported more often than with placebo.",
                "HbA1c and fasting glucose may rise slightly.",
            ],
            "serious": [
                "Myopathy and rhabdomyolysis can occur, more often over 65, in hypothyroidism or kidney impairment, or with interacting drugs.",
                "Immune-mediated necrotising myopathy persists after stopping.",
                "Hepatic failure is rare.",
                "In the SPARCL trial 80 mg caused more haemorrhagic strokes, especially after a previous haemorrhage.",
            ],
        },
        "interactions": [
            "Strong CYP3A4 inhibitors (clarithromycin, itraconazole and ritonavir) raise its level and cause myopathy, so cap the dose.",
            "Avoid ciclosporin and gemfibrozil.",
            "Rhabdomyolysis has been reported with systemic fusidic acid, so pause the statin.",
            "Colchicine and fibrates add to the risk of myopathy.",
            "Give rifampicin at the same time as atorvastatin, because a delayed dose loses effect.",
            "Large amounts of grapefruit juice raise its level.",
        ],
        "contra": [
            "Do not give it in acute liver failure or decompensated cirrhosis.",
            "Do not give it after hypersensitivity to atorvastatin.",
        ],
        "cautions": [
            "After a haemorrhagic stroke or lacunar infarct, weigh the 80 mg dose.",
            "Take care in untreated hypothyroidism, heavy alcohol use and older age.",
            "In aneurysmal SAH do not start a statin just to prevent vasospasm (American Heart Association 2023). Continue one already prescribed.",
        ],
        "boxed": [],
        "admin": [
            "Take it once daily at any time, with or without food.",
            "If a dose is missed, skip it and take the next at the usual time.",
            "In acute stroke NICE advises continuing an existing statin, and starting a new one after about 48 hours.",
        ],
        "monitor": [
            "Check the lipid profile 4 to 12 weeks after starting, then every year.",
            "Check liver enzymes at baseline, and later if there is a clinical reason.",
            "Check CK only if muscle symptoms appear.",
            "Check HbA1c in people at risk of diabetes.",
        ],
        "refs": ["opd_lipitor", "opd_sparcl", "opd_aha_sp2021", "aha_sah", "opd_nice_stroke"],
        "check": ["The 48-hour timing for starting a statin after acute stroke comes from older NICE wording carried into NG128. Confirm against the current guideline", "Fusidic acid and rifampicin timing points rest on general teaching and the UK SmPC rather than the cited US label"],
    },

    "lactulose": {
        "summary": "Lactulose is a sugar that is not absorbed. It is an osmotic laxative and lowers blood ammonia. It treats constipation in immobile and ICU patients, and treats and prevents hepatic encephalopathy.",
        "adult": [
            {"for": "Constipation, including opioid-related and after spinal cord injury", "routes": [
                {"route": "Oral solution (about 3.3 g per 5 mL)", "lines": ["Start 15 to 45 mL daily, once or in 2 doses", "Maintenance 15 to 30 mL daily", "Effect may take 2 to 3 days"]},
            ]},
            {"for": "Hepatic encephalopathy", "routes": [
                {"route": "Oral or nasogastric", "lines": ["30 to 45 mL three or four times daily", "Adjust to 2 to 3 soft stools a day", "Hourly 30 to 45 mL doses can be used at first to start a bowel response quickly (US label)"]},
                {"route": "Rectal retention enema (US label)", "lines": ["300 mL in 700 mL water or saline, held for 30 to 60 minutes", "Repeat every 4 to 6 hours if needed; switch to oral once the patient can swallow"]},
            ]},
        ],
        "paeds": [
            {"for": "Constipation (UK licence)", "routes": [
                {"route": "Oral", "lines": ["Under 1 year: up to 5 mL daily", "1 to 6 years: 5 to 10 mL daily", "7 to 14 years: start 15 mL daily, maintenance 10 to 15 mL daily"]},
            ]},
            {"for": "Hepatic encephalopathy (US label)", "routes": [
                {"route": "Oral", "lines": ["Infants: 2.5 to 10 mL daily in divided doses", "Older children and adolescents: 40 to 90 mL daily in divided doses, aiming for 2 to 3 soft stools"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, because almost none is absorbed.",
        ],
        "hepatic": [
            "No dose change is needed. Hepatic encephalopathy is a main use.",
        ],
        "pregnancy": [
            "It can be used, because very little is absorbed.",
        ],
        "lactation": [
            "It can be used, and no effect on the breastfed infant is expected.",
        ],
        "moa": "It reaches the colon unchanged, and bacteria ferment it to short-chain acids. These draw water into the bowel and soften stool. The acid also traps ammonia as ammonium and favours bacteria without urease, so less ammonia is absorbed.",
        "adverse": {
            "common": [
                "Wind and bloating are common in the first days, and cramps may occur.",
                "Nausea may occur, especially with the sweet taste.",
                "High doses may cause diarrhoea.",
            ],
            "serious": [
                "At the doses for hepatic encephalopathy profuse diarrhoea can cause dehydration, high sodium and low potassium.",
                "Hydrogen can build up in the bowel and explode during electrocautery.",
            ],
        },
        "interactions": [
            "Antacids and oral antibiotics may stop the colon becoming acid.",
            "Other laxatives can loosen stools and hide a poor response to lactulose in encephalopathy.",
            "With high doses diuretics and steroids add to potassium loss.",
        ],
        "contra": [
            "Do not give it in galactosaemia.",
            "Do not give it in bowel obstruction or perforation, or when perforation is a risk.",
            "Do not give it after hypersensitivity to lactulose.",
        ],
        "cautions": [
            "It contains some lactose, galactose and fructose, so take care in lactose intolerance and rare sugar malabsorption disorders.",
            "In diabetes take care with the doses for hepatic encephalopathy.",
            "If abdominal pain is unexplained exclude obstruction first.",
            "In neurocritical care watch sodium. High sodium from diarrhoea confuses the targets of osmotherapy.",
        ],
        "boxed": [],
        "admin": [
            "It can be diluted in water or juice to hide the taste.",
            "When needed give it through a nasogastric tube.",
            "Before bowel procedures with electrocautery prepare the bowel with a solution that does not ferment.",
        ],
        "monitor": [
            "Record how often the bowels open and how loose the stool is.",
            "At high doses check sodium, potassium and fluid balance.",
            "In hepatic encephalopathy follow mental state and the trend in ammonia.",
        ],
        "refs": ["icu_duphalac", "icu_lactulose_us"],
        "check": ["Paediatric hepatic encephalopathy doses and the hourly loading approach are from the US lactulose label. Confirm against the product used locally"],
    },

    "droperidol": {
        "summary": "Droperidol is a butyrophenone dopamine antagonist. Low doses prevent and treat nausea and vomiting after surgery. A boxed warning on QT prolongation limits its use, and it is not widely marketed in India.",
        "adult": [
            {"for": "Postoperative nausea and vomiting", "routes": [
                {"route": "IV or IM", "lines": ["Label: maximum initial dose 2.5 mg; further 1.25 mg doses only with caution", "Prevention (2026 consensus): 0.625 mg IV at the end of surgery", "Obtain a 12-lead ECG first; do not give if the QTc is prolonged"]},
            ]},
            {"for": "Older or debilitated patients", "routes": [
                {"route": "IV or IM", "lines": ["Start with a reduced dose; age over 65 adds to QT risk"]},
            ]},
        ],
        "paeds": [
            {"for": "Postoperative nausea and vomiting, age 2 to 12", "routes": [
                {"route": "IV or IM", "lines": ["Maximum initial dose 0.1 mg/kg", "Not established under 2 years"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "There is no set dose change. The kidney clears part of it, so use it with caution.",
        ],
        "hepatic": [
            "There is no set dose change. The liver clears it, so use it with caution.",
        ],
        "pregnancy": [
            "Human data are inadequate, so use it only if it is clearly needed.",
            "It is not recommended during labour and delivery.",
        ],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "It blocks dopamine D2 receptors in the chemoreceptor trigger zone. Low doses stop vomiting, and higher doses sedate. It also blocks cardiac potassium channels, which prolongs the QT interval.",
        "adverse": {
            "common": [
                "Mild hypotension and tachycardia may occur.",
                "Drowsiness, restlessness, anxiety and low mood may occur.",
                "Akathisia and dystonia may occur.",
            ],
            "serious": [
                "QT prolongation, torsades de pointes and cardiac arrest can occur, even at standard doses.",
                "Neuroleptic malignant syndrome can occur.",
                "Laryngospasm, bronchospasm and anaphylaxis are rare.",
            ],
        },
        "interactions": [
            "Avoid ondansetron, haloperidol, amiodarone, macrolides, quinolones and other drugs that prolong the QT interval.",
            "If a drug lowers potassium or magnesium, correct them first.",
            "Opioids, anaesthetics and benzodiazepines add to sedation, so reduce both.",
            "Levodopa and dopamine agonists oppose it, and it opposes them. Avoid it in Parkinson's disease.",
            "With MAO inhibitors use extreme caution.",
        ],
        "contra": [
            "Do not give it in known or suspected QT prolongation (QTc above 440 ms in men, above 450 ms in women), including congenital long QT.",
            "Do not give it after hypersensitivity to droperidol.",
        ],
        "cautions": [
            "QT prolongation is more likely in heart failure, bradycardia, hypokalaemia, hypomagnesaemia, age over 65 and alcohol misuse.",
            "In phaeochromocytoma severe hypertension has been reported.",
            "Take care in Parkinson's disease and other movement disorders.",
            "After craniotomy sedation and extrapyramidal signs can confuse the neurological assessment.",
        ],
        "boxed": ["QT prolongation and torsades de pointes, some fatal. ECG before every dose. Avoid with prolonged QTc. Monitor ECG for 2 to 3 hours after. Reserve for patients who fail other treatments."],
        "admin": [
            "Give it slowly IV, or deep IM.",
            "Have fluids and other measures ready for hypotension. Avoid adrenaline, which may lower pressure further.",
        ],
        "monitor": [
            "Record a 12-lead ECG before it, and monitor the ECG for 2 to 3 hours after.",
            "Check potassium and magnesium.",
            "Check blood pressure and the level of sedation.",
            "Watch for extrapyramidal signs, and check temperature.",
        ],
        "refs": ["r3a_droperidol", "p3_gan2026"],
        "check": ["Availability in India is limited. Confirm a local source before relying on it"],
    },

    "granisetron": {
        "summary": "Granisetron is a long-acting 5-HT3 antagonist. It prevents and treats nausea and vomiting after surgery, including craniotomy, and nausea from chemotherapy. In India it is available as an injection and tablets.",
        "adult": [
            {"for": "Postoperative nausea and vomiting", "routes": [
                {"route": "IV", "lines": ["Prevention: 1 mg over 30 seconds before induction or before reversal of anaesthesia", "Treatment: 1 mg over 30 seconds", "The 2026 consensus gives a range of 0.1 to 3 mg IV at the end of surgery"]},
            ]},
            {"for": "Chemotherapy-induced nausea and vomiting", "routes": [
                {"route": "IV", "lines": ["10 micrograms/kg over 5 minutes, within 30 minutes before chemotherapy, on chemotherapy days only"]},
                {"route": "Oral", "lines": ["2 mg once daily or 1 mg twice daily on chemotherapy days"]},
            ]},
        ],
        "paeds": [
            {"for": "Chemotherapy-induced nausea and vomiting, age 2 to 16", "routes": [
                {"route": "IV", "lines": ["10 micrograms/kg within 30 minutes before chemotherapy"]},
            ]},
        ],
        "paeds_note": "It is not recommended for postoperative nausea in children: efficacy was not shown and QT prolongation was seen in a paediatric trial.",
        "renal": [
            "No dose change is needed. Clearance is unchanged in severe kidney failure.",
        ],
        "hepatic": [
            "No dose change is advised, although clearance is roughly halved.",
        ],
        "pregnancy": [
            "Animal studies showed no harm, but human data are limited. Use it only if it is clearly needed.",
        ],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "It blocks serotonin 5-HT3 receptors on vagal nerves in the gut and in the chemoreceptor trigger zone. It has a longer half-life than ondansetron and does not speed gut transit.",
        "adverse": {
            "common": [
                "Headache is common.",
                "Constipation and abdominal pain may occur.",
                "Fever and weakness may occur, and liver enzymes may rise after surgery.",
            ],
            "serious": [
                "The QT interval can lengthen.",
                "Serotonin syndrome can occur with other serotonergic drugs, and some cases were fatal.",
                "Hypersensitivity can occur, including in people allergic to other 5-HT3 antagonists.",
            ],
        },
        "interactions": [
            "SSRIs, SNRIs, MAO inhibitors, fentanyl, tramadol, lithium and methylene blue can cause serotonin syndrome with it.",
            "Other drugs that prolong the QT interval add to its effect.",
            "Enzyme inducers such as phenobarbital raise its clearance by about a quarter.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to granisetron or any component.",
        ],
        "cautions": [
            "Take care in arrhythmia, conduction disease or electrolyte imbalance, or with other QT drugs.",
            "After abdominal or spinal surgery it can hide ileus or gastric distension. It does not replace nasogastric suction.",
        ],
        "boxed": [],
        "admin": [
            "For nausea and vomiting after surgery give it undiluted over 30 seconds.",
            "For chemotherapy it may be diluted in 20 to 50 mL saline or glucose 5% and infused over 5 minutes.",
            "Multi-dose vials contain parabens.",
        ],
        "monitor": [
            "Check the ECG when there are QT risk factors.",
            "With other serotonergic drugs look for signs of serotonin syndrome.",
            "After abdominal surgery check bowel sounds and distension.",
        ],
        "refs": ["r3a_granisetron", "p3_gan2026"],
        "check": ["The oral chemotherapy dose is from general teaching rather than the cited injection label"],
    },

    "ticagrelor": {
        "summary": "Ticagrelor is an oral antiplatelet that blocks P2Y12 reversibly and does not need activation in the liver. It is used with aspirin for a short course after a minor stroke or high-risk TIA, and for acute coronary syndrome.",
        "adult": [
            {"for": "Minor ischaemic stroke (NIHSS 5 or less) or high-risk TIA", "routes": [
                {"route": "Oral", "lines": ["180 mg loading dose, then 90 mg twice daily for up to 30 days", "Aspirin 300 to 325 mg load, then 75 to 100 mg daily", "Not for NIHSS above 5 or patients who had thrombolysis (label)"]},
            ]},
            {"for": "Minor stroke or TIA in CYP2C19 loss-of-function carriers (CHANCE-2)", "routes": [
                {"route": "Oral", "lines": ["180 mg load, then 90 mg twice daily for 90 days", "Aspirin for the first 21 days only"]},
            ]},
            {"for": "Acute coronary syndrome or prior MI", "routes": [
                {"route": "Oral", "lines": ["180 mg load, then 90 mg twice daily for a year, then 60 mg twice daily", "With aspirin 75 to 100 mg daily"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established in children. A trial in sickle cell disease did not show benefit.",
        "renal": [
            "No dose change is needed.",
            "It has not been studied in dialysis. Exposure is higher on haemodialysis, which does not remove it.",
        ],
        "hepatic": [
            "Avoid it in severe impairment.",
            "In moderate impairment data are limited and exposure is higher, so weigh the risk and benefit.",
            "No change is needed in mild impairment.",
        ],
        "pregnancy": [
            "Human data are limited to case reports. Animal studies showed harm at high doses.",
            "Use it only if the benefit is clear.",
        ],
        "lactation": [
            "The label does not recommend breastfeeding.",
        ],
        "moa": "It binds the platelet P2Y12 ADP receptor reversibly and blocks activation by ADP. It acts directly and through an active metabolite. Platelet function returns as the drug clears, over 3 to 5 days.",
        "adverse": {
            "common": [
                "Breathlessness occurs in about 14 to 21%. It is usually mild and settles by itself.",
                "Bruising, nosebleeds and minor bleeding are common.",
                "Dizziness, nausea and diarrhoea may occur.",
                "Uric acid and creatinine may rise.",
            ],
            "serious": [
                "Major and fatal bleeding can occur, including intracranial haemorrhage.",
                "Ventricular pauses, bradyarrhythmia and AV block can occur.",
                "Central sleep apnoea and Cheyne-Stokes breathing can occur.",
            ],
        },
        "interactions": [
            "Avoid strong CYP3A inhibitors (clarithromycin, ketoconazole and ritonavir).",
            "Avoid strong CYP3A inducers (rifampicin, phenytoin, carbamazepine and phenobarbital), because its effect becomes unreliable.",
            "Aspirin above 100 mg daily reduces its benefit.",
            "Avoid simvastatin or lovastatin above 40 mg daily. Rosuvastatin levels rise.",
            "Monitor digoxin levels.",
            "Morphine and other opioids slow and weaken its absorption.",
            "Anticoagulants, other antiplatelets and NSAIDs add to bleeding.",
        ],
        "contra": [
            "Do not give it after any intracranial haemorrhage.",
            "Do not give it during active pathological bleeding.",
            "Do not give it after hypersensitivity to ticagrelor.",
        ],
        "cautions": [
            "Take care in sick sinus syndrome or high-grade AV block without a pacemaker.",
            "It causes breathlessness, so take care in asthma or COPD.",
            "It can make functional tests for heparin-induced thrombocytopenia falsely negative.",
        ],
        "boxed": ["Significant, sometimes fatal, bleeding. Do not use with active bleeding or prior intracranial haemorrhage. Do not start before urgent CABG.", "Aspirin doses above 100 mg daily reduce its effectiveness."],
        "admin": [
            "Take it with or without food.",
            "Tablets can be crushed in water and swallowed, or given through a nasogastric tube.",
            "If a dose is missed, take the next one at the usual time.",
            "Where possible stop it 5 days before surgery with a major risk of bleeding. Restart it once haemostasis is secure.",
        ],
        "monitor": [
            "Look for signs of bleeding, and check haemoglobin if you suspect it.",
            "Check heart rate and rhythm in patients at risk of bradycardia.",
            "Ask about breathlessness.",
        ],
        "refs": ["r3a_brilinta", "d10_chance2", "frontera2016"],
        "check": ["No approved reversal agent. Neurocritical Care Society 2016 suggests platelet transfusion only for antiplatelet-associated ICH needing surgery. Confirm current guidance"],
    },

    "prasugrel": {
        "summary": "Prasugrel is a potent antiplatelet that blocks P2Y12 irreversibly. It is used with aspirin in acute coronary syndrome treated with PCI. It is contraindicated after stroke or TIA, which matters when neurology reviews cardiac patients.",
        "adult": [
            {"for": "Acute coronary syndrome managed with PCI", "routes": [
                {"route": "Oral", "lines": ["60 mg loading dose, then 10 mg once daily", "With aspirin 75 to 325 mg daily", "Weight under 60 kg: consider 5 mg daily (not prospectively studied)"]},
            ]},
            {"for": "Patient with a new stroke or TIA while on prasugrel", "routes": [
                {"route": "Oral", "lines": ["Stop prasugrel and switch to another antiplatelet in discussion with cardiology"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established in children. A trial in sickle cell disease did not meet its goal.",
        "renal": [
            "No dose change is needed.",
            "Experience in end-stage kidney disease is limited, and the risk of bleeding is higher.",
        ],
        "hepatic": [
            "No dose change is needed in mild or moderate impairment.",
            "Severe impairment has not been studied, and the risk of bleeding is higher.",
        ],
        "pregnancy": [
            "There are no human data. Animal studies showed no malformations.",
            "Weigh the benefit against the possible risk.",
        ],
        "lactation": [
            "There are no human data, but metabolites were found in rat milk. Weigh the risk to the infant against the mother's need.",
        ],
        "moa": "It is a prodrug that the gut and liver convert to an active metabolite, which binds the P2Y12 receptor permanently. Platelets stay inhibited for their lifespan, so recovery takes 5 to 9 days.",
        "adverse": {
            "common": [
                "Nosebleeds, bruising and gastrointestinal bleeding are common.",
                "Blood pressure may rise or fall.",
                "Headache, back pain, nausea and breathlessness may occur.",
            ],
            "serious": [
                "Major and fatal bleeding is more frequent than with clopidogrel.",
                "Intracranial haemorrhage can occur, more often after a previous stroke.",
                "Thrombotic thrombocytopenic purpura can occur, even within 2 weeks.",
                "Angioedema and other hypersensitivity can occur, including in people allergic to clopidogrel.",
            ],
        },
        "interactions": [
            "Warfarin and other anticoagulants add to bleeding.",
            "Long-term NSAIDs add to bleeding.",
            "Morphine and other opioids make its active metabolite rise later and less.",
            "Fibrinolytics and other antiplatelets add to bleeding.",
        ],
        "contra": [
            "Do not give it after a TIA or stroke.",
            "Do not give it during active pathological bleeding.",
            "Do not give it after hypersensitivity to prasugrel.",
        ],
        "cautions": [
            "From the age of 75 it is generally not recommended unless the patient has diabetes or a previous MI.",
            "Take care when weight is under 60 kg.",
            "Stop it at least 7 days before surgery where possible.",
        ],
        "boxed": ["Significant, sometimes fatal, bleeding. Contraindicated after TIA or stroke. Generally not recommended at 75 or over. Do not start before urgent CABG. Stop at least 7 days before surgery where possible."],
        "admin": [
            "Take it once daily with or without food.",
            "Do not stop it early without advice from cardiology, because the risk of stent thrombosis rises.",
        ],
        "monitor": [
            "Look for signs of bleeding.",
            "Check the platelet count and blood film if TTP is suspected.",
        ],
        "refs": ["r3a_effient", "frontera2016"],
        "check": ["Reversal in prasugrel-associated ICH (platelet transfusion if surgery is needed) is summarised from Neurocritical Care Society 2016. Confirm current guidance"],
    },

    "cilostazol": {
        "summary": "Cilostazol is a phosphodiesterase III inhibitor that reversibly inhibits platelets and dilates vessels. It is licensed for intermittent claudication. In East Asia it is used for secondary stroke prevention, with a lower risk of bleeding than aspirin.",
        "adult": [
            {"for": "Intermittent claudication", "routes": [
                {"route": "Oral", "lines": ["100 mg twice daily, 30 minutes before breakfast and the evening meal", "Review at 3 months; stop if walking has not improved", "50 mg twice daily with strong CYP3A4 or CYP2C19 inhibitors"]},
            ]},
            {"for": "Secondary prevention of non-cardioembolic ischaemic stroke (off-label)", "routes": [
                {"route": "Oral", "lines": ["100 mg twice daily alone (CSPS 2), or added to aspirin or clopidogrel in high-risk patients (CSPS.com)", "Trials were done in Japan; use outside East Asia is less established"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": [
            "No change is needed if creatinine clearance is above 25 mL/min.",
            "The UK label contraindicates it at 25 mL/min or below.",
        ],
        "hepatic": [
            "No change is needed in mild impairment.",
            "The UK label contraindicates it in moderate or severe impairment.",
        ],
        "pregnancy": [
            "The UK label contraindicates it. Animal studies showed reproductive toxicity.",
        ],
        "lactation": ["It is not recommended"],
        "moa": "It inhibits phosphodiesterase III, which raises cyclic AMP in platelets and vascular smooth muscle. Platelets are reversibly inhibited and arteries dilate. Platelet function recovers within about 4 days of stopping.",
        "adverse": {
            "common": [
                "Headache is very common, and dizziness may occur.",
                "Diarrhoea and abnormal stools are very common. Nausea and dyspepsia may occur.",
                "Palpitations, tachycardia and oedema may occur.",
                "Bruising and rash may occur.",
            ],
            "serious": [
                "Angina, arrhythmia and ventricular ectopy can occur.",
                "Heart failure can worsen.",
                "Bleeding can occur, including in the retina.",
                "Thrombocytopenia, agranulocytosis and aplastic anaemia are rare.",
            ],
        },
        "interactions": [
            "Halve the dose with CYP3A4 inhibitors (erythromycin, clarithromycin and ketoconazole) and CYP2C19 inhibitors (omeprazole).",
            "Aspirin, clopidogrel and anticoagulants add to bleeding. Avoid it with two or more other antithrombotic drugs.",
            "Levels of statins metabolised by CYP3A4 rise.",
            "Antihypertensives add to hypotension and reflex tachycardia.",
            "Smoking lowers its level.",
        ],
        "contra": [
            "Do not give it in heart failure of any severity.",
            "Do not give it when creatinine clearance is 25 mL/min or less, or in moderate or severe liver impairment.",
            "Do not give it in pregnancy.",
            "Do not give it to a patient who is likely to bleed. This includes haemorrhagic stroke within 6 months, active peptic ulcer and proliferative diabetic retinopathy.",
            "Do not give it in ventricular tachycardia or fibrillation, QTc prolongation or severe tachyarrhythmia.",
            "Do not give it in unstable angina, or within 6 months of an MI or coronary intervention.",
            "Do not give it with two or more other antiplatelet or anticoagulant drugs.",
        ],
        "cautions": [
            "Take care in atrial fibrillation or flutter and ectopy.",
            "Monitor stable coronary disease closely.",
            "Dizziness may affect driving.",
        ],
        "boxed": ["Contraindicated in heart failure of any severity, because related PDE III inhibitors reduced survival in advanced heart failure."],
        "admin": [
            "Take it on an empty stomach, because food raises its level and side effects.",
            "The UK label advises stopping it 5 days before elective surgery when antiplatelet cover is not needed.",
        ],
        "monitor": [
            "Check the blood count, especially in the first months.",
            "Check heart rate and rhythm, and look for angina and heart failure.",
            "Look for bleeding.",
        ],
        "refs": ["d10_cilostazol_uk", "r3a_pletal", "d10_csps2", "d10_cspscom"],
        "check": ["Stroke prevention doses come from Japanese trials. No Western licence or guideline endorses it as first line"],
    },

    "famotidine": {
        "summary": "Famotidine is a histamine H2 antagonist that reduces gastric acid, IV or by mouth. It prevents stress ulcers in ICU, and treats peptic ulcer and reflux when a proton pump inhibitor is unsuitable.",
        "adult": [
            {"for": "Stress ulcer prophylaxis in ventilated or high-risk ICU patients (off-label)", "routes": [
                {"route": "IV", "lines": ["20 mg every 12 hours", "Stop when risk factors resolve or enteral feeding is established"]},
                {"route": "Oral or nasogastric", "lines": ["20 mg twice daily"]},
            ]},
            {"for": "Peptic ulcer, reflux and hypersecretory states", "routes": [
                {"route": "IV", "lines": ["20 mg every 12 hours; switch to oral when possible", "Hypersecretory states: start 20 mg every 12 hours and titrate"]},
            ]},
        ],
        "paeds": [
            {"for": "Peptic ulcer, age 1 year and over", "routes": [
                {"route": "IV", "lines": ["0.25 mg/kg every 12 hours (maximum 20 mg per dose)", "Can increase to 0.5 mg/kg every 12 hours, still maximum 20 mg per dose"]},
            ]},
        ],
        "paeds_note": "It is not established under 1 year. Multi-dose vials contain benzyl alcohol, which is dangerous in neonates.",
        "renal": [
            "Creatinine clearance 30 to 60 mL/min: 20 mg once daily",
            "Below 30 mL/min: 10 mg once daily",
            "In hypersecretory states avoid it when clearance is below 60 mL/min.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Decades of H2 antagonist use show no rise in birth defects or miscarriage.",
        ],
        "lactation": [
            "Small amounts pass into milk with no effect seen in infants, so it is acceptable.",
        ],
        "moa": "It competitively blocks histamine H2 receptors on parietal cells, which reduces basal, night-time and stimulated acid. Unlike cimetidine it does not inhibit liver CYP enzymes.",
        "adverse": {
            "common": [
                "Headache and dizziness may occur.",
                "Constipation and diarrhoea may occur.",
                "The injection site may be irritated.",
            ],
            "serious": [
                "Confusion, delirium, hallucinations and seizures can occur, mainly in older people and kidney impairment.",
                "In kidney impairment QT prolongation and arrhythmia can occur.",
                "Low blood counts, hepatitis, Stevens-Johnson syndrome and anaphylaxis are rare.",
            ],
        },
        "interactions": [
            "Avoid tizanidine, because its level rises and causes hypotension, bradycardia and sedation.",
            "Itraconazole, ketoconazole, atazanavir, dasatinib and some iron salts need acid, so less of them is absorbed.",
            "Probenecid raises its level.",
        ],
        "contra": [
            "Do not give it after serious hypersensitivity to famotidine or another H2 antagonist.",
        ],
        "cautions": [
            "In kidney impairment reduce the dose.",
            "In older patients watch for delirium, which can look like neurological deterioration.",
            "Relief of symptoms does not exclude gastric cancer.",
        ],
        "boxed": [],
        "admin": [
            "Give an IV push over at least 2 minutes.",
            "For an infusion dilute it in 100 mL saline, glucose or Hartmann's, and give it over 15 to 30 minutes.",
            "The diluted solution keeps for 48 hours in a fridge.",
        ],
        "monitor": [
            "Check kidney function.",
            "In older or kidney-impaired patients follow mental state.",
            "Review the need for prophylaxis every day.",
        ],
        "refs": ["d10_famotidine_inj", "r3a_famotidine", "opd_revise"],
        "check": ["Stress ulcer prophylaxis dosing is off-label and rests on general ICU practice. REVISE tested pantoprazole, not famotidine", "Oral 20 mg twice daily for prophylaxis is general teaching, not in the injection label"],
    },

    "thiamine": {
        "summary": "Thiamine is vitamin B1. In suspected Wernicke encephalopathy it is given urgently in high doses, and patients at risk get it before glucose. It also treats refeeding risk, beriberi and malnutrition.",
        "adult": [
            {"for": "Suspected or confirmed Wernicke encephalopathy", "routes": [
                {"route": "IV (thiamine 100 mg/mL ampoules, common in India)", "lines": ["EFNS: 200 mg three times daily, diluted and infused, before any carbohydrate", "Many units give 500 mg three times daily for 2 to 3 days, then 250 mg daily for 3 to 5 days", "Continue until there is no further clinical improvement"]},
                {"route": "IV Pabrinex high potency (UK)", "lines": ["2 to 3 pairs of ampoules (each pair has 250 mg thiamine) every 8 hours", "Dilute in 50 to 100 mL saline or glucose 5% and infuse over 30 minutes"]},
            ]},
            {"for": "Prevention in alcohol misuse, malnutrition, hyperemesis or refeeding risk", "routes": [
                {"route": "IV or IM", "lines": ["Give before glucose or feeding in anyone at risk, for example 1 Pabrinex pair or 250 mg daily for 3 to 5 days"]},
                {"route": "Oral", "lines": ["Refeeding risk: 200 to 300 mg daily from before feeding and for the first 10 days (NICE)", "Mild chronic deficiency: 50 to 100 mg daily"]},
            ]},
            {"for": "Wet beriberi or deficiency neuropathy", "routes": [
                {"route": "IV then oral", "lines": ["IV doses as above until improving, then oral 100 mg three times daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Thiamine depletion (Pabrinex SmPC)", "routes": [
                {"route": "IV infusion", "lines": ["Under 6 years: a quarter of the adult dose", "6 to 10 years: a third", "10 to 14 years: half to two-thirds", "14 years and over: adult dose"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed, because excess is excreted in urine.",
            "Haemodialysis removes thiamine. Pabrinex gives 1 pair every 2 weeks after dialysis.",
        ],
        "hepatic": [
            "No dose change is needed. Patients with alcohol-related liver disease are a key group at risk.",
        ],
        "pregnancy": [
            "No harm has been reported at treatment doses. Hyperemesis gravidarum is a known cause of Wernicke encephalopathy, so do not withhold it.",
        ],
        "lactation": [
            "It passes into breast milk, and treatment doses are considered compatible.",
        ],
        "moa": "It is converted to thiamine diphosphate, a coenzyme for pyruvate dehydrogenase, alpha-ketoglutarate dehydrogenase and transketolase. Without it neurones cannot use glucose. The thalami, mamillary bodies and periaqueductal grey are damaged first.",
        "adverse": {
            "common": [
                "The injection site may hurt or swell.",
                "Tingling may occur during the infusion.",
            ],
            "serious": [
                "Anaphylaxis is rare with IV preparations, and less likely with a slow infusion.",
                "Blood pressure can fall.",
            ],
        },
        "interactions": [
            "Fluorouracil stops thiamine being activated.",
            "Long-term loop diuretics increase its loss in urine.",
            "Combined B vitamin injections contain pyridoxine, which can weaken plain levodopa.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to thiamine or any component.",
        ],
        "cautions": [
            "When giving it IV have resuscitation equipment ready.",
            "In hypoglycaemia never delay glucose while waiting for thiamine. Give both.",
        ],
        "boxed": [],
        "admin": [
            "Dilute IV doses in 50 to 100 mL saline or glucose 5%, and infuse them over 30 minutes.",
            "Pabrinex is IV only and must not be given by any other route.",
            "At high doses little is absorbed by mouth, so use IV in suspected Wernicke encephalopathy.",
            "Treat on suspicion, because only a minority have the classic triad.",
        ],
        "monitor": [
            "Check confusion, eye movements, nystagmus and gait every day.",
            "Watch for anaphylaxis during and after the infusion.",
            "Check magnesium, because low magnesium weakens the response to thiamine.",
        ],
        "refs": ["r3n_efns_wernicke", "p3_thomson2002", "r3n_pabrinex", "r3n_thiamine_tab", "el_nice_refeed"],
        "check": ["The 500 mg three times daily regimen is the Royal College of Physicians 2002 Pabrinex regimen expressed as thiamine. Trial evidence for the ideal dose is lacking", "The magnesium point and loop diuretic interaction rest on general teaching"],
    },

    "pyridoxine": {
        "summary": "Pyridoxine is vitamin B6. It prevents and treats neuropathy from isoniazid, and is the antidote for isoniazid-induced seizures. In pyridoxine-dependent epilepsy it is given for life. Large long-term doses cause a sensory neuropathy.",
        "adult": [
            {"for": "Isoniazid poisoning with seizures or coma", "routes": [
                {"route": "IV", "lines": ["Give 1 mg for each mg of isoniazid taken, up to 5 g", "Amount unknown: 5 g", "Give at about 500 mg per minute in glucose 5%; repeat after 30 minutes if seizures continue"]},
            ]},
            {"for": "Isoniazid neuropathy, treatment", "routes": [
                {"route": "Oral", "lines": ["50 mg three times daily"]},
            ]},
            {"for": "Prevention of isoniazid neuropathy", "routes": [
                {"route": "Oral", "lines": ["10 to 25 mg daily in at-risk groups, as in national TB programmes", "At risk: diabetes, alcohol misuse, malnutrition, HIV, kidney failure, pregnancy and breastfeeding"]},
            ]},
            {"for": "Pyridoxine-dependent epilepsy in adults", "routes": [
                {"route": "Oral", "lines": ["200 to 500 mg daily, usually with dietary lysine restriction under a specialist"]},
            ]},
        ],
        "paeds": [
            {"for": "Suspected pyridoxine-dependent epilepsy in a neonate or infant", "routes": [
                {"route": "IV", "lines": ["Trial: 100 mg, repeated up to a total of 500 mg, ideally with EEG and respiratory support ready"]},
                {"route": "Oral maintenance", "lines": ["Neonates: 100 mg daily", "Infants: 30 mg/kg/day, maximum 300 mg/day", "Children: about 20 mg/kg/day (5 to 30), maximum 500 mg/day"]},
            ]},
            {"for": "Isoniazid poisoning", "routes": [
                {"route": "IV", "lines": ["1 mg per mg of isoniazid; if unknown, 70 mg/kg (maximum 5 g)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed at usual doses. Kidney failure is a risk factor for isoniazid neuropathy.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Usual doses cause no harm. It is recommended with isoniazid in pregnancy.",
            "Do not withhold antidote doses.",
        ],
        "lactation": [
            "It passes into milk, and usual doses are compatible.",
        ],
        "moa": "It is converted to pyridoxal 5-phosphate, a cofactor for glutamic acid decarboxylase and many amino acid enzymes. Isoniazid depletes it, so GABA synthesis falls and seizures follow. Replacing it restores GABA.",
        "adverse": {
            "common": [
                "Nausea may occur.",
                "High doses may cause tingling.",
            ],
            "serious": [
                "Large long-term doses can cause sensory neuropathy and ataxia. The risk rises above 500 mg/day.",
                "In pyridoxine-dependent infants the first IV dose can cause apnoea and low tone.",
            ],
        },
        "interactions": [
            "It reduces the effect of levodopa given without carbidopa or benserazide.",
            "High doses can lower phenytoin and phenobarbital levels.",
            "Isoniazid, cycloserine, penicillamine, hydralazine and oral contraceptives raise the need for pyridoxine.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to pyridoxine.",
        ],
        "cautions": [
            "In long-term use do not exceed the intended dose.",
            "For large IV doses have seizure and airway support ready.",
        ],
        "boxed": [],
        "admin": [
            "As an IV antidote give it with a benzodiazepine. Seizures from isoniazid respond poorly to other antiseizure drugs.",
            "If seizures stop early, give the rest of the antidote dose over 1 to 2 hours.",
            "Where isoniazid overdose is likely, stock enough IV pyridoxine. Tablets crushed and given by nasogastric tube are a fallback (general teaching).",
        ],
        "monitor": [
            "In poisoning follow seizures, conscious level and acid-base status.",
            "On long-term high doses check tendon reflexes and sensation.",
            "During a trial in an infant monitor the EEG and breathing.",
        ],
        "refs": ["d10_qpic_pyridoxine", "d10_coughlin2021", "r3n_pyridoxine", "r3n_isoniazid"],
        "check": ["The 10 to 25 mg prophylactic dose follows common TB programme practice. Confirm the current NTEP India dose", "Interaction with phenytoin and phenobarbital and the crushed-tablet fallback rest on general teaching"],
    },

    "folic-acid": {
        "summary": "Folic acid treats megaloblastic anaemia from folate deficiency, and deficiency caused by antiseizure medicines. Before conception it prevents neural tube defects. Never give it alone for undiagnosed megaloblastic anaemia.",
        "adult": [
            {"for": "Folate-deficient megaloblastic anaemia", "routes": [
                {"route": "Oral", "lines": ["5 mg daily for 4 months", "Up to 15 mg daily in malabsorption", "Exclude or treat B12 deficiency first"]},
            ]},
            {"for": "Folate deficiency from antiseizure medicines", "routes": [
                {"route": "Oral", "lines": ["5 mg daily", "Recheck antiseizure drug levels after starting"]},
            ]},
            {"for": "Neural tube defect prevention", "routes": [
                {"route": "Oral", "lines": ["All women: 400 micrograms daily from before conception to 12 weeks (WHO)", "High risk (previous affected pregnancy, antiseizure medicines, diabetes): 5 mg daily before conception and through the first trimester", "India gives iron with 500 micrograms folic acid in antenatal care"]},
            ]},
            {"for": "Chronic haemolysis or dialysis", "routes": [
                {"route": "Oral", "lines": ["5 mg every 1 to 7 days depending on diet and disease"]},
            ]},
        ],
        "paeds": [
            {"for": "Folate deficiency (UK SmPC)", "routes": [
                {"route": "Oral", "lines": ["Under 1 year: 500 micrograms/kg daily", "Over 1 year: adult doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Haemodialysis removes it, so dialysis patients often need supplements.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It is recommended, because deficiency causes neural tube defects and other complications.",
        ],
        "lactation": [
            "It passes into milk and does not harm infants.",
        ],
        "moa": "It is reduced to tetrahydrofolate, which carries one-carbon units for making purines and thymidine. This supports DNA synthesis in dividing cells, red cell production and closure of the neural tube.",
        "adverse": {
            "common": [
                "Bloating, wind, nausea and poor appetite may occur.",
            ],
            "serious": [
                "It can hide B12 deficiency, so subacute combined degeneration of the cord progresses.",
                "Allergic reactions, including anaphylaxis, are rare.",
            ],
        },
        "interactions": [
            "Phenytoin, phenobarbital and primidone levels may fall, so monitor and adjust them.",
            "Avoid fluorouracil and capecitabine, because it makes them more toxic.",
            "Trimethoprim and co-trimoxazole reduce its effect.",
            "Sulfasalazine, colestyramine and antacids reduce its absorption, so separate the doses.",
            "With low-dose methotrexate it is used to reduce toxicity.",
        ],
        "contra": [
            "Do not give it in malignant disease, unless the anaemia is from folate deficiency.",
            "Do not give it after hypersensitivity to folic acid.",
        ],
        "cautions": [
            "In undiagnosed megaloblastic anaemia or possible B12 deficiency check B12 first.",
            "Take care in folate-dependent tumours.",
            "It is not for routine use in patients with coronary stents.",
        ],
        "boxed": [],
        "admin": [
            "Give it by mouth once daily, with or without food.",
            "Take it 1 hour before or 4 to 6 hours after colestyramine, and 2 hours before antacids.",
        ],
        "monitor": [
            "In anaemia check haemoglobin, MCV and reticulocytes.",
            "Check the B12 level before starting.",
            "When starting or stopping it check antiseizure drug levels.",
        ],
        "refs": ["r3n_folic", "d10_who_anc2016", "r3n_nice_ng217"],
        "check": ["The 5 mg dose for women on antiseizure medicines is common UK practice. NICE NG217 mentions supplementation without stating the dose", "Indian antenatal iron and folic acid content (500 micrograms) follows Anaemia Mukt Bharat. Confirm the current MoHFW schedule"],
    },

    "atropine": {
        "summary": "Atropine is an antimuscarinic. It treats vagal bradycardia during neurosurgery and dries secretions. In large titrated doses it treats organophosphorus and carbamate poisoning, a leading poisoning in India.",
        "adult": [
            {"for": "Organophosphorus or carbamate poisoning", "routes": [
                {"route": "IV bolus, doubling", "lines": ["Start 1 to 2 mg, then double the dose every 5 minutes until atropinised", "Targets: clear chest, heart rate above 80, systolic BP above 80 mmHg, dry axillae, pupils no longer pinpoint", "Then infuse 10 to 20% of the total loading dose per hour and titrate"]},
            ]},
            {"for": "Symptomatic bradycardia", "routes": [
                {"route": "IV", "lines": ["1 mg every 3 to 5 minutes, maximum 3 mg (AHA)", "Coronary disease: limit total to 0.03 to 0.04 mg/kg"]},
            ]},
            {"for": "Vagal bradycardia in surgery, antisialagogue", "routes": [
                {"route": "IV", "lines": ["0.3 to 0.6 mg, repeated as needed; label range 0.5 to 1 mg"]},
                {"route": "IM or SC", "lines": ["0.3 to 0.6 mg, 30 to 60 minutes before anaesthesia"]},
            ]},
        ],
        "paeds": [
            {"for": "Bradycardia or antisialagogue", "routes": [
                {"route": "IV", "lines": ["0.01 to 0.03 mg/kg (label); paediatric dosing is not well studied", "Paediatric overdose of 10 mg or less can be fatal"]},
            ]},
            {"for": "Organophosphorus poisoning", "routes": [
                {"route": "IV", "lines": ["0.02 to 0.05 mg/kg, repeated or doubled every 5 minutes to the same targets"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Up to half is excreted unchanged.",
            "Dialysis does not remove it.",
        ],
        "hepatic": [
            "No dose change is needed, though the liver breaks down most of it.",
        ],
        "pregnancy": [
            "It crosses the placenta. Never withhold it in poisoning or symptomatic bradycardia.",
        ],
        "lactation": [
            "Traces enter milk. The label suggests pumping and discarding milk for 24 hours after a dose, if practical.",
        ],
        "moa": "It competitively blocks acetylcholine at muscarinic receptors in the heart, glands, gut and bronchi. It does not act at the neuromuscular junction, so it does not reverse the weakness of poisoning. It is a tertiary amine, so it enters the brain.",
        "adverse": {
            "common": [
                "Dry mouth, blurred vision, sensitivity to light and flushing are common.",
                "The heart rate rises.",
                "Urinary retention and constipation occur, especially in older people.",
                "Sweating is reduced, so heat is tolerated poorly.",
            ],
            "serious": [
                "Too much atropine in poisoning causes agitated delirium, hyperthermia and ileus. Pause it, and restart at a lower rate.",
                "Myocardial ischaemia can occur in coronary disease.",
                "Acute angle-closure glaucoma can occur.",
            ],
        },
        "interactions": [
            "Other antimuscarinic drugs add to its effects. They include tricyclics, antihistamines, phenothiazines and ipratropium.",
            "With pralidoxime, atropinisation may appear sooner.",
            "It slows the absorption of mexiletine.",
        ],
        "contra": [
            "The label gives no contraindication in life-threatening use.",
        ],
        "cautions": [
            "Take care in angle-closure glaucoma.",
            "Take care in prostatic enlargement or urinary retention.",
            "Take care in pyloric obstruction or ileus.",
            "In chronic lung disease it thickens secretions.",
            "In fever it impairs heat loss.",
        ],
        "boxed": [],
        "admin": [
            "Indian ampoules are usually 0.6 mg/mL, so poisoning needs many ampoules ready.",
            "Give it as a fast IV push. A slow small dose may briefly slow the heart.",
            "Record the time, because dilated pupils confuse the neurological examination and brainstem assessment.",
        ],
        "monitor": [
            "While titrating, check heart rate, BP, chest secretions, pupils, axillary sweat and temperature every 5 to 15 minutes.",
            "Check bowel sounds and the bladder.",
            "Follow the mental state for signs of toxicity.",
            "Test the power of neck flexion for the intermediate syndrome.",
        ],
        "refs": ["r3a_atropine", "p3_eddleston2008", "va_aha_als2025", "r3a_protopam"],
        "check": ["The doubling regimen and its targets are from the Eddleston review, not a label. Confirm the exact starting dose", "Paediatric poisoning dose (0.02 to 0.05 mg/kg) rests on secondary sources", "The 0.3 to 0.6 mg perioperative dose is common practice. The label states 0.5 to 1 mg"],
    },

    "dantrolene": {
        "summary": "Dantrolene stops the release of calcium inside skeletal muscle. It is the only specific treatment for malignant hyperthermia, and it works best when it is given within minutes of the first signs. It is also used in severe neuroleptic malignant syndrome. Mixing the vials is slow, so give two or more people that task alone and start with the first vials that are ready.",
        "adult": [
            {"for": "Malignant hyperthermia crisis", "routes": [
                {"route": "IV bolus, 20 mg vials", "lines": ["2 to 2.5 mg/kg actual body weight as a rapid bolus, maximum 300 mg per dose (European Malignant Hyperthermia Group, 2024)", "Repeat the same dose every 10 minutes until carbon dioxide falls and the temperature is controlled", "If signs persist, reconsider the diagnosis and keep giving it; a total beyond 10 mg/kg has been used", "Older British guidance (Association of Anaesthetists, 2020) repeated 1 mg/kg every 5 minutes"]},
            ]},
            {"for": "After control of the crisis", "routes": [
                {"route": "IV", "lines": ["1 mg/kg as needed for recrudescence; watch for 24 hours or more in critical care"]},
                {"route": "Oral (US label)", "lines": ["4 to 8 mg/kg/day in 4 divided doses for 1 to 3 days"]},
            ]},
            {"for": "Severe neuroleptic malignant syndrome (off-label)", "routes": [
                {"route": "IV", "lines": ["1 to 2.5 mg/kg first dose", "Then 1 mg/kg every 6 hours if fever and rigidity settle quickly; taper or change to oral over the next days", "Useful only with extreme fever, rigidity and hypermetabolism; stopping too early lets symptoms return"]},
            ]},
        ],
        "paeds": [
            {"for": "Malignant hyperthermia crisis", "routes": [
                {"route": "IV", "lines": ["Same mg/kg doses as adults"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed.",
            "Each 20 mg vial contains 3 g of mannitol, which adds to diuresis. Count it if you give mannitol for myoglobinuria.",
        ],
        "hepatic": [
            "No dose change is needed in a crisis.",
            "Liver toxicity depends on dose and duration, so avoid long courses in liver disease.",
        ],
        "pregnancy": [
            "It crosses the placenta, and data are limited.",
            "Do not withhold it in an MH crisis.",
        ],
        "lactation": [
            "It enters milk. The UK label advises stopping breastfeeding and restarting 60 hours after the last dose.",
        ],
        "moa": "It binds the ryanodine receptor (RyR1) in skeletal muscle, so less calcium leaves the sarcoplasmic reticulum. This stops the runaway muscle metabolism, heat and CO2 production of malignant hyperthermia (MH). It has little effect on the heart.",
        "adverse": {
            "common": [
                "Muscle weakness and a weak grip last for a day or two.",
                "Drowsiness and dizziness may occur.",
                "The alkaline solution causes phlebitis.",
            ],
            "serious": [
                "Weak breathing can follow recovery.",
                "Liver injury can occur.",
                "Pulmonary oedema can occur, partly because of the large volume of fluid and mannitol.",
                "Leakage outside the vein causes necrosis, and anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "Verapamil or diltiazem with it can cause hyperkalaemia and cardiovascular collapse. Never combine them in a crisis.",
            "The block from vecuronium and similar relaxants may last longer.",
            "Other sedatives add to the drowsiness.",
        ],
        "contra": [
            "There is no contraindication in a malignant hyperthermia crisis.",
            "The UK label otherwise excludes hypersensitivity to dantrolene or mannitol.",
        ],
        "cautions": [
            "It weakens muscles, so watch the breathing in lung or neuromuscular disease.",
            "Prolonged use can harm the liver.",
        ],
        "boxed": [],
        "admin": [
            "Mix each 20 mg vial with 60 mL of water for injection without preservative, and shake it until it is clear.",
            "Never mix it with saline or glucose 5%.",
            "Give it into a large vein that runs freely. Protect it from light and use it within 6 hours.",
            "The Ryanodex 250 mg vial needs only 5 mL of water.",
        ],
        "monitor": [
            "Follow end-tidal carbon dioxide, minute ventilation, heart rate and core temperature.",
            "Check arterial gases, potassium, creatine kinase, urine myoglobin and clotting. Creatine kinase peaks at 12 to 24 hours.",
            "Keep urine output above 1 mL/kg/hour.",
            "Check liver enzymes after repeated doses.",
        ],
        "refs": ["na_emhg", "p3_strawn2007", "r3a_dantrolene", "d10_dantrium_uk", "d10_aoa_mh2021", "p3_hopkins2021", "r3a_mhaus"],
        "check": ["Availability of dantrolene in Indian hospitals is variable. Each theatre suite should confirm its stock (MH guidelines suggest about 36 vials of 20 mg)"],
    },

    "lipid-emulsion": {
        "summary": "This 20% fat emulsion is the IV antidote for local anaesthetic systemic toxicity (LAST). In neurosurgery that matters for scalp blocks and infiltration of pin sites. It is also a source of energy in parenteral nutrition.",
        "adult": [
            {"for": "Local anaesthetic systemic toxicity with arrest or instability", "routes": [
                {"route": "IV, 20% emulsion", "lines": ["Bolus 1.5 mL/kg over 2 to 3 minutes", "Over 70 kg: about 100 mL bolus, then about 250 mL over 15 to 20 minutes (American Society of Regional Anesthesia 2020)", "Then infuse 15 mL/kg/hour", "Still unstable at 5 minutes: repeat the bolus at 5 and 10 minutes (3 boluses at most) and double the infusion to 30 mL/kg/hour", "Maximum cumulative dose 12 mL/kg"]},
            ]},
            {"for": "Parenteral nutrition", "routes": [
                {"route": "IV infusion", "lines": ["Usually up to 1 g/kg/day of fat, maximum 2.5 g/kg/day", "Infuse slowly at first and watch for reactions"]},
            ]},
        ],
        "paeds": [
            {"for": "Local anaesthetic systemic toxicity", "routes": [
                {"route": "IV, 20% emulsion", "lines": ["Same mL/kg doses as adults: 1.5 mL/kg bolus, then 15 mL/kg/hour, maximum 12 mL/kg"]},
            ]},
        ],
        "paeds_note": "Neonatal and paediatric nutrition dosing is specialist and product specific.",
        "renal": [
            "No dose change is needed for LAST.",
        ],
        "hepatic": [
            "No change is needed for LAST. In nutrition, long courses can add to liver dysfunction.",
        ],
        "pregnancy": [
            "In LAST it is life-saving and should not be withheld.",
        ],
        "lactation": [
            "There is no specific concern after a single antidote course.",
        ],
        "moa": "It creates a pool of lipid in plasma that soaks up fat-soluble local anaesthetic and carries it away from the heart and brain. It may also supply fatty acids to the poisoned myocardium.",
        "adverse": {
            "common": [
                "Triglycerides may rise.",
                "Fat in the sample interferes with blood tests.",
                "Nausea and fever may occur when it is used for nutrition.",
            ],
            "serious": [
                "Pancreatitis can occur.",
                "High doses can cause fat overload syndrome.",
                "Hypersensitivity can occur, including in egg or soy allergy.",
                "Very large doses can cause acute lung injury or fat embolism.",
            ],
        },
        "interactions": [
            "Propofol is not a substitute. It has too little lipid and depresses the circulation too much.",
            "Vitamin K in the soybean oil can lower the INR response to warfarin.",
            "The lipid soaks up other fat-soluble drugs given at the same time, which may reduce their effect.",
        ],
        "contra": [
            "The label excludes egg, soy or peanut protein allergy and severe disorders of fat metabolism. In LAST the benefit usually outweighs these.",
        ],
        "cautions": [
            "Do not exceed 12 mL/kg.",
            "Take care in pancreatitis or severe hypertriglyceridaemia.",
        ],
        "boxed": [],
        "admin": [
            "Stop injecting the local anaesthetic, call for help and give 100% oxygen.",
            "Treat seizures with a small dose of a benzodiazepine.",
            "In cardiac arrest use adrenaline in doses of 1 microgram/kg or less, and avoid vasopressin. CPR may be needed for over an hour.",
            "Keep lipid emulsion wherever scalp blocks or large-volume infiltration are done.",
        ],
        "monitor": [
            "Monitor ECG and blood pressure continuously.",
            "Check amylase or lipase every day for 2 days after LAST.",
            "Check triglycerides when it is used for nutrition.",
        ],
        "refs": ["ga_aoa_last", "ga_asra_last", "r3a_intralipid"],
        "check": ["Paediatric LAST dosing on a mL/kg basis follows the adult guideline arithmetic. Confirm in a paediatric resource", "The point that lipid may bind other lipophilic drugs, and the lung injury or fat embolism risk, rest on general teaching"],
    },

    "pralidoxime": {
        "summary": "Pralidoxime is an oxime that reactivates acetylcholinesterase after organophosphorus poisoning. It is given with atropine for nicotinic weakness. Its benefit in pesticide poisoning is uncertain, but Indian practice often uses it.",
        "adult": [
            {"for": "Organophosphorus poisoning (label)", "routes": [
                {"route": "IV infusion", "lines": ["1 to 2 g in 100 mL saline over 15 to 30 minutes", "Second 1 to 2 g after about 1 hour if weakness persists, then every 10 to 12 hours if needed", "Never faster than 200 mg/minute"]},
                {"route": "IM (field use)", "lines": ["600 mg, repeated at 15-minute intervals to 1.8 g; severe cases 3 doses in quick succession"]},
            ]},
            {"for": "Infusion regimens used in trials", "routes": [
                {"route": "IV", "lines": ["WHO-style: at least 30 mg/kg load, then 8 mg/kg/hour", "Pawar (India): 2 g load, then 1 g/hour for 48 hours, then 1 g every 4 hours until weaned from ventilation"]},
            ]},
        ],
        "paeds": [
            {"for": "Organophosphorus poisoning, age 16 and under (label)", "routes": [
                {"route": "IV", "lines": ["20 to 50 mg/kg (maximum 2 g) over 15 to 30 minutes, then 10 to 20 mg/kg/hour", "Or repeat 20 to 50 mg/kg after 1 hour, then every 10 to 12 hours"]},
                {"route": "IM", "lines": ["Under 40 kg: 15 mg/kg per injection, up to 45 mg/kg per series", "40 kg or more: adult dose"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "It is excreted in urine, so reduce the dose in kidney impairment.",
        ],
        "hepatic": [
            "No dose change is stated.",
        ],
        "pregnancy": [
            "There are no animal or human data. Give it if it is clearly needed, because untreated poisoning is far more dangerous.",
        ],
        "lactation": [
            "It is not known whether it enters milk, so use it with caution.",
        ],
        "moa": "It binds the phosphorylated enzyme and pulls off the organophosphate, which restores acetylcholinesterase before the bond 'ages'. It acts mainly at the neuromuscular junction, so it helps the weakness that atropine cannot.",
        "adverse": {
            "common": [
                "Dizziness, headache, drowsiness, blurred vision and double vision may occur.",
                "Nausea may occur.",
                "An IM injection may hurt.",
                "Liver enzymes and CK may rise for a short time.",
            ],
            "serious": [
                "A rapid injection can cause laryngospasm, muscle rigidity, tachycardia and cardiac arrest.",
                "Blood pressure can rise.",
                "Some trials in Sri Lanka suggested possible harm.",
            ],
        },
        "interactions": [
            "With atropine, atropinisation appears sooner, so titrate atropine carefully.",
            "Succinylcholine causes prolonged paralysis after organophosphate exposure.",
            "Avoid morphine, theophylline, aminophylline, reserpine and phenothiazines in organophosphate poisoning.",
            "Barbiturates act more strongly, so use them with care for seizures.",
        ],
        "contra": [
            "The label gives no absolute contraindication.",
        ],
        "cautions": [
            "It may trigger a crisis in myasthenia gravis.",
            "It is not indicated in carbamate poisoning, especially with carbaryl.",
            "It does not work for inorganic phosphorus, or for organophosphates without anticholinesterase activity.",
        ],
        "boxed": [],
        "admin": [
            "Start it early, ideally before ageing occurs, after atropine and care of the airway.",
            "Dilute it in saline and infuse it. Give a slow 5-minute injection of 50 mg/mL only if an infusion is not possible.",
            "Continue to support ventilation, because the oxime does not replace it.",
        ],
        "monitor": [
            "Test neck flexion, breathing and the need for ventilation.",
            "Check heart rate and blood pressure during the infusion.",
            "Check red cell cholinesterase where available.",
            "Watch for the intermediate syndrome 1 to 4 days after exposure.",
        ],
        "refs": ["r3a_protopam", "r3a_eddleston2009", "d10_pawar2006", "r3a_eyer2006", "p3_eddleston2008"],
        "check": ["Trials disagree on benefit. Follow local poison centre advice"],
    },

    "anti-snake-venom": {
        "summary": "This is the Indian polyvalent horse antivenom against the big four snakes: cobra, common krait, Russell's viper and saw-scaled viper. Give it only IV, and only when there are signs of systemic envenoming. This page follows the Ministry of Health Standard Treatment Guidelines of 2017.",
        "adult": [
            {"for": "When to give (STG)", "routes": [
                {"route": "Indications", "lines": ["Give only for systemic envenoming: non-clotting 20WBCT, bleeding, neuroparalysis, shock, AKI or rapidly spreading swelling", "Do not give for a bite with no signs; observe for 24 hours"]},
            ]},
            {"for": "Neurotoxic envenoming (cobra, krait)", "routes": [
                {"route": "IV infusion", "lines": ["10 vials over 30 to 60 minutes", "If no improvement after 1 hour, a further 10 vials", "Maximum 20 vials; may repeat after 2 to 3 hours if signs relapse"]},
            ]},
            {"for": "Haemotoxic envenoming (vipers), low-dose regimen", "routes": [
                {"route": "IV infusion", "lines": ["10 vials (Russell's viper) or 6 vials (saw-scaled viper) over 30 minutes", "Then 2 vials in 100 mL saline every 6 hours until clotting returns or for 3 days"]},
            ]},
            {"for": "Haemotoxic envenoming, high-dose regimen", "routes": [
                {"route": "IV infusion", "lines": ["10 vials over 30 minutes, then 6 vials every 6 hours until clotting returns and swelling settles", "Repeat within 1 to 2 hours if bleeding is brisk", "Reconsider after 30 vials if there is no proven systemic bleeding; give FFP or cryoprecipitate for persistent coagulopathy"]},
            ]},
        ],
        "paeds": [
            {"for": "Any systemic envenoming", "routes": [
                {"route": "IV infusion", "lines": ["Same number of vials as adults; the venom dose is the same", "Dilute in 5 to 10 mL/kg saline, no more than 200 mL in the bag"]},
            ]},
        ],
        "paeds_note": "",
        "renal": [
            "No dose change is needed. Russell's viper bites often cause kidney injury that needs dialysis.",
            "In oliguria restrict fluid, and give the full dose by pump over 30 minutes.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Give the same dose as in other patients. Ask obstetrics to assess the fetus.",
        ],
        "lactation": [
            "Breastfeeding is not a reason to withhold antivenom.",
        ],
        "moa": "It contains purified fragments of horse antibodies that bind circulating venom and neutralise it. It cannot reverse damage already done, so early treatment matters. Each vial neutralises about 6 mg of Russell's viper venom.",
        "adverse": {
            "common": [
                "Early reactions come within hours, with urticaria, itching, nausea, fever and rigors.",
                "Blood pressure may fall slightly during the infusion.",
            ],
            "serious": [
                "Anaphylaxis can cause bronchospasm, angioedema and shock.",
                "Serum sickness can follow 5 to 24 days later, with fever, joint pain, rash and swollen lymph nodes.",
            ],
        },
        "interactions": [
            "Avoid heparin and antifibrinolytics in viper coagulopathy.",
            "Avoid aspirin and NSAIDs.",
            "Sedatives, opioids and neuromuscular blockers mask neuroparalysis. Avoid them unless the patient is ventilated.",
        ],
        "contra": [
            "There is no absolute contraindication when systemic envenoming is present.",
            "After a previous reaction to horse serum, or in atopy, give it with premedication and with anaphylaxis treatment ready.",
        ],
        "cautions": [
            "It does not work for sea snakes or the hump-nosed pit viper.",
            "Never give it IM or into the bite.",
            "Do not give a test dose. Skin and eye tests do not predict reactions.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute each vial in 10 mL of water or saline. Swirl it and do not shake it.",
            "Draw up adrenaline in two syringes before starting. A doctor stays at the bedside for the first part.",
            "For premedication give adrenaline 0.25 mg (0.1%) SC, or 0.005 mg/kg in children. Omit it in hypertension or heart disease.",
            "If a reaction occurs, stop the antivenom. Give adrenaline 0.5 mg IM (children 0.01 mg/kg), chlorpheniramine 10 mg IV (children 0.2 mg/kg) and fluids. Restart slowly once the patient has settled.",
            "In a neurotoxic bite try atropine 0.6 mg and then neostigmine 1.5 mg IV. If ptosis improves by half, continue 0.5 mg every 30 minutes for 5 doses. Do not use this for a krait bite.",
            "Give tetanus toxoid after clotting is corrected.",
        ],
        "monitor": [
            "Do the 20-minute whole blood clotting test (20WBCT) every hour for 3 hours, then every 6 hours for 24 hours.",
            "Examine ptosis, eye movements, neck flexion, swallowing and the single breath count.",
            "Check urine output, creatinine and potassium.",
            "Check vital signs and skin every 15 minutes during the infusion.",
        ],
        "refs": ["r3a_stg_snake"],
        "check": ["The STG gives both 30 minutes and 1 hour for the initial infusion. Follow local protocol", "The STG high-risk premedication dose of chlorpheniramine appears misprinted. Confirm before use", "Timing of serum sickness (5 to 24 days) and the single breath count rest on general teaching, not the STG"],
    },

    "flumazenil": {
        "summary": "Flumazenil is a benzodiazepine antagonist that reverses sedation after procedures. It can trigger seizures. Avoid it in a patient who takes a benzodiazepine for seizures or raised ICP, and in a mixed overdose.",
        "adult": [
            {"for": "Reversal of procedural or anaesthetic sedation", "routes": [
                {"route": "IV", "lines": ["0.2 mg over 15 seconds", "After 45 seconds, 0.2 mg every 60 seconds as needed", "Maximum 1 mg total (usual 0.6 to 1 mg)"]},
            ]},
            {"for": "Known pure benzodiazepine overdose (selected cases only)", "routes": [
                {"route": "IV", "lines": ["0.2 mg over 30 seconds, then 0.3 mg, then 0.5 mg every minute", "Maximum 3 mg (rarely 5 mg); no response by 5 mg suggests another cause"]},
            ]},
            {"for": "Resedation", "routes": [
                {"route": "IV", "lines": ["Repeat at 20-minute intervals, no more than 1 mg at once and no more than 3 mg per hour"]},
            ]},
        ],
        "paeds": [
            {"for": "Reversal of procedural sedation, age 1 to 17", "routes": [
                {"route": "IV", "lines": ["0.01 mg/kg (maximum 0.2 mg) over 15 seconds", "Repeat every 60 seconds up to 4 more times", "Total maximum 0.05 mg/kg or 1 mg, whichever is lower"]},
            ]},
        ],
        "paeds_note": "It is not established under 1 year, for overdose or for neonatal resuscitation.",
        "renal": [
            "No dose change is needed. Its kinetics are unaffected even on haemodialysis.",
        ],
        "hepatic": [
            "Give the usual first dose.",
            "Make repeat doses smaller or less frequent, because clearance falls to a quarter in severe disease.",
        ],
        "pregnancy": [
            "Human data are lacking, so use it only if the benefit justifies the risk.",
            "It is not recommended during labour and delivery.",
        ],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "It competes with benzodiazepines at their site on the GABA-A receptor and reverses sedation and amnesia. Its half-life is short (about 1 hour), so sedation can return with a long-acting benzodiazepine. It does not reliably reverse respiratory depression.",
        "adverse": {
            "common": [
                "Nausea and vomiting are common.",
                "Dizziness, agitation, anxiety and headache may occur.",
                "Sweating, flushing and pain at the injection site may occur.",
            ],
            "serious": [
                "Seizures can occur, especially with long-term benzodiazepine use, epilepsy or a mixed overdose.",
                "It can bring on acute benzodiazepine withdrawal.",
                "Arrhythmias can occur in tricyclic overdose.",
                "Sedation and poor breathing can return after it wears off.",
            ],
        },
        "interactions": [
            "In a mixed overdose with tricyclics or other drugs that promote seizures, it can cause seizures and arrhythmias.",
            "It also reverses non-benzodiazepine hypnotics such as zolpidem and zopiclone.",
            "It does not reverse opioids, alcohol, barbiturates or general anaesthetics.",
        ],
        "contra": [
            "Do not give it when a benzodiazepine was given for a life-threatening condition, such as status epilepticus or raised ICP.",
            "Do not give it when there are signs of a serious tricyclic antidepressant overdose.",
            "Do not give it after hypersensitivity to flumazenil or a benzodiazepine.",
        ],
        "cautions": [
            "In head injury it may provoke seizures or alter cerebral blood flow.",
            "Take care in long-term benzodiazepine use, epilepsy and panic disorder.",
            "Support the airway and breathing before you rely on reversal.",
        ],
        "boxed": ["Seizures have been reported, most often in long-term benzodiazepine users and in overdoses with tricyclics. Be ready to manage seizures and titrate to the lowest effective dose."],
        "admin": [
            "Give it through a free-running IV line into a large vein to reduce pain.",
            "Give small repeated doses, not a single bolus.",
            "It is compatible with saline, glucose 5% and Hartmann's. Discard it after 24 hours.",
        ],
        "monitor": [
            "Watch conscious level, breathing and oxygen saturation for at least 2 hours.",
            "Watch for seizures.",
            "Monitor the ECG in overdose.",
        ],
        "refs": ["r3a_flumazenil", "ncs_se"],
        "check": ["Advice against routine use in undifferentiated overdose comes from toxicology teaching rather than the label"],
    },
}
