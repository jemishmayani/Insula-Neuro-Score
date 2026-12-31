# -*- coding: utf-8 -*-
"""Round 12 (v0.47): 20 medicines that neurology, neurosurgery and ICU patients often take and that had no page.
Same layout as more_r11_spectrum.py. The doses were read against the cited label or guideline on 31 December 2026; the other
sections follow the same labels but were not re-read line by line, which every page says. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, IMM, ONC, SURG, RENAL, EM

DM = "US prescribing information (DailyMed setid %s)."
SOURCES = {
    "r12_midodrine": "Midodrine hydrochloride tablets, " + DM % "1c2e8707-550f-430f-87f3-4bb3d55f4aba, updated January 2026",
    "r12_midodrine_uk": "Midodrine 2.5 mg tablets, UK summary of product characteristics (emc 101003), updated June 2025.",
    "r12_amlodipine": "Norvasc (amlodipine besylate) tablets, US prescribing information, Pfizer.",
    "r12_telmisartan": "Telmisartan tablets, " + DM % "56a72ddf-c2a2-45ce-91b1-1fcfbff52c10, updated November 2026",
    "r12_fondaparinux": "Arixtra (fondaparinux sodium) injection, US prescribing information, updated January 2025.",
    "r12_levocarnitine": "Levocarnitine injection, " + DM % "cc4da2c3-f939-444d-9b5b-a57b6051c190, updated June 2023",
    "r12_carnitine_vpa": "Levocarnitine antidote pages: Queensland Poisons Information Centre (July 2023) and CIUSSS de la Capitale-Nationale, Quebec.",
    "r12_procarbazine": "Matulane (procarbazine hydrochloride) capsules, US prescribing information, updated October 2026.",
    "r12_procarbazine_cco": "Procarbazine drug monograph (PCV regimen dose), Cancer Care Ontario Drug Formulary.",
    "r12_moxifloxacin": "Moxifloxacin tablets, " + DM % "5c2a9116-d6e4-429e-88bb-bb6bfedac2f0, updated October 2026",
    "r12_moxifloxacin_uk": "Moxifloxacin 400 mg tablets, UK summary of product characteristics (emc 6771).",
    "r12_nitrofurantoin": "Macrobid and Macrodantin (nitrofurantoin) capsules, US prescribing information.",
    "r12_nitrofurantoin_nz": "Macrobid capsules data sheet, Medsafe New Zealand.",
    "r12_pdph": "Uppal V, Russell R, Sondekoppam R, et al. Evidence-based clinical practice guidelines on postdural puncture headache: a consensus report from a multisociety international working group. Reg Anesth Pain Med. 2024;49(7):471-501.",
    "r12_caffeine": "Caffeine and sodium benzoate injection, epocrates dosing record (125 mg caffeine base in each 250 mg of the compound).",
    "r12_neoral": "Neoral (cyclosporine) capsules and oral solution, US prescribing information, Novartis.",
    "r12_escitalopram": "Escitalopram tablets, " + DM % "155e973a-f4ff-4e5a-b937-09f1e106fe39, updated May 2026",
    "r12_sertraline": "Sertraline tablets, " + DM % "205ecf52-8138-44a7-ad9a-b3aa7f4fa11a, updated December 2026",
    "r12_mirtazapine": "Mirtazapine tablets, " + DM % "beaa0678-e4b9-4241-8b08-e69e2e49530f, revised November 2025",
    "r12_risperidone": "Risperidone tablets, " + DM % "43aa2a4f-1123-4f86-800b-9218882f7bcd, updated March 2026",
    "r12_rufinamide": "Banzel (rufinamide) tablets and oral suspension, US prescribing information, Eisai.",
    "r12_carboplatin": "Carboplatin injection, US prescribing information.",
    "r12_carboplatin_cco": "Carboplatin with vincristine for glioma (CRBPVNCR regimen), Cancer Care Ontario.",
    "r12_carboplatin_aep": "Carboplatino, Pediamecum, Asociacion Espanola de Pediatria (paediatric glioma schedule).",
    "r12_siponimod": "Mayzent (siponimod) tablets, US prescribing information, Novartis, 2026.",
    "r12_siponimod_eu": "Mayzent (siponimod) film-coated tablets, EU summary of product characteristics (European Medicines Agency).",
    "r12_tamsulosin": "Tamsulosin hydrochloride capsules, " + DM % "8150a710-aee5-4841-ae1b-7d2e61281a8f, updated July 2025",
    "r12_metformin": "Glucophage (metformin hydrochloride) tablets, " + DM % "4a0166c7-7097-4e4a-9036-6c9a60d08fc6",
    "r12_melatonin": "Circadin (melatonin) 2 mg prolonged-release tablets, EU summary of product characteristics, updated July 2025.",
}
META, PAGES = {}, {}
READ = "Only the dose sections of the label were re-read for this page. Check the rest against the label"


def add(id, name, cls, pk, topics, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", ""); page["check"] = page["check"] + [READ]
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


# ---------------- blood pressure ----------------
add("amlodipine", "Amlodipine", "Dihydropyridine calcium-channel blocker (long-acting)",
    [("Peak", "6 to 12 h"), ("Half-life", "30 to 50 h; longer in older people and liver disease"), ("Protein binding", "About 93%"), ("Metabolism", "Liver, by CYP3A4"), ("Excretion", "Urine, mostly as inactive products")], ["stroke-secondary"],
    summary="Amlodipine is a once-daily tablet for long-term blood pressure control, including after a stroke. It starts slowly and lasts for days, so it is not for an emergency. Swollen ankles are the usual reason to stop. It does not replace nimodipine after subarachnoid haemorrhage.",
    adult=[D("High blood pressure, angina", ("Oral", ["Start 5 mg once a day", "Small, frail or older patients, or liver disease: start 2.5 mg once a day", "Wait 7 to 14 days between increases", "Maximum 10 mg once a day"]))],
    paeds=[D("High blood pressure, 6 to 17 years", ("Oral", ["2.5 to 5 mg once a day"]))], paeds_note="Its effect under 6 years is not known. More than 5 mg a day has not been studied in children.",
    renal=["No change is needed. Dialysis does not remove it."], hepatic=["Start with 2.5 mg once a day and increase slowly."],
    pregnancy=["There are few data. Labetalol and nifedipine are better known."], lactation=["It passes into milk in small amounts. No harm has been reported."],
    moa="It blocks calcium entry into the smooth muscle of arteries, which relaxes them and lowers blood pressure. It has little effect on the heart rate or on conduction.",
    adverse={"common": ["Ankle swelling occurs, more often at higher doses.", "Flushing, headache, palpitations and tiredness may occur."], "serious": ["Low blood pressure can occur, mainly in severe aortic stenosis.", "Angina can worsen when it is started or increased, rarely."]},
    interactions=["Simvastatin: do not exceed 20 mg a day.", "Strong CYP3A4 inhibitors, such as clarithromycin and itraconazole, raise its level.", "Carbamazepine, phenytoin, phenobarbital and rifampicin may lower its level.", "It can raise ciclosporin and tacrolimus levels."],
    contra=["Do not give it in allergy to amlodipine."], cautions=["Take care in severe aortic stenosis.", "It cannot be adjusted quickly in unstable patients. Use a short-acting IV medicine instead."],
    admin=["Give it at the same time each day, with or without food.", "The tablet can be crushed for a feeding tube."], monitor=["Follow blood pressure after 1 to 2 weeks and look for ankle swelling."], refs=["r12_amlodipine"])

add("telmisartan", "Telmisartan", "Angiotensin II receptor blocker (ARB)",
    [("Half-life", "About 24 h"), ("Protein binding", "Over 99.5%"), ("Metabolism", "Joined to glucuronide; not by CYP enzymes"), ("Excretion", "Over 97% in faeces through bile")], ["stroke-secondary"],
    summary="Telmisartan is a once-daily tablet for blood pressure, much used in India after stroke and in diabetes. It must not be taken in pregnancy. Check potassium and creatinine after starting it. Stop it when the patient is dehydrated or in shock.",
    adult=[D("High blood pressure", ("Oral", ["Start 40 mg once a day", "If the patient is dry or on a diuretic, start with 20 mg", "Usual range 40 to 80 mg once a day"])), D("To lower heart and stroke risk when an ACE inhibitor is not tolerated", ("Oral", ["80 mg once a day"]))],
    paeds_note="Safety in children is not established.", renal=["No change to the first dose. Watch potassium and creatinine closely.", "Dialysis does not remove it, and low blood pressure is more likely."], hepatic=["Start low and increase slowly in blocked bile flow or liver disease."],
    pregnancy=["Stop it as soon as pregnancy is known. It can injure or kill the fetus."], lactation=["The US label advises against breastfeeding while taking it."],
    moa="It blocks the AT1 receptor, so angiotensin II can no longer narrow arteries or release aldosterone.",
    adverse={"common": ["Back pain, sinusitis and diarrhoea may occur."], "serious": ["High potassium can occur.", "Kidney failure can follow in narrowed kidney arteries or dehydration.", "Angioedema can occur, rarely."]},
    interactions=["Do not combine it with an ACE inhibitor.", "Do not give aliskiren with it in diabetes.", "Potassium, spironolactone and heparin raise potassium further.", "NSAIDs weaken it and can harm the kidneys.", "It raises digoxin and lithium levels."],
    contra=["Do not give it in pregnancy.", "Do not give it in allergy to telmisartan.", "Do not give it with aliskiren in diabetes."], cautions=["Correct dehydration before starting it.", "It can cause marked low blood pressure under anaesthesia. Many teams stop it 24 hours before surgery."],
    admin=["Give it with or without food.", "Keep the tablet in its strip until use, because it takes up moisture."], monitor=["Check creatinine and potassium before starting and after 1 to 2 weeks."], refs=["r12_telmisartan"])

add("midodrine", "Midodrine", "Oral alpha-1 agonist (prodrug)",
    [("Bioavailability", "93% as the active form, desglymidodrine"), ("Peak effect", "About 1 h"), ("Duration", "2 to 3 h"), ("Half-life", "Active form 3 to 4 h"), ("Excretion", "Urine; the active form is secreted by the kidney")], ["sci-acute"],
    summary="Midodrine raises blood pressure for 2 to 3 hours after each tablet. In neuroscience it is used for falls in blood pressure on standing, as after spinal cord injury or in autonomic failure. It is also used, off-label, to help patients come off a vasopressor. The main danger is high blood pressure when lying flat, so the last dose is at least 4 hours before bed.",
    adult=[D("Low blood pressure on standing", ("Oral", ["Start 2.5 mg three times a day", "Increase each week as needed", "Usual full dose 10 mg three times a day, about every 4 hours while upright", "Maximum 30 mg a day in most patients"])),
           D("Weaning from an IV vasopressor (off-label)", ("Oral or by tube", ["10 mg every 8 hours, adjusted to blood pressure", "Trials disagree on whether it shortens the ICU stay"]))],
    paeds_note="Safety in children is not established.", renal=["Start with 2.5 mg a dose, because the active form is cleared by the kidney.", "Do not use it in acute kidney disease. It is removed by dialysis."], hepatic=["There are few data. Use it with care."],
    pregnancy=["There are no good data. Use it only if clearly needed."], lactation=["It is not known whether it passes into milk."],
    moa="The body changes it into desglymidodrine, which tightens arteries and veins through alpha-1 receptors. It does not cross into the brain and does not speed the heart.",
    adverse={"common": ["Goose bumps and tingling or itching of the scalp are usual.", "Trouble passing urine may occur."], "serious": ["Systolic pressure above 200 mmHg when lying flat was seen in 22% of patients on 10 mg.", "A slow pulse can occur by reflex."]},
    interactions=["Other vasoconstrictors, decongestants and ergots add to the rise in pressure.", "Fludrocortisone adds to high pressure when lying flat.", "Digoxin and beta-blockers add to a slow pulse.", "Alpha-blockers, such as tamsulosin, oppose it."],
    contra=["Do not give it in severe heart disease, acute kidney disease or retention of urine.", "Do not give it in phaeochromocytoma or thyrotoxicosis.", "Do not give it if pressure is already high when lying flat."],
    cautions=["In cord injury above T6, a sudden high pressure may be autonomic dysreflexia. Look for a blocked catheter first."],
    admin=["Give it while the patient is up, such as morning, midday and late afternoon.", "Do not give it within 4 hours of bedtime.", "Raise the head of the bed at night."], monitor=["Measure blood pressure lying and standing.", "Look for a full bladder."], boxed=["High blood pressure when lying flat. Continue it only if the patient feels clearly better."], refs=["r12_midodrine", "r12_midodrine_uk"], check=["The dose for vasopressor weaning comes from practice and trials, and not from a label"])

# ---------------- clotting ----------------
add("fondaparinux", "Fondaparinux", "Synthetic factor Xa inhibitor (injected)",
    [("Bioavailability", "100% under the skin"), ("Peak", "About 2 h"), ("Half-life", "17 to 21 h"), ("Excretion", "Unchanged in urine")], ["vte-neuro"],
    summary="Fondaparinux prevents and treats clots with one injection a day. It is chosen most often when heparin has caused low platelets. Its long half-life and the lack of a true antidote make it a poor choice near brain or spine surgery. The kidney clears it, so it is not used below a clearance of 30 mL/min.",
    adult=[D("Preventing deep vein thrombosis", ("Under the skin", ["2.5 mg once a day", "First dose no earlier than 6 to 8 hours after surgery, once bleeding has stopped", "Usual course 5 to 9 days", "Do not use for prevention under 50 kg"])),
           D("Treating deep vein thrombosis or pulmonary embolism", ("Under the skin", ["Under 50 kg: 5 mg once a day", "50 to 100 kg: 7.5 mg once a day", "Over 100 kg: 10 mg once a day", "Give for at least 5 days, until warfarin has the INR at 2 to 3"]))],
    paeds=[D("Treating venous thrombosis, 10 kg and over", ("Under the skin", ["0.1 mg/kg once a day, up to 7.5 mg a day"]))], paeds_note="Confirm the child's dose and age limits with a haematologist.",
    renal=["CrCl 30 to 50 mL/min: use it with care, because it builds up.", "CrCl under 30 mL/min: do not use it."], hepatic=["No change in mild or moderate disease. Watch for bleeding in severe disease."],
    pregnancy=["Small amounts cross the placenta. It is used by specialists when heparin cannot be given."], lactation=["It is not known whether it passes into milk."],
    moa="It binds antithrombin and makes it block factor Xa about 300 times faster. It does not act on thrombin, and it very rarely causes low platelets.",
    adverse={"common": ["Bleeding is the main side effect.", "Anaemia and bruising may occur."], "serious": ["Bleeding into the brain or around the spinal cord can occur.", "Low platelets can occur, rarely."]},
    interactions=["Antiplatelets, NSAIDs and other anticoagulants add to bleeding."], contra=["Do not give it with active major bleeding.", "Do not give it when CrCl is under 30 mL/min.", "Do not give it in bacterial endocarditis."],
    cautions=["Protamine does not reverse it. For severe bleeding, ask a haematologist early about factor concentrates.", "After an intracranial bleed or craniotomy, most teams choose a shorter-acting heparin."],
    admin=["Inject it under the skin of the abdomen, and change the site each day.", "Do not push the air bubble out of the prefilled syringe.", "Do not inject it into muscle."], monitor=["Follow creatinine, haemoglobin and platelets.", "Routine clotting tests do not measure it. Use an anti-Xa test made for fondaparinux."],
    boxed=["Bleeding around the spinal cord can follow spinal or epidural anaesthesia or lumbar puncture, with lasting paralysis."], refs=["r12_fondaparinux"], check=["Time to wait before a lumbar puncture or spinal anaesthesia: follow your regional anaesthesia guideline"])

# ---------------- infection ----------------
add("moxifloxacin", "Moxifloxacin", "Fluoroquinolone antibacterial",
    [("Bioavailability", "About 90%"), ("Half-life", "About 12 h"), ("CSF", "Enters well"), ("Metabolism", "Liver, by conjugation; not by CYP enzymes"), ("Excretion", "Urine and faeces")], ["tb-meningitis"],
    summary="Moxifloxacin matters in neurology because it enters the CSF well and acts on tuberculosis. Specialists use it in tuberculous meningitis when the strain is resistant or the usual drugs are not tolerated. It lengthens the QT interval, can cause seizures, and worsens myasthenia gravis. It is not reliable for urine infection.",
    adult=[D("Bacterial infection with a sensitive germ", ("Oral or IV", ["400 mg once a day", "Length depends on the site: 5 to 21 days"])), D("Tuberculous meningitis, resistant strain or intolerance (specialist use, off-label)", ("Oral or IV", ["400 mg once a day", "800 mg once a day has been used in trials, because rifampicin lowers the level"]))],
    paeds_note="It is not licensed under 18 years. In resistant tuberculosis a specialist sets the child's dose.", renal=["No change is needed, on dialysis too."], hepatic=["The US label advises no change. The UK label advises against it in severe liver disease."],
    pregnancy=["Avoid it, except for resistant tuberculosis on specialist advice."], lactation=["Avoid it. It probably passes into milk."],
    moa="It blocks DNA gyrase and topoisomerase IV, so bacteria cannot copy their DNA.",
    adverse={"common": ["Nausea, diarrhoea, headache and dizziness occur in 3% or more."], "serious": ["QT prolongation and torsades can occur.", "Seizures, confusion and raised intracranial pressure can occur.", "Tendon rupture and lasting neuropathy can occur.", "Liver injury, low or high glucose, and aortic tear can occur."]},
    interactions=["Avoid it with other medicines that lengthen the QT interval, such as amiodarone, haloperidol and ondansetron in high dose.", "Rifampicin lowers its level.", "Antacids, iron, zinc and sucralfate block its absorption. Give it 4 hours before or 8 hours after them.", "It can raise the INR with warfarin."],
    contra=["Do not give it in allergy to any fluoroquinolone.", "Do not give it with a long QT interval or uncorrected low potassium."], cautions=["Avoid it in myasthenia gravis.", "Take care in epilepsy, because it lowers the seizure threshold."],
    admin=["Give each IV dose over 60 minutes.", "It can be given with or without food."], monitor=["Check the ECG, potassium and magnesium before and during a long course.", "Follow liver tests."],
    boxed=["Tendon rupture, neuropathy, effects on the brain, and worsening of myasthenia gravis."], refs=["r12_moxifloxacin", "r12_moxifloxacin_uk"], check=["The dose in tuberculous meningitis is not settled. Use the national programme's regimen and a specialist"])

add("nitrofurantoin", "Nitrofurantoin", "Urinary antibacterial",
    [("Urine", "High levels, about 35 to 40% of the dose"), ("Blood", "Too low to treat infection outside the bladder"), ("Half-life", "Under 1 h")], [],
    summary="Nitrofurantoin treats infection of the bladder only, by mouth. It is useful in catheterised and spinal injury patients, because many resistant E. coli are still sensitive. It does not treat kidney infection or sepsis. It can cause neuropathy, so avoid it when the kidneys are weak or a neuropathy is already present.",
    adult=[D("Bladder infection", ("Oral", ["Modified-release capsule: 100 mg twice a day for 5 to 7 days", "Ordinary capsule: 50 to 100 mg four times a day for 7 days"])), D("Preventing repeated infection", ("Oral", ["50 to 100 mg at night"]))],
    paeds=[D("Bladder infection, over 1 month", ("Oral, ordinary form", ["5 to 7 mg/kg a day in 4 divided doses, up to 400 mg a day"])), D("Prevention, over 1 month", ("Oral, ordinary form", ["1 to 2 mg/kg a day in 1 or 2 doses, up to 100 mg a day"]))], paeds_note="Do not give it under 1 month of age.",
    renal=["The label says not to use it when CrCl is under 60 mL/min.", "Many guidelines allow a short course down to 30 to 45 mL/min."], hepatic=["Do not give it after jaundice from an earlier course."],
    pregnancy=["Do not give it from 38 weeks or in labour, because the baby's red cells can break down."], lactation=["Small amounts pass into milk. Avoid it with a baby under 1 month or with G6PD deficiency."],
    moa="Bacteria change it into reactive forms that damage their own DNA, ribosomes and enzymes. Several targets are hit at once, so resistance is uncommon.",
    adverse={"common": ["Nausea and loss of appetite are common.", "The urine turns brown."], "serious": ["Fever, cough and breathlessness can start within days. Long use can scar the lungs.", "Neuropathy can be severe and lasting.", "Hepatitis can occur.", "Red cell breakdown can occur in G6PD deficiency."]},
    interactions=["Magnesium trisilicate antacids reduce its absorption.", "Probenecid raises its blood level and lowers its urine level."], contra=["Do not give it with little or no urine output.", "Do not give it in G6PD deficiency.", "Do not give it under 1 month of age or at the end of pregnancy."],
    cautions=["Proteus, Pseudomonas and Serratia are resistant.", "Bacteria in the urine of a catheterised patient without symptoms do not need treatment."], admin=["Give it with food, which improves absorption and reduces nausea."], monitor=["On long courses, ask about breathlessness and tingling, and check liver tests and creatinine."], refs=["r12_nitrofurantoin", "r12_nitrofurantoin_nz"])

# ---------------- antidote, headache ----------------
add("levocarnitine", "Levocarnitine", "Carnitine replacement; antidote in valproate toxicity",
    [("Protein binding", "None"), ("Metabolism", "Little after an IV dose"), ("Excretion", "Mostly unchanged in urine"), ("Dialysis", "Removed easily")], [],
    summary="Levocarnitine carries fatty acids into mitochondria. Valproate uses it up, which can raise ammonia and cause drowsiness or coma. It is given for valproate poisoning or for valproate encephalopathy with high ammonia, along with stopping valproate. The evidence is limited, so speak to a poisons centre. Severe poisoning may need dialysis.",
    adult=[D("Valproate poisoning or encephalopathy with high ammonia (off-label)", ("IV", ["Loading dose 100 mg/kg, up to 6 g", "Then 50 mg/kg every 8 hours, up to 3 g a dose", "Another regimen: 15 mg/kg every 4 hours after the same loading dose", "Continue until ammonia falls and the patient wakes"])), D("Carnitine deficiency", ("IV", ["50 mg/kg a day, divided every 4 to 6 hours in a crisis"])), D("On dialysis", ("IV, after each session", ["10 to 20 mg/kg dry weight"]))],
    paeds=[D("Valproate poisoning or encephalopathy with high ammonia (off-label)", ("IV", ["Loading dose 100 mg/kg, up to 6 g", "Then 15 mg/kg every 4 hours"])), D("Carnitine deficiency", ("IV", ["50 mg/kg a day, divided every 4 to 6 hours in a crisis"]))], paeds_note="Children under 2 years on several antiseizure medicines are at the highest risk of valproate toxicity.",
    renal=["Give the dialysis dose after each session.", "Long use of high oral doses is not advised in kidney failure."], hepatic=["No change is described."],
    pregnancy=["Animal studies showed no harm. Do not delay it in poisoning."], lactation=["It is a normal part of milk."],
    moa="It carries long-chain fatty acids across the inner mitochondrial membrane and helps to clear toxic valproate products. This lets the urea cycle remove ammonia again.",
    adverse={"common": ["Nausea, vomiting and diarrhoea may occur.", "A fishy body smell may occur."], "serious": ["More seizures have been reported in people with epilepsy.", "Allergy can occur, rarely."]},
    interactions=["It may raise the INR with warfarin."], contra=["None is listed in the US label. Do not give it after an earlier allergic reaction."], cautions=["High ammonia without symptoms on valproate does not always need treatment. Treat the patient and not the number."],
    admin=["Give it undiluted over 2 to 3 minutes, or in 0.9% saline over 10 to 30 minutes.", "The 1 g vial holds 5 mL (200 mg/mL)."], monitor=["Follow ammonia, valproate level, liver tests, lactate, glucose and alertness."], refs=["r12_levocarnitine", "r12_carnitine_vpa"], check=["Regimens differ between poisons centres. Agree the dose with one"])

add("caffeine", "Caffeine", "Methylxanthine; adenosine receptor blocker",
    [("Absorption", "Nearly complete; peak 30 to 60 min"), ("Half-life", "About 5 h in adults; much longer in newborns and late pregnancy"), ("Metabolism", "Liver, by CYP1A2")], ["low-pressure-headache"],
    summary="Caffeine is offered in the first day of a headache after lumbar puncture, spinal anaesthesia or an accidental dural puncture, with simple painkillers. It eases the pain for a while but does not close the leak. A blood patch is the treatment when the headache is severe. Count all the coffee, tea and tablets when adding up the daily dose.",
    adult=[D("Headache after dural puncture, first 24 hours", ("Oral", ["Up to 300 mg a dose", "No more than 900 mg in 24 hours", "Breastfeeding: no more than 200 mg in 24 hours"])), D("The same, when the patient cannot drink (off-label)", ("IV, caffeine sodium benzoate", ["500 mg of the compound once, which holds 250 mg of caffeine", "Usually in 1 litre of 0.9% saline over 1 hour", "It can be repeated once after 4 hours"]))],
    paeds_note="Caffeine citrate for apnoea of prematurity is a different product with its own dose. It is not covered here.", renal=["No change is described."], hepatic=["It lasts longer in liver disease. Use less."],
    pregnancy=["Keep the total from all sources under 200 mg a day."], lactation=["Keep the total under 200 mg a day, and watch the baby for poor sleep."],
    moa="It blocks adenosine receptors. In the brain this narrows vessels that have widened to make up for lost CSF.",
    adverse={"common": ["Poor sleep, tremor, palpitations and passing more urine may occur."], "serious": ["Seizures and fast heart rhythms can occur with high doses."]},
    interactions=["Ciprofloxacin and fluvoxamine raise its level.", "It adds to other stimulants and to theophylline.", "It can lower lithium levels."], contra=["Avoid it with uncontrolled seizures or a serious fast heart rhythm."],
    cautions=["Take care in epilepsy and in high blood pressure of pregnancy.", "A headache that is not worse on standing, a fever, a focal sign or a seizure needs imaging, for venous thrombosis among others."],
    admin=["A cup of coffee holds roughly 80 to 100 mg. Tablets are more exact.", "Avoid evening doses."], monitor=["Ask about sleep and palpitations.", "Review the headache each day, and offer a blood patch if the patient cannot function."], refs=["r12_pdph", "r12_caffeine"], check=["The evidence for benefit is weak and short-lived", "The IV form is hard to find in India"])

# ---------------- mood, behaviour, sleep ----------------
SUI = "Antidepressants raise suicidal thoughts in people under 25. Watch closely in the first weeks and after a dose change."
add("escitalopram", "Escitalopram", "Selective serotonin reuptake inhibitor (SSRI)",
    [("Peak", "About 5 h"), ("Half-life", "27 to 32 h; about 50% longer in older people"), ("Protein binding", "About 56%"), ("Metabolism", "Liver, by CYP2C19, CYP3A4 and CYP2D6")], [],
    summary="Escitalopram treats depression and anxiety, both common after stroke, head injury, epilepsy and Parkinson's disease. It has few interactions, which helps in patients on many medicines. It can lower sodium, lengthen the QT interval, and add to bleeding with an antiplatelet. Its benefit takes 2 to 4 weeks.",
    adult=[D("Depression or generalised anxiety", ("Oral", ["10 mg once a day", "May increase to 20 mg after at least 1 week", "Maximum 20 mg once a day", "Over 65 years: 10 mg once a day"]))],
    paeds=[D("Depression from 12 years, generalised anxiety from 7 years", ("Oral", ["10 mg once a day, up to 20 mg"]))], paeds_note="Start and follow it with a child psychiatrist.",
    renal=["No change in mild or moderate disease. Take care when CrCl is under 20 mL/min."], hepatic=["10 mg once a day."], pregnancy=["Weigh the risk of untreated depression. Late use can cause breathing trouble and jitteriness in the newborn."], lactation=["It passes into milk. Watch the baby for sleepiness and poor feeding."],
    moa="It blocks the serotonin transporter, so more serotonin stays in the synapse. It is the active half of citalopram.",
    adverse={"common": ["Nausea, poor sleep or sleepiness, sweating and sexual problems may occur."], "serious": ["Low sodium can occur, mostly in older people and with diuretics.", "Bleeding can occur.", "QT prolongation can occur with higher doses.", "Serotonin syndrome can occur with other serotonergic medicines."]},
    interactions=["Never give it with an MAO inhibitor or within 14 days of one. Linezolid and IV methylene blue count as MAO inhibitors.", "Pimozide must not be given with it.", "Tramadol, triptans, fentanyl and lithium add to serotonin effects.", "Aspirin, NSAIDs and anticoagulants add to bleeding.", "Omeprazole and cimetidine raise its level."],
    contra=["Do not give it with an MAO inhibitor or pimozide.", "Do not give it in allergy to citalopram."], cautions=["Low sodium matters after subarachnoid haemorrhage and pituitary surgery. Check it early.", "Seizures are uncommon, but watch in epilepsy."],
    admin=["Give it once a day, with or without food.", "Stop it slowly over weeks, never suddenly."], monitor=["Check sodium after 2 to 4 weeks in older patients.", "Take an ECG if there is heart disease or another QT medicine."], boxed=[SUI], refs=["r12_escitalopram"])

add("sertraline", "Sertraline", "Selective serotonin reuptake inhibitor (SSRI)",
    [("Peak", "4.5 to 8.5 h"), ("Half-life", "About 24 h"), ("Protein binding", "98%"), ("Metabolism", "Liver, by several enzymes")], [],
    summary="Sertraline treats depression, anxiety, panic, obsessive-compulsive disorder and post-traumatic stress. It is often preferred when there is heart disease or stroke, because it has less effect on the QT interval than escitalopram. Like all SSRIs it can lower sodium and add to bleeding.",
    adult=[D("Depression, obsessive-compulsive disorder", ("Oral", ["Start 50 mg once a day", "Increase by 25 to 50 mg each week if needed", "Maximum 200 mg a day"])), D("Panic, post-traumatic stress, social anxiety", ("Oral", ["Start 25 mg once a day, then 50 mg after 1 week", "Maximum 200 mg a day"]))],
    paeds=[D("Obsessive-compulsive disorder", ("Oral", ["6 to 12 years: start 25 mg once a day", "13 to 17 years: start 50 mg once a day", "Maximum 200 mg a day"]))], paeds_note="It is licensed in children only for obsessive-compulsive disorder.",
    renal=["No change is needed."], hepatic=["Mild disease: half the usual dose.", "Moderate or severe disease: not advised."], pregnancy=["Weigh the risk of untreated depression. Late use can cause breathing trouble in the newborn."], lactation=["Very little passes into milk. It is often the first choice."],
    moa="It blocks the serotonin transporter, so more serotonin stays in the synapse. It has a weak effect on dopamine.",
    adverse={"common": ["Nausea, loose stools, tremor, sweating and sexual problems may occur."], "serious": ["Low sodium can occur.", "Bleeding can occur.", "Serotonin syndrome can occur.", "Seizures can occur, rarely."]},
    interactions=["Never give it with an MAO inhibitor or within 14 days of one. Linezolid and IV methylene blue count as MAO inhibitors.", "Pimozide must not be given with it.", "Tramadol, triptans and lithium add to serotonin effects.", "Aspirin, NSAIDs and anticoagulants add to bleeding.", "Phenytoin levels may rise."],
    contra=["Do not give it with an MAO inhibitor or pimozide."], cautions=["Check sodium early after brain injury or pituitary surgery.", "It can start mania in bipolar disorder."],
    admin=["Give it once a day, morning or evening.", "Dilute the oral concentrate just before use.", "Stop it slowly over weeks."], monitor=["Check sodium after 2 to 4 weeks in older patients.", "Review mood and suicidal thoughts in the first month."], boxed=[SUI], refs=["r12_sertraline"])

add("mirtazapine", "Mirtazapine", "Noradrenergic and specific serotonergic antidepressant",
    [("Bioavailability", "About 50%"), ("Peak", "About 2 h"), ("Half-life", "20 to 40 h"), ("Protein binding", "About 85%"), ("Metabolism", "Liver, by CYP2D6, CYP1A2 and CYP3A4")], [],
    summary="Mirtazapine treats depression and also helps sleep and appetite. This makes it useful in thin, sleepless patients after stroke, cancer or long illness. It causes less nausea and fewer sexual problems than an SSRI. Weight gain and morning drowsiness are the price.",
    adult=[D("Depression", ("Oral", ["Start 15 mg once a day at night", "Increase no faster than every 1 to 2 weeks", "Maximum 45 mg once a day"]))],
    paeds_note="It is not approved in children.", renal=["Clearance falls by about 30% in moderate and 50% in severe disease. Increase slowly."], hepatic=["Clearance falls by about 30%. Increase slowly."], pregnancy=["Data are limited but do not show a clear risk of defects."], lactation=["Small amounts pass into milk. Watch the baby for sleepiness."],
    moa="It blocks alpha-2 receptors, which releases more noradrenaline and serotonin. It also blocks 5-HT2, 5-HT3 and histamine H1 receptors, which explains the sleep, appetite and lack of nausea.",
    adverse={"common": ["Sleepiness, hunger, weight gain and dizziness are the most common."], "serious": ["Very low white cells can occur, rarely.", "Low sodium can occur.", "A severe drug rash with organ damage (DRESS) can occur.", "QT prolongation can occur in overdose or with other QT medicines."]},
    interactions=["Never give it with an MAO inhibitor or within 14 days of one.", "Carbamazepine, phenytoin and rifampicin lower its level.", "Cimetidine and strong CYP3A inhibitors raise it.", "Benzodiazepines and alcohol add to drowsiness.", "It can raise the INR with warfarin."],
    contra=["Do not give it with an MAO inhibitor."], cautions=["Take care in delirium and in a patient at risk of falls.", "It can start mania in bipolar disorder."],
    admin=["Give it at night.", "Lower doses can be more sedating than higher ones.", "Stop it slowly."], monitor=["Follow weight and sodium.", "Check a blood count if there is fever or a sore throat."], boxed=[SUI], refs=["r12_mirtazapine"])

add("risperidone", "Risperidone", "Second-generation antipsychotic",
    [("Bioavailability", "About 70%"), ("Half-life", "About 20 h with its active form"), ("Protein binding", "About 90%"), ("Metabolism", "Liver, by CYP2D6, to 9-hydroxyrisperidone"), ("Excretion", "Urine")], [],
    summary="Risperidone treats schizophrenia, mania and severe irritability in autism. In neurology it is used in low doses for short periods when agitation is dangerous. It blocks dopamine strongly, so avoid it in Parkinson's disease and Lewy body dementia. In older people with dementia it raises the risk of stroke and death.",
    adult=[D("Schizophrenia", ("Oral", ["Start 2 mg a day, in 1 or 2 doses", "Usual range 4 to 8 mg a day", "Increase by 1 to 2 mg a day at least 24 hours apart"])), D("Mania", ("Oral", ["Start 2 to 3 mg once a day", "Range 1 to 6 mg a day"])), D("Frail or older patients", ("Oral", ["Start 0.5 mg twice a day, or less"]))],
    paeds=[D("Irritability in autism, 5 years and older", ("Oral", ["Under 20 kg: start 0.25 mg a day, then 0.5 mg a day after 4 days", "20 kg and over: start 0.5 mg a day, then 1 mg a day after 4 days", "Range 0.5 to 3 mg a day"]))], paeds_note="It needs a specialist. Do not use it in autism under 15 kg without advice.",
    renal=["CrCl under 30 mL/min: start 0.5 mg twice a day. Above 1.5 mg twice a day, wait at least a week between steps."], hepatic=["Severe disease: start 0.5 mg twice a day and increase slowly."], pregnancy=["Late use can cause stiffness, tremor and poor feeding in the newborn."], lactation=["It passes into milk. Watch the baby for sleepiness and stiffness."],
    moa="It blocks dopamine D2 and serotonin 5-HT2A receptors. It also blocks alpha-1 receptors, which lowers blood pressure on standing.",
    adverse={"common": ["Stiffness, restlessness, tremor, sleepiness and weight gain are common.", "Prolactin rises, with breast changes or loss of periods."], "serious": ["Stroke and death can occur in older people with dementia.", "Neuroleptic malignant syndrome can occur.", "Tardive dyskinesia can occur with long use.", "Seizures and low white cells can occur."]},
    interactions=["Carbamazepine and other enzyme inducers lower its level by about half.", "Fluoxetine and paroxetine raise its level.", "It opposes levodopa and dopamine agonists.", "Other QT medicines and sedatives add to its effects."],
    contra=["Do not give it in allergy to risperidone or paliperidone."], cautions=["Avoid it in Parkinson's disease and Lewy body dementia.", "It confuses the follow-up of a prolactinoma, because it raises prolactin.", "Take care in epilepsy and after a stroke."],
    admin=["Give it with or without food.", "Use the lowest dose for the shortest time in agitation."], monitor=["Follow weight, glucose, lipids and movement signs.", "Check blood pressure lying and standing."], boxed=["Older people with dementia-related psychosis have a higher risk of death on antipsychotics. It is not approved for this use in the US."], refs=["r12_risperidone"])

add("melatonin", "Melatonin", "Pineal hormone; sleep and body-clock medicine",
    [("Bioavailability", "About 15%, and varies widely"), ("Half-life", "About 45 min plain; 3.5 to 4 h prolonged-release"), ("Metabolism", "Liver, by CYP1A2")], [],
    summary="Melatonin helps to set the body clock. It is used for poor sleep in older people, for acting out dreams (REM sleep behaviour disorder), and for sleep trouble in children with autism or cerebral palsy. It is safer than a benzodiazepine in hospital. Trials do not show clearly that it prevents delirium.",
    adult=[D("Poor sleep, 55 years and older", ("Oral, prolonged-release", ["2 mg once a day, 1 to 2 hours before bed and after food", "For up to 13 weeks"])), D("REM sleep behaviour disorder (off-label)", ("Oral", ["Start 3 mg at night", "Increase by 3 mg steps, up to 15 mg"]))],
    paeds_note="It is widely used in children with autism or cerebral palsy, with products and doses that differ. Follow a paediatric formulary.", renal=["It has not been studied. Use it with care."], hepatic=["It is not advised in liver disease, because the level rises."], pregnancy=["It is not advised, for lack of data."], lactation=["It is not advised, for lack of data."],
    moa="It acts on MT1 and MT2 receptors in the body clock of the hypothalamus, and signals that it is night.",
    adverse={"common": ["Headache, sleepiness and vivid dreams may occur."], "serious": ["Serious effects are rare."]},
    interactions=["Fluvoxamine raises its level greatly. Do not combine them.", "Oestrogens and quinolones raise its level.", "Carbamazepine, rifampicin and smoking lower it.", "Alcohol, benzodiazepines and zolpidem add to drowsiness."],
    contra=["Do not give it in allergy to melatonin."], cautions=["Many products are sold as supplements, and the true content varies.", "Reports in epilepsy conflict. Watch seizure control."],
    admin=["Swallow the prolonged-release tablet whole.", "Give it at the same time each night, with the lights low and screens off."], monitor=["Review the need after 3 weeks."], refs=["r12_melatonin"], check=["The dose for REM sleep behaviour disorder comes from practice and small trials"])

# ---------------- epilepsy ----------------
add("rufinamide", "Rufinamide", "Antiseizure medicine (triazole; sodium channel)",
    [("Absorption", "At least 85% with food"), ("Peak", "4 to 6 h"), ("Half-life", "6 to 10 h"), ("Metabolism", "By carboxylesterases; not by CYP enzymes"), ("Excretion", "Urine, as an inactive product")], ["epilepsy-asm"],
    summary="Rufinamide is added to other medicines in Lennox-Gastaut syndrome. It works best on drop attacks. It must be taken with food. Unusually, it shortens the QT interval, so it is not given in familial short QT syndrome. Valproate raises its level, so start lower.",
    adult=[D("Lennox-Gastaut syndrome, add-on", ("Oral, with food", ["Start 400 to 800 mg a day in 2 divided doses", "Increase by 400 to 800 mg every other day", "Maximum 3200 mg a day", "On valproate: start below 400 mg a day"]))],
    paeds=[D("Lennox-Gastaut syndrome, 1 year and older, add-on", ("Oral, with food", ["Start 10 mg/kg a day in 2 divided doses", "Increase by 10 mg/kg a day every other day", "Target 45 mg/kg a day in 2 divided doses, up to 3200 mg a day", "On valproate: start below 10 mg/kg a day"]))],
    renal=["No change is needed. Dialysis removes about 30%, so the dose may need to be raised on those days."], hepatic=["Use it with care in mild or moderate disease.", "It is not advised in severe disease."], pregnancy=["Data are few. Discuss it before pregnancy, and give folic acid."], lactation=["It probably passes into milk."],
    moa="It keeps sodium channels in their inactive state for longer, which limits repeated firing.",
    adverse={"common": ["Sleepiness, headache, dizziness, tiredness and nausea occur in 10% or more."], "serious": ["The QT interval shortens.", "A severe allergic reaction with rash, fever and organ damage can occur.", "Suicidal thoughts can occur, as with all antiseizure medicines."]},
    interactions=["Valproate raises its level by up to 70%, most in children.", "Phenytoin, carbamazepine, phenobarbital and primidone lower its level.", "It weakens hormonal contraceptives.", "It can raise phenytoin levels."],
    contra=["Do not give it in familial short QT syndrome."], cautions=["Take care with other medicines that shorten the QT interval, such as digoxin.", "Never stop it suddenly."],
    admin=["Always give it with food.", "Tablets can be halved or crushed. Shake the suspension (40 mg/mL)."], monitor=["Follow seizures, sleepiness and rash.", "Take an ECG before starting if there is a family history of sudden death."], refs=["r12_rufinamide"])

# ---------------- tumours ----------------
add("procarbazine", "Procarbazine", "Alkylating agent; weak MAO inhibitor",
    [("Absorption", "Rapid and complete"), ("Half-life", "About 1 h"), ("CSF", "Reaches the same level as blood quickly"), ("Metabolism", "Liver, to active products"), ("Excretion", "Urine, about 70% in 24 h")], ["neuro-oncology"],
    summary="Procarbazine is the P in PCV, given with lomustine and vincristine for oligodendroglioma and some other gliomas. It enters the brain well. It is also a weak MAO inhibitor, so some foods, alcohol and many medicines are unsafe with it. Low blood counts and a rash are the common reasons to change the dose.",
    adult=[D("Glioma, as part of PCV (off-label)", ("Oral", ["60 mg/m2 once a day on days 8 to 21 of each 6-week cycle", "Round to the nearest 50 mg capsule"])), D("Hodgkin lymphoma, in combination", ("Oral", ["100 mg/m2 once a day for 14 days"]))],
    paeds=[D("Hodgkin lymphoma, in combination", ("Oral", ["100 mg/m2 once a day for 14 days"]))], paeds_note="Give it only in a children's cancer protocol.",
    renal=["Use it with care. Toxicity is greater in kidney disease."], hepatic=["Use it with care. Toxicity is greater in liver disease."], pregnancy=["It can harm the fetus. Use effective contraception."], lactation=["Do not breastfeed during treatment."],
    moa="Its products add methyl groups to DNA and break it. Like temozolomide, it works better when the tumour has lost MGMT.",
    adverse={"common": ["Nausea, vomiting and tiredness are common.", "Low white cells and platelets come 2 to 8 weeks after the start."], "serious": ["A rash with fever or lung inflammation can occur. Stop it.", "Confusion, neuropathy and seizures can occur.", "Infertility and second cancers can follow."]},
    interactions=["Avoid alcohol. It can cause flushing, vomiting and headache.", "Avoid foods rich in tyramine, such as aged cheese, yeast extract and fermented soy.", "Do not give it with SSRIs, tricyclics, pethidine, tramadol, linezolid or decongestants.", "Enzyme-inducing antiseizure medicines may make allergy more likely."],
    contra=["Do not give it in allergy to procarbazine.", "Do not give it with a poor bone marrow reserve."], cautions=["Take care in G6PD deficiency.", "Tell the anaesthetist before any operation, because of the MAO effect."],
    admin=["Give it at night with an antiemetic.", "Write the start and stop dates on the prescription.", "Handle it as a cytotoxic."], monitor=["Check blood counts each week, and liver and kidney tests before each cycle."], refs=["r12_procarbazine", "r12_procarbazine_cco"], check=["Days 8 to 21 is the usual PCV timing. Confirm it against your protocol"])

add("carboplatin", "Carboplatin", "Platinum chemotherapy",
    [("Protein binding", "Low at first; platinum then binds slowly"), ("Half-life", "2.6 to 5.9 h when kidneys are normal"), ("Excretion", "About 65% in urine within 12 h")], ["neuro-oncology"],
    summary="Carboplatin is used with vincristine for low-grade glioma in children, and for recurrent glioma, medulloblastoma and germ cell tumours. The dose is set from kidney function with the Calvert formula, and not only from body size. Low platelets about 3 weeks later limit the dose. It harms hearing and kidneys less than cisplatin.",
    adult=[D("Recurrent glioma, with vincristine (off-label)", ("IV", ["AUC 5 or 6 on day 1, every 28 days", "Dose in mg = target AUC x (GFR + 25)", "Cap the GFR at 125 mL/min: AUC 5 gives at most 750 mg, AUC 6 at most 900 mg"]))],
    paeds=[D("Low-grade glioma, with vincristine (off-label)", ("IV", ["175 mg/m2 once a week for 4 weeks, repeated in 6-week cycles", "Follow the trial protocol for rests and for the number of cycles"]))], paeds_note="Give it only in a children's cancer protocol.",
    renal=["The Calvert formula already allows for kidney function.", "If dosed by body size: CrCl 41 to 59 mL/min, 250 mg/m2; 16 to 40 mL/min, 200 mg/m2.", "Under 15 mL/min there are no safe data."], hepatic=["No change is described."],
    pregnancy=["It can harm the fetus. Use effective contraception."], lactation=["Do not breastfeed during treatment."],
    moa="It forms platinum links within and between strands of DNA, which stops the cell from copying it.",
    adverse={"common": ["Low platelets, white cells and red cells are expected.", "Nausea and vomiting are common.", "Potassium, magnesium and sodium can fall."], "serious": ["Allergy, even anaphylaxis, becomes more likely after several courses.", "Bleeding or infection can follow low counts.", "Hearing loss can occur, more in children."]},
    interactions=["Aminoglycosides and loop diuretics add to harm to the ears and kidneys.", "Phenytoin levels can fall during chemotherapy.", "Avoid live vaccines."],
    contra=["Do not give it after a severe allergy to platinum.", "Do not give it with severe bone marrow depression or serious bleeding."], cautions=["A creatinine that is falsely low, as in wasted patients, gives a dose that is too high."],
    admin=["Infuse it over at least 15 minutes, usually 30 to 60.", "Dilute it in 5% glucose or 0.9% saline to 0.5 to 4 mg/mL.", "Do not use needles or sets with aluminium parts.", "Handle it as a cytotoxic."], monitor=["Check blood counts each week.", "Check creatinine, electrolytes and magnesium before each dose, and hearing in children."],
    boxed=["Bone marrow suppression with bleeding or infection. Vomiting. Anaphylaxis within minutes of the dose."], refs=["r12_carboplatin", "r12_carboplatin_cco", "r12_carboplatin_aep"])

# ---------------- immune ----------------
add("ciclosporin", "Ciclosporin", "Calcineurin inhibitor",
    [("Bioavailability", "10 to 90%; steadier with the modified form"), ("Half-life", "About 8 h (5 to 18)"), ("Protein binding", "About 90%"), ("Metabolism", "Liver, by CYP3A4"), ("Excretion", "Bile")], ["mg-management"],
    summary="Ciclosporin is a steroid-sparing medicine for myasthenia gravis when azathioprine or mycophenolate has failed. Kidney damage and high blood pressure limit it. It interacts with very many medicines, including most older antiseizure drugs. Brands are not interchangeable, so keep the patient on one.",
    adult=[D("Myasthenia gravis, steroid-sparing (off-label)", ("Oral, modified form", ["Start 2.5 to 3 mg/kg a day in 2 divided doses", "Increase slowly if needed, up to 5 mg/kg a day in 2 divided doses", "Aim for the lowest dose that works, guided by the trough level"])), D("Rheumatoid arthritis or psoriasis", ("Oral, modified form", ["2.5 mg/kg a day in 2 divided doses", "Maximum 4 mg/kg a day"]))],
    paeds_note="Children's doses are set by the specialist team and by blood levels.", renal=["Do not use it for autoimmune disease when kidney function is abnormal.", "If creatinine rises 25% or more above the patient's own baseline, cut the dose by 25 to 50%."], hepatic=["Lower doses are needed. Follow levels."],
    pregnancy=["It is used when needed. Blood pressure and growth of the baby need watching."], lactation=["It passes into milk. Decide with a specialist."],
    moa="It binds cyclophilin and blocks calcineurin. T cells then cannot make interleukin-2, and the immune response falls.",
    adverse={"common": ["High blood pressure, tremor, extra hair, swollen gums and headache are common."], "serious": ["Kidney damage can be lasting.", "Posterior reversible encephalopathy and seizures can occur.", "Infection, lymphoma and skin cancer are more likely.", "High potassium and low magnesium can occur."]},
    interactions=["Phenytoin, carbamazepine, phenobarbital and rifampicin lower its level sharply.", "Azole antifungals, macrolides, diltiazem, verapamil and grapefruit raise its level.", "NSAIDs, aminoglycosides, amphotericin B and vancomycin add to kidney damage.", "Statins: more muscle damage. Do not give simvastatin.", "Avoid live vaccines."],
    contra=["Do not give it for autoimmune disease with abnormal kidneys, uncontrolled blood pressure or cancer."], cautions=["A new headache, blurred vision or seizure with high blood pressure suggests PRES. Get an MRI."],
    admin=["Give it 12 hours apart, at the same times each day and in the same relation to food.", "Take the trough level just before the morning dose.", "Do not switch brands without checking levels."], monitor=["Check blood pressure and creatinine every 2 weeks for 3 months, then each month.", "Follow potassium, magnesium, lipids and trough level."],
    boxed=["Infection and lymphoma, high blood pressure and kidney damage. Brands are not equal."], refs=["r12_neoral"], check=["The myasthenia dose comes from trials and practice. It was not read from a label"])

add("siponimod", "Siponimod", "Sphingosine-1-phosphate receptor modulator (S1P1, S1P5)",
    [("Bioavailability", "About 84%"), ("Half-life", "About 30 h"), ("Protein binding", "Over 99.9%"), ("Metabolism", "Liver, by CYP2C9 mainly"), ("Excretion", "Bile and faeces")], [],
    summary="Siponimod is used in secondary progressive multiple sclerosis that is still active. A CYP2C9 gene test is needed first, because some people cannot clear it. The dose is built up over 5 days to protect the heart rate. Check the eyes, the varicella antibody, the blood count and the liver before starting.",
    adult=[D("Multiple sclerosis, usual CYP2C9 types", ("Oral, once a day", ["Days 1 and 2: 0.25 mg", "Day 3: 0.5 mg", "Day 4: 0.75 mg", "Day 5: 1.25 mg", "From day 6: 2 mg"])), D("Multiple sclerosis, CYP2C9 *1/*3 or *2/*3", ("Oral, once a day", ["Days 1 and 2: 0.25 mg", "Day 3: 0.5 mg", "Day 4: 0.75 mg", "From day 5: 1 mg"]))],
    paeds_note="Safety in children is not established.", renal=["No change is needed."], hepatic=["No change to the dose. Stop it if significant liver injury appears. The EU label excludes severe disease."], pregnancy=["It can harm the fetus. Use contraception during treatment and for 10 days after."], lactation=["Avoid breastfeeding. It passed into milk in animals."],
    moa="It holds lymphocytes in the lymph nodes, so fewer reach the brain. It also enters the brain and may act on glial cells.",
    adverse={"common": ["Headache, high blood pressure and raised liver enzymes are common."], "serious": ["A slow pulse or heart block can follow the first doses.", "Macular swelling can occur.", "Serious infection can occur, including cryptococcal meningitis and PML.", "Skin cancer can occur."]},
    interactions=["Fluconazole and other CYP2C9 or CYP3A4 blockers raise its level. They are not advised with it.", "Rifampicin and carbamazepine lower its level.", "Beta-blockers, diltiazem, verapamil and digoxin add to a slow pulse.", "Avoid live vaccines."],
    contra=["Do not give it with CYP2C9 *3/*3.", "Do not give it within 6 months of a heart attack, unstable angina, stroke, TIA or severe heart failure.", "Do not give it with second-degree type II or third-degree heart block without a pacemaker."],
    cautions=["If a dose is missed during the first 6 days, start the build-up again.", "If 4 or more doses in a row are missed later, start the build-up again.", "Multiple sclerosis can flare badly after stopping it."],
    admin=["Swallow the tablet whole.", "With a slow pulse, heart block, or an old heart attack or heart failure, watch the patient for 6 hours after the first dose."], monitor=["Before starting: CYP2C9 type, blood count, ECG, liver tests, eye examination, varicella antibody.", "Then follow blood count, blood pressure, liver tests, eyes and skin."], refs=["r12_siponimod", "r12_siponimod_eu"])

# ---------------- bladder, diabetes ----------------
add("tamsulosin", "Tamsulosin", "Alpha-1A blocker (prostate and bladder neck)",
    [("Absorption", "Over 90% when fasting"), ("Half-life", "14 to 15 h in older men"), ("Protein binding", "94 to 99%"), ("Metabolism", "Liver, by CYP3A4 and CYP2D6"), ("Excretion", "76% in urine")], [],
    summary="Tamsulosin relaxes the bladder neck and prostate. In neuroscience wards it is used in men who cannot pass urine after surgery, to help the catheter come out. It has less effect on blood pressure than older alpha-blockers, but dizziness on standing still occurs. It opposes midodrine.",
    adult=[D("Enlarged prostate", ("Oral", ["0.4 mg once a day, about half an hour after the same meal", "After 2 to 4 weeks it can be raised to 0.8 mg once a day", "If missed for several days, start again at 0.4 mg"])), D("Retention of urine in men, before removing a catheter (off-label)", ("Oral", ["0.4 mg once a day, started 1 to 3 days before"]))],
    paeds_note="It did not work in a trial in children with a neuropathic bladder, and is not licensed for them.", renal=["No change down to a CrCl of 10 mL/min. It was not studied below that."], hepatic=["No change in moderate disease. It was not studied in severe disease."], pregnancy=["It is not licensed for women."], lactation=["It is not licensed for women."],
    moa="It blocks alpha-1A receptors in the smooth muscle of the prostate and bladder neck, which lets urine flow.",
    adverse={"common": ["Dizziness, headache, a blocked nose and changes in ejaculation may occur."], "serious": ["Fainting can occur on standing, mainly with the first dose.", "A painful lasting erection can occur, rarely.", "The iris can become floppy during cataract surgery."]},
    interactions=["Do not give it with strong CYP3A4 inhibitors, such as ketoconazole.", "Do not combine it with another alpha-blocker.", "Sildenafil and similar medicines add to low blood pressure.", "It opposes midodrine and other alpha agonists."],
    contra=["Do not give it in allergy to tamsulosin."], cautions=["New retention with leg weakness or saddle numbness is a cord or cauda equina problem until shown otherwise.", "Tell the eye surgeon before a cataract operation, even if it was stopped long ago."],
    admin=["Swallow the capsule whole. Do not crush or open it, so it is not for a feeding tube."], monitor=["Measure blood pressure on standing, and the urine left after voiding."], refs=["r12_tamsulosin"])

add("metformin", "Metformin", "Biguanide; first-line in type 2 diabetes",
    [("Bioavailability", "50 to 60%"), ("Half-life", "About 6 h in plasma"), ("Protein binding", "Almost none"), ("Metabolism", "None"), ("Excretion", "Unchanged in urine")], ["stroke-secondary"],
    summary="Metformin is the usual first medicine for type 2 diabetes and is common in stroke patients. In hospital the main questions are when to stop it and when to restart. Stop it in acute illness, low oxygen, shock, a falling eGFR, or around contrast in patients at risk. Long use can cause vitamin B12 deficiency, which can look like diabetic neuropathy.",
    adult=[D("Type 2 diabetes", ("Oral, with meals", ["Start 500 mg twice a day, or 850 mg once a day", "Increase by 500 mg each week, or by 850 mg every 2 weeks", "Maximum 2550 mg a day in divided doses", "Extended-release form: up to 2000 mg once a day with the evening meal"]))],
    paeds=[D("Type 2 diabetes, 10 years and older", ("Oral, with meals", ["Start 500 mg twice a day", "Increase by 500 mg each week", "Maximum 2000 mg a day in 2 divided doses"]))],
    renal=["eGFR 45 or more: no change.", "eGFR 30 to 45: do not start it. If already taken, weigh the risk and consider half the dose.", "eGFR under 30: stop it."], hepatic=["Avoid it, because lactate is cleared poorly."], pregnancy=["It is widely used. It crosses the placenta."], lactation=["Small amounts pass into milk. It is generally accepted."],
    moa="It lowers glucose output from the liver and makes tissues more sensitive to insulin. It does not cause low glucose on its own.",
    adverse={"common": ["Diarrhoea, nausea, wind and a metallic taste are common at first."], "serious": ["Lactic acidosis is rare but can kill.", "Vitamin B12 can fall with long use, causing anaemia or neuropathy."]},
    interactions=["Iodinated contrast can harm the kidneys and let it build up.", "Topiramate, zonisamide and acetazolamide add to acidosis.", "Cimetidine and dolutegravir raise its level.", "Alcohol raises the risk of lactic acidosis."],
    contra=["Do not give it when eGFR is under 30.", "Do not give it in metabolic acidosis, including ketoacidosis."],
    cautions=["Stop it at the time of contrast if eGFR is 30 to 60, in liver disease, heart failure or alcohol excess, or if the contrast goes into an artery, as in cerebral angiography.", "Check eGFR 48 hours after contrast, and restart it if stable.", "Stop it while the patient is fasting for surgery."],
    admin=["Give it with food to reduce stomach upset.", "Do not crush the extended-release tablet."], monitor=["Check eGFR at least once a year, and more often in older patients.", "Check vitamin B12 every 2 to 3 years, or sooner with neuropathy."], boxed=["Lactic acidosis. Suspect it with unexplained drowsiness, fast breathing, abdominal pain or low temperature."], refs=["r12_metformin"])

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]
IND = {
"amlodipine": [(CV, [("High blood pressure", None), ("Stable and vasospastic angina", None)]), (NEURO, [("Blood pressure control after stroke", "long term")])],
"telmisartan": [(CV, [("High blood pressure", None), ("Lowering cardiovascular risk", "when an ACE inhibitor is not tolerated")]), (NEURO, [("Blood pressure control after stroke", "long term")])],
"midodrine": [(NEURO, [("Low blood pressure on standing", "autonomic failure, spinal cord injury")]), (ICU, [("Weaning from a vasopressor", "off-label")])],
"fondaparinux": [(HAEM, [("Prevention and treatment of venous thrombosis", None), ("Heparin-induced thrombocytopenia", "off-label")])],
"moxifloxacin": [(INF, [("Pneumonia, skin and abdominal infection", "when other choices do not fit")]), (NEURO, [("Tuberculous meningitis", "resistant strain or intolerance; specialist use")])],
"nitrofurantoin": [(INF, [("Bladder infection", None), ("Prevention of repeated bladder infection", None)])],
"levocarnitine": [(NEURO, [("Valproate encephalopathy with high ammonia", "off-label")]), (EM, [("Valproate poisoning", "off-label")]), (RENAL, [("Carnitine deficiency", "inherited, or on dialysis")])],
"caffeine": [(NEURO, [("Headache after dural puncture", "first 24 hours, with painkillers")])],
"escitalopram": [(PSY, [("Depression", None), ("Generalised anxiety", None)]), (NEURO, [("Depression after stroke or brain injury", None)])],
"sertraline": [(PSY, [("Depression, anxiety and panic", None), ("Obsessive-compulsive disorder", None), ("Post-traumatic stress disorder", None)]), (NEURO, [("Depression after stroke or in epilepsy", None)])],
"mirtazapine": [(PSY, [("Depression", "with poor sleep or appetite")])],
"risperidone": [(PSY, [("Schizophrenia", None), ("Mania", None), ("Irritability in autism", None)]), (NEURO, [("Dangerous agitation", "low dose, short term, off-label")])],
"melatonin": [(NEURO, [("REM sleep behaviour disorder", "off-label")]), (PSY, [("Poor sleep", "55 years and older")])],
"rufinamide": [(NEURO, [("Lennox-Gastaut syndrome", "add-on")])],
"procarbazine": [(NEURO, [("Oligodendroglioma and other gliomas", "part of PCV, off-label")]), (ONC, [("Hodgkin lymphoma", None)])],
"carboplatin": [(NEURO, [("Low-grade glioma in children", "with vincristine, off-label"), ("Recurrent glioma, medulloblastoma, germ cell tumour", "off-label")]), (ONC, [("Ovarian cancer", None)])],
"ciclosporin": [(NEURO, [("Myasthenia gravis", "steroid-sparing, off-label")]), (IMM, [("Prevention of transplant rejection", None), ("Rheumatoid arthritis and psoriasis", None)])],
"siponimod": [(NEURO, [("Relapsing multiple sclerosis", "including active secondary progressive disease")])],
"tamsulosin": [(SURG, [("Enlarged prostate", None), ("Retention of urine in men after surgery", "off-label")])],
"metformin": [(ENDO, [("Type 2 diabetes", "first line")])],
}
CYTO = "Chemotherapy is an ISMP high-alert class. Prescribe, prepare and give it only with trained staff and an independent double check."
ALERTS = {
"telmisartan": [("pregnancy", "It can injure or kill the fetus. Stop it as soon as pregnancy is known.")],
"midodrine": [("boxed", "High blood pressure when lying flat. Do not give it within 4 hours of bedtime.")],
"fondaparinux": [("high_alert", "Anticoagulants are ISMP high-alert medicines. Check the weight, kidney function and dose with a second person."), ("boxed", "Bleeding around the spinal cord after spinal or epidural anaesthesia or lumbar puncture.")],
"moxifloxacin": [("boxed", "Tendon rupture, neuropathy, effects on the brain, and worsening of myasthenia gravis.")],
"levocarnitine": [("lasa", "levOCARNitine can be confused with levETIRAcetam (ISMP). Check the indication.")],
"caffeine": [("dose_unit", "Caffeine sodium benzoate 500 mg holds only 250 mg of caffeine. It is not the same as caffeine citrate.")],
"escitalopram": [("boxed", SUI)], "sertraline": [("boxed", SUI)], "mirtazapine": [("boxed", SUI)],
"risperidone": [("boxed", "Higher risk of death in older people with dementia-related psychosis."), ("lasa", "risperiDONE can be confused with rOPINIRole (ISMP).")],
"procarbazine": [("high_alert", CYTO), ("pregnancy", "It can harm the fetus. Use effective contraception.")],
"carboplatin": [("high_alert", CYTO), ("lasa", "CARBOplatin can be confused with CISplatin (ISMP). Their doses are very different."), ("boxed", "Bone marrow suppression, vomiting and anaphylaxis."), ("pregnancy", "It can harm the fetus. Use effective contraception.")],
"ciclosporin": [("boxed", "Infection, lymphoma, high blood pressure and kidney damage."), ("dose_unit", "Brands are not equal. Prescribe by brand and check levels after any change."), ("lasa", "cycloSPORINE can be confused with cycloSERINE and cyclophosphamide (ISMP).")],
"siponimod": [("pregnancy", "It can harm the fetus. Use contraception during treatment and for 10 days after.")],
"metformin": [("boxed", "Lactic acidosis, mostly when the kidneys fail."), ("lasa", "metFORMIN can be confused with metroNIDAZOLE (ISMP).")],
}
TERMS = {i: [i] for i in META}
TERMS["ciclosporin"] += ["cyclosporine", "cyclosporin", "ciclosporine"]; TERMS["levocarnitine"] += ["L-carnitine", "carnitine"]
FAMILIES = [("vascular", None, ["amlodipine", "telmisartan"]), ("vasoactive", None, ["midodrine"]), ("anticoag", None, ["fondaparinux"]), ("antidote", None, ["levocarnitine"]), ("migraine", None, ["caffeine"]),
    ("mood", None, ["escitalopram", "sertraline", "mirtazapine", "risperidone"]), ("wakefulness", None, ["melatonin"]), ("antiseizure", None, ["rufinamide"]), ("neuro_onc", None, ["procarbazine", "carboplatin"]),
    ("neuroimmunology", None, ["ciclosporin"]), ("ms_dmt", None, ["siponimod"]), ("diabetes", "Diabetes medicines", ["metformin"])]
