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
        "summary": "Mannitol is an osmotic diuretic that draws water out of the brain across an intact blood-brain barrier. It lowers intracranial pressure within 15 to 30 minutes, and the effect lasts for some hours. It is also used to relax the brain at craniotomy and to lower the pressure in the eye. The diuresis that follows can cause hypotension, which harms an injured brain, so catheterise the patient and replace the volume lost.",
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
        "renal": [
            "It is contraindicated in anuria.",
            "When urine output is poor, give a test dose first, and stop if output does not rise.",
            "It accumulates in kidney failure and can itself cause acute kidney injury. Check the osmolar gap before each dose.",
        ],
        "hepatic": [
            "No dose change is needed.",
        ],
        "pregnancy": [
            "Human data are limited, so use it only if it is clearly needed.",
        ],
        "lactation": [
            "It is not known whether it passes into breast milk. Short courses are unlikely to harm a breastfed infant.",
        ],
        "moa": "It raises plasma osmolality, so water moves out of brain tissue where the blood-brain barrier is intact. It also lowers blood viscosity at once and improves flow, which lowers ICP before the diuresis begins.",
        "adverse": {
            "common": [
                "Sodium first falls and then rises as the diuresis removes water. Potassium falls.",
                "Brisk diuresis causes hypotension and lowers cerebral perfusion pressure.",
                "Phlebitis can occur at the infusion site.",
            ],
            "serious": [
                "Acute kidney injury can follow a high osmolar gap or repeated doses.",
                "The early volume load can cause pulmonary oedema or heart failure.",
                "Pressure can rebound when the blood-brain barrier is damaged and mannitol leaks into the brain.",
                "Leakage outside the vein damages tissue.",
            ],
        },
        "interactions": [
            "Aminoglycosides, contrast and ciclosporin add to the risk of kidney injury.",
            "More lithium is excreted, so its level falls.",
            "Loop diuretics add to the loss of fluid and electrolytes.",
        ],
        "contra": [
            "Do not give it in anuria.",
            "Do not give it in severe dehydration or hypovolaemia.",
            "Do not give it in pulmonary oedema or severe heart failure.",
            "Do not give it during active intracranial bleeding, except at craniotomy.",
        ],
        "cautions": [
            "The early rise in blood volume can precipitate heart failure.",
            "It can worsen existing kidney impairment.",
            "In hypotension replace volume first, because a low perfusion pressure harms the injured brain.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV only, through an in-line filter of 5 micron or finer.",
            "Look for crystals. Warm the bag to dissolve them, and cool it to body temperature before use.",
            "Do not give it with blood in the same line.",
            "Insert a urinary catheter, and replace urine losses to keep blood volume normal.",
        ],
        "monitor": [
            "Check sodium, osmolality and the osmolar gap before each dose.",
            "Record urine output and fluid balance.",
            "Check creatinine and potassium every day.",
            "Follow intracranial pressure and perfusion pressure where they are measured.",
        ],
        "refs": ["d01_mannitol_dm", "btf4", "cook2020", "kochanek"],
        "check": ["The 320 mOsm/kg ceiling and osmolar gap of 20 are traditional thresholds, not trial-derived", "Intraocular pressure dose rests on general teaching"],
    },
    "hypertonic-saline": {
        "summary": "Hypertonic saline is sodium chloride in strengths from 3% to 23.4%. It lowers raised intracranial pressure by drawing water out of the brain and, unlike mannitol, it raises blood volume. This makes it a good choice in a hypotensive patient. The 3% strength also treats severe symptomatic hyponatraemia. The strengths are easily confused, and an error can be fatal, so check the label with a second person.",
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
        "renal": [
            "There is no set dose change. Sodium and water accumulate, so give smaller boluses and check sodium more often.",
        ],
        "hepatic": [
            "Cirrhosis with chronic hyponatraemia carries a high risk of osmotic demyelination, so correct slowly and aim lower.",
        ],
        "pregnancy": [
            "The salt itself carries no specific risk. Manage sodium and fluid as for any adult.",
        ],
        "lactation": ["It is compatible with breastfeeding"],
        "moa": "It raises serum sodium and osmolality. Sodium crosses the intact blood-brain barrier poorly, so water leaves the brain. It also expands circulating volume, which helps when blood pressure is low.",
        "adverse": {
            "common": [
                "High sodium, high chloride with acidosis, and low potassium are expected.",
                "A peripheral infusion of 3% may cause pain and phlebitis.",
                "Blood volume rises.",
            ],
            "serious": [
                "Osmotic demyelination follows correction of chronic hyponatraemia that is too fast.",
                "Brain swelling can return if sodium falls quickly after days of a high level.",
                "Pulmonary oedema and heart failure can occur.",
                "A sodium that stays above about 160 mmol/L can injure the kidneys.",
                "Strong solutions cause necrosis if they leak outside the vein.",
            ],
        },
        "interactions": [
            "Desmopressin and diuretics change the course of sodium, so review the plan when you start or stop them.",
            "Other fluids rich in chloride add to the acidosis.",
            "Mannitol adds to the osmotic and fluid shifts.",
        ],
        "contra": [
            "Do not give it when sodium is already high.",
            "Do not give a bolus for chronic hyponatraemia without symptoms.",
        ],
        "cautions": [
            "It can overload a patient with heart failure.",
            "The risk of osmotic demyelination is highest in chronic hyponatraemia with alcoholism, malnutrition, low potassium or liver disease.",
            "In children avoid a sodium above 160 mmol/L for more than 72 hours.",
        ],
        "boxed": [],
        "admin": [
            "Give it IV only. Write the strength in large letters and double-check it.",
            "Many units run 3% through a large peripheral vein. Anything stronger needs a central line.",
            "Do not add other drugs to the bag.",
            "Where 3% is not supplied ready made, prepare it from a written recipe and label it clearly.",
        ],
        "monitor": [
            "Check sodium every 4 to 6 hours, and every 2 to 4 hours while you correct hyponatraemia.",
            "Check chloride, potassium and acid-base balance.",
            "Record fluid balance and urine output.",
            "Follow intracranial pressure and perfusion pressure where they are measured.",
        ],
        "refs": ["cook2020", "kochanek", "hypona", "nsw_tbi", "ismp_high", "arith"],
        "check": ["Adult ICP bolus volumes are practice examples from units and reviews, not a single guideline dose", "Paediatric hyponatraemia bolus (2 mL/kg, maximum 100 mL) rests on paediatric practice, not a primary label", "Availability of ready-made 3% bags varies across Indian hospitals"],
    },
    # ---------------------------------------------------------------- corticosteroids
    "dexamethasone": {
        "summary": "Dexamethasone is a potent, long-acting glucocorticoid that hardly retains salt. It shrinks the vasogenic oedema around tumours and abscesses, often within a day. It is given with the first antibiotic in bacterial meningitis, in tuberculous meningitis, and to prevent nausea after surgery. It is harmful in head injury and of no routine benefit in chronic subdural haematoma. If lymphoma is possible, wait for the biopsy, because the tumour may vanish from the scan.",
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
                {"route": "IV", "lines": ["Single dose with the acute treatment (American Headache Society 2016, Level B); trials used 8 to 24 mg"]},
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
        "renal": ["No dose change is needed"],
        "hepatic": [
            "There is no set dose change. Clearance may fall in severe disease, so watch for stronger effects.",
        ],
        "pregnancy": [
            "It crosses the placenta well, which is why it is used to mature fetal lungs.",
            "To treat the mother, use the lowest effective dose. After high doses watch the newborn for adrenal suppression.",
        ],
        "lactation": [
            "It passes into breast milk. Short courses are unlikely to harm the infant, but the label advises against nursing during high doses.",
        ],
        "moa": "It binds the glucocorticoid receptor and changes gene transcription, which suppresses inflammatory mediators and the movement of white cells. Around tumours it tightens leaky capillaries and so reduces vasogenic oedema. It does not help the cytotoxic oedema of stroke or trauma.",
        "adverse": {
            "common": [
                "High glucose, fluid retention and weight gain are common.",
                "Insomnia, agitation and changes in mood often appear within days.",
                "Indigestion may occur.",
                "A rapid IV injection causes brief burning or itching in the perineum.",
            ],
            "serious": [
                "Infection is more likely, including Pneumocystis pneumonia on prolonged courses.",
                "Psychosis can develop.",
                "Long courses cause weakness of the thighs and hips, osteoporosis and avascular necrosis.",
                "Peptic ulcers may bleed, above all with NSAIDs.",
                "After about 3 weeks the adrenal glands are suppressed, so reduce the dose gradually.",
            ],
        },
        "interactions": [
            "Phenytoin, carbamazepine, phenobarbital and rifampicin speed its breakdown, so a higher dose may be needed.",
            "It can raise or lower the phenytoin level, so measure it.",
            "Azoles, clarithromycin and ritonavir raise its level.",
            "The need for insulin and oral diabetes drugs goes up.",
            "NSAIDs and anticoagulants with dexamethasone cause more bleeding from the gut.",
            "Avoid live vaccines during immunosuppressive doses.",
        ],
        "contra": [
            "Do not give it in systemic fungal infection.",
            "Do not give it to a patient with hypersensitivity to the product. Some injections contain sulphites.",
            "Do not use it for head injury, for routine treatment of chronic subdural haematoma, or for the cytotoxic oedema of stroke or haemorrhage.",
        ],
        "cautions": [
            "It raises glucose, most of all in diabetes.",
            "It can reactivate tuberculosis, hepatitis B or strongyloidiasis.",
            "When central nervous system lymphoma is possible, a dose before the biopsy can hide the diagnosis.",
            "Take care in peptic ulcer disease.",
        ],
        "boxed": [],
        "admin": [
            "Give it as a slow IV bolus, or diluted in sodium chloride 0.9% or glucose 5%. The IM and oral doses are the same.",
            "Give the last dose of the day by mid-afternoon, so that the patient can sleep.",
            "It is not approved for epidural injection. Serious neurological events have been reported.",
        ],
        "monitor": [
            "Check capillary glucose at least once a day on high doses.",
            "Follow blood pressure and fluid balance.",
            "Ask about mood, sleep and behaviour.",
            "Look for infection, whose signs may be hidden.",
            "On long courses check the strength of the thighs and hips, and protect the bones.",
        ],
        "refs": ["mi_orr2016", "d01_dexa_dm", "cns_mets", "degans", "ab_idsa2017", "d01_thwaites2004", "r3n_icmr_tbm", "d01_gan2020", "dexcsdh", "btf4", "liu2013"],
        "check": ["Tuberculous meningitis taper is from the Thwaites trial. Confirm the current ICMR workflow regimen", "Paediatric PONV dose and maximum rest on the consensus guideline tables", "Croup dose range rests on paediatric practice"],
    },
    "methylprednisolone": {
        "summary": "Methylprednisolone is a glucocorticoid given in high-dose pulses for relapses of multiple sclerosis, optic neuritis, neuromyelitis optica and other autoimmune diseases of the central nervous system. A pulse of 3 to 5 days needs no taper. Its place in acute spinal cord injury is limited and disputed, because the benefit is small and infection more frequent.",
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
        "renal": ["No dose change is needed"],
        "hepatic": [
            "There is no set dose change. Its effects may be stronger in severe liver disease.",
        ],
        "pregnancy": [
            "The placenta breaks down most of it before it reaches the fetus. Short pulses are acceptable when needed.",
            "Watch for high glucose and hypertension in the mother.",
        ],
        "lactation": [
            "Small amounts pass into milk. After a pulse of 1 g some advise waiting a few hours before feeding.",
        ],
        "moa": "It is a glucocorticoid that suppresses inflammatory gene transcription, cytokine release and the entry of white cells into the CNS. High doses also stabilise cell membranes, which was the basis of the old spinal cord injury regimen.",
        "adverse": {
            "common": [
                "High glucose and fluid retention are common.",
                "Insomnia, euphoria or irritability may occur.",
                "A metallic taste, flushing and indigestion are typical during a pulse.",
            ],
            "serious": [
                "More than 500 mg in less than 10 minutes can cause arrhythmia or cardiac arrest.",
                "Psychosis can develop.",
                "Wound and chest infections were more frequent in the trials in spinal cord injury.",
                "Bleeding from the gut can occur.",
                "Repeated courses can cause avascular necrosis, myopathy and osteoporosis.",
                "Repeated pulses can injure the liver.",
            ],
        },
        "interactions": [
            "Clarithromycin, azoles and ritonavir raise its level. Phenytoin, carbamazepine and rifampicin lower it.",
            "It and ciclosporin raise each other's levels, and seizures have been reported.",
            "The need for insulin and oral diabetes drugs goes up.",
            "Diuretics and amphotericin add to the loss of potassium.",
            "NSAIDs with it cause more bleeding from the gut.",
            "Avoid live vaccines during immunosuppressive doses.",
        ],
        "contra": [
            "Do not give it in systemic fungal infection, or to a patient with known hypersensitivity.",
            "Never give it intrathecally or epidurally.",
        ],
        "cautions": [
            "Diabetes and hypertension may get out of control during a pulse.",
            "Screen for latent tuberculosis and hepatitis B before repeated pulses.",
            "In heart disease infuse it slowly, with ECG monitoring.",
            "Some vials contain benzyl alcohol, which is unsafe in newborns.",
        ],
        "boxed": [],
        "admin": [
            "Reconstitute it and dilute it in glucose 5% or sodium chloride 0.9%.",
            "Give a 1 g pulse over at least 30 minutes, and often over 1 to 2 hours.",
            "Do not mix it with other drugs.",
        ],
        "monitor": [
            "Check capillary glucose during and after each pulse.",
            "Follow blood pressure and pulse, with an ECG in heart disease.",
            "Check potassium.",
            "Ask about mood and sleep, and look for infection.",
        ],
        "refs": ["d01_solumedrol_pi", "nice_ms", "d01_ontt", "aospine", "liu2013"],
        "check": ["Paediatric 20 to 30 mg/kg pulse dose rests on paediatric neurology practice, not the label", "NMOSD, ADEM and autoimmune encephalitis regimens rest on consensus practice"],
    },
    "hydrocortisone": {
        "summary": "Hydrocortisone is a short-acting glucocorticoid that also retains salt, as the body's own cortisol does. It is the drug of choice in adrenal crisis and for cover around surgery in patients whose adrenal glands cannot respond. It is also used in septic shock that still needs a vasopressor. In adrenal crisis give it at once and do not wait for a test result.",
        "adult": [
            {"for": "Adrenal crisis", "routes": [
                {"route": "IV or IM", "lines": ["100 mg at once; do not wait for test results", "Then 200 mg per 24 hours, as a continuous infusion or 50 mg every 6 hours", "Give IV fluid (sodium chloride 0.9%) and treat the cause; taper to oral over 1 to 3 days"]},
            ]},
            {"for": "Septic shock needing ongoing vasopressors", "routes": [
                {"route": "IV", "lines": ["200 mg/day, as 50 mg every 6 hours or a continuous infusion", "Usually started when noradrenaline is 0.25 micrograms/kg/min or more for at least 4 hours"]},
            ]},
            {"for": "Perioperative cover in patients on long-term steroids, including pituitary surgery", "routes": [
                {"route": "IV", "lines": ["100 mg at induction, then an infusion of 200 mg over 24 hours (Association of Anaesthetists, 2020)", "If an infusion is not possible, 50 mg every 6 hours IV or IM", "Return to double the usual oral dose when the patient can eat, and to the usual dose over the next days"]},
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
        "renal": ["No dose change is needed"],
        "hepatic": [
            "There is no set dose change.",
        ],
        "pregnancy": [
            "The placenta inactivates most of it, so it is the preferred glucocorticoid for adrenal replacement in pregnancy.",
            "The replacement dose often rises in the third trimester. Give stress doses in labour.",
        ],
        "lactation": [
            "It is compatible with breastfeeding at replacement doses.",
        ],
        "moa": "It is identical to the body's own cortisol. It acts on glucocorticoid receptors and, above about 50 mg/day, on mineralocorticoid receptors as well. In adrenal failure it therefore restores both glucocorticoid and salt-retaining activity.",
        "adverse": {
            "common": [
                "Sodium and water are retained, with oedema and a low potassium.",
                "Blood pressure and glucose rise.",
                "Insomnia and changes in mood occur.",
            ],
            "serious": [
                "Sodium may become high if large doses continue beyond 48 to 72 hours.",
                "Infection is more likely.",
                "Weakness of nerves and muscles has been seen in septic shock.",
                "Bleeding from the gut can occur.",
                "Long use causes Cushingoid features, osteoporosis and adrenal suppression.",
            ],
        },
        "interactions": [
            "Rifampicin, phenytoin and carbamazepine speed its breakdown. A replacement dose may have to be doubled.",
            "CYP3A4 inhibitors raise its level.",
            "Diuretics and amphotericin add to the loss of potassium.",
            "The need for insulin and oral diabetes drugs goes up.",
        ],
        "contra": [
            "Do not give it in systemic fungal infection, unless it is needed to save life.",
            "Do not give it to a patient with known hypersensitivity.",
        ],
        "cautions": [
            "Salt retention can worsen heart failure and hypertension.",
            "Glucose rises in diabetes.",
            "Never stop it suddenly after long use.",
        ],
        "boxed": [],
        "admin": [
            "Give 100 mg IV over 30 seconds, and 500 mg over 10 minutes. It can also be infused or given IM.",
            "In an emergency use the IV route, and IM if there is no access.",
            "For an infusion dilute it in glucose 5% or sodium chloride 0.9%.",
            "Give every patient on long-term corticosteroids a steroid card and written rules for days of illness.",
        ],
        "monitor": [
            "Follow blood pressure, sodium, potassium and glucose.",
            "In replacement treatment, judge by wellbeing, weight and blood pressure, not by cortisol levels.",
        ],
        "refs": ["p2_woodcock2020", "d01_solucortef_pi", "bornstein", "d01_ssc2021", "liu2013"],
        "check": ["Some units still use the older schedule of 50 to 100 mg every 6 to 8 hours"],
    },
    "prednisolone": {
        "summary": "Prednisolone is an oral intermediate-acting glucocorticoid. In neurology it treats Bell's palsy, giant cell arteritis, myasthenia gravis, CIDP and infantile spasms. In optic neuritis it follows IV methylprednisolone.",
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
        "renal": ["No dose change is needed"],
        "hepatic": [
            "It is already active, so the liver need not convert it. Clearance may fall in severe liver disease, so watch for stronger effects.",
        ],
        "pregnancy": [
            "The placenta inactivates most of it, so it is acceptable when needed.",
            "High doses carry a small risk of oral clefts in early pregnancy, of diabetes in the mother and of preterm birth.",
        ],
        "lactation": [
            "It is compatible with breastfeeding. Above about 20 mg/day some advise feeding just before the dose or waiting 4 hours.",
        ],
        "moa": "It is an active glucocorticoid that suppresses inflammatory genes, cytokines and inflammation driven by autoantibodies. It is about 4 times as potent as hydrocortisone and retains some salt.",
        "adverse": {
            "common": [
                "Glucose and weight rise, and fluid is retained.",
                "Sleep is poor and mood may change.",
                "Dyspepsia may occur.",
                "Bruising and acne may appear.",
            ],
            "serious": [
                "Myasthenic weakness can worsen for a time when it is started, sometimes to a crisis.",
                "Infection can occur.",
                "Psychosis can occur.",
                "Osteoporosis, avascular necrosis and proximal myopathy can develop.",
                "Cataract and glaucoma can develop.",
                "The adrenal glands can be suppressed.",
            ],
        },
        "interactions": [
            "Enzyme inducers (rifampicin, phenytoin, carbamazepine and phenobarbital) lower its level.",
            "CYP3A inhibitors (ritonavir, cobicistat and ketoconazole) raise its level.",
            "Contraceptives that contain oestrogen raise its level.",
            "Check the INR with warfarin.",
            "NSAIDs add to gastrointestinal bleeding.",
            "Avoid live vaccines while doses suppress immunity.",
        ],
        "contra": [
            "Do not give it in systemic infection without specific treatment.",
            "Do not give it in ocular herpes simplex.",
            "Do not give it to a patient with known hypersensitivity to it.",
        ],
        "cautions": [
            "In myasthenia gravis start low or in hospital.",
            "Take care in diabetes, hypertension and peptic ulcer.",
            "Screen for latent tuberculosis and hepatitis B before a long course.",
            "Do not confuse it with prednisone, which is less used in India.",
        ],
        "boxed": [],
        "admin": [
            "Give it as a single morning dose with food.",
            "After more than 3 weeks of high doses do not stop it suddenly. Taper it.",
            "Add calcium, vitamin D and a bisphosphonate when you plan more than 3 months of use.",
            "Give the patient a steroid card and sick-day rules.",
        ],
        "monitor": [
            "Check glucose and blood pressure.",
            "Follow weight and mood.",
            "In myasthenia check bulbar and respiratory function in the first weeks.",
            "Check bone health with courses over 3 months.",
            "Have the eyes checked during long-term use.",
        ],
        "refs": ["sa_pred_smpc", "sa_davenport_bell", "sa_aaohns_bell", "sa_bsr_gca", "mg_consensus", "sa_sanders2016", "sa_ean_cidp", "r3n_nice_ng217", "liu2013"],
        "check": ["Infantile spasms high-dose regimen follows the UKISS and ICISS trials. Confirm the local protocol", "Paediatric general range 1 to 2 mg/kg/day rests on general teaching"],
    },
    "fludrocortisone": {
        "summary": "Fludrocortisone is an oral synthetic mineralocorticoid. It replaces aldosterone in adrenal failure and salt-losing CAH. Off-label, it is used for cerebral salt wasting, for salt loss after aneurysmal SAH and for neurogenic orthostatic hypotension.",
        "adult": [
            {"for": "Primary adrenal insufficiency", "routes": [
                {"route": "Oral", "lines": ["50 to 100 micrograms once daily with hydrocortisone, without salt restriction", "Label range 0.1 mg three times a week to 0.2 mg daily; reduce to 0.05 mg daily if hypertension develops"]},
            ]},
            {"for": "Natriuresis, hyponatraemia or cerebral salt wasting after aneurysmal SAH (off-label)", "routes": [
                {"route": "Oral or nasogastric", "lines": ["Reasonable to use (American Heart Association 2023); the guideline gives no dose", "Units commonly use 0.1 to 0.2 mg once or twice daily; follow the unit protocol"]},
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
        "renal": [
            "There is no set dose change. Fluid retention and hypertension are more likely, so monitor closely.",
        ],
        "hepatic": [
            "There is no set dose change. Watch for fluid retention in cirrhosis.",
        ],
        "pregnancy": [
            "Continue replacement in adrenal insufficiency. Blood pressure and potassium show whether the dose needs adjusting.",
            "Data for off-label uses are limited.",
        ],
        "lactation": [
            "Replacement doses are compatible with breastfeeding.",
        ],
        "moa": "It strongly stimulates mineralocorticoid receptors in the distal tubule. The kidney reabsorbs more sodium and excretes more potassium, so plasma volume expands. Its glucocorticoid activity is trivial at usual doses.",
        "adverse": {
            "common": [
                "Potassium falls.",
                "Blood pressure rises, including when lying down.",
                "Oedema and weight gain may occur.",
                "Headache may occur.",
            ],
            "serious": [
                "Heart failure can occur in susceptible patients.",
                "Severe hypokalaemia can cause arrhythmia.",
                "High doses in SAH can cause pulmonary oedema.",
            ],
        },
        "interactions": [
            "Diuretics, amphotericin and other drugs that waste potassium add to hypokalaemia.",
            "Digoxin becomes toxic if potassium falls.",
            "Enzyme inducers (phenytoin, rifampicin and carbamazepine) raise the dose needed.",
            "It opposes antihypertensives.",
        ],
        "contra": [
            "Do not give it in systemic fungal infection.",
            "Do not give it to a patient with known hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in heart failure and hypertension.",
            "Correct hypokalaemia first.",
            "Assess volume status to tell cerebral salt wasting from SIADH before treating.",
        ],
        "boxed": [],
        "admin": [
            "Give it by mouth once daily, in the morning.",
            "In the ICU it can be crushed and given by nasogastric tube.",
            "Supplement potassium as needed.",
        ],
        "monitor": [
            "Check blood pressure lying and standing.",
            "Check sodium and potassium.",
            "Follow weight and oedema.",
            "In adrenal insufficiency aim for a plasma renin in the upper normal range.",
        ],
        "refs": ["sa_florinef_pi", "bornstein", "d01_cah2018", "aha_sah", "sa_gibbons_noh"],
        "check": ["SAH dose of 0.1 to 0.2 mg once or twice daily is unit practice. The AHA/ASA guideline gives no dose"],
    },
    # ---------------------------------------------------------------- antiseizure medicines
    "levetiracetam": {
        "summary": "Levetiracetam is a broad-spectrum antiseizure medicine with very few drug interactions. The oral and IV doses are the same, so a patient can change from one to the other on any day. It is a standard second-line drug in status epilepticus and is widely used for seizure prophylaxis in neurosurgery and intensive care. Its main drawback is a change in mood or behaviour, which is easily mistaken for the effect of the brain injury.",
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
        "hepatic": [
            "No change is needed in mild to moderate impairment.",
            "In severe impairment the kidneys clear less of it, so choose the dose by creatinine clearance.",
        ],
        "pregnancy": [
            "It is one of the antiseizure medicines with a lower risk of major malformations, according to the 2021 review by the UK Medicines and Healthcare products Regulatory Agency.",
            "Levels fall during pregnancy, most in the third trimester. Check them, raise the dose if needed, and reduce it again after delivery.",
        ],
        "lactation": [
            "It passes into milk, but levels in the infant are low and breastfeeding is generally compatible.",
            "Watch the infant for drowsiness and poor feeding.",
        ],
        "moa": "It binds synaptic vesicle protein 2A (SV2A), which reduces abnormal neurotransmitter release during high-frequency firing. Most of it is excreted unchanged in urine, so it has almost no drug interactions.",
        "adverse": {
            "common": [
                "Drowsiness, dizziness, fatigue and weakness are common in the first weeks.",
                "Irritability, aggression or low mood may appear at any dose.",
                "Headache and symptoms like a common cold also occur.",
            ],
            "serious": [
                "Psychosis and suicidal thoughts or behaviour can develop. Change the drug if they do.",
                "Severe skin reactions (Stevens-Johnson syndrome, toxic epidermal necrolysis and DRESS) are rare.",
                "Anaphylaxis and angioedema have been reported.",
                "Low blood counts are rare.",
                "Diastolic blood pressure may rise in children under 4 years.",
            ],
        },
        "interactions": [
            "It neither induces nor inhibits liver enzymes, so interactions are few.",
            "Alcohol and other sedatives add to the drowsiness.",
            "Clearance of methotrexate may fall, so monitor methotrexate levels.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity to levetiracetam.",
        ],
        "cautions": [
            "A history of depression, psychosis or aggression makes behavioural side effects more likely.",
            "Kidney impairment prolongs its effect, so calculate the creatinine clearance, above all in older patients.",
            "Stop it gradually, because sudden withdrawal can cause seizures.",
        ],
        "boxed": [],
        "admin": [
            "Dilute the IV dose in about 100 mL of sodium chloride 0.9%, Ringer's lactate or glucose 5%.",
            "Give a routine dose over 15 minutes and a loading dose over 10 to 15 minutes.",
            "Routine measurement of levels is not needed.",
        ],
        "monitor": [
            "Ask about mood and behaviour, and ask the family as well.",
            "Check kidney function to choose the dose.",
            "Follow seizure control, with an EEG where needed.",
        ],
        "refs": ["d01_keppra_pi", "esett", "aes2016", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Neurosurgical prophylaxis use is widespread practice but off-label. Duration (often 7 days) follows unit policy"],
    },
    "phenytoin": {
        "summary": "Phenytoin is an older sodium-channel blocker that remains in wide use in India for status epilepticus and for the prevention of early seizures after head injury. Its metabolism saturates within the usual dose range, so a small increase in dose can cause a large rise in level. It is bound to albumin, and in a patient with low albumin the total level looks lower than the active free level. The IV form can cause hypotension, arrhythmia and tissue damage, so the rate and the vein matter as much as the dose.",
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
        "renal": [
            "No routine dose change is needed.",
            "Uraemia and low albumin raise the free fraction, so a normal total level may hide toxicity. Measure the free level.",
        ],
        "hepatic": [
            "Use lower doses and follow free levels.",
            "It is contraindicated after previous liver injury from phenytoin.",
        ],
        "pregnancy": [
            "The risk of malformations is raised. They include cleft lip, heart defects and the fetal hydantoin syndrome, and development may also be affected.",
            "Levels fall in pregnancy, so monitor them. Give the newborn vitamin K.",
        ],
        "lactation": [
            "Small amounts enter milk, and breastfeeding is generally compatible.",
            "Watch the infant for drowsiness and poor feeding.",
        ],
        "moa": "It blocks voltage-gated sodium channels in a use-dependent way, which stops rapid repetitive firing. Its metabolism saturates within the usual range, so a small change in dose can cause a large change in level.",
        "adverse": {
            "common": [
                "Nystagmus, unsteadiness, slurred speech and sedation appear as the level rises.",
                "Overgrowth of the gums, excess hair and coarse facial features come with long use.",
                "Nausea is common.",
                "The infusion can cause pain and phlebitis.",
            ],
            "serious": [
                "Fast infusion can cause hypotension, bradycardia and arrhythmia.",
                "Extravasation can cause purple glove syndrome and tissue necrosis.",
                "Severe skin reactions (Stevens-Johnson syndrome, toxic epidermal necrolysis and DRESS) are more likely with HLA-B*1502 or CYP2C9*3.",
                "Liver injury and blood disorders can occur.",
                "Long use can cause osteomalacia, and folate deficiency with megaloblastic anaemia.",
                "Toxic levels can cause encephalopathy and, paradoxically, seizures.",
            ],
        },
        "interactions": [
            "Phenytoin is a strong enzyme inducer. It lowers levels of dexamethasone, nimodipine, direct oral anticoagulants, hormonal contraceptives, and many chemotherapy and HIV drugs.",
            "Amiodarone, fluconazole, isoniazid, omeprazole and cimetidine raise its level.",
            "Carbamazepine, rifampicin and chronic alcohol use lower it.",
            "Valproate displaces it from albumin, so the free level rises.",
            "The INR on warfarin changes unpredictably.",
            "Continuous tube feeding reduces absorption of the suspension. Stop the feed for a time before and after each dose.",
        ],
        "contra": [
            "Do not give it IV in sinus bradycardia, sinoatrial block, second-degree or third-degree heart block, or Adams-Stokes attacks.",
            "Do not give it to a patient with hypersensitivity to hydantoins or a previous liver injury from phenytoin.",
            "Do not combine it with delavirdine.",
        ],
        "cautions": [
            "In heart disease, hypotension and older age, infuse it slowly.",
            "People of Asian ancestry, including Indians, may carry HLA-B*1502, which raises the risk of severe skin reactions. Test for it where possible.",
            "It can precipitate an attack of porphyria.",
            "It does not work in absence seizures and may make them worse.",
        ],
        "boxed": [
            "A fast IV infusion causes hypotension and arrhythmia. In adults give no faster than 50 mg/min.",
            "In children give no faster than 1 to 3 mg/kg/min or 50 mg/min, whichever is slower, and monitor the ECG.",
        ],
        "admin": [
            "Use a large vein and a large cannula, and flush with sodium chloride 0.9% before and after.",
            "Dilute it only in sodium chloride 0.9%, to at least 5 mg/mL, because it precipitates in glucose. Use an in-line filter of 0.22 to 0.55 micron and finish within 1 to 4 hours.",
            "Do not give it IM. Absorption is erratic and the muscle may necrose.",
            "Take a level 1 to 2 hours after a loading dose, and a trough once the level is steady, at 5 to 7 days.",
        ],
        "monitor": [
            "Watch the ECG and blood pressure throughout an IV loading dose.",
            "Aim for a total level of 10 to 20 mg/L. Aim for a free level of 1 to 2 mg/L when albumin is low, or in kidney failure or critical illness.",
            "Look at the infusion site often.",
            "Check liver function, blood count and skin in the first weeks.",
        ],
        "refs": ["d01_dilantin_inj", "aes2016", "esett", "btf4", "anderson1997", "phenytoin_tdm", "d01_mhra_asm2021", "d01_lactmed", "pi"],
        "check": ["Oral loading schedule and paediatric oral maintenance are from the Dilantin oral label (not fetched for this page)", "The extra 5 to 10 mg/kg top-up rests on status guideline practice"],
    },
    "fosphenytoin": {
        "summary": "Fosphenytoin is a water-soluble prodrug that is converted to phenytoin within about 15 minutes. It can be given faster than phenytoin and injures veins less. The dose is always written in phenytoin sodium equivalents (mg PE). This matters, because confusion between the strength per millilitre and the content of the vial has caused fatal overdoses.",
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
        "renal": [
            "There is no set dose change, but conversion is faster and the free phenytoin fraction rises, so follow free levels.",
            "Each mg PE carries about 0.0037 mmol of phosphate. Consider this load in kidney failure.",
        ],
        "hepatic": [
            "There is no set dose change. The free fraction rises, so follow free phenytoin levels.",
        ],
        "pregnancy": [
            "The risks are those of phenytoin. Malformations are more likely, and levels fall during pregnancy.",
            "Give vitamin K to the mother before delivery and to the newborn.",
        ],
        "lactation": [
            "Phenytoin passes into milk in low amounts and is generally compatible with breastfeeding.",
        ],
        "moa": "Phosphatases split it into phenytoin, with a conversion half-life of about 15 minutes, and phenytoin blocks voltage-gated sodium channels. Its neutral pH and water solubility explain the faster safe rate and the fewer local injuries.",
        "adverse": {
            "common": [
                "Burning, itching or tingling, often in the groin, may occur during the infusion. Slow the rate and it settles.",
                "Nystagmus, dizziness, unsteadiness and drowsiness reflect the level.",
                "Nausea is common.",
            ],
            "serious": [
                "Hypotension and arrhythmia follow a fast infusion, and sometimes occur even at the correct rate.",
                "Severe skin reactions (Stevens-Johnson syndrome, toxic epidermal necrolysis and DRESS) can occur.",
                "Liver injury and blood disorders can occur.",
                "Purple glove syndrome is less frequent than with phenytoin.",
            ],
        },
        "interactions": [
            "Like phenytoin, it is a strong enzyme inducer. It lowers levels of dexamethasone, nimodipine, direct oral anticoagulants and contraceptives.",
            "Valproate displaces phenytoin from albumin and raises the free level.",
            "Amiodarone, fluconazole and isoniazid raise the phenytoin level.",
        ],
        "contra": [
            "Do not give it in sinus bradycardia, sinoatrial block, second-degree or third-degree heart block, or Adams-Stokes attacks.",
            "Do not give it to a patient with hypersensitivity to hydantoins, or a previous liver injury from phenytoin or fosphenytoin.",
            "Do not combine it with delavirdine.",
        ],
        "cautions": [
            "In heart disease and older age, use a slower rate and monitor the ECG.",
            "Consider another drug in carriers of HLA-B*1502 or CYP2C9*3.",
            "Remember its phosphate content when phosphate is restricted.",
        ],
        "boxed": [
            "A fast infusion causes hypotension and arrhythmia. In adults give no faster than 150 mg PE/min.",
            "In children give no faster than 2 mg PE/kg/min or 150 mg PE/min, whichever is slower, and monitor the heart.",
        ],
        "admin": [
            "Prescribe, dispense and give it only in mg PE. The figure 50 mg PE/mL on the vial is its strength, not its total content.",
            "Dilute it in glucose 5% or sodium chloride 0.9% to 1.5 to 25 mg PE/mL.",
            "It can be given IM when the need is not urgent, but not in status epilepticus.",
            "Take a phenytoin level no sooner than 2 hours after an IV dose, or 4 hours after an IM dose.",
        ],
        "monitor": [
            "Watch the ECG, blood pressure and breathing during the infusion and for a while after it.",
            "Measure total and free phenytoin levels.",
            "Watch for a rash, and check liver tests and blood count.",
        ],
        "refs": ["d01_cerebyx_pi", "esett", "aes2016", "ismp_lasa", "d01_lactmed"],
        "check": ["Availability and brands of fosphenytoin in Indian hospitals vary. Confirm local supply"],
    },
    "valproate": {
        "summary": "Valproate is a broad-spectrum antiseizure medicine that works in focal, generalised, absence and myoclonic seizures, and is also used to prevent migraine and in bipolar disorder. It is an effective second-line drug in status epilepticus and can be loaded in 10 minutes. It is also a major teratogen, and can cause liver failure, pancreatitis and a high ammonia with a normal liver. Avoid it in women who could become pregnant whenever another drug will do.",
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
        "renal": [
            "No routine dose change is needed.",
            "The free fraction rises, so the total level underestimates exposure. Judge by the clinical effect.",
        ],
        "hepatic": [
            "It is contraindicated in liver disease or significant liver dysfunction.",
        ],
        "pregnancy": [
            "Avoid it in pregnancy. It carries about a 10% risk of major malformations, neural tube defects among them, and a 30 to 40% risk of neurodevelopmental disorders.",
            "In the UK and EU it is not for girls or women who could become pregnant outside a pregnancy prevention programme.",
            "Since 2024 the UK requires two specialists to agree before it is started in anyone under 55 years.",
            "India has no national programme, so counsel your patients in the same way.",
        ],
        "lactation": [
            "Levels in milk are low (1 to 10% of the mother's), and it is generally compatible with breastfeeding.",
            "Watch the infant for jaundice, bruising or bleeding.",
        ],
        "moa": "It has several actions. It blocks sodium and T-type calcium channels and raises brain GABA, which explains why it works across focal, generalised, absence and myoclonic seizures.",
        "adverse": {
            "common": [
                "Tremor and drowsiness are common and related to the dose.",
                "Nausea and indigestion improve when it is taken with food.",
                "Weight gain, polycystic ovaries and menstrual change may occur.",
                "Hair may become thin.",
            ],
            "serious": [
                "Fatal liver failure occurs mostly in the first 6 months. The risk is highest under 2 years and with POLG disease.",
                "Haemorrhagic pancreatitis presents with abdominal pain and vomiting.",
                "Encephalopathy with a high ammonia can occur even when liver tests are normal.",
                "Low platelets and impaired platelet function are related to the dose.",
                "Hypothermia and DRESS have been reported.",
                "Exposure in pregnancy causes malformations and lasting neurodevelopmental disorders.",
            ],
        },
        "interactions": [
            "Carbapenems such as meropenem and imipenem make the valproate level fall sharply within a day. Avoid the combination, because a larger dose does not overcome it.",
            "Valproate roughly doubles the level of lamotrigine. Follow the lamotrigine schedule for patients on valproate.",
            "It raises phenobarbital levels, displaces phenytoin from albumin and raises its free fraction.",
            "With topiramate it can cause a high ammonia and hypothermia.",
            "Aspirin raises free valproate, and enzyme inducers lower the total level.",
        ],
        "contra": [
            "Do not give it in liver disease or significant liver dysfunction.",
            "Do not give it in mitochondrial disease related to POLG, or to a child under 2 years who may have it.",
            "Do not give it in urea cycle disorders.",
            "In the UK and the European Union it is not used in pregnancy, or in women who could become pregnant outside a pregnancy prevention programme.",
        ],
        "cautions": [
            "Before neurosurgery, check the platelet count and consider a test of platelet function.",
            "In a metabolic disorder, or an encephalopathy that is not explained, check ammonia.",
            "In older patients start with a low dose and increase it slowly.",
        ],
        "boxed": [
            "Liver toxicity is sometimes fatal. The risk is highest in children under 2 and in mitochondrial disease.",
            "It harms the fetus. It causes neural tube defects and other malformations, and lowers IQ.",
            "Pancreatitis can occur, and is sometimes haemorrhagic and fatal.",
        ],
        "admin": [
            "Dilute the IV dose in at least 50 mL of sodium chloride 0.9%, glucose 5% or Ringer's lactate.",
            "Give a routine IV dose over 60 minutes, and a loading dose for status epilepticus over about 10 minutes.",
            "Do not crush enteric-coated or extended-release tablets.",
            "Start folic acid in any woman who may become pregnant.",
        ],
        "monitor": [
            "Check liver function before starting and often during the first 6 months.",
            "Check the platelet count.",
            "Measure ammonia in a patient who becomes drowsy or confused, or who vomits.",
            "Measure the total level when toxicity or poor control is suspected. The usual range is about 50 to 100 mg/L.",
            "Review pregnancy status and contraception at each visit.",
        ],
        "refs": ["d01_depakene_pi", "esett", "aes2016", "valproate_reg", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Rapid IV loading over 10 minutes follows ESETT and status guidelines, not the IV label", "Migraine dose is from the divalproex extended-release label, not fetched for this page"],
    },
    "lacosamide": {
        "summary": "Lacosamide is a sodium-channel antiseizure medicine with few interactions, given at the same dose by mouth and IV. It is used for focal epilepsy and, off-label, in status epilepticus that has not responded to the usual second-line drugs. It lengthens the PR interval, so look at an ECG before you load it.",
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
        "renal": [
            "No change is needed in mild to moderate impairment.",
            "CrCl below 30 mL/min or end-stage disease: reduce the maximum dose by 25% (about 300 mg/day)",
            "Haemodialysis removes it, so consider a supplement of up to 50% after a 4-hour session.",
        ],
        "hepatic": [
            "In mild to moderate impairment reduce the maximum dose by 25% and monitor.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Human data are too limited to judge the risk, so use the lowest effective dose.",
            "Prefer an antiseizure medicine with more pregnancy data where possible.",
        ],
        "lactation": [
            "It passes into milk. Watch the infant for drowsiness.",
        ],
        "moa": "It enhances slow inactivation of voltage-gated sodium channels, which steadies overexcited membranes without blocking normal firing. It binds little to protein and has few interactions.",
        "adverse": {
            "common": [
                "Dizziness, double vision, unsteadiness, headache and drowsiness are common.",
                "Nausea, vomiting, tremor and blurred vision also occur.",
            ],
            "serious": [
                "Heart block, bradycardia and, rarely, ventricular arrhythmia can occur.",
                "Atrial fibrillation or flutter may develop in susceptible patients.",
                "DRESS has been reported.",
                "As with all antiseizure medicines, suicidal thoughts are possible.",
            ],
        },
        "interactions": [
            "Other drugs that prolong the PR interval add to the risk of heart block. They include beta blockers, calcium-channel blockers, carbamazepine, lamotrigine and pregabalin.",
            "Strong inhibitors of CYP3A4 or CYP2C9 raise its level when the kidneys or liver are impaired.",
            "Enzyme inducers lower its level by about 15 to 30%.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity.",
            "Avoid it in second-degree or third-degree heart block without a pacemaker.",
        ],
        "cautions": [
            "Take care in conduction disease, severe heart disease and sodium channel disorders such as Brugada syndrome.",
            "Older patients may fall because of dizziness.",
            "The maximum dose is lower in kidney and liver impairment.",
        ],
        "boxed": [],
        "admin": [
            "Infuse it over 30 to 60 minutes. An adult may have it over 15 minutes when the need is urgent.",
            "It may be given undiluted, or in sodium chloride 0.9%, glucose 5% or Ringer's lactate.",
            "Record an ECG before and after loading in a patient with heart disease, or one who takes other drugs that prolong the PR interval.",
        ],
        "monitor": [
            "Follow the PR interval in patients at cardiac risk.",
            "Ask about dizziness, falls and mood.",
        ],
        "refs": ["d01_vimpat_pi", "ncs_se", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Status epilepticus doses are off-label, from observational data and guideline reviews"],
    },
    "phenobarbital": {
        "summary": "Phenobarbital is a barbiturate and one of the oldest antiseizure medicines. The World Health Organization recommends it as the first drug for seizures in newborns. In adults it is a second-line or third-line drug in status epilepticus, and a cheap long-term treatment that is still widely used in India. It sedates, depresses breathing and lasts for days, so be ready to ventilate the patient when you load it after a benzodiazepine.",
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
        "renal": [
            "About a quarter is excreted unchanged, so reduce the dose and lengthen the interval in severe impairment.",
            "The UK label contraindicates it in severe kidney impairment.",
            "Haemodialysis removes it.",
        ],
        "hepatic": [
            "Reduce the dose in liver impairment. Avoid it in severe disease or hepatic encephalopathy.",
        ],
        "pregnancy": [
            "The risk of malformations is higher (about 6 to 7%, rising with the dose), and it may affect neurodevelopment.",
            "The newborn can have withdrawal and bleeding. Give vitamin K to the mother and the newborn.",
            "Women who could become pregnant need effective contraception, continued for 2 months after stopping, according to the UK label.",
        ],
        "lactation": [
            "It passes into milk and can sedate the infant. The UK label advises against breastfeeding.",
            "If it is used, watch the infant for drowsiness and poor feeding.",
        ],
        "moa": "It is a barbiturate that keeps the GABA-A chloride channel open for longer and, at high doses, opens it directly. It also reduces excitation by glutamate. Its half-life is very long, about 80 to 120 hours in adults.",
        "adverse": {
            "common": [
                "Sedation, unsteadiness and slowed thinking are common.",
                "Children may instead become hyperactive and irritable.",
                "Adults may become depressed.",
            ],
            "serious": [
                "Respiratory depression and apnoea can occur, above all after a benzodiazepine.",
                "IV loading can cause hypotension.",
                "Severe skin reactions (Stevens-Johnson syndrome, toxic epidermal necrolysis and DRESS) can occur.",
                "Sudden withdrawal can cause seizures, because dependence develops.",
                "Long use can cause osteomalacia.",
                "It can harm the fetus.",
            ],
        },
        "interactions": [
            "It is a strong enzyme inducer. It lowers levels of warfarin, direct oral anticoagulants, corticosteroids, hormonal contraceptives, and many antiseizure and HIV drugs.",
            "Valproate raises its level, and the two together can raise ammonia.",
            "Benzodiazepines, opioids and alcohol add to the respiratory depression.",
            "Primidone is converted to phenobarbital, so do not combine them without checking levels.",
        ],
        "contra": [
            "Do not give it in acute intermittent porphyria.",
            "Do not give it in severe respiratory depression unless the patient is ventilated.",
            "Do not give it to a patient with hypersensitivity to barbiturates.",
            "The UK label also contraindicates it in severe liver or kidney impairment.",
        ],
        "cautions": [
            "Older patients may become confused and fall.",
            "Take care in depression and substance misuse.",
            "Breathing is depressed further when an opioid is also given.",
        ],
        "boxed": [
            "The US neonatal product warns of profound sedation and respiratory depression with opioids, withdrawal reactions after long use, abuse and dependence.",
        ],
        "admin": [
            "Give it slowly into a large vein. The solution is strongly alkaline and damages tissue if it leaks.",
            "Dilute the 200 mg/mL ampoules before IV use, as the product states.",
            "Never inject it into an artery.",
            "Reduce it slowly when you stop treatment.",
        ],
        "monitor": [
            "Watch the airway, breathing, oxygen saturation and blood pressure during loading.",
            "Record the level of sedation.",
            "Measure a level when needed. The usual range is about 15 to 40 mg/L.",
            "Check liver tests and blood count during long use.",
        ],
        "refs": ["d01_sezaby_pi", "d01_phenobarb_uk", "d01_who_neonatal", "aes2016", "ncs_se", "d01_mhra_asm2021", "d01_lactmed"],
        "check": ["Adult oral maintenance of 60 to 180 mg/day rests on general teaching. The UK elixir label gives 60 to 200 mg/day", "Paediatric status maximum of 1000 mg and dilution of Indian 200 mg/mL ampoules: confirm with the local product", "Neonatal maintenance practice in India often uses 3 to 5 mg/kg/day, per WHO 2011"],
    },
    "carbamazepine": {
        "summary": "Carbamazepine is a sodium-channel antiseizure medicine and the first-line drug for trigeminal neuralgia. HLA-B*1502, which is common in parts of India, raises the risk of Stevens-Johnson syndrome (SJS) and toxic epidermal necrolysis (TEN). It also induces liver enzymes and can lower sodium.",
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
        "renal": [
            "There is no set dose change. Use it with care in severe impairment.",
        ],
        "hepatic": [
            "Use lower doses with caution, and avoid it in active or severe liver disease.",
            "Stop it if liver injury develops.",
        ],
        "pregnancy": [
            "The risk of malformations rises with the dose, especially of neural tube defects (about 1%).",
            "Give folic acid before conception, and consider checking levels during pregnancy.",
        ],
        "lactation": [
            "It passes into milk, but is generally compatible with breastfeeding.",
            "Watch the infant for drowsiness, poor feeding, jaundice or rash.",
        ],
        "moa": "It blocks voltage-gated sodium channels in a use-dependent way, which limits repetitive firing. Over 3 to 5 weeks it induces its own metabolism (autoinduction) and that of many other drugs.",
        "adverse": {
            "common": [
                "Dizziness, double vision, ataxia and drowsiness are common.",
                "Nausea and vomiting may occur.",
                "The white cell count and sodium often fall slightly.",
            ],
            "serious": [
                "SJS and TEN are linked to HLA-B*1502, and DRESS to HLA-A*3101.",
                "Aplastic anaemia and agranulocytosis can occur.",
                "Severe hyponatraemia can develop through SIADH.",
                "It can cause hepatitis.",
                "AV block and bradycardia can occur.",
                "It can worsen absence and myoclonic seizures.",
            ],
        },
        "interactions": [
            "It lowers the levels of many drugs, including warfarin, DOACs, dexamethasone, hormonal contraceptives, nimodipine, lamotrigine, valproate and many chemotherapy drugs.",
            "CYP3A4 inhibitors raise its level and cause toxicity. They include clarithromycin, erythromycin, fluconazole, diltiazem, verapamil and isoniazid.",
            "Phenytoin, phenobarbital and rifampicin lower the carbamazepine level.",
            "Valproate and brivaracetam raise its epoxide metabolite.",
            "Diuretics and SSRIs make hyponatraemia more likely.",
            "Do not combine it with MAO inhibitors or nefazodone.",
        ],
        "contra": [
            "Do not give it to a patient with a history of bone marrow depression.",
            "Do not give it after hypersensitivity to carbamazepine or a tricyclic compound.",
            "Do not give it within 14 days of an MAO inhibitor, or with nefazodone.",
            "Do not give it to HLA-B*1502 carriers unless the benefit clearly outweighs the risk.",
            "Do not give it in atrioventricular block.",
        ],
        "cautions": [
            "Test for HLA-B*1502 before starting where possible in patients of Asian ancestry, which includes Indian patients.",
            "Older patients and those on diuretics are more likely to develop hyponatraemia.",
            "It may worsen mixed seizure types that include absences.",
            "Take care in porphyria.",
        ],
        "boxed": [
            "Serious skin reactions (SJS and TEN) are strongly linked to HLA-B*1502. Screen patients with at-risk ancestry before starting.",
            "Aplastic anaemia and agranulocytosis can occur. Check blood counts before and during treatment.",
        ],
        "admin": [
            "Give it with food, and have extended-release tablets swallowed whole.",
            "The suspension gives higher peaks, so start lower and give it more often.",
            "Do not give the suspension with other liquid medicines down the same tube. Flush the tube well.",
            "Stop it at the first rash unless the rash is clearly unrelated.",
        ],
        "monitor": [
            "Test for HLA-B*1502 before starting in patients of Asian ancestry.",
            "Check the full blood count and liver tests at baseline and from time to time after that.",
            "Check sodium, especially in older patients.",
            "Measure the level when you suspect toxicity, poor control or an interaction. The usual range is 4 to 12 mg/L.",
        ],
        "refs": ["sa_tegretol_pi", "sa_ean_tn", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Tegretol label as previously summarised in this app. The label was not read again for this page"],
    },
    "oxcarbazepine": {
        "summary": "Oxcarbazepine is a close relative of carbamazepine. It is used for focal epilepsy and, off-label, for trigeminal neuralgia. It has fewer interactions and less effect on the marrow than carbamazepine, but lowers sodium more often.",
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
        "hepatic": [
            "No change is needed in mild to moderate impairment.",
            "It has not been studied in severe impairment, so use it with caution.",
        ],
        "pregnancy": [
            "Data suggest a lower risk of malformation than with carbamazepine, but fewer exposures are recorded.",
            "The level of the active metabolite falls in pregnancy, so monitor it.",
        ],
        "lactation": [
            "It passes into milk. Watch the infant for drowsiness and poor feeding.",
        ],
        "moa": "It is a prodrug that is quickly reduced to its active metabolite (MHD), which blocks voltage-gated sodium channels. It avoids the epoxide pathway and induces enzymes less than carbamazepine does.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness, double vision, ataxia and headache are common.",
                "Nausea and vomiting may occur.",
                "Patients may feel tired.",
            ],
            "serious": [
                "Hyponatraemia is more common than with carbamazepine. Sodium falls below 125 mmol/L in about 2.5%.",
                "SJS and TEN can occur, and the risk is higher with HLA-B*1502.",
                "DRESS and multi-organ hypersensitivity can occur.",
                "Agranulocytosis and pancytopenia are rare.",
                "Anaphylaxis and angioedema can occur.",
            ],
        },
        "interactions": [
            "Hormonal contraceptives become less effective. Add a non-hormonal method or change to one.",
            "Carbamazepine, phenytoin and phenobarbital lower the MHD level.",
            "Above 1200 mg/day it can raise the phenytoin level by up to about 40%.",
            "Diuretics, desmopressin and SSRIs make hyponatraemia more likely.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to oxcarbazepine or eslicarbazepine.",
        ],
        "cautions": [
            "About a quarter to a third of patients who reacted to carbamazepine also react to oxcarbazepine.",
            "Consider testing for HLA-B*1502 in patients of Asian ancestry, which includes Indian patients.",
            "Take care in older patients and in those on drugs that lower sodium.",
        ],
        "boxed": [],
        "admin": [
            "Give it by mouth twice daily, with or without food.",
            "Tablets and suspension are interchangeable at the same dose.",
            "Withdraw it gradually.",
        ],
        "monitor": [
            "Check sodium during maintenance, and more closely in older patients and with other drugs that lower it.",
            "Look for a rash in the first months.",
            "Check kidney function to choose the dose.",
        ],
        "refs": ["sa_trileptal_pi", "sa_ean_tn", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Trileptal label as previously summarised. The label was not read again for this page"],
    },
    "lamotrigine": {
        "summary": "Lamotrigine is a broad-spectrum antiseizure medicine and mood stabiliser, and one of the preferred options in pregnancy. It must be started slowly, because a fast rise in dose raises the risk of a serious rash, and so does valproate.",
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
        "renal": [
            "The starting doses are the same. A lower maintenance dose may be enough in significant impairment.",
            "An inactive metabolite accumulates, and dialysis removes little of it.",
        ],
        "hepatic": [
            "In moderate or severe impairment without ascites, reduce all doses by about 25%.",
            "With ascites, reduce them by about 50%.",
        ],
        "pregnancy": [
            "It is one of the lower-risk antiseizure medicines for major malformations, according to the UK review of 2021.",
            "Clearance rises steeply in pregnancy, so check levels each trimester and reduce the dose after delivery.",
        ],
        "lactation": [
            "It passes into milk, and infant levels can reach a third or more of the mother's.",
            "Breastfeeding generally continues. Watch the infant for rash, apnoea, drowsiness and poor feeding.",
        ],
        "moa": "It blocks voltage-gated sodium channels and reduces glutamate release. It is cleared by glucuronidation, which valproate inhibits and which enzyme inducers and oestrogens speed up.",
        "adverse": {
            "common": [
                "Dizziness, double vision, ataxia and headache are common.",
                "Nausea may occur.",
                "Some patients sleep badly.",
                "A benign rash appears in about 10%.",
            ],
            "serious": [
                "SJS and TEN occur in about 0.1 to 0.3% of adults, and more often in children.",
                "DRESS and haemophagocytic lymphohistiocytosis (HLH) can occur.",
                "It can cause aseptic meningitis.",
                "Conduction can slow, and arrhythmia can occur in structural or ischaemic heart disease.",
                "Blood counts may fall.",
            ],
        },
        "interactions": [
            "Valproate more than doubles its level, so use the valproate schedule.",
            "Carbamazepine, phenytoin, phenobarbital, primidone and rifampicin lower its level by about 40 to 50%.",
            "Contraceptives that contain oestrogen halve its level, and it rises again in the pill-free week.",
            "Pregnancy lowers its level.",
            "Its dose must change whenever valproate or an enzyme inducer is added or stopped.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to lamotrigine, including a previous lamotrigine rash.",
        ],
        "cautions": [
            "Take care after a rash from another antiseizure medicine.",
            "Record an ECG first in structural or ischaemic heart disease.",
            "It may worsen myoclonus in myoclonic epilepsy.",
        ],
        "boxed": [
            "Serious and sometimes fatal rashes, including SJS and TEN, usually appear within 2 to 8 weeks. Valproate, a high starting dose and faster titration raise the risk.",
        ],
        "admin": [
            "Follow the titration exactly, and give starter packs where they are available.",
            "After a gap of more than 5 half-lives (about 5 days), restart the titration. Do not go back to the old dose.",
            "Dispersible tablets can be dispersed in water or chewed.",
            "Stop it at the first rash unless the rash is clearly not caused by the drug.",
        ],
        "monitor": [
            "Look for rash, fever and swollen lymph nodes in the first 2 months.",
            "Check levels in pregnancy, and when contraceptives or interacting drugs change.",
            "Record an ECG in heart disease.",
        ],
        "refs": ["sa_lamictal_pi", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric schedules are from the Lamictal label as previously summarised. The label was not read again for this page"],
    },
    "topiramate": {
        "summary": "Topiramate is a broad-spectrum antiseizure medicine that also prevents migraine and weakly inhibits carbonic anhydrase. Its use is limited by slowed thinking, acidosis, kidney stones, angle-closure glaucoma and harm to the fetus.",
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
        "renal": [
            "CrCl below 70 mL/min/1.73 m2: use half the usual dose",
            "Haemodialysis removes it fast, so a supplementary dose may be needed.",
        ],
        "hepatic": [
            "Clearance falls, so use it with caution.",
        ],
        "pregnancy": [
            "It is linked to oral clefts, babies who are small for gestational age and a possible 2 to 3 times higher risk of neurodevelopmental disorders.",
            "Since 2024 the UK has a pregnancy prevention programme for it. It must not be used to prevent migraine in pregnancy, or in women who are not using effective contraception.",
        ],
        "lactation": [
            "It passes into milk in moderate amounts. Watch the infant for diarrhoea, drowsiness and poor weight gain.",
        ],
        "moa": "It blocks sodium channels, enhances GABA-A activity, blocks AMPA and kainate glutamate receptors and weakly inhibits carbonic anhydrase. Most of it is excreted unchanged in urine.",
        "adverse": {
            "common": [
                "Thinking slows, words are hard to find and concentration is poor.",
                "Tingling is common.",
                "Appetite and weight fall.",
                "Mood may be low or irritable.",
                "Fizzy drinks taste different.",
            ],
            "serious": [
                "Acute myopia with secondary angle-closure glaucoma can occur, usually in the first month.",
                "Metabolic acidosis can develop.",
                "Kidney stones can form.",
                "Reduced sweating can cause hyperthermia, mainly in children.",
                "Ammonia can rise, especially with valproate.",
                "It harms the fetus.",
            ],
        },
        "interactions": [
            "With valproate it can cause hyperammonaemic encephalopathy and hypothermia.",
            "Hormonal contraceptives are less effective, especially above 200 mg/day.",
            "Acetazolamide, zonisamide and the ketogenic diet add to acidosis and stones.",
            "Phenytoin and carbamazepine lower its level.",
            "Monitor lithium and metformin when topiramate is given at higher doses.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity to it.",
            "In the UK it is contraindicated for migraine prevention in pregnancy, and in women who could become pregnant and are outside the prevention programme.",
        ],
        "cautions": [
            "Take care in a patient who has had kidney stones, metabolic acidosis or angle-closure glaucoma.",
            "Take care in depression.",
            "Keep children well hydrated in hot weather.",
        ],
        "boxed": [],
        "admin": [
            "Give it by mouth twice daily. Swallow tablets whole, or open sprinkle capsules onto soft food.",
            "Raise the dose slowly to limit the effect on thinking.",
            "Encourage a good fluid intake.",
            "Withdraw it gradually.",
        ],
        "monitor": [
            "Check serum bicarbonate at baseline and from time to time.",
            "Ask about thinking and mood.",
            "Follow weight and growth in children.",
            "If the eye becomes painful or vision blurs suddenly, stop it and refer urgently.",
            "Check whether the patient could be pregnant.",
        ],
        "refs": ["sa_topamax_pi", "sa_mhra_topiramate", "d01_mhra_asm2021", "d01_lactmed", "ismp_lasa"],
        "check": ["Paediatric doses are from the Topamax label as previously summarised. The label was not read again for this page"],
    },
    "clobazam": {
        "summary": "Clobazam is a 1,5-benzodiazepine used as add-on treatment for epilepsy, including Lennox-Gastaut syndrome, and in short courses around seizure clusters or menstruation. It is widely used in India. Tolerance and dependence limit its long-term benefit.",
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
        "renal": [
            "There is no set dose change. Patients may be more sensitive to it, so start low.",
        ],
        "hepatic": [
            "In mild to moderate impairment start at 5 mg/day and raise the dose slowly.",
            "The UK label contraindicates it in severe impairment.",
        ],
        "pregnancy": [
            "The UK label contraindicates it in the first trimester.",
            "Use late in pregnancy can cause floppy infant syndrome and neonatal withdrawal.",
        ],
        "lactation": [
            "It passes into milk, and the UK label advises against breastfeeding.",
            "If it is continued, watch the infant for sedation and poor feeding.",
        ],
        "moa": "It enhances the action of GABA at GABA-A receptors. As a 1,5-benzodiazepine it is somewhat less sedating than the 1,4-benzodiazepines. Its long-lived active metabolite, N-desmethylclobazam, gives much of the effect.",
        "adverse": {
            "common": [
                "Sleepiness, fatigue, dizziness and ataxia are common.",
                "Children may become irritable or aggressive, and may drool.",
                "Constipation and changes in appetite may occur.",
            ],
            "serious": [
                "Breathing can be depressed with opioids or other depressants.",
                "Dependence develops, and stopping suddenly can cause withdrawal seizures.",
                "Tolerance to its antiseizure effect builds over months.",
                "SJS and TEN occur rarely.",
                "Suicidal thoughts can occur, as with all antiseizure medicines.",
            ],
        },
        "interactions": [
            "With opioids it can cause profound sedation, respiratory depression, coma and death.",
            "Alcohol and other CNS depressants add to the sedation.",
            "CYP2C19 inhibitors such as fluconazole, fluvoxamine and omeprazole raise the active metabolite, so lower the dose.",
            "Hormonal contraceptives metabolised by CYP3A4 may be less effective.",
            "It can raise the levels of drugs cleared by CYP2D6.",
        ],
        "contra": [
            "Do not give it in myasthenia gravis.",
            "Do not give it in severe respiratory insufficiency or sleep apnoea.",
            "Do not give it in severe liver impairment.",
            "The UK label also excludes patients with a history of drug or alcohol dependence, the first trimester of pregnancy, and breastfeeding.",
            "Do not give it to a patient with known hypersensitivity to benzodiazepines.",
        ],
        "cautions": [
            "Start at 5 mg/day in older patients and in CYP2C19 poor metabolisers.",
            "Take care in respiratory disease and in depression.",
        ],
        "boxed": [
            "With opioids it can cause profound sedation, respiratory depression, coma and death.",
            "It can lead to abuse, misuse and addiction. Dependence develops, and stopping suddenly causes withdrawal reactions.",
        ],
        "admin": [
            "Give it by mouth. The tablets can be crushed into soft food.",
            "Give a single daily dose at night.",
            "Taper it gradually after long use.",
        ],
        "monitor": [
            "Watch sedation and breathing, especially with opioids.",
            "Ask about mood and behaviour.",
            "Look for loss of effect over time.",
            "Look for signs of misuse.",
        ],
        "refs": ["sa_frisium_smpc", "sa_onfi_pi", "d01_lactmed", "ismp_lasa"],
        "check": ["Cluster and catamenial short-course regimens are local practice, not label doses"],
    },
    "clonazepam": {
        "summary": "Clonazepam is a potent, long-acting benzodiazepine. It is used for myoclonic and other seizures, panic disorder and REM sleep behaviour disorder. Where the injection is available it is also given IV in status epilepticus.",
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
        "renal": [
            "There is no set dose change, but metabolites accumulate, so use it with care.",
        ],
        "hepatic": [
            "It is contraindicated in significant liver disease.",
        ],
        "pregnancy": [
            "Use late in pregnancy can cause floppy infant syndrome and neonatal withdrawal.",
            "Use the lowest effective dose, and do not stop it suddenly.",
        ],
        "lactation": [
            "It passes into milk. Watch the infant for sedation, poor feeding and apnoea.",
        ],
        "moa": "It enhances the action of GABA at GABA-A receptors, so the chloride channel opens more often. Its long half-life (30 to 40 hours) allows dosing once or twice daily.",
        "adverse": {
            "common": [
                "Drowsiness, ataxia, dizziness and poor concentration are common.",
                "Irritability and hyperactivity occur, especially in children.",
                "Saliva and bronchial secretions may increase.",
            ],
            "serious": [
                "Respiratory depression and hypotension can occur with IV use or with opioids.",
                "Tolerance and dependence develop, and stopping can cause withdrawal seizures.",
                "It can increase tonic-clonic seizures in mixed epilepsy.",
                "Depression and suicidal thoughts can occur.",
            ],
        },
        "interactions": [
            "With opioids it can cause profound sedation, respiratory depression, coma and death.",
            "Alcohol and other CNS depressants add to the sedation.",
            "Carbamazepine, phenytoin and phenobarbital lower its level.",
            "CYP3A4 inhibitors may raise its level.",
        ],
        "contra": [
            "Do not give it in significant liver disease.",
            "Do not give it in acute narrow-angle glaucoma.",
            "Do not give it to a patient with hypersensitivity to benzodiazepines.",
        ],
        "cautions": [
            "Take great care in respiratory failure, sleep apnoea and myasthenia gravis.",
            "Older patients are prone to falls and confusion.",
            "Take care in a patient with a history of substance misuse.",
        ],
        "boxed": [
            "With opioids it can cause profound sedation, respiratory depression, coma and death.",
            "It can lead to abuse, misuse and addiction. Dependence develops, and stopping suddenly causes withdrawal reactions.",
        ],
        "admin": [
            "For IV use, mix each 1 mg ampoule with the 1 mL of diluent supplied before injecting it.",
            "For an infusion use at least 85 mL for each 1 mg. Do not use sodium bicarbonate, and avoid PVC sets where possible.",
            "Where the injection is unavailable, use lorazepam, diazepam or midazolam.",
            "Taper it slowly, with a written plan, when stopping.",
        ],
        "monitor": [
            "Watch breathing, oxygen saturation and blood pressure during IV use.",
            "Follow sedation, mood and behaviour.",
            "Look for signs of misuse or dependence.",
        ],
        "refs": ["sa_klonopin_pi", "sa_rivotril_nz", "d01_lactmed", "ismp_lasa"],
        "check": ["REM sleep behaviour disorder dose rests on general teaching", "Paediatric IV 0.5 mg dose is from the Rivotril data sheet as previously summarised"],
    },
    "brivaracetam": {
        "summary": "Brivaracetam is closely related to levetiracetam. It binds the same target more tightly and enters the brain faster. It is used for focal seizures, by mouth or IV at the same dose, and sometimes when levetiracetam has caused behavioural side effects.",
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
        "renal": [
            "No dose change is needed at any stage short of dialysis.",
            "It is not recommended in end-stage kidney disease on dialysis, because there are no data.",
        ],
        "hepatic": [
            "At any stage of liver impairment, start at 25 mg twice daily and give no more than 75 mg twice daily.",
            "Children need lower weight-based starting and maximum doses, as the label sets out.",
        ],
        "pregnancy": [
            "Human data are too limited to judge the risk. Animal studies showed harm only above the exposure reached in patients.",
        ],
        "lactation": [
            "It is present in breast milk and its effects on the infant are unknown, so watch for drowsiness.",
        ],
        "moa": "It binds synaptic vesicle protein 2A (SV2A) with about 15 to 30 times the affinity of levetiracetam, which reduces abnormal neurotransmitter release. It enters the brain within minutes.",
        "adverse": {
            "common": [
                "Sleepiness, sedation, dizziness and fatigue are common.",
                "Nausea and vomiting may occur.",
                "Irritability and anxiety occur, though less often than with levetiracetam.",
            ],
            "serious": [
                "Psychosis, aggression, depression and suicidal thoughts can occur.",
                "Bronchospasm and angioedema have been reported.",
                "Serious skin reactions include Stevens-Johnson syndrome (SJS) and toxic epidermal necrolysis (TEN).",
                "Stopping it suddenly can cause withdrawal seizures.",
            ],
        },
        "interactions": [
            "Rifampicin lowers its level, so double the brivaracetam dose.",
            "It raises carbamazepine-epoxide. Reduce carbamazepine if the patient tolerates it poorly.",
            "It can raise the phenytoin level, so check it.",
            "Giving it together with levetiracetam adds no benefit.",
            "Alcohol and other CNS depressants add to the drowsiness.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to brivaracetam, which has caused bronchospasm and angioedema.",
        ],
        "cautions": [
            "Take care in a patient with a history of psychiatric illness.",
            "Advise against driving or using machinery until its effects are known.",
            "Withdraw it gradually.",
        ],
        "boxed": [],
        "admin": [
            "Oral and IV doses are the same. Give the IV dose over 2 to 15 minutes.",
            "It can be given IV undiluted, or in sodium chloride 0.9%, glucose 5% or Ringer's lactate.",
            "Most patients can change to it directly from levetiracetam.",
        ],
        "monitor": [
            "Ask about mood and behaviour.",
            "Look for sedation.",
            "Check the phenytoin level when the two are combined.",
        ],
        "refs": ["sa_briviact_pi", "sa_orlandi_brv", "d01_lactmed", "ismp_lasa"],
        "check": ["Direct switch from levetiracetam rests on trial and practice reports, not the label dose section"],
    },
    "ethosuximide": {
        "summary": "Ethosuximide is a first-line choice for childhood absence epilepsy. It treats absences only, so tonic-clonic seizures need another drug.",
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
        "renal": [
            "There is no set dose change. Use it with caution.",
        ],
        "hepatic": [
            "There is no set dose change. Use it with caution and check liver tests.",
        ],
        "pregnancy": [
            "It crosses the placenta, and human data are limited.",
            "Do not stop it suddenly in pregnancy.",
        ],
        "lactation": [
            "It passes into milk in high amounts, and infant levels come close to the mother's.",
            "Watch the infant for sedation, poor feeding and irritability.",
        ],
        "moa": "It blocks low-threshold T-type calcium currents in thalamic neurones, which drive the 3 Hz spike-wave discharges of absence seizures.",
        "adverse": {
            "common": [
                "Nausea, vomiting, abdominal pain and loss of appetite are common.",
                "Drowsiness, dizziness, headache and hiccups may occur.",
                "The child may become irritable.",
            ],
            "serious": [
                "Agranulocytosis, aplastic anaemia and pancytopenia can occur.",
                "It can cause drug-induced lupus.",
                "Psychosis and depression can occur.",
                "SJS and DRESS have been reported.",
                "Used alone in mixed epilepsy, it may increase tonic-clonic seizures.",
            ],
        },
        "interactions": [
            "Valproate can raise or lower its level.",
            "It may raise the phenytoin level.",
            "Carbamazepine, phenytoin and phenobarbital lower its level.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to a succinimide.",
            "Do not give it in porphyria.",
            "Do not give it in soya allergy if the capsules contain soya oil.",
        ],
        "cautions": [
            "In mixed seizure types add a drug that covers tonic-clonic seizures.",
            "Take care in liver or kidney disease.",
        ],
        "boxed": [],
        "admin": [
            "Give it with food to reduce stomach upset.",
            "Dividing the dose into two reduces side effects.",
            "Reduce or stop it if leucocytes fall below 3500/mm3 or granulocytes below 25%.",
        ],
        "monitor": [
            "Check the full blood count monthly at first, then less often.",
            "Check liver tests and urine from time to time.",
            "Use a level of 40 to 100 mg/L as a guide.",
            "Ask about mood.",
        ],
        "refs": ["d01_zarontin_pi", "r3n_emeside", "r3n_nice_ng217", "d01_lactmed"],
        "check": ["Ethosuximide supply in India is limited. Confirm local availability"],
    },
    "zonisamide": {
        "summary": "Zonisamide is a sulfonamide antiseizure medicine for focal seizures, used alone or as add-on. Its long half-life (about 60 hours) allows once-daily dosing.",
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
        "renal": [
            "Raise the dose more slowly and use it with caution.",
            "Stop it in acute kidney failure or if creatinine keeps rising.",
            "The US label advises against its use when GFR is below 50 mL/min.",
        ],
        "hepatic": [
            "In mild to moderate impairment raise the dose more slowly.",
            "It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Registry data show more babies with low birth weight, preterm birth and small size for age.",
            "Use effective contraception during treatment and for 1 month after stopping.",
        ],
        "lactation": [
            "It passes into milk at levels near the mother's. The EU label advises no breastfeeding until 1 month after stopping.",
        ],
        "moa": "It blocks voltage-gated sodium channels and T-type calcium channels, and weakly inhibits carbonic anhydrase. CYP3A4 metabolises it, so enzyme inducers shorten its half-life.",
        "adverse": {
            "common": [
                "Sleepiness, dizziness, poor concentration and ataxia are common.",
                "Appetite and weight may fall.",
                "Mood may be low or irritable.",
                "Nausea may occur.",
            ],
            "serious": [
                "Kidney stones can form.",
                "Metabolic acidosis can develop.",
                "Reduced sweating can lead to heat stroke, mainly in children.",
                "SJS, TEN and DRESS can occur.",
                "Blood counts may fall.",
                "Acute myopia and angle-closure glaucoma can occur.",
                "Pancreatitis, rhabdomyolysis and suicidal thoughts have been reported.",
            ],
        },
        "interactions": [
            "Phenytoin, carbamazepine, phenobarbital and rifampicin roughly halve its exposure.",
            "Topiramate and acetazolamide add to acidosis and stones.",
            "Anticholinergic drugs add to the risk of heat stroke.",
            "Avoid other drugs that promote stones.",
        ],
        "contra": [
            "Do not give it after hypersensitivity to zonisamide or a sulfonamide.",
            "Do not give it in peanut or soya allergy, because the capsules contain soya oil.",
        ],
        "cautions": [
            "Take care in a patient with a history of kidney stones or acidosis.",
            "Underweight children may lose more weight.",
            "Children are at risk in hot weather and during exercise.",
        ],
        "boxed": [],
        "admin": [
            "Give it by mouth once or twice daily, with or without food.",
            "Encourage fluids to reduce the risk of stones.",
            "Reduce it by about 100 mg each week when stopping.",
        ],
        "monitor": [
            "Check bicarbonate, especially in children.",
            "Follow weight and growth.",
            "Check kidney function.",
            "Look for a rash, and ask about mood.",
        ],
        "refs": ["r3n_zonegran", "d01_zonegran_epar", "d01_lactmed"],
        "check": ["Paediatric schedule table in the EU label was hard to read. Confirm against the current SmPC", "US kidney threshold (GFR below 50) is from general labelling knowledge, not fetched"],
    },
    "perampanel": {
        "summary": "Perampanel is taken once daily at bedtime as add-on treatment for focal and generalised tonic-clonic seizures. It blocks AMPA glutamate receptors. It can cause aggression and hostility as the dose rises, which carries a boxed warning in the US.",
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
        "renal": [
            "No change is needed in mild impairment.",
            "In moderate impairment monitor closely and raise the dose slowly.",
            "It is not recommended in severe impairment or on haemodialysis.",
        ],
        "hepatic": [
            "In mild impairment the maximum is 6 mg/day (US) or 8 mg/day (UK). In moderate impairment it is 4 mg/day (US) or 8 mg/day (UK).",
            "Raise the dose no faster than every 2 weeks. It is not recommended in severe impairment.",
        ],
        "pregnancy": [
            "Human data are too limited to judge the risk.",
            "It can lower levonorgestrel levels, so use a non-hormonal method as well.",
        ],
        "lactation": [
            "There are no human data, but it is present in animal milk. Weigh the benefits, and watch the infant for sedation.",
        ],
        "moa": "It blocks AMPA-type glutamate receptors without competing with glutamate, which reduces fast excitatory transmission. Its very long half-life (about 105 hours) is shortened by enzyme inducers.",
        "adverse": {
            "common": [
                "Dizziness, sleepiness, ataxia, unsteady gait and fatigue are common.",
                "Patients may become irritable.",
                "Weight may increase.",
                "Falls may occur.",
            ],
            "serious": [
                "Aggression, hostility, anger and homicidal thoughts can occur, more often at higher doses.",
                "Suicidal thoughts can occur.",
                "Falls can cause injury, especially in older patients.",
                "DRESS and SJS have been reported.",
                "It can be abused, and is a controlled drug in the US.",
            ],
        },
        "interactions": [
            "Enzyme inducers lower its level. Carbamazepine does so about 3-fold, and phenytoin and oxcarbazepine about 2-fold.",
            "Rifampicin and St John's wort also lower its level.",
            "At 12 mg/day it lowers levonorgestrel by about 40%. Add a barrier method during use and for 1 month after.",
            "Alcohol worsens mood, anger and impairment.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity to it.",
        ],
        "cautions": [
            "Take care in a patient with a psychiatric history or a history of aggression.",
            "Older patients are prone to falls.",
            "Take care in a patient with a history of substance misuse.",
        ],
        "boxed": [
            "The US label warns of serious psychiatric and behavioural reactions, including aggression, hostility and homicidal thoughts. Reduce or stop it if they occur.",
        ],
        "admin": [
            "Give it once daily at bedtime.",
            "Shake the suspension, and measure it with the oral syringe supplied.",
            "Warn the patient and family about changes in mood and behaviour before starting.",
        ],
        "monitor": [
            "Ask about mood and behaviour, and ask carers too, especially during titration.",
            "Assess the risk of falls.",
            "Follow weight.",
        ],
        "refs": ["d01_fycompa_pi", "r3n_perampanel", "d01_lactmed"],
        "check": ["UK weight-based paediatric doses under 30 kg were not re-checked for this page"],
    },
    "vigabatrin": {
        "summary": "Vigabatrin is the first-line drug for infantile spasms, especially in tuberous sclerosis, and a last-resort add-on for refractory focal seizures. It permanently inhibits GABA transaminase. It causes permanent loss of visual field in about a third of patients.",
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
        "renal": [
            "CrCl over 50 to 80 mL/min: reduce dose by 25%",
            "CrCl over 30 to 50: reduce by 50%",
            "CrCl over 10 to 30: reduce by 75%",
            "There are no data for infants with kidney impairment.",
        ],
        "hepatic": [
            "No dose change is needed, because the liver does not metabolise it.",
            "It makes ALT and AST read falsely low.",
        ],
        "pregnancy": [
            "Animal studies showed harm, and human data are limited.",
            "Use it only if the benefit clearly justifies the risk.",
        ],
        "lactation": [
            "It passes into milk. Decide between stopping the drug and stopping breastfeeding.",
        ],
        "moa": "It irreversibly inhibits GABA transaminase, the enzyme that breaks down GABA, so brain GABA rises. The effect lasts days despite a short half-life, because new enzyme must be made.",
        "adverse": {
            "common": [
                "Sedation, fatigue and dizziness are common.",
                "Weight may increase.",
                "Irritability, agitation and depression may occur.",
                "Adults may develop peripheral oedema.",
            ],
            "serious": [
                "About one third of patients lose peripheral vision permanently. Rarely, retinal damage reduces acuity.",
                "Infants can show MRI signal changes and intramyelinic oedema.",
                "Encephalopathy can appear soon after starting.",
                "Psychosis and suicidal thoughts can occur.",
                "Myoclonic seizures may appear or worsen.",
                "Anaemia and peripheral neuropathy can occur.",
            ],
        },
        "interactions": [
            "Phenytoin levels fall by about 16 to 33%, which is usually not significant.",
            "Clonazepam adds to the sedation.",
            "Avoid other drugs that are toxic to the retina.",
        ],
        "contra": [
            "Do not give it to a patient with known hypersensitivity to it.",
            "Avoid it in a patient who already has a visual field defect.",
        ],
        "cautions": [
            "Take care in a patient with a psychiatric history.",
            "Take care in kidney impairment.",
            "It may worsen absence and myoclonic epilepsy.",
            "Do not start it alone, except for infantile spasms.",
        ],
        "boxed": [
            "It causes permanent loss of vision, including tunnel vision, and no dose is free of this risk. Test vision at baseline and regularly, and use it only when the benefit outweighs the risk. In the US it is supplied through a REMS programme.",
        ],
        "admin": [
            "Give it by mouth once or twice daily, with or without food.",
            "Dissolve the powder in water just before giving it.",
            "Withdraw it gradually over 2 to 4 weeks.",
        ],
        "monitor": [
            "Test visual fields at baseline (within 4 weeks of starting), at least every 3 months, and 3 to 6 months after stopping.",
            "Check visual acuity, and use electroretinography in infants where it is available.",
            "Follow mood and weight.",
            "Judge the seizure response at 3 months.",
        ],
        "refs": ["d01_sabril_pi", "r3n_sabril", "r3n_nice_ng217", "d01_lactmed"],
        "check": ["Visual field testing interval differs: US label at least every 3 months, UK label every 6 months"],
    },
}
