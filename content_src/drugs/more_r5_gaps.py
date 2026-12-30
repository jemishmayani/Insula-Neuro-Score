# -*- coding: utf-8 -*-
"""Round 5 (v0.33): 20 medicines the app's own protocols, exam notes and drug pages name, or that neurology, neurosurgery,
neurocritical care, neurotrauma and neuro anaesthesia use, which had no page.

One entry per drug holds everything: PAGES[id] is the full page (detail/d12.py re-exports it) and the short record used for
lists and search is derived from it below, so the two can never disagree.

Checked on 25 December 2026: the main adult dose of every drug against its US label (DailyMed or Drugs@FDA) or UK SmPC.
Kinetics, interactions, pregnancy and side effects are drafted from the same product information but were not read line by
line; points not confirmed on that date are listed in the page's "check" notes. Pending pharmacist review."""
from monographs import M
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, RESP, IMM, ONC, OBS, SURG, RENAL, EM, PAED

SOURCES = {
    "r5_neupro": "Neupro (rotigotine) transdermal system, US prescribing information, UCB (DailyMed).",
    "r5_rotigotine_uk": "Rotigotine Luye transdermal patch, UK summary of product characteristics (emc).",
    "r5_selegiline": "Selegiline hydrochloride 5 mg capsules and tablets, US prescribing information (DailyMed generic labels; Eldepryl, Drugs@FDA).",
    "r5_aptiom": "Aptiom (eslicarbazepine acetate) tablets, US prescribing information, Sumitomo Pharma America (DailyMed).",
    "r5_nurtec": "Nurtec ODT (rimegepant) orally disintegrating tablets, US prescribing information, Pfizer (Drugs@FDA, 2026).",
    "r5_dhe": "Dihydroergotamine mesylate injection USP 1 mg/mL (D.H.E. 45 and generic products), US prescribing information (Drugs@FDA and DailyMed).",
    "r5_enspryng": "Enspryng (satralizumab) injection, US prescribing information, Genentech (DailyMed, 2026).",
    "r5_cobalin": "Cobalin-H (hydroxocobalamin) 1000 micrograms/mL injection, UK summary of product characteristics (emc).",
    "r5_cyanokit": "Cyanokit (hydroxocobalamin) 5 g for injection, US prescribing information (DailyMed).",
    "r5_provigil": "Provigil (modafinil) tablets, US prescribing information, Teva (DailyMed).",
    "r5_gleostine": "Gleostine (lomustine) capsules, US prescribing information (DailyMed).",
    "r5_voranigo": "Voranigo (vorasidenib) tablets, US prescribing information, Servier (Drugs@FDA, 2025) and UK summary of product characteristics (emc).",
    "r5_indigo": "Mellinghoff IK, van den Bent MJ, Blumenthal DT, et al. Vorasidenib in IDH1- or IDH2-mutant low-grade glioma (INDIGO). N Engl J Med. 2023;389(7):589-601.",
    "r5_argatroban": "Argatroban injection, US prescribing information (Drugs@FDA and DailyMed generic labels).",
    "r5_polymyxin": "Polymyxin B for injection USP 500,000 units, US prescribing information (DailyMed generic labels).",
    "r5_peng": "Penicillin G potassium for injection USP (Pfizerpen and generic products), US prescribing information (DailyMed).",
    "r5_cdc_sti": "Workowski KA, Bachmann LH, Chan PA, et al. Sexually transmitted infections treatment guidelines, 2021. MMWR Recomm Rep. 2021;70(4):1-187.",
    "r5_flucytosine": "Flucytosine capsules USP, US prescribing information (DailyMed generic labels).",
    "r5_phentolamine": "Phentolamine mesylate for injection USP 5 mg, US prescribing information (DailyMed generic labels).",
    "r5_alfentanil": "Alfentanil injection, US prescribing information, Akorn and generic products (Drugs@FDA, 2023).",
    "r5_byfavo": "Byfavo (remimazolam) for injection, US prescribing information (Drugs@FDA, 2023).",
    "r5_aprepitant": "Aprepitant capsules (Emend and generic products), US prescribing information (DailyMed).",
    "r5_levobupi": "Levobupivacaine 5 mg/mL solution for injection or infusion, UK summary of product characteristics (emc).",
    "r5_savaysa": "Savaysa (edoxaban) tablets, US prescribing information, Daiichi Sankyo (DailyMed).",
}


def D(ind, *routes): return {"for": ind, "routes": [{"route": r, "lines": list(lines)} for r, lines in routes]}


# id -> name, class, half-life and other kinetics, protocol pages, full page
META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    page.setdefault("paeds", []); page.setdefault("paeds_note", ""); page.setdefault("cautions", []); page.setdefault("boxed", [])
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


# ------------------------------------------------------------------ neurology
add("rotigotine", "Rotigotine", "Dopamine agonist (transdermal patch)",
    [("Bioavailability", "About 37% through the skin"), ("Protein binding", "About 90%"), ("Metabolism", "Liver, conjugation and several CYP enzymes"), ("Half-life", "5 to 7 h after the patch is removed")],
    ["pd-nbm", "pd-treatment"],
    summary="Rotigotine is a once-daily dopamine agonist patch for Parkinson's disease and restless legs syndrome. Because it needs no swallowing, it is also used when a patient with Parkinson's disease is nil by mouth.",
    adult=[D("Parkinson's disease, early stage", ("Transdermal patch", ["Start 2 mg/24 h once daily", "Increase by 2 mg/24 h each week if needed", "Maximum 6 mg/24 h (US label); 8 mg/24 h (UK label)"])),
           D("Parkinson's disease, advanced stage", ("Transdermal patch", ["Start 4 mg/24 h once daily", "Increase by 2 mg/24 h each week; maximum 8 mg/24 h (US label), or 16 mg/24 h with levodopa (UK practice)"])),
           D("Restless legs syndrome, moderate to severe", ("Transdermal patch", ["Start 1 mg/24 h", "Increase by 1 mg/24 h each week; maximum 3 mg/24 h"])),
           D("Stopping", ("Transdermal patch", ["Parkinson's disease: reduce by no more than 2 mg/24 h, preferably every other day, until stopped"]))],
    paeds_note="It is not established in children.",
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "No dose change is needed in mild or moderate impairment. It has not been studied in severe impairment.",
        ],
    pregnancy=[
            "There are too few human data. Use it only if the benefit outweighs the risk.",
        ], lactation=[
            "It may suppress lactation and is not advised.",
        ],
    moa="It stimulates D3, D2 and D1 dopamine receptors, which replaces some of the lost dopamine signal in the striatum. The patch gives a steady level over 24 hours.",
    adverse={"common": [
                "The skin under the patch may react.",
                "Nausea and vomiting are common.",
                "Sleepiness and dizziness may occur.",
                "The ankles may swell.",
            ],
             "serious": [
                "Sleep can come on suddenly.",
                "Hallucinations and psychosis can occur.",
                "Impulse control disorders can occur.",
                "Blood pressure can fall on standing.",
                "Stopping it suddenly can cause a withdrawal syndrome.",
            ]},
    interactions=[
            "Antipsychotics and metoclopramide oppose its effect.",
            "Alcohol and sedatives add to sleepiness.",
            "With levodopa dyskinesia is more likely, and the levodopa dose may need reducing.",
        ],
    contra=[
            "Do not give it after hypersensitivity to rotigotine or the parts of the patch.",
        ],
    cautions=[
            "It contains sodium metabisulfite, which can cause allergic reactions in people sensitive to sulfite.",
            "In delirium or psychosis it worsens confusion.",
        ],
    admin=[
            "Apply it to clean, dry, intact skin and press for 30 seconds. Rotate sites, and do not reuse one for 14 days.",
            "Remove it before MRI or cardioversion, because the backing contains aluminium and can burn.",
            "Do not cut the patch, and keep heat away from it.",
        ],
    monitor=[
            "Check blood pressure lying and standing.",
            "Ask about sleepiness, hallucinations and compulsive behaviour.",
            "Look at the skin under the patch.",
        ],
    refs=["r5_neupro", "r5_rotigotine_uk"],
    check=["Conversion from levodopa to a patch when nil by mouth uses published calculators, not the label: follow your local Parkinson's protocol"])

add("selegiline", "Selegiline", "Selective MAO-B inhibitor",
    [("Bioavailability", "About 10% (large first-pass effect); higher with the orally disintegrating tablet"), ("Metabolism", "Liver, to desmethylselegiline, levomethamfetamine and levoamfetamine"), ("Duration", "Irreversible inhibition: effect lasts days to weeks after stopping")],
    ["pd-treatment"],
    summary="Selegiline is an MAO-B inhibitor given with levodopa in Parkinson's disease when the response is wearing off. In the US a higher-dose skin patch is licensed for depression.",
    adult=[D("Parkinson's disease, with levodopa", ("Oral capsule or tablet", ["5 mg at breakfast and 5 mg at lunch", "Maximum 10 mg/day: above this it also blocks MAO-A"]),
             ("Orally disintegrating tablet", ["1.25 mg once daily before breakfast for at least 6 weeks", "Then 2.5 mg once daily if needed"])),
           D("Major depressive disorder (US)", ("Transdermal patch", ["Start 6 mg/24 h; maximum 12 mg/24 h"]))],
    paeds_note="It is not for children under 12. It is not established in Parkinson's disease in children.",
    renal=[
            "For the disintegrating tablet no change is needed in mild or moderate impairment. Avoid it in severe impairment.",
        ], hepatic=[
            "For the disintegrating tablet give 1.25 mg/day in mild or moderate impairment. Avoid it in severe impairment.",
        ],
    pregnancy=[
            "There are too few human data, so avoid it unless it is clearly needed.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It irreversibly blocks monoamine oxidase B, which slows the breakdown of dopamine in the brain.",
    adverse={"common": [
                "Nausea and dry mouth may occur.",
                "Sleep may be poor, so do not give an evening dose.",
                "Dizziness may occur, and blood pressure may fall on standing.",
                "Dyskinesia from levodopa may increase.",
            ],
             "serious": [
                "Interacting drugs can cause serotonin syndrome.",
                "A hypertensive crisis can occur above the recommended dose or, rarely, with food rich in tyramine.",
                "Hallucinations and impulse control disorders can occur.",
            ]},
    interactions=[
            "Pethidine is contraindicated, because it can cause rigidity, agitation, hyperthermia and death. Also avoid tramadol, methadone and dextromethorphan.",
            "SSRIs, SNRIs and tricyclics can cause serotonin syndrome with it.",
            "Ephedrine and other indirect sympathomimetics can cause severe hypertension. Use small doses of a direct drug such as phenylephrine instead.",
        ],
    contra=[
            "Do not give it with pethidine and, by extension, other serotonergic opioids.",
            "Do not give it to a patient with hypersensitivity to it.",
            "Do not give it in phaeochromocytoma (patch and some labels).",
        ],
    cautions=[
            "Tell the anaesthetist before any surgery.",
            "Take care in psychosis or dementia.",
        ],
    admin=[
            "Give the second dose no later than lunch.",
            "After 2 to 3 days levodopa may need reducing by 10 to 30%.",
        ],
    monitor=[
            "Check blood pressure lying and standing.",
            "Watch for dyskinesia, hallucinations and poor sleep.",
        ],
    refs=["r5_selegiline"],
    check=["Patch doses for depression come from the Emsam label and were not re-read for this page"])

add("eslicarbazepine", "Eslicarbazepine acetate", "Antiseizure medicine (sodium-channel blocker)",
    [("Bioavailability", "Above 90%; a prodrug rapidly converted to eslicarbazepine"), ("Protein binding", "Under 40%"), ("Excretion", "Mainly kidney, unchanged and as glucuronide"), ("Half-life", "13 to 20 h")],
    ["epilepsy-asm"],
    summary="Eslicarbazepine is a once-daily relative of carbamazepine and oxcarbazepine. It treats focal seizures, alone or added to other medicines.",
    adult=[D("Focal-onset seizures, alone or as add-on", ("Oral", ["Start 400 mg once daily (800 mg if faster control is worth more side effects)", "Increase each week by 400 to 600 mg", "Maintenance 800 to 1600 mg once daily"]))],
    paeds=[D("Focal-onset seizures, age 4 to 17 (US label)", ("Oral, once daily", ["11 to 21 kg: start 200 mg; maintenance 400 to 600 mg", "22 to 31 kg: start 300 mg; maintenance 500 to 800 mg", "32 to 38 kg: start 300 mg; maintenance 600 to 900 mg", "Over 38 kg: start 400 mg; maintenance 800 to 1200 mg"]))],
    renal=["CrCl under 50 mL/min: reduce the starting, step and maintenance doses by about half"], hepatic=[
            "No change is needed in mild or moderate impairment. It is not recommended in severe impairment.",
        ],
    pregnancy=[
            "Data are limited, so plan with a specialist and continue it only if needed.",
            "Give folic acid before conception.",
        ], lactation=[
            "It passes into milk. Watch the infant for sleepiness and poor feeding.",
        ],
    moa="It binds the inactivated state of voltage-gated sodium channels, which limits repetitive firing of overactive neurons.",
    adverse={"common": [
                "Dizziness, sleepiness and unsteadiness are common.",
                "Nausea and vomiting may occur.",
                "Vision may be double or blurred.",
                "Headache and tremor may occur.",
            ],
             "serious": [
                "Hyponatraemia can develop.",
                "Stevens-Johnson syndrome and DRESS can occur.",
                "The PR interval may lengthen, and AV block can follow.",
                "Suicidal thoughts can occur.",
                "The liver may be injured.",
            ]},
    interactions=[
            "It lowers the level of oral contraceptives, so use another method or an additional one.",
            "Carbamazepine, phenytoin and phenobarbital lower its level, and it can raise phenytoin.",
            "Do not combine it with oxcarbazepine.",
            "Diuretics and desmopressin make hyponatraemia more likely.",
        ],
    contra=[
            "Do not give it after hypersensitivity to eslicarbazepine or oxcarbazepine.",
            "The European label excludes second- or third-degree AV block.",
        ],
    cautions=[
            "The risk of severe skin reactions is higher with HLA-B*1502, which is more common in parts of Asia, and after a carbamazepine rash.",
            "It can worsen absence and myoclonic seizures.",
        ],
    admin=[
            "Give it with or without food. The tablets may be crushed.",
            "Withdraw it gradually.",
        ],
    monitor=[
            "Check sodium at baseline, after each dose rise, and whenever the patient is drowsy or confused.",
            "Look for a rash, especially in the first weeks.",
            "Ask about mood.",
        ],
    refs=["r5_aptiom"])

add("rimegepant", "Rimegepant", "CGRP receptor antagonist (gepant)",
    [("Bioavailability", "About 64%"), ("Time to peak", "About 1.5 h"), ("Metabolism", "Mainly CYP3A4"), ("Half-life", "About 11 h")],
    ["acute-migraine", "headache-prevention"],
    summary="Rimegepant is a CGRP blocker that dissolves in the mouth. It treats a migraine attack and, taken every other day, prevents episodic migraine. It does not constrict blood vessels.",
    adult=[D("Acute migraine, with or without aura", ("Orally disintegrating tablet", ["75 mg as needed", "Maximum 75 mg in 24 hours", "Safety of more than 18 doses in 30 days is not established"])),
           D("Prevention of episodic migraine", ("Orally disintegrating tablet", ["75 mg every other day"]))],
    paeds_note="It is not established in children.",
    renal=[
            "No change is needed in mild to severe impairment. Avoid it in end-stage disease (CrCl under 15 mL/min).",
        ], hepatic=[
            "No change is needed in mild or moderate impairment. Avoid it in severe impairment (Child-Pugh C).",
        ],
    pregnancy=[
            "There are too few human data, so avoid it unless it is clearly needed.",
        ], lactation=[
            "The infant receives under 1% of the relative dose. Weigh the benefit against the risk.",
        ],
    moa="It blocks the receptor for calcitonin gene-related peptide, which trigeminal nerve endings release during migraine.",
    adverse={"common": [
                "Nausea may occur.",
                "Abdominal pain and indigestion may occur.",
            ], "serious": [
                "Hypersensitivity can cause breathlessness and severe rash, sometimes days after the dose.",
                "Hypertension can appear or worsen.",
                "Raynaud's phenomenon can occur.",
            ]},
    interactions=[
            "Avoid clarithromycin, itraconazole and other strong CYP3A4 inhibitors.",
            "With moderate CYP3A4 or strong P-gp inhibitors do not repeat it within 48 hours.",
            "Avoid carbamazepine, phenytoin, rifampicin and other CYP3A4 inducers, because it stops working.",
        ],
    contra=[
            "Do not give it after hypersensitivity to rimegepant.",
        ], cautions=[
            "There is little trial experience after recent major cardiovascular events.",
        ],
    admin=[
            "Open the blister with dry hands, and place it on or under the tongue. No water is needed.",
            "Take it with or without food.",
        ],
    monitor=[
            "Count headache days each month and days of acute medicine use.",
            "Check blood pressure.",
        ],
    refs=["r5_nurtec"])

add("dihydroergotamine", "Dihydroergotamine", "Ergot alkaloid (5-HT1B/1D agonist)",
    [("Bioavailability", "Complete after injection; under 1% by mouth, about 32% by nose"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "About 9 h (terminal)")],
    ["acute-migraine"],
    summary="Dihydroergotamine is an ergot given by injection or nasal spray for severe or prolonged migraine and for cluster headache. It constricts blood vessels, so exclude vascular disease first.",
    adult=[D("Acute migraine or cluster headache", ("IM or SC", ["1 mg; repeat every hour if needed", "Maximum 3 mg in 24 hours and 6 mg in a week"]), ("IV", ["1 mg; repeat every hour if needed", "Maximum 2 mg in 24 hours and 6 mg in a week"])),
           D("Status migrainosus", ("IV", ["Repeated 8-hourly courses are used in some inpatient headache units, with an antiemetic first: follow the unit protocol and the weekly limit"]))],
    paeds_note="It is not established in children.",
    renal=[
            "It is contraindicated in severe impairment.",
        ], hepatic=[
            "It is contraindicated in severe impairment.",
        ],
    pregnancy=[
            "It is contraindicated, because the uterus contracts and placental flow falls.",
        ], lactation=[
            "It is contraindicated.",
        ],
    moa="It activates 5-HT1B and 5-HT1D receptors. This narrows dilated meningeal vessels and reduces the release of inflammatory peptides from trigeminal nerve endings.",
    adverse={"common": [
                "Nausea and vomiting are common.",
                "Tingling, flushing and dizziness may occur.",
                "The injection site may react.",
            ], "serious": [
                "Coronary spasm and myocardial infarction can occur.",
                "The limbs or brain can become ischaemic.",
                "Stroke can occur.",
                "Long use can cause pleural, retroperitoneal or valve fibrosis.",
            ]},
    interactions=[
            "Macrolides, azoles, protease inhibitors and other strong CYP3A4 inhibitors are contraindicated.",
            "Do not give it within 24 hours of a triptan or another ergot.",
            "Vasoconstrictors and beta blockers add to vasoconstriction.",
        ],
    contra=[
            "Do not give it in ischaemic heart disease, coronary spasm or peripheral arterial disease.",
            "Do not give it in uncontrolled hypertension.",
            "Do not give it in hemiplegic migraine or migraine with brainstem aura.",
            "Do not give it in sepsis or after recent vascular surgery.",
            "Do not give it in severe kidney or liver disease.",
            "Do not give it in pregnancy or breastfeeding.",
        ],
    cautions=[
            "If there are cardiac risk factors, give the first dose under supervision.",
        ],
    boxed=[
            "Serious or life-threatening ischaemia of the limbs and brain has occurred with strong CYP3A4 inhibitors.",
        ],
    admin=[
            "Give an antiemetic before IV doses.",
            "Start it early in the attack.",
        ],
    monitor=[
            "Check blood pressure and limb perfusion, and ask about chest pain.",
            "If there are risk factors, record an ECG after the first dose.",
            "Add up the total dose per day and per week.",
        ],
    refs=["r5_dhe"])

add("satralizumab", "Satralizumab", "Monoclonal antibody against the interleukin-6 receptor",
    [("Bioavailability", "About 85% subcutaneously"), ("Metabolism", "Broken down to peptides and amino acids"), ("Half-life", "About 30 days")],
    ["ms-nmosd-relapse"],
    summary="Satralizumab is an antibody that patients inject themselves every month. It prevents attacks of neuromyelitis optica spectrum disorder in people with aquaporin-4 antibodies. It does not treat an acute attack.",
    adult=[D("NMOSD, aquaporin-4 antibody positive", ("SC", ["120 mg at weeks 0, 2 and 4", "Then 120 mg every 4 weeks"])),
           D("Thyroid eye disease (newer US licence)", ("SC", ["Dose is based on body weight: follow the current label"]))],
    paeds_note="It is not established in children in the US. Some countries license it from age 12.",
    renal=[
            "It has not been studied. No change is expected in mild impairment.",
        ], hepatic=[
            "It has not been studied. If liver enzymes rise during treatment, follow the label.",
        ],
    pregnancy=[
            "There are no adequate human data. Antibodies cross the placenta, mostly in the third trimester.",
        ], lactation=[
            "There are no data. Weigh the benefit against the risk.",
        ],
    moa="It blocks soluble and membrane-bound interleukin-6 receptors, so fewer plasmablasts survive and less aquaporin-4 antibody is made. The body recycles it, which gives a long effect.",
    adverse={"common": [
                "Colds and headache are common.",
                "Joints or limbs may hurt.",
                "A rash may appear.",
                "Nausea and tiredness may occur.",
            ], "serious": [
                "Serious infections can occur, and hepatitis B and tuberculosis can reactivate.",
                "Liver enzymes can rise.",
                "Neutrophils can fall.",
                "Hypersensitivity can occur.",
            ]},
    interactions=[
            "Avoid live vaccines during treatment. Give them at least 4 weeks before starting.",
            "Give non-live vaccines at least 2 weeks before starting where possible.",
            "Other immunosuppressants add to infection.",
        ],
    contra=[
            "Do not give it in active hepatitis B.",
            "Do not give it in active or untreated latent tuberculosis.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "In any active infection delay the dose.",
            "C-reactive protein can stay normal during infection.",
        ],
    admin=[
            "Before the first dose screen for hepatitis B and tuberculosis, and check liver enzymes.",
            "Inject it into the abdomen or thigh, and rotate sites.",
        ],
    monitor=[
            "Check liver enzymes every 4 weeks for 3 months, and then every 3 months for a year.",
            "Check neutrophils 4 to 8 weeks after starting, and then regularly.",
            "Look for signs of infection.",
        ],
    refs=["r5_enspryng"])

add("hydroxocobalamin", "Hydroxocobalamin (vitamin B12)", "Vitamin B12 (long-acting injection); cyanide antidote",
    [("Absorption", "Slow from muscle; kept in the body longer than cyanocobalamin"), ("Storage", "Liver"), ("Excretion", "Bile and urine")],
    [],
    summary="Hydroxocobalamin is injected vitamin B12 for deficiency, including subacute combined degeneration of the cord and neuropathy. In gram doses it is the antidote to cyanide.",
    adult=[D("B12 deficiency with neurological involvement", ("IM", ["1 mg on alternate days for as long as improvement continues", "Then 1 mg every 2 months"])),
           D("B12 deficiency without neurological involvement", ("IM", ["250 micrograms to 1 mg on alternate days for 1 to 2 weeks", "Then 250 micrograms weekly until the blood count is normal", "Maintenance 1 mg every 2 to 3 months"])),
           D("Cyanide poisoning", ("IV infusion", ["5 g over 15 minutes; a second 5 g may be given (total 10 g)"]))],
    paeds=[D("B12 deficiency", ("IM", ["Same schedule as adults (UK label)"])), D("Cyanide poisoning", ("IV infusion", ["70 mg/kg, maximum 5 g"]))],
    renal=[
            "For deficiency no dose change is needed.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "It is safe for proven deficiency.",
        ], lactation=["Compatible with breastfeeding"],
    moa="It restores the cofactor for methionine synthase and methylmalonyl-CoA mutase, which myelin and DNA need. In poisoning it binds cyanide to form cyanocobalamin, which passes in urine.",
    adverse={"common": [
                "The injection site may hurt.",
                "Itching and rash may occur.",
                "After cyanide doses skin and urine turn red for days.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "Early in the treatment of severe anaemia potassium can fall.",
                "Gram doses can raise blood pressure and injure the kidney.",
            ]},
    interactions=[
            "Nitrous oxide inactivates vitamin B12, so avoid it in deficiency.",
            "Metformin and long-term acid suppression cause deficiency.",
            "After gram doses the red colour disturbs colorimetric laboratory tests and haemodialysis sensors.",
        ],
    contra=[
            "Do not give it after hypersensitivity to cobalamins or cobalt.",
        ], cautions=[
            "If B12 deficiency is possible do not give folic acid alone, because neurological damage can progress.",
        ],
    admin=[
            "If there are cord or optic nerve signs do not wait for results. Take blood, and then treat.",
        ],
    monitor=[
            "Repeat the neurological examination.",
            "Check the blood count and reticulocytes at 7 to 10 days.",
            "In severe anaemia check potassium.",
        ],
    refs=["r5_cobalin", "r5_cyanokit"],
    check=["Cyanide doses come from the Cyanokit label and were not re-read for this page", "Indian practice often uses methylcobalamin or cyanocobalamin with different schedules"])

add("modafinil", "Modafinil", "Wakefulness-promoting medicine",
    [("Time to peak", "2 to 4 h"), ("Protein binding", "About 60%"), ("Metabolism", "Liver"), ("Half-life", "About 15 h")],
    [],
    summary="Modafinil promotes wakefulness in narcolepsy. Some countries also license it for remaining sleepiness in sleep apnoea and for shift-work disorder. It is sometimes tried off-label for fatigue after brain injury or in multiple sclerosis, with weak evidence.",
    adult=[D("Narcolepsy, or sleepiness despite treatment of sleep apnoea", ("Oral", ["200 mg once daily in the morning", "400 mg/day has been tolerated but gave no consistent extra benefit"])),
           D("Shift-work disorder (US)", ("Oral", ["200 mg about 1 hour before the shift"])),
           D("Fatigue or sleepiness after brain injury, or in multiple sclerosis (off-label)", ("Oral", ["100 to 200 mg in the morning; stop if there is no clear benefit"]))],
    paeds_note="It is not approved in children: serious skin reactions were seen in trials.",
    renal=[
            "There is no clear guidance in severe impairment. Use the lowest effective dose.",
        ], hepatic=[
            "In severe impairment halve the dose (100 mg once daily).",
        ],
    pregnancy=[
            "Avoid it, because registry data link it to birth defects.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It blocks dopamine reuptake and indirectly raises noradrenaline, histamine and orexin signalling in areas that promote wakefulness.",
    adverse={"common": [
                "Headache is common.",
                "Nausea may occur.",
                "Anxiety and poor sleep may occur.",
                "Dizziness may occur.",
            ], "serious": [
                "Stevens-Johnson syndrome and DRESS can occur.",
                "Psychosis, mania and suicidal thoughts can occur.",
                "Blood pressure can rise, and palpitations can occur.",
                "Angioedema and anaphylaxis can occur.",
            ]},
    interactions=[
            "It weakens hormonal contraceptives during treatment and for 1 month after. Use another method.",
            "It raises phenytoin, diazepam and the effect of warfarin (CYP2C19 and 2C9).",
            "It lowers ciclosporin and other CYP3A4 substrates.",
        ],
    contra=[
            "Do not give it after hypersensitivity to modafinil or armodafinil.",
            "Do not give it in uncontrolled hypertension or arrhythmia (European label).",
        ], cautions=[
            "Take care in left ventricular hypertrophy, or in mitral prolapse if stimulants have caused symptoms before.",
            "Take care after psychosis or drug misuse.",
            "In older people consider a lower dose.",
        ],
    admin=[
            "Take it in the morning to protect sleep.",
        ], monitor=[
            "Look for a rash, especially in the first 6 weeks, and stop it at once if one appears.",
            "Check blood pressure and pulse.",
            "Ask about mood and sleep.",
        ],
    refs=["r5_provigil"], check=["Off-label use after brain injury or in multiple sclerosis rests on small, conflicting trials"])

# ------------------------------------------------------------------ neurosurgery and neuro-oncology
add("lomustine", "Lomustine (CCNU)", "Alkylating agent (nitrosourea)",
    [("Absorption", "Rapid by mouth"), ("CNS penetration", "Lipid soluble: crosses the blood-brain barrier well"), ("Half-life", "16 to 48 h (active metabolites)")],
    ["neuro-oncology"],
    summary="Lomustine (CCNU) is an oral nitrosourea for primary brain tumours, given as a single dose every 6 weeks. It is a standard option for recurrent glioblastoma and part of the PCV regimen for oligodendroglioma.",
    adult=[D("Brain tumours, single agent", ("Oral", ["130 mg/m² as ONE dose every 6 weeks", "Lower doses when marrow reserve is poor or with other marrow-suppressing drugs", "Repeat only when platelets and white cells have recovered"])),
           D("PCV regimen with procarbazine and vincristine", ("Oral", ["Commonly 110 mg/m² on day 1 of each 6-week cycle"])),
           D("Hodgkin lymphoma, after progression", ("Oral", ["130 mg/m² every 6 weeks, in combination"]))],
    paeds=[D("Brain tumours (US label)", ("Oral", ["130 mg/m² as one dose every 6 weeks; specialist use only"]))],
    renal=[
            "In significant impairment reduce or avoid it, because the kidney passes its active metabolites.",
        ], hepatic=[
            "There is no set adjustment. Monitor liver tests.",
        ],
    pregnancy=[
            "It can harm the fetus. Avoid it, and use effective contraception.",
        ], lactation=[
            "Do not breastfeed.",
        ],
    moa="It adds alkyl groups to DNA and RNA and cross-links the strands, which stops cell division. Tumours with a methylated MGMT promoter respond better.",
    adverse={"common": [
                "Nausea and vomiting come 3 to 6 hours after the dose.",
                "Tiredness may occur.",
                "Platelets fall first, and then white cells.",
            ], "serious": [
                "The marrow is suppressed late, at 4 to 6 weeks, for 1 to 2 weeks. The effect is cumulative.",
                "Lung fibrosis can occur, mostly above a total of 1100 mg/m².",
                "Second cancers such as leukaemia can occur.",
                "The kidney and liver can be injured.",
            ]},
    interactions=[
            "Other drugs that suppress the marrow make cytopenias deeper and longer.",
            "Avoid live vaccines.",
        ],
    contra=[
            "Do not give it after hypersensitivity to nitrosoureas.",
        ], cautions=[
            "Take care when blood counts are low.",
            "Take care in lung disease or when lung function is low.",
        ],
    boxed=[
            "Marrow suppression is delayed, depends on the dose, is cumulative and can be fatal.",
            "Fatal overdose has happened when doses were repeated early. Prescribe and dispense only one dose at a time.",
        ],
    admin=[
            "Take it on an empty stomach at bedtime, with an antiemetic first.",
            "A single dose may combine capsules of different strengths. Explain that they are all taken once.",
            "It is cytotoxic, so do not open the capsules.",
        ],
    monitor=[
            "Check the full blood count every week for at least 6 weeks after each dose.",
            "Check lung function at baseline and during treatment.",
            "Check liver and kidney tests, and keep a total of the lifetime dose.",
        ],
    refs=["r5_gleostine", "p4_eano_glioma"], check=["The PCV dose is the one used in the oligodendroglioma trials. Confirm it against your oncology protocol"])

add("vorasidenib", "Vorasidenib", "IDH1 and IDH2 inhibitor",
    [("Absorption", "Peak about 2 h"), ("Protein binding", "About 97%"), ("Metabolism", "Mainly CYP1A2"), ("Half-life", "About 10 days")],
    ["neuro-oncology"],
    summary="Vorasidenib is an oral targeted drug that enters the brain. After surgery it treats grade 2 astrocytoma or oligodendroglioma with an IDH1 or IDH2 mutation. It can delay the need for radiotherapy and chemotherapy.",
    adult=[D("Grade 2 IDH-mutant astrocytoma or oligodendroglioma, after surgery", ("Oral", ["40 mg once daily until progression or unacceptable toxicity", "Dose steps for toxicity: 20 mg, then 10 mg once daily; stop if 10 mg is not tolerated"]))],
    paeds=[D("Same indication, age 12 and over", ("Oral", ["40 kg or more: 40 mg once daily", "Under 40 kg: 20 mg once daily"]))],
    renal=[
            "No change is needed down to a CrCl of about 40 mL/min. It has not been studied below that.",
        ], hepatic=[
            "No change is needed in mild or moderate impairment. It has not been studied in severe impairment.",
        ],
    pregnancy=[
            "It can harm the fetus, so avoid it.",
        ], lactation=[
            "Do not breastfeed during treatment or for 2 months after.",
        ],
    moa="It blocks mutant IDH1 and IDH2 enzymes. This lowers 2-hydroxyglutarate, the abnormal metabolite that keeps tumour cells immature and dividing.",
    adverse={"common": [
                "Tiredness and headache are common.",
                "Muscles and joints may hurt.",
                "Diarrhoea and nausea may occur.",
            ], "serious": [
                "The liver can be injured, with raised transaminases.",
                "Seizures can occur, and are also part of the disease.",
            ]},
    interactions=[
            "Avoid fluvoxamine, ciprofloxacin and other CYP1A2 inhibitors, which raise its level.",
            "Avoid CYP1A2 inducers and tobacco smoking, which lower its level.",
            "Hormonal contraceptives may fail, so use a non-hormonal method.",
            "It may lower levels of CYP3A4 substrates.",
        ],
    contra=[
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care in existing liver disease.",
        ],
    admin=[
            "Confirm an IDH1 or IDH2 mutation before starting.",
            "Take it with or without food, and swallow it whole with water.",
        ],
    monitor=[
            "Check liver tests before starting, every 2 weeks for 2 months, every month for 2 years, and then as needed.",
            "Follow the MRI and seizure control.",
        ],
    refs=["r5_voranigo", "r5_indigo"])

# ------------------------------------------------------------------ neurocritical care
add("argatroban", "Argatroban", "Direct thrombin inhibitor (IV)",
    [("Protein binding", "About 54%"), ("Metabolism", "Liver"), ("Half-life", "39 to 51 min (much longer in liver disease)"), ("Steady state", "1 to 3 h")],
    [],
    summary="Argatroban is a short-acting IV anticoagulant used instead of heparin in heparin-induced thrombocytopenia (HIT). The liver clears it, so it suits kidney failure.",
    adult=[D("HIT, treatment or prevention of thrombosis", ("IV infusion", ["Stop all heparin and take a baseline aPTT", "2 micrograms/kg/min", "Adjust to an aPTT of 1.5 to 3 times baseline, not above 100 seconds; maximum 10 micrograms/kg/min", "Critically ill, heart failure or multi-organ failure: many units start at 0.5 to 1.2 micrograms/kg/min"])),
           D("PCI in patients with or at risk of HIT", ("IV", ["350 micrograms/kg over 3 to 5 minutes, with 25 micrograms/kg/min, guided by the activated clotting time"]))],
    paeds=[D("HIT in seriously ill children (US label)", ("IV infusion", ["Normal liver function: start 0.75 micrograms/kg/min", "Liver impairment: start 0.2 micrograms/kg/min"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "In moderate or severe impairment start at 0.5 micrograms/kg/min and adjust slowly.",
            "The effect takes longer than 4 hours to wear off after stopping.",
        ],
    pregnancy=[
            "Data are limited, so use it only if it is clearly needed.",
        ], lactation=[
            "There are no data. Weigh the benefit against the risk.",
        ],
    moa="It binds directly and reversibly to the active site of thrombin, free and clot-bound, without needing antithrombin.",
    adverse={"common": [
                "Minor bleeding is common.",
                "Hypotension, fever and diarrhoea may occur.",
            ], "serious": [
                "Major bleeding can occur, including intracranial haemorrhage.",
                "Hypersensitivity can occur.",
            ]},
    interactions=[
            "With warfarin the INR reads falsely high. Overlap the two for at least 5 days, and check the INR again 4 to 6 hours after stopping argatroban.",
            "Thrombolytics and antiplatelets add to bleeding, including intracranial bleeding.",
        ],
    contra=[
            "Do not give it during major active bleeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care after recent brain or spine surgery or lumbar puncture, and in severe hypertension.",
            "It has no antidote. Stop the infusion.",
        ],
    admin=[
            "Dilute the concentrate to 1 mg/mL before use. Some bags are ready mixed.",
            "Give it by pump on its own line.",
        ],
    monitor=[
            "Check aPTT 2 hours after starting and after each change.",
            "Check platelets and haemoglobin, and examine the nervous system.",
            "Check liver function.",
        ],
    refs=["r5_argatroban"], check=["The lower starting range in critical illness comes from guideline and unit practice, not the label"])

add("polymyxin-b", "Polymyxin B", "Polymyxin antibiotic (reserve)",
    [("Protein binding", "80 to 90%"), ("CSF penetration", "Poor, even with inflamed meninges"), ("Excretion", "Mostly not by the kidney"), ("Half-life", "About 9 to 12 h")],
    ["evd-shunt"],
    summary="Polymyxin B is a reserve antibiotic for carbapenem-resistant Gram-negative infection. It barely enters CSF, so meningitis and ventriculitis need a dose into the CSF as well as IV treatment.",
    adult=[D("Severe resistant Gram-negative infection", ("IV infusion, US label", ["15,000 to 25,000 units/kg/day, split 12-hourly", "Maximum 25,000 units/kg/day"]), ("IV infusion, 2019 international consensus", ["Load 20,000 to 25,000 units/kg over 1 hour", "Then 12,500 to 15,000 units/kg every 12 hours"])),
           D("Gram-negative meningitis or ventriculitis", ("Intrathecal or intraventricular", ["50,000 units (5 mg) once daily for 3 to 4 days", "Then every other day for at least 2 weeks after CSF cultures are clear and glucose is normal (US label)"]))],
    paeds=[D("Severe infection", ("IV infusion", ["Children: 15,000 to 25,000 units/kg/day, split 12-hourly", "Infants with normal kidneys: up to 40,000 units/kg/day"])), D("Meningitis", ("Intrathecal", ["Over 2 years: as adults", "Under 2 years: 20,000 units once daily for 3 to 4 days, or 25,000 units every other day"]))],
    renal=[
            "The US label says to reduce the dose.",
            "The 2019 consensus says not to reduce it for kidney function, because clearance is mainly non-renal.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Its safety is not established, so use it only for life-threatening infection.",
        ], lactation=[
            "There are few data. Weigh the benefit against the risk.",
        ],
    moa="It binds lipopolysaccharide in the outer membrane of Gram-negative bacteria and breaks up the membrane, so the cell leaks and dies.",
    adverse={"common": [
                "IM sites hurt, so avoid the IM route.",
                "The mouth or limbs may feel numb.",
                "The skin may darken.",
            ], "serious": [
                "The kidney can be injured.",
                "Neuromuscular block and respiratory paralysis can occur.",
                "Intrathecal doses can cause seizures or meningeal irritation.",
            ]},
    interactions=[
            "Neuromuscular blockers can cause prolonged paralysis with it.",
            "Aminoglycosides, vancomycin, amphotericin and other nephrotoxic drugs add to kidney injury.",
        ],
    contra=[
            "Do not give it after hypersensitivity to a polymyxin.",
        ], cautions=[
            "Take care in myasthenia gravis.",
            "It is not interchangeable with colistin, because the units differ.",
        ],
    boxed=[
            "It can damage the kidney and nervous system, and cause respiratory paralysis. Give it in hospital with close monitoring.",
            "Avoid other nephrotoxic or neurotoxic drugs.",
            "Its safety in pregnancy is not established.",
        ],
    admin=[
            "10,000 units is about 1 mg. Write the dose in units and check it twice.",
            "For use in CSF dissolve 500,000 units in 10 mL of preservative-free saline (50,000 units/mL).",
            "After an intraventricular dose clamp the drain as the unit protocol says.",
        ],
    monitor=[
            "Check creatinine and urine output every day.",
            "Check breathing and limb strength.",
            "Follow CSF cell count, glucose and culture.",
        ],
    refs=["r5_polymyxin", "nm_tsuji", "ab_idsa2017"], check=["The label and the 2019 consensus disagree on kidney dosing: agree one approach with microbiology"])

add("flucytosine", "Flucytosine (5-FC)", "Antifungal (pyrimidine analogue)",
    [("Bioavailability", "About 80 to 90%"), ("CSF penetration", "Good: about 65 to 90% of the blood level"), ("Excretion", "Kidney, over 80% unchanged"), ("Half-life", "3 to 5 h; about 85 h in anuria")],
    [],
    summary="Flucytosine is an oral antifungal that enters CSF well. For cryptococcal meningitis it is always combined, usually with amphotericin B.",
    adult=[D("Cryptococcal meningitis, induction", ("Oral, with amphotericin B or fluconazole", ["25 mg/kg every 6 hours (100 mg/kg/day)", "Length depends on the regimen, usually 1 to 2 weeks"])),
           D("Serious Candida infection", ("Oral, in combination", ["50 to 150 mg/kg/day in 4 divided doses (label range)"]))],
    paeds=[D("Cryptococcal meningitis", ("Oral", ["100 mg/kg/day in 4 divided doses"]))],
    renal=[
            "Reduce it in all kidney impairment, and measure levels.",
            "A common scheme keeps 25 mg/kg per dose and lengthens the interval. Give it every 12 hours at CrCl 20 to 40 mL/min, and every 24 hours at 10 to 20 mL/min.",
        ], hepatic=[
            "There is no set change. Monitor liver tests.",
        ],
    pregnancy=[
            "Avoid it in the first trimester, and take specialist advice.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="Fungal cells take it up and turn it into 5-fluorouracil, which blocks RNA and DNA synthesis. Resistance appears quickly if it is used alone.",
    adverse={"common": [
                "Nausea, vomiting and diarrhoea are common.",
                "A rash may appear.",
                "Liver enzymes may rise.",
            ], "serious": [
                "The marrow can be suppressed.",
                "Colitis can occur.",
                "The liver can be injured.",
            ]},
    interactions=[
            "Amphotericin B injures the kidney and slows its clearance, so it becomes more toxic.",
            "Cytarabine blocks its effect.",
            "Zidovudine, linezolid and ganciclovir add to marrow suppression.",
        ],
    contra=[
            "Do not give it in known complete deficiency of DPD (dihydropyrimidine dehydrogenase).",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "Take care when marrow reserve is low.",
            "Take care in partial DPD deficiency.",
        ],
    boxed=[
            "Use it with extreme caution in kidney impairment, and closely monitor the blood count, kidney and liver.",
        ],
    admin=[
            "Take a few capsules at a time over 15 minutes to reduce nausea.",
            "Some suppliers offer an IV form.",
        ],
    monitor=[
            "Check the level 2 hours after a dose, 3 to 5 days into treatment. Aim for about 30 to 80 mg/L. Above 100 mg/L is toxic.",
            "Check the blood count and creatinine at least twice a week.",
            "Check liver tests.",
        ],
    refs=["r5_flucytosine", "nm_who_crypto", "nm_hiv_oi"], check=["Kidney dose intervals and target levels come from guideline practice and were not re-read for this page"])

# ------------------------------------------------------------------ infection
add("benzylpenicillin", "Benzylpenicillin (penicillin G)", "Penicillin antibiotic (IV or IM)",
    [("Protein binding", "About 60%"), ("CSF penetration", "Useful only with inflamed meninges and high doses"), ("Excretion", "Kidney, 58 to 85% of the dose"), ("Half-life", "About 40 min with normal kidneys")],
    ["meningitis"],
    summary="Benzylpenicillin is a narrow-spectrum penicillin for neurosyphilis and for meningococcal or pneumococcal meningitis proven to be susceptible. It is not an empirical choice for meningitis, because of resistance.",
    adult=[D("Meningococcal or susceptible pneumococcal meningitis", ("IV", ["24 million units/day: 2 million units every 2 hours, or 4 million units every 4 hours"])),
           D("Neurosyphilis", ("IV", ["18 to 24 million units/day: 3 to 4 million units every 4 hours, or by continuous infusion, for 10 to 14 days (CDC)", "The US label range is 12 to 24 million units/day"])),
           D("Other serious susceptible infection", ("IV", ["5 to 24 million units/day in divided doses every 4 to 6 hours"])),
           D("Suspected meningococcal disease before hospital (UK practice)", ("IV or IM", ["1.2 g (2 million units) once, without delaying transfer"]))],
    paeds=[D("Meningitis", ("IV", ["250,000 units/kg/day in equal doses every 4 hours (US label)", "Up to 300,000 to 400,000 units/kg/day in guidelines; maximum 24 million units/day"]))],
    renal=["CrCl under 10 mL/min: full loading dose, then half that dose every 8 to 10 hours", "Uraemic with CrCl above 10 mL/min: full loading dose, then half that dose every 4 to 5 hours"], hepatic=[
            "No change is needed unless kidney function is also poor.",
        ],
    pregnancy=[
            "It is safe, and is the treatment of choice for syphilis in pregnancy.",
        ], lactation=[
            "It is compatible with breastfeeding.",
        ],
    moa="It binds penicillin-binding proteins and stops the cell wall cross-linking, so growing bacteria burst.",
    adverse={"common": [
                "Diarrhoea may occur.",
                "The vein may be irritated.",
                "A rash may appear.",
            ], "serious": [
                "Anaphylaxis can occur.",
                "High doses can cause seizures, mainly in kidney failure.",
                "The potassium salt can cause hyperkalaemia.",
                "A Jarisch-Herxheimer reaction can occur when treating syphilis.",
                "Haemolytic anaemia and interstitial nephritis can occur.",
            ]},
    interactions=[
            "Probenecid raises its level.",
            "It reduces methotrexate clearance.",
            "Do not mix it with aminoglycosides in the same line.",
        ],
    contra=[
            "Do not give it after anaphylaxis or a severe skin reaction to a penicillin.",
        ], cautions=[
            "Seizures are more likely in kidney impairment and epilepsy.",
        ],
    admin=[
            "The potassium salt holds about 1.7 mmol of potassium per million units, so 24 million units give about 40 mmol a day.",
            "Infuse large doses slowly.",
            "Never give benzathine penicillin intravenously.",
        ],
    monitor=[
            "Check potassium and creatinine.",
            "Watch for seizures and changes in consciousness.",
            "In neurosyphilis repeat the CSF examination as advised.",
        ],
    refs=["r5_peng", "r5_cdc_sti", "tunkel"], check=["The pre-hospital UK dose is from national guidance and was not re-read for this page"])

# ------------------------------------------------------------------ neurotrauma and vasopressor safety
add("phentolamine", "Phentolamine", "Alpha-adrenergic blocker (short-acting)",
    [("Onset (IV)", "1 to 2 min"), ("Half-life", "About 19 min after IV"), ("Excretion", "About 13% unchanged in urine")],
    ["bp-targets"],
    summary="Phentolamine is a short-acting alpha blocker. Injected around a leaking noradrenaline line, it prevents skin loss. IV, it treats catecholamine surges in phaeochromocytoma and, off-label, autonomic dysreflexia.",
    adult=[D("Extravasation of noradrenaline or another vasoconstrictor", ("Local infiltration", ["5 to 10 mg in 10 mL sodium chloride 0.9%, injected into the area with a fine needle", "As soon as possible, within 12 hours"])),
           D("Prevention of skin necrosis", ("Added to the infusion", ["10 mg in each litre of noradrenaline solution; the pressor effect is unchanged"])),
           D("Hypertension in phaeochromocytoma surgery", ("IV or IM", ["5 mg 1 to 2 hours before surgery, repeated if needed", "5 mg IV during surgery as needed"])),
           D("Severe autonomic dysreflexia (off-label)", ("IV", ["Specialist use after the trigger has been sought and simpler drugs have failed"]))],
    paeds=[D("Phaeochromocytoma surgery", ("IV or IM", ["1 mg, repeated if needed"])), D("Extravasation of a vasoconstrictor", ("Local infiltration", ["0.1 to 0.2 mg/kg, maximum 10 mg"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "No dose change is needed.",
        ],
    pregnancy=[
            "Use it only if it is clearly needed.",
        ], lactation=[
            "There are no data. Weigh the benefit against the risk.",
        ],
    moa="It blocks alpha-1 and alpha-2 receptors and so reverses vasoconstriction. Infiltrated locally, it restores blood flow to the skin within minutes.",
    adverse={"common": [
                "Blood pressure may fall.",
                "Tachycardia and flushing may occur.",
                "The nose may feel blocked, and nausea may occur.",
            ], "serious": [
                "Myocardial infarction can occur.",
                "Stroke or cerebral vasospasm can occur, usually with marked hypotension.",
                "Arrhythmia can occur.",
            ]},
    interactions=[
            "Antihypertensives and PDE5 inhibitors deepen the hypotension.",
            "With adrenaline the blood pressure can fall further. Use noradrenaline if a pressor is needed.",
        ],
    contra=[
            "Do not give it in past or present myocardial infarction, angina or coronary artery disease.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "In brain injury and vasospasm a fall in blood pressure lowers cerebral perfusion.",
        ],
    admin=[
            "Reconstitute 5 mg with 1 mL of water for injection, and use it at once.",
            "Stop the vasopressor at that site, leave the cannula in, aspirate, and then infiltrate.",
        ],
    monitor=[
            "Check blood pressure and heart rate every few minutes.",
            "Look at skin colour and perfusion. Blanching should clear at once.",
        ],
    refs=["r5_phentolamine", "va_levophed"], check=["The children's extravasation dose is from vasopressor labels and was not re-read for this page"])

# ------------------------------------------------------------------ anticoagulant
add("edoxaban", "Edoxaban", "Direct factor Xa inhibitor (oral)",
    [("Bioavailability", "About 62%"), ("Time to peak", "1 to 2 h"), ("Excretion", "About half by the kidney"), ("Half-life", "10 to 14 h")],
    ["stroke-secondary", "periop-antithrombotic", "reversal"],
    summary="Edoxaban is a once-daily oral anticoagulant. It prevents stroke in non-valvular atrial fibrillation and treats DVT and pulmonary embolism. Unusually, very good kidney function makes it less effective.",
    adult=[D("Stroke prevention in non-valvular atrial fibrillation", ("Oral", ["CrCl above 50 up to 95 mL/min: 60 mg once daily", "CrCl 15 to 50 mL/min: 30 mg once daily", "CrCl above 95 mL/min: do not use (US label)"])),
           D("DVT and pulmonary embolism, after 5 to 10 days of parenteral anticoagulant", ("Oral", ["60 mg once daily", "30 mg once daily if CrCl 15 to 50 mL/min, weight 60 kg or less, or with certain P-gp inhibitors"]))],
    paeds_note="It is not established in children in the US.",
    renal=["CrCl 15 to 50 mL/min: 30 mg once daily", "CrCl under 15 mL/min: not recommended", "Atrial fibrillation with CrCl above 95 mL/min: avoid"], hepatic=[
            "No change is needed in mild impairment. It is not recommended in moderate or severe impairment.",
        ],
    pregnancy=[
            "Avoid it, and use low-molecular-weight heparin.",
        ], lactation=[
            "It is not recommended.",
        ],
    moa="It blocks factor Xa directly, which reduces thrombin generation and clot formation.",
    adverse={"common": [
                "Bleeding and bruising are common.",
                "Anaemia may develop.",
                "A rash or abnormal liver tests may occur.",
            ], "serious": [
                "Intracranial haemorrhage can occur, though less often than with warfarin.",
                "Gastrointestinal bleeding can occur.",
                "A spinal or epidural haematoma can follow neuraxial procedures.",
            ]},
    interactions=[
            "Antiplatelets, NSAIDs and SSRIs add to bleeding.",
            "Avoid rifampicin, which lowers its level.",
            "Verapamil, quinidine, dronedarone, macrolides and azoles raise its level. See the label for the dose rules.",
            "Phenytoin, carbamazepine and phenobarbital may lower its level.",
        ],
    contra=[
            "Do not give it during active pathological bleeding.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "It is not recommended with a mechanical heart valve or in moderate to severe mitral stenosis.",
            "Take care in antiphospholipid syndrome.",
        ],
    boxed=[
            "In atrial fibrillation it is less effective when CrCl is above 95 mL/min.",
            "Stopping it early raises the risk of ischaemic events.",
            "An epidural or spinal haematoma can follow neuraxial anaesthesia or puncture.",
        ],
    admin=[
            "Give it with or without food.",
            "Stop it at least 24 hours before a low-risk procedure. Allow longer before brain or spine surgery and when kidney function is poor.",
        ],
    monitor=[
            "Check creatinine clearance (Cockcroft-Gault) and weight before starting, then at least every year.",
            "Check haemoglobin, and look for signs of bleeding.",
            "In an emergency measure anti-Xa calibrated for edoxaban.",
        ],
    refs=["r5_savaysa", "p3_douketis2022"], check=["No licensed specific antidote for edoxaban: prothrombin complex concentrate is used off-label"])

# ------------------------------------------------------------------ neuro anaesthesia
add("alfentanil", "Alfentanil", "Short-acting opioid (IV)",
    [("Onset", "About 1 min"), ("Protein binding", "About 92%"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "About 90 to 110 min")],
    [],
    summary="Alfentanil is a very fast, short-acting opioid for brief, intense stimuli such as laryngoscopy and skull-pin placement, and for short procedures.",
    adult=[D("Short procedures, breathing spontaneously", ("IV", ["8 to 20 micrograms/kg, then 3 to 5 micrograms/kg every 5 to 20 minutes, or 0.5 to 1 microgram/kg/min"])),
           D("Blunting the response to intubation, ventilated", ("IV", ["20 to 50 micrograms/kg, then 5 to 15 micrograms/kg every 5 to 20 minutes", "Total up to 75 micrograms/kg"])),
           D("Continuous infusion during surgery, ventilated", ("IV", ["50 to 75 micrograms/kg, then 0.5 to 3 micrograms/kg/min (average 1 to 1.5)", "Stop 10 to 15 minutes before the end of surgery"])),
           D("Monitored anaesthesia care", ("IV", ["3 to 8 micrograms/kg, then 3 to 5 micrograms/kg every 5 to 20 minutes, or 0.25 to 1 microgram/kg/min"]))],
    paeds_note="US label: not recommended under 12 years. Used in children in the UK by anaesthetists.",
    renal=[
            "No change is needed. More of the drug is free in kidney failure, so titrate it.",
        ], hepatic=[
            "Its effect lasts longer, so give smaller doses and repeat them more slowly.",
        ],
    pregnancy=[
            "Use it only if needed. The newborn's breathing may be depressed after delivery.",
        ], lactation=[
            "A single dose passes into milk in tiny amounts. Breastfeeding usually resumes once the mother is awake.",
        ],
    moa="It is a mu-opioid agonist. Most of the drug is un-ionised at body pH, so it crosses into the brain faster than fentanyl and wears off sooner.",
    adverse={"common": [
                "Breathing slows.",
                "Hypotension and bradycardia are common.",
                "Nausea, vomiting and itching may occur.",
            ], "serious": [
                "Apnoea can occur.",
                "The chest wall can become rigid with fast or large doses.",
                "Serotonin syndrome can occur with interacting drugs.",
            ]},
    interactions=[
            "CYP3A4 inhibitors such as erythromycin, clarithromycin and azoles prolong the depression of breathing.",
            "Benzodiazepines, propofol and other sedatives add to hypotension and depressed breathing.",
            "Avoid it within 14 days of an MAO inhibitor.",
        ],
    contra=[
            "Do not give it after hypersensitivity to alfentanil or another opioid.",
        ], cautions=[
            "When ICP is raised and ventilation is not controlled, carbon dioxide rises and ICP rises with it.",
            "Reduce the dose in older or frail patients.",
        ],
    boxed=[
            "Give it only where staff can manage the airway and breathing.",
            "Benzodiazepines or other depressants can cause profound sedation and death with it.",
            "CYP3A4 inhibitors can raise its level.",
        ],
    admin=[
            "Give an induction dose slowly, over about 3 minutes.",
            "Use lean body weight when the patient is more than 20% above ideal weight.",
            "Label the syringes, because the strengths in micrograms/mL vary.",
        ],
    monitor=[
            "Monitor oxygen saturation, capnography and blood pressure.",
            "Watch breathing for some time after the last dose.",
        ],
    refs=["r5_alfentanil"])

add("remimazolam", "Remimazolam", "Ultra-short-acting benzodiazepine (IV)",
    [("Peak sedation", "3 to 3.5 min after 5 mg"), ("Metabolism", "Tissue esterases (carboxylesterase-1), mainly in the liver, to an inactive acid"), ("Half-life", "37 to 53 min (terminal)")],
    [],
    summary="Remimazolam is a benzodiazepine for procedural sedation that tissue esterases break down quickly. Recovery is fast, and hypotension is less than with propofol. Flumazenil reverses it.",
    adult=[D("Procedural sedation, 30 minutes or less", ("IV", ["5 mg over 1 minute; ASA III to IV: 2.5 to 5 mg over 1 minute", "Top-ups: 2.5 mg over 15 seconds (ASA III to IV: 1.25 to 2.5 mg)", "Wait at least 2 minutes before each top-up"])),
           D("General anaesthesia (licensed in Europe and parts of Asia, not the US)", ("IV infusion", ["Follow the local product information; doses differ between countries"]))],
    paeds_note="It is not established in children.",
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "In severe impairment titrate it carefully and give fewer top-ups.",
        ],
    pregnancy=[
            "Use it only if needed. A benzodiazepine near delivery can sedate the newborn.",
        ], lactation=[
            "The US label suggests expressing and discarding milk for 5 hours after a dose.",
        ],
    moa="It enhances GABA-A receptor activity. An ester side chain lets tissue enzymes switch it off quickly, so recovery takes little longer after a longer infusion.",
    adverse={"common": [
                "Blood pressure may rise or fall.",
                "Oxygen saturation may fall.",
                "The heart may slow or race.",
                "Nausea may occur.",
            ], "serious": [
                "Respiratory depression can occur.",
                "Anaphylaxis can occur.",
                "Sedation can return after flumazenil wears off.",
            ]},
    interactions=[
            "With opioids it can cause profound sedation and depressed breathing, so reduce both.",
            "Propofol, midazolam and alcohol add to its effect.",
        ],
    contra=[
            "Do not give it after severe hypersensitivity to dextran 40, which the powder contains.",
        ], cautions=[
            "Take care in older or frail patients.",
            "Take care when the airway is difficult.",
        ],
    boxed=[
            "Only trained staff who are not doing the procedure should give it, with continuous monitoring and airway support.",
            "With opioids or other depressants it can cause profound sedation, respiratory depression and death.",
        ],
    admin=[
            "Reconstitute a 20 mg vial with 8.2 mL of sodium chloride 0.9% to make 2.5 mg/mL.",
            "Do not mix it with Ringer's lactate or acetate, because it precipitates.",
        ],
    monitor=[
            "Monitor oxygen saturation, capnography, blood pressure and depth of sedation.",
            "Watch the patient until fully alert.",
        ],
    refs=["r5_byfavo"])

add("levobupivacaine", "Levobupivacaine", "Long-acting amide local anaesthetic",
    [("Onset", "10 to 20 min, depending on the block"), ("Protein binding", "Above 97%"), ("Metabolism", "Liver, CYP3A4 and CYP1A2"), ("Half-life", "About 80 min after IV")],
    ["local-anaesthetic", "awake-craniotomy"],
    summary="The S-form of bupivacaine, with a similar block and somewhat less heart toxicity. It is used for scalp blocks, nerve blocks, epidurals and wound infiltration.",
    adult=[D("Nerve block, infiltration or epidural", ("By the block being done", ["Maximum single dose 150 mg", "Maximum 400 mg in 24 hours", "Reduce in older, frail or small patients"])),
           D("Scalp block for craniotomy", ("Infiltration around scalp nerves", ["2.5 to 5 mg/mL, within the total limit; count any local anaesthetic the surgeon adds"])),
           D("Epidural pain relief", ("Epidural infusion", ["0.625 to 1.25 mg/mL solutions, by unit protocol, within 400 mg in 24 hours"]))],
    paeds=[D("Ilioinguinal or iliohypogastric block, from 6 months (UK label)", ("Infiltration", ["Up to 1.25 mg/kg on each side"]))],
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "Reduce repeat doses in liver disease.",
        ],
    pregnancy=[
            "The 7.5 mg/mL strength must not be used in obstetrics.",
            "Do not use it for paracervical block.",
        ], lactation=[
            "It is compatible with breastfeeding at usual doses.",
        ],
    moa="It blocks voltage-gated sodium channels in nerve membranes, which stops impulses. At low strength it blocks pain fibres before motor fibres.",
    adverse={"common": [
                "With central blocks blood pressure may fall and nausea may occur.",
                "Dizziness may occur.",
            ], "serious": [
                "Local anaesthetic systemic toxicity causes tingling, seizures, arrhythmia and cardiac arrest.",
                "A nerve can be injured, or a spinal block can become total.",
            ]},
    interactions=[
            "Other local anaesthetics and class I antiarrhythmics add to its toxicity.",
            "Strong CYP3A4 or CYP1A2 inhibitors may raise its level.",
        ],
    contra=[
            "Do not give it for IV regional anaesthesia (Bier block).",
            "Do not give it for paracervical block in obstetrics.",
            "Do not give it after hypersensitivity to amide local anaesthetics.",
            "Do not give it by epidural in severe hypotension.",
        ], cautions=[
            "Take care in heart block, liver disease and epilepsy.",
        ],
    admin=[
            "Aspirate before and during the injection, and inject slowly in small steps.",
            "Have 20% lipid emulsion available.",
        ],
    monitor=[
            "During and after the injection check the ECG, blood pressure and speech.",
            "After large blocks observe for at least 30 minutes.",
        ],
    refs=["r5_levobupi", "ga_aoa_last"], check=["The children's and epidural infusion figures were not re-read for this page"])

add("aprepitant", "Aprepitant", "NK1 receptor antagonist antiemetic",
    [("Bioavailability", "About 60%"), ("Time to peak", "3 to 4 h"), ("Metabolism", "Liver, CYP3A4"), ("Half-life", "9 to 13 h")],
    ["ponv-craniotomy"],
    summary="Aprepitant is a long-acting antiemetic that blocks substance P. A single tablet before anaesthesia prevents nausea and vomiting after surgery. It does not sedate or prolong the QT interval, which suits craniotomy.",
    adult=[D("Prevention of postoperative nausea and vomiting", ("Oral", ["40 mg within 3 hours before induction. The 2020 consensus guideline on postoperative nausea and vomiting also lists 80 mg"])),
           D("Prevention of chemotherapy-induced nausea and vomiting", ("Oral", ["125 mg on day 1, one hour before chemotherapy, then 80 mg on days 2 and 3", "With dexamethasone and a 5-HT3 antagonist"]))],
    paeds=[D("Chemotherapy-induced nausea and vomiting, age 12 and over", ("Oral", ["As adults: 125 mg on day 1, then 80 mg on days 2 and 3"]))],
    paeds_note="It is not established for postoperative nausea and vomiting in children.",
    renal=[
            "No dose change is needed.",
        ], hepatic=[
            "No change is needed in mild or moderate impairment. There are few data in severe impairment.",
        ],
    pregnancy=[
            "There are too few data, so avoid it unless it is needed.",
        ], lactation=[
            "There are no data. Weigh the benefit against the risk.",
        ],
    moa="It blocks neurokinin-1 receptors for substance P in the vomiting centre and the nucleus of the solitary tract.",
    adverse={"common": [
                "Tiredness may occur.",
                "Constipation or diarrhoea may occur.",
                "Hiccups and headache may occur.",
            ], "serious": [
                "Hypersensitivity can occur, including anaphylaxis.",
                "Stevens-Johnson syndrome is rare.",
            ]},
    interactions=[
            "With the chemotherapy regimen dexamethasone and methylprednisolone levels rise. Reduce the steroid dose if it is used as an antiemetic.",
            "Hormonal contraceptives work less well for 28 days, so use a back-up method.",
            "With warfarin check the INR 7 to 10 days later.",
            "Pimozide is contraindicated.",
            "Phenytoin, carbamazepine and rifampicin lower its level.",
        ],
    contra=[
            "Do not give it with pimozide.",
            "Do not give it to a patient with hypersensitivity to it.",
        ], cautions=[
            "It has not been studied for vomiting that has already started.",
        ],
    admin=[
            "Give it with or without food, and swallow it whole.",
        ], monitor=[
            "Record nausea scores and use of rescue antiemetics.",
            "Check the INR in patients on warfarin.",
        ],
    refs=["r5_aprepitant", "p3_gan2020"])


# ------------------------------------------------------------------ short records, derived from the pages above
def _dosing(p):
    out = []
    for b in p["adult"]:
        for r in b["routes"]:
            out.append((b["for"] + (" (" + r["route"] + ")" if len(b["routes"]) > 1 else ""), "; ".join(r["lines"])))
    return out


DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"rotigotine": [(NEURO, [("Parkinson's disease", "early and advanced"), ("Restless legs syndrome", "moderate to severe"), ("Parkinson's disease when nil by mouth", "patch instead of tablets; specialist conversion")])],
"selegiline": [(NEURO, [("Parkinson's disease with wearing off", "with levodopa")]), (PSY, [("Major depressive disorder", "transdermal patch, US")])],
"eslicarbazepine": [(NEURO, [("Focal-onset seizures", "alone or as add-on, from age 4 (US)")])],
"rimegepant": [(NEURO, [("Acute migraine", "with or without aura"), ("Prevention of episodic migraine", "every other day")])],
"dihydroergotamine": [(NEURO, [("Acute migraine", "second line; exclude vascular disease"), ("Cluster headache, acute attack", None), ("Status migrainosus", "inpatient protocol")])],
"satralizumab": [(NEURO, [("Neuromyelitis optica spectrum disorder, AQP4 antibody positive", "prevention of attacks")]), ("Ophthalmology", [("Thyroid eye disease", "newer US licence; weight-based dose")])],
"hydroxocobalamin": [(NEURO, [("Subacute combined degeneration, neuropathy or optic neuropathy from B12 deficiency", "treat before results are back"), ("Myeloneuropathy after nitrous oxide use", None)]),
                     (HAEM, [("Pernicious anaemia and other B12-deficiency anaemias", None)]), (EM, [("Cyanide poisoning, including smoke inhalation", "5 g IV")]), ("Nutrition", [("Prevention of deficiency after gastrectomy or ileal resection, or on a strict vegetarian diet", None)])],
"modafinil": [(NEURO, [("Narcolepsy", None), ("Fatigue or sleepiness after brain injury or in multiple sclerosis", "off-label; weak evidence")]), (RESP, [("Residual sleepiness in treated obstructive sleep apnoea", "US licence")]), (PSY, [("Shift-work sleep disorder", "US licence")])],
"lomustine": [(NEURO, [("Recurrent glioblastoma and other gliomas", None), ("Oligodendroglioma", "PCV regimen with radiotherapy")]), (ONC, [("Hodgkin lymphoma after progression", "in combination"), ("Brain metastases", "US label; rarely used now")])],
"vorasidenib": [(NEURO, [("Grade 2 astrocytoma or oligodendroglioma with an IDH1 or IDH2 mutation", "after biopsy or resection; from age 12")])],
"argatroban": [(HAEM, [("Heparin-induced thrombocytopenia", "treatment and prevention of thrombosis")]), (CV, [("PCI in patients with or at risk of HIT", None)]), (NCC, [("Anticoagulation in neurocritical care patients who develop HIT", "after weighing bleeding risk")])],
"polymyxin-b": [(INF, [("Carbapenem-resistant Gram-negative infection", "reserve; with microbiology advice"), ("Bloodstream infection from Pseudomonas aeruginosa and other susceptible bacteria", None)]), (NCC, [("Resistant Gram-negative meningitis or ventriculitis", "intraventricular or intrathecal, with IV")]), ("Ophthalmology", [("Bacterial eye infection", "topical combinations")])],
"flucytosine": [(INF, [("Cryptococcal meningitis", "induction, always in combination"), ("Serious Candida infection, including endocarditis and urinary infection", "in combination")])],
"benzylpenicillin": [(NEURO, [("Meningococcal meningitis", "proven susceptible"), ("Neurosyphilis", "10 to 14 days")]), (INF, [("Susceptible streptococcal endocarditis, sepsis and pneumonia", None), ("Gas gangrene, actinomycosis, leptospirosis, diphtheria", None), ("Tetanus", "metronidazole usually preferred")]), (OBS, [("Prevention of group B streptococcal disease in the newborn", "during labour")])],
"phentolamine": [(ICU, [("Extravasation of noradrenaline or another vasoconstrictor", "infiltrate within 12 h")]), (ENDO, [("Hypertensive episodes in phaeochromocytoma", "before and during surgery"), ("Phentolamine blocking test for phaeochromocytoma", "largely historical")]), (NEURO, [("Severe autonomic dysreflexia after spinal cord injury", "off-label; specialist use")]), ("Dentistry", [("Reversal of soft-tissue numbness after dental anaesthesia", "separate product")])],
"edoxaban": [(CV, [("Stroke prevention in non-valvular atrial fibrillation", "not if CrCl is above 95 mL/min (US)")]), (HAEM, [("Deep vein thrombosis and pulmonary embolism", "after 5 to 10 days of parenteral treatment"), ("Cancer-associated venous thromboembolism", "guideline option")]), (NEURO, [("Secondary prevention after ischaemic stroke with atrial fibrillation", None)])],
"alfentanil": [(ICU, [("Analgesia during induction and maintenance of anaesthesia", None), ("Blunting the response to laryngoscopy", None), ("Monitored anaesthesia care", None)]), (NEURO, [("Skull-pin placement and other brief painful steps in craniotomy", "practice use")])],
"remimazolam": [(ICU, [("Procedural sedation up to 30 minutes", "endoscopy, bronchoscopy"), ("Induction and maintenance of general anaesthesia", "Europe and parts of Asia")])],
"levobupivacaine": [(SURG, [("Nerve block, infiltration and epidural anaesthesia", None), ("Postoperative epidural pain relief", None)]), (NEURO, [("Scalp block for craniotomy, including awake craniotomy", None)]), (OBS, [("Epidural for labour and caesarean section", "not the 7.5 mg/mL strength")]), ("Ophthalmology", [("Peribulbar block", None)])],
"aprepitant": [(SURG, [("Prevention of postoperative nausea and vomiting", "single dose; useful after craniotomy")]), (ONC, [("Prevention of chemotherapy-induced nausea and vomiting", "3-day regimen with dexamethasone and a 5-HT3 antagonist")])],
}

ALERTS = {
"selegiline": [("boxed", "Contraindicated with pethidine: rigidity, agitation, hyperthermia and deaths have been reported. Avoid tramadol, methadone and indirect sympathomimetics such as ephedrine, and tell the anaesthetist before surgery.")],
"dihydroergotamine": [("boxed", "Life-threatening limb and cerebral ischaemia with strong CYP3A4 inhibitors such as clarithromycin, itraconazole and ritonavir."), ("pregnancy", "Contraindicated in pregnancy and breastfeeding.")],
"modafinil": [("pregnancy", "Linked to birth defects, and it weakens hormonal contraception: use another method during treatment and for 1 month after.")],
"lomustine": [("high_alert", "Chemotherapy is an ISMP high-alert class. ONE dose every 6 weeks: fatal overdoses have followed repeated dosing. Dispense a single dose at a time."),
              ("boxed", "Delayed, cumulative marrow suppression 4 to 6 weeks after the dose, which can be fatal."), ("pregnancy", "Can harm the fetus. Effective contraception is needed.")],
"vorasidenib": [("pregnancy", "Can harm the fetus. Hormonal contraception may fail, so use a non-hormonal method.")],
"argatroban": [("high_alert", "Direct thrombin inhibitors are ISMP high-alert medicines. There is no antidote. Check the infusion strength (1 mg/mL) and start at 0.5 micrograms/kg/min in moderate or severe liver impairment.")],
"polymyxin-b": [("boxed", "Kidney injury and neurotoxicity, including respiratory paralysis, especially with neuromuscular blockers."), ("dose_unit", "Dosed in units: 10,000 units is about 1 mg. Not interchangeable with colistin, whose units differ.")],
"flucytosine": [("boxed", "Extreme caution in kidney impairment: the drug builds up and suppresses the marrow. Measure levels.")],
"benzylpenicillin": [("route", "Benzathine and procaine penicillin must never be given IV; mix-ups have caused cardiac arrest. Only aqueous benzylpenicillin is for IV use."), ("dose_unit", "Written in million units in some places and grams in others: 1.2 g is 2 million units.")],
"edoxaban": [("high_alert", "Oral anticoagulants are ISMP high-alert medicines."), ("boxed", "Not for atrial fibrillation when CrCl is above 95 mL/min (US label). Stopping early raises stroke risk. Epidural or spinal haematoma with neuraxial procedures.")],
"alfentanil": [("high_alert", "IV opioids are ISMP high-alert medicines."), ("lasa", "ALFentanil can be confused with fentaNYL, SUFentanil and remifentanil; their strengths differ widely."), ("dose_unit", "Dosed in micrograms.")],
"remimazolam": [("high_alert", "IV sedation agents are ISMP high-alert medicines."), ("boxed", "Needs continuous monitoring by trained staff. Profound sedation and respiratory depression with opioids.")],
"levobupivacaine": [("high_alert", "Epidural and intrathecal medicines are ISMP high-alert."), ("route", "Never give intravenously: seizures and cardiac arrest. Keep 20% lipid emulsion to hand.")],
}

TERMS = {
"rotigotine": ["rotigotine", "Neupro"], "selegiline": ["selegiline"], "eslicarbazepine": ["eslicarbazepine"], "rimegepant": ["rimegepant"],
"dihydroergotamine": ["dihydroergotamine"], "satralizumab": ["satralizumab", "Enspryng"], "hydroxocobalamin": ["hydroxocobalamin", "cyanocobalamin"],
"modafinil": ["modafinil"], "lomustine": ["lomustine", "CCNU", "PCV"], "vorasidenib": ["vorasidenib"], "argatroban": ["argatroban"],
"polymyxin-b": ["polymyxin B"], "flucytosine": ["flucytosine", "5-FC"], "benzylpenicillin": ["benzylpenicillin", "penicillin G"],
"phentolamine": ["phentolamine"], "edoxaban": ["edoxaban"], "alfentanil": ["alfentanil"], "remimazolam": ["remimazolam"],
"levobupivacaine": ["levobupivacaine"], "aprepitant": ["aprepitant"],
}

FAMILIES = [
    ("neurodegen", None, ["rotigotine", "selegiline"]), ("antiseizure", None, ["eslicarbazepine"]), ("migraine", None, ["rimegepant", "dihydroergotamine"]),
    ("neuroimmunology", None, ["satralizumab"]), ("vitamins", None, ["hydroxocobalamin"]),
    ("wakefulness", "Sleep and wakefulness", ["modafinil"]), ("neuro_onc", None, ["lomustine", "vorasidenib"]), ("anticoag", None, ["argatroban", "edoxaban"]),
    ("antimicrobial", None, ["polymyxin-b", "flucytosine", "benzylpenicillin"]), ("vascular", None, ["phentolamine"]), ("opioid", None, ["alfentanil"]),
    ("sedation", None, ["remimazolam"]), ("local", None, ["levobupivacaine"]), ("supportive", None, ["aprepitant"]),
]
