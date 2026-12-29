# -*- coding: utf-8 -*-
"""Full drug pages, batch d09: headache preventives, neuropathic pain and spasticity drugs, ICU antipsychotics,
acetazolamide, gut protection and antiemetics, antiplatelets. Written in our own words from the cited sources."""

SOURCES = {
    "d09_lioresal_uk": "Lioresal (baclofen) 10 mg tablets SmPC, Novartis Pharmaceuticals UK, electronic Medicines Compendium, revised 22 Jun 2026.",
    "d09_haloperidol_tab": "Haloperidol tablets USP prescribing information (Mylan source label, repackaged by A-S Medication Solutions), DailyMed setid 6b9b2f65-b953-46e2-a5ef-20f1854857e7, updated Sep 2018.",
    "d09_methycobal_inj": "Methycobal (mecobalamin) Injection 500 micrograms package insert, Eisai Co. (manufactured by Nipro Pharma, Japan), revised Jul 2017.",
    "d09_rozebalamin_pmda": "Pharmaceuticals and Medical Devices Agency, Japan. Report on the deliberation results and review report: Rozebalamin for Injection 25 mg (mecobalamin), Eisai Co.; review report 8 Aug 2024, approval deliberation 3 Sep 2024.",
    "d09_mhra_pregabalin": "Medicines and Healthcare products Regulatory Agency. Pregabalin (Lyrica): findings of safety study on risks during pregnancy. Drug Safety Update volume 15 issue 9, 19 Apr 2022.",
    "d09_mhra_ondansetron": "Medicines and Healthcare products Regulatory Agency. Ondansetron: small increased risk of oral clefts following use in the first 12 weeks of pregnancy. Drug Safety Update volume 13 issue 6, 27 Jan 2020.",
    "d09_fda_nsaid20": "US Food and Drug Administration. Drug Safety Communication: FDA recommends avoiding use of NSAIDs in pregnancy at 20 weeks or later because they can result in low amniotic fluid. 15 Oct 2020.",
}

_SUICIDE = "Antidepressants raise the risk of suicidal thoughts and behaviour in children, adolescents and young adults; watch all patients for worsening mood"
_DEMENTIA = "Antipsychotics raise the risk of death in older people with dementia-related psychosis; not approved for that use"

DETAIL = {
    "erenumab": {
        "summary": "Fully human monoclonal antibody against the CGRP receptor, given as a monthly subcutaneous injection to prevent episodic and chronic migraine after oral preventives have failed.",
        "adult": [
            {"for": "Migraine prevention (episodic or chronic)", "routes": [
                {"route": "SC injection (prefilled pen or syringe)", "lines": ["70 mg once a month", "Increase to 140 mg once a month if response to 70 mg is not enough", "Judge benefit after about 3 months using a headache diary"]},
            ]},
            {"for": "When to start", "routes": [
                {"route": "Guideline criteria", "lines": ["American Headache Society 2021: after failure or intolerance of 8-week trials of at least 2 established oral preventives", "SIGN 155: chronic migraine, after medication overuse is dealt with and at least 3 oral preventives have failed"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established; specialist use only.",
        "renal": ["No dose change is needed in mild or moderate impairment", "Not studied when eGFR is below 30 mL/min/1.73 m2"],
        "hepatic": ["No dose change is expected to be needed, although this has not been formally studied"],
        "pregnancy": ["No adequate human data; monkey studies showed no harm", "SIGN 155 advises avoiding CGRP antibodies in pregnancy and stopping them 6 months before trying to conceive"],
        "lactation": ["Unknown whether it enters breast milk; SIGN 155 advises avoiding while breastfeeding"],
        "moa": "Binds the CGRP receptor and stops CGRP, released from trigeminal nerve endings, from activating it. This damps neurogenic vasodilation and pain signalling thought to drive migraine attacks.",
        "adverse": {
            "common": ["Local: injection-site pain, redness or swelling", "Gut: constipation, more often at 140 mg", "Musculoskeletal: muscle cramps and spasms"],
            "serious": ["Constipation with serious complications, some needing surgery", "New or worse hypertension, sometimes needing treatment", "Hypersensitivity: rash, angioedema, anaphylaxis, sometimes days after injection", "Raynaud's phenomenon, new or worse"],
        },
        "interactions": ["Opioids, anticholinergics and other constipating drugs: higher risk of serious constipation", "Drugs that raise blood pressure: watch for hypertension", "No cytochrome P450 interactions expected"],
        "contra": ["Serious hypersensitivity to erenumab or an excipient"],
        "cautions": ["Existing severe constipation or a gut motility disorder", "Uncontrolled hypertension or cardiovascular disease", "Raynaud's phenomenon or other vasospastic disease"],
        "boxed": [],
        "admin": ["Let the pen sit at room temperature for at least 30 minutes; do not warm or shake", "Inject into abdomen, thigh or upper arm, avoiding tender, bruised or scarred skin", "Can be kept at room temperature for up to 7 days", "Missed dose: give as soon as possible, then monthly from that date"],
        "monitor": ["Blood pressure before starting and at follow-up", "Bowel habit", "Headache diary: monthly migraine days and acute medicine use"],
        "refs": ["mi_aimovig", "mi_ahs2021", "mi_sign155"],
        "check": [],
    },

    "galcanezumab": {
        "summary": "Humanised monoclonal antibody that binds the CGRP ligand. Given by monthly subcutaneous injection to prevent migraine and, at a higher dose, to cut attack frequency in episodic cluster headache.",
        "adult": [
            {"for": "Migraine prevention", "routes": [
                {"route": "SC injection (120 mg pen)", "lines": ["Loading dose 240 mg (two 120 mg injections) on day 1", "Then 120 mg once a month", "Review benefit after about 3 months"]},
            ]},
            {"for": "Episodic cluster headache", "routes": [
                {"route": "SC injection (100 mg syringes)", "lines": ["300 mg (three 100 mg injections) at the start of the cluster period", "Repeat 300 mg monthly until the cluster period ends"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established.",
        "renal": ["No dose change is needed in mild or moderate impairment", "Not studied when CrCl is below 30 mL/min"],
        "hepatic": ["No dose change is expected to be needed, although this has not been formally studied"],
        "pregnancy": ["No adequate human data; animal studies showed no harm", "SIGN 155 advises avoiding in pregnancy and stopping 6 months before conception"],
        "lactation": ["No data on transfer into milk; SIGN 155 advises avoiding while breastfeeding"],
        "moa": "Binds circulating CGRP and stops it reaching its receptor, reducing trigeminovascular activation. Unlike erenumab, it targets the ligand, not the receptor.",
        "adverse": {
            "common": ["Local: injection-site pain and redness (most common)", "Skin: itching at the site", "Dizziness and constipation, less often"],
            "serious": ["Hypersensitivity: urticaria, dyspnoea, anaphylaxis, sometimes days later", "Constipation with serious complications", "New or worse hypertension", "Raynaud's phenomenon; stop if it appears"],
        },
        "interactions": ["Cleared like endogenous IgG, so cytochrome P450 interactions are not expected", "Drugs that raise blood pressure: watch for hypertension", "Opioids and anticholinergics: watch for constipation"],
        "contra": ["Serious hypersensitivity to galcanezumab or an excipient"],
        "cautions": ["Check the indication and pen strength: migraine and cluster doses differ", "Raynaud's phenomenon or vasospastic disease", "Uncontrolled hypertension"],
        "boxed": [],
        "admin": ["Leave at room temperature for 30 minutes before injecting; do not warm or shake", "Sites: abdomen, thigh, back of upper arm or buttock", "Missed dose: give as soon as possible, then monthly from that date"],
        "monitor": ["Blood pressure", "Symptoms of Raynaud's phenomenon and constipation", "Headache or cluster attack diary"],
        "refs": ["mi_emgality", "mi_ahs2021", "mi_sign155"],
        "check": [],
    },

    "onabotulinumtoxina": {
        "summary": "Botulinum toxin type A injected into muscle to prevent headache in chronic migraine and to treat focal spasticity, cervical dystonia and blepharospasm. Units are specific to this product.",
        "adult": [
            {"for": "Chronic migraine (15 or more headache days a month)", "routes": [
                {"route": "IM, PREEMPT protocol", "lines": ["155 units as 5 units (0.1 mL) at each of 31 sites in 7 head and neck muscle groups", "Repeat every 12 weeks", "Reconstitute 100 units in 2 mL or 200 units in 4 mL of 0.9% sodium chloride"]},
            ]},
            {"for": "Upper or lower limb spasticity", "routes": [
                {"route": "IM, guided by EMG, ultrasound or stimulation", "lines": ["Upper limb: 75 to 400 units divided among chosen muscles", "Lower limb: 300 to 400 units divided among 5 muscles", "Re-treat no sooner than 12 weeks"]},
            ]},
            {"for": "Cervical dystonia", "routes": [
                {"route": "IM", "lines": ["Dose individualised; start lower in toxin-naive patients", "Keep sternocleidomastoid dose at 100 units or less to limit dysphagia"]},
            ]},
            {"for": "Maximum dose, adults", "routes": [
                {"route": "All indications combined", "lines": ["No more than 400 units in any 3-month period"]},
            ]},
        ],
        "paeds": [
            {"for": "Spasticity (2 years and older)", "routes": [
                {"route": "IM", "lines": ["Upper limb: 3 to 6 units/kg per session, capped at the lower of 6 units/kg or 200 units", "Lower limb: 4 to 8 units/kg per session, capped at the lower of 8 units/kg or 300 units", "Total in 3 months: no more than the lower of 10 units/kg or 340 units"]},
            ]},
            {"for": "Neurogenic detrusor overactivity (5 years and older)", "routes": [
                {"route": "Intradetrusor", "lines": ["34 kg or more: 200 units", "Under 34 kg: 6 units/kg"]},
            ]},
        ],
        "paeds_note": "Blepharospasm is licensed from 12 years; chronic migraine and cervical dystonia are adult indications only.",
        "renal": ["No dose change; systemic exposure is negligible"],
        "hepatic": ["No dose change; systemic exposure is negligible"],
        "pregnancy": ["Animal data suggest possible fetal harm; avoid unless clearly needed"],
        "lactation": ["Unknown whether it enters milk; systemic levels are undetectable, so transfer is unlikely"],
        "moa": "Enters cholinergic nerve terminals and cleaves SNAP-25, blocking acetylcholine release and weakening the injected muscle for about 3 months. In chronic migraine it may also reduce release of pain peptides from sensory nerves.",
        "adverse": {
            "common": ["Musculoskeletal: neck pain and local weakness after migraine injections", "Eyes: ptosis after forehead injections", "Headache or migraine flare in the first week", "Local: pain or bruising at the site"],
            "serious": ["Spread of toxin effect: generalised weakness, diplopia, dysphagia, dysarthria or breathing difficulty, hours to weeks later", "Aspiration pneumonia from dysphagia, especially after neck injections", "Hypersensitivity, including anaphylaxis", "Urinary retention after intradetrusor injection"],
        },
        "interactions": ["Aminoglycosides and other drugs that impair neuromuscular transmission: stronger effect", "Neuromuscular blockers and muscle relaxants: additive weakness", "Another botulinum toxin product within a few months: excessive weakness"],
        "contra": ["Hypersensitivity to any botulinum toxin product or excipient", "Infection at the planned injection site", "Intradetrusor use with urinary tract infection or urinary retention"],
        "cautions": ["Myasthenia gravis, Lambert-Eaton syndrome or motor neurone disease: higher risk of severe weakness", "Existing dysphagia or poor respiratory reserve", "Not for episodic migraine (fewer than 15 headache days a month)"],
        "boxed": ["Distant spread of toxin effect can cause swallowing and breathing problems that may be fatal, hours to weeks after injection"],
        "admin": ["Prescribe in onabotulinumtoxinA units by brand; never convert to another toxin's units", "Use a fine needle (30 gauge for migraine sites)", "Discard reconstituted toxin after 24 hours (refrigerated)", "Only trained injectors should give it"],
        "monitor": ["Swallowing, speech and breathing after injection, especially with neck or high doses", "Headache diary before each 12-weekly cycle", "Spasticity scores and function at review"],
        "refs": ["mi_botox", "mi_sign155", "mi_nice_cg150"],
        "check": ["The 24-hour discard time and needle size follow the US label; confirm against the product in use"],
    },

    "verapamil": {
        "summary": "Calcium-channel blocker that slows AV conduction. In neurology it is the main preventive for cluster headache (off-label) and is given intra-arterially for cerebral vasospasm; otherwise used for hypertension, angina and arrhythmias.",
        "adult": [
            {"for": "Cluster headache prevention (off-label)", "routes": [
                {"route": "Oral", "lines": ["Usual start 80 mg three times daily (or 240 mg/day)", "Increase by 80 mg every 1 to 2 weeks, with an ECG before each rise", "Doses up to 960 mg/day are used under specialist care", "Stop rising if PR interval lengthens or heart rate falls below 50/min"]},
            ]},
            {"for": "Cerebral vasospasm after subarachnoid haemorrhage (off-label)", "routes": [
                {"route": "Intra-arterial, neurointerventional", "lines": ["Given by slow infusion into the affected vessel per local protocol", "Watch blood pressure and ICP during infusion"]},
            ]},
            {"for": "Hypertension and angina (licensed)", "routes": [
                {"route": "Oral modified-release", "lines": ["Hypertension: 240 mg once daily; up to 480 mg/day in 2 doses", "Angina: 240 mg twice daily (UK SmPC)"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No paediatric headache dose; use in children (mainly for arrhythmia) is specialist only.",
        "renal": ["No routine dose change; use with care", "Haemodialysis does not remove it"],
        "hepatic": ["Clearance falls and half-life lengthens", "Start at the lowest dose and increase slowly"],
        "pregnancy": ["Crosses the placenta; use only if the benefit is clear, avoiding the first trimester where possible"],
        "lactation": ["Passes into breast milk; use only if essential"],
        "moa": "Blocks L-type calcium channels in the heart and arterial smooth muscle, slowing the sinus and AV nodes and dilating arteries. How it prevents cluster attacks is unclear; a hypothalamic or circadian effect is proposed.",
        "adverse": {
            "common": ["Gut: constipation (very common)", "Cardiovascular: bradycardia, hypotension, ankle oedema", "Nervous system: dizziness, headache, flushing", "Mouth: gingival hyperplasia with long use"],
            "serious": ["AV block of any degree, sometimes appearing months into high-dose treatment", "Heart failure worsening", "Severe hypotension, especially with IV or intra-arterial use", "Raised liver enzymes, rarely hepatitis"],
        },
        "interactions": ["Beta-blockers: AV block and bradycardia; never give IV beta-blockers with verapamil", "Carbamazepine: levels rise, causing ataxia and diplopia", "Simvastatin, atorvastatin, lovastatin: higher statin levels, myopathy", "Digoxin, ciclosporin, tacrolimus, colchicine: levels rise", "Dabigatran and other DOACs: more bleeding", "Rifampicin, phenytoin: lower verapamil levels", "Lithium: neurotoxicity", "Grapefruit juice: raises levels"],
        "contra": ["Cardiogenic shock, or acute MI with hypotension, bradycardia or heart failure", "Second or third degree AV block or sick sinus syndrome without a pacemaker", "Uncompensated heart failure", "Heart rate under 50/min or systolic BP under 90 mmHg", "AF or flutter with an accessory pathway (WPW)", "With ivabradine"],
        "cautions": ["First degree AV block", "Neuromuscular disease (myasthenia, Duchenne): may worsen weakness", "Long-term high doses: AV block can appear late, so keep checking ECGs"],
        "boxed": [],
        "admin": ["Swallow modified-release tablets whole", "For cluster headache, immediate-release tablets in 3 doses are often used for titration", "Avoid grapefruit juice"],
        "monitor": ["ECG at baseline, before each dose rise and periodically on maintenance (PR interval)", "Heart rate and blood pressure", "Carbamazepine level if taken together"],
        "refs": ["r3n_securon", "r3n_nice_cg150"],
        "check": ["Cluster headache titration (80 mg steps, up to 960 mg/day) is specialist practice, not a labelled dose", "Intra-arterial vasospasm dosing varies by centre; follow the local neurointerventional protocol"],
    },

    "indometacin": {
        "summary": "Non-selective NSAID. In headache practice a complete response to indometacin defines paroxysmal hemicrania and hemicrania continua; it is also used for arthritis and gout.",
        "adult": [
            {"for": "Paroxysmal hemicrania or hemicrania continua (diagnostic trial, off-label)", "routes": [
                {"route": "Oral", "lines": ["Start at least 150 mg/day in divided doses (ICHD-3)", "Increase to 225 mg/day if needed to confirm response", "Once controlled, find the lowest dose that keeps attacks away", "Give with food and a proton pump inhibitor"]},
            ]},
            {"for": "Arthritis, ankylosing spondylitis", "routes": [
                {"route": "Rectal suppository", "lines": ["100 mg at night, repeated in the morning if needed"]},
                {"route": "Oral capsules", "lines": ["50 to 200 mg/day in divided doses with food"]},
            ]},
            {"for": "Acute gout", "routes": [
                {"route": "Oral", "lines": ["150 to 200 mg/day in divided doses until the attack settles, then reduce"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not recommended in children (safety not established in the UK SmPC). IV indometacin for patent ductus arteriosus in preterm neonates is a separate neonatal product.",
        "renal": ["Avoid in significant impairment; can cause acute kidney injury and hyperkalaemia", "Use the lowest dose and check creatinine if unavoidable"],
        "hepatic": ["Use with caution; stop if liver tests rise", "Avoid it in severe impairment"],
        "pregnancy": ["Avoid from 20 weeks: fetal kidney damage and low amniotic fluid (FDA 2020)", "Contraindicated in the third trimester: premature ductus closure"],
        "lactation": ["Contraindicated while breastfeeding in the UK SmPC"],
        "moa": "Inhibits COX-1 and COX-2, cutting prostaglandin synthesis. Its unique effect in trigeminal autonomic headaches may involve lowering CSF pressure and nitric oxide pathways, beyond COX inhibition.",
        "adverse": {
            "common": ["Nervous system: headache, dizziness, light-headedness (frequent with indometacin)", "Gut: dyspepsia, nausea, abdominal pain", "Fluid retention and raised blood pressure"],
            "serious": ["GI ulceration, bleeding and perforation", "Heart attack and stroke risk with longer use", "Acute kidney injury and hyperkalaemia", "Bronchospasm in aspirin-sensitive asthma", "Corneal deposits and retinal changes with long use"],
        },
        "interactions": ["Anticoagulants, antiplatelets, SSRIs: bleeding", "Lithium and methotrexate: toxicity", "ACE inhibitors, ARBs and diuretics: kidney injury and weaker BP control", "Potassium-sparing diuretics: hyperkalaemia; avoid with triamterene", "Ciclosporin and tacrolimus: nephrotoxicity", "Probenecid: raises indometacin levels", "Other NSAIDs and aspirin: avoid combining"],
        "contra": ["Active or past peptic ulcer or GI bleeding", "Aspirin or NSAID-induced asthma, urticaria or rhinitis", "Severe heart failure", "Proctitis or recent rectal bleeding (suppositories)", "Third trimester of pregnancy and breastfeeding"],
        "cautions": ["Older age, steroids or anticoagulants: add gastroprotection", "Hypertension, heart disease or stroke history", "Epilepsy, parkinsonism or psychiatric illness: CNS effects may worsen"],
        "boxed": ["NSAIDs raise the risk of serious heart attack and stroke; avoid after coronary bypass surgery", "NSAIDs can cause serious, sometimes fatal, GI bleeding, ulceration and perforation"],
        "admin": ["Take capsules with food or milk", "Give a PPI with long-term use", "Insert suppositories at night"],
        "monitor": ["Blood pressure and creatinine during long use", "Haemoglobin and GI symptoms", "Eye examination if used long term"],
        "refs": ["r3n_indometacin", "r3n_ichd3", "d09_fda_nsaid20"],
        "check": ["The US boxed NSAID warning is from the class labelling, not the UK suppository SmPC", "Oral capsule doses for arthritis and gout are from general labelling; confirm with the Indian product leaflet"],
    },

    "pregabalin": {
        "summary": "Gabapentinoid used first line for neuropathic pain (diabetic neuropathy, post-herpetic neuralgia, spinal cord injury pain) and as add-on treatment for focal seizures. Dose by kidney function.",
        "adult": [
            {"for": "Diabetic peripheral neuropathy", "routes": [
                {"route": "Oral", "lines": ["50 mg three times daily, or 75 mg twice daily", "Raise to 300 mg/day within 1 week; US maximum 300 mg/day"]},
            ]},
            {"for": "Post-herpetic neuralgia or other peripheral neuropathic pain", "routes": [
                {"route": "Oral", "lines": ["150 mg/day in 2 or 3 doses, raised to 300 mg/day within 1 week", "Up to 600 mg/day after 2 to 4 more weeks if needed and tolerated"]},
            ]},
            {"for": "Neuropathic pain after spinal cord injury", "routes": [
                {"route": "Oral", "lines": ["75 mg twice daily, raised to 150 mg twice daily within 1 week", "Up to 300 mg twice daily if needed"]},
            ]},
            {"for": "Focal seizures (add-on)", "routes": [
                {"route": "Oral", "lines": ["150 mg/day in 2 or 3 doses", "Increase weekly to a maximum of 600 mg/day"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal seizures, add-on (1 month and older, US label)", "routes": [
                {"route": "Oral solution or capsules", "lines": ["30 kg or more: start 2.5 mg/kg/day, maximum 10 mg/kg/day (not over 600 mg/day), in 2 or 3 doses", "Under 30 kg: start 3.5 mg/kg/day, maximum 14 mg/kg/day, in 3 doses (2 or 3 from age 4)", "Increase about weekly"]},
            ]},
        ],
        "paeds_note": "Not licensed for pain in children.",
        "renal": ["CrCl 30 to 60 mL/min: 75 to 300 mg/day in 2 or 3 doses", "CrCl 15 to 30: 25 to 150 mg/day in 1 or 2 doses", "CrCl under 15: 25 to 75 mg once daily", "Haemodialysis: add a single supplementary dose after each 4-hour session"],
        "hepatic": ["No dose change; not metabolised by the liver"],
        "pregnancy": ["A Nordic study of over 2,700 first-trimester exposures found slightly more major malformations (MHRA 2022)", "Avoid unless clearly needed; use effective contraception and the lowest effective dose"],
        "lactation": ["Passes into breast milk; breastfeeding is not recommended in the label"],
        "moa": "Binds the alpha-2-delta subunit of presynaptic voltage-gated calcium channels and reduces release of glutamate, substance P and noradrenaline from overactive neurones. It does not act on GABA receptors.",
        "adverse": {
            "common": ["Nervous system: dizziness, somnolence, ataxia, blurred vision, poor concentration", "Fluid and weight: peripheral oedema, weight gain", "Mood: euphoria, irritability", "Gut: dry mouth, constipation"],
            "serious": ["Respiratory depression, especially with opioids, in older people or with lung disease", "Angioedema and hypersensitivity", "Misuse, dependence and withdrawal on abrupt stopping", "Suicidal thoughts (antiseizure medicine class warning)", "Heart failure worsening from oedema"],
        },
        "interactions": ["Opioids, benzodiazepines, alcohol and other CNS depressants: sedation and respiratory depression, sometimes fatal", "ACE inhibitors: possible additive angioedema risk", "Pioglitazone: more oedema and weight gain", "Pharmacokinetic interactions are minimal"],
        "contra": ["Hypersensitivity to pregabalin, including past angioedema"],
        "cautions": ["History of substance misuse", "Older people: falls from dizziness and sedation", "Heart failure (NYHA III or IV)", "Do not stop abruptly; taper over at least 1 week"],
        "boxed": [],
        "admin": ["Take with or without food", "Check total daily dose when given in Indian fixed-dose combinations (for example with methylcobalamin or nortriptyline)", "Taper over at least 1 week when stopping"],
        "monitor": ["Creatinine clearance before starting and when kidney function changes", "Sedation and breathing with opioids", "Mood, misuse and weight"],
        "refs": ["opd_lyrica", "opd_nice_np", "d09_mhra_pregabalin", "opd_nice_ng59"],
        "check": ["The 600 mg/day ceiling for peripheral neuropathic pain other than diabetic neuropathy follows the UK and EU label; the US caps diabetic neuropathy at 300 mg/day"],
    },

    "gabapentin": {
        "summary": "Gabapentinoid used for neuropathic pain (post-herpetic neuralgia and other peripheral neuropathic pain) and as add-on treatment for focal seizures. Absorption is saturable, and the dose follows kidney function.",
        "adult": [
            {"for": "Post-herpetic neuralgia and peripheral neuropathic pain", "routes": [
                {"route": "Oral", "lines": ["Day 1: 300 mg; day 2: 300 mg twice daily; day 3: 300 mg three times daily", "Then increase by 300 mg/day every 2 to 3 days", "US label maximum 1800 mg/day for PHN; UK allows up to 3600 mg/day"]},
            ]},
            {"for": "Focal seizures (12 years and older)", "routes": [
                {"route": "Oral", "lines": ["Start 300 mg three times daily", "Usual maintenance 300 to 600 mg three times daily", "Keep no more than 12 hours between doses"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal seizures, add-on (3 to 11 years, US label)", "routes": [
                {"route": "Oral solution, capsules or tablets", "lines": ["Start 10 to 15 mg/kg/day in 3 doses, titrated over about 3 days", "Age 3 to 4: 40 mg/kg/day in 3 doses", "Age 5 to 11: 25 to 35 mg/kg/day in 3 doses", "Up to 50 mg/kg/day was tolerated in a long-term study"]},
            ]},
        ],
        "paeds_note": "The UK licence for add-on epilepsy starts at 6 years. Not licensed for pain in children.",
        "renal": ["CrCl 30 to 59 mL/min: 400 to 1400 mg/day in 2 doses", "CrCl 15 to 29: 200 to 700 mg once daily", "CrCl 15 or below: 100 to 300 mg once daily, less if lower", "Haemodialysis: supplementary 125 to 350 mg after each 4 hours of dialysis"],
        "hepatic": ["No dose change is needed, because it is not metabolised"],
        "pregnancy": ["Cohort data do not show a clear rise in major malformations", "Neonatal withdrawal reported when combined with opioids near delivery"],
        "lactation": ["Passes into breast milk; effects on the infant unknown, so watch for sedation"],
        "moa": "Binds the alpha-2-delta subunit of voltage-gated calcium channels and reduces release of excitatory neurotransmitters. Despite its name, it has no direct action at GABA receptors.",
        "adverse": {
            "common": ["Nervous system: dizziness, somnolence, ataxia, fatigue", "Peripheral oedema and weight gain", "Vision: blurring, diplopia", "Children 3 to 12: emotional lability, hostility, hyperkinesia"],
            "serious": ["Respiratory depression with opioids or lung disease", "DRESS and multiorgan hypersensitivity", "Anaphylaxis and angioedema", "Misuse and dependence; seizures on abrupt stopping", "Suicidal thoughts (class warning)"],
        },
        "interactions": ["Opioids and other CNS depressants: sedation and respiratory depression; morphine raises gabapentin levels", "Aluminium or magnesium antacids: lower absorption; give gabapentin at least 2 hours after", "No cytochrome P450 interactions"],
        "contra": ["Hypersensitivity to gabapentin"],
        "cautions": ["Older people and those on opioids: start low", "History of substance misuse", "Taper over at least 1 week when stopping"],
        "boxed": [],
        "admin": ["Three doses a day are needed because of the short half-life", "Can be taken with or without food", "Higher single doses are absorbed less well, so split large doses"],
        "monitor": ["Kidney function", "Sedation and breathing with opioids", "Mood and behaviour, especially in children"],
        "refs": ["opd_neurontin", "opd_neurontin_uk", "opd_nice_np", "opd_nice_ng59"],
        "check": [],
    },

    "amitriptyline": {
        "summary": "Tricyclic antidepressant used at low doses for neuropathic pain and to prevent migraine and chronic tension-type headache. Very toxic in overdose.",
        "adult": [
            {"for": "Neuropathic pain", "routes": [
                {"route": "Oral", "lines": ["10 to 25 mg at night", "Increase by 10 to 25 mg every 3 to 7 days as tolerated", "Usual 25 to 75 mg at night; avoid single doses above 75 mg"]},
            ]},
            {"for": "Migraine or chronic tension-type headache prevention", "routes": [
                {"route": "Oral", "lines": ["10 to 25 mg at night, usual 25 to 75 mg (UK licence; off-label elsewhere)", "Judge effect after 6 to 8 weeks at a stable dose"]},
            ]},
            {"for": "Depression", "routes": [
                {"route": "Oral", "lines": ["25 mg twice daily, increased by 25 mg every other day", "Maximum 150 mg/day; rarely first line now"]},
            ]},
        ],
        "paeds": [
            {"for": "Nocturnal enuresis (UK licence, after ECG)", "routes": [
                {"route": "Oral, at bedtime", "lines": ["6 to 10 years: 10 to 20 mg", "11 years and older: 25 to 50 mg", "No more than 3 months, then review"]},
            ]},
        ],
        "paeds_note": "Use for pain or headache in children is off-label and specialist only.",
        "renal": ["No set adjustment; use with care and start low"],
        "hepatic": ["Contraindicated in severe liver disease", "Otherwise start low and increase slowly"],
        "pregnancy": ["Use only if needed; neonatal withdrawal and anticholinergic effects after late exposure"],
        "lactation": ["Small amounts in milk; low doses are often used, but weigh risk and watch the infant for sedation"],
        "moa": "Blocks noradrenaline and serotonin reuptake, strengthening descending pain inhibition at low doses. It also blocks muscarinic, H1 and alpha-1 receptors and cardiac sodium channels, which causes most adverse effects.",
        "adverse": {
            "common": ["Anticholinergic: dry mouth, constipation, urinary retention, blurred vision", "Nervous system: sedation, dizziness", "Cardiovascular: postural hypotension, tachycardia", "Weight gain"],
            "serious": ["QT prolongation, conduction block and arrhythmia; overdose causes seizures, coma and death", "Confusion and delirium in older people", "Seizures (lowered threshold)", "Serotonin syndrome with serotonergic drugs", "Hyponatraemia"],
        },
        "interactions": ["MAO inhibitors and linezolid: serotonin syndrome; contraindicated", "Fluoxetine, paroxetine, bupropion (CYP2D6 inhibitors): higher levels", "Tramadol and other serotonergic drugs: serotonin syndrome and seizures", "QT-prolonging drugs (haloperidol, ondansetron, macrolides): arrhythmia", "Alcohol, opioids, sedatives: additive sedation", "Other anticholinergics: retention, ileus, confusion"],
        "contra": ["Recent myocardial infarction", "Heart block, arrhythmia or coronary insufficiency", "With an MAO inhibitor or within 14 days of one", "Severe liver disease", "Mania"],
        "cautions": ["Angle-closure glaucoma and prostatic enlargement", "Epilepsy", "Older people: falls and confusion", "Prescribe small quantities to anyone at risk of self-harm"],
        "boxed": [_SUICIDE],
        "admin": ["Give once at night to use the sedation", "Warn about morning drowsiness and driving", "Taper over weeks when stopping"],
        "monitor": ["ECG before starting in heart disease, older people or doses above 75 mg", "Mood and suicidal thoughts early on", "Postural blood pressure and falls"],
        "refs": ["opd_amitrip_uk", "opd_amitrip_us", "opd_nice_np"],
        "check": ["Enuresis doses by age follow the UK SmPC; confirm on the current leaflet"],
    },

    "duloxetine": {
        "summary": "SNRI licensed for painful diabetic neuropathy and, in the US, chronic musculoskeletal pain and fibromyalgia. Also treats depression and generalised anxiety.",
        "adult": [
            {"for": "Painful diabetic peripheral neuropathy", "routes": [
                {"route": "Oral, gastro-resistant capsule", "lines": ["60 mg once daily; 30 mg for 1 to 2 weeks first improves tolerance", "EU allows up to 120 mg/day in 2 doses; US maximum 60 mg/day", "Review response at 2 months, then every 3 months"]},
            ]},
            {"for": "Chronic low back pain, osteoarthritis or fibromyalgia (US label)", "routes": [
                {"route": "Oral", "lines": ["30 mg once daily for 1 week, then 60 mg once daily", "Maximum 60 mg/day"]},
            ]},
            {"for": "Depression or generalised anxiety disorder", "routes": [
                {"route": "Oral", "lines": ["60 mg once daily (40 to 60 mg for depression)", "Maximum 120 mg/day"]},
            ]},
        ],
        "paeds": [
            {"for": "Generalised anxiety disorder (7 to 17 years, US label)", "routes": [
                {"route": "Oral", "lines": ["30 mg once daily for 2 weeks, then 30 to 60 mg once daily", "Maximum 120 mg/day"]},
            ]},
            {"for": "Fibromyalgia (13 to 17 years, US label)", "routes": [
                {"route": "Oral", "lines": ["30 mg once daily, may increase to 60 mg once daily"]},
            ]},
        ],
        "paeds_note": "Not licensed for neuropathic pain in children.",
        "renal": ["Avoid when CrCl is below 30 mL/min", "Mild to moderate impairment: no change"],
        "hepatic": ["Avoid in any liver disease causing hepatic impairment", "Avoid with heavy alcohol use"],
        "pregnancy": ["Late exposure: neonatal adaptation problems and higher postpartum haemorrhage risk", "Use it only if the benefit outweighs the risk"],
        "lactation": ["Passes into milk at low levels; EU label advises against breastfeeding"],
        "moa": "Blocks reuptake of serotonin and noradrenaline, boosting descending inhibitory pain pathways in the spinal cord. The analgesic effect is independent of mood change.",
        "adverse": {
            "common": ["Gut: nausea (often early), dry mouth, constipation, reduced appetite", "Nervous system: somnolence, dizziness, headache, insomnia", "Sweating and fatigue", "Sexual dysfunction"],
            "serious": ["Raised blood pressure; orthostatic hypotension and falls", "Hyponatraemia (SIADH), mainly in older people", "Liver injury, including hepatitis and jaundice", "Serotonin syndrome", "Bleeding, especially with antiplatelets or anticoagulants", "Discontinuation syndrome"],
        },
        "interactions": ["Fluvoxamine, ciprofloxacin, enoxacin (strong CYP1A2 inhibitors): contraindicated", "MAO inhibitors, linezolid, IV methylene blue: serotonin syndrome; contraindicated", "Tramadol, triptans, other antidepressants: serotonin syndrome", "CYP2D6 substrates (TCAs, flecainide, metoprolol): levels rise", "Aspirin, NSAIDs, clopidogrel, warfarin, DOACs: bleeding", "Smoking lowers levels by inducing CYP1A2"],
        "contra": ["With or within 14 days of an MAO inhibitor", "Strong CYP1A2 inhibitors", "Liver disease with impairment", "CrCl below 30 mL/min", "Uncontrolled hypertension (do not start)"],
        "cautions": ["Angle-closure glaucoma risk", "Bipolar disorder: may trigger mania", "Seizure history", "Older people: sodium and falls"],
        "boxed": [_SUICIDE],
        "admin": ["Swallow capsules whole; do not crush or open", "Take with food to reduce nausea", "Taper over at least 2 weeks when stopping"],
        "monitor": ["Blood pressure at baseline and during treatment", "Sodium in older people or with diuretics", "Mood and suicidal thoughts", "Liver tests if symptoms of liver injury"],
        "refs": ["opd_cymbalta_us", "opd_cymbalta_eu", "opd_nice_np"],
        "check": ["Paediatric GAD and fibromyalgia doses follow the US Cymbalta label; confirm against the current revision"],
    },

    "baclofen": {
        "summary": "GABA-B agonist muscle relaxant for spasticity of spinal or cerebral origin, given orally or by intrathecal pump. Never stop it suddenly.",
        "adult": [
            {"for": "Spasticity (multiple sclerosis, spinal cord injury, cerebral origin)", "routes": [
                {"route": "Oral tablets or liquid", "lines": ["5 mg three times daily for 3 days", "Then 10 mg, 15 mg and 20 mg three times daily, each for 3 days", "Usual control at 60 mg/day or less; maximum 80 mg/day (UK allows up to 100 mg/day in hospital)"]},
                {"route": "Intrathecal pump (specialist)", "lines": ["Screening bolus and pump doses are set by the specialist team only", "Check concentration and programme with a second person"]},
            ]},
        ],
        "paeds": [
            {"for": "Spasticity (UK SmPC)", "routes": [
                {"route": "Oral (liquid below 33 kg)", "lines": ["Start about 0.3 mg/kg/day in 2 to 4 doses (preferably 4)", "Increase at about 1-week intervals", "Usual maintenance 0.75 to 2 mg/kg/day", "Maximum 40 mg/day under 8 years, 60 mg/day over 8 years"]},
            ]},
        ],
        "paeds_note": "Data under 1 year are very limited. Intrathecal use in children is specialist only.",
        "renal": ["Mostly excreted unchanged: impairment or haemodialysis, start about 5 mg/day", "End-stage kidney disease: only if benefit clearly outweighs risk; toxicity seen even at 5 mg/day", "Haemodialysis can be used to treat severe toxicity"],
        "hepatic": ["No dose change expected; liver plays little role", "Can raise liver enzymes, so use with caution"],
        "pregnancy": ["Use only if vital, especially in the first trimester", "Neonatal withdrawal, including seizures, after use through pregnancy"],
        "lactation": ["Passes into milk in very small amounts; no infant effects expected"],
        "moa": "Activates GABA-B receptors in the spinal cord, reducing calcium entry and release of excitatory transmitters, which inhibits mono- and polysynaptic reflexes and lowers tone.",
        "adverse": {
            "common": ["Nervous system: drowsiness, dizziness, confusion, headache", "Musculoskeletal: hypotonia and weakness that can impair walking", "Gut: nausea, constipation", "Urinary frequency or retention"],
            "serious": ["Withdrawal on abrupt stopping or pump failure: hallucinations, seizures, high fever, rebound spasticity, rhabdomyolysis, multiorgan failure, death", "Overdose or renal accumulation: encephalopathy, coma, respiratory depression", "Lowered seizure threshold", "Hallucinations and psychosis, more in older people"],
        },
        "interactions": ["Alcohol, opioids, benzodiazepines, gabapentinoids: additive sedation and respiratory depression", "Antihypertensives: additive hypotension", "Tricyclic antidepressants: more hypotonia", "Nephrotoxic drugs or falling kidney function: accumulation"],
        "contra": ["Hypersensitivity to baclofen", "Intrathecal: active infection or IV administration"],
        "cautions": ["Kidney impairment", "Epilepsy", "Psychosis or confusion", "Respiratory disease", "Spasticity that helps posture or transfers: excessive relaxation can reduce function"],
        "boxed": ["Intrathecal baclofen: abrupt withdrawal from any cause can progress to rhabdomyolysis, multiorgan failure and death"],
        "admin": ["Give with food or milk to reduce nausea", "On admission or when nil by mouth, keep doses going by tube where possible", "Stop by tapering over 1 to 2 weeks"],
        "monitor": ["Tone, function and falls", "Kidney function", "Sedation and confusion", "Pump patients: refill dates, reservoir volume and early withdrawal signs"],
        "refs": ["d09_lioresal_uk", "opd_baclofen_oral", "opd_baclofen_it", "ismp_high"],
        "check": ["The UK hospital-only ceiling of 100 mg/day was not re-read in the current SmPC; confirm before use"],
    },

    "tizanidine": {
        "summary": "Central alpha-2 agonist muscle relaxant for spasticity in multiple sclerosis, spinal cord injury and after stroke. Short acting, so it is dosed around the activities where tone matters most.",
        "adult": [
            {"for": "Spasticity", "routes": [
                {"route": "Oral tablets or capsules", "lines": ["Start 2 mg, up to every 6 to 8 hours, no more than 3 doses in 24 hours", "Increase by 2 to 4 mg per dose every 1 to 4 days", "Usual single dose up to 8 mg; maximum 36 mg/day"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established.",
        "renal": ["CrCl below 25 mL/min: clearance falls by about half; use lower single doses during titration", "Raise the dose before raising the frequency"],
        "hepatic": ["Extensively metabolised by the liver: avoid in impairment, or use the lowest dose with liver test checks"],
        "pregnancy": ["Limited human data; use only if benefit justifies risk"],
        "lactation": ["Unknown whether it enters milk; lipid soluble, so likely; avoid or monitor the infant"],
        "moa": "Stimulates presynaptic alpha-2 receptors in the spinal cord, reducing release of excitatory amino acids from interneurones and so damping polysynaptic reflexes and spasticity.",
        "adverse": {
            "common": ["Nervous system: sedation, dizziness, weakness", "Mouth: dry mouth", "Cardiovascular: hypotension, bradycardia"],
            "serious": ["Severe hypotension and sedation with CYP1A2 inhibitors", "Liver injury: raised enzymes, rarely hepatitis or liver failure", "Hallucinations and psychosis", "Withdrawal on abrupt stopping: rebound hypertension, tachycardia, hypertonia"],
        },
        "interactions": ["Fluvoxamine and ciprofloxacin: levels rise many-fold; contraindicated", "Other CYP1A2 inhibitors (other fluoroquinolones, amiodarone, cimetidine, combined oral contraceptives): avoid or lower dose", "Antihypertensives and clonidine: hypotension and bradycardia", "Alcohol and CNS depressants: additive sedation", "Smoking lowers levels"],
        "contra": ["Fluvoxamine or ciprofloxacin", "Hypersensitivity to tizanidine"],
        "cautions": ["Spinal cord injury patients often get ciprofloxacin for urinary infection: check before every new antibiotic", "Older people and kidney impairment", "QT prolongation history"],
        "boxed": [],
        "admin": ["Food changes absorption differently for tablets and capsules: take consistently and do not switch casually", "Reduce by 2 to 4 mg/day when stopping"],
        "monitor": ["Blood pressure and heart rate", "Liver tests at baseline, then at 1, 3 and 6 months", "Sedation"],
        "refs": ["opd_zanaflex", "ismp_lasa"],
        "check": ["Liver test schedule (1, 3 and 6 months) is from US labelling; Indian leaflets vary"],
    },

    "nortriptyline": {
        "summary": "Secondary-amine tricyclic, the active metabolite of amitriptyline, used off-label for neuropathic pain and headache prevention. Causes less sedation and fewer anticholinergic effects than amitriptyline.",
        "adult": [
            {"for": "Neuropathic pain or headache prevention (off-label)", "routes": [
                {"route": "Oral", "lines": ["10 to 25 mg at night", "Increase by 10 to 25 mg every 1 to 2 weeks", "Usual 25 to 75 mg/day; tricyclic range up to 150 mg/day (NeuPSIG)"]},
            ]},
            {"for": "Depression (licensed)", "routes": [
                {"route": "Oral", "lines": ["Start low; usual 75 to 100 mg/day, once at night or divided", "Above 150 mg/day not recommended", "Above 100 mg/day: check plasma level (target 50 to 150 ng/mL)"]},
            ]},
            {"for": "Older adults and adolescents", "routes": [
                {"route": "Oral", "lines": ["30 to 50 mg/day, once daily or divided"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not recommended in children under 12; adolescent dosing is in the adult section.",
        "renal": ["No set adjustment; start low"],
        "hepatic": ["Avoid in severe liver disease (UK SmPC)", "Otherwise use lower doses and titrate slowly"],
        "pregnancy": ["Use only if needed; neonatal withdrawal after late exposure"],
        "lactation": ["Small amounts in milk; UK SmPC advises against breastfeeding"],
        "moa": "Mainly blocks noradrenaline reuptake, with weaker serotonin reuptake inhibition, enhancing descending pain inhibition. Its receptor blockade (muscarinic, H1, alpha-1) is weaker than amitriptyline's.",
        "adverse": {
            "common": ["Anticholinergic: dry mouth, constipation, blurred vision, urinary hesitancy", "Nervous system: drowsiness, tremor", "Cardiovascular: postural hypotension, tachycardia"],
            "serious": ["Conduction delay, QT prolongation and arrhythmia; very toxic in overdose", "Seizures", "Serotonin syndrome with serotonergic drugs", "Hyponatraemia", "Mania in bipolar disorder"],
        },
        "interactions": ["MAO inhibitors, linezolid, IV methylene blue: contraindicated", "Fluoxetine, paroxetine, bupropion, cimetidine: higher levels", "Tramadol and other serotonergic drugs: serotonin syndrome", "QT-prolonging drugs: arrhythmia", "Alcohol, opioids, sedatives: additive sedation"],
        "contra": ["Recent myocardial infarction, heart block or arrhythmia", "With or within 14 days of an MAO inhibitor", "Severe liver disease and mania (UK SmPC)", "Breastfeeding (UK SmPC)"],
        "cautions": ["Angle-closure glaucoma and prostatic enlargement", "Epilepsy", "Prescribe small quantities to people at risk of self-harm", "Indian fixed-dose combinations with pregabalin: check each component"],
        "boxed": [_SUICIDE],
        "admin": ["Usually once at night", "Taper when stopping"],
        "monitor": ["ECG in heart disease, older people or higher doses", "Mood and suicidal thoughts", "Plasma level above 100 mg/day"],
        "refs": ["pn_nortrip_us", "pn_nortrip_uk", "pn_neupsig"],
        "check": ["Low-dose titration for pain (10 to 25 mg steps) is general practice; NeuPSIG gives only the class range"],
    },

    "capsaicin": {
        "summary": "Topical TRPV1 agonist for localised peripheral neuropathic pain. The 8% patch is a second-line clinic treatment; the 0.075% cream is applied by the patient several times a day.",
        "adult": [
            {"for": "Peripheral neuropathic pain, including post-herpetic neuralgia", "routes": [
                {"route": "8% patch (Qutenza), applied in clinic", "lines": ["Up to 4 patches at one session", "Leave 60 minutes (30 minutes on the feet)", "Repeat no sooner than every 90 days (EU) or 3 months (US)"]},
            ]},
            {"for": "Painful diabetic neuropathy", "routes": [
                {"route": "8% patch to the feet", "lines": ["30-minute application of up to 4 patches"]},
                {"route": "0.075% cream (UK SmPC)", "lines": ["Pea-sized amount 3 to 4 times daily, no more often than every 4 hours", "Under hospital specialist supervision; review after 8 weeks"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not established in children; both products are for adults.",
        "renal": ["No dose change; very little reaches the blood"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["Minimal systemic exposure; no known harm, but data are limited"],
        "lactation": ["After the patch, some advise stopping breastfeeding on the day of treatment; cream unlikely to matter if not on the breast"],
        "moa": "Activates TRPV1 channels on nociceptive C fibres, causing an initial burn then defunctionalisation and retraction of epidermal nerve endings, which reduces pain for weeks to months.",
        "adverse": {
            "common": ["Skin: burning, redness, pain and itching at the site, worst during and soon after application", "Short-lived rise in blood pressure from treatment pain", "Cough or sneezing if inhaled"],
            "serious": ["Burns if left on too long or applied to the wrong area", "Eye and mucosal irritation on contact", "Reduced sensation at the site, usually temporary"],
        },
        "interactions": ["No significant systemic interactions"],
        "contra": ["Hypersensitivity to capsaicin", "Broken or inflamed skin", "Patch: face, scalp above the hairline or near mucous membranes"],
        "cautions": ["Uncontrolled hypertension or recent cardiovascular event: pain can raise blood pressure", "Reduced sensation in the feet: check the skin carefully", "Cream: wash hands after use and avoid hot showers soon after"],
        "boxed": [],
        "admin": ["Patch: wear nitrile gloves, use a ventilated room, mark the painful area and cut patch to size", "Topical anaesthetic or oral analgesia beforehand is optional", "Remove with the cleansing gel, then wash the skin", "Cool packs and oral analgesia for post-treatment pain"],
        "monitor": ["Blood pressure during the patch session", "Pain scores at 2 to 12 weeks to decide on repeat"],
        "refs": ["pn_qutenza_eu", "pn_qutenza_us", "pn_axsain_uk", "pn_neupsig"],
        "check": ["Breastfeeding advice after the patch is not clearly stated in the labels read; confirm with the current SmPC"],
    },

    "methylcobalamin": {
        "summary": "Coenzyme form of vitamin B12 (mecobalamin), licensed in Japan and widely used in India for peripheral neuropathy. Evidence for pain relief is weak; it treats B12 deficiency like other B12 forms.",
        "adult": [
            {"for": "Peripheral neuropathy (Japanese label)", "routes": [
                {"route": "Oral", "lines": ["1500 micrograms/day in 3 divided doses", "Stop if there is no benefit after several months"]},
                {"route": "IM or IV injection", "lines": ["500 micrograms 3 times a week", "Stop if no effect after about 1 month"]},
            ]},
            {"for": "Megaloblastic anaemia from B12 deficiency", "routes": [
                {"route": "IM or IV injection", "lines": ["500 micrograms 3 times a week for about 2 months", "Then 500 micrograms every 1 to 3 months for maintenance"]},
            ]},
            {"for": "ALS (Japan only, since 2024)", "routes": [
                {"route": "IM (Rozebalamin 25 mg vials)", "lines": ["Ultra-high dose 50 mg twice weekly; not licensed or marketed in India"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "No established paediatric dose for neuropathy. For B12 deficiency in children, follow standard paediatric B12 replacement.",
        "renal": ["No dose change for usual doses"],
        "hepatic": ["No dose change is needed"],
        "pregnancy": ["No harm reported at approved doses"],
        "lactation": ["Vitamin B12 passes into milk normally; usual doses are compatible"],
        "moa": "Acts as a cofactor for methionine synthase, supporting methylation, myelin and nerve repair. Animal work suggests it helps axonal regeneration; human benefit for neuropathic pain is unproven.",
        "adverse": {
            "common": ["Gut: anorexia, nausea, diarrhoea (uncommon)", "Skin: rash", "Injection: pain or hardness at the site, headache, sweating, hot feeling"],
            "serious": ["Anaphylactoid reactions after injection: fall in blood pressure, breathlessness"],
        },
        "interactions": ["No important interactions listed in the labels"],
        "contra": ["Hypersensitivity to any vitamin B12 product (injection also to mannitol)"],
        "cautions": ["Do not let it replace an evidence-based neuropathic drug or a search for the cause", "Confirmed B12 deficiency needs a cause (pernicious anaemia, metformin, diet) and standard replacement", "Indian fixed-dose combinations with pregabalin: check each component"],
        "boxed": [],
        "admin": ["Injection breaks down in light: use promptly after opening and protect from light", "IM: rotate sites and avoid nerve-rich areas"],
        "monitor": ["Symptom response; stop if no benefit", "Serum B12, blood count and MMA or homocysteine when treating deficiency"],
        "refs": ["pn_mecobal_jp", "d09_methycobal_inj", "d09_rozebalamin_pmda", "pn_julian2020"],
        "check": ["No Indian national guideline or CDSCO label was found; doses follow Japanese labels", "Evidence for neuropathic pain is weak (Julian 2020 review)"],
    },

    "tolperisone": {
        "summary": "Centrally acting muscle relaxant. Since 2013 the EU licence covers only post-stroke spasticity in adults; in India it is widely used for muscle spasm with back pain, which is outside that licence.",
        "adult": [
            {"for": "Post-stroke spasticity (EU indication)", "routes": [
                {"route": "Oral", "lines": ["150 to 450 mg/day in 3 divided doses", "Take after meals with a glass of water", "Titrate to response and tolerance"]},
            ]},
            {"for": "Muscle spasm with low back pain (Indian use)", "routes": [
                {"route": "Oral, immediate or modified release", "lines": ["Indian products use the same daily range; modified-release forms are given once or twice daily", "Follow the specific product leaflet; benefit is not established in EU review"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not recommended in children since the 2013 EU review; older paediatric doses are no longer licensed.",
        "renal": ["Moderate impairment: titrate individually with close monitoring of the patient and kidney function", "Severe impairment: not recommended"],
        "hepatic": ["Moderate impairment: titrate individually with close monitoring", "Severe impairment: not recommended"],
        "pregnancy": ["Insufficient data; avoid, especially in the first trimester, unless clearly needed"],
        "lactation": ["Contraindicated while breastfeeding"],
        "moa": "Blocks voltage-gated sodium and calcium channels in the brainstem and spinal cord, damping mono- and polysynaptic reflexes. It has a lidocaine-like membrane-stabilising action and causes little sedation.",
        "adverse": {
            "common": ["Nervous system: dizziness, sleepiness, headache (uncommon)", "Gut: dyspepsia, nausea", "Weakness and fatigue"],
            "serious": ["Hypersensitivity, about half of all reports: rash, flushing, angioedema, dyspnoea, hypotension", "Anaphylaxis (rare)"],
        },
        "interactions": ["CYP2D6 substrates (metoprolol, nebivolol, venlafaxine, dextromethorphan, some TCAs and antipsychotics): levels may rise", "Other centrally acting muscle relaxants: consider a lower dose", "NSAIDs: effect potentiated", "Food: absorption falls if taken fasting"],
        "contra": ["Hypersensitivity to tolperisone or eperisone", "Myasthenia gravis", "Breastfeeding"],
        "cautions": ["Lidocaine allergy: possible cross-reaction", "Stop at the first sign of hypersensitivity and never restart", "Low back pain use is off-licence in the EU"],
        "boxed": [],
        "admin": ["Take after meals, consistently", "Warn about allergic symptoms before the first dose"],
        "monitor": ["Skin, breathing and blood pressure for hypersensitivity, especially early", "Kidney and liver function in impairment"],
        "refs": ["pn_ema_tolperisone", "pn_tolperisone_hu"],
        "check": ["Indian modified-release schedules (for example 450 mg once daily) were not confirmed from a CDSCO label", "Evidence for back pain is thin; EMA found benefit not shown outside post-stroke spasticity"],
    },

    "thiocolchicoside": {
        "summary": "Muscle relaxant used for short courses as an add-on for painful muscle contracture in acute spinal conditions. EU limits it to 7 days orally or 5 days IM because a metabolite damages dividing cells.",
        "adult": [
            {"for": "Painful muscle contracture in acute spinal pathology (16 years and older)", "routes": [
                {"route": "Oral", "lines": ["8 mg every 12 hours", "Maximum 16 mg/day, for no more than 7 days"]},
                {"route": "IM", "lines": ["4 mg every 12 hours", "Maximum 8 mg/day, for no more than 5 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Contraindicated under 16 years.",
        "renal": ["No data; keep to the short course and lowest dose"],
        "hepatic": ["Avoid in liver disease; hepatitis has been reported, mostly with NSAIDs or paracetamol"],
        "pregnancy": ["Contraindicated throughout pregnancy (aneuploidy risk)", "Women of childbearing potential must use effective contraception"],
        "lactation": ["It is contraindicated"],
        "moa": "Acts as a GABA-A receptor modulator with a myorelaxant effect; it also antagonises glycine receptors, which explains its proconvulsant risk. Its metabolite 3-demethylthiocolchicine can cause abnormal chromosome numbers in dividing cells.",
        "adverse": {
            "common": ["Gut: diarrhoea and stomach pain, also nausea and vomiting", "Nervous system: drowsiness", "Skin: itching, urticaria"],
            "serious": ["Seizures, especially in epilepsy or brain injury", "Angioedema and anaphylaxis, mainly after IM injection", "Vasovagal syncope after IM injection", "Cytolytic or cholestatic hepatitis"],
        },
        "interactions": ["NSAIDs and paracetamol: severe hepatitis reported with combined use (Indian label)", "Other sedatives and alcohol: more drowsiness"],
        "contra": ["Pregnancy and breastfeeding", "Women of childbearing potential without contraception", "Under 16 years", "Hypersensitivity"],
        "cautions": ["Epilepsy, recent craniotomy or head injury: avoid or use with great care", "Men: possible effect on fertility from aneuploidy", "Indian fixed-dose combinations with aceclofenac or etoricoxib: check the course length"],
        "boxed": ["European Medicines Agency 2013: restricted to short courses at limited doses because a metabolite causes aneuploidy, a risk for birth defects, miscarriage, reduced male fertility and cancer"],
        "admin": ["Stop if diarrhoea develops", "Confirm a woman is not pregnant before starting"],
        "monitor": ["Pregnancy status", "Seizures in at-risk patients", "Liver symptoms if combined with an NSAID or paracetamol"],
        "refs": ["pn_ema_tcc", "pn_myoril_in"],
        "check": ["Renal dosing is not addressed in the EMA or Indian labels read"],
    },

    "cyclobenzaprine": {
        "summary": "Tricyclic-like centrally acting muscle relaxant for short-term relief of muscle spasm with acute painful musculoskeletal conditions such as acute low back pain. Not a treatment for spasticity.",
        "adult": [
            {"for": "Acute muscle spasm, including acute low back pain", "routes": [
                {"route": "Oral tablets", "lines": ["5 mg three times daily", "May increase to 10 mg three times daily", "Use for no more than 2 to 3 weeks"]},
            ]},
            {"for": "Older adults or mild hepatic impairment", "routes": [
                {"route": "Oral", "lines": ["Start 5 mg and titrate slowly"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Not established under 15 years.",
        "renal": ["It has not been studied, so use it with care"],
        "hepatic": ["Mild impairment: start 5 mg, increase slowly", "Moderate to severe impairment: not recommended"],
        "pregnancy": ["Animal studies show no harm; human data are limited, so use only if needed"],
        "lactation": ["Unknown; closely related amitriptyline enters milk, so use with caution"],
        "moa": "Acts in the brainstem to reduce tonic somatic motor activity, mainly through serotonergic and noradrenergic pathways. Structurally it is almost identical to amitriptyline.",
        "adverse": {
            "common": ["Nervous system: drowsiness, dizziness, fatigue, poor concentration", "Anticholinergic: dry mouth, constipation, blurred vision", "Gut: nausea"],
            "serious": ["Arrhythmia, conduction delay and tachycardia", "Serotonin syndrome with serotonergic drugs", "Seizures", "Urinary retention and angle-closure glaucoma"],
        },
        "interactions": ["MAO inhibitors: contraindicated", "SSRIs, SNRIs, TCAs, tramadol, triptans: serotonin syndrome", "Alcohol, opioids, benzodiazepines: additive sedation", "Anticholinergic drugs: additive effects", "Tramadol and bupropion: seizures"],
        "contra": ["MAO inhibitor now or within 14 days", "Recovery phase of myocardial infarction", "Arrhythmia, heart block or conduction disturbance", "Heart failure", "Hyperthyroidism"],
        "cautions": ["Older adults: falls and confusion; avoid where possible", "Angle-closure glaucoma, urinary retention", "Not for spasticity: use baclofen or tizanidine"],
        "boxed": [],
        "admin": ["Short courses only", "Taking most of the day's dose at night reduces daytime sedation"],
        "monitor": ["Sedation and confusion", "Heart rate in cardiac disease"],
        "refs": ["pn_cyclobenzaprine_us", "an_acp_lbp"],
        "check": ["Not widely marketed in India; availability varies"],
    },

    "haloperidol": {
        "summary": "Typical antipsychotic used briefly for distressing agitation in delirium and for acute agitation or psychosis. Also used for tics, chorea and palliative nausea. Watch the QT interval and extrapyramidal effects.",
        "adult": [
            {"for": "Distressing agitation in delirium, when non-drug measures fail", "routes": [
                {"route": "IM (UK licence)", "lines": ["1 to 10 mg, repeat at 2 to 4 hour intervals if needed", "Maximum 10 mg/day", "Older adults: start 0.5 mg, maximum 5 mg/day"]},
                {"route": "IV (off-label)", "lines": ["Only with ECG monitoring under a local protocol: higher risk of QT prolongation and torsades"]},
            ]},
            {"for": "Acute agitation in schizophrenia (US label)", "routes": [
                {"route": "IM", "lines": ["2 to 5 mg, repeated as often as hourly if needed", "Maximum 20 mg/day"]},
            ]},
            {"for": "Psychosis, maintenance", "routes": [
                {"route": "Oral", "lines": ["Moderate symptoms: 0.5 to 2 mg two or three times daily", "Severe symptoms: 3 to 5 mg two or three times daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Psychosis, Tourette syndrome or severe behaviour disorders (3 to 12 years, 15 to 40 kg, US label)", "routes": [
                {"route": "Oral", "lines": ["Start 0.5 mg/day, increase by 0.5 mg every 5 to 7 days", "Psychosis: 0.05 to 0.15 mg/kg/day in 2 or 3 doses", "Tourette or behaviour disorders: 0.05 to 0.075 mg/kg/day", "Little extra benefit above 6 mg/day"]},
            ]},
        ],
        "paeds_note": "Not for children under 3. Injection is not approved for children in the US.",
        "renal": ["No adjustment usually needed; start low in severe impairment"],
        "hepatic": ["Halve the starting dose and titrate slowly (UK SmPC)"],
        "pregnancy": ["Third-trimester exposure: neonatal extrapyramidal and withdrawal symptoms", "Use it only if the benefit justifies the risk"],
        "lactation": ["Passes into milk; US label advises against breastfeeding, UK asks for a risk-benefit decision"],
        "moa": "Strong dopamine D2 antagonist in mesolimbic pathways, which calms agitation and psychosis. D2 block in the nigrostriatal pathway causes extrapyramidal effects and in the chemoreceptor trigger zone is antiemetic.",
        "adverse": {
            "common": ["Extrapyramidal: akathisia, acute dystonia, parkinsonism", "Nervous system: sedation", "Cardiovascular: postural hypotension (less than with other antipsychotics)"],
            "serious": ["QT prolongation, torsades de pointes and sudden death", "Neuroleptic malignant syndrome", "Tardive dyskinesia with longer use", "Lowered seizure threshold", "Laryngeal dystonia"],
        },
        "interactions": ["QT-prolonging drugs (ondansetron, amiodarone, macrolides, fluoroquinolones, quetiapine): additive risk", "Levodopa and dopamine agonists: opposing effects", "CYP3A4 or CYP2D6 inhibitors raise levels; carbamazepine, phenytoin, rifampicin lower them", "Lithium: neurotoxicity reported", "CNS depressants: additive sedation"],
        "contra": ["Parkinson's disease", "Dementia with Lewy bodies", "Coma or severe CNS depression", "Known QT prolongation or congenital long QT", "Recent myocardial infarction or uncompensated heart failure"],
        "cautions": ["Correct potassium and magnesium first", "Rigidity and sedation can cloud the neurological examination after brain injury", "PADIS guideline 2018: do not use routinely to prevent or treat ICU delirium; look for the cause first", "Stop once the agitation settles; do not continue to the ward without a reason"],
        "boxed": [_DEMENTIA],
        "admin": ["Lactate injection is for IM use in the label", "Decanoate (depot) is IM only and never given IV", "Have an anticholinergic ready for acute dystonia"],
        "monitor": ["ECG and QTc before and during repeated doses, especially IV", "Potassium and magnesium", "Extrapyramidal signs and temperature (NMS)"],
        "refs": ["icu_haloperidol_uk", "icu_haloperidol_us", "d09_haloperidol_tab", "op_padis"],
        "check": ["UK hepatic advice (halve starting dose) recalled from the SmPC; confirm on the current emc text"],
    },

    "quetiapine": {
        "summary": "Atypical antipsychotic used off-label for agitated delirium in ICU and for psychosis in Parkinson's disease or Lewy body dementia. Licensed for schizophrenia, bipolar disorder and as an add-on for depression.",
        "adult": [
            {"for": "ICU delirium with agitation (off-label)", "routes": [
                {"route": "Oral or enteral tube", "lines": ["50 mg every 12 hours (Devlin 2010 regimen)", "Increase daily by 50 mg per dose if needed, maximum 200 mg every 12 hours", "Review daily; stop when delirium resolves"]},
            ]},
            {"for": "Psychosis in Parkinson's disease or Lewy body dementia (off-label)", "routes": [
                {"route": "Oral", "lines": ["Start 12.5 to 25 mg at night and increase slowly"]},
            ]},
            {"for": "Schizophrenia (label)", "routes": [
                {"route": "Oral, immediate release", "lines": ["25 mg twice daily on day 1, rising to 300 to 400 mg/day by day 4", "Range 150 to 750 mg/day"]},
            ]},
            {"for": "Bipolar mania (label)", "routes": [
                {"route": "Oral", "lines": ["100 mg/day in 2 doses on day 1, increase by up to 100 mg/day", "Target 400 to 800 mg/day"]},
            ]},
        ],
        "paeds": [
            {"for": "Schizophrenia (13 to 17 years, US label)", "routes": [
                {"route": "Oral", "lines": ["50 mg/day on day 1, then 100, 200, 300 and 400 mg/day by day 5, in 2 or 3 doses", "Range 400 to 800 mg/day"]},
            ]},
            {"for": "Bipolar mania (10 to 17 years, US label)", "routes": [
                {"route": "Oral", "lines": ["Same titration to 400 mg/day by day 5", "Range 400 to 600 mg/day"]},
            ]},
        ],
        "paeds_note": "Children and adolescents need blood pressure checks, as quetiapine can raise it in this age group.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Start 25 mg/day and increase by 25 to 50 mg/day"],
        "pregnancy": ["Third-trimester exposure: neonatal extrapyramidal and withdrawal symptoms", "Use it only if the benefit justifies the risk"],
        "lactation": ["Passes into milk in small amounts; weigh benefit and watch the infant for sedation"],
        "moa": "Blocks serotonin 5-HT2A and dopamine D2 receptors, with fast D2 dissociation and so few extrapyramidal effects. Strong H1 and alpha-1 block explains sedation and hypotension.",
        "adverse": {
            "common": ["Nervous system: sedation, dizziness, headache", "Cardiovascular: postural hypotension, tachycardia", "Anticholinergic: dry mouth, constipation", "Metabolic: weight gain, raised glucose and lipids"],
            "serious": ["QT prolongation", "Neuroleptic malignant syndrome", "Syncope and falls", "Seizures", "Neutropenia and agranulocytosis (rare)", "Tardive dyskinesia"],
        },
        "interactions": ["Strong CYP3A4 inhibitors (clarithromycin, ketoconazole, ritonavir): reduce dose to one sixth", "CYP3A4 inducers (phenytoin, carbamazepine, rifampicin): levels fall sharply; may need up to 5 times the dose", "QT-prolonging drugs: additive risk", "Opioids, benzodiazepines, alcohol: sedation and respiratory depression", "Antihypertensives: postural hypotension"],
        "contra": ["Hypersensitivity", "Strong CYP3A4 inhibitors (UK SmPC)"],
        "cautions": ["Congenital long QT or other QT-prolonging drugs", "Older people: falls, confusion and stroke risk in dementia", "Diabetes: check glucose", "Do not continue ICU-started doses after discharge without a reason"],
        "boxed": [_DEMENTIA, "Antidepressant-indication warning: suicidal thoughts in children, adolescents and young adults"],
        "admin": ["Immediate-release tablets can be crushed and given by tube", "Do not crush extended-release tablets", "Give most of the dose at night to use the sedation"],
        "monitor": ["QTc when combined with other QT drugs", "Blood pressure lying and standing", "Glucose, lipids and weight with longer use", "Daily review of need in ICU"],
        "refs": ["icu_seroquel", "icu_devlin2010", "op_padis", "pi"],
        "check": ["Low starting doses for Parkinson's or Lewy body psychosis are general practice, not a label dose", "Contraindication with strong CYP3A4 inhibitors is UK SmPC wording; the US label reduces the dose instead"],
    },

    "acetazolamide": {
        "summary": "Carbonic anhydrase inhibitor used to lower CSF production in idiopathic intracranial hypertension, as an add-on in epilepsy, for glaucoma, and to prevent acute mountain sickness.",
        "adult": [
            {"for": "Idiopathic intracranial hypertension (off-label)", "routes": [
                {"route": "Oral", "lines": ["IIHTT: 500 mg twice daily, increased by 250 mg/day each week as tolerated", "Maximum 4 g/day; many tolerate only 1 to 2 g/day", "UK consensus: common start 250 to 500 mg twice daily"]},
            ]},
            {"for": "Epilepsy (add-on, including catamenial seizures)", "routes": [
                {"route": "Oral", "lines": ["250 to 1000 mg/day in divided doses"]},
            ]},
            {"for": "Glaucoma", "routes": [
                {"route": "Oral", "lines": ["250 mg to 1 g per 24 hours, divided above 250 mg"]},
                {"route": "IV (acetazolamide sodium, where stocked)", "lines": ["500 mg for acute angle closure before definitive treatment"]},
            ]},
            {"for": "Acute mountain sickness prevention", "routes": [
                {"route": "Oral", "lines": ["500 to 1000 mg/day in divided doses, starting 24 to 48 hours before ascent", "Continue for at least 48 hours at altitude"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy (UK SmPC)", "routes": [
                {"route": "Oral", "lines": ["8 to 30 mg/kg/day in divided doses", "Maximum 750 mg/day"]},
            ]},
        ],
        "paeds_note": "Paediatric IIH dosing is off-label and specialist only.",
        "renal": ["Contraindicated in marked kidney disease", "Accumulates and worsens acidosis in impairment; reduce dose or lengthen interval"],
        "hepatic": ["Contraindicated in marked liver disease and cirrhosis: can precipitate hepatic encephalopathy"],
        "pregnancy": ["Teratogenic in animals; UK SmPC advises against use, especially in the first trimester", "In IIH, discuss risks and consider stopping during pregnancy"],
        "lactation": ["Low levels in milk; harm unlikely, but use with great caution"],
        "moa": "Inhibits carbonic anhydrase in the choroid plexus, kidney and eye, reducing CSF and aqueous humour production and causing a bicarbonate diuresis. The resulting metabolic acidosis also raises the seizure threshold and stimulates breathing at altitude.",
        "adverse": {
            "common": ["Nervous system: tingling of hands, feet and lips, fatigue, low mood", "Taste: carbonated drinks taste flat or metallic", "Gut: nausea, diarrhoea, poor appetite", "Kidney: polyuria"],
            "serious": ["Metabolic acidosis and hypokalaemia", "Kidney stones", "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis", "Blood disorders: agranulocytosis, aplastic anaemia", "Fulminant hepatic necrosis (rare)"],
        },
        "interactions": ["High-dose aspirin: salicylate toxicity and severe acidosis", "Topiramate and zonisamide: more acidosis and kidney stones", "Other diuretics and steroids: hypokalaemia", "Phenytoin: raised phenytoin levels and osteomalacia", "Lithium: lower lithium levels"],
        "contra": ["Low sodium or potassium", "Hyperchloraemic acidosis", "Marked kidney or liver disease, including cirrhosis", "Adrenal insufficiency", "Long-term use in chronic angle-closure glaucoma", "Sulfonamide hypersensitivity"],
        "cautions": ["Older people and urinary obstruction", "Respiratory acidosis or severe COPD", "Not a substitute for CSF diversion or optic nerve sheath fenestration when vision is failing"],
        "boxed": [],
        "admin": ["Take with food", "Slow-release capsules (250 to 500 mg) can be given once or twice daily", "Encourage fluids to lower stone risk"],
        "monitor": ["Sodium, potassium and bicarbonate at baseline and periodically", "Visual fields, acuity and papilloedema in IIH", "Blood count if long term"],
        "refs": ["opd_iihtt", "opd_mollan", "opd_diamox_uk", "opd_diamox_us"],
        "check": ["IV 500 mg dose for acute angle closure is from general practice; IV product not covered by the labels cited", "Renal interval adjustment numbers vary by reference; confirm locally"],
    },

    "pantoprazole": {
        "summary": "Proton pump inhibitor used for stress ulcer prophylaxis in at-risk neurocritical care patients, gastroprotection with antiplatelets or steroids, reflux and peptic ulcer. The preferred PPI with clopidogrel.",
        "adult": [
            {"for": "Stress ulcer prophylaxis in critically ill adults", "routes": [
                {"route": "IV", "lines": ["40 mg once daily (REVISE trial, ventilated adults)", "Who: a clotting disorder, shock or chronic liver disease; also suggested in neurocritical care (Society of Critical Care Medicine 2024, very low certainty)", "Stop when the risk has passed, and before leaving the ICU"]},
            ]},
            {"for": "Gastroprotection, reflux or erosive oesophagitis", "routes": [
                {"route": "Oral gastro-resistant tablet", "lines": ["40 mg once daily before breakfast", "Up to 8 weeks for erosive oesophagitis, then lowest effective dose"]},
                {"route": "IV, when oral is not possible", "lines": ["40 mg once daily over at least 2 minutes or as a 15-minute infusion"]},
            ]},
            {"for": "Upper GI bleeding after endoscopy (off-label)", "routes": [
                {"route": "IV", "lines": ["80 mg bolus, then 8 mg/hour for 72 hours, or intermittent 40 mg twice daily"]},
            ]},
            {"for": "Zollinger-Ellison syndrome", "routes": [
                {"route": "IV or oral", "lines": ["80 mg IV every 12 hours, or 40 mg orally twice daily, adjusted to acid output"]},
            ]},
        ],
        "paeds": [
            {"for": "Erosive oesophagitis with reflux (5 years and older, US label)", "routes": [
                {"route": "Oral", "lines": ["15 to under 40 kg: 20 mg once daily", "40 kg or more: 40 mg once daily", "Up to 8 weeks"]},
            ]},
        ],
        "paeds_note": "IV pantoprazole is not established in children in the US label.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Severe impairment: UK SmPC limits to 20 mg/day and advises liver test checks", "US label: no change"],
        "pregnancy": ["Large data sets show no clear rise in malformations; use if needed"],
        "lactation": ["Small amounts in milk; generally considered acceptable"],
        "moa": "Irreversibly blocks the H+/K+ ATPase proton pump in gastric parietal cells, suppressing acid for over 24 hours. It is activated in acid, so works best taken before a meal.",
        "adverse": {
            "common": ["Gut: diarrhoea, abdominal pain, nausea, flatulence", "Nervous system: headache, dizziness", "Local: thrombophlebitis at IV site"],
            "serious": ["Clostridioides difficile diarrhoea", "Hypomagnesaemia with long use, causing arrhythmia or seizures", "Acute tubulointerstitial nephritis", "Fractures with long-term high doses", "Cutaneous or systemic lupus", "Hospital pneumonia: a concern with acid suppression, but no rise against placebo in ventilated adults in REVISE"],
        },
        "interactions": ["Clopidogrel: no meaningful interaction; preferred PPI", "Methotrexate (high dose): levels rise", "Mycophenolate: lower exposure", "Ketoconazole, itraconazole, iron, some kinase inhibitors: less absorption", "Rilpivirine: contraindicated", "Warfarin: watch INR"],
        "contra": ["Hypersensitivity to pantoprazole or other benzimidazole PPIs", "With rilpivirine"],
        "cautions": ["Stress ulcers: ventilation alone is not a firmly proven risk factor; not advised in low-risk patients who are fed enterally (Society of Critical Care Medicine 2024)", "Long-term use: review need, check magnesium", "Steroids alone are not a clear indication; add a PPI when other GI risks exist", "LASA: Protonix has been confused with protamine in theatres and ICU"],
        "boxed": [],
        "admin": ["Swallow tablets whole, 1 hour before a meal", "IV: reconstitute 40 mg vial with 10 mL 0.9% sodium chloride", "Indian FDCs with domperidone or levosulpiride add other drug risks"],
        "monitor": ["Ongoing need, especially at ICU discharge", "Magnesium with long use or with diuretics or digoxin", "Diarrhoea"],
        "refs": ["opd_revise", "opd_sccm_sup", "opd_protonix_iv", "opd_protonix_oral", "ismp_lasa", "pi"],
        "check": ["REVISE figures are from its abstract and a trial summary, and the SCCM/ASHP advice from its abstract and the society's own page; full texts not read", "High-dose regimen for GI bleeding is from international consensus, not the label", "UK hepatic cap of 20 mg/day recalled from the SmPC; confirm on emc"],
    },

    "ondansetron": {
        "summary": "5-HT3 receptor antagonist antiemetic used to prevent and treat postoperative nausea and vomiting, including after craniotomy and spine surgery, and for chemotherapy or radiotherapy-related nausea.",
        "adult": [
            {"for": "Postoperative nausea and vomiting", "routes": [
                {"route": "IV", "lines": ["Prevention: 4 mg undiluted over at least 30 seconds, ideally 2 to 5 minutes, at induction or end of surgery", "Treatment: 4 mg if no prophylaxis was given"]},
                {"route": "Oral", "lines": ["16 mg 1 hour before induction"]},
            ]},
            {"for": "Chemotherapy-induced nausea and vomiting", "routes": [
                {"route": "IV", "lines": ["0.15 mg/kg over 15 minutes, 30 minutes before chemotherapy, then at 4 and 8 hours", "Maximum 16 mg per dose"]},
                {"route": "Oral", "lines": ["8 mg 30 minutes before, again 8 hours later, then 8 mg every 12 hours for 1 to 2 days"]},
            ]},
        ],
        "paeds": [
            {"for": "Postoperative nausea and vomiting (1 month to 12 years)", "routes": [
                {"route": "IV over at least 30 seconds", "lines": ["40 kg or less: 0.1 mg/kg", "Over 40 kg: 4 mg"]},
            ]},
            {"for": "Chemotherapy-induced nausea and vomiting (6 months and older)", "routes": [
                {"route": "IV infusion over 15 minutes", "lines": ["0.15 mg/kg, 30 minutes before chemotherapy, then at 4 and 8 hours", "Maximum 16 mg per dose"]},
            ]},
        ],
        "paeds_note": "Single oral doses for gastroenteritis in children are off-label in many countries.",
        "renal": ["No dose change is needed"],
        "hepatic": ["Severe impairment (Child-Pugh 10 or more): maximum 8 mg/day"],
        "pregnancy": ["First 12 weeks: small rise in oral clefts, about 3 extra per 10,000 births (MHRA 2020)", "Hyperemesis: second line after licensed options; decide jointly with the patient"],
        "lactation": ["Low levels in milk; IV doses up to 4 mg/day are unlikely to matter"],
        "moa": "Blocks 5-HT3 receptors on vagal afferents in the gut and in the chemoreceptor trigger zone, stopping the vomiting reflex triggered by serotonin release.",
        "adverse": {
            "common": ["Nervous system: headache", "Gut: constipation", "Flushing or warmth"],
            "serious": ["QT prolongation and torsades de pointes, dose related", "Serotonin syndrome with serotonergic drugs", "Masking of ileus or gastric distension", "Hypersensitivity, including anaphylaxis"],
        },
        "interactions": ["Apomorphine: profound hypotension and loss of consciousness; contraindicated", "QT-prolonging drugs (haloperidol, quetiapine, amiodarone, macrolides): additive QT risk", "SSRIs, SNRIs, tramadol, fentanyl, methylene blue: serotonin syndrome", "Tramadol: weaker analgesia"],
        "contra": ["Hypersensitivity", "With apomorphine", "Congenital long QT syndrome (avoid)"],
        "cautions": ["Correct low potassium and magnesium first", "Older people: IV doses of 8 mg or less, infused over 15 minutes (UK)", "Persistent vomiting after neurosurgery can signal raised ICP, hydrocephalus or bleeding: assess before treating"],
        "boxed": [],
        "admin": ["Single IV dose no more than 16 mg", "Orally disintegrating tablets dissolve on the tongue without water"],
        "monitor": ["ECG in patients with QT risk factors or on other QT drugs", "Electrolytes", "Bowel function"],
        "refs": ["opd_zofran_iv", "opd_zofran_oral", "d09_mhra_ondansetron", "pi"],
        "check": ["UK limit of 8 mg per IV dose in over-65s or over-75s (chemotherapy dosing) recalled from the SmPC; confirm on emc"],
    },

    "aspirin": {
        "summary": "Irreversible COX-1 inhibitor antiplatelet. Given within 24 hours of ischaemic stroke once haemorrhage is excluded, with clopidogrel for 21 days after minor stroke or high-risk TIA, and long term for secondary prevention.",
        "adult": [
            {"for": "Acute ischaemic stroke", "routes": [
                {"route": "Oral, rectal or by tube", "lines": ["300 mg as soon as possible within 24 hours, after imaging excludes haemorrhage", "Continue 300 mg daily for 2 weeks, then long-term antithrombotic", "After thrombolysis, start per protocol, usually after the 24-hour scan"]},
            ]},
            {"for": "Dual antiplatelet therapy after minor stroke or high-risk TIA", "routes": [
                {"route": "Oral", "lines": ["CHANCE: 75 to 300 mg on day 1, then 75 mg daily with clopidogrel", "Continue both for 21 days, then a single antiplatelet (European Stroke Organisation)"]},
            ]},
            {"for": "Secondary prevention after stroke, TIA or vascular disease", "routes": [
                {"route": "Oral", "lines": ["75 to 150 mg once daily (UK); 50 to 325 mg once daily (US professional labelling)", "India: 75 or 150 mg tablets are standard"]},
            ]},
            {"for": "Suspected acute myocardial infarction", "routes": [
                {"route": "Oral, chewed", "lines": ["160 to 162.5 mg as soon as infarction is suspected (US professional labelling), then daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Kawasaki disease (specialist)", "routes": [
                {"route": "Oral", "lines": ["Dosed by the paediatric cardiology team with IV immunoglobulin, then low-dose antiplatelet"]},
            ]},
        ],
        "paeds_note": "Avoid under 16 years because of Reye's syndrome, except for specialist indications such as Kawasaki disease or after cardiac surgery.",
        "renal": ["Avoid in severe impairment (GFR under 10 mL/min)", "Low dose is usually acceptable in milder impairment; watch for kidney injury and bleeding"],
        "hepatic": ["Avoid in severe impairment: bleeding risk"],
        "pregnancy": ["Low dose (75 to 150 mg) is used to prevent pre-eclampsia in high-risk pregnancy", "Avoid analgesic doses in the third trimester: ductus closure and bleeding"],
        "lactation": ["Low antiplatelet doses are generally acceptable; avoid regular analgesic doses (theoretical Reye's risk)"],
        "moa": "Acetylates COX-1 in platelets for their 7 to 10 day lifespan, stopping thromboxane A2 production and platelet aggregation. Higher doses also inhibit COX-2, giving analgesic and anti-inflammatory effects.",
        "adverse": {
            "common": ["Gut: dyspepsia, nausea, gastric erosions", "Bleeding: bruising, nosebleeds"],
            "serious": ["GI ulceration and major bleeding", "Intracranial haemorrhage", "Bronchospasm and angioedema in aspirin-sensitive asthma", "Salicylate toxicity at high doses: tinnitus, acidosis, confusion", "Reye's syndrome in children"],
        },
        "interactions": ["Anticoagulants, other antiplatelets, thrombolytics: bleeding", "Ibuprofen and naproxen taken before aspirin can block its antiplatelet effect", "NSAIDs, SSRIs, steroids: GI bleeding", "Methotrexate: toxicity", "High-dose aspirin with acetazolamide: severe acidosis"],
        "contra": ["Active peptic ulcer or bleeding", "Haemophilia and other bleeding disorders", "Aspirin or NSAID hypersensitivity", "Children under 16 except specialist use", "Severe kidney or liver failure"],
        "cautions": ["Previous peptic ulcer: add a PPI", "Uncontrolled hypertension: higher bleeding risk", "Elective spine or cranial surgery: weigh stent and stroke risk against bleeding with the treating cardiologist or neurologist", "G6PD deficiency: haemolysis at higher doses"],
        "boxed": [],
        "admin": ["Give with or after food", "Dispersible tablets can go by nasogastric tube; rectal 300 mg if swallowing is unsafe", "Enteric-coated tablets: do not crush"],
        "monitor": ["Signs of bleeding and haemoglobin", "GI symptoms", "Kidney function with other nephrotoxins"],
        "refs": ["opd_nice_stroke", "opd_eso_dapt", "opd_chance", "opd_cfr_aspirin", "opd_aspirin_uk"],
        "check": ["Pre-eclampsia dosing (75 to 150 mg) follows obstetric guidance such as NICE NG133, not cited here", "DAPT aspirin dosing follows CHANCE; confirm with the local stroke protocol"],
    },

    "clopidogrel": {
        "summary": "P2Y12 antagonist antiplatelet. Used with aspirin for 21 days after minor stroke or high-risk TIA, alone for secondary stroke prevention, and around carotid or intracranial stenting and flow diversion.",
        "adult": [
            {"for": "Minor stroke (NIHSS 3 or less) or high-risk TIA (ABCD2 4 or more), within 24 hours", "routes": [
                {"route": "Oral", "lines": ["300 mg loading dose, then 75 mg once daily with aspirin (CHANCE)", "Stop aspirin at 21 days; continue clopidogrel alone", "POINT used 600 mg load and 90 days, with more major bleeding"]},
            ]},
            {"for": "Secondary prevention after ischaemic stroke or peripheral arterial disease", "routes": [
                {"route": "Oral", "lines": ["75 mg once daily, no loading dose"]},
            ]},
            {"for": "Acute coronary syndrome and coronary stenting", "routes": [
                {"route": "Oral", "lines": ["300 mg loading dose, then 75 mg once daily with aspirin"]},
            ]},
            {"for": "Neurovascular stenting and flow diversion", "routes": [
                {"route": "Oral", "lines": ["Loading and duration follow the neurointerventional protocol; platelet function testing is used in some centres"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established; specialist use only.",
        "renal": ["No dose change; limited experience in severe impairment, so watch for bleeding"],
        "hepatic": ["Moderate impairment: use with caution (bleeding tendency)", "Severe impairment: contraindicated in the UK and EU SmPC"],
        "pregnancy": ["Limited human data; avoid unless clearly needed"],
        "lactation": ["Unknown in humans; UK SmPC advises stopping breastfeeding"],
        "moa": "A prodrug activated mainly by CYP2C19 in the liver. The active metabolite irreversibly blocks the platelet P2Y12 ADP receptor for the life of the platelet, about 7 to 10 days.",
        "adverse": {
            "common": ["Bleeding: bruising, nosebleeds, GI bleeding", "Gut: diarrhoea, dyspepsia, abdominal pain", "Skin: rash, itching"],
            "serious": ["Major bleeding, including intracranial haemorrhage", "Thrombotic thrombocytopenic purpura, rarely fatal", "Severe neutropenia or agranulocytosis (rare)", "Hypersensitivity cross-reacting with other thienopyridines"],
        },
        "interactions": ["Omeprazole and esomeprazole (CYP2C19 inhibitors): weaker effect; use pantoprazole instead", "Opioids (morphine): delayed and reduced absorption", "Repaglinide: levels rise several-fold; avoid", "Aspirin, NSAIDs, anticoagulants, SSRIs and SNRIs: bleeding", "Fluconazole, fluvoxamine, moclobemide: less activation"],
        "contra": ["Active pathological bleeding, such as peptic ulcer or intracranial haemorrhage", "Severe liver impairment (UK SmPC)", "Hypersensitivity"],
        "cautions": ["Not for routine use when anticoagulation is needed", "Premature stopping after a stent raises stent thrombosis and stroke risk: discuss with the interventionist", "Elective surgery: stop 5 days before when antiplatelet effect is not wanted"],
        "boxed": ["Weaker effect in CYP2C19 poor metabolisers (two loss-of-function alleles); consider another P2Y12 inhibitor when known"],
        "admin": ["Take with or without food", "Tablets can be crushed for nasogastric use", "Indian aspirin plus clopidogrel combination tablets: confirm both doses and the plan to stop aspirin at 21 days"],
        "monitor": ["Signs of bleeding and haemoglobin", "Platelet count if TTP suspected", "Adherence after stenting"],
        "refs": ["opd_plavix", "opd_eso_dapt", "opd_chance", "opd_point", "pi"],
        "check": ["Severe hepatic impairment contraindication is from the EU and UK SmPC, not the US label cited"],
    },
}
