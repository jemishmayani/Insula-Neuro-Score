# -*- coding: utf-8 -*-
"""Full drug pages, batch d01: osmotic agents, corticosteroids and antiseizure medicines.
Written in our own words from the cited labels and guidelines."""

SOURCES = {
    "d01_mannitol_dm": "Mannitol injection (Osmitrol) prescribing information. DailyMed, US National Library of Medicine; label revised 2023.",
    "d01_dexa_dm": "Dexamethasone sodium phosphate injection prescribing information, Fresenius Kabi USA, revised Oct 2024 (DailyMed setid 4fedef4f-ec96-4f36-b2f0-01e243e3b89e).",
    "d01_solumedrol_pi": "Solu-Medrol (methylprednisolone sodium succinate for injection) prescribing information, Pfizer (pfizermedical.com), accessed Dec 2026.",
    "d01_solucortef_pi": "Solu-Cortef (hydrocortisone sodium succinate for injection) prescribing information, Pfizer (pfizermedical.com), accessed Dec 2026.",
    "d01_ssc2021": "Evans L, Rhodes A, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines for management of sepsis and septic shock 2021. Crit Care Med. 2021;49(11):e1063-e1143.",
    "d01_gan2020": "Gan TJ, Belani KG, Bergese S, et al. Fourth consensus guidelines for the management of postoperative nausea and vomiting. Anesth Analg. 2020;131(2):411-448.",
    "d01_thwaites2004": "Thwaites GE, Nguyen DB, Nguyen HD, et al. Dexamethasone for the treatment of tuberculous meningitis in adolescents and adults. N Engl J Med. 2004;351(17):1741-1751.",
    "d01_ontt": "Beck RW, Cleary PA, Anderson MM Jr, et al. A randomized, controlled trial of corticosteroids in the treatment of acute optic neuritis (Optic Neuritis Treatment Trial). N Engl J Med. 1992;326(9):581-588.",
    "d01_cah2018": "Speiser PW, Arlt W, Auchus RJ, et al. Congenital adrenal hyperplasia due to steroid 21-hydroxylase deficiency: an Endocrine Society clinical practice guideline. J Clin Endocrinol Metab. 2018;103(11):4043-4088.",
    "d01_keppra_pi": "Keppra (levetiracetam) tablets and oral solution prescribing information, UCB, revised Aug 2023 (FDA label, NDA 021035/021505, accessdata.fda.gov).",
    "d01_dilantin_inj": "Dilantin (phenytoin sodium) injection prescribing information, Pfizer, revised Oct 2017 (labeling.pfizer.com).",
    "d01_cerebyx_pi": "Cerebyx (fosphenytoin sodium) injection prescribing information, Pfizer, revised Apr 2022 (FDA label, NDA 020450, accessdata.fda.gov).",
    "d01_depakene_pi": "Depakene (valproic acid) capsules and oral solution prescribing information, AbbVie, revised Nov 2019 (FDA label, NDA 018081/018082, accessdata.fda.gov).",
    "d01_vimpat_pi": "Vimpat (lacosamide) tablets, injection and oral solution prescribing information, UCB, revised Apr 2023 (FDA label, NDA 022253/022254/022255, accessdata.fda.gov).",
    "d01_sezaby_pi": "Sezaby (phenobarbital sodium) powder for injection prescribing information, Sun Pharmaceutical Industries, revised Dec 2022.",
    "d01_phenobarb_uk": "Phenobarbital 15 mg/5 ml Elixir SmPC, Thornton & Ross Ltd, electronic Medicines Compendium, text revised 12 Nov 2021.",
    "d01_who_neonatal": "World Health Organization. Guidelines on neonatal seizures. Geneva: WHO; 2011.",
    "d01_sabril_pi": "Sabril (vigabatrin) tablets and powder for oral solution prescribing information, Lundbeck, revised Jul 2019 (FDA label, NDA 020427/022006, accessdata.fda.gov).",
    "d01_fycompa_pi": "Fycompa (perampanel) tablets and oral suspension prescribing information, revised Jun 2023 (FDA label, NDA 202834, accessdata.fda.gov).",
    "d01_zonegran_epar": "Zonegran (zonisamide) hard capsules, EU summary of product characteristics, Advanz Pharma, European Medicines Agency EPAR product information, accessed Dec 2026.",
    "d01_zarontin_pi": "Zarontin (ethosuximide) capsules prescribing information, Pfizer (pfizermedical.com), accessed Dec 2026.",
    "d01_mhra_asm2021": "Medicines and Healthcare products Regulatory Agency. Antiepileptic drugs in pregnancy: updated advice following comprehensive safety review. Drug Safety Update, January 2021.",
    "d01_lactmed": "Drugs and Lactation Database (LactMed). Bethesda (MD): National Institute of Child Health and Human Development; entries accessed Dec 2026.",
}

DETAIL = {
    # ---------------------------------------------------------------- osmotic agents
    "mannitol": {
        "summary": "Osmotic diuretic given intravenously to lower raised intracranial pressure and to relax the brain during neurosurgery. It is also used for raised intraocular pressure.",
        "adult": [
            {"for": "Raised intracranial pressure or signs of herniation", "routes": [
                {"route": "IV infusion (20%)", "lines": ["0.25 to 1 g/kg over 15 to 30 minutes (20% solution: 1.25 to 5 mL/kg)", "Repeat every 4 to 6 hours only if needed, guided by serum osmolality and the osmolar gap", "Hold further doses if serum osmolality is above 320 mOsm/kg or the osmolar gap is above 20"]},
            ]},
            {"for": "Brain relaxation during craniotomy", "routes": [
                {"route": "IV infusion (20%)", "lines": ["0.5 to 1 g/kg over 15 to 30 minutes, usually at skin incision or before dural opening"]},
            ]},
            {"for": "Raised intraocular pressure", "routes": [
                {"route": "IV infusion (20%)", "lines": ["1 to 2 g/kg over 30 to 60 minutes, before eye surgery or in acute glaucoma"]},
            ]},
        ],
        "paeds": [
            {"for": "Raised intracranial pressure", "routes": [
                {"route": "IV infusion (20%)", "lines": ["0.25 to 1 g/kg over 20 to 30 minutes", "The 2019 paediatric severe TBI guideline found too little evidence to recommend for or against mannitol; hypertonic saline is preferred there"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Contraindicated in anuria", "With poor urine output, give a test dose first; stop if output does not rise", "Accumulates in kidney failure and can itself cause acute kidney injury; check the osmolar gap before each dose"],
        "hepatic": ["No dose change needed"],
        "pregnancy": ["Use only if clearly needed; human data are limited"],
        "lactation": ["Unknown whether it passes into breast milk; short courses are unlikely to harm a breastfed infant"],
        "moa": "Raises plasma osmolality so water moves out of brain tissue where the blood-brain barrier is intact. It also lowers blood viscosity at once, improving flow, which lowers ICP before the diuresis begins.",
        "adverse": {
            "common": ["Fluid and electrolytes: hyponatraemia early, then hypernatraemia and dehydration with diuresis; hypokalaemia", "Cardiovascular: hypotension after brisk diuresis, which lowers cerebral perfusion pressure", "Local: phlebitis"],
            "serious": ["Kidney: acute kidney injury, especially with a high osmolar gap or repeated doses", "Cardiorespiratory: pulmonary oedema or heart failure from the early volume load", "Neurological: rebound rise in ICP when the barrier is disrupted", "Local: tissue injury after extravasation"],
        },
        "interactions": ["Other nephrotoxic drugs (aminoglycosides, contrast, ciclosporin): higher risk of kidney injury", "Lithium: more lithium excreted, so levels fall", "Loop diuretics: additive fluid and electrolyte loss"],
        "contra": ["Anuria", "Severe dehydration or hypovolaemia", "Pulmonary oedema or severe heart failure", "Active intracranial bleeding, except during craniotomy"],
        "cautions": ["Heart failure", "Existing kidney impairment", "Hypotension: replace volume first, because a low CPP harms the injured brain"],
        "boxed": [],
        "admin": ["IV only, through an in-line filter (5 micron or finer)", "Inspect for crystals; warm the bag to dissolve them and cool to body temperature before use", "Do not give with blood in the same line", "Catheterise and replace urine losses to keep the patient euvolaemic"],
        "monitor": ["Serum sodium, osmolality and osmolar gap before each dose", "Urine output and fluid balance", "Creatinine and potassium daily", "ICP and CPP where monitored"],
        "refs": ["d01_mannitol_dm", "btf4", "cook2020", "kochanek"],
        "check": ["The 320 mOsm/kg ceiling and osmolar gap of 20 are traditional thresholds, not trial-derived", "Intraocular pressure dose rests on general teaching"],
    },
    "hypertonic-saline": {
        "summary": "Concentrated sodium chloride (3% to 23.4%) given intravenously to lower raised intracranial pressure, and 3% to treat severe symptomatic hyponatraemia. It is a high-alert medicine because strengths are easily confused.",
        "adult": [
            {"for": "Raised intracranial pressure (practice examples)", "routes": [
                {"route": "3% NaCl bolus", "lines": ["About 3 mL/kg (often 150 to 250 mL) over 10 to 20 minutes"]},
                {"route": "7.5% or 20% to 23.4% NaCl", "lines": ["7.5%: 250 mL over about 10 minutes; 20%: 10 to 20 mL; 23.4%: 30 mL over 10 to 20 minutes", "Strengths above 3% only through a central line"]},
                {"route": "Continuous 3% infusion", "lines": ["Used in some units to hold sodium in a set target band, such as 145 to 155 mmol/L; follow local protocol"]},
            ]},
            {"for": "Severe symptomatic hyponatraemia (seizures, coma, vomiting)", "routes": [
                {"route": "3% NaCl bolus", "lines": ["150 mL over 20 minutes; check sodium, then repeat up to twice until sodium rises by about 5 mmol/L", "Limit the rise to 10 mmol/L in the first 24 hours and 8 mmol/L in each later 24 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "Severe TBI with raised ICP", "routes": [
                {"route": "3% NaCl bolus", "lines": ["2 to 5 mL/kg over 10 to 20 minutes"]},
                {"route": "3% NaCl infusion", "lines": ["0.1 to 1 mL/kg/h, using the lowest dose that holds ICP below 20 mmHg"]},
                {"route": "23.4% NaCl (refractory ICP)", "lines": ["0.5 mL/kg, maximum 30 mL, through a central line"]},
            ]},
            {"for": "Severe symptomatic hyponatraemia", "routes": [
                {"route": "3% NaCl bolus", "lines": ["2 mL/kg (maximum 100 mL) over 10 minutes, repeated up to 3 times until symptoms settle"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; sodium and water accumulate, so give smaller boluses and check sodium more often"],
        "hepatic": ["Cirrhosis with chronic hyponatraemia carries a high risk of osmotic demyelination: correct slowly and aim lower"],
        "pregnancy": ["No specific risk from the salt itself; manage sodium and fluid as for any adult"],
        "lactation": ["Compatible"],
        "moa": "Raises serum sodium and osmolality. Sodium crosses the intact blood-brain barrier poorly, so water leaves the brain. It also expands circulating volume, which helps when blood pressure is low.",
        "adverse": {
            "common": ["Electrolytes: hypernatraemia, hyperchloraemic metabolic acidosis, hypokalaemia", "Local: phlebitis and pain with peripheral 3%", "Fluid: rise in blood volume"],
            "serious": ["Neurological: osmotic demyelination after too rapid correction of chronic hyponatraemia", "Neurological: rebound oedema if sodium falls quickly after prolonged hypernatraemia", "Cardiorespiratory: pulmonary oedema and heart failure", "Kidney: acute kidney injury with sustained sodium above about 160 mmol/L", "Local: tissue necrosis after extravasation of strong solutions"],
        },
        "interactions": ["Desmopressin and diuretics change the sodium course: recalculate the plan", "Other chloride-rich fluids add to hyperchloraemic acidosis", "Mannitol: additive osmotic and fluid shifts"],
        "contra": ["Existing hypernatraemia", "Chronic asymptomatic hyponatraemia (bolus treatment is not indicated)"],
        "cautions": ["Heart failure or fluid overload", "Chronic hyponatraemia with alcoholism, malnutrition, hypokalaemia or liver disease: highest risk of osmotic demyelination", "Avoid sustained sodium above 160 mmol/L in children for more than 72 hours"],
        "boxed": [],
        "admin": ["IV only; label the strength in large letters and double-check before giving", "3% can run through a large peripheral vein in many units; anything stronger needs a central line", "Do not add other drugs to the bag", "Where ready-made 3% is not stocked, prepare it from a written unit recipe and label it clearly"],
        "monitor": ["Serum sodium every 4 to 6 hours, and every 2 to 4 hours during hyponatraemia correction", "Chloride, potassium and acid-base", "Fluid balance and urine output", "ICP and CPP where monitored"],
        "refs": ["cook2020", "kochanek", "hypona", "nsw_tbi", "ismp_high", "arith"],
        "check": ["Adult ICP bolus volumes are practice examples from units and reviews, not a single guideline dose", "Paediatric hyponatraemia bolus (2 mL/kg, maximum 100 mL) rests on paediatric practice, not a primary label", "Availability of ready-made 3% bags varies across Indian hospitals"],
    },
    # ---------------------------------------------------------------- corticosteroids
    "dexamethasone": {
        "summary": "Potent long-acting glucocorticoid with almost no salt-retaining effect. In neuro practice it shrinks vasogenic oedema around tumours, is given with antibiotics in bacterial and tuberculous meningitis, and prevents postoperative nausea.",
        "adult": [
            {"for": "Vasogenic oedema from brain tumours or metastases", "routes": [
                {"route": "Oral or IV", "lines": ["Mild symptoms: 4 to 8 mg/day", "Severe symptoms or raised ICP: 16 mg/day or more, in 2 to 4 divided doses", "Label schedule: 10 mg IV, then 4 mg every 6 hours; reduce after 2 to 4 days", "Taper to the lowest dose that controls symptoms"]},
            ]},
            {"for": "Bacterial meningitis", "routes": [
                {"route": "IV", "lines": ["10 mg every 6 hours for 4 days", "First dose 10 to 20 minutes before, or with, the first antibiotic dose", "Stop if the cause proves not to be pneumococcus or H. influenzae, per local policy"]},
            ]},
            {"for": "Tuberculous meningitis", "routes": [
                {"route": "IV, then oral", "lines": ["Grade 2 or 3: 0.4 mg/kg/day in week 1, then 0.3, 0.2 and 0.1 mg/kg/day in weeks 2 to 4", "Then oral 4 mg/day, reducing by 1 mg each week (about 8 weeks in all)", "Grade 1 uses a shorter course starting at 0.3 mg/kg/day"]},
            ]},
            {"for": "Postoperative nausea and vomiting prophylaxis", "routes": [
                {"route": "IV", "lines": ["4 to 8 mg at induction"]},
            ]},
            {"for": "Acute migraine in the emergency department, to stop it returning", "routes": [
                {"route": "IV", "lines": ["Single dose with the acute treatment (AHS 2016, Level B); trials used 8 to 24 mg"]},
            ]},
        ],
        "paeds": [
            {"for": "Bacterial meningitis", "routes": [
                {"route": "IV", "lines": ["0.15 mg/kg (maximum 10 mg) every 6 hours for 2 to 4 days", "Start with or before the first antibiotic dose"]},
            ]},
            {"for": "Croup", "routes": [
                {"route": "Oral or IM", "lines": ["0.15 to 0.6 mg/kg as a single dose"]},
            ]},
            {"for": "Postoperative nausea and vomiting prophylaxis", "routes": [
                {"route": "IV", "lines": ["0.15 mg/kg at induction (maximum about 5 mg)"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change needed"],
        "hepatic": ["No set dose change; clearance may fall in severe disease, so watch for stronger effects"],
        "pregnancy": ["Crosses the placenta well; this is why it is used for fetal lung maturation", "For maternal disease use the lowest effective dose; watch the newborn for adrenal suppression after high doses"],
        "lactation": ["Passes into breast milk; short courses are unlikely to harm the infant, but the label advises against nursing during high pharmacological doses"],
        "moa": "Binds the glucocorticoid receptor and changes gene transcription, suppressing inflammatory mediators and leucocyte migration. Around tumours it tightens leaky capillaries, which reduces vasogenic oedema; it does not help cytotoxic oedema from stroke or trauma.",
        "adverse": {
            "common": ["Metabolic: hyperglycaemia, fluid retention, weight gain", "Neuropsychiatric: insomnia, agitation, mood change", "Gastrointestinal: dyspepsia", "Perineal burning or itching with rapid IV injection"],
            "serious": ["Infection, including Pneumocystis pneumonia with prolonged courses", "Neuropsychiatric: steroid psychosis", "Musculoskeletal: proximal myopathy, osteoporosis, avascular necrosis", "Gastrointestinal: peptic ulcer and bleeding, especially with NSAIDs", "Endocrine: adrenal suppression after more than about 3 weeks"],
        },
        "interactions": ["Phenytoin, carbamazepine, phenobarbital and rifampicin speed its breakdown: higher doses may be needed", "Dexamethasone can raise or lower phenytoin levels: monitor", "CYP3A4 inhibitors (azoles, clarithromycin, ritonavir) raise levels", "Insulin and oral hypoglycaemics: higher requirements", "NSAIDs and anticoagulants: more GI bleeding", "Live vaccines: avoid during immunosuppressive doses"],
        "contra": ["Systemic fungal infection", "Hypersensitivity to the product, including sulphites in some injections", "Not for traumatic brain injury, chronic subdural haematoma, or cytotoxic oedema from stroke or haemorrhage"],
        "cautions": ["Diabetes", "Active or latent tuberculosis, hepatitis B or strongyloidiasis", "Suspected CNS lymphoma: steroids before biopsy can make the lesion vanish and hide the diagnosis", "Peptic ulcer disease"],
        "boxed": [],
        "admin": ["IV as a slow bolus, or diluted in sodium chloride 0.9% or glucose 5%; also IM or oral at the same dose", "Give the last dose by mid-afternoon to limit insomnia", "Not approved for epidural injection: serious neurological events reported"],
        "monitor": ["Capillary glucose, at least daily on high doses", "Blood pressure and fluid balance", "Mood, sleep and behaviour", "Signs of infection", "Muscle strength and bone health on long courses"],
        "refs": ["mi_orr2016", "d01_dexa_dm", "cns_mets", "degans", "ab_idsa2017", "d01_thwaites2004", "r3n_icmr_tbm", "d01_gan2020", "dexcsdh", "btf4", "liu2013"],
        "check": ["Tuberculous meningitis taper is from the Thwaites trial; confirm the current ICMR workflow regimen", "Paediatric PONV dose and maximum rest on the consensus guideline tables", "Croup dose range rests on paediatric practice"],
    },
    "methylprednisolone": {
        "summary": "Intermediate-acting glucocorticoid used as high-dose IV pulses for relapses of multiple sclerosis, optic neuritis, NMOSD and other autoimmune CNS disease. Its role in acute spinal cord injury is limited and contested.",
        "adult": [
            {"for": "Multiple sclerosis relapse", "routes": [
                {"route": "Oral", "lines": ["500 mg once daily for 5 days"]},
                {"route": "IV", "lines": ["1 g once daily for 3 to 5 days when oral treatment is unsuitable or has failed"]},
            ]},
            {"for": "Acute optic neuritis, NMOSD attack, ADEM or autoimmune encephalitis", "routes": [
                {"route": "IV", "lines": ["1 g once daily for 3 to 5 days", "Optic neuritis trial regimen: 250 mg every 6 hours for 3 days, then oral prednisolone 1 mg/kg/day for 11 days", "Do not use low-dose oral steroids alone for optic neuritis"]},
            ]},
            {"for": "Acute spinal cord injury (selected patients)", "routes": [
                {"route": "IV", "lines": ["Within 8 hours only: 30 mg/kg over 15 minutes, pause 45 minutes, then 5.4 mg/kg/h for 23 hours", "Not recommended after 8 hours or for longer infusions"]},
            ]},
            {"for": "Label high-dose regimen", "routes": [
                {"route": "IV", "lines": ["30 mg/kg over at least 30 minutes, which may be repeated every 4 to 6 hours for up to 48 hours"]},
            ]},
        ],
        "paeds": [
            {"for": "General anti-inflammatory use (label)", "routes": [
                {"route": "IV or IM", "lines": ["0.11 to 1.6 mg/kg/day in 3 or 4 divided doses; not less than 0.5 mg/kg per 24 hours"]},
            ]},
            {"for": "ADEM, MS relapse or other autoimmune CNS disease", "routes": [
                {"route": "IV", "lines": ["20 to 30 mg/kg once daily (maximum 1 g) for 3 to 5 days, often followed by an oral taper"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change needed"],
        "hepatic": ["No set dose change; effects may be stronger in severe liver disease"],
        "pregnancy": ["Largely broken down by the placenta before reaching the fetus; short pulses are acceptable when needed", "Watch for maternal hyperglycaemia and hypertension"],
        "lactation": ["Small amounts in milk; after a pulse of 1 g, some advise waiting a few hours before feeding"],
        "moa": "Glucocorticoid that suppresses inflammatory gene transcription, cytokine release and leucocyte entry into the CNS. High doses also stabilise cell membranes, the basis of the old spinal cord injury regimen.",
        "adverse": {
            "common": ["Metabolic: hyperglycaemia, fluid retention", "Neuropsychiatric: insomnia, euphoria, irritability", "Metallic taste, flushing and dyspepsia during pulses"],
            "serious": ["Cardiac: arrhythmia or cardiac arrest with rapid infusion (more than 500 mg in under 10 minutes)", "Neuropsychiatric: psychosis", "Infection: wound and respiratory infection, seen more often in spinal cord injury trials", "Gastrointestinal bleeding", "Musculoskeletal: avascular necrosis, myopathy and osteoporosis with repeated courses", "Hepatic: liver injury after repeated pulses"],
        },
        "interactions": ["CYP3A4 inhibitors (clarithromycin, azoles, ritonavir) raise levels; inducers (phenytoin, carbamazepine, rifampicin) lower them", "Ciclosporin: each can raise the other's levels; seizures reported", "Insulin and oral hypoglycaemics: higher requirements", "Potassium-wasting diuretics and amphotericin: hypokalaemia", "NSAIDs: more GI bleeding", "Live vaccines: avoid during immunosuppressive doses"],
        "contra": ["Systemic fungal infection", "Known hypersensitivity", "Intrathecal or epidural use"],
        "cautions": ["Diabetes and hypertension", "Latent tuberculosis or hepatitis B: screen before repeated pulses", "Heart disease: infuse slowly with ECG monitoring", "Some vials contain benzyl alcohol: avoid in neonates"],
        "boxed": [],
        "admin": ["Reconstitute and dilute in glucose 5% or sodium chloride 0.9%", "Give 1 g pulses over at least 30 minutes, often over 1 to 2 hours", "Do not mix with other drugs", "Pulses of 3 to 5 days need no taper"],
        "monitor": ["Capillary glucose during and after each pulse", "Blood pressure, pulse and ECG in cardiac disease", "Potassium", "Mood and sleep", "Signs of infection"],
        "refs": ["d01_solumedrol_pi", "nice_ms", "d01_ontt", "aospine", "liu2013"],
        "check": ["Paediatric 20 to 30 mg/kg pulse dose rests on paediatric neurology practice, not the label", "NMOSD, ADEM and autoimmune encephalitis regimens rest on consensus practice"],
    },
    "hydrocortisone": {
        "summary": "Short-acting glucocorticoid with useful mineralocorticoid activity. It is the drug of choice for adrenal crisis and steroid cover around surgery, and is given in septic shock that needs ongoing vasopressors.",
        "adult": [
            {"for": "Adrenal crisis", "routes": [
                {"route": "IV or IM", "lines": ["100 mg at once; do not wait for test results", "Then 200 mg per 24 hours, as a continuous infusion or 50 mg every 6 hours", "Give IV fluid (sodium chloride 0.9%) and treat the cause; taper to oral over 1 to 3 days"]},
            ]},
            {"for": "Septic shock needing ongoing vasopressors", "routes": [
                {"route": "IV", "lines": ["200 mg/day, as 50 mg every 6 hours or a continuous infusion", "Usually started when noradrenaline is 0.25 micrograms/kg/min or more for at least 4 hours"]},
            ]},
            {"for": "Perioperative cover in patients on long-term steroids, including pituitary surgery", "routes": [
                {"route": "IV", "lines": ["Commonly 50 to 100 mg at induction, then 50 to 100 mg every 6 to 8 hours for major surgery, tapering over 1 to 3 days", "Follow the local endocrine protocol"]},
            ]},
            {"for": "Chronic adrenal insufficiency (replacement)", "routes": [
                {"route": "Oral", "lines": ["15 to 25 mg/day in 2 or 3 doses, the largest on waking", "Double or triple the dose during fever or illness (sick-day rules)"]},
            ]},
        ],
        "paeds": [
            {"for": "Adrenal crisis", "routes": [
                {"route": "IV or IM", "lines": ["50 mg/m2 at once (roughly 25 mg in infants, 50 mg in young children, 100 mg in older children)", "Then 50 to 100 mg/m2/day in divided doses or by infusion"]},
            ]},
            {"for": "Chronic adrenal insufficiency (replacement)", "routes": [
                {"route": "Oral", "lines": ["About 8 mg/m2/day in 3 or 4 doses, adjusted to growth and symptoms"]},
            ]},
            {"for": "General anti-inflammatory use (label)", "routes": [
                {"route": "IV or IM", "lines": ["Not less than 0.56 mg/kg/day, in 3 or 4 divided doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change needed"],
        "hepatic": ["No set dose change"],
        "pregnancy": ["Mostly inactivated by the placenta; preferred glucocorticoid for adrenal replacement in pregnancy", "Replacement needs often rise in the third trimester; give stress doses in labour"],
        "lactation": ["Compatible at replacement doses"],
        "moa": "Identical to the body's cortisol. It acts on glucocorticoid receptors and, at doses above about 50 mg/day, on mineralocorticoid receptors, so it restores both glucocorticoid and salt-retaining activity in adrenal failure.",
        "adverse": {
            "common": ["Fluid and electrolytes: sodium and water retention, oedema, hypokalaemia", "Cardiovascular: hypertension", "Metabolic: hyperglycaemia", "Neuropsychiatric: insomnia and mood change"],
            "serious": ["Hypernatraemia if high doses continue beyond 48 to 72 hours", "Infection", "Neuromuscular weakness in septic shock", "Gastrointestinal bleeding", "Long-term: Cushingoid features, osteoporosis, adrenal suppression"],
        },
        "interactions": ["CYP3A4 inducers (rifampicin, phenytoin, carbamazepine) speed its breakdown: replacement doses may need to double", "CYP3A4 inhibitors raise levels", "Diuretics and amphotericin: hypokalaemia", "Insulin and oral hypoglycaemics: higher requirements"],
        "contra": ["Systemic fungal infection, unless the steroid is life-saving", "Known hypersensitivity"],
        "cautions": ["Heart failure and hypertension, because of salt retention", "Diabetes", "Never stop abruptly after long use"],
        "boxed": [],
        "admin": ["IV push over 30 seconds (100 mg) to 10 minutes (500 mg), IV infusion, or IM", "IV is preferred in an emergency; IM if no access", "For infusion, dilute in glucose 5% or sodium chloride 0.9%", "Give every patient on long-term steroids a steroid card and written sick-day rules"],
        "monitor": ["Blood pressure", "Sodium and potassium", "Glucose", "In replacement: wellbeing, weight and blood pressure rather than cortisol levels"],
        "refs": ["d01_solucortef_pi", "bornstein", "d01_ssc2021", "liu2013"],
        "check": ["Perioperative cover doses vary between endocrine guidelines; confirm the local protocol"],
    },
    "prednisolone": {
        "summary": "Oral intermediate-acting glucocorticoid. In neurology it treats Bell's palsy, giant cell arteritis, myasthenia gravis, CIDP and infantile spasms, and follows IV methylprednisolone in optic neuritis.",
        "adult": [
            {"for": "Bell's palsy (16 years and over)", "routes": [
                {"route": "Oral", "lines": ["50 mg once daily for 10 days, started within 72 hours of onset", "Alternative: 60 mg daily for 5 days, then reduce by 10 mg/day (10 days in all)"]},
            ]},
            {"for": "Giant cell arteritis", "routes": [
                {"route": "Oral", "lines": ["40 to 60 mg daily; use 60 mg with jaw claudication or visual symptoms", "With visual loss, many give IV methylprednisolone first", "Taper to zero over 12 to 18 months if the disease stays quiet"]},
            ]},
            {"for": "Myasthenia gravis", "routes": [
                {"route": "Oral", "lines": ["Start low (10 to 20 mg/day) and raise by 5 to 10 mg every few days to about 1 mg/kg/day, or start high in hospital", "Ocular disease often settles on about 15 mg/day", "Taper slowly once goals are met"]},
            ]},
            {"for": "CIDP", "routes": [
                {"route": "Oral", "lines": ["60 mg daily, then taper slowly over 6 to 8 months by response", "Avoid as first line in pure motor CIDP"]},
            ]},
        ],
        "paeds": [
            {"for": "Infantile spasms (specialist)", "routes": [
                {"route": "Oral", "lines": ["High dose: 40 mg/day in divided doses, raised to 60 mg/day if spasms continue after 1 week", "Usually given with vigabatrin, then tapered over about 2 weeks"]},
            ]},
            {"for": "General anti-inflammatory use", "routes": [
                {"route": "Oral", "lines": ["1 to 2 mg/kg/day, usually not above 60 mg/day, then taper to the lowest effective dose"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No dose change needed"],
        "hepatic": ["Active drug, so no conversion is needed; clearance may fall in severe liver disease, so watch for stronger effects"],
        "pregnancy": ["Mostly inactivated by the placenta; acceptable when needed", "High doses carry a small risk of oral clefts in early pregnancy, maternal diabetes and preterm birth"],
        "lactation": ["Compatible; above about 20 mg/day some advise feeding just before the dose or waiting 4 hours"],
        "moa": "Active glucocorticoid that suppresses inflammatory gene transcription, cytokines and autoantibody-driven inflammation. About 4 times as potent as hydrocortisone, with modest salt retention.",
        "adverse": {
            "common": ["Metabolic: hyperglycaemia, weight gain, fluid retention", "Neuropsychiatric: insomnia, mood change", "Gastrointestinal: dyspepsia", "Skin: bruising and acne"],
            "serious": ["Neuromuscular: transient worsening of myasthenic weakness when starting, sometimes to crisis", "Infection", "Neuropsychiatric: psychosis", "Musculoskeletal: osteoporosis, avascular necrosis, proximal myopathy", "Eye: cataract and glaucoma", "Endocrine: adrenal suppression"],
        },
        "interactions": ["Enzyme inducers (rifampicin, phenytoin, carbamazepine, phenobarbital) lower levels", "CYP3A inhibitors (ritonavir, cobicistat, ketoconazole) raise levels", "Oestrogen-containing contraceptives raise levels", "Warfarin: monitor INR", "NSAIDs: more GI bleeding", "Live vaccines: avoid during immunosuppressive doses"],
        "contra": ["Systemic infection without specific treatment", "Ocular herpes simplex", "Known hypersensitivity"],
        "cautions": ["Myasthenia gravis: start low or in hospital", "Diabetes, hypertension, peptic ulcer", "Latent tuberculosis and hepatitis B: screen before long courses", "Do not confuse with prednisone, which is less used in India"],
        "boxed": [],
        "admin": ["Give as a single morning dose with food", "Do not stop abruptly after more than 3 weeks of high doses; taper", "Add calcium, vitamin D and a bisphosphonate when use beyond 3 months is planned", "Give a steroid card and sick-day rules"],
        "monitor": ["Glucose and blood pressure", "Weight and mood", "Bulbar and respiratory function in the first weeks in myasthenia", "Bone health with courses over 3 months", "Eye checks on long-term use"],
        "refs": ["sa_pred_smpc", "sa_davenport_bell", "sa_aaohns_bell", "sa_bsr_gca", "mg_consensus", "sa_sanders2016", "sa_ean_cidp", "r3n_nice_ng217", "liu2013"],
        "check": ["Infantile spasms high-dose regimen follows the UKISS and ICISS trials; confirm the local protocol", "Paediatric general range 1 to 2 mg/kg/day rests on general teaching"],
    },
    "fludrocortisone": {
        "summary": "Oral synthetic mineralocorticoid. It replaces aldosterone in adrenal failure and salt-losing CAH, and is used off-label for cerebral salt wasting and natriuresis after aneurysmal SAH, and for neurogenic orthostatic hypotension.",
        "adult": [
            {"for": "Primary adrenal insufficiency", "routes": [
                {"route": "Oral", "lines": ["50 to 100 micrograms once daily with hydrocortisone, without salt restriction", "Label range 0.1 mg three times a week to 0.2 mg daily; reduce to 0.05 mg daily if hypertension develops"]},
            ]},
            {"for": "Natriuresis, hyponatraemia or cerebral salt wasting after aneurysmal SAH (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["Reasonable to use (AHA/ASA 2023); the guideline gives no dose", "Units commonly use 0.1 to 0.2 mg once or twice daily; follow the unit protocol"]},
            ]},
            {"for": "Neurogenic orthostatic hypotension (off-label)", "routes": [
                {"route": "Oral", "lines": ["0.1 to 0.2 mg once daily; little extra benefit above 0.3 mg/day", "Watch closely for supine hypertension"]},
            ]},
        ],
        "paeds": [
            {"for": "Salt-losing CAH or primary adrenal insufficiency", "routes": [
                {"route": "Oral", "lines": ["0.05 to 0.2 mg once daily, adjusted by blood pressure, electrolytes and renin", "Infants usually also need sodium chloride supplements, 1 to 2 g/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; fluid retention and hypertension are more likely, so monitor closely"],
        "hepatic": ["No set dose change; watch for fluid retention in cirrhosis"],
        "pregnancy": ["Continue replacement in adrenal insufficiency; dose may need adjusting by blood pressure and potassium", "Limited data for off-label uses"],
        "lactation": ["Replacement doses are compatible"],
        "moa": "Strong agonist at renal mineralocorticoid receptors in the distal tubule. It increases sodium reabsorption and potassium excretion, expanding plasma volume. Glucocorticoid activity is trivial at usual doses.",
        "adverse": {
            "common": ["Electrolytes: hypokalaemia", "Cardiovascular: hypertension, including supine hypertension", "Fluid: oedema and weight gain", "Headache"],
            "serious": ["Cardiac: heart failure in susceptible patients", "Arrhythmia from severe hypokalaemia", "Pulmonary oedema with high doses in SAH"],
        },
        "interactions": ["Diuretics, amphotericin and other potassium-wasting drugs: more hypokalaemia", "Digoxin: toxicity if potassium falls", "Enzyme inducers (phenytoin, rifampicin, carbamazepine) raise dose needs", "Antihypertensives: opposing effect"],
        "contra": ["Systemic fungal infection", "Known hypersensitivity"],
        "cautions": ["Heart failure and hypertension", "Hypokalaemia: correct first", "Separate cerebral salt wasting from SIADH by volume status before treating"],
        "boxed": [],
        "admin": ["Oral once daily, in the morning", "Can be crushed and given by nasogastric tube in the ICU", "Supplement potassium as needed"],
        "monitor": ["Blood pressure lying and standing", "Sodium and potassium", "Weight and oedema", "Plasma renin in adrenal insufficiency (aim for the upper normal range)"],
        "refs": ["sa_florinef_pi", "bornstein", "d01_cah2018", "aha_sah", "sa_gibbons_noh"],
        "check": ["SAH dose of 0.1 to 0.2 mg once or twice daily is unit practice; the AHA/ASA guideline gives no dose"],
    },
    # ---------------------------------------------------------------- antiseizure medicines
    "levetiracetam": {
        "summary": "Broad-spectrum antiseizure medicine with very few drug interactions, given orally or IV at the same dose. It is a standard second-line drug for status epilepticus and widely used for seizure prophylaxis in neurosurgery and ICU.",
        "adult": [
            {"for": "Established status epilepticus (after a benzodiazepine)", "routes": [
                {"route": "IV", "lines": ["60 mg/kg (maximum 4500 mg) over about 10 to 15 minutes"]},
            ]},
            {"for": "Focal and generalised epilepsy; neurosurgical seizure prophylaxis", "routes": [
                {"route": "Oral or IV", "lines": ["Start 500 mg twice daily", "Increase by 500 mg twice daily every 2 weeks as needed, to a maximum of 1500 mg twice daily", "Juvenile myoclonic epilepsy and generalised tonic-clonic seizures: target 1500 mg twice daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["60 mg/kg (maximum 4500 mg) over about 10 to 15 minutes"]},
            ]},
            {"for": "Epilepsy, 1 month to under 6 months", "routes": [
                {"route": "Oral", "lines": ["Start 7 mg/kg twice daily; increase by 7 mg/kg twice daily every 2 weeks to 21 mg/kg twice daily"]},
            ]},
            {"for": "Epilepsy, 6 months to under 4 years", "routes": [
                {"route": "Oral", "lines": ["Start 10 mg/kg twice daily; increase every 2 weeks to 25 mg/kg twice daily"]},
            ]},
            {"for": "Epilepsy, 4 to under 16 years", "routes": [
                {"route": "Oral or IV", "lines": ["Start 10 mg/kg twice daily; increase every 2 weeks to 30 mg/kg twice daily, not above adult doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["CrCl above 80 mL/min: 500 to 1500 mg every 12 hours", "CrCl 50 to 80: 500 to 1000 mg every 12 hours", "CrCl 30 to 50: 250 to 750 mg every 12 hours", "CrCl below 30: 250 to 500 mg every 12 hours", "Haemodialysis: 500 to 1000 mg every 24 hours, plus 250 to 500 mg after each session"],
        "hepatic": ["No change in mild to moderate impairment", "Severe impairment: clearance falls through the kidney effect, so dose by creatinine clearance"],
        "pregnancy": ["Among the lower-risk antiseizure medicines for major malformations (UK review 2021)", "Levels fall in pregnancy, most in the third trimester: monitor and adjust, then reduce after delivery"],
        "lactation": ["Passes into milk, but infant levels are low; generally compatible", "Watch the infant for drowsiness and poor feeding"],
        "moa": "Binds synaptic vesicle protein 2A (SV2A), which reduces abnormal neurotransmitter release during high-frequency firing. Mostly excreted unchanged in urine, so it has almost no drug interactions.",
        "adverse": {
            "common": ["Neurological: somnolence, dizziness, fatigue, asthenia", "Psychiatric: irritability, aggression, low mood", "Headache", "Infection-like symptoms such as nasopharyngitis"],
            "serious": ["Psychiatric: psychosis, suicidal thoughts and behaviour", "Skin: SJS, TEN and DRESS (rare)", "Allergy: anaphylaxis and angioedema", "Blood: pancytopenia, neutropenia or thrombocytopenia (rare)", "Raised diastolic blood pressure in children under 4 years"],
        },
        "interactions": ["No enzyme induction or inhibition, so interactions are few", "Other CNS depressants and alcohol: additive drowsiness", "Methotrexate: reduced clearance reported; monitor levels"],
        "contra": ["Known hypersensitivity to levetiracetam"],
        "cautions": ["History of depression, psychosis or aggression", "Kidney impairment, especially in the elderly", "Stop gradually to avoid withdrawal seizures"],
        "boxed": [],
        "admin": ["Oral and IV doses are the same; switch directly", "For IV use dilute in about 100 mL sodium chloride 0.9%, Ringer's lactate or glucose 5%", "Routine infusion over 15 minutes; loading dose over 10 to 15 minutes", "Routine level checks are not needed"],
        "monitor": ["Mood and behaviour, asking family too", "Kidney function for dosing", "Seizure control, with EEG where needed"],
        "refs": ["d01_keppra_pi", "esett", "aes2016", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Neurosurgical prophylaxis use is widespread practice but off-label; duration (often 7 days) follows unit policy"],
    },
    "phenytoin": {
        "summary": "Older sodium-channel blocking antiseizure medicine, still widely used in India for status epilepticus and early post-traumatic seizure prophylaxis. Non-linear kinetics, many interactions and IV toxicity need careful dosing and level checks.",
        "adult": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["20 mg/kg (guideline dose; label 10 to 15 mg/kg), maximum 1800 mg (the cap an NHS Scotland status epilepticus guideline uses)", "No faster than 50 mg/min; 25 mg/min in the elderly or with heart disease", "Extra 5 to 10 mg/kg may be given if seizures continue, guided by a level"]},
            ]},
            {"for": "Early post-traumatic seizure prophylaxis (severe TBI)", "routes": [
                {"route": "IV, then oral", "lines": ["Load as above, then maintenance for 7 days; does not prevent late seizures"]},
            ]},
            {"for": "Maintenance", "routes": [
                {"route": "IV or oral", "lines": ["About 300 mg/day (4 to 7 mg/kg/day) in 1 to 3 doses, starting 12 to 24 hours after loading", "Change by 25 to 50 mg steps, because levels rise steeply"]},
                {"route": "Oral loading (non-urgent)", "lines": ["1 g in three doses (400, 300 and 300 mg) 2 hours apart, then maintenance from the next day"]},
            ]},
        ],
        "paeds": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["15 to 20 mg/kg at 1 to 3 mg/kg/min, not faster than 50 mg/min"]},
            ]},
            {"for": "Maintenance", "routes": [
                {"route": "Oral", "lines": ["Start 5 mg/kg/day in 2 or 3 doses; usual 4 to 8 mg/kg/day; maximum 300 mg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No routine dose change", "Uraemia and low albumin raise the free fraction, so a normal total level may hide toxicity: use free levels"],
        "hepatic": ["Use lower doses and follow free levels", "Contraindicated after previous phenytoin liver injury"],
        "pregnancy": ["Higher risk of malformations (fetal hydantoin syndrome, clefts, heart defects) and possible neurodevelopmental effects", "Levels fall: monitor; give vitamin K to the newborn"],
        "lactation": ["Low amounts in milk; generally compatible", "Watch the infant for drowsiness and poor feeding"],
        "moa": "Blocks voltage-gated sodium channels in a use-dependent way, stopping rapid repetitive firing. Metabolism saturates in the usual range, so small dose changes can cause large level changes.",
        "adverse": {
            "common": ["Neurological (dose-related): nystagmus, ataxia, dysarthria, sedation", "Gums and skin: gingival overgrowth, hirsutism, coarse facies", "Gastrointestinal: nausea", "Local: pain and phlebitis at the IV site"],
            "serious": ["Cardiovascular: hypotension, bradycardia and arrhythmia with fast IV infusion", "Local: purple glove syndrome and tissue necrosis after extravasation", "Skin: SJS and TEN (higher risk with HLA-B*1502 and CYP2C9*3), DRESS", "Liver injury and blood dyscrasias", "Bone: osteomalacia; folate deficiency with megaloblastic anaemia", "Toxicity: encephalopathy and paradoxical seizures"],
        },
        "interactions": ["Strong enzyme inducer: lowers dexamethasone, nimodipine, DOACs, hormonal contraceptives, many chemotherapy and HIV drugs", "Levels raised by amiodarone, fluconazole, isoniazid, omeprazole, cimetidine", "Levels lowered by carbamazepine, rifampicin and chronic alcohol", "Valproate displaces it from albumin: free level rises", "Warfarin: unpredictable INR changes", "Continuous tube feeds reduce absorption of oral suspension: hold feeds around doses"],
        "contra": ["IV use: sinus bradycardia, SA block, second- or third-degree AV block, Adams-Stokes syndrome", "Hypersensitivity to hydantoins", "Previous phenytoin liver injury", "Use with delavirdine"],
        "cautions": ["Heart disease, hypotension and the elderly: infuse slowly", "Asian ancestry, including Indian: consider HLA-B*1502 testing where available", "Porphyria", "Absence seizures: not effective"],
        "boxed": ["Hypotension and arrhythmia with fast IV infusion: adults no faster than 50 mg/min", "Children no faster than 1 to 3 mg/kg/min or 50 mg/min, whichever is slower; monitor the ECG"],
        "admin": ["Give into a large vein through a large cannula; flush with sodium chloride 0.9% before and after", "Dilute only in sodium chloride 0.9% (precipitates in glucose), at least 5 mg/mL; use an in-line 0.22 to 0.55 micron filter; finish within 1 to 4 hours", "Do not give IM: absorption is erratic and causes necrosis", "Draw a level 1 to 2 hours after a loading dose, and troughs once steady (5 to 7 days)"],
        "monitor": ["ECG and blood pressure during IV loading", "Total level 10 to 20 mg/L; free level 1 to 2 mg/L when albumin is low, in kidney failure or critical illness", "Infusion site", "Liver function, blood count and rash in the first weeks"],
        "refs": ["d01_dilantin_inj", "aes2016", "esett", "btf4", "anderson1997", "phenytoin_tdm", "d01_mhra_asm2021", "d01_lactmed", "pi"],
        "check": ["Oral loading schedule and paediatric oral maintenance are from the Dilantin oral label (not fetched for this page)", "The extra 5 to 10 mg/kg top-up rests on status guideline practice"],
    },
    "fosphenytoin": {
        "summary": "Water-soluble prodrug of phenytoin, converted within about 15 minutes. It can be given faster and causes less vein injury than phenytoin. Doses are always written in phenytoin sodium equivalents (mg PE).",
        "adult": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["20 mg PE/kg (label 15 to 20 mg PE/kg; maximum 1500 mg PE in ESETT)", "Infuse at 100 to 150 mg PE/min, never faster than 150 mg PE/min"]},
            ]},
            {"for": "Non-urgent loading and maintenance", "routes": [
                {"route": "IV or IM", "lines": ["Load 10 to 20 mg PE/kg", "Maintenance 4 to 6 mg PE/kg/day in divided doses, guided by phenytoin levels"]},
            ]},
        ],
        "paeds": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["15 to 20 mg PE/kg at 2 mg PE/kg/min or 150 mg PE/min, whichever is slower"]},
            ]},
            {"for": "Non-urgent loading and maintenance", "routes": [
                {"route": "IV", "lines": ["Load 10 to 15 mg PE/kg at 1 to 2 mg PE/kg/min (maximum 150 mg PE/min)", "First maintenance 2 to 4 mg PE/kg 12 hours later, then 4 to 8 mg PE/kg/day in 2 doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change, but conversion is faster and the free phenytoin fraction rises: follow free levels", "Each mg PE carries phosphate (about 0.0037 mmol): consider the load in kidney failure"],
        "hepatic": ["No set dose change; free fraction rises, so follow free phenytoin levels"],
        "pregnancy": ["As phenytoin: higher risk of malformations; levels fall in pregnancy", "Give vitamin K to the mother before delivery and to the newborn"],
        "lactation": ["Phenytoin passes into milk in low amounts; generally compatible"],
        "moa": "Phosphatases split it to phenytoin (conversion half-life about 15 minutes), which blocks voltage-gated sodium channels. Its neutral pH and water solubility explain the faster safe rate and fewer local injuries.",
        "adverse": {
            "common": ["Sensory: burning, itching or tingling, often in the groin, during infusion (slow the rate)", "Neurological: nystagmus, dizziness, ataxia, drowsiness", "Nausea"],
            "serious": ["Cardiovascular: hypotension and arrhythmia with fast infusion, sometimes even at the right rate", "Skin: SJS, TEN and DRESS", "Liver injury and blood dyscrasias", "Purple glove syndrome (less often than with phenytoin)"],
        },
        "interactions": ["As phenytoin: strong enzyme inducer lowering many drugs (dexamethasone, nimodipine, DOACs, contraceptives)", "Valproate displaces phenytoin from albumin", "Amiodarone, fluconazole and isoniazid raise phenytoin levels", "Delavirdine: contraindicated"],
        "contra": ["Sinus bradycardia, SA block, second- or third-degree AV block, Adams-Stokes syndrome", "Hypersensitivity to hydantoins", "Previous phenytoin or fosphenytoin liver injury", "Use with delavirdine"],
        "cautions": ["Heart disease and the elderly: slower rate with ECG monitoring", "HLA-B*1502 or CYP2C9*3 carriers: consider avoiding", "Phosphate restriction"],
        "boxed": ["Hypotension and arrhythmia with fast infusion: adults no faster than 150 mg PE/min", "Children no faster than 2 mg PE/kg/min or 150 mg PE/min, whichever is slower; monitor the heart"],
        "admin": ["Prescribe and give only in mg PE; 50 mg PE/mL is the strength, not the vial content, and mix-ups have caused fatal overdoses", "Dilute in glucose 5% or sodium chloride 0.9% to 1.5 to 25 mg PE/mL", "IM is possible for non-urgent use, but not for status epilepticus", "Check phenytoin levels no sooner than 2 hours after IV, or 4 hours after IM, dosing"],
        "monitor": ["ECG, blood pressure and breathing during and after infusion", "Total and free phenytoin levels", "Rash, liver tests and blood count"],
        "refs": ["d01_cerebyx_pi", "esett", "aes2016", "ismp_lasa", "d01_lactmed"],
        "check": ["Availability and brands of fosphenytoin in Indian hospitals vary; confirm local supply"],
    },
    "valproate": {
        "summary": "Broad-spectrum antiseizure medicine, also used for migraine prevention and bipolar disorder. It is an effective second-line drug in status epilepticus, but a major teratogen and a cause of liver failure, pancreatitis and hyperammonaemia.",
        "adult": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["40 mg/kg (maximum 3000 mg) over about 10 minutes", "Avoid in women who could become pregnant if an alternative exists"]},
            ]},
            {"for": "Epilepsy (focal, generalised, absence, myoclonic)", "routes": [
                {"route": "Oral", "lines": ["Start 10 to 15 mg/kg/day (often 500 mg/day in 2 doses)", "Increase by 5 to 10 mg/kg/day each week; usual 1000 to 2000 mg/day; maximum 60 mg/kg/day"]},
                {"route": "IV (when oral not possible)", "lines": ["Same total daily dose as oral, in divided doses, each over 60 minutes and not faster than 20 mg/min"]},
            ]},
            {"for": "Migraine prevention (not in women who could become pregnant)", "routes": [
                {"route": "Oral (divalproex extended release)", "lines": ["500 mg once daily for 1 week, then up to 1000 mg once daily"]},
            ]},
        ],
        "paeds": [
            {"for": "Established status epilepticus", "routes": [
                {"route": "IV", "lines": ["40 mg/kg (maximum 3000 mg) over about 10 minutes", "Avoid under 2 years and with suspected mitochondrial or metabolic disease"]},
            ]},
            {"for": "Epilepsy", "routes": [
                {"route": "Oral", "lines": ["Start 10 to 15 mg/kg/day in 2 doses", "Increase weekly by 5 to 10 mg/kg/day; usual 20 to 30 mg/kg/day; maximum 60 mg/kg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No routine dose change", "Free fraction rises, so total levels underestimate exposure; judge by clinical effect"],
        "hepatic": ["Contraindicated in liver disease or significant liver dysfunction"],
        "pregnancy": ["Avoid: about 10% risk of major malformations (neural tube defects and others) and 30 to 40% risk of neurodevelopmental disorders", "UK and EU: not for girls or women who could become pregnant outside a pregnancy prevention programme", "UK 2024: two specialists must agree before starting it in anyone under 55 years", "Indian prescribers should counsel the same way, as no national programme exists"],
        "lactation": ["Low levels in milk (1 to 10% of maternal); generally compatible", "Watch the infant for jaundice, bruising or bleeding"],
        "moa": "Several actions: blocks sodium and T-type calcium channels and raises brain GABA. This explains its broad spectrum across focal, generalised, absence and myoclonic seizures.",
        "adverse": {
            "common": ["Neurological: tremor, drowsiness", "Gastrointestinal: nausea, dyspepsia", "Metabolic: weight gain, polycystic ovaries and menstrual change", "Skin and hair: hair thinning"],
            "serious": ["Liver: fatal hepatotoxicity, mostly in the first 6 months, highest under 2 years and with POLG disease", "Pancreas: haemorrhagic pancreatitis", "Brain: hyperammonaemic encephalopathy, even with normal liver tests", "Blood: dose-related thrombocytopenia and platelet dysfunction", "Hypothermia; DRESS", "Fetal harm: malformations and neurodevelopmental disorders"],
        },
        "interactions": ["Carbapenems (meropenem, imipenem) drop valproate levels sharply within a day: avoid the combination", "Raises lamotrigine levels about 2-fold: use the valproate lamotrigine schedule", "Raises phenobarbital levels; displaces phenytoin and raises its free fraction", "Topiramate: hyperammonaemia and hypothermia", "Aspirin raises free valproate", "Enzyme inducers lower valproate levels"],
        "contra": ["Liver disease or significant liver dysfunction", "POLG-related mitochondrial disease, and children under 2 suspected of it", "Urea cycle disorders", "Pregnancy, and women who could become pregnant outside a pregnancy prevention programme (UK, EU)", "Known hypersensitivity"],
        "cautions": ["Before neurosurgery: check platelets and consider platelet function", "Metabolic disorders and unexplained encephalopathy: check ammonia", "Elderly: start low and titrate slowly"],
        "boxed": ["Hepatotoxicity, sometimes fatal, highest in children under 2 and with mitochondrial disease", "Fetal risk: neural tube defects, other malformations and lower IQ", "Pancreatitis, sometimes haemorrhagic and fatal"],
        "admin": ["IV: dilute in at least 50 mL sodium chloride 0.9%, glucose 5% or Ringer's lactate", "Routine IV doses over 60 minutes; status loading over about 10 minutes", "Do not crush enteric-coated or extended-release tablets", "Start folic acid in women who may become pregnant"],
        "monitor": ["Liver function before starting and often in the first 6 months", "Platelets", "Ammonia if drowsy, confused or vomiting", "Total level about 50 to 100 mg/L when toxicity or poor control is suspected", "Pregnancy status and contraception"],
        "refs": ["d01_depakene_pi", "esett", "aes2016", "valproate_reg", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Rapid IV loading over 10 minutes follows ESETT and status guidelines, not the IV label", "Migraine dose is from the divalproex extended-release label, not fetched for this page"],
    },
    "lacosamide": {
        "summary": "Newer sodium-channel antiseizure medicine with few interactions, given orally or IV at the same dose. Used for focal epilepsy and off-label in status epilepticus; it lengthens the PR interval.",
        "adult": [
            {"for": "Status epilepticus (off-label)", "routes": [
                {"route": "IV", "lines": ["200 to 400 mg over 15 minutes or more; reported doses up to about 10 mg/kg"]},
            ]},
            {"for": "Focal epilepsy, add-on (also generalised tonic-clonic seizures)", "routes": [
                {"route": "Oral or IV", "lines": ["Start 50 mg twice daily; increase by 50 mg twice daily each week", "Maintenance 100 to 200 mg twice daily"]},
            ]},
            {"for": "Focal epilepsy, monotherapy", "routes": [
                {"route": "Oral or IV", "lines": ["Start 100 mg twice daily; increase by 50 mg twice daily each week to 150 to 200 mg twice daily"]},
            ]},
            {"for": "Optional loading", "routes": [
                {"route": "Oral or IV", "lines": ["Single 200 mg dose, then maintenance 12 hours later, under supervision"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal epilepsy, 1 month and older (label)", "routes": [
                {"route": "Oral or IV", "lines": ["Under 6 kg: start 1 mg/kg twice daily; maintenance 3.75 to 7.5 mg/kg twice daily", "6 to under 30 kg: start 1 mg/kg twice daily; maintenance 3 to 6 mg/kg twice daily", "30 to under 50 kg: start 1 mg/kg twice daily; maintenance 2 to 4 mg/kg twice daily", "Increase by 1 mg/kg twice daily each week; 50 kg and over use adult doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Mild to moderate impairment: no change", "CrCl below 30 mL/min or end-stage disease: reduce the maximum dose by 25% (about 300 mg/day)", "Haemodialysis removes it: consider a supplement of up to 50% after a 4-hour session"],
        "hepatic": ["Mild to moderate: reduce the maximum dose by 25% and monitor", "Severe: not recommended"],
        "pregnancy": ["Human data are too limited to judge risk; use the lowest effective dose", "Prefer an antiseizure medicine with more pregnancy data where possible"],
        "lactation": ["Passes into milk; watch the infant for drowsiness"],
        "moa": "Enhances slow inactivation of voltage-gated sodium channels, stabilising hyperexcitable membranes without blocking normal firing. Little protein binding and few interactions.",
        "adverse": {
            "common": ["Neurological: dizziness, diplopia, ataxia, headache, somnolence", "Gastrointestinal: nausea, vomiting", "Tremor and blurred vision"],
            "serious": ["Cardiac: PR prolongation, AV block, bradycardia, rare ventricular arrhythmia", "Cardiac: atrial fibrillation or flutter in susceptible patients", "Falls from dizziness, especially in the elderly", "DRESS", "Suicidal thoughts (class warning)"],
        },
        "interactions": ["Other PR-prolonging drugs (beta blockers, calcium-channel blockers, carbamazepine, lamotrigine, pregabalin): more AV block", "Strong CYP3A4 or CYP2C9 inhibitors raise levels in kidney or liver impairment", "Enzyme inducers lower levels by about 15 to 30%"],
        "contra": ["Known hypersensitivity", "Second- or third-degree AV block without a pacemaker (avoid)"],
        "cautions": ["Conduction disease, severe heart disease or sodium channelopathy (such as Brugada)", "Elderly: falls", "Dose caps in kidney and liver impairment"],
        "boxed": [],
        "admin": ["IV and oral doses are the same", "Infuse IV over 30 to 60 minutes (adults over 15 minutes if needed)", "Can be given undiluted or in sodium chloride 0.9%, glucose 5% or Ringer's lactate", "ECG before and after loading in cardiac disease or with other PR-prolonging drugs"],
        "monitor": ["ECG (PR interval) when at cardiac risk", "Dizziness and falls", "Mood"],
        "refs": ["d01_vimpat_pi", "ncs_se", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Status epilepticus doses are off-label, from observational data and guideline reviews"],
    },
    "phenobarbital": {
        "summary": "Barbiturate antiseizure medicine. It is the WHO first-line drug for neonatal seizures, a second- or third-line drug in status epilepticus, and a cheap long-term option widely used in India.",
        "adult": [
            {"for": "Established or refractory status epilepticus", "routes": [
                {"route": "IV", "lines": ["15 to 20 mg/kg at 50 to 100 mg/min", "A further 5 to 10 mg/kg may follow if seizures continue", "Be ready to ventilate, especially after benzodiazepines"]},
            ]},
            {"for": "Epilepsy (maintenance)", "routes": [
                {"route": "Oral", "lines": ["60 to 180 mg/day, often as one bedtime dose; label range up to 200 mg/day in 2 or 3 doses"]},
            ]},
        ],
        "paeds": [
            {"for": "Neonatal seizures", "routes": [
                {"route": "IV", "lines": ["20 mg/kg over 15 minutes into a large vein", "If seizures continue or recur after 15 minutes, a second 10 to 20 mg/kg (maximum total load 40 mg/kg)", "Maintenance 4.5 mg/kg/day in 2 or 3 doses, starting 8 to 12 hours after the load, for up to 5 days (US label)"]},
            ]},
            {"for": "Status epilepticus in children", "routes": [
                {"route": "IV", "lines": ["15 to 20 mg/kg (maximum 1000 mg) over at least 10 to 20 minutes"]},
            ]},
            {"for": "Epilepsy (maintenance)", "routes": [
                {"route": "Oral", "lines": ["Start 3 to 6 mg/kg/day in 2 or 3 doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["About a quarter is excreted unchanged: reduce dose and lengthen interval in severe impairment", "UK label contraindicates severe kidney impairment", "Removed by haemodialysis"],
        "hepatic": ["Reduce dose in liver impairment; avoid in severe disease or hepatic encephalopathy"],
        "pregnancy": ["Higher risk of malformations (about 6 to 7%, dose-related) and possible neurodevelopmental effects", "Neonatal withdrawal and bleeding: give vitamin K to mother and newborn", "Women who could become pregnant need effective contraception, continued for 2 months after stopping (UK label)"],
        "lactation": ["Passes into milk and can sedate the infant; UK label advises against breastfeeding", "If used, watch for drowsiness and poor feeding"],
        "moa": "Barbiturate that prolongs GABA-A chloride channel opening and, at high doses, opens it directly; it also reduces glutamate excitation. Very long half-life (about 80 to 120 hours in adults).",
        "adverse": {
            "common": ["Neurological: sedation, ataxia, cognitive slowing", "Behaviour: hyperactivity and irritability in children", "Mood: depression in adults"],
            "serious": ["Respiratory depression and apnoea, especially after benzodiazepines", "Hypotension with IV loading", "Skin: SJS, TEN and DRESS", "Dependence and withdrawal seizures if stopped abruptly", "Bone: osteomalacia with long use", "Fetal harm"],
        },
        "interactions": ["Strong enzyme inducer: lowers warfarin, DOACs, steroids, hormonal contraceptives, many antiseizure and HIV drugs", "Valproate raises phenobarbital levels; watch for ammonia rise too", "Benzodiazepines, opioids and alcohol: additive respiratory depression", "Paracetamol: liver toxicity reported", "Primidone is converted to phenobarbital"],
        "contra": ["Acute intermittent porphyria", "Severe respiratory depression without ventilatory support", "Hypersensitivity to barbiturates", "UK label: severe liver or kidney impairment"],
        "cautions": ["Elderly: confusion and falls", "Depression and substance misuse", "Opioid co-prescription"],
        "boxed": ["US neonatal product: with opioids, profound sedation and respiratory depression; withdrawal reactions after long use; abuse and dependence"],
        "admin": ["IV slowly into a large vein; the solution is strongly alkaline and injures tissue on extravasation", "Dilute concentrated (200 mg/mL) ampoules before IV use, per product", "Do not give intra-arterially", "Taper slowly when stopping"],
        "monitor": ["Airway, breathing, oxygen saturation and blood pressure during loading", "Sedation level", "Level about 15 to 40 mg/L when needed", "Liver tests and blood count on long use"],
        "refs": ["d01_sezaby_pi", "d01_phenobarb_uk", "d01_who_neonatal", "aes2016", "ncs_se", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Adult oral maintenance of 60 to 180 mg/day rests on general teaching; the UK elixir label gives 60 to 200 mg/day", "Paediatric status maximum of 1000 mg and dilution of Indian 200 mg/mL ampoules: confirm with the local product", "Neonatal maintenance practice in India often uses 3 to 5 mg/kg/day, per WHO 2011"],
    },
    "carbamazepine": {
        "summary": "Sodium-channel antiseizure medicine and first-line drug for trigeminal neuralgia. HLA-B*1502, common in parts of India, raises the risk of SJS and TEN; it also induces liver enzymes and can lower sodium.",
        "adult": [
            {"for": "Focal epilepsy and generalised tonic-clonic seizures", "routes": [
                {"route": "Oral (tablets or extended release)", "lines": ["Start 200 mg twice daily (or 100 mg twice daily in the elderly)", "Increase by up to 200 mg/day each week; usual 800 to 1200 mg/day in 2 or 3 doses", "Maximum usually 1200 mg/day, occasionally 1600 mg/day"]},
            ]},
            {"for": "Trigeminal neuralgia", "routes": [
                {"route": "Oral", "lines": ["Start 100 mg twice daily; increase by 100 to 200 mg/day only as needed for pain", "Usual 400 to 800 mg/day; maximum 1200 mg/day", "Try lowering the dose every 3 months once pain-free"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy, under 6 years", "routes": [
                {"route": "Oral (suspension or tablets)", "lines": ["10 to 20 mg/kg/day in 2 or 3 doses (4 doses with suspension)", "Increase weekly; maximum 35 mg/kg/day"]},
            ]},
            {"for": "Epilepsy, 6 to 12 years", "routes": [
                {"route": "Oral", "lines": ["100 mg twice daily; increase by up to 100 mg/day each week", "Usual 400 to 800 mg/day; maximum 1000 mg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; use with care in severe impairment"],
        "hepatic": ["Use with caution and lower doses; avoid in active or severe liver disease", "Stop if liver injury develops"],
        "pregnancy": ["Increased risk of malformations, especially neural tube defects (about 1%), dose-related", "Give folic acid before conception; consider levels in pregnancy"],
        "lactation": ["Passes into milk; generally compatible", "Watch the infant for drowsiness, poor feeding, jaundice or rash"],
        "moa": "Blocks voltage-gated sodium channels in a use-dependent way, limiting repetitive firing. Induces its own metabolism over 3 to 5 weeks (autoinduction) and that of many other drugs.",
        "adverse": {
            "common": ["Neurological: dizziness, diplopia, ataxia, drowsiness", "Gastrointestinal: nausea, vomiting", "Blood: mild leucopenia", "Electrolytes: mild hyponatraemia"],
            "serious": ["Skin: SJS and TEN (HLA-B*1502), DRESS (HLA-A*3101)", "Blood: aplastic anaemia and agranulocytosis", "Electrolytes: severe hyponatraemia and SIADH", "Liver: hepatitis", "Cardiac: AV block and bradycardia", "Seizures: can worsen absence and myoclonic seizures"],
        },
        "interactions": ["Lowers levels of many drugs: warfarin, DOACs, dexamethasone, hormonal contraceptives, nimodipine, lamotrigine, valproate, many chemotherapy drugs", "CYP3A4 inhibitors (clarithromycin, erythromycin, fluconazole, diltiazem, verapamil, isoniazid) cause toxicity", "Phenytoin, phenobarbital and rifampicin lower carbamazepine levels", "Valproate and brivaracetam raise the epoxide metabolite", "Diuretics and SSRIs: more hyponatraemia", "MAO inhibitors and nefazodone: contraindicated"],
        "contra": ["History of bone marrow depression", "Hypersensitivity to carbamazepine or tricyclic compounds", "Within 14 days of an MAO inhibitor; use with nefazodone", "HLA-B*1502 carriers, unless the benefit clearly outweighs the risk", "Atrioventricular block"],
        "cautions": ["Asian ancestry, including Indian: test HLA-B*1502 before starting where possible", "Elderly, diuretics: hyponatraemia", "Mixed seizure types with absences: may worsen them", "Porphyria"],
        "boxed": ["Serious skin reactions (SJS, TEN) strongly linked to HLA-B*1502; screen at-risk ancestry before starting", "Aplastic anaemia and agranulocytosis: check blood counts before and during treatment"],
        "admin": ["Give with food; swallow extended-release tablets whole", "Suspension gives higher peaks: start lower and give more often", "Do not give suspension with other liquid medicines in the same tube; flush well", "Stop at the first rash unless clearly unrelated"],
        "monitor": ["HLA-B*1502 before starting in patients of Asian ancestry", "Full blood count and liver tests at baseline and periodically", "Sodium, especially in the elderly", "Level 4 to 12 mg/L when toxicity, poor control or interactions are suspected"],
        "refs": ["sa_tegretol_pi", "sa_ean_tn", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Tegretol label as previously summarised in this app; label not re-fetched for this page"],
    },
    "oxcarbazepine": {
        "summary": "Keto analogue of carbamazepine used for focal epilepsy and off-label for trigeminal neuralgia. Fewer interactions and less marrow toxicity than carbamazepine, but more hyponatraemia.",
        "adult": [
            {"for": "Focal epilepsy, add-on", "routes": [
                {"route": "Oral", "lines": ["Start 300 mg twice daily; increase by up to 600 mg/day each week", "Recommended 1200 mg/day; 2400 mg/day is effective but poorly tolerated"]},
            ]},
            {"for": "Focal epilepsy, monotherapy", "routes": [
                {"route": "Oral", "lines": ["Start 300 mg twice daily; increase by 300 mg/day every third day to 1200 mg/day", "When converting from another drug, up to 2400 mg/day while withdrawing it over 3 to 6 weeks"]},
            ]},
            {"for": "Trigeminal neuralgia (off-label)", "routes": [
                {"route": "Oral", "lines": ["300 to 1800 mg/day in 2 or 3 doses, increased gradually by response"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal epilepsy, 4 to 16 years", "routes": [
                {"route": "Oral", "lines": ["Start 8 to 10 mg/kg/day in 2 doses (not above 600 mg/day)", "Add-on target over 2 weeks: 900 mg/day at 20 to 29 kg, 1200 mg/day at 29 to 39 kg, 1800 mg/day above 39 kg", "Monotherapy: increase by 5 mg/kg/day every third day"]},
            ]},
            {"for": "Focal epilepsy, 2 to under 4 years (add-on)", "routes": [
                {"route": "Oral", "lines": ["Start 8 to 10 mg/kg/day (16 to 20 mg/kg/day if under 20 kg) in 2 doses; maximum 60 mg/kg/day"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["CrCl below 30 mL/min: start at half the usual dose (300 mg/day) and increase slowly"],
        "hepatic": ["Mild to moderate: no change", "Severe: not studied; use with caution"],
        "pregnancy": ["Data suggest a lower malformation risk than carbamazepine, but fewer exposures are recorded", "Levels of the active metabolite fall in pregnancy: monitor"],
        "lactation": ["Passes into milk; watch the infant for drowsiness and poor feeding"],
        "moa": "Prodrug rapidly reduced to its active metabolite (MHD), which blocks voltage-gated sodium channels. It avoids the epoxide pathway and is a weaker enzyme inducer than carbamazepine.",
        "adverse": {
            "common": ["Neurological: dizziness, somnolence, diplopia, ataxia, headache", "Gastrointestinal: nausea and vomiting", "Fatigue"],
            "serious": ["Electrolytes: hyponatraemia (below 125 mmol/L in about 2.5%), more than with carbamazepine", "Skin: SJS and TEN, higher with HLA-B*1502", "DRESS and multi-organ hypersensitivity", "Blood: rare agranulocytosis or pancytopenia", "Anaphylaxis and angioedema"],
        },
        "interactions": ["Hormonal contraceptives become less effective: add or switch to a non-hormonal method", "Carbamazepine, phenytoin and phenobarbital lower MHD levels", "Above 1200 mg/day can raise phenytoin levels by up to about 40%", "Diuretics, desmopressin and SSRIs: more hyponatraemia"],
        "contra": ["Hypersensitivity to oxcarbazepine or eslicarbazepine"],
        "cautions": ["Previous carbamazepine hypersensitivity: about a quarter to a third cross-react", "Asian ancestry, including Indian: consider HLA-B*1502 testing", "Elderly and patients on sodium-lowering drugs"],
        "boxed": [],
        "admin": ["Oral twice daily, with or without food", "Tablets and suspension are interchangeable at the same dose", "Withdraw gradually"],
        "monitor": ["Sodium during maintenance, closely in the elderly and with other sodium-lowering drugs", "Rash in the first months", "Kidney function for dosing"],
        "refs": ["sa_trileptal_pi", "sa_ean_tn", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Trileptal label as previously summarised; label not re-fetched for this page"],
    },
    "lamotrigine": {
        "summary": "Broad-spectrum antiseizure medicine and mood stabiliser, among the preferred options in pregnancy. It must be started slowly because fast titration, and valproate, raise the risk of serious rash.",
        "adult": [
            {"for": "Epilepsy, with valproate", "routes": [
                {"route": "Oral", "lines": ["25 mg on alternate days for 2 weeks, then 25 mg daily for 2 weeks", "Then increase by 25 to 50 mg/day every 1 to 2 weeks; maintenance 100 to 200 mg/day"]},
            ]},
            {"for": "Epilepsy, without valproate or enzyme inducers", "routes": [
                {"route": "Oral", "lines": ["25 mg daily for 2 weeks, then 50 mg daily for 2 weeks", "Then increase by 50 mg/day every 1 to 2 weeks; maintenance 225 to 375 mg/day in 2 doses"]},
            ]},
            {"for": "Epilepsy, with carbamazepine, phenytoin, phenobarbital or primidone (no valproate)", "routes": [
                {"route": "Oral", "lines": ["50 mg daily for 2 weeks, then 100 mg/day in 2 doses for 2 weeks", "Then increase by 100 mg/day every 1 to 2 weeks; maintenance 300 to 500 mg/day"]},
            ]},
            {"for": "Bipolar disorder (maintenance)", "routes": [
                {"route": "Oral", "lines": ["Same slow titration; target 200 mg/day (100 mg with valproate, 400 mg with inducers)"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy, 2 to 12 years, with valproate", "routes": [
                {"route": "Oral", "lines": ["0.15 mg/kg/day for 2 weeks, then 0.3 mg/kg/day for 2 weeks", "Maintenance 1 to 5 mg/kg/day; maximum 200 mg/day"]},
            ]},
            {"for": "Epilepsy, 2 to 12 years, no valproate or inducers", "routes": [
                {"route": "Oral", "lines": ["0.3 mg/kg/day for 2 weeks, then 0.6 mg/kg/day for 2 weeks", "Maintenance 4.5 to 7.5 mg/kg/day; maximum 300 mg/day"]},
            ]},
            {"for": "Epilepsy, 2 to 12 years, with enzyme inducers (no valproate)", "routes": [
                {"route": "Oral", "lines": ["0.6 mg/kg/day for 2 weeks, then 1.2 mg/kg/day for 2 weeks", "Maintenance 5 to 15 mg/kg/day; maximum 400 mg/day", "Round down to whole dispersible tablets; do not start if the dose rounds to zero"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Same starting doses; lower maintenance may suffice in significant impairment", "Inactive metabolite accumulates; little removed by dialysis"],
        "hepatic": ["Moderate or severe impairment without ascites: reduce all doses by about 25%", "With ascites: reduce by about 50%"],
        "pregnancy": ["Among the lower-risk antiseizure medicines for major malformations (UK review 2021)", "Clearance rises steeply in pregnancy: check levels each trimester and reduce after delivery"],
        "lactation": ["Passes into milk; infant levels can reach a third or more of maternal levels", "Generally continued; watch for rash, apnoea, drowsiness and poor feeding"],
        "moa": "Blocks voltage-gated sodium channels and reduces glutamate release. Cleared by glucuronidation, which valproate inhibits and enzyme inducers and oestrogens speed up.",
        "adverse": {
            "common": ["Neurological: dizziness, diplopia, ataxia, headache", "Gastrointestinal: nausea", "Sleep: insomnia", "Skin: benign rash (about 10%)"],
            "serious": ["Skin: SJS and TEN (about 0.1 to 0.3% of adults, higher in children)", "DRESS and haemophagocytic lymphohistiocytosis (HLH)", "Aseptic meningitis", "Cardiac: conduction slowing and arrhythmia in structural or ischaemic heart disease", "Blood dyscrasias"],
        },
        "interactions": ["Valproate more than doubles lamotrigine levels: use the valproate schedule", "Carbamazepine, phenytoin, phenobarbital, primidone and rifampicin lower levels by about 40 to 50%", "Oestrogen-containing contraceptives halve levels; levels rise in the pill-free week", "Pregnancy lowers levels", "Adding or stopping valproate or an inducer needs a dose change"],
        "contra": ["Known hypersensitivity, including previous lamotrigine rash"],
        "cautions": ["Previous rash with another antiseizure medicine", "Structural or ischaemic heart disease: ECG first", "Myoclonic epilepsy: may worsen myoclonus"],
        "boxed": ["Serious, sometimes fatal, rashes including SJS and TEN, usually within 2 to 8 weeks; risk rises with valproate, a high starting dose or faster titration"],
        "admin": ["Follow the titration exactly; give starter packs where available", "After a gap of more than 5 half-lives (about 5 days), restart the titration, not the old dose", "Dispersible tablets can be dispersed in water or chewed", "Stop at the first rash unless clearly not drug-related"],
        "monitor": ["Rash, fever and lymph nodes in the first 2 months", "Levels in pregnancy, with contraceptive changes or interacting drugs", "ECG in heart disease"],
        "refs": ["sa_lamictal_pi", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric schedules are from the Lamictal label as previously summarised; label not re-fetched for this page"],
    },
    "topiramate": {
        "summary": "Broad-spectrum antiseizure medicine and migraine preventive that also weakly inhibits carbonic anhydrase. Cognitive slowing, acidosis, stones, angle-closure glaucoma and fetal risk limit its use.",
        "adult": [
            {"for": "Epilepsy, monotherapy", "routes": [
                {"route": "Oral", "lines": ["25 mg twice daily in week 1, then increase each dose by 25 to 50 mg weekly", "Target 200 mg twice daily by week 6; many control on 100 mg twice daily"]},
            ]},
            {"for": "Epilepsy, add-on", "routes": [
                {"route": "Oral", "lines": ["Start 25 to 50 mg/day; increase by 25 to 50 mg/day each week", "Usual 200 to 400 mg/day in 2 doses"]},
            ]},
            {"for": "Migraine prevention", "routes": [
                {"route": "Oral", "lines": ["25 mg at night in week 1, then add 25 mg each week", "Target 50 mg twice daily (100 mg/day)"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy, add-on, 2 to 16 years", "routes": [
                {"route": "Oral", "lines": ["Start 25 mg (or 1 to 3 mg/kg) at night for 1 week", "Increase by 1 to 3 mg/kg/day every 1 to 2 weeks; usual 5 to 9 mg/kg/day in 2 doses"]},
            ]},
            {"for": "Epilepsy, monotherapy, 2 to under 10 years", "routes": [
                {"route": "Oral", "lines": ["Start 25 mg at night; increase over 5 to 7 weeks to the label weight-based target"]},
            ]},
            {"for": "Migraine prevention, 12 to 17 years", "routes": [
                {"route": "Oral", "lines": ["25 mg at night, increasing weekly to 50 mg twice daily"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["CrCl below 70 mL/min/1.73 m2: use half the usual dose", "Haemodialysis removes it fast: a supplementary dose may be needed"],
        "hepatic": ["Clearance falls; use with caution"],
        "pregnancy": ["Oral clefts, small-for-gestational-age babies and a possible 2 to 3 times higher risk of neurodevelopmental disorders", "UK 2024: pregnancy prevention programme; not for migraine prevention in pregnancy or in women not using effective contraception"],
        "lactation": ["Passes into milk in moderate amounts; watch the infant for diarrhoea, drowsiness and poor weight gain"],
        "moa": "Blocks sodium channels, enhances GABA-A activity, blocks AMPA and kainate glutamate receptors and weakly inhibits carbonic anhydrase. Mostly excreted unchanged in urine.",
        "adverse": {
            "common": ["Neurological: cognitive slowing, word-finding difficulty, poor concentration", "Sensory: paraesthesia", "Metabolic: weight loss and poor appetite", "Psychiatric: low mood, irritability", "Taste change for fizzy drinks"],
            "serious": ["Eye: acute myopia and secondary angle-closure glaucoma, usually in the first month", "Metabolic acidosis", "Kidney stones", "Reduced sweating and hyperthermia, mainly in children", "Hyperammonaemia, especially with valproate", "Fetal harm"],
        },
        "interactions": ["Valproate: hyperammonaemic encephalopathy and hypothermia", "Hormonal contraceptives: less effective, especially above 200 mg/day", "Acetazolamide, zonisamide and the ketogenic diet: more acidosis and stones", "Phenytoin and carbamazepine lower topiramate levels", "Lithium and metformin: monitor at higher doses"],
        "contra": ["Known hypersensitivity", "UK: pregnancy for migraine prevention; women who could become pregnant outside the prevention programme"],
        "cautions": ["Kidney stones, metabolic acidosis or angle-closure glaucoma", "Depression", "Children in hot weather: keep hydrated"],
        "boxed": [],
        "admin": ["Oral twice daily; swallow tablets whole, or open sprinkle capsules onto soft food", "Titrate slowly to limit cognitive effects", "Encourage good fluid intake", "Withdraw gradually"],
        "monitor": ["Serum bicarbonate at baseline and periodically", "Cognition and mood", "Weight and growth in children", "Sudden eye pain or blurred vision: stop and refer urgently", "Pregnancy status"],
        "refs": ["sa_topamax_pi", "sa_mhra_topiramate", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Topamax label as previously summarised; label not re-fetched for this page"],
    },
    "clobazam": {
        "summary": "1,5-benzodiazepine used as add-on treatment for epilepsy, including Lennox-Gastaut syndrome, and for short courses around seizure clusters or menstruation. Widely used in India; tolerance and dependence limit long-term benefit.",
        "adult": [
            {"for": "Epilepsy, add-on", "routes": [
                {"route": "Oral", "lines": ["Start 10 mg at night (5 mg in the elderly); usual 20 to 30 mg/day", "Maximum 60 mg/day (UK) or 40 mg/day (US, Lennox-Gastaut syndrome)"]},
            ]},
            {"for": "Lennox-Gastaut syndrome, over 30 kg (US label)", "routes": [
                {"route": "Oral", "lines": ["10 mg/day, then 20 mg/day from day 7 and 40 mg/day from day 14, in 2 doses"]},
            ]},
            {"for": "Seizure clusters or catamenial seizures (local practice)", "routes": [
                {"route": "Oral", "lines": ["Short courses such as 10 mg twice daily for 2 to 10 days"]},
            ]},
            {"for": "Anxiety (short term)", "routes": [
                {"route": "Oral", "lines": ["20 to 30 mg/day in divided doses or at night; 10 to 20 mg/day in the elderly"]},
            ]},
        ],
        "paeds": [
            {"for": "Epilepsy, 6 years and over (UK label)", "routes": [
                {"route": "Oral", "lines": ["Start 5 mg daily; usual maintenance 0.3 to 1 mg/kg/day"]},
            ]},
            {"for": "Lennox-Gastaut syndrome, 2 years and over, 30 kg or less (US label)", "routes": [
                {"route": "Oral", "lines": ["5 mg/day, then 10 mg/day from day 7 and 20 mg/day from day 14, in 2 doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; patients may be more sensitive, so start low"],
        "hepatic": ["Mild to moderate: start at 5 mg/day and titrate slowly", "Severe: contraindicated (UK)"],
        "pregnancy": ["UK label contraindicates the first trimester", "Late pregnancy use can cause floppy infant syndrome and neonatal withdrawal"],
        "lactation": ["Passes into milk; UK label advises against breastfeeding", "If continued, watch the infant for sedation and poor feeding"],
        "moa": "Positive allosteric modulator of GABA-A receptors. As a 1,5-benzodiazepine it is somewhat less sedating than 1,4-benzodiazepines; its long-lived active metabolite N-desmethylclobazam gives much of the effect.",
        "adverse": {
            "common": ["Neurological: somnolence, fatigue, dizziness, ataxia", "Behaviour: irritability, aggression, drooling in children", "Constipation and appetite change"],
            "serious": ["Respiratory depression with opioids or other depressants", "Dependence and withdrawal seizures on abrupt stopping", "Tolerance to the antiseizure effect over months", "Skin: SJS and TEN (rare)", "Suicidal thoughts (class warning)"],
        },
        "interactions": ["Opioids: profound sedation, respiratory depression, coma and death", "Alcohol and other CNS depressants: additive sedation", "CYP2C19 inhibitors (fluconazole, fluvoxamine, omeprazole) raise the active metabolite: lower the dose", "Hormonal contraceptives metabolised by CYP3A4 may be less effective", "Can raise levels of drugs cleared by CYP2D6"],
        "contra": ["Myasthenia gravis", "Severe respiratory insufficiency or sleep apnoea", "Severe liver impairment", "History of drug or alcohol dependence (UK)", "First trimester of pregnancy and breastfeeding (UK)", "Known hypersensitivity to benzodiazepines"],
        "cautions": ["Elderly and CYP2C19 poor metabolisers: start at 5 mg/day", "Respiratory disease", "Depression"],
        "boxed": ["With opioids: profound sedation, respiratory depression, coma and death", "Abuse, misuse and addiction; dependence and withdrawal reactions if stopped suddenly"],
        "admin": ["Oral; tablets can be crushed into soft food", "Give single doses at night", "Taper gradually after long use"],
        "monitor": ["Sedation and breathing, especially with opioids", "Mood and behaviour", "Loss of effect over time", "Signs of misuse"],
        "refs": ["sa_frisium_smpc", "sa_onfi_pi", "d01_lactmed", "ismp_lasa"],
        "check": ["Cluster and catamenial short-course regimens are local practice, not label doses"],
    },
    "clonazepam": {
        "summary": "Potent long-acting benzodiazepine used for myoclonic and other seizures, panic disorder and REM sleep behaviour disorder, and IV in status epilepticus where the injection is available.",
        "adult": [
            {"for": "Seizures (oral)", "routes": [
                {"route": "Oral", "lines": ["Start no more than 1.5 mg/day in 3 doses (0.5 mg at night in many patients)", "Increase by 0.5 to 1 mg every 3 days; usual 4 to 8 mg/day; maximum 20 mg/day"]},
            ]},
            {"for": "Status epilepticus (where the injection is available)", "routes": [
                {"route": "IV", "lines": ["1 mg by slow injection, no faster than 0.25 to 0.5 mg/min; repeat as needed", "1 to 4 mg is usually enough; maximum 10 mg in total"]},
            ]},
            {"for": "Panic disorder", "routes": [
                {"route": "Oral", "lines": ["0.25 mg twice daily, raised to 1 mg/day after 3 days; maximum 4 mg/day"]},
            ]},
            {"for": "REM sleep behaviour disorder (off-label)", "routes": [
                {"route": "Oral", "lines": ["0.25 to 1 mg at bedtime"]},
            ]},
        ],
        "paeds": [
            {"for": "Seizures, up to 10 years or 30 kg", "routes": [
                {"route": "Oral", "lines": ["Start 0.01 to 0.03 mg/kg/day (not above 0.05 mg/kg/day) in 2 or 3 doses", "Increase by 0.25 to 0.5 mg every 3 days to 0.1 to 0.2 mg/kg/day in 3 doses"]},
            ]},
            {"for": "Status epilepticus (where the injection is available)", "routes": [
                {"route": "IV", "lines": ["0.5 mg by slow injection, repeated if needed"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; metabolites accumulate, so use with care"],
        "hepatic": ["Contraindicated in significant liver disease"],
        "pregnancy": ["Late pregnancy use can cause floppy infant syndrome and neonatal withdrawal", "Use the lowest effective dose; do not stop abruptly"],
        "lactation": ["Passes into milk; watch the infant for sedation, poor feeding and apnoea"],
        "moa": "Positive allosteric modulator of GABA-A receptors, increasing the frequency of chloride channel opening. Long half-life (30 to 40 hours) allows once or twice daily dosing.",
        "adverse": {
            "common": ["Neurological: drowsiness, ataxia, dizziness, poor concentration", "Behaviour: irritability and hyperactivity, especially in children", "Respiratory: hypersalivation and bronchial secretions"],
            "serious": ["Respiratory depression and hypotension with IV use or with opioids", "Dependence, tolerance and withdrawal seizures", "Can increase tonic-clonic seizures in mixed epilepsy", "Depression and suicidal thoughts"],
        },
        "interactions": ["Opioids: profound sedation, respiratory depression, coma and death", "Alcohol and other CNS depressants: additive sedation", "Carbamazepine, phenytoin and phenobarbital lower clonazepam levels", "CYP3A4 inhibitors may raise levels"],
        "contra": ["Significant liver disease", "Acute narrow-angle glaucoma", "Hypersensitivity to benzodiazepines"],
        "cautions": ["Respiratory failure, sleep apnoea, myasthenia gravis", "Elderly: falls and confusion", "Substance misuse"],
        "boxed": ["With opioids: profound sedation, respiratory depression, coma and death", "Abuse, misuse and addiction; dependence and withdrawal reactions if stopped suddenly"],
        "admin": ["IV: mix each 1 mg ampoule with the 1 mL diluent supplied before injection", "For infusion use at least 85 mL per 1 mg, not sodium bicarbonate; avoid PVC sets where possible", "Where the injection is unavailable, use lorazepam, diazepam or midazolam", "Taper slowly with a written plan when stopping"],
        "monitor": ["Breathing, oxygen saturation and blood pressure during IV use", "Sedation, mood and behaviour", "Signs of misuse or dependence"],
        "refs": ["sa_klonopin_pi", "sa_rivotril_nz", "d01_lactmed", "ismp_lasa"],
        "check": ["REM sleep behaviour disorder dose rests on general teaching", "Paediatric IV 0.5 mg dose is from the Rivotril data sheet as previously summarised"],
    },
    "brivaracetam": {
        "summary": "SV2A ligand related to levetiracetam, with higher binding affinity and faster brain entry. Used for focal seizures orally or IV at the same dose, and sometimes when levetiracetam causes behavioural side effects.",
        "adult": [
            {"for": "Focal seizures (monotherapy or add-on)", "routes": [
                {"route": "Oral or IV", "lines": ["Start 50 mg twice daily (no titration needed)", "Adjust between 25 mg and 100 mg twice daily by response and tolerance"]},
            ]},
            {"for": "Status epilepticus (off-label)", "routes": [
                {"route": "IV", "lines": ["No licensed dose; observational series used 50 to 300 mg (median 100 mg) as a load"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal seizures, 1 month and older (US label)", "routes": [
                {"route": "Oral or IV", "lines": ["Under 11 kg: start 0.75 to 1.5 mg/kg twice daily; maintenance 0.75 to 3 mg/kg twice daily", "11 to under 20 kg: start 0.5 to 1.25 mg/kg twice daily; maintenance 0.5 to 2.5 mg/kg twice daily", "20 to under 50 kg: start 0.5 to 1 mg/kg twice daily; maintenance 0.5 to 2 mg/kg twice daily", "50 kg and over: adult doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No change for any stage short of dialysis", "End-stage kidney disease on dialysis: not recommended (no data)"],
        "hepatic": ["Any stage of liver impairment: start 25 mg twice daily; maximum 75 mg twice daily", "Children: lower weight-based starting and maximum doses per label"],
        "pregnancy": ["Human data are too limited to judge risk; animal studies showed harm only above clinical exposure"],
        "lactation": ["Present in breast milk; effects on the infant unknown, so watch for drowsiness"],
        "moa": "Binds synaptic vesicle protein 2A (SV2A) with about 15 to 30 times the affinity of levetiracetam, reducing abnormal neurotransmitter release. Enters the brain within minutes.",
        "adverse": {
            "common": ["Neurological: somnolence, sedation, dizziness, fatigue", "Gastrointestinal: nausea and vomiting", "Psychiatric: irritability and anxiety (less often than with levetiracetam)"],
            "serious": ["Psychiatric: psychosis, aggression, depression and suicidal thoughts", "Allergy: bronchospasm and angioedema", "Skin: serious dermatological reactions (SJS, TEN)", "Withdrawal seizures if stopped suddenly"],
        },
        "interactions": ["Rifampicin lowers levels: double the brivaracetam dose", "Raises carbamazepine-epoxide: reduce carbamazepine if poorly tolerated", "Can raise phenytoin levels: monitor", "No added benefit when given with levetiracetam", "Alcohol and CNS depressants: additive drowsiness"],
        "contra": ["Hypersensitivity to brivaracetam (bronchospasm and angioedema reported)"],
        "cautions": ["History of psychiatric illness", "Driving and machinery until effects are known", "Withdraw gradually"],
        "boxed": [],
        "admin": ["Oral and IV doses are the same; IV over 2 to 15 minutes", "IV can be given undiluted or in sodium chloride 0.9%, glucose 5% or Ringer's lactate", "Can be switched directly from levetiracetam in most patients"],
        "monitor": ["Mood and behaviour", "Sedation", "Phenytoin levels when combined"],
        "refs": ["sa_briviact_pi", "sa_orlandi_brv", "d01_lactmed", "ismp_lasa"],
        "check": ["Direct switch from levetiracetam rests on trial and practice reports, not the label dose section"],
    },
    "ethosuximide": {
        "summary": "Succinimide antiseizure medicine and a first-line choice for childhood absence epilepsy. It treats absences only, so tonic-clonic seizures need another drug.",
        "adult": [
            {"for": "Absence seizures (adults and children over 6 years)", "routes": [
                {"route": "Oral (capsules or syrup)", "lines": ["Start 500 mg/day; increase by 250 mg every 4 to 7 days until controlled", "Usual 1000 to 1500 mg/day in 2 doses; above 1500 mg/day only under close supervision (maximum 2000 mg/day)"]},
            ]},
        ],
        "paeds": [
            {"for": "Absence seizures, 3 to 6 years", "routes": [
                {"route": "Oral (syrup or capsules)", "lines": ["Start 250 mg/day; increase by small steps every 4 to 7 days", "Optimal dose for most children about 20 mg/kg/day, in 1 or 2 doses"]},
            ]},
            {"for": "Absence seizures, 6 years and over", "routes": [
                {"route": "Oral", "lines": ["As adults: start 500 mg/day and increase by 250 mg every 4 to 7 days"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["No set dose change; use with caution"],
        "hepatic": ["No set dose change; use with caution and check liver tests"],
        "pregnancy": ["Crosses the placenta; human data are limited", "Do not stop abruptly in pregnancy"],
        "lactation": ["Passes into milk in high amounts (infant levels close to maternal)", "Watch the infant for sedation, poor feeding and irritability"],
        "moa": "Blocks low-threshold T-type calcium currents in thalamic neurones, which drive the 3 Hz spike-wave discharges of absence seizures.",
        "adverse": {
            "common": ["Gastrointestinal: nausea, vomiting, abdominal pain, anorexia", "Neurological: drowsiness, dizziness, headache, hiccups", "Behaviour: irritability"],
            "serious": ["Blood: agranulocytosis, aplastic anaemia, pancytopenia", "Immune: drug-induced lupus", "Psychiatric: psychosis and depression", "Skin: SJS and DRESS", "Seizures: may increase tonic-clonic seizures in mixed epilepsy when used alone"],
        },
        "interactions": ["Valproate can raise or lower ethosuximide levels", "May raise phenytoin levels", "Carbamazepine, phenytoin and phenobarbital lower ethosuximide levels"],
        "contra": ["Hypersensitivity to succinimides", "Porphyria", "Soya allergy (some capsules contain soya oil)"],
        "cautions": ["Mixed seizure types: add a drug for tonic-clonic seizures", "Liver or kidney disease"],
        "boxed": [],
        "admin": ["Give with food to reduce stomach upset", "Twice-daily dosing reduces side effects", "Reduce or stop if leucocytes fall below 3500/mm3 or granulocytes below 25%"],
        "monitor": ["Full blood count monthly at first, then less often", "Liver tests and urinalysis periodically", "Level 40 to 100 mg/L as a guide", "Mood"],
        "refs": ["d01_zarontin_pi", "r3n_emeside", "r3n_nice_ng217", "d01_lactmed"],
        "check": ["Ethosuximide supply in India is limited; confirm local availability"],
    },
    "zonisamide": {
        "summary": "Sulfonamide antiseizure medicine with sodium and T-type calcium channel actions and a long half-life (about 60 hours), allowing once-daily dosing. Used for focal seizures alone or as add-on.",
        "adult": [
            {"for": "Focal seizures, monotherapy (newly diagnosed)", "routes": [
                {"route": "Oral", "lines": ["100 mg/day for 2 weeks, 200 mg/day for 2 weeks, then 300 mg/day", "Increase by 100 mg every 2 weeks if needed; maximum 500 mg/day"]},
            ]},
            {"for": "Focal seizures, add-on with CYP3A4 inducers", "routes": [
                {"route": "Oral", "lines": ["50 mg/day in 2 doses for 1 week, then 100 mg/day, then weekly 100 mg rises to 300 to 500 mg/day"]},
            ]},
            {"for": "Focal seizures, add-on without inducers, or with kidney or liver impairment", "routes": [
                {"route": "Oral", "lines": ["50 mg/day for 2 weeks, 100 mg/day for 2 weeks, then 2-weekly 100 mg rises to 300 to 500 mg/day"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal seizures, add-on, 6 years and over (EU label)", "routes": [
                {"route": "Oral", "lines": ["Start 1 mg/kg/day; increase by 1 mg/kg/day weekly with inducers or every 2 weeks without", "Maintenance 6 to 8 mg/kg/day (20 to 55 kg) or 300 to 500 mg/day (over 55 kg); maximum 500 mg/day", "Use caution under 20 kg"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Titrate more slowly and use with caution", "Stop in acute kidney failure or a sustained rise in creatinine", "US label advises against use when GFR is below 50 mL/min"],
        "hepatic": ["Mild to moderate: titrate more slowly", "Severe: not recommended"],
        "pregnancy": ["Registry data show more low birth weight, preterm and small-for-age babies", "Effective contraception during treatment and for 1 month after stopping"],
        "lactation": ["Passes into milk at levels near maternal; the EU label advises no breastfeeding until 1 month after stopping"],
        "moa": "Blocks voltage-gated sodium channels and T-type calcium channels, and weakly inhibits carbonic anhydrase. Metabolised by CYP3A4, so inducers shorten its half-life.",
        "adverse": {
            "common": ["Neurological: somnolence, dizziness, poor concentration, ataxia", "Metabolic: anorexia and weight loss", "Psychiatric: irritability and low mood", "Gastrointestinal: nausea"],
            "serious": ["Kidney stones", "Metabolic acidosis", "Reduced sweating and heat stroke, mainly in children", "Skin: SJS and TEN; DRESS", "Blood dyscrasias", "Eye: acute myopia and angle-closure glaucoma", "Pancreatitis and rhabdomyolysis; suicidal thoughts"],
        },
        "interactions": ["Phenytoin, carbamazepine, phenobarbital and rifampicin roughly halve zonisamide exposure", "Topiramate and acetazolamide: more acidosis and stones", "Anticholinergic drugs: more heat stroke risk", "Other drugs that promote stones: avoid"],
        "contra": ["Hypersensitivity to zonisamide or sulfonamides", "Peanut or soya allergy (capsules contain soya oil)"],
        "cautions": ["History of kidney stones or acidosis", "Underweight children: weight loss", "Hot weather and exercise in children"],
        "boxed": [],
        "admin": ["Oral once or twice daily, with or without food", "Encourage fluids to reduce stone risk", "Reduce by about 100 mg each week when stopping"],
        "monitor": ["Bicarbonate, especially in children", "Weight and growth", "Kidney function", "Rash and mood"],
        "refs": ["r3n_zonegran", "d01_zonegran_epar", "d01_lactmed"],
        "check": ["Paediatric schedule table in the EU label was hard to read; confirm against the current SmPC", "US kidney threshold (GFR below 50) is from general labelling knowledge, not fetched"],
    },
    "perampanel": {
        "summary": "Non-competitive AMPA glutamate receptor antagonist taken once daily at bedtime, used as add-on for focal and generalised tonic-clonic seizures. Dose-related aggression and hostility carry a boxed warning in the US.",
        "adult": [
            {"for": "Focal seizures (4 years and over in US) and generalised tonic-clonic seizures (12 years and over)", "routes": [
                {"route": "Oral (tablets or suspension 0.5 mg/mL)", "lines": ["Start 2 mg at bedtime; increase by 2 mg no more often than every week (UK: every 2 weeks without inducers)", "Maintenance 4 to 8 mg/day; maximum 12 mg/day"]},
                {"route": "With enzyme inducers", "lines": ["Start 4 mg at bedtime (US) and titrate weekly; carbamazepine lowers levels about 3-fold"]},
            ]},
        ],
        "paeds": [
            {"for": "Focal seizures, 4 to 11 years (US label)", "routes": [
                {"route": "Oral", "lines": ["Start 2 mg at bedtime; increase by 2 mg weekly to 8 to 12 mg/day", "UK label uses lower weight-based doses under 30 kg; follow the local label"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Mild: no change", "Moderate: monitor closely and titrate slowly", "Severe or haemodialysis: not recommended"],
        "hepatic": ["Mild: maximum 6 mg/day (US) or 8 mg/day (UK); moderate: maximum 4 mg/day (US) or 8 mg/day (UK)", "Titrate no faster than every 2 weeks; severe: not recommended"],
        "pregnancy": ["Human data are too limited to judge risk", "Can lower levonorgestrel levels: use a non-hormonal method too"],
        "lactation": ["No human data; present in animal milk. Weigh benefits and watch the infant for sedation"],
        "moa": "Blocks AMPA-type glutamate receptors non-competitively, reducing fast excitatory transmission. Very long half-life (about 105 hours) shortened by enzyme inducers.",
        "adverse": {
            "common": ["Neurological: dizziness, somnolence, ataxia, gait disturbance, fatigue", "Psychiatric: irritability", "Metabolic: weight gain", "Falls"],
            "serious": ["Psychiatric: aggression, hostility, anger and homicidal ideation (dose-related)", "Suicidal thoughts", "Falls with injury, especially in the elderly", "Skin: DRESS and SJS", "Abuse potential (controlled drug in the US)"],
        },
        "interactions": ["Carbamazepine (about 3-fold), phenytoin and oxcarbazepine (about 2-fold) lower levels", "Rifampicin and St John's wort lower levels", "Levonorgestrel contraceptives: about 40% lower at 12 mg/day; add a barrier method during use and for 1 month after", "Alcohol: worse mood, anger and impairment"],
        "contra": ["Known hypersensitivity"],
        "cautions": ["Psychiatric history or aggression", "Elderly: falls", "Substance misuse"],
        "boxed": ["US: serious psychiatric and behavioural reactions, including aggression, hostility and homicidal ideation; reduce or stop if they occur"],
        "admin": ["Give once daily at bedtime", "Shake the suspension; use the oral syringe supplied", "Warn patient and family about mood and behaviour changes before starting"],
        "monitor": ["Mood and behaviour, asking carers too, especially during titration", "Falls risk", "Weight"],
        "refs": ["d01_fycompa_pi", "r3n_perampanel", "d01_lactmed"],
        "check": ["UK weight-based paediatric doses under 30 kg were not re-checked for this page"],
    },
    "vigabatrin": {
        "summary": "Irreversible GABA transaminase inhibitor, first-line for infantile spasms (especially with tuberous sclerosis) and a last-resort add-on for refractory focal seizures. It causes permanent visual field loss in about a third of patients.",
        "adult": [
            {"for": "Refractory focal seizures (add-on)", "routes": [
                {"route": "Oral (tablets or powder)", "lines": ["Start 1 g/day in 1 or 2 doses; increase by 500 mg each week", "Usual 2 to 3 g/day; maximum 3 g/day", "Stop if no clear benefit within 3 months"]},
            ]},
        ],
        "paeds": [
            {"for": "Infantile spasms (1 month to 2 years)", "routes": [
                {"route": "Oral (powder dissolved in water)", "lines": ["Start 50 mg/kg/day in 2 doses", "Increase by 25 to 50 mg/kg/day every 3 days; maximum 150 mg/kg/day", "Often combined with high-dose prednisolone, except in tuberous sclerosis"]},
            ]},
            {"for": "Refractory focal seizures, 10 to 16 years (US label)", "routes": [
                {"route": "Oral", "lines": ["Start 500 mg/day; increase weekly by 500 mg to 2000 mg/day (25 to 60 kg); over 60 kg use adult doses"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["CrCl over 50 to 80 mL/min: reduce dose by 25%", "CrCl over 30 to 50: reduce by 50%", "CrCl over 10 to 30: reduce by 75%", "No data for infants with kidney impairment"],
        "hepatic": ["No dose change; it is not metabolised by the liver", "Falsely lowers ALT and AST results"],
        "pregnancy": ["Animal studies showed harm; human data are limited", "Use only if the benefit clearly justifies the risk"],
        "lactation": ["Passes into milk; decide between stopping the drug or breastfeeding"],
        "moa": "Irreversibly inhibits GABA transaminase, the enzyme that breaks down GABA, so brain GABA rises. Effect lasts days despite a short half-life because new enzyme must be made.",
        "adverse": {
            "common": ["Neurological: sedation, fatigue, dizziness", "Metabolic: weight gain", "Psychiatric: irritability, agitation, depression", "Peripheral oedema in adults"],
            "serious": ["Eye: permanent concentric visual field loss in about one third; rarely retinal damage reducing acuity", "Brain: MRI signal changes and intramyelinic oedema in infants", "Encephalopathy soon after starting", "Psychosis; suicidal thoughts", "Seizures: new or worse myoclonic seizures", "Anaemia and peripheral neuropathy"],
        },
        "interactions": ["Phenytoin levels fall by about 16 to 33% (usually not significant)", "Clonazepam: more sedation", "Other retinotoxic drugs: avoid"],
        "contra": ["Known hypersensitivity", "Existing visual field defects (avoid)"],
        "cautions": ["Psychiatric history", "Kidney impairment", "Absence and myoclonic epilepsy: may worsen", "Not to be started alone except for infantile spasms"],
        "boxed": ["Permanent vision loss, including tunnel vision; no dose is free of risk. Test vision at baseline and regularly; use only when benefit outweighs risk (US REMS programme)"],
        "admin": ["Oral once or twice daily, with or without food", "Dissolve the powder in water just before giving", "Withdraw gradually over 2 to 4 weeks"],
        "monitor": ["Visual field testing at baseline (within 4 weeks of starting), at least every 3 months, and 3 to 6 months after stopping", "Visual acuity; electroretinography in infants where available", "Mood and weight", "Seizure response at 3 months"],
        "refs": ["d01_sabril_pi", "r3n_sabril", "r3n_nice_ng217", "d01_lactmed"],
        "check": ["Visual field testing interval differs: US label at least every 3 months, UK label every 6 months"],
    },
}
