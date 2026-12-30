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
        "summary": "This is purified human fibrinogen (factor I). It restores fibrinogen in a small volume with a known dose. It is used for bleeding with a low fibrinogen after trauma, surgery or obstetric haemorrhage, and for congenital fibrinogen deficiency.",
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
        "hepatic": [
            "No dose change is needed. Liver disease often lowers fibrinogen, so dose to measured levels.",
        ],
        "pregnancy": [
            "There are no human trial data. It is used in major obstetric haemorrhage when the benefit is clear.",
        ],
        "lactation": [
            "There are no data. It is a plasma protein and is unlikely to harm a breastfed infant.",
        ],
        "moa": "It supplies fibrinogen, which thrombin converts to fibrin to form a stable clot with platelets and factor XIII. It raises plasma fibrinogen predictably without the volume of plasma or cryoprecipitate.",
        "adverse": {
            "common": [
                "Fever, chills and urticaria may occur.",
                "Nausea and vomiting occurred in studies of congenital deficiency.",
                "The platelet count may rise.",
            ],
            "serious": [
                "Arterial and venous thrombosis (MI, PE and DVT) can occur, more likely at higher targets.",
                "Anaphylaxis can occur.",
                "It is made from plasma, so it may transmit infection.",
            ],
        },
        "interactions": [
            "Tranexamic acid and prothrombin complex concentrate add to the risk of thrombosis. Combine them only when measurements show the need.",
            "It has no known pharmacokinetic interactions.",
        ],
        "contra": [
            "Do not give it after severe immediate hypersensitivity to the product or its components.",
        ],
        "cautions": [
            "Take care in a patient with previous thrombosis or a high risk of it.",
            "Products differ in licensed use and dosing, so check the one in hand.",
            "Treat the cause of the bleeding, and replace other components as needed.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute it with the diluent supplied. Swirl it gently and do not shake it.",
            "For acquired deficiency give up to 20 mL/min, and for congenital deficiency up to 5 mL/min.",
            "Use a separate line, and do not mix it with other drugs.",
            "In many Indian hospitals cryoprecipitate is the usual source of fibrinogen, so check what is available locally.",
        ],
        "monitor": [
            "Check Clauss fibrinogen or FIBTEM before and after each dose.",
            "Look for signs of thrombosis.",
            "Watch for allergic reactions during the infusion.",
        ],
        "refs": ["r3a_fibryga", "r3a_cbs_guide", "pi"],
        "check": ["The obstetric threshold above 1.0 g/L comes from the Canadian Blood Services guide, not the label", "Fibrinogen concentrate availability and cost in India vary. Confirm the local product and its leaflet"],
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
        "hepatic": [
            "No dose change is needed. Severe liver disease raises the risk of bleeding.",
        ],
        "pregnancy": [
            "Human data are limited. Pregnancy is not an absolute bar in stroke. Weigh the benefit against the risk of bleeding together with obstetrics.",
        ],
        "lactation": [
            "There are no data. Its half-life is very short, so transfer into milk is unlikely.",
        ],
        "moa": "It binds fibrin in the clot and converts trapped plasminogen to plasmin, which breaks down fibrin and reopens the artery. Its half-life is about 5 minutes, which is why a bolus is followed by an infusion.",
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
        "hepatic": [
            "No dose change is needed. The liver clears it, and liver disease raises the risk of bleeding.",
        ],
        "pregnancy": [
            "There are no human data. Do not withhold life-saving reperfusion because of the fetus alone.",
        ],
        "lactation": ["There are no data"],
        "moa": "It converts fibrin-bound plasminogen to plasmin, which lyses the clot. Changes to the molecule slow its clearance and make it resist plasminogen activator inhibitor 1, so one bolus is enough.",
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
        "check": ["Indian tenecteplase for stroke has been approved since about 2016. Confirm whether the local leaflet dose matches 0.25 mg/kg"],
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
        "renal": [
            "No dose change is needed. It is the preferred anticoagulant in severe kidney failure.",
            "The risk of hyperkalaemia is higher in chronic kidney disease, so check potassium.",
        ],
        "hepatic": [
            "There is no set adjustment. Liver disease with coagulopathy raises the risk of bleeding.",
        ],
        "pregnancy": [
            "It does not cross the placenta and is suitable in pregnancy.",
            "Use vials without preservative.",
        ],
        "lactation": [
            "Very little enters milk and the infant does not absorb it, so it is compatible with breastfeeding. Use products without preservative.",
        ],
        "moa": "It binds antithrombin and speeds up many-fold its inhibition of thrombin and factor Xa. It stops a clot from growing but does not dissolve it.",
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
        "paeds_note": "It is not licensed in children in the US label. Doses are from the American College of Chest Physicians 2012 paediatric guideline.",
        "renal": [
            "CrCl below 30 mL/min: prophylaxis 30 mg once daily; treatment 1 mg/kg once daily",
            "In severe or unstable kidney function consider anti-Xa monitoring, or change to UFH.",
            "Double the neuraxial intervals when CrCl is below 30 mL/min.",
        ],
        "hepatic": [
            "There is no set adjustment. Use it with care in liver disease with coagulopathy.",
        ],
        "pregnancy": [
            "It does not cross the placenta and is the preferred anticoagulant in pregnancy.",
            "With a mechanical heart valve in pregnancy, adjust the dose by anti-Xa.",
        ],
        "lactation": [
            "Very little passes into milk and the infant does not absorb it, so it is compatible with breastfeeding.",
        ],
        "moa": "It binds antithrombin and mainly inhibits factor Xa, with less effect on thrombin than unfractionated heparin (UFH). Its longer half-life and predictable absorption from under the skin allow fixed or weight-based doses.",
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
        "boxed": [
            "A spinal or epidural haematoma can follow neuraxial anaesthesia or spinal puncture, and may cause permanent paralysis.",
        ],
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
        "check": ["Paediatric doses and anti-Xa targets are from the 2012 CHEST paediatric guideline. Confirm against the local paediatric haematology protocol"],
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
        "paeds_note": "Children need specialist dosing. Infants need higher mg/kg doses and frequent INR checks. Doses follow paediatric haematology protocols.",
        "renal": [
            "No dose change is needed, but the INR is less stable in kidney disease, so check it more often.",
            "Too much anticoagulation can cause acute kidney injury.",
        ],
        "hepatic": [
            "Liver disease raises sensitivity to it, so start low and check the INR often.",
        ],
        "pregnancy": [
            "It is contraindicated, except in women with mechanical heart valves at high risk of thrombosis. It can cause embryopathy and fetal bleeding.",
            "Change to LMWH where possible.",
        ],
        "lactation": [
            "Little is found in breast milk, so it is compatible with breastfeeding. Watch the infant for bruising.",
        ],
        "moa": "It blocks vitamin K epoxide reductase, so the liver makes inactive factors II, VII, IX and X and proteins C and S. Its full effect takes several days, while the existing factors clear.",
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
        "boxed": [
            "It can cause major or fatal bleeding, so the INR must be monitored regularly.",
        ],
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
        "summary": "Apixaban is a direct oral factor Xa inhibitor taken twice daily. It depends less on the kidneys than other DOACs. It prevents stroke in AF and prevents and treats VTE. It is increasingly used for cerebral venous thrombosis after initial heparin.",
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
        "renal": [
            "CrCl alone needs no change outside the AF criteria.",
            "In AF on dialysis there is a label dose, but trial evidence is lacking.",
            "Children 2 years and over: avoid if eGFR below 30 mL/min/1.73 m2",
        ],
        "hepatic": [
            "Child-Pugh A: no change",
            "Child-Pugh B: no dosing advice",
            "Child-Pugh C: not recommended",
        ],
        "pregnancy": [
            "It is not recommended. Change to LMWH.",
        ],
        "lactation": ["Breastfeeding is not recommended, because there are no human data"],
        "moa": "It directly and reversibly blocks free and clot-bound factor Xa, which lowers thrombin generation without needing antithrombin.",
        "adverse": {
            "common": [
                "Gums and nose may bleed, bruises appear, and haematuria or heavy periods can occur.",
                "Children may have headache and vomiting.",
            ],
            "serious": [
                "Major bleeding can occur, including inside the skull.",
                "Neuraxial procedures can cause a spinal or epidural haematoma.",
                "Stopping early can lead to stroke or thrombosis.",
                "Hypersensitivity can occur.",
            ],
        },
        "interactions": [
            "Strong combined CYP3A4 and P-gp inhibitors (ketoconazole, itraconazole and ritonavir) raise its level, so halve the dose or avoid it.",
            "Avoid strong combined inducers (rifampicin, carbamazepine, phenytoin and St John's wort).",
            "Enzyme-inducing antiseizure drugs make its level unreliable after stroke, so choose another pairing.",
            "Antiplatelets, NSAIDs and SSRIs add to bleeding.",
        ],
        "contra": [
            "Do not give it during active pathological bleeding.",
            "Do not give it after severe hypersensitivity to apixaban.",
        ],
        "cautions": [
            "It has not been studied with mechanical valves or moderate to severe mitral stenosis, so use warfarin.",
            "Avoid DOACs in triple-positive antiphospholipid syndrome.",
            "Remove a neuraxial catheter 24 hours after the last dose, and give the next dose 5 hours after removal.",
        ],
        "boxed": [
            "Stopping it early raises the risk of thrombotic events.",
            "A spinal or epidural haematoma can follow neuraxial anaesthesia or spinal puncture.",
        ],
        "admin": [
            "Give it with or without food.",
            "Tablets may be crushed and given in water or by nasogastric tube.",
            "Stop it 48 hours before a procedure with a moderate or high risk of bleeding, and 24 hours before a low-risk one.",
            "Reverse it with andexanet alfa where available, or 4-factor PCC 50 units/kg (Neurocritical Care Society 2016). Give charcoal if it was taken within 2 hours.",
        ],
        "monitor": [
            "Check creatinine, age and weight at the start and from time to time.",
            "Look for signs of bleeding.",
            "Measure anti-Xa calibrated for apixaban if urgent surgery or thrombolysis is considered.",
        ],
        "refs": ["r3a_eliquis", "frontera2016", "d05_elan", "p3_saposnik2024", "ismp_high", "pi"],
        "check": ["Apixaban for CVT is off-label. American Heart Association 2024 statement supports DOACs but evidence is mainly for dabigatran", "Neurosurgical procedures often need a longer stop than 48 hours by local protocol"],
    },

    "rivaroxaban": {
        "summary": "Rivaroxaban is a direct oral factor Xa inhibitor, taken once daily for most indications. The 15 and 20 mg tablets must be taken with food. It is licensed for AF, for preventing and treating VTE, for vascular disease with aspirin, and for VTE in children.",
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
        "renal": [
            "AF: 15 mg once daily at CrCl 50 mL/min or less",
            "For VTE treatment and prevention avoid it when CrCl is below 15 mL/min, and use caution at 15 to 29.",
            "Children 1 year and over: avoid if eGFR is below 50 mL/min/1.73 m2",
        ],
        "hepatic": [
            "Avoid it in Child-Pugh B or C, and in any liver disease with coagulopathy.",
        ],
        "pregnancy": [
            "It crosses the placenta, so avoid it and use LMWH.",
        ],
        "lactation": [
            "It is present in breast milk and is generally avoided.",
        ],
        "moa": "It directly blocks free and clot-bound factor Xa, which reduces thrombin generation.",
        "adverse": {
            "common": [
                "The nose and gums may bleed, bruises appear and periods may be heavy.",
                "Back or abdominal pain and dizziness may occur.",
                "Children may have cough, vomiting and gastroenteritis.",
            ],
            "serious": [
                "Major bleeding can occur, including inside the skull.",
                "Neuraxial procedures can cause a spinal or epidural haematoma.",
                "Stopping early can lead to thrombosis.",
                "Liver injury is rare.",
            ],
        },
        "interactions": [
            "Avoid combined strong CYP3A4 and P-gp inhibitors (ketoconazole and ritonavir).",
            "Avoid combined inducers (rifampicin, carbamazepine, phenytoin and phenobarbital).",
            "Antiplatelets, NSAIDs and SSRIs add to bleeding.",
            "Dialysis does not remove it.",
        ],
        "contra": [
            "Do not give it during active pathological bleeding.",
            "Do not give it after severe hypersensitivity to rivaroxaban.",
        ],
        "cautions": [
            "It is not recommended with a mechanical valve.",
            "Avoid it in triple-positive antiphospholipid syndrome.",
            "Remove a neuraxial catheter at least 2 half-lives after the last dose, and give the next dose 6 hours after removal.",
        ],
        "boxed": [
            "Stopping it early raises the risk of thrombotic events.",
            "A spinal or epidural haematoma can follow neuraxial anaesthesia or spinal puncture.",
        ],
        "admin": [
            "Take the 15 and 20 mg tablets with food. The 2.5 and 10 mg tablets can be taken with or without food.",
            "Tablets may be crushed into water or applesauce, or given by nasogastric tube and followed by feed.",
            "Stop it at least 24 hours before surgery. Neurosurgery usually needs longer.",
            "Reverse it with andexanet alfa where available, or 4-factor PCC 50 units/kg (Neurocritical Care Society 2016).",
        ],
        "monitor": [
            "Check creatinine clearance at the start and from time to time.",
            "Check liver function if symptoms appear.",
            "Measure anti-Xa calibrated for rivaroxaban if urgent surgery or thrombolysis is considered.",
        ],
        "refs": ["r3a_xarelto", "frontera2016", "ismp_high", "pi"],
        "check": ["Neurosurgical stop intervals longer than 24 hours follow local protocol, not the label"],
    },

    "dabigatran": {
        "summary": "Dabigatran is an oral direct thrombin inhibitor taken twice daily. The kidneys clear most of it, and dialysis removes it. It has a specific reversal drug, idarucizumab. Among DOACs it has the best trial data for cerebral venous thrombosis (RE-SPECT CVT).",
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
        "renal": [
            "AF: CrCl 15 to 30 mL/min 75 mg twice daily; below 15 or dialysis: no advice",
            "For VTE the label gives no advice at a CrCl of 30 or less.",
            "With P-gp inhibitors avoid it when CrCl is below 30 (AF) or below 50 (VTE).",
            "Children: avoid if eGFR below 50 mL/min/1.73 m2",
        ],
        "hepatic": [
            "The label gives no dose rule. Avoid it in severe liver disease with coagulopathy.",
        ],
        "pregnancy": [
            "It is not recommended. Use LMWH.",
        ],
        "lactation": [
            "Breastfeeding is not recommended.",
        ],
        "moa": "It is given as a prodrug. The active drug binds free and clot-bound thrombin, which stops fibrin forming and stops thrombin from activating platelets.",
        "adverse": {
            "common": [
                "About a third of patients have dyspepsia, gastritis-like pain or nausea.",
                "The nose and gums may bleed, and bruises may appear.",
            ],
            "serious": [
                "Major bleeding can occur, with more gastrointestinal bleeding than on warfarin.",
                "Intracranial haemorrhage can occur, though less often than on warfarin.",
                "A spinal or epidural haematoma can occur.",
                "Stopping early can lead to thrombosis.",
            ],
        },
        "interactions": [
            "Avoid P-gp inducers (rifampicin, carbamazepine, phenytoin and St John's wort).",
            "P-gp inhibitors (dronedarone, ketoconazole and verapamil) raise its level, so choose the dose by kidney function.",
            "Antiplatelets, NSAIDs and SSRIs add to bleeding.",
            "It raises the aPTT and thrombin time. A normal thrombin time excludes a significant level.",
        ],
        "contra": [
            "Do not give it during active pathological bleeding.",
            "Do not give it to a patient with a mechanical heart valve.",
            "Do not give it after serious hypersensitivity to dabigatran.",
        ],
        "cautions": [
            "Bleeding is more likely over the age of 75 and in kidney impairment.",
            "Take care in dyspepsia or after gastrointestinal bleeding.",
            "The label gives no established interval before a neuraxial procedure.",
        ],
        "boxed": [
            "Stopping it early raises the risk of thrombotic events.",
            "A spinal or epidural haematoma can follow neuraxial anaesthesia or spinal puncture.",
        ],
        "admin": [
            "Swallow the capsule whole with water. Never open, chew or crush it, because this raises exposure.",
            "Keep it in the original pack to protect it from moisture.",
            "Before surgery stop it 1 to 2 days ahead when CrCl is 50 or more, and 3 to 5 days ahead when it is lower. Neurosurgery needs longer.",
            "Reverse it with idarucizumab 5 g IV. Haemodialysis removes about half in 4 hours.",
        ],
        "monitor": [
            "Check creatinine clearance before starting and at least every year, more often in older patients.",
            "Check the thrombin time or dilute thrombin time before urgent surgery or thrombolysis.",
            "Ask about stomach symptoms and bleeding.",
        ],
        "refs": ["r3a_pradaxa", "frontera2016", "reverse_ad", "p3_saposnik2024", "ismp_high", "pi"],
        "check": ["The 110 mg twice-daily AF dose is from the UK SmPC and Indian labelling, not the US label"],
    },

    "potassium-chloride": {
        "summary": "Potassium chloride treats and prevents hypokalaemia, which is common in neuro ICU patients on mannitol, diuretics, steroids or insulin. Concentrated IV potassium is a high-alert medicine. It must always be diluted and given at a limited rate, never as a push.",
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
        "renal": [
            "Use it with great care, because potassium accumulates in kidney failure.",
            "In severe kidney impairment or on dialysis manage it with nephrology, and check levels often.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Correcting a low potassium is safe and needed in pregnancy.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. Normal doses do not change potassium in breast milk.",
        ],
        "moa": "It replaces potassium, the main cation inside cells, and restores the resting membrane potential of nerve, muscle and heart.",
        "adverse": {
            "common": [
                "By mouth it may cause nausea, vomiting, abdominal discomfort and diarrhoea.",
                "An IV infusion may cause pain and phlebitis.",
                "Large volumes can cause hyperchloraemic acidosis.",
            ],
            "serious": [
                "A fast or concentrated infusion can raise potassium and cause arrhythmia or cardiac arrest.",
                "Leakage outside the vein damages tissue.",
                "Solid oral forms can cause ulcers or strictures of the gut.",
            ],
        },
        "interactions": [
            "Potassium-sparing diuretics, ACE inhibitors and ARBs add to hyperkalaemia.",
            "Heparin, ciclosporin, tacrolimus and NSAIDs also add to hyperkalaemia.",
            "Suxamethonium can cause severe hyperkalaemia with it.",
            "A low potassium worsens digoxin toxicity, and a high potassium reduces its effect.",
            "Anticholinergics slow the gut, which raises the risk of ulcers with solid oral forms.",
        ],
        "contra": [
            "Do not give it in hyperkalaemia.",
            "Do not give it in hyperchloraemia.",
            "Do not give solid oral forms with amiloride or triamterene, or when gut transit is delayed.",
        ],
        "cautions": [
            "Take care in kidney impairment, adrenal insufficiency and heart disease.",
            "Correct magnesium too, or the potassium will not hold.",
            "In rhabdomyolysis, burns and acidosis potassium can rise suddenly.",
        ],
        "boxed": [],
        "admin": [
            "Never give the concentrate undiluted or as an IV push.",
            "Use premixed bags where available. If you add it to a bag, invert and mix the bag thoroughly before hanging it.",
            "Indian 15% ampoules hold 20 mmol in 10 mL (2 mmol/mL). Store the concentrate away from other diluents.",
            "Prefer oral replacement when the gut works and potassium is above 2.5 mmol/L.",
        ],
        "monitor": [
            "Check serum potassium 2 to 4 hours after IV replacement, and sooner with fast rates.",
            "Monitor the ECG continuously at rates above 10 mmol/h.",
            "Check magnesium, kidney function and urine output.",
            "Look at the infusion site.",
        ],
        "refs": ["el_kcl_premix", "el_kcl_uk", "el_kcl_oral", "d05_hhs2024", "el_nice_refeed", "ismp_high", "pi"],
        "check": ["Many paediatric units use lower IV rates (around 0.2 to 0.5 mmol/kg/h) than the SmPC maximum. Follow the local paediatric protocol", "The 2 to 4 hour recheck interval is general teaching"],
    },

    "phosphate": {
        "summary": "Phosphate is given IV or by mouth to correct a low phosphate, which causes weakness, failure to wean from the ventilator, confusion and seizures. This is common in refeeding, recovery from DKA, alcohol use and long ICU stays.",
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
        "pregnancy": [
            "Replacing a deficit is not expected to harm the fetus.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. Phosphorus and potassium are normal parts of milk.",
        ],
        "moa": "It restores phosphate, which is needed for ATP, 2,3-DPG and cell membranes. A low phosphate impairs muscle (including the diaphragm), the release of oxygen from red cells, and nerve function.",
        "adverse": {
            "common": [
                "Phosphate may rise too high, and calcium and magnesium may fall.",
                "The potassium salt may raise potassium.",
                "The sodium salt adds sodium and fluid.",
                "By mouth it may cause diarrhoea and abdominal pain.",
            ],
            "serious": [
                "A rapid or undiluted infusion, or a single dose of 50 mmol or more, can cause arrhythmia and cardiac arrest.",
                "Low calcium can cause symptoms and tetany.",
                "Calcium phosphate can deposit in tissues and injure the kidney.",
                "Calcium phosphate precipitates can cause pulmonary emboli.",
            ],
        },
        "interactions": [
            "It precipitates with fluids that contain calcium in the same line.",
            "Drugs that raise potassium (ACE inhibitors and spironolactone) can cause hyperkalaemia with potassium phosphate.",
            "Antacids with aluminium, calcium or magnesium bind oral phosphate.",
        ],
        "contra": [
            "Do not give it when phosphate is high.",
            "Do not give it in hypercalcaemia or significant hypocalcaemia.",
            "Do not give the potassium salt in hyperkalaemia.",
            "Do not give the sodium salt in hypernatraemia.",
            "Do not give the potassium salt in severe kidney impairment.",
        ],
        "cautions": [
            "Correct calcium before giving phosphate.",
            "Use sodium phosphate if serum potassium is 4 mmol/L or more.",
            "The product contains aluminium, so take care in kidney failure and preterm infants.",
        ],
        "boxed": [],
        "admin": [
            "Always dilute it. Never give it undiluted or as a push.",
            "Infuse usual doses over at least 4 to 6 hours.",
            "For a mild deficit prefer oral or enteral phosphate when the gut works.",
            "Not every Indian hospital stocks IV potassium phosphate. Check the local salts and how many mmol they contain.",
        ],
        "monitor": [
            "Check phosphate, calcium, potassium and magnesium 6 to 12 hours after each dose.",
            "Monitor the ECG with fast infusions that contain potassium.",
            "Check kidney function.",
        ],
        "refs": ["el_kphos", "el_naphos", "el_nice_refeed", "d05_hhs2024", "pi"],
        "check": ["The 6 to 12 hour recheck and 4 to 6 hour infusion duration are general teaching", "Availability of IV phosphate salts in India varies. Confirm the local product"],
    },

    "magnesium-sulfate": {
        "summary": "Magnesium sulfate is the first-line drug to prevent and treat eclamptic seizures, ahead of antiseizure medicines. It also replaces low magnesium and treats torsades de pointes. Routine IV magnesium to prevent delayed ischaemia after aneurysmal SAH is not recommended.",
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
        "paeds_note": "The cited labels give no paediatric doses. Resuscitation guidelines use 25 to 50 mg/kg IV (maximum 2 g) for torsades and severe asthma. Follow the local paediatric protocol.",
        "renal": [
            "Reduce the dose and monitor levels in any kidney impairment.",
            "In eclampsia with severe kidney impairment give no more than 20 g in 48 hours.",
            "It is contraindicated for replacement in severe kidney failure.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It is used in eclampsia because the benefit is clear.",
            "Continuous use beyond 5 to 7 days is linked to low calcium and loss of bone mineral in the fetus.",
        ],
        "lactation": [
            "Milk magnesium rises only briefly after use in labour, so it is compatible with breastfeeding.",
        ],
        "moa": "It blocks calcium entry at NMDA receptors and calcium channels, which raises the seizure threshold and relaxes smooth muscle. It also stabilises cardiac membranes, which suppresses torsades.",
        "adverse": {
            "common": [
                "Flushing, warmth and sweating are common.",
                "Blood pressure may fall slightly.",
                "The IM site may hurt, and the IV site may burn.",
                "Nausea and drowsiness may occur.",
            ],
            "serious": [
                "In magnesium toxicity tendon reflexes go first. Respiratory depression, heart block and cardiac arrest follow.",
                "Calcium can fall.",
                "Use near delivery can make the newborn floppy and depress breathing.",
            ],
        },
        "interactions": [
            "It prolongs the block from non-depolarising neuromuscular blockers.",
            "Nifedipine and other calcium channel blockers can cause hypotension and muscle weakness with it.",
            "Aminoglycosides add to the neuromuscular block.",
            "Opioids, barbiturates and sedatives add to respiratory depression.",
        ],
        "contra": [
            "Do not give it in heart block or myocardial damage.",
            "Do not use it for replacement in severe kidney failure.",
            "Do not give it in myasthenia gravis, where it can bring on a crisis.",
        ],
        "cautions": [
            "Take care in kidney impairment.",
            "Take care in neuromuscular disease.",
            "Avoid it within 2 hours of delivery where possible, and monitor the fetal heart rate.",
        ],
        "boxed": [],
        "admin": [
            "For IV use dilute the 50% solution to 20% or less.",
            "The IV rate is usually no faster than 150 mg/min, except in eclampsia.",
            "In adults the 50% solution may be given IM undiluted, deep into the buttock and often with lidocaine. Dilute it to 20% for children.",
            "Keep calcium gluconate 10% at the bedside.",
        ],
        "monitor": [
            "Before each dose in eclampsia confirm that the patellar reflex is present, that the respiratory rate is at least 16 per minute and that urine output is at least 30 mL/h over 4 hours (WHO).",
            "Check serum magnesium in kidney impairment or during long infusions.",
            "Monitor the fetal heart rate.",
            "If toxicity appears, stop it and give calcium gluconate 1 g IV.",
        ],
        "refs": ["el_mgso4", "d05_mgso4_uk", "d05_who_pe2011", "el_merck_tdp", "aha_sah", "ismp_high", "pi"],
        "check": ["Paediatric 25 to 50 mg/kg dosing is from resuscitation teaching, not the cited labels", "Myasthenia gravis as a contraindication is general teaching. It is not listed in the cited labels", "Monitoring thresholds (reflexes, respiratory rate, urine output) should be matched to the national obstetric protocol in use"],
    },

    "calcium-gluconate": {
        "summary": "Calcium gluconate is given IV to protect the heart in severe hyperkalaemia and to treat symptomatic hypocalcaemia (tetany, seizures and laryngospasm). It is also the antidote for magnesium toxicity and calcium channel blocker poisoning.",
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
        "renal": [
            "Start at the low end, and check calcium every 4 hours.",
            "Watch the balance of calcium and phosphate in chronic kidney disease.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "It crosses the placenta. Use it when the mother needs it, and monitor calcium.",
        ],
        "lactation": [
            "Calcium passes into milk. Usual treatment is compatible with breastfeeding.",
        ],
        "moa": "It raises ionised calcium, which restores the threshold potential of heart and nerve cells. This counters the effect of high potassium or magnesium on the membrane without changing their levels.",
        "adverse": {
            "common": [
                "A fast injection causes flushing, warmth and hypotension.",
                "Bradycardia may occur.",
                "Nausea and a chalky taste may occur.",
                "The injection site may burn.",
            ],
            "serious": [
                "Rapid injection can cause arrhythmia and cardiac arrest, especially in a patient on digoxin.",
                "Leakage outside the vein can cause calcium deposits in the skin and tissue necrosis.",
                "In neonates calcium and ceftriaxone form precipitates that can be fatal.",
                "Calcium can rise too high.",
            ],
        },
        "interactions": [
            "With digoxin it can cause arrhythmia. Give it only if essential, slowly and with ECG monitoring.",
            "Do not give it with ceftriaxone in neonates. In older patients flush the line between the two.",
            "It precipitates with sodium bicarbonate and phosphate in the same line.",
            "It reduces the effect of calcium channel blockers.",
            "Thiazides add to hypercalcaemia.",
        ],
        "contra": [
            "Do not give it in hypercalcaemia.",
            "Do not give it in hypercalciuria.",
            "Do not give it to a neonate who is receiving ceftriaxone.",
            "Do not give it to a patient on digoxin unless IV calcium is essential.",
        ],
        "cautions": [
            "Take care in kidney impairment and sarcoidosis.",
            "Use a large, free-flowing vein. Avoid small hand veins and scalp veins.",
            "Calcium chloride 10% has about three times more calcium per mL, so confirm which salt is meant.",
        ],
        "boxed": [],
        "admin": [
            "The 10% solution holds 2.25 mmol of calcium in 10 mL.",
            "Inject it IV slowly. For an infusion dilute it in sodium chloride 0.9% or glucose 5%.",
            "Do not give it IM to children. IV is preferred in adults too.",
            "Use a separate line, or flush before and after bicarbonate or phosphate.",
        ],
        "monitor": [
            "Monitor the ECG continuously during a bolus.",
            "Check ionised or corrected calcium every 4 to 6 hours during an infusion.",
            "Check magnesium and phosphate.",
            "Look at the infusion site for leakage.",
        ],
        "refs": ["el_cagluc_uk", "el_cagluc_us", "el_ukka_k", "el_stonge_ccb", "pi"],
        "check": ["The 1 g dose for magnesium toxicity follows obstetric practice and is not stated as such in the cited labels"],
    },

    "sodium-bicarbonate": {
        "summary": "Sodium bicarbonate is a hypertonic alkali. It treats poisoning with sodium channel blockers (tricyclics) when the QRS is wide, alkalinises urine in salicylate poisoning, and is used in selected severe metabolic acidosis or cardiac arrest from hyperkalaemia. It is not routine for hyperkalaemia or DKA.",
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
        "renal": [
            "It carries a large sodium load, so use it with care in kidney failure and fluid overload.",
        ],
        "hepatic": [
            "No dose change is needed. Watch sodium and fluid in cirrhosis with ascites.",
        ],
        "pregnancy": [
            "Use it only when it is clearly needed.",
        ],
        "lactation": [
            "There are no data. It is unlikely to affect the infant.",
        ],
        "moa": "It supplies bicarbonate, which buffers hydrogen ions and raises pH. The sodium load and the alkalosis reverse sodium channel blockade in tricyclic poisoning. Alkaline urine traps salicylate, so more is excreted.",
        "adverse": {
            "common": [
                "Potassium falls and sodium rises.",
                "Alkalosis can cause twitching and tetany.",
                "Phlebitis may occur.",
            ],
            "serious": [
                "Fluid overload and pulmonary oedema can occur.",
                "Low calcium can cause tetany.",
                "Leakage outside the vein causes tissue necrosis.",
                "CSF can become paradoxically acidic, and ionised calcium can fall. In neonates rapid hypertonic doses are linked to intracranial bleeding.",
            ],
        },
        "interactions": [
            "It precipitates with calcium salts in the same line.",
            "It inactivates catecholamines (adrenaline, noradrenaline and dobutamine) in the same line.",
            "Alkaline urine speeds the excretion of salicylate, phenobarbital and lithium.",
            "Alkaline urine slows the excretion of amphetamines and quinidine.",
        ],
        "contra": [
            "Do not give it when chloride is lost through vomiting or gastric suction.",
            "Do not give it in hypochloraemic alkalosis from diuretics.",
        ],
        "cautions": [
            "Take care in existing metabolic or respiratory alkalosis.",
            "In hypocalcaemia the alkalosis can trigger tetany, so correct calcium.",
            "Take care in heart failure, oedema and hypernatraemia.",
            "Ventilation must clear the extra CO2.",
            "In raised ICP the sodium load may help, but rapid alkalosis can worsen cerebral vasoconstriction.",
        ],
        "boxed": [],
        "admin": [
            "The 8.4% solution holds 1 mmol/mL. Indian 7.5% ampoules hold about 0.9 mmol/mL, so check the strength.",
            "Use a large vein or central line, and flush before and after other drugs.",
            "Do not run it with calcium or catecholamines in the same line.",
        ],
        "monitor": [
            "During boluses check an arterial or venous gas every 1 to 2 hours.",
            "Check sodium, potassium and ionised calcium.",
            "In poisoning follow the QRS width on the ECG.",
            "In salicylate poisoning check urine pH.",
        ],
        "refs": ["el_bicarb", "el_qpic_bicarb", "el_ukka_k", "d05_hhs2024", "pi"],
        "check": ["Paediatric poisoning doses matching adult mmol/kg are from poisons-centre teaching", "The pH target of 7.45 to 7.55 in tricyclic poisoning is toxicology teaching", "The comment on raised ICP is general teaching, not from a label or guideline"],
    },

    "tolvaptan": {
        "summary": "Tolvaptan is an oral vasopressin V2 receptor antagonist that makes the kidney lose free water, so sodium rises. It is used for hyponatraemia with normal or high volume, such as SIADH, and is started in hospital. It is not for cerebral salt wasting, hypovolaemia or severe symptomatic hyponatraemia.",
        "adult": [
            {"for": "Euvolaemic or hypervolaemic hyponatraemia (SIADH, heart failure)", "routes": [
                {"route": "Oral", "lines": ["15 mg once daily, started in hospital", "After at least 24 hours increase to 30 mg, then up to 60 mg once daily by sodium response", "Do not fluid restrict in the first 24 hours; let the patient drink to thirst", "Maximum 30 days of treatment"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children are not established.",
        "renal": [
            "It is contraindicated in anuria.",
            "It has little effect when CrCl is below 10 mL/min, which has not been studied.",
        ],
        "hepatic": [
            "Avoid it in underlying liver disease, including cirrhosis, because it can injure the liver.",
        ],
        "pregnancy": [
            "Human data are lacking, so avoid it.",
        ],
        "lactation": ["It is not recommended"],
        "moa": "It blocks vasopressin at V2 receptors in the collecting duct, so aquaporin channels are not inserted. Free water is lost (aquaresis) without much sodium.",
        "adverse": {
            "common": [
                "Thirst and a dry mouth are common.",
                "Patients pass a lot of urine, and often.",
                "Weakness and constipation may occur.",
                "Glucose may rise.",
            ],
            "serious": [
                "Correcting sodium too fast can cause osmotic demyelination.",
                "Longer use can injure the liver, and liver failure has occurred.",
                "Dehydration and hypovolaemia can occur.",
                "Potassium can rise.",
            ],
        },
        "interactions": [
            "It is contraindicated with strong CYP3A inhibitors (ketoconazole, clarithromycin and ritonavir).",
            "Avoid moderate CYP3A inhibitors and grapefruit juice.",
            "CYP3A inducers (rifampicin, phenytoin and carbamazepine) reduce its effect.",
            "Levels of P-gp substrates such as digoxin rise.",
            "Avoid hypertonic saline with it, because sodium can be overcorrected.",
        ],
        "contra": [
            "Do not give it when sodium must rise urgently for serious neurological symptoms.",
            "Do not give it in hypovolaemic hyponatraemia, including cerebral salt wasting.",
            "Do not give it to a patient who cannot sense or respond to thirst.",
            "Do not give it in anuria.",
            "Do not give it with a strong CYP3A inhibitor.",
        ],
        "cautions": [
            "After SAH or neurosurgery first exclude hypovolaemia and salt wasting. The American Heart Association guideline on aneurysmal SAH aims for a normal blood volume.",
            "In malnutrition, alcohol use and liver disease correct sodium more slowly.",
            "Take care in patients who cannot drink freely.",
        ],
        "boxed": [
            "Start or restart it only in hospital, with close sodium monitoring. Correcting sodium too fast can cause osmotic demyelination.",
            "The US Samsca label says it is not for autosomal dominant polycystic kidney disease outside its own programme.",
        ],
        "admin": [
            "Give it at the same time each day, with or without food.",
            "Keep water at the bedside.",
            "Correct sodium by no more than 10 mmol/L in the first 24 hours, and 8 mmol/L in each following 24 hours.",
            "In India it is available as 15 mg and 30 mg tablets.",
        ],
        "monitor": [
            "Check serum sodium at 6 and 12 hours, then every day, and more often early on.",
            "Follow volume status and fluid balance.",
            "Check liver tests before and during treatment, and stop it if they rise.",
        ],
        "refs": ["el_samsca", "hypona", "aha_sah", "pi"],
        "check": ["Sodium check times at 6 and 12 hours are general teaching. The label says frequent monitoring", "Indian tablet strengths should be confirmed locally"],
    },

    "sodium-chloride-oral": {
        "summary": "Oral salt tablets replace sodium in salt depletion. They also support serum sodium in SIADH, with fluid restriction or a loop diuretic, and in cerebral salt wasting, with fluids or fludrocortisone.",
        "adult": [
            {"for": "Sodium chloride deficiency and salt wasting", "routes": [
                {"route": "Oral (600 mg tablets, about 10 mmol sodium each)", "lines": ["Prevention: 2.4 to 4.8 g (40 to 80 mmol sodium) per day in divided doses", "Severe depletion or renal salt wasting: up to 12 g (about 200 mmol) per day, with enough fluid"]},
            ]},
            {"for": "SIADH (second line)", "routes": [
                {"route": "Oral", "lines": ["European guideline: oral salt with a low-dose loop diuretic as a second-line option", "Dose by unit protocol and serum sodium"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric dose in the cited SmPC. Doses are weight-based by specialist and unit protocol.",
        "renal": [
            "Use them with care, because kidney failure retains sodium and fluid.",
        ],
        "hepatic": [
            "Avoid them in cirrhosis with ascites, unless salt depletion is clear.",
        ],
        "pregnancy": [
            "There is no specific risk when they replace a deficit.",
        ],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "They add solute and sodium. In SIADH the extra solute makes the kidney pass more free water. In salt wasting they replace the sodium lost in urine.",
        "adverse": {
            "common": [
                "Nausea, vomiting and abdominal cramps may occur.",
                "Patients feel thirsty.",
                "Ankles may swell.",
            ],
            "serious": [
                "Fluid overload and pulmonary oedema can occur in heart or kidney failure.",
                "Sodium can rise too high.",
                "Correcting chronic hyponatraemia too fast can cause osmotic demyelination.",
            ],
        },
        "interactions": [
            "A high salt intake lowers the lithium level.",
            "Corticosteroids and fludrocortisone add to sodium and fluid retention.",
            "Loop diuretics are used with them in SIADH to increase the loss of free water.",
        ],
        "contra": [
            "Do not give them in oedema, heart failure or any state where sodium retention is harmful.",
            "Do not give them in primary or secondary aldosteronism.",
            "Do not give them in hypernatraemia.",
        ],
        "cautions": [
            "Take care in hypertension.",
            "Tell SIADH from cerebral salt wasting before you restrict fluid.",
            "Keep within the limits for correcting sodium.",
        ],
        "boxed": [],
        "admin": [
            "Swallow slow-release tablets whole, each with about 70 mL of water.",
            "Indian plain salt tablets and capsules vary in strength. Work out the mmol of sodium in each tablet (1 g of sodium chloride is about 17 mmol).",
            "Spread doses through the day with meals.",
        ],
        "monitor": [
            "Check serum sodium every day in hospital, and more often early on.",
            "Follow fluid balance, weight and blood pressure.",
            "Look for oedema.",
        ],
        "refs": ["el_slow_na", "hypona", "aha_sah", "pi"],
        "check": ["No label or guideline gives a specific oral salt dose for SIADH or cerebral salt wasting"],
    },

    "furosemide": {
        "summary": "Furosemide is a potent loop diuretic for fluid overload, pulmonary oedema and hyperkalaemia. It is also given with oral salt in SIADH. It is not a recommended treatment for raised ICP, and volume depletion after SAH is harmful.",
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
        "renal": [
            "Higher doses are needed in kidney impairment. Stop it if oliguria and azotaemia worsen.",
            "The risk of hearing damage is higher in severe kidney failure, so give it slowly.",
        ],
        "hepatic": [
            "In cirrhosis with ascites start low and in hospital, because sudden fluid shifts can bring on encephalopathy.",
        ],
        "pregnancy": [
            "It has no proven fetal harm but can reduce blood flow to the placenta, so use it only when needed.",
        ],
        "lactation": [
            "It passes into milk and may suppress the milk supply.",
        ],
        "moa": "It blocks the Na-K-2Cl cotransporter in the thick ascending loop of Henle. Large amounts of sodium, chloride and water are lost, along with potassium, magnesium and calcium.",
        "adverse": {
            "common": [
                "Hypokalaemia, hyponatraemia, hypomagnesaemia and dehydration are common.",
                "Blood pressure may fall on standing.",
                "Uric acid and glucose may rise.",
                "Dizziness and headache may occur.",
            ],
            "serious": [
                "Fast IV doses or kidney failure can lead to tinnitus and deafness.",
                "Severe hypovolaemia and acute kidney injury can occur.",
                "Pancreatitis and interstitial nephritis can occur.",
                "Stevens-Johnson syndrome and other severe skin reactions can occur.",
                "Agranulocytosis and other blood dyscrasias can occur.",
            ],
        },
        "interactions": [
            "Aminoglycosides, cisplatin and vancomycin add to damage to hearing and the kidneys.",
            "It reduces lithium clearance and can cause lithium toxicity.",
            "NSAIDs weaken the diuresis and can injure the kidney.",
            "Hypokalaemia makes digoxin more toxic.",
            "ACE inhibitors and ARBs can cause hypotension with the first dose, and kidney injury.",
            "Phenytoin reduces its effect.",
        ],
        "contra": [
            "Do not give it in anuria.",
            "Do not give it after hypersensitivity to furosemide.",
        ],
        "cautions": [
            "Take care in sulfonamide allergy.",
            "Correct hypovolaemia. After SAH keep the patient euvolaemic.",
            "Take care in gout, diabetes and prostatic obstruction.",
            "Take care in hepatic coma.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV over 1 to 2 minutes, or infuse it no faster than 4 mg/min.",
            "It precipitates in acidic fluids, so dilute it in sodium chloride 0.9% or Hartmann's.",
            "Do not mix it with labetalol, ciprofloxacin or milrinone.",
            "Give oral doses in the morning, so that diuresis does not disturb the night.",
        ],
        "monitor": [
            "Follow urine output, fluid balance and weight.",
            "Check sodium, potassium, magnesium and creatinine every day in hospital.",
            "Check blood pressure lying and standing.",
            "Ask about hearing with high doses.",
        ],
        "refs": ["el_furo_iv", "el_furo_oral", "el_ukka_k", "hypona", "aha_sah", "ismp_lasa", "pi"],
        "check": ["Use in raised ICP is not supported by the guidelines cited. Any such use is local practice"],
    },

    "insulin-regular": {
        "summary": "Regular insulin is short-acting human insulin. It is infused IV for high glucose in the ICU and for DKA, given SC before meals, and given IV with glucose for hyperkalaemia. In the neuro ICU aim for 140 to 180 mg/dL and avoid hypoglycaemia.",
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
        "renal": [
            "Less insulin is cleared, so use lower doses and check glucose more often.",
        ],
        "hepatic": [
            "The liver makes less glucose and clears less insulin, so hypoglycaemia is more likely.",
        ],
        "pregnancy": [
            "Insulin is the preferred glucose-lowering treatment in pregnancy.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. The dose needed often falls after delivery.",
        ],
        "moa": "It binds insulin receptors, which moves glucose and potassium into cells, stops the liver releasing glucose, and suppresses lipolysis and ketone formation.",
        "adverse": {
            "common": [
                "Glucose and potassium may fall too low.",
                "SC use can cause lipodystrophy and reactions at the site.",
                "Weight gain and oedema may occur.",
            ],
            "serious": [
                "Severe hypoglycaemia can cause seizures, coma or brain injury.",
                "During IV therapy severe hypokalaemia can cause arrhythmia.",
                "Anaphylaxis is rare.",
                "Children with DKA can develop cerebral oedema, which is linked to fluids and treatment.",
            ],
        },
        "interactions": [
            "Corticosteroids, adrenaline and thiazides raise glucose.",
            "Beta blockers mask hypoglycaemia.",
            "Sulfonylureas, alcohol and quinolones add to hypoglycaemia.",
            "If feeds or dextrose stop while the infusion runs, glucose falls.",
        ],
        "contra": [
            "Do not give it in hypoglycaemia.",
            "Do not give it after hypersensitivity to the product.",
        ],
        "cautions": [
            "Take care in kidney or liver impairment.",
            "Take care when enteral or parenteral feeds are interrupted.",
            "Brain-injured patients tolerate hypoglycaemia poorly.",
        ],
        "boxed": [],
        "admin": [
            "Prescribe it in units, never in mL, and write the word units in full.",
            "India sells U-40 and U-100 vials, so match the syringe to the strength.",
            "Prime the IV tubing with the infusion, because insulin binds to it.",
            "Give SC doses 30 minutes before meals.",
        ],
        "monitor": [
            "On an IV infusion check capillary glucose every hour, and every 2 hours when stable.",
            "In DKA and on an infusion check potassium every 2 to 4 hours.",
            "In DKA check ketones and venous gas.",
            "Note the timing of feeds and steroids.",
        ],
        "refs": ["el_humulin", "el_ada_hosp", "el_nicesugar", "d05_hhs2024", "d05_ispad2022", "el_ukka_k", "el_stonge_ccb", "ismp_high", "pi"],
        "check": ["Hourly then 2-hourly glucose checks are protocol practice, not label text"],
    },

    "glucose-iv": {
        "summary": "Concentrated IV glucose treats hypoglycaemia and accompanies insulin in hyperkalaemia. In brain injury use isotonic maintenance fluids. Give concentrated glucose only for a proven low glucose, and give thiamine first to patients at risk.",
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
        "renal": [
            "No dose change is needed. Watch fluid and sodium.",
        ],
        "hepatic": [
            "Liver failure causes hypoglycaemia, so continuous glucose may be needed.",
        ],
        "pregnancy": [
            "It is safe when needed. High glucose in the mother at delivery causes hypoglycaemia in the newborn.",
        ],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "It supplies glucose directly, which is the main fuel for the brain, and restores blood glucose within minutes. With insulin it drives potassium into cells while preventing hypoglycaemia.",
        "adverse": {
            "common": [
                "Glucose rises and appears in the urine.",
                "The 50% solution can cause phlebitis and pain.",
                "Potassium and phosphate may fall.",
            ],
            "serious": [
                "Hypotonic fluids that contain glucose can cause hyponatraemia and cerebral oedema.",
                "Concentrated solutions damage tissue if they leak outside the vein.",
                "Given before thiamine in a deficient patient, it can cause Wernicke encephalopathy.",
                "A hyperosmolar state and refeeding syndrome can occur.",
            ],
        },
        "interactions": [
            "After insulin or a sulfonylurea, treated hypoglycaemia may return.",
            "Corticosteroids worsen hyperglycaemia.",
            "Do not give blood products through the same line, because the cells haemolyse and clump.",
        ],
        "contra": [
            "The 50% label excludes intracranial or intraspinal haemorrhage, unless you are treating hypoglycaemia.",
            "Do not give it in severe dehydration.",
            "In alcohol withdrawal do not give it before thiamine.",
        ],
        "cautions": [
            "In raised ICP and cerebral oedema avoid it as a maintenance fluid.",
            "Take care in diabetes and stress hyperglycaemia.",
            "When refeeding is a risk, start slowly and give thiamine.",
        ],
        "boxed": [],
        "admin": [
            "Give 50% into a large or central vein, at no more than 0.5 g/kg/h.",
            "Give thiamine 100 mg IV before glucose to malnourished or alcohol-dependent patients.",
            "Check the strength before giving it (10%, 25% or 50%).",
        ],
        "monitor": [
            "Check capillary glucose 15 minutes after treatment, then every hour until stable.",
            "During infusions check sodium, potassium and phosphate.",
            "Look at the infusion site.",
        ],
        "refs": ["el_d50", "el_ada_hosp", "el_ukka_k", "d05_hhs2024", "ismp_high", "pi"],
        "check": ["Paediatric 2 mL/kg of 10% glucose is standard resuscitation teaching, not a label dose", "Thiamine 100 mg before glucose is general teaching. Dosing differs by protocol"],
    },

    "albumin": {
        "summary": "Human albumin is a colloid made from plasma. It is used for hypovolaemia in selected patients, large-volume paracentesis, and low albumin with oedema. Avoid it for resuscitation in traumatic brain injury, where mortality was higher in SAFE-TBI.",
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
        "renal": [
            "No dose change is needed. Watch for fluid overload.",
        ],
        "hepatic": [
            "No dose change is needed. Its main uses in cirrhosis follow hepatology guidance.",
        ],
        "pregnancy": [
            "There are no data, so use it when it is clearly needed.",
        ],
        "lactation": [
            "There are no data. It is a normal plasma protein.",
        ],
        "moa": "It raises plasma oncotic pressure and holds fluid in the circulation. The 20 to 25% solution draws in about 3 to 4 times its own volume from tissue fluid.",
        "adverse": {
            "common": [
                "Fever, chills and flushing may occur.",
                "Nausea may occur.",
                "Urticaria may appear.",
            ],
            "serious": [
                "Fluid overload and pulmonary oedema can occur.",
                "Anaphylaxis can occur.",
                "Diluting it with sterile water causes haemolysis.",
                "Mortality was higher when it was used for resuscitation in TBI.",
            ],
        },
        "interactions": [
            "It has few drug interactions.",
            "When albumin rises, less of a highly protein-bound drug is free.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to albumin or its stabilisers.",
            "Do not give it in severe anaemia, or in heart failure with a normal or high blood volume.",
        ],
        "cautions": [
            "Avoid it for resuscitation in traumatic brain injury.",
            "In aneurysmal SAH the American Heart Association 2023 guideline notes cardiac complications that depend on the dose.",
            "Take care in heart failure and pulmonary oedema.",
            "It is made from plasma, so it may transmit infection.",
        ],
        "boxed": [],
        "admin": [
            "Never dilute the 20 to 25% solution with sterile water, which causes fatal haemolysis. Use sodium chloride 0.9% or glucose 5%.",
            "In a patient with normal blood volume give the 20 to 25% solution no faster than 1 mL/min.",
            "Use it within 4 hours of opening.",
            "India mainly stocks 20% (100 mL = 20 g) and 5%. It is costly, so keep it for uses with evidence.",
        ],
        "monitor": [
            "Check blood pressure and heart rate, and look for fluid overload.",
            "Check haemoglobin, which falls by dilution.",
            "Check serum albumin when you are treating a low albumin.",
        ],
        "refs": ["el_flexbumin", "el_alb5", "el_safe_tbi", "aha_sah", "pi"],
        "check": ["The 6 to 8 g per litre paracentesis range is from hepatology practice. The 5% label gives 8 g per litre"],
    },

    "cabergoline": {
        "summary": "Cabergoline is a long-acting ergot dopamine agonist. It is the first-line treatment for most prolactinomas, including macroadenomas with visual loss. It also stops lactation and is added to other treatment in acromegaly.",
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
        "hepatic": [
            "Use lower doses in severe liver impairment (Child-Pugh C). The UK label lists hepatic insufficiency as a contraindication.",
        ],
        "pregnancy": [
            "Stop it when pregnancy is confirmed, unless a macroadenoma still needs control. The UK advice is to stop a month before planned conception.",
        ],
        "lactation": [
            "It suppresses lactation, so women who wish to breastfeed should not take it.",
        ],
        "moa": "It stimulates D2 receptors on the pituitary cells that make prolactin, which lowers prolactin and shrinks prolactinomas. Its long half-life allows weekly dosing.",
        "adverse": {
            "common": [
                "Nausea, constipation and abdominal pain are common.",
                "Headache, dizziness and tiredness may occur.",
                "Blood pressure may fall on standing.",
                "Mood may change, and depression may occur.",
            ],
            "serious": [
                "Heart valves can become fibrosed, mainly at the doses used in Parkinson's disease.",
                "Lung, pleural, pericardial or retroperitoneal fibrosis can occur.",
                "Impulse control disorders such as gambling or hypersexuality can occur.",
                "When an invasive macroadenoma shrinks, CSF can leak from the nose.",
                "Sleep can come on suddenly.",
            ],
        },
        "interactions": [
            "Antipsychotics, metoclopramide and other dopamine antagonists reduce its effect.",
            "Macrolides and other CYP3A4 inhibitors raise its level.",
            "Avoid other ergot alkaloids.",
            "Antihypertensives add to the fall in blood pressure on standing.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to ergot derivatives.",
            "Do not give it long term when echocardiography shows valve disease.",
            "Do not give it after fibrotic disorders.",
            "Do not give it in uncontrolled hypertension or pre-eclampsia.",
            "Do not give it after puerperal psychosis.",
        ],
        "cautions": [
            "Take care in Raynaud's phenomenon, peptic ulcer and psychiatric history.",
            "In invasive macroadenoma warn the patient about a clear nasal drip.",
            "Warn about symptoms of poor impulse control.",
        ],
        "boxed": [],
        "admin": [
            "Give it with food to reduce nausea, and start at bedtime.",
            "The dose is weekly, not daily. Indian brands (for example Cabgolin) come as 0.25 and 0.5 mg tablets.",
            "On long-term treatment do an echocardiogram at baseline and periodically.",
        ],
        "monitor": [
            "Check prolactin 1 month after each dose change.",
            "For macroadenomas do an MRI at about 3 months. Check visual fields if the chiasm is involved.",
            "On prolonged treatment do an echocardiogram every 1 to 2 years.",
            "Ask about mood and impulse control.",
        ],
        "refs": ["ne_dostinex_pi", "ne_dostinex_smpc", "ne_melmed2011", "ne_hermann2025", "pi"],
        "check": ["Echocardiography interval varies between guidelines. Confirm with local endocrine practice"],
    },

    "bromocriptine": {
        "summary": "Bromocriptine is a short-acting ergot dopamine agonist. It treats high prolactin, especially when pregnancy is planned, acromegaly and Parkinson's disease. It is also used off-label for neuroleptic malignant syndrome.",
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
        "hepatic": [
            "The liver metabolises most of it, so use lower doses in liver impairment.",
        ],
        "pregnancy": [
            "Of the dopamine agonists it has the most pregnancy data. It is usually stopped once pregnancy is confirmed.",
            "Restart it if a macroprolactinoma grows and causes symptoms in pregnancy.",
        ],
        "lactation": [
            "It suppresses lactation, so avoid it during breastfeeding. It is not used routinely to stop milk after birth.",
        ],
        "moa": "It stimulates D2 receptors, which lowers prolactin and, in acromegaly, also growth hormone. In neuroleptic malignant syndrome it restores dopamine tone in the hypothalamus and basal ganglia.",
        "adverse": {
            "common": [
                "Nausea, vomiting and constipation are common.",
                "Headache, dizziness and drowsiness may occur.",
                "Blood pressure may fall on standing, especially with the first dose.",
                "The nose may be blocked.",
            ],
            "serious": [
                "After childbirth hypertension, stroke, seizures and MI can occur.",
                "Psychosis, hallucinations and confusion can occur.",
                "Long use can cause pleuropulmonary and retroperitoneal fibrosis.",
                "Impulse control disorders can occur.",
                "With large tumours CSF can leak from the nose.",
            ],
        },
        "interactions": [
            "Antipsychotics and metoclopramide reduce its effect.",
            "Macrolides and CYP3A4 inhibitors raise its level.",
            "Other ergot alkaloids and triptans can cause vasospasm with it.",
            "Alcohol makes it harder to tolerate.",
        ],
        "contra": [
            "Do not give it in uncontrolled hypertension.",
            "Do not give it after hypersensitivity to ergot alkaloids.",
            "Do not give it in hypertensive disorders of pregnancy or after childbirth.",
            "Do not give it in severe psychotic disorders.",
        ],
        "cautions": [
            "Take care in cardiovascular disease and with a psychiatric history.",
            "Take care in peptic ulcer.",
            "In macroadenoma check visual fields through pregnancy.",
        ],
        "boxed": [],
        "admin": [
            "Always give it with food, and start at bedtime.",
            "Increase it slowly to limit nausea and dizziness.",
            "Patients who do not respond to it or cannot tolerate it should usually switch to cabergoline.",
        ],
        "monitor": [
            "After dose changes check prolactin, or IGF-1 and GH.",
            "Check blood pressure, including on standing.",
            "In macroadenoma check visual fields and MRI.",
            "Follow mental state.",
        ],
        "refs": ["p3_strawn2007", "ne_parlodel_pi", "ne_melmed2011", "ne_katznelson2014", "pi"],
        "check": ["NMS dosing is off-label and based on case series and a published treatment table", "Confirm the 11 to 15 year paediatric range against the current Parlodel label"],
    },

    "octreotide": {
        "summary": "Octreotide is a somatostatin analogue for acromegaly that surgery did not cure, TSH-secreting adenomas and neuroendocrine tumours. In ICU it treats variceal bleeding and hypoglycaemia caused by a sulfonylurea.",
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
        "renal": [
            "In kidney failure on dialysis start LAR at 10 mg every 4 weeks.",
        ],
        "hepatic": [
            "In cirrhosis start LAR at 10 mg every 4 weeks.",
        ],
        "pregnancy": [
            "Data are limited. Stop it if pregnancy occurs unless it is clearly needed.",
        ],
        "lactation": ["This is not known, so avoid breastfeeding"],
        "moa": "It binds somatostatin receptors, mainly SSTR2 and SSTR5, and inhibits growth hormone, TSH, insulin, glucagon and gut hormones. It also reduces splanchnic blood flow and portal pressure.",
        "adverse": {
            "common": [
                "Diarrhoea, abdominal pain, nausea, wind and poor fat absorption may occur.",
                "Blood glucose may rise or fall.",
                "The injection site may hurt.",
                "Headache may occur.",
            ],
            "serious": [
                "Long-term use can cause gallstones and biliary sludge.",
                "Bradycardia and conduction disturbance can occur.",
                "Hypothyroidism can occur.",
                "Pancreatitis can occur.",
                "Long use can cause vitamin B12 deficiency.",
            ],
        },
        "interactions": [
            "It reduces ciclosporin absorption, so levels drop.",
            "Doses of insulin and oral hypoglycaemic drugs need changing.",
            "Beta blockers and calcium channel blockers add to bradycardia.",
            "It raises bromocriptine levels.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to octreotide or its excipients.",
        ],
        "cautions": [
            "Take care in gallbladder disease.",
            "Take care in diabetes.",
            "Take care in bradycardia or conduction disease.",
            "Routine use before surgery for acromegaly is not advised, except in severe airway or cardiac disease.",
        ],
        "boxed": [],
        "admin": [
            "For SC use rotate sites, and warm it to room temperature.",
            "LAR is reconstituted and given by trained staff as a deep gluteal IM injection, never IV or SC.",
            "Short-acting ampoules (50 and 100 micrograms) and LAR are available in India.",
            "Do not confuse Sandostatin with Sandimmune (ciclosporin).",
        ],
        "monitor": [
            "Check GH and IGF-1 at 3 months and after dose changes.",
            "Check glucose, thyroid function and heart rate.",
            "If there are symptoms do a gallbladder ultrasound.",
            "On long-term use check vitamin B12 periodically.",
        ],
        "refs": ["ne_sandostatin_lar_pi", "ne_sandostatin_lar_smpc", "ne_katznelson2014", "d05_baveno7", "ismp_lasa", "pi"],
        "check": ["Variceal bleeding dose (50 micrograms bolus then 50 micrograms/h) is standard practice. Baveno VII advises vasoactive drugs for 2 to 5 days without giving the dose", "Sulfonylurea-induced hypoglycaemia use (50 to 100 micrograms SC every 6 to 12 hours) is off-label teaching and is not listed above"],
    },

    "lanreotide": {
        "summary": "Lanreotide is a long-acting somatostatin analogue given by deep SC injection every 4 weeks. It treats acromegaly, gastroenteropancreatic neuroendocrine tumours and carcinoid syndrome. Its effects and cautions are those of octreotide.",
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
        "renal": [
            "In acromegaly with CrCl below 60 mL/min start at 60 mg every 4 weeks.",
            "For tumours no change is needed.",
        ],
        "hepatic": [
            "In acromegaly with Child-Pugh B or C start at 60 mg every 4 weeks.",
        ],
        "pregnancy": ["Data are limited, so use it only if it is clearly needed"],
        "lactation": ["This is not known, so avoid breastfeeding"],
        "moa": "It binds somatostatin receptors SSTR2 and SSTR5. This lowers GH, IGF-1 and gut hormone release, and slows the growth of neuroendocrine tumours.",
        "adverse": {
            "common": [
                "Diarrhoea, abdominal pain, nausea and wind are common.",
                "The injection site may hurt or form nodules.",
                "Blood glucose may rise or fall.",
                "Headache may occur.",
            ],
            "serious": [
                "Gallstones and biliary complications can occur.",
                "Bradycardia can occur.",
                "Hypothyroidism can occur.",
                "Pancreatitis can occur.",
            ],
        },
        "interactions": [
            "It lowers ciclosporin levels.",
            "Adjust insulin and oral hypoglycaemic drugs.",
            "Beta blockers and other drugs that slow the heart add to bradycardia.",
            "It raises bromocriptine levels.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to lanreotide or its excipients.",
        ],
        "cautions": [
            "Take care in gallbladder disease.",
            "Take care in diabetes.",
            "Take care in bradycardia or heart disease.",
        ],
        "boxed": [],
        "admin": [
            "Inject it deep SC into the upper outer buttock, on alternate sides.",
            "Let the prefilled syringe reach room temperature for 30 minutes.",
            "Do not reconstitute or dilute it.",
            "Its availability in India is limited, so check the local supplier.",
        ],
        "monitor": [
            "Check GH and IGF-1 after 3 months and after dose changes.",
            "Check glucose and thyroid function.",
            "Check the heart rate.",
            "If there are symptoms do a gallbladder ultrasound.",
        ],
        "refs": ["ne_somatuline_pi", "ne_lanreotide_cipla_pi", "ne_katznelson2014", "pi"],
        "check": ["Indian availability of lanreotide should be confirmed locally"],
    },
}
