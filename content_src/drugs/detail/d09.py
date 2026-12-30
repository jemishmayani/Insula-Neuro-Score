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

_SUICIDE = "Antidepressants raise the risk of suicidal thoughts and behaviour in children, adolescents and young adults. Watch every patient for worsening mood."
_DEMENTIA = "Antipsychotics raise the risk of death in older people with dementia-related psychosis. They are not approved for that use."

DETAIL = {
    "erenumab": {
        "summary": "Erenumab is a human monoclonal antibody against the CGRP receptor. A monthly SC injection prevents episodic and chronic migraine after oral preventives have failed.",
        "adult": [
            {"for": "Migraine prevention (episodic or chronic)", "routes": [
                {"route": "SC injection (prefilled pen or syringe)", "lines": ["70 mg once a month", "Increase to 140 mg once a month if response to 70 mg is not enough", "Judge benefit after about 3 months using a headache diary"]},
            ]},
            {"for": "When to start", "routes": [
                {"route": "Guideline criteria", "lines": ["American Headache Society 2021: after failure or intolerance of 8-week trials of at least 2 established oral preventives", "SIGN 155: chronic migraine, after medication overuse is dealt with and at least 3 oral preventives have failed"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established. Only specialists should use it.",
        "renal": [
            "No dose change is needed in mild or moderate impairment.",
            "It has not been studied when eGFR is below 30 mL/min/1.73 m2.",
        ],
        "hepatic": ["No dose change is expected to be needed, although this has not been formally studied"],
        "pregnancy": [
            "There are no adequate human data. Monkey studies showed no harm.",
            "SIGN 155 advises avoiding CGRP antibodies in pregnancy and stopping them 6 months before trying to conceive.",
        ],
        "lactation": [
            "It is not known whether it enters breast milk. SIGN 155 advises avoiding it while breastfeeding.",
        ],
        "moa": "Trigeminal nerve endings release CGRP, and it binds the CGRP receptor so that CGRP cannot activate it. This damps the vessel dilation and pain signalling thought to drive migraine attacks.",
        "adverse": {
            "common": [
                "The injection site may hurt, redden or swell.",
                "Constipation may occur, more often at 140 mg.",
                "Muscles may cramp or go into spasm.",
            ],
            "serious": [
                "Constipation can lead to serious complications, and some have needed surgery.",
                "Hypertension can appear or worsen, and sometimes needs treatment.",
                "Hypersensitivity can cause rash, angioedema or anaphylaxis, sometimes days after the injection.",
                "Raynaud's phenomenon can appear or worsen.",
            ],
        },
        "interactions": [
            "Opioids, anticholinergics and other constipating drugs add to serious constipation.",
            "With drugs that raise blood pressure watch for hypertension.",
            "No cytochrome P450 interactions are expected.",
        ],
        "contra": [
            "Do not give it after serious hypersensitivity to erenumab or an excipient.",
        ],
        "cautions": [
            "Take care in severe constipation or a gut motility disorder.",
            "Take care in uncontrolled hypertension or cardiovascular disease.",
            "Take care in Raynaud's phenomenon or another vasospastic disease.",
        ],
        "boxed": [],
        "admin": [
            "Let the pen sit at room temperature for at least 30 minutes. Do not warm or shake it.",
            "Inject it into the abdomen, thigh or upper arm, away from tender, bruised or scarred skin.",
            "It can be kept at room temperature for up to 7 days.",
            "If a dose is missed, give it as soon as possible, and then every month from that date.",
        ],
        "monitor": [
            "Check blood pressure before starting and at follow-up.",
            "Ask about bowel habit.",
            "In a headache diary count monthly migraine days and acute medicine use.",
        ],
        "refs": ["mi_aimovig", "mi_ahs2021", "mi_sign155"],
        "check": [],
    },

    "galcanezumab": {
        "summary": "Galcanezumab is a humanised monoclonal antibody that binds CGRP itself. A monthly SC injection prevents migraine. A higher dose cuts attacks in episodic cluster headache.",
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
        "renal": [
            "No dose change is needed in mild or moderate impairment.",
            "It has not been studied when CrCl is below 30 mL/min.",
        ],
        "hepatic": ["No dose change is expected to be needed, although this has not been formally studied"],
        "pregnancy": [
            "There are no adequate human data. Animal studies showed no harm.",
            "SIGN 155 advises avoiding it in pregnancy and stopping it 6 months before conception.",
        ],
        "lactation": [
            "There are no data on transfer into milk. SIGN 155 advises avoiding it while breastfeeding.",
        ],
        "moa": "It binds circulating CGRP and stops it reaching its receptor, which reduces activation of the trigeminal system and its vessels. Erenumab blocks the receptor instead.",
        "adverse": {
            "common": [
                "Pain and redness at the injection site are the most common effects.",
                "The site may itch.",
                "Dizziness and constipation are less common.",
            ],
            "serious": [
                "Hypersensitivity can cause urticaria, breathlessness or anaphylaxis, sometimes days later.",
                "Constipation can lead to serious complications.",
                "Hypertension can appear or worsen.",
                "Raynaud's phenomenon can occur. Stop it if this appears.",
            ],
        },
        "interactions": [
            "The body clears it like its own IgG, so cytochrome P450 interactions are not expected.",
            "With drugs that raise blood pressure watch for hypertension.",
            "With opioids and anticholinergics watch for constipation.",
        ],
        "contra": [
            "Do not give it after serious hypersensitivity to galcanezumab or an excipient.",
        ],
        "cautions": [
            "Migraine and cluster doses differ, so check the indication and pen strength.",
            "Take care in Raynaud's phenomenon or vasospastic disease.",
            "Take care in uncontrolled hypertension.",
        ],
        "boxed": [],
        "admin": [
            "Leave it at room temperature for 30 minutes before injecting. Do not warm or shake it.",
            "Inject it into the abdomen, thigh, back of the upper arm or buttock.",
            "If a dose is missed, give it as soon as possible, and then every month from that date.",
        ],
        "monitor": [
            "Check blood pressure.",
            "Ask about symptoms of Raynaud's phenomenon and constipation.",
            "Follow a headache or cluster attack diary.",
        ],
        "refs": ["mi_emgality", "mi_ahs2021", "mi_sign155"],
        "check": [],
    },

    "onabotulinumtoxina": {
        "summary": "OnabotulinumtoxinA is a botulinum toxin type A injected into muscle. It prevents headache in chronic migraine and treats focal spasticity, cervical dystonia and blepharospasm. Its units are specific to this product.",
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
        "paeds_note": "Blepharospasm is licensed from 12 years. Chronic migraine and cervical dystonia are adult indications only.",
        "renal": [
            "No dose change is needed, because very little reaches the blood.",
        ],
        "hepatic": [
            "No dose change is needed, because very little reaches the blood.",
        ],
        "pregnancy": [
            "Animal data suggest possible harm to the fetus. Avoid it unless it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Blood levels are undetectable, so transfer is unlikely.",
        ],
        "moa": "It enters cholinergic nerve terminals and cuts SNAP-25. This blocks acetylcholine release and weakens the injected muscle for about 3 months. In chronic migraine it may also reduce the release of pain peptides from sensory nerves.",
        "adverse": {
            "common": [
                "After migraine injections neck pain and local weakness may occur.",
                "After forehead injections the eyelid may droop.",
                "Headache or a flare of migraine may occur in the first week.",
                "The site may hurt or bruise.",
            ],
            "serious": [
                "The toxin can spread hours to weeks later and cause general weakness, double vision, or difficulty swallowing, speaking or breathing.",
                "Difficulty swallowing can lead to aspiration pneumonia, especially after neck injections.",
                "Hypersensitivity can occur, including anaphylaxis.",
                "After injection into the bladder muscle urine can be retained.",
            ],
        },
        "interactions": [
            "Aminoglycosides and other drugs that impair neuromuscular transmission strengthen its effect.",
            "Neuromuscular blockers and muscle relaxants add to weakness.",
            "Another botulinum toxin product within a few months can cause excessive weakness.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to any botulinum toxin product or excipient.",
            "Do not inject it into an infected site.",
            "Do not inject it into the bladder in urinary tract infection or urinary retention.",
        ],
        "cautions": [
            "In myasthenia gravis, Lambert-Eaton syndrome or motor neurone disease severe weakness is more likely.",
            "Take care in existing dysphagia or poor respiratory reserve.",
            "It is not for episodic migraine (fewer than 15 headache days a month).",
        ],
        "boxed": [
            "The toxin can spread and cause swallowing and breathing problems that may be fatal, hours to weeks after the injection.",
        ],
        "admin": [
            "Prescribe it in onabotulinumtoxinA units by brand, and never convert to the units of another toxin.",
            "Use a fine needle (30 gauge for migraine sites).",
            "Discard reconstituted toxin after 24 hours, kept in a fridge.",
            "Only trained injectors should give it.",
        ],
        "monitor": [
            "After the injection check swallowing, speech and breathing, especially with neck or high doses.",
            "Look at the headache diary before each 12-weekly cycle.",
            "At review check spasticity scores and function.",
        ],
        "refs": ["mi_botox", "mi_sign155", "mi_nice_cg150"],
        "check": ["The 24-hour discard time and needle size follow the US label. Confirm against the product in use"],
    },

    "verapamil": {
        "summary": "Verapamil is a calcium-channel blocker that slows AV conduction. In neurology it is the main drug to prevent cluster headache (off-label), and it is given into the artery for cerebral vasospasm. It also treats hypertension, angina and arrhythmias.",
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
        "paeds_note": "No paediatric headache dose. Use in children (mainly for arrhythmia) is specialist only.",
        "renal": [
            "No routine dose change is needed. Use it with care.",
            "Haemodialysis does not remove it.",
        ],
        "hepatic": [
            "Clearance falls and its half-life lengthens.",
            "Start at the lowest dose and increase it slowly.",
        ],
        "pregnancy": [
            "It crosses the placenta. Use it only if the benefit is clear, and avoid the first trimester where possible.",
        ],
        "lactation": [
            "It passes into breast milk, so use it only if it is essential.",
        ],
        "moa": "It blocks L-type calcium channels in the heart and arteries, which slows the sinus and AV nodes and dilates arteries. How it prevents cluster attacks is unclear. An effect on the hypothalamus or body clock is proposed.",
        "adverse": {
            "common": [
                "Constipation is very common.",
                "Bradycardia, low blood pressure and ankle swelling may occur.",
                "Dizziness, headache and flushing may occur.",
                "In long use the gums may overgrow.",
            ],
            "serious": [
                "AV block of any degree can occur, sometimes months into high-dose treatment.",
                "Heart failure can worsen.",
                "Severe hypotension can occur, especially with IV or intra-arterial use.",
                "Liver enzymes can rise, rarely with hepatitis.",
            ],
        },
        "interactions": [
            "Beta-blockers add to AV block and bradycardia. Never give an IV beta-blocker with it.",
            "It raises carbamazepine levels, which causes ataxia and double vision.",
            "It raises simvastatin, atorvastatin and lovastatin levels, which can cause myopathy.",
            "It raises digoxin, ciclosporin, tacrolimus and colchicine levels.",
            "With dabigatran and other DOACs bleeding is more likely.",
            "Rifampicin and phenytoin lower its level.",
            "Lithium with it can be toxic to the nervous system.",
            "Grapefruit juice raises its level.",
        ],
        "contra": [
            "Do not give it in cardiogenic shock, or in acute MI with hypotension, bradycardia or heart failure.",
            "Do not give it in second or third degree AV block or sick sinus syndrome without a pacemaker.",
            "Do not give it in uncompensated heart failure.",
            "Do not give it when the heart rate is under 50/min or systolic BP is under 90 mmHg.",
            "Do not give it in AF or flutter with an accessory pathway (WPW).",
            "Do not give it with ivabradine.",
        ],
        "cautions": [
            "Take care in first degree AV block.",
            "In myasthenia, Duchenne dystrophy and other neuromuscular disease weakness may worsen.",
            "In long-term high-dose treatment AV block can appear late, so keep checking ECGs.",
        ],
        "boxed": [],
        "admin": [
            "Swallow modified-release tablets whole.",
            "For cluster headache immediate-release tablets in 3 doses are often used for titration.",
            "Avoid grapefruit juice.",
        ],
        "monitor": [
            "Check the ECG (PR interval) at baseline, before each dose rise and periodically on maintenance.",
            "Check heart rate and blood pressure.",
            "With carbamazepine check its level.",
        ],
        "refs": ["r3n_securon", "r3n_nice_cg150"],
        "check": ["Cluster headache titration (80 mg steps, up to 960 mg/day) is specialist practice, not a labelled dose", "Intra-arterial vasospasm dosing varies by centre. Follow the local neurointerventional protocol"],
    },

    "indometacin": {
        "summary": "Indometacin is a non-selective NSAID. In headache practice a complete response to it defines paroxysmal hemicrania and hemicrania continua. It also treats arthritis and gout.",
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
        "paeds_note": "It is not recommended in children (safety not established in the UK SmPC). IV indometacin for patent ductus arteriosus in preterm neonates is a separate neonatal product.",
        "renal": [
            "Avoid it in significant impairment, because it can cause acute kidney injury and hyperkalaemia.",
            "If it cannot be avoided, use the lowest dose and check creatinine.",
        ],
        "hepatic": [
            "Use it with caution, and stop it if liver tests rise.",
            "Avoid it in severe impairment.",
        ],
        "pregnancy": [
            "Avoid it from 20 weeks, because it can damage the fetal kidney and lower amniotic fluid (FDA 2020).",
            "It is contraindicated in the third trimester, because the ductus can close early.",
        ],
        "lactation": [
            "The UK label lists breastfeeding as a contraindication.",
        ],
        "moa": "It inhibits COX-1 and COX-2, which cuts prostaglandin synthesis. In trigeminal autonomic headaches it may also lower CSF pressure and act on nitric oxide pathways, which would explain its unique effect.",
        "adverse": {
            "common": [
                "Headache, dizziness and light-headedness are frequent.",
                "Indigestion, nausea and abdominal pain are common.",
                "Fluid may be retained, and blood pressure may rise.",
            ],
            "serious": [
                "The GI tract can ulcerate, bleed and perforate.",
                "Longer use raises the risk of heart attack and stroke.",
                "Acute kidney injury and hyperkalaemia can occur.",
                "In aspirin-sensitive asthma bronchospasm can occur.",
                "Long use can cause deposits in the cornea and changes in the retina.",
            ],
        },
        "interactions": [
            "Anticoagulants, antiplatelets and SSRIs add to bleeding.",
            "It makes lithium and methotrexate more toxic.",
            "With ACE inhibitors, ARBs and diuretics the kidney can be injured, and blood pressure control is weaker.",
            "With potassium-sparing diuretics potassium can rise. Avoid triamterene.",
            "Ciclosporin and tacrolimus add to kidney injury.",
            "Probenecid raises its level.",
            "Avoid combining it with other NSAIDs or aspirin.",
        ],
        "contra": [
            "Do not give it in active or past peptic ulcer or GI bleeding.",
            "Do not give it if aspirin or an NSAID has caused asthma, urticaria or rhinitis.",
            "Do not give it in severe heart failure.",
            "Do not give suppositories in proctitis or after recent rectal bleeding.",
            "Do not give it in the third trimester of pregnancy or in breastfeeding.",
        ],
        "cautions": [
            "In older age, or with steroids or anticoagulants, add gastroprotection.",
            "Take care in hypertension, heart disease or after stroke.",
            "In epilepsy, parkinsonism or psychiatric illness effects on the CNS may worsen.",
        ],
        "boxed": [
            "NSAIDs raise the risk of serious heart attack and stroke. Avoid them after coronary bypass surgery.",
            "NSAIDs can cause serious, sometimes fatal, GI bleeding, ulceration and perforation.",
        ],
        "admin": [
            "Take capsules with food or milk.",
            "With long-term use give a PPI.",
            "Insert suppositories at night.",
        ],
        "monitor": [
            "During long use check blood pressure and creatinine.",
            "Check haemoglobin, and ask about GI symptoms.",
            "In long-term use examine the eyes.",
        ],
        "refs": ["r3n_indometacin", "r3n_ichd3", "d09_fda_nsaid20"],
        "check": ["The US boxed NSAID warning is from the class labelling, not the UK suppository SmPC", "Oral capsule doses for arthritis and gout are from general labelling. Confirm with the Indian product leaflet"],
    },

    "pregabalin": {
        "summary": "Pregabalin is a gabapentinoid. It is used first line for neuropathic pain from diabetic neuropathy, post-herpetic neuralgia and spinal cord injury. It is also an add-on for focal seizures. Set the dose by kidney function.",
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
        "paeds_note": "It is not licensed for pain in children.",
        "renal": [
            "CrCl 30 to 60 mL/min: 75 to 300 mg/day in 2 or 3 doses",
            "CrCl 15 to 30: 25 to 150 mg/day in 1 or 2 doses",
            "CrCl under 15: 25 to 75 mg once daily",
            "On haemodialysis add a single supplementary dose after each 4-hour session.",
        ],
        "hepatic": [
            "No dose change is needed, because the liver does not metabolise it.",
        ],
        "pregnancy": [
            "A Nordic study of over 2,700 first-trimester exposures found slightly more major malformations (MHRA 2022).",
            "Avoid it unless it is clearly needed. Use effective contraception and the lowest effective dose.",
        ],
        "lactation": [
            "It passes into breast milk, and the label does not recommend breastfeeding.",
        ],
        "moa": "It binds the alpha-2-delta subunit of presynaptic voltage-gated calcium channels. Overactive neurones then release less glutamate, substance P and noradrenaline. It does not act on GABA receptors.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness, ataxia, blurred vision and poor concentration are common.",
                "The ankles may swell, and weight may increase.",
                "Euphoria or irritability may occur.",
                "Dry mouth and constipation may occur.",
            ],
            "serious": [
                "Breathing can be depressed, especially with opioids, in older people or in lung disease.",
                "Angioedema and hypersensitivity can occur.",
                "Misuse and dependence can occur, and stopping it suddenly causes withdrawal.",
                "Suicidal thoughts can occur (class warning for antiseizure medicines).",
                "Oedema can worsen heart failure.",
            ],
        },
        "interactions": [
            "Opioids, benzodiazepines, alcohol and other CNS depressants cause sedation and respiratory depression, which is sometimes fatal.",
            "ACE inhibitors may add to the risk of angioedema.",
            "Pioglitazone adds to oedema and weight gain.",
            "It has very few pharmacokinetic interactions.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to pregabalin, including past angioedema.",
        ],
        "cautions": [
            "Take care after substance misuse.",
            "Older people may fall from dizziness and sedation.",
            "Take care in heart failure (NYHA III or IV).",
            "Do not stop it suddenly. Taper it over at least 1 week.",
        ],
        "boxed": [],
        "admin": [
            "Take it with or without food.",
            "In Indian fixed-dose combinations, such as those with methylcobalamin or nortriptyline, check the total daily dose.",
            "Taper it over at least 1 week when stopping.",
        ],
        "monitor": [
            "Check creatinine clearance before starting and when kidney function changes.",
            "With opioids watch sedation and breathing.",
            "Ask about mood and misuse, and check weight.",
        ],
        "refs": ["opd_lyrica", "opd_nice_np", "d09_mhra_pregabalin", "opd_nice_ng59"],
        "check": ["The 600 mg/day ceiling for peripheral neuropathic pain other than diabetic neuropathy follows the UK and EU label. The US caps diabetic neuropathy at 300 mg/day"],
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
        "paeds_note": "The UK licence for add-on epilepsy starts at 6 years. It is not licensed for pain in children.",
        "renal": [
            "CrCl 30 to 59 mL/min: 400 to 1400 mg/day in 2 doses",
            "CrCl 15 to 29: 200 to 700 mg once daily",
            "CrCl 15 or below: 100 to 300 mg once daily, less if lower",
            "On haemodialysis give a supplementary 125 to 350 mg after each 4 hours of dialysis.",
        ],
        "hepatic": ["No dose change is needed, because it is not metabolised"],
        "pregnancy": [
            "Cohort data do not show a clear rise in major malformations.",
            "Withdrawal in the newborn has been reported when it was combined with opioids near delivery.",
        ],
        "lactation": [
            "It passes into breast milk, and its effects on the infant are unknown. Watch for sedation.",
        ],
        "moa": "It binds the alpha-2-delta subunit of voltage-gated calcium channels and reduces the release of excitatory neurotransmitters. Despite its name, it has no direct action at GABA receptors.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness, ataxia and tiredness are common.",
                "The ankles may swell, and weight may increase.",
                "Vision may blur or double.",
                "Children aged 3 to 12 may have mood swings, hostility or overactivity.",
            ],
            "serious": [
                "With opioids or in lung disease breathing can be depressed.",
                "DRESS and hypersensitivity of several organs can occur.",
                "Anaphylaxis and angioedema can occur.",
                "Misuse and dependence can occur. Stopping it suddenly can cause seizures.",
                "Suicidal thoughts can occur (class warning).",
            ],
        },
        "interactions": [
            "Opioids and other CNS depressants add to sedation and respiratory depression. Morphine raises gabapentin levels.",
            "Aluminium or magnesium antacids lower its absorption, so give it at least 2 hours after them.",
            "It has no cytochrome P450 interactions.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to gabapentin.",
        ],
        "cautions": [
            "In older people and those on opioids start low.",
            "Take care after substance misuse.",
            "Taper it over at least 1 week when stopping.",
        ],
        "boxed": [],
        "admin": [
            "Give it three times a day, because its half-life is short.",
            "Take it with or without food.",
            "Higher single doses are absorbed less well, so split large doses.",
        ],
        "monitor": [
            "Check kidney function.",
            "With opioids watch sedation and breathing.",
            "Watch mood and behaviour, especially in children.",
        ],
        "refs": ["opd_neurontin", "opd_neurontin_uk", "opd_nice_np", "opd_nice_ng59"],
        "check": [],
    },

    "amitriptyline": {
        "summary": "Amitriptyline is a tricyclic antidepressant. Low doses treat neuropathic pain and prevent migraine and chronic tension-type headache. It is very toxic in overdose.",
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
        "renal": [
            "There is no set adjustment. Use it with care and start low.",
        ],
        "hepatic": [
            "It is contraindicated in severe liver disease.",
            "In other liver disease start low and increase slowly.",
        ],
        "pregnancy": [
            "Use it only if needed. After late exposure the newborn may have withdrawal and anticholinergic effects.",
        ],
        "lactation": [
            "Small amounts enter milk. Low doses are often used, but weigh the risk and watch the infant for sedation.",
        ],
        "moa": "It blocks noradrenaline and serotonin reuptake, which strengthens the brain's own pain inhibition at low doses. It also blocks muscarinic, H1 and alpha-1 receptors and cardiac sodium channels, and this causes most of its adverse effects.",
        "adverse": {
            "common": [
                "Dry mouth, constipation, difficulty passing urine and blurred vision are common.",
                "Sedation and dizziness are common.",
                "Blood pressure may fall on standing, and the heart may beat fast.",
                "Weight may increase.",
            ],
            "serious": [
                "QT prolongation, conduction block and arrhythmia can occur. Overdose causes seizures, coma and death.",
                "Older people can become confused or delirious.",
                "Seizures can occur, because it lowers the threshold.",
                "Serotonergic drugs with it can cause serotonin syndrome.",
                "Sodium can fall.",
            ],
        },
        "interactions": [
            "MAO inhibitors and linezolid are contraindicated, because they cause serotonin syndrome.",
            "Fluoxetine, paroxetine and bupropion (CYP2D6 inhibitors) raise its level.",
            "Tramadol and other serotonergic drugs can cause serotonin syndrome and seizures.",
            "Haloperidol, ondansetron, macrolides and other drugs that prolong the QT interval can cause arrhythmia with it.",
            "Alcohol, opioids and sedatives add to sedation.",
            "Other anticholinergics can cause urinary retention, ileus and confusion with it.",
        ],
        "contra": [
            "Do not give it after a recent myocardial infarction.",
            "Do not give it in heart block, arrhythmia or coronary insufficiency.",
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it in severe liver disease.",
            "Do not give it in mania.",
        ],
        "cautions": [
            "Take care in angle-closure glaucoma and prostatic enlargement.",
            "Take care in epilepsy.",
            "Older people may fall or become confused.",
            "Prescribe small quantities to anyone at risk of self-harm.",
        ],
        "boxed": [
            "Antidepressants raise the risk of suicidal thoughts and behaviour in children, adolescents and young adults. Watch all patients for worsening mood.",
        ],
        "admin": [
            "Give it once at night, so that sedation helps sleep.",
            "Warn about morning drowsiness and driving.",
            "Taper it over weeks when stopping.",
        ],
        "monitor": [
            "Check an ECG before starting in heart disease, in older people and for doses above 75 mg.",
            "Ask about mood and suicidal thoughts early on.",
            "Check blood pressure on standing, and ask about falls.",
        ],
        "refs": ["opd_amitrip_uk", "opd_amitrip_us", "opd_nice_np"],
        "check": ["Enuresis doses by age follow the UK SmPC. Confirm on the current leaflet"],
    },

    "duloxetine": {
        "summary": "Duloxetine is an SNRI licensed for painful diabetic neuropathy. In the US it is also licensed for chronic musculoskeletal pain and fibromyalgia. It treats depression and generalised anxiety as well.",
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
        "paeds_note": "It is not licensed for neuropathic pain in children.",
        "renal": [
            "Avoid it when CrCl is below 30 mL/min.",
            "No change is needed in mild to moderate impairment.",
        ],
        "hepatic": [
            "Avoid it in any liver disease that causes hepatic impairment.",
            "Avoid it with heavy alcohol use.",
        ],
        "pregnancy": [
            "Late exposure can cause adaptation problems in the newborn and raises the risk of postpartum haemorrhage.",
            "Use it only if the benefit outweighs the risk.",
        ],
        "lactation": [
            "Low levels pass into milk. The EU label advises against breastfeeding.",
        ],
        "moa": "It blocks reuptake of serotonin and noradrenaline, which strengthens the pathways that inhibit pain in the spinal cord. It relieves pain whether or not mood changes.",
        "adverse": {
            "common": [
                "Nausea, often early, dry mouth, constipation and poor appetite are common.",
                "Sleepiness, dizziness, headache and poor sleep are common.",
                "Sweating and tiredness may occur.",
                "Sexual function may be affected.",
            ],
            "serious": [
                "Blood pressure can rise, or can fall on standing and cause falls.",
                "Hyponatraemia (SIADH) can occur, mainly in older people.",
                "The liver can be injured, with hepatitis and jaundice.",
                "Serotonin syndrome can occur.",
                "Bleeding can occur, especially with antiplatelets or anticoagulants.",
                "Stopping it can cause a discontinuation syndrome.",
            ],
        },
        "interactions": [
            "Fluvoxamine, ciprofloxacin and enoxacin strongly inhibit CYP1A2 and are contraindicated.",
            "MAO inhibitors, linezolid and IV methylene blue are contraindicated, because they cause serotonin syndrome.",
            "Tramadol, triptans and other antidepressants can cause serotonin syndrome with it.",
            "Levels of CYP2D6 substrates (tricyclics, flecainide, metoprolol) rise.",
            "Aspirin, NSAIDs, clopidogrel, warfarin and DOACs add to bleeding.",
            "Smoking induces CYP1A2 and lowers its level.",
        ],
        "contra": [
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it with a strong CYP1A2 inhibitor.",
            "Do not give it in liver disease with impairment.",
            "Do not give it when CrCl is below 30 mL/min.",
            "Do not start it in uncontrolled hypertension.",
        ],
        "cautions": [
            "Take care if there is a risk of angle-closure glaucoma.",
            "In bipolar disorder it may trigger mania.",
            "Take care after previous seizures.",
            "In older people watch sodium and falls.",
        ],
        "boxed": [
            "Antidepressants raise the risk of suicidal thoughts and behaviour in children, adolescents and young adults. Watch all patients for worsening mood.",
        ],
        "admin": [
            "Swallow capsules whole, and do not crush or open them.",
            "Take it with food to reduce nausea.",
            "Taper it over at least 2 weeks when stopping.",
        ],
        "monitor": [
            "Check blood pressure at baseline and during treatment.",
            "Check sodium in older people or with diuretics.",
            "Ask about mood and suicidal thoughts.",
            "Check liver tests if symptoms suggest liver injury.",
        ],
        "refs": ["opd_cymbalta_us", "opd_cymbalta_eu", "opd_nice_np"],
        "check": ["Paediatric GAD and fibromyalgia doses follow the US Cymbalta label. Confirm against the current revision"],
    },

    "baclofen": {
        "summary": "Baclofen is a GABA-B agonist that relaxes muscle. It treats spasticity of spinal or cerebral origin, by mouth or by intrathecal pump. Never stop it suddenly.",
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
        "renal": [
            "The kidney excretes most of it unchanged. In impairment or on haemodialysis start with about 5 mg/day.",
            "In end-stage kidney disease use it only if the benefit clearly outweighs the risk. Toxicity has occurred even at 5 mg/day.",
            "Haemodialysis can treat severe toxicity.",
        ],
        "hepatic": [
            "No dose change is expected, because the liver plays little role.",
            "It can raise liver enzymes, so use it with caution.",
        ],
        "pregnancy": [
            "Use it only if it is vital, especially in the first trimester.",
            "After use through pregnancy the newborn can have withdrawal, including seizures.",
        ],
        "lactation": [
            "Very small amounts pass into milk, and no effect on the infant is expected.",
        ],
        "moa": "It activates GABA-B receptors in the spinal cord, which reduces calcium entry and the release of excitatory transmitters. This inhibits mono- and polysynaptic reflexes and lowers tone.",
        "adverse": {
            "common": [
                "Drowsiness, dizziness, confusion and headache are common.",
                "Low tone and weakness may impair walking.",
                "Nausea and constipation may occur.",
                "The patient may pass urine often or retain it.",
            ],
            "serious": [
                "Sudden stopping or pump failure can cause hallucinations, seizures, high fever, rebound spasticity, rhabdomyolysis, multiorgan failure and death.",
                "Overdose, or accumulation in kidney impairment, can cause encephalopathy, coma and respiratory depression.",
                "The seizure threshold can fall.",
                "Hallucinations and psychosis can occur, more often in older people.",
            ],
        },
        "interactions": [
            "Alcohol, opioids, benzodiazepines and gabapentinoids add to sedation and respiratory depression.",
            "Antihypertensives add to hypotension.",
            "Tricyclic antidepressants lower tone further.",
            "With nephrotoxic drugs or falling kidney function it accumulates.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to baclofen.",
            "Do not give the intrathecal form in active infection, and never give it IV.",
        ],
        "cautions": [
            "Take care in kidney impairment.",
            "Take care in epilepsy.",
            "Take care in psychosis or confusion.",
            "Take care in respiratory disease.",
            "If spasticity helps posture or transfers, too much relaxation can reduce function.",
        ],
        "boxed": [
            "Suddenly stopping intrathecal baclofen, from any cause, can progress to rhabdomyolysis, multiorgan failure and death.",
        ],
        "admin": [
            "Give it with food or milk to reduce nausea.",
            "On admission or when the patient is nil by mouth, keep doses going by tube where possible.",
            "Taper it over 1 to 2 weeks when stopping.",
        ],
        "monitor": [
            "Check tone and function, and ask about falls.",
            "Check kidney function.",
            "Watch for sedation and confusion.",
            "In pump patients check refill dates, reservoir volume and early signs of withdrawal.",
        ],
        "refs": ["d09_lioresal_uk", "opd_baclofen_oral", "opd_baclofen_it", "ismp_high"],
        "check": ["The UK hospital-only ceiling of 100 mg/day was not re-read in the current SmPC. Confirm before use"],
    },

    "tizanidine": {
        "summary": "Tizanidine is a muscle relaxant that stimulates central alpha-2 receptors. It treats spasticity in multiple sclerosis, spinal cord injury and after stroke. It is short acting, so time each dose around the activities where tone matters most.",
        "adult": [
            {"for": "Spasticity", "routes": [
                {"route": "Oral tablets or capsules", "lines": ["Start 2 mg, up to every 6 to 8 hours, no more than 3 doses in 24 hours", "Increase by 2 to 4 mg per dose every 1 to 4 days", "Usual single dose up to 8 mg; maximum 36 mg/day"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Safety and efficacy in children have not been established.",
        "renal": [
            "CrCl below 25 mL/min: clearance falls by about half; use lower single doses during titration",
            "Raise the dose before raising the frequency.",
        ],
        "hepatic": [
            "The liver metabolises most of it. Avoid it in impairment, or use the lowest dose and check liver tests.",
        ],
        "pregnancy": [
            "Human data are limited. Use it only if the benefit justifies the risk.",
        ],
        "lactation": [
            "It is not known whether it enters milk, but this is likely because it is fat-soluble. Avoid it or monitor the infant.",
        ],
        "moa": "It stimulates presynaptic alpha-2 receptors in the spinal cord, so interneurones release less excitatory amino acid. This damps polysynaptic reflexes and spasticity.",
        "adverse": {
            "common": [
                "Sedation, dizziness and weakness are common.",
                "Dry mouth is common.",
                "Blood pressure and heart rate may fall.",
            ],
            "serious": [
                "With CYP1A2 inhibitors severe hypotension and sedation can occur.",
                "The liver can be injured. Enzymes rise, and rarely hepatitis or liver failure follows.",
                "Hallucinations and psychosis can occur.",
                "Stopping it suddenly can cause rebound hypertension, tachycardia and increased tone.",
            ],
        },
        "interactions": [
            "Fluvoxamine and ciprofloxacin raise its level many times over and are contraindicated.",
            "Avoid other CYP1A2 inhibitors or lower the dose. They include other fluoroquinolones, amiodarone, cimetidine and combined oral contraceptives.",
            "Antihypertensives and clonidine add to hypotension and bradycardia.",
            "Alcohol and other CNS depressants add to sedation.",
            "Smoking lowers its level.",
        ],
        "contra": [
            "Do not give it with fluvoxamine or ciprofloxacin.",
            "Do not give it after hypersensitivity to tizanidine.",
        ],
        "cautions": [
            "Patients with spinal cord injury often get ciprofloxacin for urinary infection, so check before every new antibiotic.",
            "Take care in older people and in kidney impairment.",
            "Take care after previous QT prolongation.",
        ],
        "boxed": [],
        "admin": [
            "Food changes the absorption of tablets and capsules in different ways. Take it the same way each time, and do not switch casually.",
            "Reduce it by 2 to 4 mg/day when stopping.",
        ],
        "monitor": [
            "Check blood pressure and heart rate.",
            "Check liver tests at baseline, and then at 1, 3 and 6 months.",
            "Watch for sedation.",
        ],
        "refs": ["opd_zanaflex", "ismp_lasa"],
        "check": ["Liver test schedule (1, 3 and 6 months) is from US labelling. Indian leaflets vary"],
    },

    "nortriptyline": {
        "summary": "Nortriptyline is a tricyclic and the active metabolite of amitriptyline. It is used off-label for neuropathic pain and to prevent headache. It sedates less than amitriptyline and has fewer anticholinergic effects.",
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
        "paeds_note": "It is not recommended in children under 12. Adolescent dosing is in the adult section.",
        "renal": [
            "There is no set adjustment, so start low.",
        ],
        "hepatic": [
            "Avoid it in severe liver disease (UK label).",
            "In other liver disease use lower doses and titrate slowly.",
        ],
        "pregnancy": [
            "Use it only if needed. After late exposure the newborn may have withdrawal.",
        ],
        "lactation": [
            "Small amounts enter milk. The UK label advises against breastfeeding.",
        ],
        "moa": "It mainly blocks noradrenaline reuptake, and serotonin reuptake less, which strengthens the brain's own pain inhibition. It blocks muscarinic, H1 and alpha-1 receptors less than amitriptyline does.",
        "adverse": {
            "common": [
                "Dry mouth, constipation, blurred vision and slow urination may occur.",
                "Drowsiness and tremor may occur.",
                "Blood pressure may fall on standing, and the heart may beat fast.",
            ],
            "serious": [
                "Conduction delay, QT prolongation and arrhythmia can occur. It is very toxic in overdose.",
                "Seizures can occur.",
                "Serotonergic drugs with it can cause serotonin syndrome.",
                "Sodium can fall.",
                "In bipolar disorder mania can occur.",
            ],
        },
        "interactions": [
            "MAO inhibitors, linezolid and IV methylene blue are contraindicated.",
            "Fluoxetine, paroxetine, bupropion and cimetidine raise its level.",
            "Tramadol and other serotonergic drugs can cause serotonin syndrome with it.",
            "Drugs that prolong the QT interval can cause arrhythmia with it.",
            "Alcohol, opioids and sedatives add to sedation.",
        ],
        "contra": [
            "Do not give it after a recent myocardial infarction, or in heart block or arrhythmia.",
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it in severe liver disease or mania (UK label).",
            "Do not give it during breastfeeding (UK label).",
        ],
        "cautions": [
            "Take care in angle-closure glaucoma and prostatic enlargement.",
            "Take care in epilepsy.",
            "Prescribe small quantities to people at risk of self-harm.",
            "Indian fixed-dose combinations may contain pregabalin, so check each component.",
        ],
        "boxed": [
            "Antidepressants raise the risk of suicidal thoughts and behaviour in children, adolescents and young adults. Watch all patients for worsening mood.",
        ],
        "admin": [
            "Give it usually once at night.",
            "Taper it when stopping.",
        ],
        "monitor": [
            "Check the ECG in heart disease, in older people and at higher doses.",
            "Ask about mood and suicidal thoughts.",
            "Above 100 mg/day check the plasma level.",
        ],
        "refs": ["pn_nortrip_us", "pn_nortrip_uk", "pn_neupsig"],
        "check": ["Low-dose titration for pain (10 to 25 mg steps) is general practice. NeuPSIG gives only the class range"],
    },

    "capsaicin": {
        "summary": "Capsaicin is a TRPV1 agonist put on the skin for localised peripheral neuropathic pain. The 8% patch is a second-line treatment given in a clinic. Patients apply the 0.075% cream themselves several times a day.",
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
        "paeds_note": "It is not established in children. Both products are for adults.",
        "renal": [
            "No dose change is needed, because very little reaches the blood.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "Very little reaches the blood and no harm is known, but data are limited.",
        ],
        "lactation": [
            "After the patch some advise stopping breastfeeding on the day of treatment. The cream is unlikely to matter unless it is on the breast.",
        ],
        "moa": "It activates TRPV1 channels on pain-carrying C fibres. The skin burns at first, and then the nerve endings stop working and retract, which reduces pain for weeks to months.",
        "adverse": {
            "common": [
                "The site burns, reddens, hurts and itches, most during and soon after application.",
                "Treatment pain may raise blood pressure for a short time.",
                "Inhaling it may cause cough or sneezing.",
            ],
            "serious": [
                "It can burn the skin if it is left on too long or put on the wrong area.",
                "It irritates the eyes and mucous membranes on contact.",
                "Sensation at the site can fall, usually for a time.",
            ],
        },
        "interactions": [
            "It has no significant systemic interactions.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to capsaicin.",
            "Do not put it on broken or inflamed skin.",
            "Do not put the patch on the face, on the scalp above the hairline or near mucous membranes.",
        ],
        "cautions": [
            "Pain can raise blood pressure, so take care in uncontrolled hypertension or after a recent cardiovascular event.",
            "If the feet have reduced sensation, check the skin carefully.",
            "With the cream wash the hands after use, and avoid hot showers soon after.",
        ],
        "boxed": [],
        "admin": [
            "For the patch wear nitrile gloves, use a ventilated room, mark the painful area and cut the patch to size.",
            "A topical anaesthetic or oral analgesia beforehand is optional.",
            "Remove it with the cleansing gel, and then wash the skin.",
            "Use cool packs and oral analgesia for pain after treatment.",
        ],
        "monitor": [
            "Check blood pressure during the patch session.",
            "Score pain at 2 to 12 weeks to decide whether to repeat it.",
        ],
        "refs": ["pn_qutenza_eu", "pn_qutenza_us", "pn_axsain_uk", "pn_neupsig"],
        "check": ["Breastfeeding advice after the patch is not clearly stated in the labels read. Confirm with the current SmPC"],
    },

    "methylcobalamin": {
        "summary": "Methylcobalamin (mecobalamin) is a coenzyme form of vitamin B12. It is licensed in Japan and widely used in India for peripheral neuropathy, but evidence that it relieves pain is weak. It treats B12 deficiency like other forms of B12.",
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
        "renal": [
            "No dose change is needed at usual doses.",
        ],
        "hepatic": ["No dose change is needed"],
        "pregnancy": [
            "No harm has been reported at approved doses.",
        ],
        "lactation": [
            "Vitamin B12 passes into milk normally, and usual doses are compatible.",
        ],
        "moa": "It is a cofactor for methionine synthase, which supports methylation, myelin and nerve repair. Animal work suggests that it helps axons regrow. Its benefit for neuropathic pain in people is unproven.",
        "adverse": {
            "common": [
                "Poor appetite, nausea and diarrhoea are uncommon.",
                "A rash may appear.",
                "An injection may cause pain or hardness at the site, headache, sweating or a hot feeling.",
            ],
            "serious": [
                "After an injection an anaphylactoid reaction can cause a fall in blood pressure and breathlessness.",
            ],
        },
        "interactions": [
            "The labels list no important interactions.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to any vitamin B12 product. Do not give the injection after hypersensitivity to mannitol.",
        ],
        "cautions": [
            "Do not let it replace a neuropathic drug with good evidence or a search for the cause.",
            "If B12 deficiency is confirmed, find the cause (pernicious anaemia, metformin, diet) and give standard replacement.",
            "Indian fixed-dose combinations may contain pregabalin, so check each component.",
        ],
        "boxed": [],
        "admin": [
            "Light breaks down the injection. Use it promptly after opening and protect it from light.",
            "For IM use rotate sites and avoid areas rich in nerves.",
        ],
        "monitor": [
            "Follow symptoms, and stop it if there is no benefit.",
            "When treating deficiency check serum B12, the blood count and MMA or homocysteine.",
        ],
        "refs": ["pn_mecobal_jp", "d09_methycobal_inj", "d09_rozebalamin_pmda", "pn_julian2020"],
        "check": ["No Indian national guideline or CDSCO label was found. Doses follow Japanese labels", "Evidence for neuropathic pain is weak (Julian 2020 review)"],
    },

    "tolperisone": {
        "summary": "Tolperisone is a muscle relaxant that acts in the brain and spinal cord. Since 2013 the EU licence has covered only post-stroke spasticity in adults. In India it is widely used for muscle spasm with back pain, which is outside that licence.",
        "adult": [
            {"for": "Post-stroke spasticity (EU indication)", "routes": [
                {"route": "Oral", "lines": ["150 to 450 mg/day in 3 divided doses", "Take after meals with a glass of water", "Titrate to response and tolerance"]},
            ]},
            {"for": "Muscle spasm with low back pain (Indian use)", "routes": [
                {"route": "Oral, immediate or modified release", "lines": ["Indian products use the same daily range; modified-release forms are given once or twice daily", "Follow the specific product leaflet; benefit is not established in EU review"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not recommended in children since the 2013 EU review. Older paediatric doses are no longer licensed.",
        "renal": [
            "In moderate impairment titrate for each patient, and monitor the patient and kidney function closely.",
            "It is not recommended in severe impairment.",
        ],
        "hepatic": [
            "In moderate impairment titrate for each patient with close monitoring.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Data are insufficient. Avoid it, especially in the first trimester, unless it is clearly needed.",
        ],
        "lactation": [
            "It is contraindicated during breastfeeding.",
        ],
        "moa": "It blocks voltage-gated sodium and calcium channels in the brainstem and spinal cord, which damps mono- and polysynaptic reflexes. It stabilises membranes as lidocaine does, and causes little sedation.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness and headache are uncommon.",
                "Indigestion and nausea may occur.",
                "Weakness and tiredness may occur.",
            ],
            "serious": [
                "Hypersensitivity makes up about half of all reports. It causes rash, flushing, angioedema, breathlessness and hypotension.",
                "Anaphylaxis is rare.",
            ],
        },
        "interactions": [
            "Levels of CYP2D6 substrates may rise. These include metoprolol, nebivolol, venlafaxine, dextromethorphan and some tricyclics and antipsychotics.",
            "With another centrally acting muscle relaxant consider a lower dose.",
            "It strengthens the effect of NSAIDs.",
            "Taken without food it is absorbed less.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to tolperisone or eperisone.",
            "Do not give it in myasthenia gravis.",
            "Do not give it during breastfeeding.",
        ],
        "cautions": [
            "A patient with lidocaine allergy may react to it.",
            "Stop it at the first sign of hypersensitivity and never restart it.",
            "Its use in low back pain is off-licence in the EU.",
        ],
        "boxed": [],
        "admin": [
            "Take it after meals, the same way each time.",
            "Warn about allergic symptoms before the first dose.",
        ],
        "monitor": [
            "Check the skin, breathing and blood pressure for hypersensitivity, especially early.",
            "In impairment check kidney and liver function.",
        ],
        "refs": ["pn_ema_tolperisone", "pn_tolperisone_hu"],
        "check": ["Indian modified-release schedules (for example 450 mg once daily) were not confirmed from a CDSCO label", "Evidence for back pain is thin. EMA found benefit not shown outside post-stroke spasticity"],
    },

    "thiocolchicoside": {
        "summary": "Thiocolchicoside is a muscle relaxant. Short courses are added to other treatment for painful muscle contracture in acute spinal conditions. The EU limits it to 7 days orally or 5 days IM, because a metabolite damages dividing cells.",
        "adult": [
            {"for": "Painful muscle contracture in acute spinal pathology (16 years and older)", "routes": [
                {"route": "Oral", "lines": ["8 mg every 12 hours", "Maximum 16 mg/day, for no more than 7 days"]},
                {"route": "IM", "lines": ["4 mg every 12 hours", "Maximum 8 mg/day, for no more than 5 days"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "Contraindicated under 16 years.",
        "renal": [
            "There are no data. Keep to the short course and the lowest dose.",
        ],
        "hepatic": [
            "Avoid it in liver disease. Hepatitis has been reported, mostly with NSAIDs or paracetamol.",
        ],
        "pregnancy": [
            "It is contraindicated throughout pregnancy, because of the aneuploidy risk.",
            "Women who could become pregnant must use effective contraception.",
        ],
        "lactation": [
            "It is contraindicated.",
        ],
        "moa": "It modulates GABA-A receptors and relaxes muscle. It also blocks glycine receptors, which explains why it can cause seizures. Its metabolite 3-demethylthiocolchicine can give dividing cells an abnormal number of chromosomes.",
        "adverse": {
            "common": [
                "Diarrhoea and stomach pain are common. Nausea and vomiting may occur.",
                "Drowsiness may occur.",
                "Itching and urticaria may occur.",
            ],
            "serious": [
                "Seizures can occur, especially in epilepsy or brain injury.",
                "Angioedema and anaphylaxis can occur, mainly after an IM injection.",
                "The patient can faint after an IM injection.",
                "Cytolytic or cholestatic hepatitis can occur.",
            ],
        },
        "interactions": [
            "Severe hepatitis has been reported with NSAIDs and paracetamol (Indian label).",
            "Other sedatives and alcohol add to drowsiness.",
        ],
        "contra": [
            "Do not give it in pregnancy or breastfeeding.",
            "Do not give it to a woman who could become pregnant without contraception.",
            "Do not give it under 16 years.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "In epilepsy, recent craniotomy or head injury avoid it or use it with great care.",
            "In men aneuploidy may affect fertility.",
            "Indian fixed-dose combinations contain aceclofenac or etoricoxib, so check the course length.",
        ],
        "boxed": [
            "In 2013 the European Medicines Agency restricted it to short courses at limited doses. A metabolite causes aneuploidy, which risks birth defects, miscarriage, reduced male fertility and cancer.",
        ],
        "admin": [
            "Stop it if diarrhoea develops.",
            "Confirm that a woman is not pregnant before starting.",
        ],
        "monitor": [
            "Check pregnancy status.",
            "Watch for seizures in patients at risk.",
            "With an NSAID or paracetamol ask about liver symptoms.",
        ],
        "refs": ["pn_ema_tcc", "pn_myoril_in"],
        "check": ["Renal dosing is not addressed in the EMA or Indian labels read"],
    },

    "cyclobenzaprine": {
        "summary": "Cyclobenzaprine is a muscle relaxant that acts in the brain and is similar to a tricyclic. It gives short-term relief of muscle spasm in acute painful conditions such as low back pain. It does not treat spasticity.",
        "adult": [
            {"for": "Acute muscle spasm, including acute low back pain", "routes": [
                {"route": "Oral tablets", "lines": ["5 mg three times daily", "May increase to 10 mg three times daily", "Use for no more than 2 to 3 weeks"]},
            ]},
            {"for": "Older adults or mild hepatic impairment", "routes": [
                {"route": "Oral", "lines": ["Start 5 mg and titrate slowly"]},
            ]},
        ],
        "paeds": [],
        "paeds_note": "It is not established under 15 years.",
        "renal": ["It has not been studied, so use it with care"],
        "hepatic": [
            "In mild impairment start with 5 mg and increase it slowly.",
            "It is not recommended in moderate to severe impairment.",
        ],
        "pregnancy": [
            "Animal studies show no harm, but human data are limited. Use it only if needed.",
        ],
        "lactation": [
            "It is not known whether it enters milk. Amitriptyline, which is closely related, does, so use it with caution.",
        ],
        "moa": "It acts in the brainstem to reduce constant motor activity, mainly through serotonergic and noradrenergic pathways. Its structure is almost identical to that of amitriptyline.",
        "adverse": {
            "common": [
                "Drowsiness, dizziness, tiredness and poor concentration are common.",
                "Dry mouth, constipation and blurred vision are common.",
                "Nausea may occur.",
            ],
            "serious": [
                "Arrhythmia, conduction delay and tachycardia can occur.",
                "Serotonergic drugs with it can cause serotonin syndrome.",
                "Seizures can occur.",
                "Urinary retention and angle-closure glaucoma can occur.",
            ],
        },
        "interactions": [
            "MAO inhibitors are contraindicated.",
            "SSRIs, SNRIs, tricyclics, tramadol and triptans can cause serotonin syndrome with it.",
            "Alcohol, opioids and benzodiazepines add to sedation.",
            "Anticholinergic drugs add to its anticholinergic effects.",
            "Tramadol and bupropion can cause seizures with it.",
        ],
        "contra": [
            "Do not give it with an MAO inhibitor or within 14 days of one.",
            "Do not give it in the recovery phase of myocardial infarction.",
            "Do not give it in arrhythmia, heart block or conduction disturbance.",
            "Do not give it in heart failure.",
            "Do not give it in hyperthyroidism.",
        ],
        "cautions": [
            "Older adults may fall or become confused, so avoid it where possible.",
            "Take care in angle-closure glaucoma and urinary retention.",
            "For spasticity use baclofen or tizanidine instead.",
        ],
        "boxed": [],
        "admin": [
            "Give short courses only.",
            "Taking most of the day's dose at night reduces daytime sedation.",
        ],
        "monitor": [
            "Watch for sedation and confusion.",
            "Check the heart rate in cardiac disease.",
        ],
        "refs": ["pn_cyclobenzaprine_us", "an_acp_lbp"],
        "check": ["It is not widely marketed in India. Availability varies"],
    },

    "haloperidol": {
        "summary": "Haloperidol is a typical antipsychotic. It is used briefly for distressing agitation in delirium and for acute agitation or psychosis. It also treats tics, chorea and nausea in palliative care. Watch the QT interval and extrapyramidal effects.",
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
        "paeds_note": "It is not for children under 3. Injection is not approved for children in the US.",
        "renal": [
            "Adjustment is not usually needed. In severe impairment start low.",
        ],
        "hepatic": [
            "Halve the starting dose and titrate slowly (UK label).",
        ],
        "pregnancy": [
            "After exposure in the third trimester the newborn may have extrapyramidal and withdrawal symptoms.",
            "Use it only if the benefit justifies the risk.",
        ],
        "lactation": [
            "It passes into milk. The US label advises against breastfeeding, and the UK label asks for the benefit to be weighed against the risk.",
        ],
        "moa": "It strongly blocks dopamine D2 receptors in mesolimbic pathways, which calms agitation and psychosis. The same block in the nigrostriatal pathway causes extrapyramidal effects, and in the chemoreceptor trigger zone it stops vomiting.",
        "adverse": {
            "common": [
                "Akathisia, acute dystonia and parkinsonism are common.",
                "Sedation may occur.",
                "Blood pressure may fall on standing, less than with other antipsychotics.",
            ],
            "serious": [
                "QT prolongation, torsades de pointes and sudden death can occur.",
                "Neuroleptic malignant syndrome can occur.",
                "Longer use can cause tardive dyskinesia.",
                "The seizure threshold can fall.",
                "Dystonia can affect the larynx.",
            ],
        },
        "interactions": [
            "Ondansetron, amiodarone, macrolides, fluoroquinolones, quetiapine and other drugs that prolong the QT interval add to the risk.",
            "Levodopa and dopamine agonists oppose it, and it opposes them.",
            "CYP3A4 or CYP2D6 inhibitors raise its level. Carbamazepine, phenytoin and rifampicin lower it.",
            "With lithium toxicity to the nervous system has been reported.",
            "Other CNS depressants add to sedation.",
        ],
        "contra": [
            "Do not give it in Parkinson's disease.",
            "Do not give it in dementia with Lewy bodies.",
            "Do not give it in coma or severe CNS depression.",
            "Do not give it in known QT prolongation or congenital long QT.",
            "Do not give it after a recent myocardial infarction or in uncompensated heart failure.",
        ],
        "cautions": [
            "Correct potassium and magnesium first.",
            "After brain injury rigidity and sedation can confuse the neurological examination.",
            "The 2018 PADIS guideline says not to use it routinely to prevent or treat ICU delirium. Look for the cause first.",
            "Stop it once the agitation settles, and do not continue it to the ward without a reason.",
        ],
        "boxed": [
            "Antipsychotics raise the risk of death in older people with dementia-related psychosis. It is not approved for that use.",
        ],
        "admin": [
            "The label gives the lactate injection by the IM route.",
            "The decanoate (depot) is IM only and is never given IV.",
            "Have an anticholinergic ready for acute dystonia.",
        ],
        "monitor": [
            "Check the ECG and QTc before and during repeated doses, especially IV.",
            "Check potassium and magnesium.",
            "Look for extrapyramidal signs, and check temperature for neuroleptic malignant syndrome.",
        ],
        "refs": ["icu_haloperidol_uk", "icu_haloperidol_us", "d09_haloperidol_tab", "op_padis"],
        "check": ["UK hepatic advice (halve starting dose) is recalled from the UK label. Confirm it on the current emc text"],
    },

    "quetiapine": {
        "summary": "Quetiapine is an atypical antipsychotic. It is used off-label for agitated delirium in ICU and for psychosis in Parkinson's disease or Lewy body dementia. It is licensed for schizophrenia, bipolar disorder and as an add-on for depression.",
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
        "hepatic": [
            "Start with 25 mg/day and increase it by 25 to 50 mg/day.",
        ],
        "pregnancy": [
            "After exposure in the third trimester the newborn may have extrapyramidal and withdrawal symptoms.",
            "Use it only if the benefit justifies the risk.",
        ],
        "lactation": [
            "Small amounts pass into milk. Weigh the benefit, and watch the infant for sedation.",
        ],
        "moa": "It blocks serotonin 5-HT2A and dopamine D2 receptors. It leaves D2 quickly, so extrapyramidal effects are few. It strongly blocks H1 and alpha-1 receptors, which explains the sedation and hypotension.",
        "adverse": {
            "common": [
                "Sedation, dizziness and headache are common.",
                "Blood pressure may fall on standing, and the heart may beat fast.",
                "Dry mouth and constipation may occur.",
                "Weight, glucose and lipids may rise.",
            ],
            "serious": [
                "The QT interval can lengthen.",
                "Neuroleptic malignant syndrome can occur.",
                "Syncope and falls can occur.",
                "Seizures can occur.",
                "Neutropenia and agranulocytosis are rare.",
                "Tardive dyskinesia can occur.",
            ],
        },
        "interactions": [
            "With clarithromycin, ketoconazole, ritonavir or another strong CYP3A4 inhibitor reduce the dose to one sixth.",
            "Phenytoin, carbamazepine and rifampicin induce CYP3A4 and lower its level sharply. It may need up to 5 times the dose.",
            "Other drugs that prolong the QT interval add to the risk.",
            "Opioids, benzodiazepines and alcohol add to sedation and respiratory depression.",
            "Antihypertensives add to the fall in blood pressure on standing.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it with a strong CYP3A4 inhibitor (UK label).",
        ],
        "cautions": [
            "Take care in congenital long QT or with other drugs that prolong the QT interval.",
            "Older people may fall or become confused, and in dementia stroke is a risk.",
            "In diabetes check glucose.",
            "If it was started in ICU do not continue it after discharge without a reason.",
        ],
        "boxed": [
            "Antipsychotics raise the risk of death in older people with dementia-related psychosis. It is not approved for that use.",
            "For its use in depression the warning is for suicidal thoughts in children, adolescents and young adults.",
        ],
        "admin": [
            "Immediate-release tablets can be crushed and given by tube.",
            "Do not crush extended-release tablets.",
            "Give most of the dose at night, so that sedation helps sleep.",
        ],
        "monitor": [
            "With other QT drugs check the QTc.",
            "Check blood pressure lying and standing.",
            "In longer use check glucose, lipids and weight.",
            "In ICU review the need every day.",
        ],
        "refs": ["icu_seroquel", "icu_devlin2010", "op_padis", "pi"],
        "check": ["Low starting doses for Parkinson's or Lewy body psychosis are general practice, not a label dose", "Contraindication with strong CYP3A4 inhibitors is UK SmPC wording. The US label reduces the dose instead"],
    },

    "acetazolamide": {
        "summary": "Acetazolamide is a carbonic anhydrase inhibitor. It lowers CSF production in idiopathic intracranial hypertension (IIH). It is also used as an add-on in epilepsy, for glaucoma, and to prevent acute mountain sickness.",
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
        "renal": [
            "It is contraindicated in marked kidney disease.",
            "In lesser impairment it accumulates and worsens acidosis, so reduce the dose or lengthen the interval.",
        ],
        "hepatic": [
            "It is contraindicated in marked liver disease and cirrhosis, because it can bring on hepatic encephalopathy.",
        ],
        "pregnancy": [
            "It causes malformations in animals. The UK label advises against its use, especially in the first trimester.",
            "In IIH discuss the risks, and consider stopping it during pregnancy.",
        ],
        "lactation": [
            "Levels in milk are low and harm is unlikely, but use it with great caution.",
        ],
        "moa": "It inhibits carbonic anhydrase in the choroid plexus, kidney and eye. Less CSF and aqueous humour is made, and bicarbonate is lost in the urine. The metabolic acidosis that results also raises the seizure threshold and stimulates breathing at altitude.",
        "adverse": {
            "common": [
                "Hands, feet and lips tingle, and patients may be tired or low in mood.",
                "Fizzy drinks taste flat or metallic.",
                "Nausea, diarrhoea and poor appetite may occur.",
                "Patients pass more urine.",
            ],
            "serious": [
                "Metabolic acidosis and hypokalaemia can develop.",
                "Kidney stones can form.",
                "Severe skin reactions include Stevens-Johnson syndrome and toxic epidermal necrolysis.",
                "Agranulocytosis and aplastic anaemia can occur.",
                "Fulminant hepatic necrosis is rare.",
            ],
        },
        "interactions": [
            "High-dose aspirin can cause salicylate toxicity and severe acidosis with it.",
            "Topiramate and zonisamide add to acidosis and kidney stones.",
            "Other diuretics and steroids add to hypokalaemia.",
            "It raises the phenytoin level and adds to osteomalacia.",
            "It lowers the lithium level.",
        ],
        "contra": [
            "Do not give it when sodium or potassium is low.",
            "Do not give it in hyperchloraemic acidosis.",
            "Do not give it in marked kidney or liver disease, including cirrhosis.",
            "Do not give it in adrenal insufficiency.",
            "Do not use it long term in chronic angle-closure glaucoma.",
            "Do not give it in sulfonamide hypersensitivity.",
        ],
        "cautions": [
            "Take care in older people and in urinary obstruction.",
            "Take care in respiratory acidosis or severe COPD.",
            "When vision is failing, it does not replace CSF diversion or optic nerve sheath fenestration.",
        ],
        "boxed": [],
        "admin": [
            "Take it with food.",
            "Slow-release capsules (250 to 500 mg) can be given once or twice daily.",
            "Encourage fluids to lower the risk of stones.",
        ],
        "monitor": [
            "Check sodium, potassium and bicarbonate at baseline and from time to time.",
            "In IIH follow visual fields, acuity and papilloedema.",
            "Check the blood count during long-term use.",
        ],
        "refs": ["opd_iihtt", "opd_mollan", "opd_diamox_uk", "opd_diamox_us"],
        "check": ["IV 500 mg dose for acute angle closure is from general practice. IV product not covered by the labels cited", "Renal interval adjustment numbers vary by reference. Confirm locally"],
    },

    "pantoprazole": {
        "summary": "Pantoprazole is a proton pump inhibitor. It prevents stress ulcers in neurocritical care patients at risk, and protects the stomach with antiplatelets or steroids. It also treats reflux and peptic ulcer. It is the preferred proton pump inhibitor with clopidogrel.",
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
        "hepatic": [
            "In severe impairment the UK label limits it to 20 mg/day and advises liver test checks.",
            "The US label advises no change.",
        ],
        "pregnancy": [
            "Large data sets show no clear rise in malformations. Use it if needed.",
        ],
        "lactation": [
            "Small amounts enter milk, and it is generally considered acceptable.",
        ],
        "moa": "It irreversibly blocks the H+/K+ ATPase proton pump in gastric parietal cells and suppresses acid for over 24 hours. Acid activates it, so it works best when taken before a meal.",
        "adverse": {
            "common": [
                "Diarrhoea, abdominal pain, nausea and wind may occur.",
                "Headache and dizziness may occur.",
                "The vein at the IV site may become inflamed.",
            ],
            "serious": [
                "Clostridioides difficile diarrhoea can occur.",
                "Long use can lower magnesium and cause arrhythmia or seizures.",
                "Acute tubulointerstitial nephritis can occur.",
                "Long-term high doses can lead to fractures.",
                "Cutaneous or systemic lupus can occur.",
                "Acid suppression has raised concern about hospital pneumonia. In the REVISE trial it was no more frequent than with placebo in ventilated adults.",
            ],
        },
        "interactions": [
            "It has no meaningful interaction with clopidogrel and is the preferred proton pump inhibitor.",
            "It raises methotrexate levels at high dose.",
            "It lowers mycophenolate exposure.",
            "Ketoconazole, itraconazole, iron and some kinase inhibitors are absorbed less.",
            "Rilpivirine is contraindicated.",
            "With warfarin watch the INR.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to pantoprazole or other benzimidazole proton pump inhibitors.",
            "Do not give it with rilpivirine.",
        ],
        "cautions": [
            "Ventilation alone is not a firmly proven risk factor for stress ulcers. The Society of Critical Care Medicine (2024) does not advise it in low-risk patients who are fed enterally.",
            "In long-term use review the need, and check magnesium.",
            "Steroids alone are not a clear reason to give it. Add it when there are other GI risks.",
            "The brand name Protonix has been confused with protamine in theatres and ICU.",
        ],
        "boxed": [],
        "admin": [
            "Swallow tablets whole, 1 hour before a meal.",
            "For IV use reconstitute a 40 mg vial with 10 mL 0.9% sodium chloride.",
            "Indian fixed-dose combinations with domperidone or levosulpiride add the risks of those drugs.",
        ],
        "monitor": [
            "Review whether it is still needed, especially at ICU discharge.",
            "In long use, or with diuretics or digoxin, check magnesium.",
            "Ask about diarrhoea.",
        ],
        "refs": ["opd_revise", "opd_sccm_sup", "opd_protonix_iv", "opd_protonix_oral", "ismp_lasa", "pi"],
        "check": ["REVISE figures are from its abstract and a trial summary, and the SCCM/ASHP advice from its abstract and the society's own page. The full texts were not read", "High-dose regimen for GI bleeding is from international consensus, not the label", "UK hepatic cap of 20 mg/day is recalled from the UK label. Confirm it on emc"],
    },

    "ondansetron": {
        "summary": "Ondansetron is a 5-HT3 receptor antagonist. It prevents and treats nausea and vomiting after surgery, including craniotomy and spine surgery, and nausea from chemotherapy or radiotherapy.",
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
        "hepatic": [
            "In severe impairment (Child-Pugh 10 or more) the maximum is 8 mg/day.",
        ],
        "pregnancy": [
            "In the first 12 weeks oral clefts rise slightly, by about 3 extra per 10,000 births (MHRA 2020).",
            "In hyperemesis it is second line after licensed options. Decide together with the patient.",
        ],
        "lactation": [
            "Low levels enter milk. IV doses up to 4 mg/day are unlikely to matter.",
        ],
        "moa": "It blocks 5-HT3 receptors on vagal nerves in the gut and in the chemoreceptor trigger zone. This stops the vomiting reflex that serotonin triggers.",
        "adverse": {
            "common": [
                "Headache is common.",
                "Constipation is common.",
                "The patient may flush or feel warm.",
            ],
            "serious": [
                "QT prolongation and torsades de pointes can occur and depend on the dose.",
                "Serotonergic drugs with it can cause serotonin syndrome.",
                "It can hide ileus or gastric distension.",
                "Hypersensitivity can occur, including anaphylaxis.",
            ],
        },
        "interactions": [
            "Apomorphine is contraindicated, because blood pressure falls profoundly and the patient loses consciousness.",
            "Haloperidol, quetiapine, amiodarone, macrolides and other drugs that prolong the QT interval add to the QT risk.",
            "SSRIs, SNRIs, tramadol, fentanyl and methylene blue can cause serotonin syndrome with it.",
            "It weakens pain relief from tramadol.",
        ],
        "contra": [
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it with apomorphine.",
            "Avoid it in congenital long QT syndrome.",
        ],
        "cautions": [
            "Correct low potassium and magnesium first.",
            "In older people keep IV doses to 8 mg or less, infused over 15 minutes (UK).",
            "Persistent vomiting after neurosurgery can mean raised ICP, hydrocephalus or bleeding, so assess the patient before treating.",
        ],
        "boxed": [],
        "admin": [
            "Give no more than 16 mg in a single IV dose.",
            "Orally disintegrating tablets dissolve on the tongue without water.",
        ],
        "monitor": [
            "Check the ECG in patients with QT risk factors or on other QT drugs.",
            "Check electrolytes.",
            "Follow bowel function.",
        ],
        "refs": ["opd_zofran_iv", "opd_zofran_oral", "d09_mhra_ondansetron", "pi"],
        "check": ["UK limit of 8 mg per IV dose in over-65s or over-75s (chemotherapy dosing) is recalled from the UK label. Confirm it on emc"],
    },

    "aspirin": {
        "summary": "Aspirin is an antiplatelet that blocks COX-1 irreversibly. It is given within 24 hours of an ischaemic stroke once haemorrhage is excluded. After a minor stroke or high-risk TIA it is given with clopidogrel for 21 days, and then long term for secondary prevention.",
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
        "renal": [
            "Avoid it in severe impairment (GFR under 10 mL/min).",
            "A low dose is usually acceptable in milder impairment. Watch for kidney injury and bleeding.",
        ],
        "hepatic": [
            "Avoid it in severe impairment, because of the risk of bleeding.",
        ],
        "pregnancy": [
            "A low dose (75 to 150 mg) is used to prevent pre-eclampsia in high-risk pregnancy.",
            "Avoid analgesic doses in the third trimester, because the ductus can close and bleeding can occur.",
        ],
        "lactation": [
            "Low antiplatelet doses are generally acceptable. Avoid regular analgesic doses, because of a theoretical risk of Reye's syndrome.",
        ],
        "moa": "It acetylates COX-1 in platelets for their 7 to 10 day lifespan, which stops thromboxane A2 production and platelet aggregation. Higher doses also inhibit COX-2 and relieve pain and inflammation.",
        "adverse": {
            "common": [
                "Dyspepsia, nausea and gastric erosions are common.",
                "Bruising and nosebleeds may occur.",
            ],
            "serious": [
                "The gut can ulcerate, and major bleeding can occur.",
                "Intracranial haemorrhage can occur.",
                "Bronchospasm and angioedema can occur in aspirin-sensitive asthma.",
                "High doses can cause salicylate toxicity, with tinnitus, acidosis and confusion.",
                "Children can develop Reye's syndrome.",
            ],
        },
        "interactions": [
            "Anticoagulants, other antiplatelets and thrombolytics add to bleeding.",
            "Ibuprofen or naproxen taken before aspirin can block its antiplatelet effect.",
            "NSAIDs, SSRIs and steroids add to gastrointestinal bleeding.",
            "It adds to methotrexate toxicity.",
            "High-dose aspirin with acetazolamide can cause severe acidosis.",
        ],
        "contra": [
            "Do not give it in active peptic ulcer or bleeding.",
            "Do not give it in haemophilia or another bleeding disorder.",
            "Do not give it after hypersensitivity to aspirin or an NSAID.",
            "Do not give it to children under 16 except in specialist use.",
            "Do not give it in severe kidney or liver failure.",
        ],
        "cautions": [
            "After a peptic ulcer add a PPI.",
            "Uncontrolled hypertension raises the risk of bleeding.",
            "Before elective spine or cranial surgery, weigh the risk to a stent or of stroke against bleeding, together with the treating cardiologist or neurologist.",
            "In G6PD deficiency higher doses can cause haemolysis.",
        ],
        "boxed": [],
        "admin": [
            "Give it with or after food.",
            "Dispersible tablets can go by nasogastric tube. Give 300 mg rectally if swallowing is unsafe.",
            "Do not crush enteric-coated tablets.",
        ],
        "monitor": [
            "Look for signs of bleeding, and check haemoglobin.",
            "Ask about stomach symptoms.",
            "Check kidney function when other nephrotoxic drugs are used.",
        ],
        "refs": ["opd_nice_stroke", "opd_eso_dapt", "opd_chance", "opd_cfr_aspirin", "opd_aspirin_uk"],
        "check": ["Pre-eclampsia dosing (75 to 150 mg) follows obstetric guidance such as NICE NG133, not cited here", "DAPT aspirin dosing follows CHANCE. Confirm with the local stroke protocol"],
    },

    "clopidogrel": {
        "summary": "Clopidogrel is an antiplatelet that blocks P2Y12. It is given with aspirin for 21 days after a minor stroke or high-risk TIA, and alone for secondary stroke prevention. It is also used around carotid or intracranial stenting and flow diversion.",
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
        "paeds_note": "Safety and efficacy in children have not been established. Only specialists should use it.",
        "renal": [
            "No dose change is needed. Experience in severe impairment is limited, so watch for bleeding.",
        ],
        "hepatic": [
            "In moderate impairment use it with caution, because the patient may bleed easily.",
            "The UK and EU labels contraindicate it in severe impairment.",
        ],
        "pregnancy": [
            "Human data are limited, so avoid it unless it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it enters human milk. The UK label advises stopping breastfeeding.",
        ],
        "moa": "It is a prodrug that CYP2C19 in the liver activates. The active metabolite irreversibly blocks the platelet P2Y12 ADP receptor for the life of the platelet, about 7 to 10 days.",
        "adverse": {
            "common": [
                "Bruising, nosebleeds and gastrointestinal bleeding are common.",
                "Diarrhoea, dyspepsia and abdominal pain may occur.",
                "Rash and itching may occur.",
            ],
            "serious": [
                "Major bleeding can occur, including intracranial haemorrhage.",
                "Thrombotic thrombocytopenic purpura can occur and is rarely fatal.",
                "Severe neutropenia or agranulocytosis is rare.",
                "A patient who reacted to another thienopyridine may react to it too.",
            ],
        },
        "interactions": [
            "Omeprazole and esomeprazole inhibit CYP2C19 and weaken its effect, so use pantoprazole.",
            "Opioids such as morphine delay and reduce its absorption.",
            "Repaglinide levels rise several-fold, so avoid it.",
            "Aspirin, NSAIDs, anticoagulants, SSRIs and SNRIs add to bleeding.",
            "Fluconazole, fluvoxamine and moclobemide reduce its activation.",
        ],
        "contra": [
            "Do not give it during active pathological bleeding, such as peptic ulcer or intracranial haemorrhage.",
            "The UK label excludes severe liver impairment.",
            "Do not give it to a patient with hypersensitivity to it.",
        ],
        "cautions": [
            "It is not for routine use when anticoagulation is needed.",
            "Stopping it early after a stent raises the risk of stent thrombosis and stroke, so discuss it with the interventionist.",
            "Stop it 5 days before elective surgery when its antiplatelet effect is not wanted.",
        ],
        "boxed": [
            "It works less well in CYP2C19 poor metabolisers, who carry two loss-of-function alleles. Consider another P2Y12 inhibitor when this is known.",
        ],
        "admin": [
            "Take it with or without food.",
            "Tablets can be crushed for a nasogastric tube.",
            "With Indian tablets that combine aspirin and clopidogrel, confirm both doses and the plan to stop aspirin at 21 days.",
        ],
        "monitor": [
            "Look for signs of bleeding, and check haemoglobin.",
            "Check the platelet count if TTP is suspected.",
            "After stenting, confirm that the patient takes it.",
        ],
        "refs": ["opd_plavix", "opd_eso_dapt", "opd_chance", "opd_point", "pi"],
        "check": ["Severe hepatic impairment contraindication is from the EU and UK SmPC, not the US label cited"],
    },
}
