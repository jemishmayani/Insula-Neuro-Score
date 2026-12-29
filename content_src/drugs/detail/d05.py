# -*- coding: utf-8 -*-
"""Batch d05: haemostasis, thrombolytics, anticoagulants, electrolytes, fluids, insulin and pituitary drugs.
Every line is written in our own words from the cited sources."""

SOURCES = {
    "d05_activase": "Activase (alteplase) for injection prescribing information, Genentech, revised Sep 2022 (gene.com).",
    "d05_tnkase": "TNKase (tenecteplase) for injection prescribing information, Genentech, revised Feb 2025 (acute ischaemic stroke indication added; gene.com).",
    "d05_monagle2012": "Monagle P, Chan AKC, Goldenberg NA, et al. Antithrombotic therapy in neonates and children: antithrombotic therapy and prevention of thrombosis, 9th ed: American College of Chest Physicians evidence-based clinical practice guidelines. Chest. 2012;141(2 Suppl):e737S-e801S.",
    "d05_elan": "Fischer U, Koga M, Strbian D, et al. Early versus later anticoagulation for stroke with atrial fibrillation (ELAN). N Engl J Med. 2023;388(26):2411-2421.",
    "d05_mgso4_uk": "Magnesium Sulfate 50% w/v Solution for Injection SmPC, Aurum Pharmaceuticals (Martindale Pharma), electronic Medicines Compendium, text revised Sep 2019.",
    "d05_who_pe2011": "World Health Organization. WHO recommendations for prevention and treatment of pre-eclampsia and eclampsia. Geneva: WHO; 2011.",
    "d05_hhs2024": "Umpierrez GE, Davis GM, ElSayed NA, et al. Hyperglycaemic crises in adults with diabetes: a consensus report (ADA, EASD, JBDS, AACE, DTS). Diabetologia. 2024;67(8):1455-1479; also Diabetes Care. 2024;47(8):1257-1275.",
    "d05_ispad2022": "Glaser N, Fritsch M, Priyambada L, et al. ISPAD Clinical Practice Consensus Guidelines 2022: diabetic ketoacidosis and hyperglycemic hyperosmolar state. Pediatr Diabetes. 2022;23(7):835-856.",
    "d05_baveno7": "de Franchis R, Bosch J, Garcia-Tsao G, Reiberger T, Ripoll C; Baveno VII Faculty. Baveno VII: renewing consensus in portal hypertension. J Hepatol. 2022;76(4):959-974.",
}

DETAIL = {
    "fibrinogen-concentrate": {
        "summary": "Purified human fibrinogen (factor I) that restores clotting substrate in a small volume with a known dose. Used for bleeding with low fibrinogen after trauma, surgery or obstetric haemorrhage, and for congenital fibrinogen deficiency.",
        "adult": [
            {"for": "Bleeding with acquired fibrinogen deficiency (trauma, surgery, massive transfusion)", "routes": [
                {"route": "IV (Fibryga)", "lines": ["4 g IV", "Give more when Clauss fibrinogen is 2 g/L (200 mg/dL) or less, or FIBTEM A10 is 10 mm or less", "Canadian guidance: consider replacement when fibrinogen is below 1.0 g/L with significant bleeding, higher in obstetric haemorrhage"]},
            ]},
            {"for": "Congenital fibrinogen deficiency with bleeding", "routes": [
                {"route": "IV (Fibryga)", "lines": ["Dose (mg/kg) = (target minus measured level in mg/dL) divided by 1.8", "Target 100 mg/dL for minor bleeding, 150 mg/dL for major bleeding", "70 mg/kg if the baseline level is unknown"]},
            ]},
        ],
        "paeds": [
            {"for": "Acquired fibrinogen deficiency with bleeding", "routes": [
                {"route": "IV (Fibryga)", "lines": ["12 years and over: 50 mg/kg", "Under 12 years: 70 mg/kg", "Repeat by fibrinogen level or viscoelastic testing"]},
            ]},
            {"for": "Congenital fibrinogen deficiency", "routes": [
                {"route": "IV (Fibryga)", "lines": ["Under 12 years: dose (mg/kg) = (target minus measured in mg/dL) divided by 1.4", "12 years and over: divide by 1.8, as for adults", "Younger children clear it faster and may need more"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change; liver disease often lowers fibrinogen, so dose to measured levels"],
        "pregnancy": ["No human data; used in major obstetric haemorrhage when benefit is clear"],
        "lactation": ["No data; a plasma protein unlikely to harm a breastfed infant"],
        "moa": "Supplies fibrinogen, which thrombin converts to fibrin to form a stable clot with platelets and factor XIII. It raises plasma fibrinogen predictably without the volume of plasma or cryoprecipitate.",
        "adverse": {
            "common": ["Allergic: fever, chills, urticaria", "Gastrointestinal: nausea, vomiting (congenital deficiency studies)", "Haematological: thrombocytosis"],
            "serious": ["Arterial and venous thrombosis (MI, PE, DVT), more likely at higher targets", "Anaphylaxis", "Possible transmission of infectious agents (plasma-derived product)"],
        },
        "interactions": ["Tranexamic acid and prothrombin complex concentrate: added thrombotic risk when combined; use by measured need", "No known pharmacokinetic interactions"],
        "contra": ["Severe immediate hypersensitivity to the product or its components"],
        "cautions": ["History of thrombosis or high thrombotic risk", "Products differ in licensed uses and dosing: check the product in hand", "Treat the cause of bleeding and replace other components as needed"],
        "boxed": [],
        "admin": ["Reconstitute with the supplied diluent; swirl gently, do not shake", "Acquired deficiency: up to 20 mL/min; congenital: up to 5 mL/min", "Use a separate line; do not mix with other drugs", "In many Indian hospitals cryoprecipitate is the usual source of fibrinogen; check local availability"],
        "monitor": ["Clauss fibrinogen or FIBTEM before and after each dose", "Signs of thrombosis", "Allergic reactions during infusion"],
        "refs": ["r3a_fibryga", "r3a_cbs_guide", "pi"],
        "check": ["The obstetric threshold above 1.0 g/L comes from the Canadian Blood Services guide, not the label", "Fibrinogen concentrate availability and cost in India vary; confirm the local product and its leaflet"],
    },

    "alteplase": {
        "summary": "Alteplase is a recombinant tissue plasminogen activator that dissolves clot. In acute ischaemic stroke it improves the chance of recovery when it is given early to the right patient, and each minute of delay reduces the benefit. It is also used in massive pulmonary embolism, in heart attack when angioplasty is not available and, in tiny doses, to clear blocked catheters. Intracranial haemorrhage is the feared complication, so use the full checklist and control blood pressure first.",
        "adult": [
            {"for": "Acute ischaemic stroke", "routes": [
                {"route": "IV (1 mg/mL)", "lines": ["0.9 mg/kg using measured weight, maximum 90 mg", "Give 10% as a bolus over 1 minute, the rest over 60 minutes", "Start within 4.5 hours of last known well; beyond that only with imaging selection per guideline", "Blood pressure must be below 185/110 mmHg before starting and below 180/105 mmHg for 24 hours after"]},
            ]},
            {"for": "Massive pulmonary embolism", "routes": [
                {"route": "IV infusion", "lines": ["100 mg over 2 hours", "Start heparin near the end of the infusion once aPTT or thrombin time is under twice normal"]},
            ]},
            {"for": "STEMI when PCI is not available (accelerated regimen)", "routes": [
                {"route": "IV", "lines": ["15 mg bolus, then 0.75 mg/kg (up to 50 mg) over 30 minutes, then 0.5 mg/kg (up to 35 mg) over 60 minutes", "Total no more than 100 mg; give with aspirin and heparin"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established. Paediatric stroke thrombolysis is a specialist decision.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change; severe liver disease raises bleeding risk"],
        "pregnancy": ["Human data are limited; pregnancy is not an absolute bar in stroke, weigh benefit against bleeding risk with obstetrics"],
        "lactation": ["No data; very short half-life makes transfer unlikely"],
        "moa": "Binds fibrin in the clot and converts trapped plasminogen to plasmin, which breaks down fibrin and reopens the artery. Its half-life is about 5 minutes, hence the bolus and infusion.",
        "adverse": {
            "common": [
                "Gums and puncture sites bleed, and bruises and blood in the urine may appear.",
                "Nausea, vomiting and hypotension may occur.",
            ],
            "serious": [
                "Symptomatic intracranial haemorrhage is the main risk.",
                "Major bleeding may occur in the gut or behind the peritoneum.",
                "The tongue and lips may swell, more often with ACE inhibitors or an insular infarct.",
                "Anaphylaxis can occur.",
                "Cholesterol or a clot from the left side of the heart may embolise.",
            ],
        },
        "interactions": [
            "Anticoagulants and antiplatelets before, during or within 24 hours cause more bleeding.",
            "ACE inhibitors raise the risk of angioedema.",
            "Glycoprotein IIb/IIIa inhibitors cause more intracranial bleeding.",
        ],
        "contra": [
            "Do not give it with intracranial or subarachnoid haemorrhage, or active internal bleeding.",
            "The label excludes intracranial or spinal surgery or serious head injury within 3 months. The 2026 American Heart Association guideline uses 14 days, and then judges case by case up to 3 months.",
            "Do not give it with an intracranial tumour, arteriovenous malformation or aneurysm that is likely to bleed.",
            "Do not give it in a bleeding disorder or severe uncontrolled hypertension.",
            "For stroke, use the full checklist of the guideline.",
        ],
        "cautions": [
            "Take care after recent major surgery or puncture of a vessel that cannot be compressed.",
            "Haemorrhage is more likely over 80 years, with a large infarct or with a very high NIHSS score.",
            "Avoid IM injections, arterial punctures and new catheters in the first hours.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute the 50 mg vial with 50 mL of sterile water to 1 mg/mL. Swirl it and do not shake it.",
            "Draw up the exact dose and discard the rest before you start.",
            "Use a dedicated line, with no other drug in it.",
            "At the end flush the line with sodium chloride 0.9%, so that the last of the dose reaches the patient.",
            "In India Actilyse is the usual brand. Confirm the vial size before you calculate the volume.",
        ],
        "monitor": [
            "Check neurology and blood pressure every 15 minutes for 2 hours, every 30 minutes for 6 hours, and then every hour until 24 hours.",
            "If there is new headache, vomiting or a worse deficit, stop the infusion and obtain an urgent CT.",
            "Look at the tongue and lips during and after the infusion.",
            "Repeat the CT or MRI at 24 hours before any antithrombotic drug.",
        ],
        "refs": ["d05_activase", "aha_ais", "p3_berge2021", "ismp_high", "pi"],
        "check": ["Imaging-selected late or unknown-onset thrombolysis rests on the 2026 AHA and 2021 ESO guidelines, not the US label", "Local protocol for symptomatic ICH after lysis (cryoprecipitate, tranexamic acid) is not in the label"],
    },

    "tenecteplase": {
        "summary": "Tenecteplase is a modified tissue plasminogen activator with a longer half-life, so the whole dose is one bolus. This saves an infusion pump and time, and is useful when a patient has to be transferred for thrombectomy. For acute ischaemic stroke the international dose is 0.25 mg/kg, to a maximum of 25 mg. Indian products have been licensed at 0.2 mg/kg, to a maximum of 20 mg, within 3 hours. The dose for a heart attack is about twice as large and must never be used for stroke.",
        "adult": [
            {"for": "Acute ischaemic stroke", "routes": [
                {"route": "IV bolus (5 mg/mL)", "lines": ["0.25 mg/kg actual weight, maximum 25 mg (5 mL), within 4.5 hours", "Indian products have been licensed at 0.2 mg/kg, maximum 20 mg, within 3 hours. Check the leaflet and your unit protocol", "Single bolus over about 5 seconds", "Same eligibility, time window and blood pressure limits as alteplase", "European Stroke Organisation 2021 suggests it over alteplase for large vessel occlusion before thrombectomy"]},
            ]},
            {"for": "STEMI when PCI is not available", "routes": [
                {"route": "IV bolus", "lines": ["Weight bands: under 60 kg 30 mg; 60 to 69 kg 35 mg; 70 to 79 kg 40 mg; 80 to 89 kg 45 mg; 90 kg or more 50 mg", "Give with aspirin and an anticoagulant"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established. Paediatric use is specialist only.",
        "renal": ["No dose change is needed"],
        "hepatic": ["No dose change; cleared by the liver, and liver disease raises bleeding risk"],
        "pregnancy": ["No human data; do not withhold life-saving reperfusion for fetal concerns alone"],
        "lactation": ["There are no data"],
        "moa": "Converts fibrin-bound plasminogen to plasmin to lyse the clot. Changes to the molecule slow its clearance and resist plasminogen activator inhibitor 1, so one bolus is enough.",
        "adverse": {
            "common": [
                "Puncture sites, gums and the nose may bleed.",
                "Bruising and nausea occur.",
            ],
            "serious": [
                "Symptomatic intracranial haemorrhage occurred in 3.4% in the stroke trial quoted in the label.",
                "Major bleeding may appear a day or more after the dose.",
                "Anaphylaxis and angioedema can occur.",
                "Arrhythmia may occur as a coronary artery opens.",
                "Cholesterol embolism is reported.",
            ],
        },
        "interactions": [
            "Heparin, aspirin and other antithrombotic drugs cause more bleeding.",
            "ACE inhibitors raise the risk of angioedema, as with alteplase.",
            "Clotting tests may be unreliable during treatment.",
        ],
        "contra": [
            "Do not give it with active intracranial haemorrhage or active internal bleeding.",
            "Do not give it after intracranial or spinal surgery or trauma within 2 months.",
            "Do not give it with an intracranial tumour, arteriovenous malformation or aneurysm.",
            "Do not give it in a known bleeding disorder or severe uncontrolled hypertension.",
        ],
        "cautions": [
            "Patients aged 65 or over bled more often in the trials.",
            "A clot in the left side of the heart, as in mitral stenosis or atrial fibrillation, may embolise.",
            "Do not use the weight bands for a heart attack in a patient with stroke.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute it with the sterile water supplied, to 5 mg/mL. Swirl it gently and do not shake it.",
            "Draw up the stroke dose and discard the rest of a 50 mg vial.",
            "It precipitates with glucose, so flush the line with sodium chloride 0.9% before and after.",
            "Indian products have their own leaflets. Confirm the dose and the strength of the vial in your hand.",
        ],
        "monitor": [
            "Follow the stroke protocol for 24 hours, with the same checks of neurology and blood pressure as after alteplase.",
            "Watch for bleeding and angioedema.",
            "Repeat the imaging at 24 hours before any antithrombotic drug.",
        ],
        "refs": ["v42_tnk_india", "d05_tnkase", "aha_ais", "p3_berge2021", "ismp_high", "ismp_lasa", "pi"],
        "check": ["Indian tenecteplase for stroke has been approved since about 2016; confirm whether the local leaflet dose matches 0.25 mg/kg"],
    },

    "heparin": {
        "summary": "Unfractionated heparin acts at once, wears off within hours and is fully reversed by protamine. Choose it over low-molecular-weight heparin when bleeding is likely, when surgery may follow soon, or in severe kidney failure. In neurological patients it prevents thrombosis after craniotomy, haemorrhage and head injury, once imaging is stable, and it treats cerebral venous thrombosis even when the infarct has bled.",
        "adult": [
            {"for": "VTE prophylaxis (including after craniotomy, ICH, TBI, aneurysmal SAH)", "routes": [
                {"route": "SC", "lines": ["5,000 units every 8 to 12 hours", "Elective craniotomy: start within 24 hours after surgery with compression devices (Neurocritical Care Society 2016)", "ICH: start 24 to 48 hours from onset once the haematoma is stable", "Aneurysmal SAH: start at least 24 hours after the aneurysm is secured"]},
            ]},
            {"for": "Treatment of VTE or cerebral venous thrombosis", "routes": [
                {"route": "IV infusion", "lines": ["80 units/kg bolus, then 18 units/kg/h", "Adjust to aPTT or anti-Xa by the local nomogram; therapeutic anti-Xa 0.3 to 0.7 units/mL", "CVT: anticoagulate even with haemorrhagic venous infarction; ESO prefers LMWH unless rapid reversal may be needed"]},
                {"route": "SC, weight-adjusted", "lines": ["333 units/kg first dose, then 250 units/kg twice daily without monitoring (American College of Chest Physicians 2012)"]},
            ]},
            {"for": "Acute coronary syndromes, PCI, bypass, dialysis circuits", "routes": [
                {"route": "IV", "lines": ["Doses follow the cardiology or dialysis protocol"]},
            ]},
        ],
        "paeds": [
            {"for": "Treatment of thrombosis", "routes": [
                {"route": "IV infusion", "lines": ["Loading 75 to 100 units/kg over 10 minutes", "Infants: 25 to 30 units/kg/h (average 28 under 2 months)", "Children over 1 year: 18 to 20 units/kg/h", "Target aPTT 60 to 85 seconds (anti-Xa about 0.35 to 0.7 units/mL)"]},
            ]},
        ],
        "paeds_note": "Use preservative-free heparin in neonates and infants.",
        "renal": ["No dose change; preferred anticoagulant in severe kidney failure", "Higher hyperkalaemia risk in chronic kidney disease: check potassium"],
        "hepatic": ["No set adjustment; liver disease with coagulopathy raises bleeding risk"],
        "pregnancy": ["Does not cross the placenta; suitable in pregnancy", "Use preservative-free vials"],
        "lactation": ["Not excreted in useful amounts and not absorbed orally; compatible with breastfeeding (use preservative-free products)"],
        "moa": "Binds antithrombin and speeds its inhibition of thrombin and factor Xa many-fold. It stops clot growth but does not dissolve existing clot.",
        "adverse": {
            "common": [
                "Minor bleeding and bruising are common.",
                "The injection site may be sore or bruised.",
                "Liver enzymes and potassium may rise.",
            ],
            "serious": [
                "Major bleeding can occur within the skull or in the wound.",
                "Heparin-induced thrombocytopenia causes clots in arteries and veins, typically 5 to 10 days after the start.",
                "Anaphylaxis can occur.",
                "Long use causes osteoporosis.",
                "Benzyl alcohol in preserved vials is toxic to newborns.",
            ],
        },
        "interactions": [
            "Antiplatelets, NSAIDs and other anticoagulants cause more bleeding.",
            "After thrombolysis for stroke, wait 24 hours.",
            "When you start warfarin, continue heparin until the INR has been in range for 2 days.",
            "An infusion of nitroglycerin may weaken it, so check the aPTT.",
            "ACE inhibitors and spironolactone add to the rise in potassium.",
        ],
        "contra": [
            "Do not give it to a patient who has had heparin-induced thrombocytopenia.",
            "Do not give it with uncontrolled active bleeding, except from disseminated intravascular coagulation.",
            "Do not give it to a patient with hypersensitivity to heparin or pork products.",
            "Do not give full doses where clotting cannot be monitored.",
            "Do not use vials with preservative in newborns and infants.",
        ],
        "cautions": [
            "Take care after recent brain, spine or eye surgery.",
            "Bleeding is more frequent over 60 years, above all in women.",
            "With an epidural or spinal procedure follow the timing rules.",
            "Vials of several strengths look alike. Check the label before you draw it up.",
        ],
        "boxed": [],
        "admin": [
            "Give it as an IV bolus and infusion, or deep SC into the abdomen. Never give it IM.",
            "Use standard concentrations and a nomogram based on weight.",
            "Protamine 1 mg reverses about 100 units given in the past 2 to 3 hours. The maximum is 50 mg.",
        ],
        "monitor": [
            "Check the aPTT or anti-Xa every 4 to 6 hours at the start of IV treatment and after each change, and then once a day.",
            "Check platelets at the start and every 2 to 3 days. Suspect heparin-induced thrombocytopenia if they fall by half, or if a new clot appears.",
            "After cranial surgery follow haemoglobin, the wound and neurology.",
            "Check potassium on longer courses.",
        ],
        "refs": ["icu_heparin", "icu_chest_ufh", "icu_ncs_vte", "aha_ich", "p3_ferro2017", "ismp_high", "pi"],
        "check": ["Platelet monitoring frequency and the 50% fall rule for HIT are general teaching, not stated in the label", "Paediatric anti-Xa range is from the CHEST paediatric guideline, not the label"],
    },

    "enoxaparin": {
        "summary": "Enoxaparin is a low-molecular-weight heparin given SC once or twice a day. Its effect is predictable, so routine blood tests are not needed. It prevents venous thrombosis after neurosurgery, haemorrhage, head injury and spinal cord injury, and treats venous thrombosis, including that of the cerebral veins. It is cleared by the kidneys, and protamine reverses it only in part. Unfractionated heparin is safer when kidney function is poor or a second operation is likely.",
        "adult": [
            {"for": "VTE prophylaxis (medical, surgical and neurosurgical)", "routes": [
                {"route": "SC", "lines": ["40 mg once daily", "Elective craniotomy: start within 24 hours after surgery with compression devices (Neurocritical Care Society 2016)", "ICH: start 24 to 48 hours from onset once the haematoma is stable", "Spinal cord injury: start within 72 hours once bleeding is controlled"]},
            ]},
            {"for": "Treatment of DVT, PE or cerebral venous thrombosis", "routes": [
                {"route": "SC", "lines": ["1 mg/kg every 12 hours", "Or 1.5 mg/kg once daily for selected inpatients", "CVT: European Stroke Organisation 2017 prefers LMWH to UFH in the acute phase"]},
            ]},
            {"for": "Unstable angina or NSTEMI", "routes": [
                {"route": "SC", "lines": ["1 mg/kg every 12 hours with aspirin"]},
            ]},
        ],
        "paeds": [
            {"for": "Treatment of thrombosis", "routes": [
                {"route": "SC", "lines": ["Under 2 months: 1.5 mg/kg every 12 hours", "2 months and over: 1 mg/kg every 12 hours", "Adjust to anti-Xa 0.5 to 1 units/mL, 4 to 6 hours after a dose"]},
            ]},
            {"for": "Prophylaxis", "routes": [
                {"route": "SC", "lines": ["Under 2 months: 0.75 mg/kg every 12 hours", "2 months and over: 0.5 mg/kg every 12 hours"]},
            ]},
        ],
        "paeds_note": "Not licensed in children in the US label; doses are from the American College of Chest Physicians 2012 paediatric guideline.",
        "renal": ["CrCl below 30 mL/min: prophylaxis 30 mg once daily; treatment 1 mg/kg once daily", "Consider anti-Xa monitoring or switch to UFH in severe or unstable kidney function", "Double neuraxial timing intervals at CrCl below 30 mL/min"],
        "hepatic": ["No set adjustment; use with care in liver disease with coagulopathy"],
        "pregnancy": ["Does not cross the placenta; preferred anticoagulant in pregnancy", "Mechanical heart valves in pregnancy need dose adjustment by anti-Xa"],
        "lactation": ["Minimal transfer and not absorbed orally; compatible with breastfeeding"],
        "moa": "Binds antithrombin and mainly inhibits factor Xa, with less effect on thrombin than UFH. Its longer half-life and predictable SC absorption allow fixed or weight-based dosing.",
        "adverse": {
            "common": [
                "Bruising, pain and small haematomas at the injection site are common.",
                "Minor bleeding and anaemia may occur.",
                "Liver enzymes may rise.",
            ],
            "serious": [
                "Major bleeding can occur within the skull or behind the peritoneum.",
                "A spinal or epidural haematoma can follow a neuraxial procedure and cause paralysis.",
                "Heparin-induced thrombocytopenia is less frequent than with unfractionated heparin.",
                "Potassium may rise.",
                "Artificial valves have clotted in pregnant women.",
            ],
        },
        "interactions": [
            "Antiplatelets, NSAIDs, thrombolytics and other anticoagulants cause more bleeding, including spinal haematoma.",
            "Drugs that raise potassium add to the risk of hyperkalaemia.",
            "It is not interchangeable unit for unit with heparin or other low-molecular-weight heparins.",
        ],
        "contra": [
            "Do not give it with active major bleeding.",
            "Do not give it within 100 days of heparin-induced thrombocytopenia, or while antibodies are present.",
            "Do not give it to a patient with hypersensitivity to enoxaparin, heparin or pork products.",
            "Do not use the multi-dose vial in a patient with hypersensitivity to benzyl alcohol.",
        ],
        "cautions": [
            "Women under 45 kg and men under 57 kg have more exposure.",
            "Take care with treatment doses in older patients.",
            "Take care after recent brain, spine or eye surgery.",
            "Wait at least 12 hours after a prophylactic dose, and 24 hours after a treatment dose, before you place or remove an epidural catheter.",
        ],
        "boxed": ["Spinal or epidural haematoma with neuraxial anaesthesia or spinal puncture, which may cause permanent paralysis"],
        "admin": [
            "Inject it deep SC into the abdominal wall, on alternate sides. Do not expel the air bubble from a prefilled syringe.",
            "Do not rub the site.",
            "Protamine 1 mg for each 1 mg of enoxaparin given in the past 8 hours reverses it only in part.",
        ],
        "monitor": [
            "Check platelets at the start and during treatment.",
            "Calculate the creatinine clearance at the start, and again when kidney function changes.",
            "Measure anti-Xa in kidney failure, extremes of weight, pregnancy and children.",
            "After a spinal procedure or spinal surgery, look for leg weakness and back pain.",
        ],
        "refs": ["icu_lovenox", "icu_ncs_vte", "aha_ich", "p3_ferro2017", "d05_monagle2012", "icu_chest_ufh", "pi"],
        "check": ["Paediatric doses and anti-Xa targets are from the 2012 CHEST paediatric guideline; confirm against the local paediatric haematology protocol"],
    },

    "warfarin": {
        "summary": "Warfarin blocks the vitamin K cycle, and its dose is adjusted to an INR target. It remains the treatment for atrial fibrillation with a mechanical valve or with moderate to severe mitral stenosis, and is an option for venous thrombosis after heparin. Many drugs used in neurology change the INR. When a patient on warfarin bleeds into the brain, reverse it within the hour with prothrombin complex concentrate and vitamin K.",
        "adult": [
            {"for": "AF, VTE and cerebral venous thrombosis", "routes": [
                {"route": "Oral", "lines": ["Start 2 to 5 mg once daily; no loading doses", "Usual maintenance 2 to 10 mg daily, guided by INR", "Target INR 2 to 3; overlap with heparin until the INR is in range for at least 24 hours", "Lower starting doses in older, frail or Asian patients"]},
            ]},
            {"for": "Mechanical heart valves", "routes": [
                {"route": "Oral", "lines": ["Target INR 2.5 to 3.5 for mitral or high-risk valves; 2 to 3 for bileaflet aortic without risk factors"]},
            ]},
            {"for": "Intracranial haemorrhage on warfarin", "routes": [
                {"route": "Reversal", "lines": ["Stop warfarin", "INR 2 or more: 4-factor PCC by INR and weight, preferred over fresh frozen plasma (American Heart Association 2026)", "INR 1.3 to 1.9: PCC may be reasonable", "Vitamin K 10 mg IV once, straight after the PCC", "Recheck INR within 30 minutes to 1 hour"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Children need specialist dosing; infants need higher mg/kg doses and frequent INR checks. Doses follow paediatric haematology protocols.",
        "renal": ["No dose change, but INR is less stable in kidney disease: check more often", "Excess anticoagulation can cause acute kidney injury"],
        "hepatic": ["Liver disease raises sensitivity: start low and check INR often"],
        "pregnancy": ["Contraindicated except in women with mechanical heart valves at high thrombotic risk (embryopathy, fetal bleeding)", "Switch to LMWH where possible"],
        "lactation": ["Not found in breast milk in useful amounts; compatible with breastfeeding, watch the infant for bruising"],
        "moa": "Blocks vitamin K epoxide reductase, so the liver makes inactive factors II, VII, IX and X and proteins C and S. Full effect takes several days as existing factors clear.",
        "adverse": {
            "common": [
                "Minor bleeding, bruises and nosebleeds are common.",
                "Nausea, a change in taste, hair loss and rash occur.",
            ],
            "serious": [
                "Major or fatal bleeding can occur, including within the skull.",
                "Skin and fat may necrose in the first days, which is linked to protein C deficiency.",
                "Calciphylaxis and purple toe syndrome are rare.",
                "A very high INR can injure the kidneys.",
            ],
        },
        "interactions": [
            "Amiodarone, azoles such as fluconazole, metronidazole, co-trimoxazole, macrolides and quinolones raise the INR.",
            "Carbamazepine, phenobarbital and rifampicin lower it.",
            "Phenytoin can first raise and later lower it. Valproate displaces warfarin from albumin.",
            "Antiplatelets, NSAIDs and SSRIs cause bleeding without changing the INR.",
            "Changes in dietary vitamin K, and herbal products such as ginkgo, garlic and St John's wort, matter too.",
        ],
        "contra": [
            "Do not give it in pregnancy, except to a woman with a mechanical valve.",
            "Do not give it with active bleeding or a tendency to bleed.",
            "Do not give it around surgery on the brain, spine or eye.",
            "Do not give it with a cerebral aneurysm, aortic dissection or malignant hypertension.",
            "Do not give it around a spinal puncture or a major regional block.",
            "Do not start it in a patient who cannot follow the treatment and has no supervision.",
        ],
        "cautions": [
            "Take care in older patients, after falls and after bleeding from the gut.",
            "Thyroid disease, fever and heart failure change the INR.",
            "In protein C or S deficiency start it with heparin, to avoid necrosis of the skin.",
        ],
        "boxed": ["Can cause major or fatal bleeding; regular INR monitoring is needed"],
        "admin": [
            "Take it at the same time each day and keep the diet steady.",
            "Before elective neurosurgery it is usually stopped about 5 days ahead, with an INR check. Bridging follows the local protocol.",
            "Restarting it after an intracerebral haemorrhage is a specialist decision, usually after several weeks.",
        ],
        "monitor": [
            "Check the INR every day at the start until it is stable, and then every 1 to 4 weeks.",
            "Check it on the day of any procedure.",
            "Check it more often when an antiseizure medicine or antibiotic is started or stopped.",
            "Take a new headache or neurological change as bleeding until a CT shows otherwise.",
        ],
        "refs": ["aha_ich26", "r3a_warfarin", "frontera2016", "r3a_nice_ng24", "p3_ferro2017", "ismp_high", "pi"],
        "check": ["Stopping 5 days before surgery and restart timing after ICH are general teaching, not label instructions", "INR targets for mechanical valves follow valve guidelines, not the warfarin label"],
    },

    "apixaban": {
        "summary": "Direct oral factor Xa inhibitor taken twice daily, with less dependence on the kidneys than other DOACs. Used for stroke prevention in AF, treatment and prevention of VTE, and increasingly for cerebral venous thrombosis after initial heparin.",
        "adult": [
            {"for": "Stroke prevention in non-valvular AF", "routes": [
                {"route": "Oral", "lines": ["5 mg twice daily", "2.5 mg twice daily if two of: age 80 or over, weight 60 kg or less, creatinine 1.5 mg/dL (133 micromol/L) or more", "After ischaemic stroke: ELAN supports an early start, within 48 hours for minor or moderate and day 6 to 7 for major stroke"]},
            ]},
            {"for": "Treatment of DVT or PE (and CVT after heparin, off-label)", "routes": [
                {"route": "Oral", "lines": ["10 mg twice daily for 7 days, then 5 mg twice daily", "Extended prevention after 6 months: 2.5 mg twice daily"]},
            ]},
            {"for": "VTE prophylaxis after hip or knee replacement", "routes": [
                {"route": "Oral", "lines": ["2.5 mg twice daily from 12 to 24 hours after surgery", "35 days for hip, 12 days for knee"]},
            ]},
        ],
        "paeds": [
            {"for": "Treatment of VTE after at least 5 days of parenteral anticoagulation", "routes": [
                {"route": "Oral, weight-banded (twice daily)", "lines": ["35 kg and over: 10 mg twice daily for 7 days, then 5 mg twice daily", "Under 35 kg: smaller weight-band doses using 0.15 mg capsules or 0.5 mg tablets for suspension", "Not for children under 2.6 kg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No change by CrCl alone outside the AF criteria", "Dialysis in AF: label dose, but trial evidence is lacking", "Children 2 years and over: avoid if eGFR below 30 mL/min/1.73 m2"],
        "hepatic": ["Child-Pugh A: no change", "Child-Pugh B: no dosing advice", "Child-Pugh C: not recommended"],
        "pregnancy": ["Not recommended; switch to LMWH"],
        "lactation": ["Breastfeeding is not recommended, because there are no human data"],
        "moa": "Directly and reversibly blocks free and clot-bound factor Xa, lowering thrombin generation without needing antithrombin.",
        "adverse": {
            "common": ["Bleeding: gums, nose, bruising, haematuria, heavy periods", "Children: headache, vomiting"],
            "serious": ["Major bleeding, including intracranial", "Spinal or epidural haematoma with neuraxial procedures (boxed)", "Stroke or thrombosis after early stopping (boxed)", "Hypersensitivity"],
        },
        "interactions": ["Strong combined CYP3A4 and P-gp inhibitors (ketoconazole, itraconazole, ritonavir): halve the dose or avoid", "Strong combined inducers (rifampicin, carbamazepine, phenytoin, St John's wort): avoid", "Enzyme-inducing antiseizure drugs make levels unreliable after stroke: choose another drug pairing", "Antiplatelets, NSAIDs, SSRIs: more bleeding"],
        "contra": ["Active pathological bleeding", "Severe hypersensitivity to apixaban"],
        "cautions": ["Mechanical valves and moderate to severe mitral stenosis: not studied, use warfarin", "Antiphospholipid syndrome (triple positive): avoid DOACs", "Neuraxial catheters: remove 24 hours after the last dose; next dose 5 hours after removal"],
        "boxed": ["Stopping early raises the risk of thrombotic events", "Spinal or epidural haematoma with neuraxial anaesthesia or spinal puncture"],
        "admin": ["With or without food", "Tablets may be crushed and given in water or via nasogastric tube", "Before surgery: stop 48 hours before moderate or high bleeding-risk procedures, 24 hours before low-risk", "Reversal: andexanet alfa where available, or 4-factor PCC 50 units/kg (Neurocritical Care Society 2016); charcoal if taken within 2 hours"],
        "monitor": ["Creatinine, age and weight at start and periodically", "Bleeding signs", "Apixaban-calibrated anti-Xa if urgent surgery or thrombolysis is considered"],
        "refs": ["r3a_eliquis", "frontera2016", "d05_elan", "p3_saposnik2024", "ismp_high", "pi"],
        "check": ["Apixaban for CVT is off-label; American Heart Association 2024 statement supports DOACs but evidence is mainly for dabigatran", "Neurosurgical procedures often need a longer stop than 48 hours by local protocol"],
    },

    "rivaroxaban": {
        "summary": "Direct oral factor Xa inhibitor taken once daily for most indications. The 15 and 20 mg tablets must be taken with food. Licensed for AF, VTE treatment and prevention, vascular disease with aspirin, and VTE in children.",
        "adult": [
            {"for": "Stroke prevention in non-valvular AF", "routes": [
                {"route": "Oral", "lines": ["20 mg once daily with the evening meal", "15 mg once daily if CrCl is 50 mL/min or less"]},
            ]},
            {"for": "Treatment of DVT or PE", "routes": [
                {"route": "Oral", "lines": ["15 mg twice daily with food for 21 days, then 20 mg once daily", "Extended prevention after 6 months: 10 mg once daily"]},
            ]},
            {"for": "VTE prophylaxis", "routes": [
                {"route": "Oral", "lines": ["10 mg once daily, starting 6 to 10 hours after hip or knee surgery (35 or 12 days)", "Acutely ill medical patients at low bleeding risk: 10 mg once daily for 31 to 39 days"]},
            ]},
            {"for": "Coronary or peripheral artery disease", "routes": [
                {"route": "Oral", "lines": ["2.5 mg twice daily with aspirin 75 to 100 mg daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Treatment of VTE (birth to under 18 years)", "routes": [
                {"route": "Oral, by weight, with food", "lines": ["2.6 to under 12 kg: suspension three times daily, 0.8 to 3 mg per dose by weight band", "12 to under 30 kg: 5 mg twice daily (suspension)", "30 to under 50 kg: 15 mg once daily", "50 kg and over: 20 mg once daily"]},
            ]},
            {"for": "Thromboprophylaxis after Fontan (2 years and over)", "routes": [
                {"route": "Oral", "lines": ["Weight-banded suspension doses; 50 kg and over 10 mg once daily"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["AF: 15 mg once daily at CrCl 50 mL/min or less", "VTE treatment and prophylaxis: avoid at CrCl below 15 mL/min; caution at 15 to 29", "Children 1 year and over: avoid if eGFR is below 50 mL/min/1.73 m2"],
        "hepatic": ["Avoid in Child-Pugh B or C or any liver disease with coagulopathy"],
        "pregnancy": ["Crosses the placenta; avoid and use LMWH"],
        "lactation": ["Present in breast milk; generally avoided"],
        "moa": "Directly blocks free and clot-bound factor Xa, reducing thrombin generation.",
        "adverse": {
            "common": ["Bleeding: nose, gums, bruising, heavy periods", "Back or abdominal pain, dizziness", "Children: cough, vomiting, gastroenteritis"],
            "serious": ["Major bleeding, including intracranial", "Spinal or epidural haematoma with neuraxial procedures (boxed)", "Thrombosis after early stopping (boxed)", "Liver injury (rare)"],
        },
        "interactions": ["Combined strong CYP3A4 and P-gp inhibitors (ketoconazole, ritonavir): avoid", "Combined inducers (rifampicin, carbamazepine, phenytoin, phenobarbital): avoid", "Antiplatelets, NSAIDs, SSRIs: more bleeding", "Dialysis does not remove it"],
        "contra": ["Active pathological bleeding", "Severe hypersensitivity to rivaroxaban"],
        "cautions": ["Mechanical valves: not recommended", "Triple-positive antiphospholipid syndrome: avoid", "Neuraxial catheters: remove at least 2 half-lives after the last dose; next dose 6 hours after removal"],
        "boxed": ["Stopping early raises the risk of thrombotic events", "Spinal or epidural haematoma with neuraxial anaesthesia or spinal puncture"],
        "admin": ["15 and 20 mg with food; 2.5 and 10 mg with or without food", "Tablets may be crushed into water or applesauce, or given via nasogastric tube followed by feed", "Before surgery: stop at least 24 hours before; neurosurgery usually needs longer", "Reversal: andexanet alfa where available, or 4-factor PCC 50 units/kg (Neurocritical Care Society 2016)"],
        "monitor": ["Creatinine clearance at start and periodically", "Liver function if symptoms", "Rivaroxaban-calibrated anti-Xa if urgent surgery or thrombolysis is considered"],
        "refs": ["r3a_xarelto", "frontera2016", "ismp_high", "pi"],
        "check": ["Neurosurgical stop intervals longer than 24 hours follow local protocol, not the label"],
    },

    "dabigatran": {
        "summary": "Oral direct thrombin inhibitor taken twice daily, mostly cleared by the kidneys and dialysable. It has a specific reversal agent, idarucizumab, and the best trial data among DOACs for cerebral venous thrombosis (RE-SPECT CVT).",
        "adult": [
            {"for": "Stroke prevention in non-valvular AF", "routes": [
                {"route": "Oral", "lines": ["150 mg twice daily if CrCl above 30 mL/min", "75 mg twice daily if CrCl 15 to 30 mL/min (US label)", "UK and India also use 110 mg twice daily for age 80 or over or high bleeding risk"]},
            ]},
            {"for": "Treatment of DVT, PE or cerebral venous thrombosis", "routes": [
                {"route": "Oral", "lines": ["150 mg twice daily after 5 to 10 days of parenteral anticoagulation", "No dose advice if CrCl is 30 mL/min or less"]},
            ]},
            {"for": "VTE prophylaxis after hip replacement", "routes": [
                {"route": "Oral", "lines": ["110 mg 1 to 4 hours after surgery, then 220 mg once daily for 28 to 35 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Treatment of VTE after parenteral anticoagulation", "routes": [
                {"route": "Oral capsules (8 to under 18 years), twice daily by weight", "lines": ["11 to under 16 kg: 75 mg", "16 to under 26 kg: 110 mg", "26 to under 41 kg: 150 mg", "41 to under 61 kg: 185 mg", "61 to under 81 kg: 220 mg", "81 kg and over: 260 mg"]},
                {"route": "Oral pellets (3 months to under 12 years)", "lines": ["Age and weight-banded doses from the pellet label"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["AF: CrCl 15 to 30 mL/min 75 mg twice daily; below 15 or dialysis: no advice", "VTE: no advice at CrCl 30 or less", "With P-gp inhibitors: avoid at CrCl below 30 (AF) or below 50 (VTE)", "Children: avoid if eGFR below 50 mL/min/1.73 m2"],
        "hepatic": ["No label dose rule; avoid in severe liver disease with coagulopathy"],
        "pregnancy": ["Not recommended; use LMWH"],
        "lactation": ["Breastfeeding not recommended"],
        "moa": "A prodrug converted to dabigatran, which binds the active site of free and clot-bound thrombin and blocks fibrin formation and thrombin-induced platelet activation.",
        "adverse": {
            "common": ["Gastrointestinal: dyspepsia, gastritis-like pain, nausea (about a third of patients)", "Bleeding: nose, gums, bruising"],
            "serious": ["Major bleeding, more gastrointestinal bleeding than warfarin", "Intracranial haemorrhage (less than warfarin)", "Spinal or epidural haematoma (boxed)", "Thrombosis after early stopping (boxed)"],
        },
        "interactions": ["P-gp inducers (rifampicin, carbamazepine, phenytoin, St John's wort): avoid", "P-gp inhibitors (dronedarone, ketoconazole, verapamil): raise levels; dose by kidney function", "Antiplatelets, NSAIDs, SSRIs: more bleeding", "Raises aPTT and thrombin time; a normal thrombin time excludes significant drug"],
        "contra": ["Active pathological bleeding", "Mechanical heart valve", "Serious hypersensitivity to dabigatran"],
        "cautions": ["Age over 75 and kidney impairment: more bleeding", "Dyspepsia or prior GI bleeding", "Interval before neuraxial procedures is not established in the label"],
        "boxed": ["Stopping early raises the risk of thrombotic events", "Spinal or epidural haematoma with neuraxial anaesthesia or spinal puncture"],
        "admin": ["Swallow capsules whole with water; never open, chew or crush (raises exposure)", "Keep in the original pack to protect from moisture", "Before surgery: stop 1 to 2 days before at CrCl 50 or more, 3 to 5 days before if lower; longer for neurosurgery", "Reversal: idarucizumab 5 g IV; haemodialysis removes about half in 4 hours"],
        "monitor": ["Creatinine clearance before starting and at least yearly, more often in older patients", "Thrombin time or dilute thrombin time before urgent surgery or thrombolysis", "GI symptoms and bleeding"],
        "refs": ["r3a_pradaxa", "frontera2016", "reverse_ad", "p3_saposnik2024", "ismp_high", "pi"],
        "check": ["The 110 mg twice-daily AF dose is from the UK SmPC and Indian labelling, not the US label"],
    },

    "potassium-chloride": {
        "summary": "Potassium salt used to treat and prevent hypokalaemia, common in neuro ICU patients on mannitol, diuretics, steroids or insulin. Concentrated IV potassium is a high-alert medicine: always diluted, rate-limited and never given as a push.",
        "adult": [
            {"for": "Hypokalaemia, oral", "routes": [
                {"route": "Oral (tablets or syrup)", "lines": ["Treatment: 40 to 100 mmol per day in divided doses, no more than 20 mmol per dose", "Prevention: 20 mmol per day", "Take with food and a full glass of water"]},
            ]},
            {"for": "Hypokalaemia, IV", "routes": [
                {"route": "IV infusion, peripheral", "lines": ["Usually up to 10 mmol/h at no more than 40 mmol/L", "Serum potassium below 2.5 mmol/L: up to 20 mmol/h (0.3 mmol/kg/h); daily total up to 2 to 3 mmol/kg", "Serum potassium below 2 mmol/L with ECG changes: up to 40 mmol/h only with continuous ECG monitoring"]},
                {"route": "IV infusion, central line", "lines": ["Concentrated premixed bags (40 mmol in 100 mL) only through a central line", "Use infusion pumps for all IV potassium"]},
            ]},
            {"for": "DKA", "routes": [
                {"route": "IV", "lines": ["Potassium below 3.5 mmol/L: replace at 10 mmol/h and delay insulin", "3.5 to 5 mmol/L: add 20 to 30 mmol per litre of fluid to keep 4 to 5 mmol/L"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypokalaemia", "routes": [
                {"route": "IV infusion", "lines": ["Dilute to 20 to 40 mmol/L", "Symptomatic hypokalaemia: UK SmPC allows up to 1 mmol/kg/h, maximum 20 mmol/h, with ECG monitoring", "Maintenance and nutrition: no more than 3 mmol/kg/day after the first month"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Use with great care; potassium accumulates in kidney failure", "Severe kidney impairment or dialysis: manage with nephrology and frequent levels"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Correcting a low potassium is safe and needed in pregnancy"],
        "lactation": ["Compatible; normal doses do not change breast milk potassium"],
        "moa": "Replaces potassium, the main intracellular cation, restoring the resting membrane potential of nerve, muscle and heart cells.",
        "adverse": {
            "common": ["Gastrointestinal (oral): nausea, vomiting, abdominal discomfort, diarrhoea", "Local (IV): pain and phlebitis at the infusion site", "Metabolic: hyperchloraemic acidosis with large volumes"],
            "serious": ["Hyperkalaemia with arrhythmia or cardiac arrest from fast or concentrated infusion", "Extravasation injury", "Oral solid forms: GI ulceration or stricture"],
        },
        "interactions": ["Potassium-sparing diuretics, ACE inhibitors, ARBs: hyperkalaemia", "Heparin, ciclosporin, tacrolimus, NSAIDs: hyperkalaemia", "Suxamethonium: severe hyperkalaemia", "Digoxin: low potassium worsens toxicity, high potassium reduces effect", "Anticholinergics: slower GI transit raises ulcer risk with solid oral forms"],
        "contra": ["Hyperkalaemia", "Hyperchloraemia", "Solid oral forms with amiloride or triamterene, or with delayed GI transit"],
        "cautions": ["Kidney impairment, adrenal insufficiency, heart disease", "Correct magnesium too or potassium will not hold", "Rhabdomyolysis, burns, acidosis: shifts can raise potassium suddenly"],
        "boxed": [],
        "admin": ["Never give concentrate undiluted or as an IV push", "Use premixed bags where available; if adding to a bag, invert and mix thoroughly before hanging", "Indian 15% ampoules hold 20 mmol in 10 mL (2 mmol/mL); store concentrate away from other diluents", "Prefer oral replacement when the gut works and potassium is above 2.5 mmol/L"],
        "monitor": ["Serum potassium 2 to 4 hours after IV replacement, sooner with fast rates", "Continuous ECG for rates above 10 mmol/h", "Magnesium, kidney function and urine output", "Infusion site"],
        "refs": ["el_kcl_premix", "el_kcl_uk", "el_kcl_oral", "d05_hhs2024", "el_nice_refeed", "ismp_high", "pi"],
        "check": ["Many paediatric units use lower IV rates (around 0.2 to 0.5 mmol/kg/h) than the SmPC maximum; follow the local paediatric protocol", "The 2 to 4 hour recheck interval is general teaching"],
    },

    "phosphate": {
        "summary": "IV or oral phosphate to correct hypophosphataemia, which causes weakness, failure to wean from the ventilator, confusion and seizures. Common in refeeding, DKA recovery, alcohol use and prolonged ICU stays.",
        "adult": [
            {"for": "Hypophosphataemia, IV (dose by serum phosphorus)", "routes": [
                {"route": "IV infusion (potassium or sodium phosphate)", "lines": ["0.58 mmol/L (1.8 mg/dL) to normal: 0.16 to 0.31 mmol/kg", "0.32 to 0.55 mmol/L (1 to 1.7 mg/dL): 0.32 to 0.43 mmol/kg", "Below 0.32 mmol/L (below 1 mg/dL): 0.44 to 0.64 mmol/kg", "Maximum single dose 45 mmol phosphorus", "Peripheral line up to 6.8 mmol/h; central up to 15 mmol/h"]},
            ]},
            {"for": "Refeeding syndrome, high risk", "routes": [
                {"route": "IV or oral", "lines": ["Likely need 0.3 to 0.6 mmol/kg/day unless levels are already high (NICE)"]},
            ]},
            {"for": "Parenteral nutrition", "routes": [
                {"route": "IV", "lines": ["20 to 40 mmol/day phosphorus, adjusted to levels and enteral intake"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypophosphataemia", "routes": [
                {"route": "IV infusion", "lines": ["Same mmol/kg bands as adults, maximum 45 mmol", "Under 12 years: dilute to no more than 0.27 mmol per 10 mL peripherally, 0.55 mmol per 10 mL centrally", "ECG monitoring if potassium runs above 0.5 mmol/kg/h in children under 20 kg"]},
            ]},
            {"for": "Parenteral nutrition", "routes": [
                {"route": "IV", "lines": ["Under 12 months: 2 mmol/kg/day", "1 to under 12 years: 1 mmol/kg/day, up to 40 mmol/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["eGFR 30 to 59: start at the low end and monitor closely", "eGFR below 30 or end-stage kidney disease: potassium phosphate contraindicated; use sodium phosphate with great care"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Replacing a deficit is not expected to harm the fetus"],
        "lactation": ["Compatible; phosphorus and potassium are normal milk components"],
        "moa": "Restores phosphate, which is needed for ATP, 2,3-DPG and cell membranes. Low phosphate impairs muscle (including the diaphragm), red cell oxygen release and neurological function.",
        "adverse": {
            "common": ["Electrolytes: hyperphosphataemia, hypocalcaemia, hypomagnesaemia", "Potassium salt: hyperkalaemia", "Sodium salt: sodium and fluid load", "Oral: diarrhoea, abdominal pain"],
            "serious": ["Arrhythmia and cardiac arrest with rapid or undiluted infusion or single doses of 50 mmol or more", "Symptomatic hypocalcaemia and tetany", "Metastatic calcification and acute phosphate nephropathy", "Pulmonary emboli from calcium phosphate precipitates"],
        },
        "interactions": ["Calcium-containing fluids: precipitate in the same line", "Potassium-raising drugs (ACE inhibitors, spironolactone): hyperkalaemia with potassium phosphate", "Antacids with aluminium, calcium or magnesium: bind oral phosphate"],
        "contra": ["Hyperphosphataemia", "Hypercalcaemia or significant hypocalcaemia", "Hyperkalaemia (potassium salt)", "Hypernatraemia (sodium salt)", "Severe kidney impairment (potassium salt)"],
        "cautions": ["Correct calcium before giving phosphate", "Use sodium phosphate if serum potassium is 4 mmol/L or more", "Aluminium content: watch in kidney failure and preterm infants"],
        "boxed": [],
        "admin": ["Always dilute; never give undiluted or as a push", "Infuse over at least 4 to 6 hours for usual doses", "Prefer oral or enteral phosphate for mild deficits when the gut works", "IV potassium phosphate is not stocked in every Indian hospital; check local salts and their mmol content"],
        "monitor": ["Phosphate, calcium, potassium and magnesium 6 to 12 hours after each dose", "ECG with fast potassium-containing infusions", "Kidney function"],
        "refs": ["el_kphos", "el_naphos", "el_nice_refeed", "d05_hhs2024", "pi"],
        "check": ["The 6 to 12 hour recheck and 4 to 6 hour infusion duration are general teaching", "Availability of IV phosphate salts in India varies; confirm the local product"],
    },

    "magnesium-sulfate": {
        "summary": "First-line drug to prevent and treat eclamptic seizures, ahead of antiseizure medicines. Also replaces low magnesium and treats torsades de pointes. Routine IV magnesium to prevent delayed ischaemia after aneurysmal SAH is not recommended.",
        "adult": [
            {"for": "Severe pre-eclampsia and eclampsia", "routes": [
                {"route": "IV and IM (Pritchard regimen, used widely in India)", "lines": ["Loading: 4 g IV over 5 to 20 minutes plus 5 g deep IM into each buttock (10 g)", "Maintenance: 5 g IM into alternate buttocks every 4 hours for 24 hours after delivery or the last fit"]},
                {"route": "IV only (Zuspan regimen)", "lines": ["4 g IV over 5 to 20 minutes, then 1 g/h by infusion for 24 hours", "Recurrent fit: further 2 g IV over 5 minutes"]},
            ]},
            {"for": "Hypomagnesaemia", "routes": [
                {"route": "IM or IV", "lines": ["Mild: 1 g (4 mmol) IM every 6 hours for 4 doses", "Severe: 5 g (about 20 mmol) in 1 L of fluid over 3 hours", "Up to 40 g over 5 days by slow infusion for large deficits"]},
            ]},
            {"for": "Torsades de pointes", "routes": [
                {"route": "IV", "lines": ["2 g over 1 to 2 minutes, repeated after 5 to 10 minutes if needed"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "The cited labels give no paediatric doses. Resuscitation guidelines use 25 to 50 mg/kg IV (maximum 2 g) for torsades and severe asthma; follow the local paediatric protocol.",
        "renal": ["Reduce dose and monitor levels in any kidney impairment", "Eclampsia with severe kidney impairment: maximum 20 g per 48 hours", "Contraindicated in severe kidney failure for replacement"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Used in eclampsia because benefit is clear", "Continuous use beyond 5 to 7 days linked to fetal hypocalcaemia and bone demineralisation"],
        "lactation": ["Milk magnesium rises only briefly after intrapartum use; compatible"],
        "moa": "Blocks calcium entry at NMDA receptors and calcium channels, raising the seizure threshold and relaxing smooth muscle. It stabilises cardiac membranes, which suppresses torsades.",
        "adverse": {
            "common": ["Vascular: flushing, warmth, sweating", "Cardiovascular: mild hypotension", "Local: pain at IM site and burning at the IV site", "Nausea, drowsiness"],
            "serious": ["Magnesium toxicity: loss of tendon reflexes, then respiratory depression, heart block and cardiac arrest", "Hypocalcaemia", "Neonatal hypotonia and respiratory depression after maternal use near delivery"],
        },
        "interactions": ["Non-depolarising neuromuscular blockers: prolonged block", "Nifedipine and other calcium channel blockers: hypotension and muscle weakness", "Aminoglycosides: added neuromuscular block", "Opioids, barbiturates, sedatives: respiratory depression"],
        "contra": ["Heart block or myocardial damage", "Severe kidney failure (replacement use)", "Myasthenia gravis (can precipitate crisis)"],
        "cautions": ["Kidney impairment", "Neuromuscular disease", "Avoid giving within 2 hours of delivery where possible; monitor fetal heart rate"],
        "boxed": [],
        "admin": ["Dilute 50% to 20% or less for IV use", "IV rate usually no faster than 150 mg/min except in eclampsia", "IM 50% may be given undiluted in adults (deep gluteal, often with lidocaine); dilute to 20% for children", "Keep calcium gluconate 10% at the bedside"],
        "monitor": ["Before each dose in eclampsia: patellar reflex present, respiratory rate at least 16 per minute, urine output at least 30 mL/h over 4 hours (WHO)", "Serum magnesium in kidney impairment or long infusions", "Fetal heart rate", "Toxicity: stop and give calcium gluconate 1 g IV"],
        "refs": ["el_mgso4", "d05_mgso4_uk", "d05_who_pe2011", "el_merck_tdp", "aha_sah", "ismp_high", "pi"],
        "check": ["Paediatric 25 to 50 mg/kg dosing is from resuscitation teaching, not the cited labels", "Myasthenia gravis as a contraindication is general teaching; it is not listed in the cited labels", "Monitoring thresholds (reflexes, respiratory rate, urine output) should be matched to the national obstetric protocol in use"],
    },

    "calcium-gluconate": {
        "summary": "IV calcium salt used to protect the heart in severe hyperkalaemia, to treat symptomatic hypocalcaemia (tetany, seizures, laryngospasm), and as the antidote for magnesium toxicity and calcium channel blocker poisoning.",
        "adult": [
            {"for": "Hyperkalaemia with ECG changes", "routes": [
                {"route": "IV", "lines": ["30 mL of 10% (6.8 mmol) over 10 minutes", "Repeat after 5 to 10 minutes if ECG changes persist", "Does not lower potassium; start insulin-glucose too"]},
            ]},
            {"for": "Acute symptomatic hypocalcaemia", "routes": [
                {"route": "IV", "lines": ["10 to 20 mL of 10% (2.25 to 4.5 mmol) slowly, no faster than 2 mL/min", "Then infusion adjusted to serum calcium (US label 5.4 to 21.5 mg/kg/h)"]},
            ]},
            {"for": "Magnesium toxicity", "routes": [
                {"route": "IV", "lines": ["10 mL of 10% (1 g) over 10 minutes"]},
            ]},
            {"for": "Calcium channel blocker poisoning", "routes": [
                {"route": "IV", "lines": ["3 to 6 g (30 to 60 mL of 10%) every 10 to 20 minutes, or infusion 0.06 to 0.12 g/kg/h (expert consensus)"]},
            ]},
        ],
        "paeds": [
            {"for": "Hyperkalaemia or cardiac arrest", "routes": [
                {"route": "IV", "lines": ["0.5 mL/kg of 10% (0.11 mmol/kg) over 5 to 10 minutes", "Children 20 kg or more: maximum 20 mL per dose"]},
            ]},
            {"for": "Acute symptomatic hypocalcaemia", "routes": [
                {"route": "IV", "lines": ["Age-banded initial doses in the UK SmPC, roughly 0.1 to 0.9 mL/kg of 10%", "Severe neonatal or infant symptoms may need up to 2 mL/kg", "Repeat by measured calcium; no IM use in children"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Start at the low end and check calcium every 4 hours", "Watch calcium-phosphate balance in chronic kidney disease"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Crosses the placenta; use when the maternal condition needs it with calcium monitoring"],
        "lactation": ["Calcium passes into milk; usual therapeutic use is compatible"],
        "moa": "Raises ionised calcium, which restores the threshold potential of heart and nerve cells. This counters the membrane effects of high potassium or magnesium without changing their levels.",
        "adverse": {
            "common": ["Vascular: flushing, warmth, hypotension with fast injection", "Cardiac: bradycardia", "Gastrointestinal: nausea, chalky taste", "Local: burning at the injection site"],
            "serious": ["Arrhythmia and cardiac arrest with rapid injection, especially on digoxin", "Extravasation: calcinosis cutis and tissue necrosis", "Fatal ceftriaxone-calcium precipitates in neonates", "Hypercalcaemia"],
        },
        "interactions": ["Digoxin: arrhythmia; give slowly with ECG only if essential", "Ceftriaxone: do not give together in neonates; flush lines between in older patients", "Sodium bicarbonate and phosphate: precipitate in the same line", "Calcium channel blockers: calcium reduces their effect", "Thiazides: hypercalcaemia"],
        "contra": ["Hypercalcaemia", "Hypercalciuria", "Neonates receiving ceftriaxone", "Digoxin therapy, unless IV calcium is essential"],
        "cautions": ["Kidney impairment and sarcoidosis", "Use a large, free-flowing vein; avoid small hand veins and scalp veins", "Calcium chloride 10% has about three times more calcium per mL: confirm which salt is meant"],
        "boxed": [],
        "admin": ["10% calcium gluconate holds 2.25 mmol calcium in 10 mL", "Slow IV injection; dilute in sodium chloride 0.9% or glucose 5% for infusion", "Not IM in children; IV is preferred in adults too", "Separate line or flush before and after bicarbonate or phosphate"],
        "monitor": ["Continuous ECG during bolus doses", "Ionised or corrected calcium every 4 to 6 hours during infusion", "Magnesium and phosphate", "Infusion site for extravasation"],
        "refs": ["el_cagluc_uk", "el_cagluc_us", "el_ukka_k", "el_stonge_ccb", "pi"],
        "check": ["The 1 g dose for magnesium toxicity follows obstetric practice and is not stated as such in the cited labels"],
    },

    "sodium-bicarbonate": {
        "summary": "Hypertonic alkalinising agent used for sodium channel blocker (tricyclic) poisoning with wide QRS, urinary alkalinisation in salicylate poisoning, and selected severe metabolic acidosis or hyperkalaemic cardiac arrest. Not routine for hyperkalaemia or DKA.",
        "adult": [
            {"for": "Tricyclic or other sodium channel blocker poisoning with QRS above 120 ms, seizures or arrhythmia", "routes": [
                {"route": "IV bolus (8.4%)", "lines": ["1 to 2 mmol/kg, repeated every 5 minutes to narrow the QRS", "Aim for arterial pH 7.45 to 7.55; maximum about 6 mmol/kg"]},
            ]},
            {"for": "Salicylate poisoning", "routes": [
                {"route": "IV", "lines": ["1 mmol/kg bolus, then 25 to 50 mmol/h", "Target urine pH above 7.5 and keep potassium above 3.0 mmol/L"]},
            ]},
            {"for": "Severe metabolic acidosis", "routes": [
                {"route": "IV infusion", "lines": ["2 to 5 mmol/kg over 4 to 8 hours, stepwise", "Aim for total CO2 about 20 mmol/L at 24 hours; do not fully correct", "DKA: consider only if pH is below 7.0"]},
            ]},
            {"for": "Cardiac arrest with hyperkalaemia or known severe acidosis", "routes": [
                {"route": "IV", "lines": ["50 to 100 mmol (50 to 100 mL of 8.4%), guided by blood gases"]},
            ]},
        ],
        "paeds": [
            {"for": "Poisoning or severe acidosis", "routes": [
                {"route": "IV", "lines": ["Same mmol/kg doses as adults", "Under 2 years: use 4.2% and give slowly", "Usual limit 8 mmol/kg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Large sodium load: use with care in kidney failure and fluid overload"],
        "hepatic": ["No dose change; watch sodium and fluid in cirrhosis with ascites"],
        "pregnancy": ["Use only when clearly needed"],
        "lactation": ["No data; unlikely to affect the infant"],
        "moa": "Supplies bicarbonate, which buffers hydrogen ions and raises pH. The sodium load and alkalosis reverse sodium channel blockade in tricyclic poisoning, and urine alkalinisation traps salicylate for excretion.",
        "adverse": {
            "common": ["Electrolytes: hypokalaemia, hypernatraemia", "Metabolic alkalosis: twitching, tetany", "Local: phlebitis"],
            "serious": ["Fluid overload and pulmonary oedema", "Hypocalcaemia and tetany", "Extravasation: tissue necrosis", "Paradoxical CSF acidosis and fall in ionised calcium; rapid hypertonic doses in neonates linked to intracranial bleeding"],
        },
        "interactions": ["Calcium salts: precipitate in the same line", "Catecholamines (adrenaline, noradrenaline, dobutamine): inactivated in the same line", "Alkaline urine increases excretion of salicylate, phenobarbital and lithium", "Alkaline urine slows excretion of amphetamines and quinidine"],
        "contra": ["Chloride loss from vomiting or gastric suction", "Diuretic-induced hypochloraemic alkalosis"],
        "cautions": ["Existing metabolic or respiratory alkalosis", "Hypocalcaemia: alkalosis can trigger tetany; correct calcium", "Heart failure, oedema, hypernatraemia", "Ventilation must clear the extra CO2", "Raised ICP: the sodium load may help but rapid alkalosis can worsen cerebral vasoconstriction"],
        "boxed": [],
        "admin": ["8.4% holds 1 mmol/mL; Indian 7.5% ampoules hold about 0.9 mmol/mL: check the strength", "Large vein or central line; flush before and after other drugs", "Not with calcium or catecholamines in the same line"],
        "monitor": ["Arterial or venous gas every 1 to 2 hours during boluses", "Sodium, potassium and ionised calcium", "ECG (QRS width) in poisoning", "Urine pH in salicylate poisoning"],
        "refs": ["el_bicarb", "el_qpic_bicarb", "el_ukka_k", "d05_hhs2024", "pi"],
        "check": ["Paediatric poisoning doses matching adult mmol/kg are from poisons-centre teaching", "The pH target of 7.45 to 7.55 in tricyclic poisoning is toxicology teaching", "The comment on raised ICP is general teaching, not from a label or guideline"],
    },

    "tolvaptan": {
        "summary": "Oral vasopressin V2 receptor antagonist that causes free water loss and raises serum sodium. Used for euvolaemic or hypervolaemic hyponatraemia such as SIADH, started in hospital. Not for cerebral salt wasting, hypovolaemia or severe symptomatic hyponatraemia.",
        "adult": [
            {"for": "Euvolaemic or hypervolaemic hyponatraemia (SIADH, heart failure)", "routes": [
                {"route": "Oral", "lines": ["15 mg once daily, started in hospital", "After at least 24 hours increase to 30 mg, then up to 60 mg once daily by sodium response", "Do not fluid restrict in the first 24 hours; let the patient drink to thirst", "Maximum 30 days of treatment"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": ["It is contraindicated in anuria", "Little effect at CrCl below 10 mL/min (not studied)"],
        "hepatic": ["Avoid in underlying liver disease, including cirrhosis (liver injury risk)"],
        "pregnancy": ["Human data lacking; avoid"],
        "lactation": ["It is not recommended"],
        "moa": "Blocks vasopressin at V2 receptors in the collecting duct so aquaporin channels are not inserted. Free water is lost (aquaresis) without much sodium loss.",
        "adverse": {
            "common": ["Thirst and dry mouth", "Polyuria and frequent urination", "Weakness, constipation", "Hyperglycaemia"],
            "serious": ["Osmotic demyelination from too-rapid sodium correction (boxed)", "Liver injury, including failure, with longer use", "Dehydration and hypovolaemia", "Hyperkalaemia"],
        },
        "interactions": ["Strong CYP3A inhibitors (ketoconazole, clarithromycin, ritonavir): contraindicated", "Moderate CYP3A inhibitors and grapefruit juice: avoid", "CYP3A inducers (rifampicin, phenytoin, carbamazepine): reduce effect", "P-gp substrates (digoxin): levels rise", "Hypertonic saline: avoid together; risk of overcorrection"],
        "contra": ["Urgent need to raise sodium for serious neurological symptoms", "Hypovolaemic hyponatraemia, including cerebral salt wasting", "Unable to sense or respond to thirst", "Anuria", "Strong CYP3A inhibitors"],
        "cautions": ["After SAH or neurosurgery, exclude hypovolaemia and salt wasting first; AHA aSAH guideline targets euvolaemia", "Malnutrition, alcohol use and liver disease: correct more slowly", "Patients who cannot drink freely"],
        "boxed": ["Start or restart only in hospital with close sodium monitoring; too-rapid correction can cause osmotic demyelination", "Not for autosomal dominant polycystic kidney disease outside its own programme (US Samsca label)"],
        "admin": ["Same time each day, with or without food", "Keep water at the bedside", "Correction limits: no more than 10 mmol/L in the first 24 hours and 8 mmol/L in each following 24 hours", "Available in India as 15 mg and 30 mg tablets"],
        "monitor": ["Serum sodium at 6 and 12 hours, then daily, more often early", "Volume status and fluid balance", "Liver tests before and during treatment; stop if they rise"],
        "refs": ["el_samsca", "hypona", "aha_sah", "pi"],
        "check": ["Sodium check times at 6 and 12 hours are general teaching; the label says frequent monitoring", "Indian tablet strengths should be confirmed locally"],
    },

    "sodium-chloride-oral": {
        "summary": "Oral salt tablets used to replace sodium in salt depletion and to support serum sodium in SIADH (with fluid restriction or loop diuretic) and cerebral salt wasting (with fluids or fludrocortisone).",
        "adult": [
            {"for": "Sodium chloride deficiency and salt wasting", "routes": [
                {"route": "Oral (600 mg tablets, about 10 mmol sodium each)", "lines": ["Prevention: 2.4 to 4.8 g (40 to 80 mmol sodium) per day in divided doses", "Severe depletion or renal salt wasting: up to 12 g (about 200 mmol) per day, with enough fluid"]},
            ]},
            {"for": "SIADH (second line)", "routes": [
                {"route": "Oral", "lines": ["European guideline: oral salt with a low-dose loop diuretic as a second-line option", "Dose by unit protocol and serum sodium"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric dose in the cited SmPC; doses are weight-based by specialist and unit protocol.",
        "renal": ["Use with care; sodium and fluid retention in kidney failure"],
        "hepatic": ["Avoid in cirrhosis with ascites unless there is clear salt depletion"],
        "pregnancy": ["No specific risk when replacing a deficit"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "Adds solute and sodium. In SIADH the extra solute raises urine output of free water; in salt wasting it replaces sodium lost in urine.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, abdominal cramps", "Thirst", "Ankle swelling"],
            "serious": ["Fluid overload and pulmonary oedema in heart or kidney failure", "Hypernatraemia", "Overcorrection of chronic hyponatraemia with osmotic demyelination"],
        },
        "interactions": ["Lithium: high salt intake lowers lithium levels", "Corticosteroids and fludrocortisone: added sodium and fluid retention", "Loop diuretics: used together in SIADH to increase free water loss"],
        "contra": ["Oedema, heart failure or other states where sodium retention is harmful", "Primary or secondary aldosteronism", "Hypernatraemia"],
        "cautions": ["Hypertension", "Distinguish SIADH from cerebral salt wasting before choosing fluid restriction", "Keep within correction limits"],
        "boxed": [],
        "admin": ["Swallow slow-release tablets whole with about 70 mL water each", "Indian plain salt tablets and capsules vary in strength: calculate mmol of sodium per tablet (1 g sodium chloride is about 17 mmol)", "Spread doses through the day with meals"],
        "monitor": ["Serum sodium daily in hospital, more often early", "Fluid balance, weight and blood pressure", "Watch for oedema"],
        "refs": ["el_slow_na", "hypona", "aha_sah", "pi"],
        "check": ["No label or guideline gives a specific oral salt dose for SIADH or cerebral salt wasting"],
    },

    "furosemide": {
        "summary": "Potent loop diuretic used for fluid overload, pulmonary oedema and hyperkalaemia, and as an adjunct with oral salt in SIADH. Not a recommended treatment for raised ICP, and volume depletion after SAH is harmful.",
        "adult": [
            {"for": "Oedema and fluid overload", "routes": [
                {"route": "IV or IM", "lines": ["20 to 40 mg as a single dose, IV over 1 to 2 minutes", "Increase by 20 mg no sooner than 2 hours after the previous dose", "High-dose infusion no faster than 4 mg/min"]},
                {"route": "Oral", "lines": ["20 to 80 mg once daily, increased by 20 to 40 mg every 6 to 8 hours as needed", "Up to 600 mg/day in severe oedema"]},
            ]},
            {"for": "Acute pulmonary oedema", "routes": [
                {"route": "IV", "lines": ["40 mg over 1 to 2 minutes; 80 mg if no response within 1 hour"]},
            ]},
            {"for": "Hypertension", "routes": [
                {"route": "Oral", "lines": ["40 mg twice daily initially"]},
            ]},
        ],
        "paeds": [
            {"for": "Oedema", "routes": [
                {"route": "IV or IM", "lines": ["1 mg/kg slowly; increase by 1 mg/kg no sooner than 2 hours later", "No more than 6 mg/kg per dose", "Preterm infants: no more than 1 mg/kg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Higher doses needed in kidney impairment; stop if oliguria and azotaemia worsen", "Higher ototoxicity risk in severe kidney failure: give slowly"],
        "hepatic": ["Cirrhosis with ascites: start low in hospital; sudden fluid shifts can trigger encephalopathy"],
        "pregnancy": ["No proven fetal harm but can reduce placental perfusion; use only when needed"],
        "lactation": ["Passes into milk and may suppress milk supply"],
        "moa": "Blocks the Na-K-2Cl cotransporter in the thick ascending loop of Henle, causing a large sodium, chloride and water diuresis with potassium, magnesium and calcium loss.",
        "adverse": {
            "common": ["Fluid and electrolytes: hypokalaemia, hyponatraemia, hypomagnesaemia, dehydration", "Cardiovascular: postural hypotension", "Metabolic: hyperuricaemia, hyperglycaemia", "Dizziness, headache"],
            "serious": ["Ototoxicity: tinnitus and deafness with fast IV doses or kidney failure", "Severe hypovolaemia and acute kidney injury", "Pancreatitis, interstitial nephritis", "Stevens-Johnson syndrome and other severe skin reactions", "Agranulocytosis and other blood dyscrasias"],
        },
        "interactions": ["Aminoglycosides, cisplatin, vancomycin: more ototoxicity and nephrotoxicity", "Lithium: toxicity from reduced clearance", "NSAIDs: weaker diuresis and kidney injury", "Digoxin: hypokalaemia raises toxicity", "ACE inhibitors and ARBs: first-dose hypotension and kidney injury", "Phenytoin reduces its effect"],
        "contra": ["Anuria", "Hypersensitivity to furosemide"],
        "cautions": ["Sulfonamide allergy", "Hypovolaemia; after SAH keep the patient euvolaemic", "Gout, diabetes, prostatic obstruction", "Hepatic coma"],
        "boxed": [],
        "admin": ["IV over 1 to 2 minutes; infusions no faster than 4 mg/min", "Precipitates in acidic fluids: dilute in sodium chloride 0.9% or Hartmann's", "Do not mix with labetalol, ciprofloxacin or milrinone", "Morning dosing for oral use to avoid night-time diuresis"],
        "monitor": ["Urine output, fluid balance and weight", "Sodium, potassium, magnesium and creatinine daily in hospital", "Blood pressure, including postural", "Hearing with high doses"],
        "refs": ["el_furo_iv", "el_furo_oral", "el_ukka_k", "hypona", "aha_sah", "ismp_lasa", "pi"],
        "check": ["Use in raised ICP is not supported by the guidelines cited; any such use is local practice"],
    },

    "insulin-regular": {
        "summary": "Short-acting human insulin given IV by infusion in ICU hyperglycaemia and DKA, SC before meals, and IV with glucose for hyperkalaemia. In the neuro ICU, aim for 140 to 180 mg/dL and avoid hypoglycaemia.",
        "adult": [
            {"for": "ICU hyperglycaemia (including stroke, TBI, SAH)", "routes": [
                {"route": "IV infusion (1 unit/mL in sodium chloride 0.9%)", "lines": ["Start for persistent glucose of 180 mg/dL (10 mmol/L) or more", "Target 140 to 180 mg/dL (7.8 to 10 mmol/L) using a validated protocol", "Avoid targets below 110 mg/dL (NICE-SUGAR harm)"]},
            ]},
            {"for": "Diabetic ketoacidosis", "routes": [
                {"route": "IV infusion", "lines": ["Fixed rate 0.1 units/kg/h after fluids are started", "Hold insulin until potassium is above 3.5 mmol/L", "When glucose falls below 250 mg/dL (13.9 mmol/L), add 5 to 10% glucose and reduce to 0.05 units/kg/h", "Overlap SC basal insulin by 1 to 2 hours before stopping the infusion"]},
            ]},
            {"for": "Hyperkalaemia (potassium 6.5 mmol/L or more, or ECG changes)", "routes": [
                {"route": "IV", "lines": ["10 units with 25 g glucose over 15 minutes", "If baseline glucose is below 126 mg/dL (7 mmol/L), follow with 10% glucose 50 mL/h for 5 hours"]},
            ]},
            {"for": "Calcium channel or beta blocker poisoning (expert consensus)", "routes": [
                {"route": "IV", "lines": ["1 unit/kg bolus, then 1 unit/kg/h, titrated upwards, with glucose and potassium support"]},
            ]},
        ],
        "paeds": [
            {"for": "Diabetic ketoacidosis", "routes": [
                {"route": "IV infusion", "lines": ["0.05 to 0.1 units/kg/h, started at least 1 hour after IV fluids begin", "No insulin bolus", "Add glucose when blood glucose falls to about 250 to 300 mg/dL"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Less insulin is cleared; lower doses and closer glucose checks"],
        "hepatic": ["Less gluconeogenesis and insulin clearance; higher hypoglycaemia risk"],
        "pregnancy": ["Insulin is the preferred glucose-lowering treatment in pregnancy"],
        "lactation": ["Compatible; needs often fall after delivery"],
        "moa": "Binds insulin receptors to move glucose and potassium into cells, stop hepatic glucose output and suppress lipolysis and ketone formation.",
        "adverse": {
            "common": ["Metabolic: hypoglycaemia, hypokalaemia", "Local: lipodystrophy and site reactions with SC use", "Weight gain, oedema"],
            "serious": ["Severe hypoglycaemia with seizures, coma or brain injury", "Severe hypokalaemia with arrhythmia during IV therapy", "Anaphylaxis (rare)", "Cerebral oedema in children with DKA (linked to fluids and treatment)"],
        },
        "interactions": ["Corticosteroids, adrenaline, thiazides: raise glucose", "Beta blockers: mask hypoglycaemia", "Sulfonylureas, alcohol, quinolones: more hypoglycaemia", "Dextrose-containing feeds: stopping feeds on an infusion causes hypoglycaemia"],
        "contra": ["Hypoglycaemia", "Hypersensitivity to the product"],
        "cautions": ["Kidney or liver impairment", "Enteral or parenteral feeds interrupted", "Brain-injured patients tolerate hypoglycaemia poorly"],
        "boxed": [],
        "admin": ["Prescribe in units, never mL; write units in full", "India sells U-40 and U-100 vials: match the syringe to the strength", "Prime IV tubing with the infusion to saturate binding", "SC 30 minutes before meals"],
        "monitor": ["Capillary glucose hourly on IV infusion, every 2 hours when stable", "Potassium every 2 to 4 hours in DKA and on infusion", "Ketones and venous gas in DKA", "Feeds and steroid timing"],
        "refs": ["el_humulin", "el_ada_hosp", "el_nicesugar", "d05_hhs2024", "d05_ispad2022", "el_ukka_k", "el_stonge_ccb", "ismp_high", "pi"],
        "check": ["Hourly then 2-hourly glucose checks are protocol practice, not label text"],
    },

    "glucose-iv": {
        "summary": "Concentrated IV glucose to treat hypoglycaemia and to accompany insulin for hyperkalaemia. In brain injury, use isotonic maintenance fluids and give concentrated glucose only to treat proven low glucose, after thiamine in at-risk patients.",
        "adult": [
            {"for": "Hypoglycaemia (glucose below 70 mg/dL, 3.9 mmol/L)", "routes": [
                {"route": "IV (50%, 25% or 10%)", "lines": ["10 to 25 g IV: 20 to 50 mL of 50%, or 100 to 250 mL of 10%", "Recheck in 15 minutes and repeat if still low", "Follow with 5 to 10% glucose infusion if the cause persists"]},
            ]},
            {"for": "With insulin for hyperkalaemia", "routes": [
                {"route": "IV", "lines": ["25 g glucose with 10 units soluble insulin", "10% glucose 50 mL/h for 5 hours if baseline glucose is below 126 mg/dL (7 mmol/L)"]},
            ]},
            {"for": "DKA once glucose falls below 250 mg/dL", "routes": [
                {"route": "IV infusion", "lines": ["Add 5 to 10% glucose alongside saline while insulin continues"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypoglycaemia", "routes": [
                {"route": "IV", "lines": ["10% glucose 2 mL/kg (0.2 g/kg) as a bolus, then infusion", "50% is not for children under 2 years; dilute or use 10%"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change; watch fluid and sodium"],
        "hepatic": ["Liver failure causes hypoglycaemia; may need continuous glucose"],
        "pregnancy": ["Safe when needed; maternal hyperglycaemia at delivery causes neonatal hypoglycaemia"],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "Supplies glucose directly, the main fuel for the brain, restoring blood glucose within minutes. With insulin it drives potassium into cells while preventing hypoglycaemia.",
        "adverse": {
            "common": ["Metabolic: hyperglycaemia, glycosuria", "Local: phlebitis and pain with 50%", "Electrolytes: hypokalaemia, hypophosphataemia"],
            "serious": ["Hyponatraemia and cerebral oedema from glucose-containing hypotonic fluids", "Extravasation injury with concentrated solutions", "Wernicke encephalopathy if given before thiamine in deficient patients", "Hyperosmolar state and refeeding syndrome"],
        },
        "interactions": ["Insulin and sulfonylureas: treated hypoglycaemia may recur", "Corticosteroids: worsen hyperglycaemia", "Blood products: do not give through the same line (haemolysis, clumping)"],
        "contra": ["Intracranial or intraspinal haemorrhage (50% label), unless treating hypoglycaemia", "Severe dehydration", "Alcohol withdrawal without thiamine first"],
        "cautions": ["Raised ICP and cerebral oedema: avoid as maintenance fluid", "Diabetes and stress hyperglycaemia", "Refeeding risk: start slowly with thiamine"],
        "boxed": [],
        "admin": ["Give 50% into a large or central vein; maximum 0.5 g/kg/h", "Thiamine 100 mg IV before glucose in malnourished or alcohol-dependent patients", "Check the strength before giving (10%, 25%, 50%)"],
        "monitor": ["Capillary glucose 15 minutes after treatment, then hourly until stable", "Sodium, potassium and phosphate on infusions", "Infusion site"],
        "refs": ["el_d50", "el_ada_hosp", "el_ukka_k", "d05_hhs2024", "ismp_high", "pi"],
        "check": ["Paediatric 2 mL/kg of 10% glucose is standard resuscitation teaching, not a label dose", "Thiamine 100 mg before glucose is general teaching; dosing differs by protocol"],
    },

    "albumin": {
        "summary": "Plasma-derived colloid (4 to 5% and 20 to 25%) used for hypovolaemia in selected patients, large-volume paracentesis and hypoalbuminaemia with oedema. Avoid for resuscitation in traumatic brain injury (higher mortality in SAFE-TBI).",
        "adult": [
            {"for": "Hypovolaemia (not TBI)", "routes": [
                {"route": "IV, 20 to 25%", "lines": ["100 to 200 mL (25 to 50 g), repeated after 15 to 30 minutes if needed"]},
                {"route": "IV, 4 to 5%", "lines": ["500 mL (25 g), repeated if needed"]},
            ]},
            {"for": "Large-volume paracentesis", "routes": [
                {"route": "IV, 20 to 25%", "lines": ["6 to 8 g for each litre of ascites removed"]},
            ]},
            {"for": "Hypoalbuminaemia with oedema", "routes": [
                {"route": "IV", "lines": ["Dose by deficit; do not exceed 2 g/kg/day", "Often with a loop diuretic"]},
            ]},
        ],
        "paeds": [
            {"for": "Hypovolaemic shock", "routes": [
                {"route": "IV, 25%", "lines": ["Infants and young children: 2.5 to 5 mL/kg"]},
            ]},
            {"for": "Haemolytic disease of the newborn", "routes": [
                {"route": "IV, 25%", "lines": ["1 g/kg before or during exchange transfusion"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change; watch for fluid overload"],
        "hepatic": ["No dose change; main uses in cirrhosis follow hepatology guidance"],
        "pregnancy": ["No data; use when clearly needed"],
        "lactation": ["No data; a normal plasma protein"],
        "moa": "Raises plasma oncotic pressure and holds fluid in the circulation. The 20 to 25% solution draws in about 3 to 4 times its own volume from tissue fluid.",
        "adverse": {
            "common": ["Fever, chills, flushing", "Nausea", "Urticaria"],
            "serious": ["Fluid overload and pulmonary oedema", "Anaphylaxis", "Haemolysis if diluted with sterile water", "Higher mortality when used for resuscitation in TBI"],
        },
        "interactions": ["Few drug interactions", "Highly protein-bound drugs: free fraction may fall when albumin rises"],
        "contra": ["Hypersensitivity to albumin or its stabilisers", "Severe anaemia or heart failure with normal or high blood volume"],
        "cautions": ["Traumatic brain injury: avoid for resuscitation", "Aneurysmal SAH: American Heart Association 2023 notes dose-related cardiac complications", "Heart failure, pulmonary oedema", "Plasma-derived product"],
        "boxed": [],
        "admin": ["Never dilute 20 to 25% with sterile water (fatal haemolysis); use sodium chloride 0.9% or glucose 5%", "20 to 25% no faster than 1 mL/min in normovolaemic patients", "Use within 4 hours of opening", "India mainly stocks 20% (100 mL = 20 g) and 5%; costly, so reserve for evidence-based uses"],
        "monitor": ["Blood pressure, heart rate and signs of fluid overload", "Haemoglobin (dilution)", "Serum albumin when used for hypoalbuminaemia"],
        "refs": ["el_flexbumin", "el_alb5", "el_safe_tbi", "aha_sah", "pi"],
        "check": ["The 6 to 8 g per litre paracentesis range is from hepatology practice; the 5% label gives 8 g per litre"],
    },

    "cabergoline": {
        "summary": "Long-acting ergot-derived dopamine agonist, first-line treatment for most prolactinomas, including macroadenomas with visual loss. Also used to stop lactation and as adjunct therapy in acromegaly.",
        "adult": [
            {"for": "Hyperprolactinaemia and prolactinoma", "routes": [
                {"route": "Oral", "lines": ["0.25 to 0.5 mg once or twice a week", "Increase by 0.25 to 0.5 mg a week every 4 weeks by prolactin", "Usual 1 mg a week; up to 2 mg a week (higher in resistant tumours)", "Consider tapering after 2 years with normal prolactin and no visible tumour"]},
            ]},
            {"for": "Inhibition of lactation", "routes": [
                {"route": "Oral", "lines": ["Prevent: 1 mg single dose on the first day after delivery", "Suppress established lactation: 0.25 mg every 12 hours for 2 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety in children is not established in the labels. Used in adolescents with prolactinoma by paediatric endocrinologists.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Use lower doses in severe liver impairment (Child-Pugh C); UK SmPC lists hepatic insufficiency as a contraindication"],
        "pregnancy": ["Stop when pregnancy is confirmed unless a macroadenoma needs ongoing control; UK advises stopping a month before planned conception"],
        "lactation": ["Suppresses lactation; women who wish to breastfeed should not take it"],
        "moa": "Stimulates D2 receptors on pituitary lactotrophs, suppressing prolactin secretion and shrinking prolactinomas. Its long half-life allows weekly dosing.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, constipation, abdominal pain", "Neurological: headache, dizziness, fatigue", "Cardiovascular: postural hypotension", "Mood change, depression"],
            "serious": ["Cardiac valve fibrosis (mainly at Parkinson's disease doses)", "Pulmonary, pleural, pericardial or retroperitoneal fibrosis", "Impulse control disorders (gambling, hypersexuality)", "CSF rhinorrhoea after shrinkage of invasive macroadenomas", "Sudden sleep onset"],
        },
        "interactions": ["Dopamine antagonists (antipsychotics, metoclopramide): reduce effect", "Macrolides and other CYP3A4 inhibitors: higher levels", "Other ergot alkaloids: avoid", "Antihypertensives: more postural hypotension"],
        "contra": ["Hypersensitivity to ergot derivatives", "Cardiac valvulopathy on echocardiography (long-term use)", "History of fibrotic disorders", "Uncontrolled hypertension or pre-eclampsia", "Puerperal psychosis history"],
        "cautions": ["Raynaud's, peptic ulcer, psychiatric history", "Invasive macroadenoma: warn about clear nasal drip", "Warn about impulse control symptoms"],
        "boxed": [],
        "admin": ["With food to reduce nausea; start at bedtime", "Dose is weekly, not daily: Indian brands (for example Cabgolin) come as 0.25 and 0.5 mg tablets", "Echocardiogram at baseline and periodically on long-term treatment"],
        "monitor": ["Prolactin 1 month after each dose change", "MRI at about 3 months for macroadenomas; visual fields if chiasm involved", "Echocardiogram every 1 to 2 years on prolonged treatment", "Mood and impulse control"],
        "refs": ["ne_dostinex_pi", "ne_dostinex_smpc", "ne_melmed2011", "ne_hermann2025", "pi"],
        "check": ["Echocardiography interval varies between guidelines; confirm with local endocrine practice"],
    },

    "bromocriptine": {
        "summary": "Short-acting ergot dopamine agonist used for hyperprolactinaemia (especially when pregnancy is planned), acromegaly and Parkinson's disease. Also used off-label for neuroleptic malignant syndrome.",
        "adult": [
            {"for": "Hyperprolactinaemia", "routes": [
                {"route": "Oral", "lines": ["1.25 to 2.5 mg at bedtime with food", "Increase by 2.5 mg every 2 to 7 days as tolerated", "Usual 2.5 to 15 mg daily in divided doses"]},
            ]},
            {"for": "Acromegaly", "routes": [
                {"route": "Oral", "lines": ["1.25 to 2.5 mg at bedtime for 3 days, then increase every 3 to 7 days", "Usual 20 to 30 mg daily; maximum 100 mg daily"]},
            ]},
            {"for": "Neuroleptic malignant syndrome (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["2.5 mg two or three times daily, increasing as needed; maximum 45 mg/day", "Stop the causal drug and give supportive care; stopping bromocriptine too early can bring symptoms back"]},
            ]},
        ],
        "paeds": [
            {"for": "Prolactin-secreting adenoma, 11 to 15 years", "routes": [
                {"route": "Oral", "lines": ["1.25 to 2.5 mg daily, increased as tolerated", "Usual range 2.5 to 10 mg daily"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change is needed"],
        "hepatic": ["Mainly liver-metabolised: use lower doses in liver impairment"],
        "pregnancy": ["Most pregnancy data of the dopamine agonists; usually stopped once pregnancy is confirmed", "Restart if a macroprolactinoma enlarges symptomatically in pregnancy"],
        "lactation": ["Suppresses lactation; avoid if breastfeeding (not used for routine postpartum suppression)"],
        "moa": "Stimulates D2 receptors, lowering prolactin and paradoxically lowering growth hormone in acromegaly. In NMS it restores dopamine tone in the hypothalamus and basal ganglia.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, constipation", "Neurological: headache, dizziness, drowsiness", "Cardiovascular: postural hypotension, especially with the first dose", "Nasal congestion"],
            "serious": ["Hypertension, stroke, seizures and MI in the postpartum period", "Psychosis, hallucinations and confusion", "Pleuropulmonary and retroperitoneal fibrosis with long use", "Impulse control disorders", "CSF rhinorrhoea with large tumours"],
        },
        "interactions": ["Antipsychotics and metoclopramide: reduce effect", "Macrolides and CYP3A4 inhibitors: raise levels", "Other ergot alkaloids and triptans: vasospasm", "Alcohol: poorer tolerance"],
        "contra": ["Uncontrolled hypertension", "Hypersensitivity to ergot alkaloids", "Hypertensive disorders of pregnancy and postpartum period", "Severe psychotic disorders"],
        "cautions": ["Cardiovascular disease, psychiatric history", "Peptic ulcer", "Visual field checks through pregnancy in macroadenoma"],
        "boxed": [],
        "admin": ["Always with food; start at bedtime", "Increase slowly to limit nausea and dizziness", "Patients resistant or intolerant should usually switch to cabergoline"],
        "monitor": ["Prolactin or IGF-1 and GH after dose changes", "Blood pressure, including postural", "Visual fields and MRI in macroadenoma", "Mental state"],
        "refs": ["p3_strawn2007", "ne_parlodel_pi", "ne_melmed2011", "ne_katznelson2014", "pi"],
        "check": ["NMS dosing is off-label and based on case series and a published treatment table", "Confirm the 11 to 15 year paediatric range against the current Parlodel label"],
    },

    "octreotide": {
        "summary": "Somatostatin analogue used in acromegaly (after non-curative surgery), TSH-secreting adenomas and neuroendocrine tumours. In ICU it is used for variceal bleeding and sulfonylurea-induced hypoglycaemia.",
        "adult": [
            {"for": "Acromegaly", "routes": [
                {"route": "SC (short-acting)", "lines": ["50 micrograms three times daily, titrated to GH and IGF-1", "Most need 100 to 200 micrograms three times daily; maximum 500 micrograms three times daily"]},
                {"route": "IM depot (LAR)", "lines": ["20 mg deep gluteal every 4 weeks for 3 months after at least 2 weeks of SC tolerance", "Then 10 to 40 mg every 4 weeks by GH and IGF-1"]},
            ]},
            {"for": "TSH-secreting pituitary adenoma", "routes": [
                {"route": "IM depot (LAR)", "lines": ["20 mg every 4 weeks for 3 months, then adjust by TSH and free T4 (UK)"]},
            ]},
            {"for": "Acute variceal bleeding (with endoscopic therapy)", "routes": [
                {"route": "IV", "lines": ["50 micrograms bolus, then 50 micrograms/h for 2 to 5 days"]},
            ]},
            {"for": "Carcinoid syndrome and VIPoma", "routes": [
                {"route": "SC or LAR", "lines": ["SC 100 to 600 micrograms/day in 2 to 4 doses", "LAR 20 mg every 4 weeks, then 10 to 30 mg"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established. Specialist use only (for example congenital hyperinsulinism, chylothorax).",
        "renal": ["Dialysis-dependent kidney failure: start LAR at 10 mg every 4 weeks"],
        "hepatic": ["Cirrhosis: start LAR at 10 mg every 4 weeks"],
        "pregnancy": ["Limited data; stop if pregnancy occurs unless clearly needed"],
        "lactation": ["This is not known, so avoid breastfeeding"],
        "moa": "Binds somatostatin receptors (mainly SSTR2 and SSTR5) to inhibit growth hormone, TSH, insulin, glucagon and gut hormone secretion. It also reduces splanchnic blood flow and portal pressure.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, abdominal pain, nausea, flatulence, fat malabsorption", "Metabolic: hyper- or hypoglycaemia", "Local: pain at injection site", "Headache"],
            "serious": ["Gallstones and biliary sludge with long-term use", "Bradycardia and conduction disturbance", "Hypothyroidism", "Pancreatitis", "Vitamin B12 deficiency with long use"],
        },
        "interactions": ["Ciclosporin: absorption falls, levels drop", "Insulin and oral hypoglycaemics: dose changes needed", "Beta blockers and calcium channel blockers: added bradycardia", "Bromocriptine: levels rise"],
        "contra": ["Hypersensitivity to octreotide or excipients"],
        "cautions": ["Gallbladder disease", "Diabetes", "Bradycardia or conduction disease", "Routine pre-operative use in acromegaly is not advised except in severe airway or cardiac disease"],
        "boxed": [],
        "admin": ["SC: rotate sites; warm to room temperature", "LAR: reconstitute and give deep gluteal IM by trained staff; never IV or SC", "Short-acting ampoules (50 and 100 micrograms) and LAR are available in India", "Do not confuse Sandostatin with Sandimmune (ciclosporin)"],
        "monitor": ["GH and IGF-1 at 3 months and after dose changes", "Glucose, thyroid function, heart rate", "Gallbladder ultrasound if symptoms", "Vitamin B12 periodically on long-term use"],
        "refs": ["ne_sandostatin_lar_pi", "ne_sandostatin_lar_smpc", "ne_katznelson2014", "d05_baveno7", "ismp_lasa", "pi"],
        "check": ["Variceal bleeding dose (50 micrograms bolus then 50 micrograms/h) is standard practice; Baveno VII advises vasoactive drugs for 2 to 5 days without giving the dose", "Sulfonylurea-induced hypoglycaemia use (50 to 100 micrograms SC every 6 to 12 hours) is off-label teaching and is not listed above"],
    },

    "lanreotide": {
        "summary": "Long-acting somatostatin analogue given by deep SC injection every 4 weeks for acromegaly, gastroenteropancreatic neuroendocrine tumours and carcinoid syndrome. Its effects and cautions mirror octreotide.",
        "adult": [
            {"for": "Acromegaly", "routes": [
                {"route": "Deep SC (depot)", "lines": ["90 mg every 4 weeks for 3 months", "Then 60, 90 or 120 mg every 4 weeks by GH and IGF-1", "Well controlled on 60 or 90 mg: 120 mg every 6 or 8 weeks may be used", "Moderate or severe kidney or liver impairment: start 60 mg"]},
            ]},
            {"for": "GEP neuroendocrine tumour or carcinoid syndrome", "routes": [
                {"route": "Deep SC (depot)", "lines": ["120 mg every 4 weeks", "Do not add a second dose for carcinoid syndrome if already treated for the tumour"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": ["Acromegaly: CrCl below 60 mL/min, start at 60 mg every 4 weeks", "Tumour indications: no change"],
        "hepatic": ["Acromegaly: Child-Pugh B or C, start at 60 mg every 4 weeks"],
        "pregnancy": ["Data are limited, so use it only if it is clearly needed"],
        "lactation": ["This is not known, so avoid breastfeeding"],
        "moa": "Binds somatostatin receptors SSTR2 and SSTR5, suppressing GH, IGF-1 and gut hormone release, and slowing growth of neuroendocrine tumours.",
        "adverse": {
            "common": ["Gastrointestinal: diarrhoea, abdominal pain, nausea, flatulence", "Injection-site pain and nodules", "Metabolic: hyper- or hypoglycaemia", "Headache"],
            "serious": ["Gallstones and biliary complications", "Bradycardia", "Hypothyroidism", "Pancreatitis"],
        },
        "interactions": ["Ciclosporin: lower levels", "Insulin and oral hypoglycaemics: adjust doses", "Beta blockers and other bradycardic drugs: added bradycardia", "Bromocriptine: levels rise"],
        "contra": ["Hypersensitivity to lanreotide or excipients"],
        "cautions": ["Gallbladder disease", "Diabetes", "Bradycardia or heart disease"],
        "boxed": [],
        "admin": ["Deep SC into the upper outer buttock, alternating sides", "Let the prefilled syringe reach room temperature for 30 minutes", "Do not reconstitute or dilute", "Availability in India is limited; check the local supplier"],
        "monitor": ["GH and IGF-1 after 3 months and after dose changes", "Glucose and thyroid function", "Heart rate", "Gallbladder ultrasound if symptoms"],
        "refs": ["ne_somatuline_pi", "ne_lanreotide_cipla_pi", "ne_katznelson2014", "pi"],
        "check": ["Indian availability of lanreotide should be confirmed locally"],
    },
}
