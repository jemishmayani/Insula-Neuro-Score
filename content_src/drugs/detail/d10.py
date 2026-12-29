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
        "summary": "High-intensity statin used for secondary prevention after ischaemic stroke or TIA and for cardiovascular prevention and hyperlipidaemia. Taken once daily at any time.",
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
        "renal": ["No dose change; levels are not affected by kidney function", "Haemodialysis does not remove it", "Watch for myopathy, which is commoner in kidney impairment"],
        "hepatic": ["Contraindicated in acute liver failure and decompensated cirrhosis", "Exposure rises sharply in chronic alcoholic liver disease; use with care", "Stop if serious liver injury develops"],
        "pregnancy": ["Stop once pregnancy is recognised, unless the patient's cardiovascular risk clearly needs continued treatment", "Cohort data have not shown a clear rise in malformations, but data are limited"],
        "lactation": ["Breastfeeding is not recommended during treatment (label)"],
        "moa": "Blocks HMG-CoA reductase, the rate-limiting step in liver cholesterol synthesis. Liver cells respond by making more LDL receptors, so more LDL is cleared from blood. Plaque stabilising effects add to the benefit after stroke.",
        "adverse": {
            "common": ["Musculoskeletal: myalgia, arthralgia, pain in the limbs", "Gastrointestinal: diarrhoea, dyspepsia", "Infection: nasopharyngitis and urinary infection reported more than placebo", "Metabolic: small rise in HbA1c and fasting glucose"],
            "serious": ["Myopathy and rhabdomyolysis, more likely over 65, with hypothyroidism, kidney impairment or interacting drugs", "Immune-mediated necrotising myopathy, which persists after stopping", "Hepatic failure (rare)", "More haemorrhagic strokes with 80 mg in SPARCL, especially after a previous haemorrhage"],
        },
        "interactions": ["Strong CYP3A4 inhibitors (clarithromycin, itraconazole, ritonavir): higher levels and myopathy; cap the dose", "Ciclosporin and gemfibrozil: avoid", "Fusidic acid (systemic): rhabdomyolysis reported; pause the statin", "Colchicine and fibrates: added myopathy risk", "Rifampicin: give at the same time as atorvastatin, because a delayed dose loses effect", "Large amounts of grapefruit juice: higher levels"],
        "contra": ["Acute liver failure or decompensated cirrhosis", "Hypersensitivity to atorvastatin"],
        "cautions": ["Previous haemorrhagic stroke or lacunar infarct: weigh the 80 mg dose", "Untreated hypothyroidism, heavy alcohol use, older age", "Aneurysmal SAH: do not start a statin just to prevent vasospasm (American Heart Association 2023); continue one already prescribed"],
        "boxed": [],
        "admin": ["Once daily at any time, with or without food", "Missed dose: skip it and take the next at the usual time", "NICE advises continuing an existing statin in acute stroke and starting a new one after about 48 hours"],
        "monitor": ["Lipid profile 4 to 12 weeks after starting, then yearly", "Liver enzymes at baseline and when clinically indicated", "CK only if muscle symptoms appear", "HbA1c in people at risk of diabetes"],
        "refs": ["opd_lipitor", "opd_sparcl", "opd_aha_sp2021", "aha_sah", "opd_nice_stroke"],
        "check": ["The 48-hour timing for starting a statin after acute stroke comes from older NICE wording carried into NG128; confirm against the current guideline", "Fusidic acid and rifampicin timing points rest on general teaching and the UK SmPC rather than the cited US label"],
    },

    "lactulose": {
        "summary": "Non-absorbed sugar that acts as an osmotic laxative and lowers blood ammonia. Used for constipation in immobile and ICU patients and for treating and preventing hepatic encephalopathy.",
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
        "renal": ["No dose change; almost none is absorbed"],
        "hepatic": ["No dose change; this is a main indication"],
        "pregnancy": ["Can be used; systemic exposure is negligible"],
        "lactation": ["Can be used; no effect on the breastfed infant is expected"],
        "moa": "Passes to the colon unchanged, where bacteria ferment it to short-chain acids. These draw water into the bowel and soften stool. The acid environment traps ammonia as ammonium and favours non-urease bacteria, so less ammonia is absorbed.",
        "adverse": {
            "common": ["Gastrointestinal: flatulence and bloating in the first days, abdominal cramps", "Nausea, especially with the sweet taste", "Diarrhoea with high doses"],
            "serious": ["Dehydration, hypernatraemia and hypokalaemia from profuse diarrhoea at hepatic encephalopathy doses", "Hydrogen build-up with risk of explosion during electrocautery in the bowel"],
        },
        "interactions": ["Antacids and oral antibiotics may blunt colonic acidification", "Other laxatives: loose stools may hide an inadequate lactulose response in encephalopathy", "Diuretics and steroids: add to potassium loss with high doses"],
        "contra": ["Galactosaemia", "Bowel obstruction, perforation or risk of perforation", "Hypersensitivity to lactulose"],
        "cautions": ["Lactose intolerance and rare sugar malabsorption disorders (product contains some lactose, galactose and fructose)", "Diabetes at hepatic encephalopathy doses", "Unexplained abdominal pain: exclude obstruction first", "Neurocritical care: watch sodium, as diarrhoea-related hypernatraemia confuses osmotherapy targets"],
        "boxed": [],
        "admin": ["Can be diluted in water or juice to mask the taste", "Give through a nasogastric tube when needed", "For bowel procedures with electrocautery, prepare the bowel with a non-fermentable solution"],
        "monitor": ["Stool frequency and consistency", "Sodium, potassium and fluid balance at high doses", "Mental state and ammonia trend in hepatic encephalopathy"],
        "refs": ["icu_duphalac", "icu_lactulose_us"],
        "check": ["Paediatric hepatic encephalopathy doses and the hourly loading approach are from the US lactulose label; confirm against the product used locally"],
    },

    "droperidol": {
        "summary": "Butyrophenone dopamine antagonist used in low doses to prevent and treat postoperative nausea and vomiting. A boxed warning on QT prolongation limits its use; not widely marketed in India.",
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
        "renal": ["No set dose change; use with caution as clearance partly depends on the kidney"],
        "hepatic": ["No set dose change; use with caution as it is cleared by the liver"],
        "pregnancy": ["Human data are inadequate; use only if clearly needed", "Not recommended during labour and delivery"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Blocks dopamine D2 receptors in the chemoreceptor trigger zone. Low doses are antiemetic; higher doses sedate and tranquillise. It also blocks cardiac potassium channels, which prolongs the QT interval.",
        "adverse": {
            "common": ["Cardiovascular: mild hypotension and tachycardia", "CNS: drowsiness, restlessness, anxiety, dysphoria", "Extrapyramidal: akathisia and dystonia"],
            "serious": ["QT prolongation, torsades de pointes and cardiac arrest, including at standard doses", "Neuroleptic malignant syndrome", "Laryngospasm, bronchospasm, anaphylaxis (rare)"],
        },
        "interactions": ["Other QT-prolonging drugs (ondansetron, haloperidol, amiodarone, macrolides, quinolones): avoid", "Drugs causing low potassium or magnesium: correct electrolytes first", "Opioids, anaesthetics and benzodiazepines: additive sedation; reduce both", "Levodopa and dopamine agonists: mutual antagonism; avoid in Parkinson disease", "MAOIs: use with extreme caution"],
        "contra": ["Known or suspected QT prolongation (QTc above 440 ms in men, above 450 ms in women), including congenital long QT", "Hypersensitivity to droperidol"],
        "cautions": ["Risk factors for QT prolongation: heart failure, bradycardia, hypokalaemia, hypomagnesaemia, age over 65, alcohol misuse", "Phaeochromocytoma: severe hypertension reported", "Parkinson disease and other movement disorders", "Sedation and extrapyramidal signs can cloud neurological assessment after craniotomy"],
        "boxed": ["QT prolongation and torsades de pointes, some fatal. ECG before every dose; avoid with prolonged QTc; monitor ECG for 2 to 3 hours after. Reserve for patients who fail other treatments."],
        "admin": ["Give slowly IV or deep IM", "Have fluids and other measures ready for hypotension; avoid adrenaline, which may lower pressure further"],
        "monitor": ["12-lead ECG before, and continuous ECG for 2 to 3 hours after", "Potassium and magnesium", "Blood pressure and level of sedation", "Extrapyramidal signs and temperature"],
        "refs": ["r3a_droperidol", "p3_gan2026"],
        "check": ["Availability in India is limited; confirm a local source before relying on it"],
    },

    "granisetron": {
        "summary": "Long-acting 5-HT3 antagonist antiemetic used to prevent and treat postoperative nausea and vomiting, including after craniotomy, and chemotherapy-induced nausea. Available in India as injection and tablets.",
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
        "paeds_note": "Not recommended for postoperative nausea in children: efficacy was not shown and QT prolongation was seen in a paediatric trial.",
        "renal": ["No dose change; clearance unchanged in severe kidney failure"],
        "hepatic": ["No dose change advised, although clearance is roughly halved"],
        "pregnancy": ["Animal studies showed no harm; human data limited; use only if clearly needed"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Blocks serotonin 5-HT3 receptors on vagal afferents in the gut and in the chemoreceptor trigger zone. It has a longer half-life than ondansetron and does not speed gut transit.",
        "adverse": {
            "common": ["CNS: headache", "Gastrointestinal: constipation, abdominal pain", "General: fever and asthenia; raised liver enzymes after surgery"],
            "serious": ["QT prolongation", "Serotonin syndrome with other serotonergic drugs, some cases fatal", "Hypersensitivity, including in people allergic to other 5-HT3 antagonists"],
        },
        "interactions": ["Serotonergic drugs (SSRIs, SNRIs, MAOIs, fentanyl, tramadol, lithium, methylene blue): serotonin syndrome", "Other QT-prolonging drugs: additive effect", "Enzyme inducers such as phenobarbital: clearance rises by about a quarter"],
        "contra": ["Hypersensitivity to granisetron or any component"],
        "cautions": ["Arrhythmia, conduction disease, electrolyte imbalance or other QT drugs", "Abdominal or spinal surgery: can mask ileus or gastric distension; not a substitute for nasogastric suction"],
        "boxed": [],
        "admin": ["Give undiluted over 30 seconds for PONV", "For chemotherapy, may dilute in 20 to 50 mL saline or glucose 5% and infuse over 5 minutes", "Multi-dose vials contain parabens"],
        "monitor": ["ECG when QT risk factors are present", "Signs of serotonin syndrome with other serotonergic drugs", "Bowel sounds and distension after abdominal surgery"],
        "refs": ["r3a_granisetron", "p3_gan2026"],
        "check": ["The oral chemotherapy dose is from general teaching rather than the cited injection label"],
    },

    "ticagrelor": {
        "summary": "Reversible oral P2Y12 antagonist that does not need liver activation. Used with aspirin for a short course after minor stroke or high-risk TIA, and for acute coronary syndrome.",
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
        "paeds_note": "Not established in children; a trial in sickle cell disease did not show benefit.",
        "renal": ["No dose change is needed", "Not studied in dialysis; exposure is higher on haemodialysis and it is not dialysable"],
        "hepatic": ["Avoid it in severe impairment", "Moderate impairment: limited data, higher exposure; weigh risk and benefit", "Mild: no change"],
        "pregnancy": ["Human data limited to case reports; animal studies showed harm at high doses", "Use only if the benefit is clear"],
        "lactation": ["Breastfeeding is not recommended (label)"],
        "moa": "Binds the platelet P2Y12 ADP receptor reversibly and blocks ADP-driven activation. It acts directly and also through an active metabolite. Platelet function returns as the drug clears, over 3 to 5 days.",
        "adverse": {
            "common": ["Respiratory: dyspnoea in about 14 to 21%, usually mild and self-limiting", "Haematological: bruising, epistaxis, minor bleeding", "CNS: dizziness; gastrointestinal: nausea, diarrhoea", "Raised uric acid and creatinine"],
            "serious": ["Major and fatal bleeding, including intracranial haemorrhage", "Ventricular pauses, bradyarrhythmia and AV block", "Central sleep apnoea and Cheyne-Stokes breathing"],
        },
        "interactions": ["Strong CYP3A inhibitors (clarithromycin, ketoconazole, ritonavir): avoid", "Strong CYP3A inducers (rifampicin, phenytoin, carbamazepine, phenobarbital): avoid; effect becomes unreliable", "Aspirin above 100 mg daily: reduces benefit", "Simvastatin or lovastatin above 40 mg daily: avoid; rosuvastatin levels rise", "Digoxin: monitor levels", "Morphine and other opioids: slower, weaker absorption", "Anticoagulants, other antiplatelets, NSAIDs: more bleeding"],
        "contra": ["History of intracranial haemorrhage", "Active pathological bleeding", "Hypersensitivity to ticagrelor"],
        "cautions": ["Sick sinus syndrome or high-grade AV block without a pacemaker", "Asthma or COPD (dyspnoea)", "Can give falsely negative functional tests for heparin-induced thrombocytopenia"],
        "boxed": ["Significant, sometimes fatal, bleeding. Do not use with active bleeding or prior intracranial haemorrhage. Do not start before urgent CABG.", "Aspirin doses above 100 mg daily reduce its effectiveness."],
        "admin": ["With or without food", "Tablets can be crushed in water and swallowed or given through a nasogastric tube", "Missed dose: take the next one at the usual time", "Stop 5 days before surgery with major bleeding risk where possible; restart once haemostasis is secure"],
        "monitor": ["Signs of bleeding; haemoglobin if suspected", "Heart rate and rhythm in those at risk of bradycardia", "Breathlessness"],
        "refs": ["r3a_brilinta", "d10_chance2", "frontera2016"],
        "check": ["No approved reversal agent; Neurocritical Care Society 2016 suggests platelet transfusion only for antiplatelet-associated ICH needing surgery; confirm current guidance"],
    },

    "prasugrel": {
        "summary": "Potent irreversible P2Y12 antagonist used with aspirin in acute coronary syndrome treated with PCI. Contraindicated after stroke or TIA, which matters when neurology reviews cardiac patients.",
        "adult": [
            {"for": "Acute coronary syndrome managed with PCI", "routes": [
                {"route": "Oral", "lines": ["60 mg loading dose, then 10 mg once daily", "With aspirin 75 to 325 mg daily", "Weight under 60 kg: consider 5 mg daily (not prospectively studied)"]},
            ]},
            {"for": "Patient with a new stroke or TIA while on prasugrel", "routes": [
                {"route": "Oral", "lines": ["Stop prasugrel and switch to another antiplatelet in discussion with cardiology"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not established in children; a trial in sickle cell disease did not meet its goal.",
        "renal": ["No dose change is needed", "Limited experience in end-stage kidney disease, where bleeding risk is higher"],
        "hepatic": ["No dose change is needed in mild or moderate impairment", "Severe impairment not studied; bleeding risk is higher"],
        "pregnancy": ["No human data; animal studies showed no malformations", "Weigh benefit against possible risk"],
        "lactation": ["No human data; metabolites found in rat milk; weigh infant risk against maternal need"],
        "moa": "A prodrug converted in the gut and liver to an active metabolite that binds the P2Y12 receptor permanently. Platelets stay inhibited for their lifespan, so recovery takes 5 to 9 days.",
        "adverse": {
            "common": ["Haematological: epistaxis, bruising, gastrointestinal bleeding", "Cardiovascular: hypertension, hypotension", "Headache, back pain, nausea, dyspnoea"],
            "serious": ["Major and fatal bleeding, higher than with clopidogrel", "Intracranial haemorrhage, more frequent in patients with prior stroke", "Thrombotic thrombocytopenic purpura, even within 2 weeks", "Angioedema and other hypersensitivity, including in people allergic to clopidogrel"],
        },
        "interactions": ["Warfarin and other anticoagulants: more bleeding", "Long-term NSAIDs: more bleeding", "Morphine and other opioids: slower, lower active metabolite levels", "Fibrinolytics and other antiplatelets: additive bleeding"],
        "contra": ["Prior TIA or stroke", "Active pathological bleeding", "Hypersensitivity to prasugrel"],
        "cautions": ["Age 75 or over: generally not recommended unless diabetes or prior MI", "Weight under 60 kg", "Surgery: stop at least 7 days before where possible"],
        "boxed": ["Significant, sometimes fatal, bleeding. Contraindicated after TIA or stroke. Generally not recommended at 75 or over. Do not start before urgent CABG; stop at least 7 days before surgery where possible."],
        "admin": ["Once daily with or without food", "Do not stop early without cardiology advice: stent thrombosis risk rises"],
        "monitor": ["Signs of bleeding", "Platelet count and blood film if TTP is suspected"],
        "refs": ["r3a_effient", "frontera2016"],
        "check": ["Reversal in prasugrel-associated ICH (platelet transfusion if surgery is needed) is summarised from Neurocritical Care Society 2016; confirm current guidance"],
    },

    "cilostazol": {
        "summary": "Phosphodiesterase III inhibitor with reversible antiplatelet and vasodilator effects. Licensed for intermittent claudication; used in East Asia for secondary stroke prevention with lower bleeding risk than aspirin.",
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
        "renal": ["No change if creatinine clearance is above 25 mL/min", "Contraindicated at 25 mL/min or below (UK)"],
        "hepatic": ["No change in mild impairment", "Contraindicated in moderate or severe impairment (UK)"],
        "pregnancy": ["Contraindicated (UK); animal studies showed reproductive toxicity"],
        "lactation": ["It is not recommended"],
        "moa": "Inhibits phosphodiesterase III, raising cyclic AMP in platelets and vascular smooth muscle. This gives reversible platelet inhibition and arterial vasodilatation. Platelet function recovers within about 4 days of stopping.",
        "adverse": {
            "common": ["CNS: headache (very common), dizziness", "Gastrointestinal: diarrhoea and abnormal stools (very common), nausea, dyspepsia", "Cardiovascular: palpitations, tachycardia, oedema", "Bruising and rash"],
            "serious": ["Angina, arrhythmia and ventricular ectopy", "Worsening heart failure", "Bleeding, including retinal haemorrhage", "Thrombocytopenia, agranulocytosis and aplastic anaemia (rare)"],
        },
        "interactions": ["CYP3A4 inhibitors (erythromycin, clarithromycin, ketoconazole) and CYP2C19 inhibitors (omeprazole): halve the dose", "Aspirin, clopidogrel, anticoagulants: more bleeding; avoid with two or more other antithrombotic drugs", "Statins metabolised by CYP3A4: levels rise", "Antihypertensives: added hypotension and reflex tachycardia", "Smoking lowers its levels"],
        "contra": ["Heart failure of any severity", "Creatinine clearance 25 mL/min or less; moderate or severe liver impairment", "Pregnancy", "Bleeding tendency, including haemorrhagic stroke within 6 months, active peptic ulcer or proliferative diabetic retinopathy", "Ventricular tachycardia, fibrillation, QTc prolongation or severe tachyarrhythmia", "Unstable angina, MI or coronary intervention within 6 months", "Two or more additional antiplatelet or anticoagulant drugs"],
        "cautions": ["Atrial fibrillation or flutter and ectopy", "Stable coronary disease: monitor closely", "Dizziness may affect driving"],
        "boxed": ["Contraindicated in heart failure of any severity, because related PDE III inhibitors reduced survival in advanced heart failure."],
        "admin": ["Take on an empty stomach; food raises levels and side effects", "Stop 5 days before elective surgery when antiplatelet cover is not needed (UK)"],
        "monitor": ["Blood count, especially in the first months", "Heart rate, rhythm, angina and signs of heart failure", "Bleeding"],
        "refs": ["d10_cilostazol_uk", "r3a_pletal", "d10_csps2", "d10_cspscom"],
        "check": ["Stroke prevention doses come from Japanese trials; no Western licence or guideline endorses it as first line"],
    },

    "famotidine": {
        "summary": "Histamine H2 antagonist given IV or orally to reduce gastric acid. Used for stress ulcer prophylaxis in ICU and for peptic ulcer and reflux when a PPI is unsuitable.",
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
        "paeds_note": "Not established under 1 year. Multi-dose vials contain benzyl alcohol, which is dangerous in neonates.",
        "renal": ["Creatinine clearance 30 to 60 mL/min: 20 mg once daily", "Below 30 mL/min: 10 mg once daily", "Avoid in hypersecretory states with clearance below 60 mL/min"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Decades of H2 antagonist use show no rise in birth defects or miscarriage"],
        "lactation": ["Passes into milk in small amounts with no effect seen on infants; acceptable"],
        "moa": "Competitively blocks histamine H2 receptors on parietal cells, reducing basal, nocturnal and stimulated acid secretion. Unlike cimetidine it does not inhibit liver CYP enzymes.",
        "adverse": {
            "common": ["CNS: headache, dizziness", "Gastrointestinal: constipation, diarrhoea", "Local irritation at the injection site"],
            "serious": ["Confusion, delirium, hallucinations and seizures, mainly in older people and kidney impairment", "QT prolongation and arrhythmia in kidney impairment", "Cytopenias, hepatitis, Stevens-Johnson syndrome and anaphylaxis (rare)"],
        },
        "interactions": ["Tizanidine: famotidine raises its levels; hypotension, bradycardia and sedation; avoid", "Drugs that need acid for absorption (itraconazole, ketoconazole, atazanavir, dasatinib, some iron salts): absorption falls", "Probenecid: raises famotidine levels"],
        "contra": ["Serious hypersensitivity to famotidine or another H2 antagonist"],
        "cautions": ["Kidney impairment: reduce the dose", "Older patients: watch for delirium, which can mimic neurological deterioration", "Symptom relief does not exclude gastric cancer"],
        "boxed": [],
        "admin": ["IV push: give over at least 2 minutes", "Infusion: dilute in 100 mL saline, glucose or Hartmann's and give over 15 to 30 minutes", "Diluted solution keeps 48 hours in a fridge"],
        "monitor": ["Kidney function", "Mental state in older or kidney-impaired patients", "Daily review of the need for prophylaxis"],
        "refs": ["d10_famotidine_inj", "r3a_famotidine", "opd_revise"],
        "check": ["Stress ulcer prophylaxis dosing is off-label and rests on general ICU practice; REVISE tested pantoprazole, not famotidine", "Oral 20 mg twice daily for prophylaxis is general teaching, not in the injection label"],
    },

    "thiamine": {
        "summary": "Vitamin B1, given urgently and in high doses for suspected Wernicke encephalopathy and before glucose in at-risk patients. Also used for refeeding risk, beriberi and malnutrition.",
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
        "renal": ["No dose change; excess is excreted in urine", "Haemodialysis removes thiamine: Pabrinex gives 1 pair every 2 weeks after dialysis"],
        "hepatic": ["No dose change; patients with alcohol-related liver disease are a key at-risk group"],
        "pregnancy": ["No harm reported at treatment doses; do not withhold in hyperemesis gravidarum, a known cause of Wernicke encephalopathy"],
        "lactation": ["Passes into breast milk; treatment doses are considered compatible"],
        "moa": "Converted to thiamine diphosphate, a coenzyme for pyruvate dehydrogenase, alpha-ketoglutarate dehydrogenase and transketolase. Without it neurons cannot use glucose, and the thalami, mamillary bodies and periaqueductal grey are damaged first.",
        "adverse": {
            "common": ["Local: pain or swelling at the injection site", "Paraesthesia during infusion"],
            "serious": ["Anaphylaxis with IV preparations (rare; less with slow infusion)", "Hypotension"],
        },
        "interactions": ["Fluorouracil: inhibits thiamine activation", "Loop diuretics with long-term use: increase urinary thiamine loss", "Combined B vitamin injections contain pyridoxine, which can blunt plain levodopa"],
        "contra": ["Hypersensitivity to thiamine or any component"],
        "cautions": ["Have resuscitation equipment ready when giving IV", "Never delay glucose in hypoglycaemia while waiting for thiamine; give both"],
        "boxed": [],
        "admin": ["Dilute IV doses in 50 to 100 mL saline or glucose 5% and infuse over 30 minutes", "Pabrinex is IV only and must not be given by any other route", "Oral absorption is limited at high doses, so use IV in suspected Wernicke encephalopathy", "Treat on suspicion: the classic triad is present in only a minority"],
        "monitor": ["Confusion, eye movements, nystagmus and gait daily", "Signs of anaphylaxis during and after infusion", "Magnesium, as low magnesium blunts the response to thiamine"],
        "refs": ["r3n_efns_wernicke", "p3_thomson2002", "r3n_pabrinex", "r3n_thiamine_tab", "el_nice_refeed"],
        "check": ["The 500 mg three times daily regimen is the Royal College of Physicians 2002 Pabrinex regimen expressed as thiamine; trial evidence for the ideal dose is lacking", "The magnesium point and loop diuretic interaction rest on general teaching"],
    },

    "pyridoxine": {
        "summary": "Vitamin B6, used to prevent and treat isoniazid neuropathy, as the antidote for isoniazid-induced seizures, and lifelong in pyridoxine-dependent epilepsy. Large long-term doses cause a sensory neuropathy.",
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
        "renal": ["No dose change for usual doses; kidney failure is a risk factor for isoniazid neuropathy"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No harm at usual doses; recommended with isoniazid in pregnancy", "Antidote doses should not be withheld"],
        "lactation": ["Passes into milk; usual doses are compatible"],
        "moa": "Converted to pyridoxal 5-phosphate, a cofactor for glutamic acid decarboxylase and many amino acid enzymes. Isoniazid depletes it, so GABA synthesis falls and seizures follow; replacing it restores GABA.",
        "adverse": {
            "common": ["Gastrointestinal: nausea", "Paraesthesia with high doses"],
            "serious": ["Sensory neuropathy and ataxia with long-term large doses (risk rises above 500 mg/day)", "Apnoea and hypotonia after the first IV dose in pyridoxine-dependent infants"],
        },
        "interactions": ["Levodopa without carbidopa or benserazide: effect reduced", "Phenytoin and phenobarbital: high pyridoxine doses can lower their levels", "Isoniazid, cycloserine, penicillamine, hydralazine and oral contraceptives: raise pyridoxine needs"],
        "contra": ["Hypersensitivity to pyridoxine"],
        "cautions": ["Do not exceed the intended dose long term", "Give large IV doses with seizure and airway support ready"],
        "boxed": [],
        "admin": ["IV antidote: give with a benzodiazepine; seizures from isoniazid respond poorly to other antiseizure drugs", "If seizures stop early, give the rest of the antidote dose over 1 to 2 hours", "Stock enough IV pyridoxine where isoniazid overdose is likely; oral tablets crushed via nasogastric tube are a fallback (general teaching)"],
        "monitor": ["Seizures, conscious level and acid-base status in poisoning", "Tendon reflexes and sensation on long-term high doses", "EEG and breathing during an infant trial"],
        "refs": ["d10_qpic_pyridoxine", "d10_coughlin2021", "r3n_pyridoxine", "r3n_isoniazid"],
        "check": ["The 10 to 25 mg prophylactic dose follows common TB programme practice; confirm the current NTEP India dose", "Interaction with phenytoin and phenobarbital and the crushed-tablet fallback rest on general teaching"],
    },

    "folic-acid": {
        "summary": "Folate supplement used for folate-deficient megaloblastic anaemia, deficiency from antiseizure medicines, and before conception to prevent neural tube defects. Never give alone for undiagnosed megaloblastic anaemia.",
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
        "renal": ["No dose change; removed by haemodialysis, so dialysis patients often need supplements"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Recommended; deficiency causes neural tube defects and other complications"],
        "lactation": ["Passes into milk; no harm to infants"],
        "moa": "Reduced to tetrahydrofolate, which carries one-carbon units for purine and thymidine synthesis. This supports DNA synthesis in dividing cells, red cell production and neural tube closure.",
        "adverse": {
            "common": ["Gastrointestinal: bloating, flatulence, nausea, loss of appetite"],
            "serious": ["Masking of B12 deficiency, allowing subacute combined degeneration of the cord to progress", "Allergic reactions including anaphylaxis (rare)"],
        },
        "interactions": ["Phenytoin, phenobarbital and primidone: their levels may fall; monitor and adjust", "Fluorouracil and capecitabine: increased toxicity; avoid", "Trimethoprim and co-trimoxazole: reduce effect", "Sulfasalazine, colestyramine and antacids: reduce absorption; separate doses", "Methotrexate: folic acid is used to reduce toxicity in low-dose regimens"],
        "contra": ["Malignant disease, unless anaemia is from folate deficiency", "Hypersensitivity to folic acid"],
        "cautions": ["Undiagnosed megaloblastic anaemia or possible B12 deficiency: check B12 first", "Folate-dependent tumours", "Not for routine use in patients with coronary stents"],
        "boxed": [],
        "admin": ["Oral, once daily, with or without food", "Take 1 hour before or 4 to 6 hours after colestyramine, and 2 hours before antacids"],
        "monitor": ["Haemoglobin, MCV and reticulocytes in anaemia", "B12 level before starting", "Antiseizure drug levels when starting or stopping"],
        "refs": ["r3n_folic", "d10_who_anc2016", "r3n_nice_ng217"],
        "check": ["The 5 mg dose for women on antiseizure medicines is common UK practice; NICE NG217 mentions supplementation without stating the dose", "Indian antenatal iron and folic acid content (500 micrograms) follows Anaemia Mukt Bharat; confirm the current MoHFW schedule"],
    },

    "atropine": {
        "summary": "Antimuscarinic used for vagal bradycardia during neurosurgery, to dry secretions, and in large titrated doses for organophosphorus and carbamate poisoning, a leading poisoning in India.",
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
        "renal": ["No dose change; up to half is excreted unchanged", "Dialysis does not remove it"],
        "hepatic": ["No dose change; largely broken down in the liver"],
        "pregnancy": ["Crosses the placenta; never withhold in poisoning or symptomatic bradycardia"],
        "lactation": ["Traces enter milk; the label suggests pumping and discarding for 24 hours after a dose if practical"],
        "moa": "Competitively blocks acetylcholine at muscarinic receptors in the heart, glands, gut and bronchi. It does not act at the neuromuscular junction, so it does not reverse weakness in poisoning. As a tertiary amine it enters the brain.",
        "adverse": {
            "common": ["Anticholinergic: dry mouth, blurred vision, photophobia, flushing", "Cardiovascular: tachycardia", "Urinary retention and constipation, especially in older people", "Reduced sweating and heat intolerance"],
            "serious": ["Atropine toxicity in poisoning: agitated delirium, hyperthermia, ileus; pause and restart at a lower rate", "Myocardial ischaemia in coronary disease", "Acute angle-closure glaucoma"],
        },
        "interactions": ["Other antimuscarinics (tricyclics, antihistamines, phenothiazines, ipratropium): additive effects", "Pralidoxime: atropinisation may appear sooner", "Mexiletine: absorption slowed"],
        "contra": ["None in life-threatening use (label)"],
        "cautions": ["Angle-closure glaucoma", "Prostatic enlargement or urinary retention", "Pyloric obstruction or ileus", "Chronic lung disease: thick secretions", "Fever: impairs heat loss"],
        "boxed": [],
        "admin": ["Indian ampoules are usually 0.6 mg/mL; large poisoning doses need many ampoules ready", "Give fast IV push; slow small doses may briefly slow the heart", "Record timing, as dilated pupils confuse neurological examination and brainstem assessment"],
        "monitor": ["Heart rate, BP, chest secretions, pupils, axillary sweat and temperature every 5 to 15 minutes while titrating", "Bowel sounds and bladder", "Mental state for toxicity", "Neck flexion power for the intermediate syndrome"],
        "refs": ["r3a_atropine", "p3_eddleston2008", "va_aha_als2025", "r3a_protopam"],
        "check": ["The doubling regimen and its targets are from the Eddleston review, not a label; confirm the exact starting dose", "Paediatric poisoning dose (0.02 to 0.05 mg/kg) rests on secondary sources", "The 0.3 to 0.6 mg perioperative dose is common practice; the label states 0.5 to 1 mg"],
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
        "renal": ["No dose change is needed", "Each 20 mg vial contains 3 g mannitol, which adds diuresis; count it if mannitol is given for myoglobinuria"],
        "hepatic": ["No dose change for crisis use", "Hepatotoxicity is linked to dose and duration; avoid long courses in liver disease"],
        "pregnancy": ["Crosses the placenta; limited data", "Do not withhold in an MH crisis"],
        "lactation": ["Enters milk; stop breastfeeding and restart 60 hours after the last dose (UK SmPC)"],
        "moa": "Binds the ryanodine receptor (RyR1) in skeletal muscle and reduces calcium release from the sarcoplasmic reticulum. This stops the runaway muscle metabolism, heat and CO2 production of MH. It has little effect on the heart.",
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
        "check": ["Availability of dantrolene in Indian hospitals is variable; each theatre suite should confirm its stock (MH guidelines suggest about 36 vials of 20 mg)"],
    },

    "lipid-emulsion": {
        "summary": "Intravenous 20% fat emulsion used as the antidote for local anaesthetic systemic toxicity (LAST), relevant to scalp blocks and pin-site infiltration in neurosurgery, and as an energy source in parenteral nutrition.",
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
        "renal": ["No dose change for LAST"],
        "hepatic": ["No change for LAST; in nutrition use, long courses can contribute to liver dysfunction"],
        "pregnancy": ["Use in LAST is life saving and should not be withheld"],
        "lactation": ["No specific concern after a single antidote course"],
        "moa": "Creates a lipid compartment in plasma that soaks up fat-soluble local anaesthetic and speeds its redistribution away from heart and brain. It may also supply fatty acids to the poisoned myocardium.",
        "adverse": {
            "common": ["Hypertriglyceridaemia", "Interference with blood tests (lipaemic samples)", "Nausea and fever in nutrition use"],
            "serious": ["Pancreatitis", "Fat overload syndrome with high doses", "Hypersensitivity, including in egg or soy allergy", "Acute lung injury or fat embolism with very large doses"],
        },
        "interactions": ["Propofol is not a substitute: too little lipid and too much cardiovascular depression", "Warfarin: vitamin K in soybean oil can lower the INR response", "Lipid soaks up other lipophilic drugs given at the same time, which may reduce their effect"],
        "contra": ["Egg, soy or peanut protein allergy and severe disorders of fat metabolism (label), but in LAST the benefit usually outweighs these"],
        "cautions": ["Exceeding 12 mL/kg", "Pancreatitis or severe hypertriglyceridaemia"],
        "boxed": [],
        "admin": ["Stop injecting the local anaesthetic; call for help; give 100% oxygen", "Treat seizures with a small dose of benzodiazepine", "In arrest, use adrenaline in doses of 1 microgram/kg or less and avoid vasopressin; CPR may be needed for over an hour", "Keep lipid emulsion where scalp blocks or large-volume infiltration are done"],
        "monitor": ["Continuous ECG and blood pressure", "Amylase or lipase daily for 2 days after LAST", "Triglycerides in nutrition use"],
        "refs": ["ga_aoa_last", "ga_asra_last", "r3a_intralipid"],
        "check": ["Paediatric LAST dosing on a mL/kg basis follows the adult guideline arithmetic; confirm in a paediatric resource", "The point that lipid may bind other lipophilic drugs, and the lung injury or fat embolism risk, rest on general teaching"],
    },

    "pralidoxime": {
        "summary": "Oxime that reactivates acetylcholinesterase inhibited by organophosphorus compounds, given with atropine for nicotinic weakness. Its benefit in pesticide poisoning is uncertain, but Indian practice often uses it.",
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
        "renal": ["Excreted in urine: reduce the dose in kidney impairment"],
        "hepatic": ["No dose change is stated"],
        "pregnancy": ["No animal or human data; give if clearly needed, as untreated poisoning is far more dangerous"],
        "lactation": ["Unknown; use with caution"],
        "moa": "Binds the phosphorylated enzyme and pulls off the organophosphate, restoring acetylcholinesterase before the bond 'ages'. It acts mainly at the neuromuscular junction, so it helps weakness that atropine cannot.",
        "adverse": {
            "common": ["CNS: dizziness, headache, drowsiness, blurred vision, diplopia", "Gastrointestinal: nausea", "Local pain after IM injection", "Transient rise in liver enzymes and CK"],
            "serious": ["Rapid injection: laryngospasm, muscle rigidity, tachycardia and cardiac arrest", "Hypertension", "Possible harm in some trials (Sri Lanka)"],
        },
        "interactions": ["Atropine: atropinisation appears sooner; titrate atropine carefully", "Succinylcholine: prolonged paralysis after organophosphate exposure", "Avoid morphine, theophylline, aminophylline, reserpine and phenothiazines in organophosphate poisoning", "Barbiturates are potentiated; use with care for seizures"],
        "contra": ["No absolute contraindication (label)"],
        "cautions": ["Myasthenia gravis: may trigger a crisis", "Carbamate poisoning, especially carbaryl: not indicated", "Not effective for inorganic phosphorus or organophosphates without anticholinesterase activity"],
        "boxed": [],
        "admin": ["Start early, ideally before ageing occurs, after atropine and airway care", "Dilute in saline and infuse; use a slow 5-minute injection of 50 mg/mL only if infusion is not possible", "Continue supportive ventilation; the oxime does not replace it"],
        "monitor": ["Neck flexion power, breathing and need for ventilation", "Heart rate and blood pressure during infusion", "Red cell cholinesterase where available", "Watch for the intermediate syndrome 1 to 4 days after exposure"],
        "refs": ["r3a_protopam", "r3a_eddleston2009", "d10_pawar2006", "r3a_eyer2006", "p3_eddleston2008"],
        "check": ["Trials disagree on benefit; follow local poison centre advice"],
    },

    "anti-snake-venom": {
        "summary": "Indian polyvalent equine antivenom against the big four snakes (cobra, common krait, Russell's viper, saw-scaled viper). Given IV only, when there are signs of systemic envenoming, following the Ministry of Health 2017 Standard Treatment Guidelines.",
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
        "renal": ["No dose change; Russell's viper bites often cause AKI needing dialysis", "In oliguria, restrict fluid and give the full dose by pump over 30 minutes"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Same dose as other patients; get obstetric review for fetal assessment"],
        "lactation": ["Not a reason to withhold antivenom"],
        "moa": "Purified equine immunoglobulin fragments that bind circulating venom toxins and neutralise them. It cannot reverse damage already done, so early treatment matters. Each vial neutralises about 6 mg of Russell's viper venom.",
        "adverse": {
            "common": ["Early reactions within hours: urticaria, itching, fever, rigors (pyrogenic), nausea", "Mild hypotension during the infusion"],
            "serious": ["Anaphylaxis: bronchospasm, angioedema, shock", "Late serum sickness 5 to 24 days later: fever, joint pain, rash, lymphadenopathy"],
        },
        "interactions": ["Heparin and antifibrinolytics: avoid in viper coagulopathy", "Aspirin and NSAIDs: avoid", "Sedatives, opioids and neuromuscular blockers: mask neuroparalysis; avoid unless ventilated"],
        "contra": ["No absolute contraindication when systemic envenoming is present", "Previous equine serum reaction or atopy: give with premedication and anaphylaxis treatment ready"],
        "cautions": ["Not effective for sea snakes or hump-nosed pit viper", "Never give IM or into the bite", "Do not give a test dose: skin and eye tests do not predict reactions"],
        "boxed": [],
        "admin": ["Reconstitute each vial in 10 mL water or saline; swirl, do not shake", "Draw up adrenaline in two syringes before starting; doctor at the bedside for the first part", "Premedication: adrenaline 0.25 mg (0.1%) SC, omitted in hypertension or heart disease; children 0.005 mg/kg", "Reaction: stop ASV, give adrenaline 0.5 mg IM (children 0.01 mg/kg), chlorpheniramine 10 mg IV (children 0.2 mg/kg), fluids; restart slowly once settled", "Neurotoxic bites: trial of atropine 0.6 mg then neostigmine 1.5 mg IV; continue 0.5 mg every 30 minutes for 5 doses if ptosis improves by half. Not for krait", "Give tetanus toxoid after clotting is corrected"],
        "monitor": ["20WBCT hourly for 3 hours, then 6-hourly for 24 hours", "Ptosis, eye movements, neck flexion, swallowing, single breath count", "Urine output, creatinine and potassium", "Vital signs and skin every 15 minutes during infusion"],
        "refs": ["r3a_stg_snake"],
        "check": ["The STG gives both 30 minutes and 1 hour for the initial infusion; follow local protocol", "The STG high-risk premedication dose of chlorpheniramine appears misprinted; confirm before use", "Timing of serum sickness (5 to 24 days) and the single breath count rest on general teaching, not the STG"],
    },

    "flumazenil": {
        "summary": "Competitive benzodiazepine antagonist used to reverse benzodiazepine sedation after procedures. Avoid in patients on benzodiazepines for seizures or raised ICP and in mixed overdoses, as it can trigger seizures.",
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
        "paeds_note": "Not established under 1 year, for overdose or for neonatal resuscitation.",
        "renal": ["No dose change; kinetics unaffected even on haemodialysis"],
        "hepatic": ["Usual first dose", "Reduce the size or frequency of repeat doses; clearance falls to a quarter in severe disease"],
        "pregnancy": ["Human data lacking; use only if benefit justifies risk", "Not recommended during labour and delivery"],
        "lactation": ["It is not known whether it enters milk, so use it with caution"],
        "moa": "Competes with benzodiazepines at the GABA-A receptor benzodiazepine site and reverses sedation and amnesia. Its short half-life (about 1 hour) means resedation can follow with long-acting benzodiazepines. It does not reliably reverse respiratory depression.",
        "adverse": {
            "common": ["Gastrointestinal: nausea and vomiting", "CNS: dizziness, agitation, anxiety, headache", "Sweating, flushing, pain at the injection site"],
            "serious": ["Seizures, especially with long-term benzodiazepine use, epilepsy or mixed overdose", "Acute benzodiazepine withdrawal", "Arrhythmias in tricyclic overdose", "Resedation and hypoventilation after the effect wears off"],
        },
        "interactions": ["Tricyclics and other proconvulsant drugs in mixed overdose: seizures and arrhythmias", "Non-benzodiazepine hypnotics (zolpidem, zopiclone): also reversed", "Does not reverse opioids, alcohol, barbiturates or general anaesthetics"],
        "contra": ["Benzodiazepine given for a life-threatening condition, such as status epilepticus or raised ICP", "Signs of serious tricyclic antidepressant overdose", "Hypersensitivity to flumazenil or benzodiazepines"],
        "cautions": ["Head injury: may provoke seizures or alter cerebral blood flow", "Long-term benzodiazepine use, epilepsy, panic disorder", "Ensure the airway and breathing are supported before relying on reversal"],
        "boxed": ["Seizures have been reported, most often in long-term benzodiazepine users and in overdoses with tricyclics. Be ready to manage seizures and titrate to the lowest effective dose."],
        "admin": ["Give through a free-running IV line into a large vein to reduce pain", "Small repeated doses, not a single bolus", "Compatible with saline, glucose 5% and Hartmann's; discard after 24 hours"],
        "monitor": ["Conscious level, breathing and oxygen saturation for at least 2 hours", "Seizure activity", "ECG in overdose"],
        "refs": ["r3a_flumazenil", "ncs_se"],
        "check": ["Advice against routine use in undifferentiated overdose comes from toxicology teaching rather than the label"],
    },
}
