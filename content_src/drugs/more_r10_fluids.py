# -*- coding: utf-8 -*-
"""Round 10 (v0.45): the medicines and fluids named by the new fluid, electrolyte and condition protocols that had no page.

Same layout as more_r9_india.py. Doses were read against the cited label or guideline on 30 December 2026, mostly as the published
highlights and dosing sections. Anything taken from general practice instead is listed under "check" on its page.
Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, INF, SURG, RENAL, ENDO, EM, RESP, ONC, CV, OBS, PAED

SOURCES = {
    "r10_salbutamol": "Salbutamol nebuliser solution 2.5 mg/2.5 mL and 5 mg/2.5 mL, UK summary of product characteristics (emc products 10256 and 10257).",
    "r10_lokelma": "Lokelma (sodium zirconium cyclosilicate) US prescribing information, AstraZeneca, updated 11 Nov 2026 (DailyMed); and EU summary of product characteristics.",
    "r10_resonium": "Calcium Resonium and calcium polystyrene sulfonate powder for oral or rectal suspension, UK summaries of product characteristics (emc products 1439 and 13346).",
    "r10_cacl": "Calcium chloride injection 10% US prescribing information, updated 30 Apr 2026 (DailyMed); Hospira label, revised Jan 2026.",
    "r10_iap_vitd": "Gupta P, Dabas A, Seth A, et al. Indian Academy of Pediatrics revised (2021) guidelines on prevention and treatment of vitamin D deficiency and rickets. Indian Pediatr. 2022;59(2):142-158.",
    "r10_onealpha": "One-Alpha and alfacalcidol capsules and drops, UK summaries of product characteristics (emc products 12653, 12654 and medicine 3352).",
    "r10_pamidronate": "Pamidronate disodium injection US prescribing information, revised 2025 (FDA label, NDA 021113); Hospira label (Pfizer labeling, document 4560).",
    "r10_calcitonin": "Miacalcin and calcitonin salmon injection US prescribing information (DailyMed; Zydus label updated 6 Mar 2026).",
    "r10_ringer": "Lactated Ringer's Injection US prescribing information, Baxter, revised 2025 (FDA label); B. Braun label (DailyMed).",
    "r10_sulfadiazine": "Sulfadiazine tablets US prescribing information (Drugs.com copy, updated Jan 2024) and Drugs.com dosage summary.",
    "r10_coartem": "Coartem (artemether and lumefantrine) US prescribing information, Novartis, updated 26 Mar 2026 (DailyMed); and UK summary of product characteristics (emc product 1628).",
    "r10_who_pq_primaquine": "World Health Organization prequalification. Primaquine phosphate tablets, WHO-recommended summaries of product characteristics MA196, MA208, MA214 and MA216, 2026.",
    "r10_ashley2018": "Recht J, Ashley EA, White NJ. Use of primaquine and glucose-6-phosphate dehydrogenase deficiency testing: divergent policies and practices in malaria endemic countries. PLoS Negl Trop Dis. 2018;12(4):e0006230.",
    "r10_msf_quinine": "Medecins Sans Frontieres. Essential drugs: quinine injectable. Medical Guidelines, accessed Dec 2026.",
    "r10_who_severe": "World Health Organization. Management of severe malaria: a practical handbook. 3rd ed. Geneva: WHO; 2012.",
    "r10_xifaxan": "Xifaxan (rifaximin) US prescribing information, revised Oct 2023 (FDA label, NDA 021361); and Targaxan 550 mg UK summary of product characteristics.",
    "r10_acetadote": "Acetylcysteine injection US prescribing information (DailyMed); Acetadote label, revised 2019 (FDA label, NDA 021539).",
    "r10_lee2009": "Lee WM, Hynan LS, Rossaro L, et al. Intravenous N-acetylcysteine improves transplant-free survival in early stage non-acetaminophen acute liver failure. Gastroenterology. 2009;137(3):856-864.",
    "r10_aldactone": "Aldactone (spironolactone) tablets US prescribing information, Pfizer, revised Nov 2025.",
    "r10_hctz": "Hydrochlorothiazide tablets US prescribing information, updated 20 Nov 2025 (DailyMed); and Drugs.com dosage summary.",
}
META, PAGES = {}, {}


def add(id, name, cls, pk, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", "")
    META[id] = dict(name=name, cls=cls, pk=pk); PAGES[id] = page


NORENAL, NOHEP = ["No dose change is needed."], ["No dose change is needed."]

add("salbutamol", "Salbutamol", "Short-acting beta-2 agonist", [("Onset", "Within 5 minutes when nebulised"), ("Duration", "4 to 6 h")],
    summary="Salbutamol opens the airways within minutes. In high doses by nebuliser it also drives potassium into cells, so it is added to insulin and glucose in severe hyperkalaemia. It must never be the only treatment there.",
    adult=[D("Hyperkalaemia, with insulin and glucose", ("Nebuliser", ["10 to 20 mg once", "Use 10 mg, or none, in ischaemic heart disease or tachyarrhythmia"])),
           D("Acute asthma or bronchospasm", ("Nebuliser", ["2.5 to 5 mg up to four times a day", "Up to 40 mg a day under close supervision in hospital"]))],
    paeds=[D("Acute asthma or bronchospasm", ("Nebuliser", ["4 to 11 years: 2.5 to 5 mg up to four times a day", "12 years and over: as for adults"]))],
    paeds_note="Children under 4 years usually have other forms. The potassium-lowering dose in children should come from the paediatric intensive care team.",
    renal=NORENAL, hepatic=NOHEP, pregnancy=["It can be used for asthma in pregnancy when it is needed."], lactation=["It probably passes into milk in small amounts. Use it when it is needed."],
    moa="It stimulates beta-2 receptors. This relaxes bronchial muscle and switches on the sodium-potassium pump, which moves potassium into muscle and liver cells.",
    adverse={"common": ["Tremor, headache and a fast pulse are common, above all at 10 to 20 mg."], "serious": ["Arrhythmia and cardiac ischaemia can occur.", "Lactic acidosis can follow high or repeated doses.", "Hypokalaemia can occur when it is used for asthma.", "Bronchospasm can rarely get worse after a dose."]},
    interactions=["Beta blockers block its effect, and may bring on bronchospasm.", "Diuretics, steroids and theophylline add to hypokalaemia.", "With ipratropium by nebuliser, acute angle-closure glaucoma has been reported. Protect the eyes."],
    contra=["Do not give it in allergy to salbutamol."], cautions=["Take care in ischaemic heart disease, arrhythmia, thyrotoxicosis and a long QT interval.", "Some patients, mainly those on dialysis, do not respond. Always combine it with insulin and glucose."],
    admin=["Give it by nebuliser with a mask or mouthpiece. Drive it with oxygen in asthma.", "Four nebules of 5 mg give 20 mg."], monitor=["Watch the ECG during a high dose.", "Check potassium 1 and 2 hours after treatment for hyperkalaemia.", "Check glucose and lactate after repeated doses."],
    refs=["r10_salbutamol", "el_ukka_k"], check=["The lower dose in heart disease is common UK hospital practice"])

add("sodium-zirconium-cyclosilicate", "Sodium zirconium cyclosilicate", "Potassium binder", [("Onset", "About 1 h"), ("Absorption", "Not absorbed")],
    summary="Sodium zirconium cyclosilicate traps potassium in the gut in exchange for sodium. It starts to work within about an hour, faster than the older resins. It adds to emergency treatment for hyperkalaemia, but it does not replace calcium, insulin or dialysis.",
    adult=[D("Acute hyperkalaemia", ("Oral", ["10 g three times a day for up to 48 hours (US label)", "Up to 72 hours in UK guidance"])),
           D("Maintenance", ("Oral", ["10 g once a day, adjusted weekly in steps of 5 g", "Range: 5 g every other day to 15 g once a day (US); no more than 10 g a day (EU)"])),
           D("Long-term haemodialysis", ("Oral", ["5 g once a day on days without dialysis"]))],
    paeds_note="Safety and effect in children have not been established.", renal=["No dose change is needed. It is given to dialysis patients on days without dialysis."], hepatic=NOHEP,
    pregnancy=["It is not absorbed, so no effect on the baby is expected."], lactation=["It is not absorbed, so it can be used."],
    moa="It is an inorganic crystal that swaps sodium and hydrogen for potassium along the whole gut, so potassium leaves in the stool.",
    adverse={"common": ["Oedema can occur, more often at 15 g a day."], "serious": ["Potassium can fall too low.", "Fluid overload can occur in heart failure, because each 10 g holds about 800 mg of sodium."]},
    interactions=["It raises the pH of the stomach for a short time. Give other oral medicines 2 hours before or after it."],
    contra=["Avoid it in severe constipation, bowel obstruction or impaction."], cautions=["Take care in heart failure and other states with sodium overload.", "It shows on abdominal X-rays."],
    admin=["Stir the sachet into about 45 mL of water and drink it at once. It does not dissolve."], monitor=["Check potassium daily in acute treatment and a week after each change of dose.", "Watch weight and oedema."],
    refs=["r10_lokelma", "el_ukka_k"], check=["Supply and price in India need a local check"])

add("calcium-polystyrene-sulfonate", "Calcium polystyrene sulfonate", "Potassium-binding resin", [("Onset", "Hours to days"), ("Absorption", "Not absorbed")],
    summary="This resin exchanges calcium for potassium in the bowel. It is cheap and widely stocked in India, but it works slowly and can damage the bowel. It has no place as emergency treatment on its own.",
    adult=[D("Hyperkalaemia", ("Oral", ["15 g three or four times a day", "Stop when potassium falls to 5 mmol/L"]), ("Rectal", ["30 g as a retention enema, held for about 9 hours if possible, then wash out the resin"]))],
    paeds=[D("Hyperkalaemia", ("Oral", ["1 g/kg a day in divided doses", "Maintenance: 0.5 g/kg a day in divided doses"])), D("Hyperkalaemia in the newborn", ("Rectal only", ["0.5 to 1 g/kg a day, then wash out the resin"]))],
    paeds_note="Never give it by mouth to a newborn.", renal=NORENAL, hepatic=NOHEP, pregnancy=["It is not absorbed. Use it when it is needed."], lactation=["It is not absorbed. Use it when it is needed."],
    moa="The resin releases calcium and holds potassium, mainly in the colon.",
    adverse={"common": ["Constipation, nausea and poor appetite are common."], "serious": ["Bowel necrosis, perforation and obstruction can occur, more often with sorbitol.", "Calcium can rise.", "Potassium can fall too low."]},
    interactions=["Do not give it with sorbitol, because of bowel necrosis.", "It binds other medicines. Give them at least 3 hours before or after it, or 6 hours in gastroparesis.", "It lowers the levels of levothyroxine and lithium.", "Low potassium makes digoxin more toxic."],
    contra=["Do not give it when potassium is below 5 mmol/L.", "Do not give it in high calcium, hyperparathyroidism, myeloma, sarcoidosis or metastatic cancer with high calcium.", "Do not give it in obstructive bowel disease."],
    cautions=["Avoid it after surgery and with opioids until the bowels work."], admin=["Mix each gram with 3 to 4 mL of water or syrup. Do not use fruit juice, which contains potassium.", "Sit the patient up, because the powder can be inhaled.", "Give a laxative such as lactulose, not sorbitol."],
    monitor=["Check potassium and calcium daily.", "Ask about the bowels, and stop it if there is severe constipation, pain or bleeding."], refs=["r10_resonium"], check=["The 9-hour retention time is from general UK product information"])

add("calcium-chloride", "Calcium chloride", "Calcium salt for injection", [("Content", "10 mL of 10% holds 6.8 mmol of calcium"), ("Onset", "1 to 3 minutes")],
    summary="Calcium chloride 10% holds about three times as much calcium as the same volume of calcium gluconate. It is preferred in cardiac arrest from hyperkalaemia, and gluconate is preferred for everyone else. It destroys tissue if it leaks, so use a central line whenever possible.",
    adult=[D("Hyperkalaemia in or near cardiac arrest", ("IV", ["10 mL of 10% (6.8 mmol) over 5 minutes", "In cardiac arrest give it as a rapid bolus"])), D("Acute symptomatic hypocalcaemia", ("Slow IV", ["200 mg to 1 g (2 to 10 mL of 10%)", "No faster than 1 mL a minute; repeat by the calcium level"]))],
    paeds=[D("Acute symptomatic hypocalcaemia", ("Slow IV", ["2.7 to 5 mg/kg of calcium chloride (0.027 to 0.05 mL/kg of 10%)", "No faster than 1 mL a minute"]))],
    paeds_note="Calcium gluconate is usually preferred in children.", renal=["Start at the lowest dose: 200 mg in an adult and 2.7 mg/kg in a child."], hepatic=NOHEP, pregnancy=["Use it when it is clearly needed."], lactation=["It can be used."],
    moa="Calcium steadies the membrane of heart cells against high potassium, and corrects low ionised calcium. It does not lower potassium.",
    adverse={"common": ["Flushing, a chalky taste and burning at the site are common."], "serious": ["Tissue necrosis follows leakage.", "Bradycardia, low pressure and cardiac arrest can follow fast injection.", "Calcium can rise too high."]},
    interactions=["Never mix it with ceftriaxone, bicarbonate or phosphate, because they precipitate.", "With digoxin it can cause arrhythmia. Give it slowly with ECG monitoring.", "It weakens calcium channel blockers."],
    contra=["Do not give it for ventricular fibrillation that is not due to high potassium or low calcium.", "Do not give it with ceftriaxone in a newborn.", "Do not give it IM or SC."], cautions=["Take care in digoxin toxicity and high phosphate."],
    admin=["Use a central or large deep vein.", "Check the ampoule. Chloride and gluconate look alike and are not equal."], monitor=["Watch the ECG during the injection.", "Repeat the ECG after 5 to 10 minutes.", "Check ionised calcium."],
    refs=["r10_cacl", "el_ukka_k"], check=["The bolus in cardiac arrest follows resuscitation practice, not the hypocalcaemia label"])

add("calcium-oral", "Calcium, oral", "Calcium supplement", [("Content", "Calcium carbonate is 40% calcium, citrate 21%"), ("Absorption", "Carbonate needs stomach acid; citrate does not")],
    summary="Oral calcium treats mild hypocalcaemia and protects bone during long steroid, antiseizure or bisphosphonate treatment. Labels show either the salt or the elemental calcium. Prescribe elemental calcium.",
    adult=[D("Mild hypocalcaemia without symptoms", ("Oral, as elemental calcium", ["UK emergency guidance: about 3.6 to 4 g a day in 2 doses at first", "Then the lowest dose that holds the level"])), D("Bone protection with steroids or bisphosphonates", ("Oral, as elemental calcium", ["500 to 1000 mg a day with vitamin D, counting the calcium in food"]))],
    paeds_note="Dose by age and diet with vitamin D. The Indian Academy of Pediatrics gives intakes of 250 to 500 mg a day in infants and 600 to 800 mg a day from 1 to 18 years.",
    renal=["Use specialist advice in advanced kidney disease, because calcium and phosphate can deposit in vessels."], hepatic=NOHEP, pregnancy=["It is safe at usual doses, and is advised when the diet is low in calcium."], lactation=["It is safe at usual doses."],
    moa="It raises the calcium available for absorption in the gut, with the help of vitamin D.",
    adverse={"common": ["Constipation, bloating and nausea are common."], "serious": ["High calcium and kidney stones can occur, above all with vitamin D or thiazides."]},
    interactions=["It blocks absorption of levothyroxine, iron, quinolones, tetracyclines and bisphosphonates. Leave a gap of 2 to 4 hours.", "Phenytoin absorption can fall. Keep them apart.", "Thiazides raise calcium."],
    contra=["Do not give it in hypercalcaemia or with calcium kidney stones."], cautions=["Give citrate, not carbonate, to a patient on acid suppression."], admin=["Give carbonate with food, in doses of 500 to 600 mg when possible."], monitor=["Check calcium within days in hypocalcaemia, and every few months in long treatment."],
    refs=["p7_sfe_hypoca", "r10_iap_vitd"], check=["The bone protection dose is common practice", "The Academy's intake figures come from its 2017 guideline"])

add("cholecalciferol", "Cholecalciferol (vitamin D3)", "Vitamin D", [("Activation", "In the liver, then the kidney"), ("Half-life", "25-hydroxyvitamin D about 2 to 3 weeks")],
    summary="Cholecalciferol corrects vitamin D deficiency, a common cause of low calcium, muscle weakness and childhood seizures in India. It works over weeks, so it does not treat acute hypocalcaemia on its own. It needs working kidneys to become active.",
    adult=[D("Vitamin D deficiency", ("Oral", ["About 300,000 units in total over 6 to 10 weeks, for example 50,000 units once a week (UK guidance)", "In India: 60,000 units once a week for 6 to 8 weeks", "Then 800 to 2000 units a day, or 60,000 units once a month"]))],
    paeds=[D("Rickets or vitamin D deficiency (Indian Academy of Pediatrics 2021)", ("Oral", ["Under 1 year: 2000 units a day for 12 weeks", "1 year and over: 3000 units a day for 12 weeks", "If daily treatment is not possible, intermittent doses only from 6 months of age"])), D("Prevention in infancy", ("Oral", ["400 units a day"]))],
    renal=["In advanced kidney disease use calcitriol or alfacalcidol, because activation fails."], hepatic=["Severe liver disease reduces activation. A higher dose may be needed."], pregnancy=["It is safe at usual daily doses. Avoid very large single doses."], lactation=["It is safe at usual daily doses."],
    moa="It becomes calcitriol, which raises absorption of calcium and phosphate from the gut.",
    adverse={"common": ["It is usually well tolerated."], "serious": ["Overdose causes high calcium with confusion, thirst, vomiting and kidney injury. It can last for weeks."]},
    interactions=["Phenytoin, phenobarbital, carbamazepine, primidone and rifampicin speed its breakdown. Higher doses may be needed.", "Steroids reduce its effect.", "Thiazides add to high calcium."],
    contra=["Do not give it in hypercalcaemia or vitamin D toxicity."], cautions=["Take care in sarcoidosis, tuberculosis and lymphoma, which make active vitamin D and can cause high calcium.", "Do not repeat 600,000-unit injections. Toxicity from these is well known in India."],
    admin=["Give it with a meal that contains fat.", "Give enough calcium with it."], monitor=["Check calcium, phosphate and alkaline phosphatase at about 4 weeks in deficiency with low calcium.", "Check 25-hydroxyvitamin D after the course when there is doubt."],
    refs=["p7_sfe_hypoca", "r10_iap_vitd"], check=["The weekly 60,000-unit course and the maintenance dose in adults are common Indian practice, not from the cited guidelines"])

add("calcitriol", "Calcitriol and alfacalcidol", "Active vitamin D", [("Onset", "1 to 3 days"), ("Half-life", "Calcitriol about 5 to 8 h")],
    summary="Calcitriol and alfacalcidol are vitamin D that does not need the kidney. They act within days, so they are used in hypoparathyroidism, after neck surgery and in kidney failure. Their main danger is high calcium.",
    adult=[D("Hypoparathyroidism or severe hypocalcaemia", ("Oral", ["Either drug: start 0.25 to 0.5 micrograms a day and adjust to the calcium level (UK emergency guidance)", "Calcitriol: usual range 0.5 to 2 micrograms a day", "Alfacalcidol (UK label): start 1 microgram a day, or 0.5 micrograms in older people; most respond to 1 to 3 micrograms a day"]))],
    paeds=[D("Hypocalcaemia or rickets that needs active vitamin D (alfacalcidol, UK label)", ("Oral", ["Newborn: 0.05 to 0.1 micrograms/kg a day", "Under 20 kg: 0.05 micrograms/kg a day", "20 kg and over: 1 microgram a day"]))],
    renal=["Both work in kidney failure. Control phosphate first, and check calcium often."], hepatic=["Prefer calcitriol in severe liver disease, because alfacalcidol is activated in the liver."], pregnancy=["Use it only when it is needed, with close checks of calcium."], lactation=["It passes into milk. Check the baby's calcium."],
    moa="Calcitriol acts directly on the gut, bone and kidney to raise calcium. Alfacalcidol is changed into calcitriol by the liver.",
    adverse={"common": ["Raised calcium, thirst, nausea and constipation may occur."], "serious": ["Severe hypercalcaemia, kidney stones and kidney injury can occur."]},
    interactions=["Thiazides and calcium supplements raise the risk of high calcium.", "High calcium makes digoxin toxic.", "Phenytoin, phenobarbital and carbamazepine lower the effect.", "Bile acid binders reduce absorption."],
    contra=["Do not give it in hypercalcaemia or vitamin D toxicity."], cautions=["Some alfacalcidol capsules contain peanut or sesame oil. Ask about allergy."], admin=["Give it at the same time each day.", "If calcium rises too high, stop it for about a week and restart at half the dose."],
    monitor=["Check calcium at least weekly while the dose is changing, then every 2 to 4 weeks, then every few months.", "In hypoparathyroidism aim for a calcium at the lower end of normal, to protect the kidneys."],
    refs=["p7_sfe_hypoca", "r10_onealpha"], check=["The calcitriol range of 0.5 to 2 micrograms is the standard US range and was not re-read for this version"])

add("pamidronate", "Pamidronate", "Bisphosphonate", [("Onset", "Calcium falls within 1 to 2 days, lowest at 2 to 7 days"), ("Elimination", "Unchanged in urine")],
    summary="Pamidronate lowers calcium in cancer by stopping bone breakdown. Zoledronic acid works better and is given faster, but pamidronate is cheaper and can be given slowly. Rehydrate the patient first.",
    adult=[D("Hypercalcaemia of cancer, corrected calcium 12 to 13.5 mg/dL (3 to 3.4 mmol/L)", ("IV infusion", ["60 to 90 mg once over 2 to 24 hours", "Repeat after at least 7 days if needed"])), D("Hypercalcaemia of cancer, corrected calcium above 13.5 mg/dL (3.4 mmol/L)", ("IV infusion", ["90 mg once over 2 to 24 hours"])),
           D("Bone metastases or myeloma", ("IV infusion", ["90 mg every 3 to 4 weeks: over 2 hours in breast cancer, over 4 hours in myeloma"]))],
    paeds_note="The label gives no dose for children. It is used by specialists in osteogenesis imperfecta.", renal=["It can damage the kidneys. Infuse over more than 2 hours in kidney impairment, and never give more than 90 mg at once.", "Avoid it for bone metastases when kidney impairment is severe."], hepatic=["No change is needed in mild to moderate disease."],
    pregnancy=["It may harm the baby. Avoid it."], lactation=["Avoid it, because data are lacking."],
    moa="It binds to bone and switches off osteoclasts.",
    adverse={"common": ["Fever and aches occur in the first 2 days.", "Redness and pain at the vein may occur."], "serious": ["Low calcium, phosphate, potassium and magnesium can follow.", "Kidney injury can occur.", "Osteonecrosis of the jaw and atypical thigh fractures can follow long use.", "Eye inflammation can occur."]},
    interactions=["Aminoglycosides add to low calcium.", "NSAIDs and other nephrotoxic drugs add to kidney injury."],
    contra=["Do not give it in allergy to a bisphosphonate."], cautions=["Correct vitamin D deficiency first.", "Get dental treatment done first when there is time."], admin=["For hypercalcaemia, dilute it in 1 L of 0.9% or 0.45% saline or 5% glucose.", "Do not mix it with calcium-containing fluid such as Ringer's lactate."],
    monitor=["Check creatinine before each dose.", "Check calcium, phosphate, magnesium and potassium for a week."], refs=["r10_pamidronate", "p7_sfe_hyperca"], check=["UK guidance allows 30 to 90 mg at 20 mg an hour"])

add("calcitonin", "Calcitonin (salmon)", "Calcium-lowering hormone", [("Onset", "4 to 6 h"), ("Duration", "Effect fades after about 48 h")],
    summary="Calcitonin lowers calcium within hours, sooner than any bisphosphonate, but the fall is modest and wears off in about two days. It buys time in severe hypercalcaemia while fluid and a bisphosphonate take effect.",
    adult=[D("Hypercalcaemia, early treatment", ("SC or IM", ["4 units/kg every 12 hours", "Second step, if calcium has not improved: 8 units/kg every 12 hours", "Third step, if there is still no response: 8 units/kg every 6 hours, the maximum", "Wait 1 to 2 days before the second step, and 2 more days before the third"]))],
    paeds_note="Safety and effect in children have not been established.", renal=["No dose change is given in the label."], hepatic=NOHEP, pregnancy=["Use it only when it is clearly needed."], lactation=["Data are lacking, and it may reduce milk."],
    moa="It blocks osteoclasts and increases loss of calcium in the urine.",
    adverse={"common": ["Nausea, flushing and soreness at the site are common."], "serious": ["Anaphylaxis can occur.", "Calcium can fall too low.", "Long use has been linked with a higher rate of cancer."]},
    interactions=["It can lower the lithium level."], contra=["Do not give it in allergy to salmon calcitonin."], cautions=["Consider a skin test when allergy is suspected.", "The effect is lost with repeated doses."], admin=["Give IM and split the sites if the volume is above 2 mL."], monitor=["Check calcium every 6 to 12 hours at first."],
    refs=["r10_calcitonin"], check=["The time to onset and loss of effect are standard teaching"])

add("sodium-chloride-iv", "Sodium chloride 0.9% and 0.45% (IV)", "Crystalloid", [("0.9% per litre", "Sodium 154, chloride 154 mmol; 308 mOsm"), ("0.45% per litre", "Sodium 77, chloride 77 mmol; 154 mOsm")],
    summary="Normal saline (0.9%) is the usual resuscitation and maintenance fluid when the brain is injured, because it does not lower plasma tonicity. Large volumes raise chloride and cause a mild acidosis. Half-normal saline (0.45%) is hypotonic. It is for replacing water in hypernatraemia and is avoided in brain swelling.",
    adult=[D("Shock or hypovolaemia (0.9%)", ("IV", ["500 mL in less than 15 minutes, then reassess and repeat", "Get senior help once 2 L has been given"])), D("Maintenance (0.9%)", ("IV", ["25 to 30 mL/kg a day of water in all", "20 to 25 mL/kg a day if older, frail, or with heart or kidney failure"])),
           D("Hypernatraemia, when water by the gut is not possible (0.45%)", ("IV", ["By the calculated water deficit plus losses; adjust to sodium every 4 to 6 hours"]))],
    paeds=[D("Shock (0.9%)", ("IV", ["10 mL/kg in less than 10 minutes, then reassess", "Term newborn: 10 to 20 mL/kg in less than 10 minutes"])), D("Maintenance (0.9%, usually with 5% glucose)", ("IV", ["In a day: 100 mL for each kg up to 10, then 50 mL for each kg from 11 to 20, then 20 mL for each kg above 20", "Example: a child of 25 kg needs 1600 mL a day. The maintenance calculator on the protocol page works it out", "Give 50 to 80% of this when water retention is likely, as in brain illness"]))],
    renal=["Give less when urine output is low."], hepatic=["Avoid large volumes in cirrhosis with ascites."], pregnancy=["It is safe when fluid is needed."], lactation=["It is safe."],
    moa="Saline stays outside cells and refills the circulation and tissues. Only about a quarter stays in the circulation after an hour.",
    adverse={"common": ["Oedema can occur."], "serious": ["Fluid overload and pulmonary oedema can occur.", "Hyperchloraemic acidosis follows large volumes.", "0.45% saline can lower sodium and worsen brain swelling."]},
    interactions=["Conventional and liposomal amphotericin B must not be mixed with saline.", "Extra sodium lowers the lithium level."],
    contra=["Do not give 0.45% saline to a patient with raised intracranial pressure or hyponatraemia."], cautions=["Take care in heart failure.", "Sodium can rise fast when 0.9% saline restores volume in chronic hyponatraemia."],
    admin=["Read the label. Bags of 0.9%, 0.45% and 3% look alike."], monitor=["Check fluid balance and electrolytes at least daily."], refs=["p7_nice_cg174", "p7_nice_ng29", "p7_esicm2024", "p7_oddo2018"])

add("ringers-lactate", "Ringer's lactate (Hartmann's)", "Balanced crystalloid", [("Per litre", "Sodium 130 to 131, potassium 4 to 5, calcium 1.4 to 2, chloride 109 to 111, lactate 28 to 29 mmol"), ("Osmolarity", "About 273 mOsm/L, slightly hypotonic")],
    summary="Ringer's lactate is a balanced fluid that causes less acidosis than saline. It is good for general surgery, trauma without head injury and gastroenteritis. It is slightly hypotonic, so large volumes are avoided when the brain is swollen.",
    adult=[D("Shock or hypovolaemia without brain injury", ("IV", ["500 mL in less than 15 minutes, then reassess and repeat"])), D("Replacement of losses", ("IV", ["By the volume and content of the loss"]))],
    paeds=[D("Shock without brain injury", ("IV", ["10 mL/kg in less than 10 minutes, then reassess"]))], renal=["The small amount of potassium is not usually a problem, but follow the label and avoid it in hyperkalaemia."], hepatic=["Lactate may build up in severe liver failure."],
    pregnancy=["It is safe when fluid is needed."], lactation=["It is safe."], moa="Lactate is turned into bicarbonate by the liver, so the fluid does not add acid.",
    adverse={"common": ["Oedema can occur."], "serious": ["Fluid overload can occur.", "Sodium can fall, with brain swelling in patients at risk.", "Allergic reactions are rare."]},
    interactions=["In a newborn aged 28 days or less it must not be given with ceftriaxone, even through another line. Deaths have occurred.", "In older patients flush the line between ceftriaxone and this fluid.", "Do not run it with blood in the same line, because the calcium can cause clotting."],
    contra=["Do not give it with ceftriaxone in a newborn.", "The label says to avoid it in lactic acidosis or severe metabolic acidosis."], cautions=["Avoid it in hyponatraemia and raised intracranial pressure.", "Traumatic brain injury: the 2024 European guideline prefers 0.9% saline."],
    admin=["Many medicines are not compatible with it because of the calcium. Check first."], monitor=["Check fluid balance, sodium and potassium at least daily."], refs=["r10_ringer", "p7_nice_cg174", "p7_nice_ng29", "p7_esicm2024"])

add("plasma-lyte", "Plasma-Lyte 148", "Balanced isotonic crystalloid", [("Per litre", "Sodium 140, potassium 5, magnesium 1.5, chloride 98, acetate 27, gluconate 23 mmol"), ("Osmolarity", "About 295 mOsm/L")],
    summary="Plasma-Lyte is balanced and nearly isotonic. That makes it an option when saline has caused a high chloride and acidosis in a patient with a brain lesion. In traumatic brain injury, guidelines still prefer 0.9% saline, on weak evidence.",
    adult=[D("Shock or hypovolaemia", ("IV", ["500 mL in less than 15 minutes, then reassess and repeat"])), D("Maintenance or replacement", ("IV", ["By daily need and losses"]))],
    paeds=[D("Shock", ("IV", ["10 mL/kg in less than 10 minutes, then reassess"]))], renal=["It contains potassium 5 mmol/L and magnesium. Take care in severe kidney failure."], hepatic=["Acetate does not depend on the liver, so it suits liver disease better than lactate."],
    pregnancy=["It is safe when fluid is needed."], lactation=["It is safe."], moa="Acetate and gluconate are turned into bicarbonate, and the chloride is close to that of plasma.",
    adverse={"common": ["Oedema can occur."], "serious": ["Fluid overload can occur.", "Allergic reactions are rare."]}, interactions=["It has no calcium, so it can run with blood.", "Its potassium adds to potassium-raising drugs."],
    contra=["Do not give it in hyperkalaemia or severe metabolic alkalosis."], cautions=["Traumatic brain injury: the 2024 European guideline prefers 0.9% saline."], admin=["Check the compatibility of added medicines."], monitor=["Check fluid balance and electrolytes at least daily."],
    refs=["p7_esicm2024", "p7_nice_cg174", "p7_nice_ng29"], check=["Osmolarity and the points on liver disease and blood come from general product knowledge"])

add("urea-oral", "Urea (oral)", "Osmotic aquaretic", [("Elimination", "Unchanged in urine"), ("Onset", "Within a day")],
    summary="Oral urea makes the kidney excrete water, so it raises sodium in SIADH without strict fluid restriction. The European guideline lists it as second-line. It tastes bitter, and it is a powder that must be weighed or come in sachets.",
    adult=[D("SIADH, when fluid restriction is not enough", ("Oral or feeding tube", ["0.25 to 0.5 g/kg a day, once or in 2 doses", "Often 15 to 30 g a day"]))],
    paeds_note="Use in children is for specialists only. No dose is given here.", renal=["It raises blood urea without harming the kidney. Avoid it in advanced kidney disease."], hepatic=["Avoid it in cirrhosis or hepatic encephalopathy, because it can raise ammonia."], pregnancy=["Data are lacking. Avoid it."], lactation=["Data are lacking."],
    moa="The kidney excretes the urea, and it takes water with it. This raises plasma sodium.",
    adverse={"common": ["A bitter taste, nausea and diarrhoea are common."], "serious": ["Sodium can rise too fast.", "Dehydration can occur if the patient cannot drink."]},
    interactions=["Do not combine it with tolvaptan, because sodium can rise too fast."], contra=["Do not give it in hypovolaemia or salt wasting.", "Do not give it in severe liver or kidney failure."], cautions=["Do not use it for severe symptoms. Those need 3% saline."],
    admin=["Mix it in water or sweet juice, after a meal.", "Use only a product made for people to swallow, not laboratory or fertiliser urea."], monitor=["Check sodium after 6 to 12 hours, then daily. Keep the rise within the usual limits.", "A high blood urea is expected and does not mean kidney injury."],
    refs=["hypona"], check=["The 15 to 30 g range, the timing and the cautions are common practice", "Pharmacy supply in India needs a local check"])

add("sulfadiazine", "Sulfadiazine", "Sulfonamide antibacterial", [("Half-life", "About 10 h"), ("CSF", "Enters CSF well"), ("Elimination", "Urine, poorly soluble when acid")],
    summary="Sulfadiazine with pyrimethamine and leucovorin is the classic treatment for cerebral toxoplasmosis. It is hard to find in many parts of India, where co-trimoxazole is used instead. Its special risk is crystals in the urine, so the patient must drink well.",
    adult=[D("Toxoplasma encephalitis, for at least 6 weeks, with pyrimethamine and leucovorin", ("Oral", ["60 kg or less: 1 g every 6 hours", "Over 60 kg: 1.5 g every 6 hours"])), D("Maintenance after toxoplasma encephalitis", ("Oral", ["2 to 4 g a day in 2 to 4 doses, with pyrimethamine and leucovorin"]))],
    paeds=[D("Over 2 months, general label dose", ("Oral", ["Start 75 mg/kg once, then 150 mg/kg a day in 4 to 6 doses, maximum 6 g a day"])), D("Congenital toxoplasmosis (specialist), with pyrimethamine and leucovorin", ("Oral", ["50 mg/kg twice a day for 12 months"]))],
    paeds_note="Do not use it under 2 months of age, except for congenital toxoplasmosis.", renal=["Avoid it in severe kidney impairment. Reduce the dose and check for crystals in milder disease."], hepatic=["Avoid it in severe liver disease."],
    pregnancy=["Avoid it near term, because it can cause kernicterus. For toxoplasmosis in pregnancy take specialist advice."], lactation=["The label says not to breastfeed."],
    moa="It blocks folate synthesis in the parasite. Pyrimethamine blocks the next step, so the two act together.",
    adverse={"common": ["Rash, fever, nausea and headache are common, more so in HIV."], "serious": ["Stevens-Johnson syndrome can occur.", "Crystals in the urine can cause kidney injury.", "Neutrophils and platelets can fall.", "Haemolysis can occur in G6PD deficiency.", "Hepatitis can occur."]},
    interactions=["It raises the effect of warfarin, phenytoin and sulfonylureas.", "It adds to methotrexate toxicity.", "Folic acid can weaken it against Toxoplasma. Use leucovorin."],
    contra=["Do not give it in sulfonamide allergy.", "Do not give it under 2 months (except congenital toxoplasmosis), at term or in breastfeeding."], cautions=["Test for G6PD deficiency when you can.", "Stop it at the first sign of a rash."],
    admin=["Give each dose with a full glass of water. Aim for a good urine output.", "Alkaline urine helps to prevent crystals."], monitor=["Check the blood count, creatinine and urine twice in the first week, then weekly.", "Check liver tests."], refs=["r10_sulfadiazine", "r3n_nih_toxo"], check=["The kidney and liver advice is general, not a set of label doses"])

add("artemether-lumefantrine", "Artemether-lumefantrine", "Artemisinin combination for malaria", [("Tablet", "Artemether 20 mg with lumefantrine 120 mg"), ("Half-life", "Artemether about 2 h, lumefantrine 3 to 6 days")],
    summary="Artemether-lumefantrine is an oral course for uncomplicated falciparum malaria, and completes treatment after IV artesunate. India's malaria policy uses it in the north-eastern states. It is not for severe malaria on its own, and must be taken with fatty food.",
    adult=[D("Uncomplicated falciparum malaria, or after parenteral artesunate (35 kg and over)", ("Oral", ["4 tablets at 0, 8, 24, 36, 48 and 60 hours (6 doses, 24 tablets)"]))],
    paeds=[D("Uncomplicated falciparum malaria, or after parenteral artesunate", ("Oral, tablets for each of 6 doses at 0, 8, 24, 36, 48 and 60 hours", ["5 to under 15 kg: 1 tablet", "15 to under 25 kg: 2 tablets", "25 to under 35 kg: 3 tablets", "35 kg and over: 4 tablets"]))],
    renal=["No change is needed in mild to moderate impairment. Take care in severe impairment."], hepatic=["No change is needed in mild to moderate impairment. Take care in severe impairment."],
    pregnancy=["The World Health Organization accepts it in all trimesters. India's 2013 policy advised quinine in the first trimester, so follow the current national advice."], lactation=["It can be used."],
    moa="Artemether kills parasites quickly. Lumefantrine clears the rest over days.",
    adverse={"common": ["Headache, dizziness, poor appetite, weakness and joint pain are common."], "serious": ["The QT interval can lengthen.", "Allergic reactions can occur.", "Haemolysis can appear weeks later."]},
    interactions=["Carbamazepine, phenytoin, phenobarbital and rifampicin lower its levels and are contraindicated by the label.", "Avoid other drugs that lengthen the QT interval, and quinine, unless there is no choice.", "It can make hormonal contraception less effective."],
    contra=["Do not give it in allergy to either drug.", "Do not give it with strong enzyme inducers such as carbamazepine, phenytoin or rifampicin."], cautions=["Avoid it with a long QT interval, low potassium or low magnesium."],
    admin=["Give it with milk or food that contains fat.", "Repeat the dose if the patient vomits within 1 hour.", "Tablets can be crushed in water."], monitor=["Repeat the blood film if fever goes on beyond 48 to 72 hours.", "Do an ECG when there is a risk of a long QT interval."],
    refs=["r10_coartem", "d07_nvbdcp2013"], check=["The advice for pregnancy has changed since 2013. Check the current Indian policy"])

add("sulfadoxine-pyrimethamine", "Sulfadoxine-pyrimethamine", "Antifolate antimalarial, partner of artesunate", [("Half-life", "Sulfadoxine about 7 days, pyrimethamine about 4 days")],
    summary="A single dose of sulfadoxine-pyrimethamine is the partner drug for three days of artesunate in most of India. It is not used alone, and it is not used in the north-eastern states because of resistance.",
    adult=[D("Falciparum malaria, with artesunate 4 mg/kg a day for 3 days", ("Oral, once on day 1", ["Sulfadoxine 25 mg/kg with pyrimethamine 1.25 mg/kg", "Usual adult dose 1500 mg with 75 mg"]))],
    paeds=[D("Falciparum malaria, with artesunate for 3 days", ("Oral, once on day 1", ["Sulfadoxine 25 mg/kg with pyrimethamine 1.25 mg/kg"]))], paeds_note="Avoid it in the first weeks of life, because of kernicterus.",
    renal=["Avoid it in severe kidney impairment."], hepatic=["Avoid it in severe liver disease."], pregnancy=["Avoid it in the first trimester and near term. Follow national malaria advice."], lactation=["Avoid it when the baby is premature, jaundiced or G6PD deficient."],
    moa="The two drugs block two steps in the folate pathway of the parasite.",
    adverse={"common": ["Nausea, headache and rash may occur."], "serious": ["Stevens-Johnson syndrome can occur, and the drug stays in the body for weeks.", "Blood counts can fall.", "Haemolysis can occur in G6PD deficiency."]},
    interactions=["Co-trimoxazole adds to toxicity. Do not give both.", "Phenytoin and methotrexate add to folate deficiency.", "Folic acid at high dose can weaken it."],
    contra=["Do not give it in sulfonamide allergy.", "Do not give it in folate-deficient megaloblastic anaemia."], cautions=["Do not use it in areas with known resistance."], admin=["Give the whole dose at once, with water."], monitor=["Watch for a rash over the next weeks.", "Repeat the blood film if fever goes on."],
    refs=["d07_nvbdcp2013"], check=["Dosing follows India's 2013 policy. Check for a newer national policy", "The safety points are standard for this drug and were not read from a label"])

add("primaquine", "Primaquine", "8-aminoquinoline antimalarial", [("Half-life", "About 6 h"), ("Activation", "By CYP2D6")],
    summary="Primaquine clears the liver stage of vivax malaria and prevents relapse. A single dose also stops falciparum malaria from spreading. It breaks down red cells in G6PD deficiency, so test before a 14-day course.",
    adult=[D("Vivax malaria, prevention of relapse, G6PD normal", ("Oral", ["India: 0.25 mg/kg a day (usually 15 mg) for 14 days", "The World Health Organization allows 0.5 mg/kg a day for 7 or 14 days"])), D("Vivax malaria with G6PD deficiency that is not severe (specialist)", ("Oral", ["0.75 mg/kg once a week for 8 weeks, maximum 45 mg a dose"])),
           D("Falciparum malaria, single dose to stop spread", ("Oral", ["India: 0.75 mg/kg once on day 2 (usually 45 mg)", "World Health Organization: 0.25 mg/kg once; no G6PD test needed"]))],
    paeds=[D("Vivax malaria, prevention of relapse, G6PD normal", ("Oral", ["India: 0.25 mg/kg a day for 14 days, maximum 15 mg a day"]))], paeds_note="India's policy does not give it to infants. The World Health Organization now has products for babies of 1 month and over.",
    renal=NORENAL, hepatic=["Take care in severe liver disease."], pregnancy=["Do not give it. The baby's G6PD status is unknown."], lactation=["Give it only if the baby has been tested and is not G6PD deficient."],
    moa="Its breakdown products damage the parasite in the liver and in its sexual stage. They also stress red cells.",
    adverse={"common": ["Abdominal pain and nausea are common on an empty stomach."], "serious": ["Severe haemolysis can occur in G6PD deficiency.", "Methaemoglobinaemia can occur."]},
    interactions=["Avoid other drugs that cause haemolysis or suppress the marrow."], contra=["Do not give it in severe G6PD deficiency, pregnancy or infancy (India).", "Do not give it in active rheumatoid arthritis or lupus with a low white count."], cautions=["Do not give it during severe malaria. Wait until the patient has recovered and can eat."],
    admin=["Give it with food.", "Doses are of primaquine base."], monitor=["Tell the patient to stop and return if urine turns dark, or with jaundice or breathlessness.", "Check haemoglobin on days 3 to 7 when G6PD is low or unknown."],
    refs=["d07_nvbdcp2013", "r10_who_pq_primaquine", "r10_ashley2018"], check=["India's policy (0.75 mg/kg for falciparum) and that of the World Health Organization (0.25 mg/kg) differ. Follow the current national policy"])

add("quinine", "Quinine", "Cinchona antimalarial", [("Half-life", "About 11 h, longer in severe malaria"), ("Metabolism", "Liver")],
    summary="Quinine is the reserve drug for severe malaria when artesunate cannot be had. It lowers glucose, can stop the heart if given fast, and more patients die than with artesunate. It can also bring on a myasthenic crisis.",
    adult=[D("Severe malaria when artesunate and artemether are not available (dose as dihydrochloride salt)", ("IV infusion", ["Loading: 20 mg/kg over 4 hours", "Then 10 mg/kg over 4 hours, every 8 hours from the start of the loading dose", "Rate no more than 5 mg/kg an hour", "No loading dose if the patient had quinine or mefloquine in the last 24 hours"])),
           D("Completing treatment by mouth, with doxycycline or clindamycin", ("Oral", ["10 mg/kg every 8 hours, to complete 7 days"]))],
    paeds=[D("Severe malaria when artesunate and artemether are not available", ("IV infusion", ["Loading: 20 mg/kg over 4 hours, diluted in 10 mL/kg", "Then 10 mg/kg over 4 hours, every 8 hours", "Rate no more than 5 mg/kg an hour"]))],
    renal=["In acute kidney failure, or with no improvement, cut the dose by one third after 48 hours, for example 10 mg/kg every 12 hours."], hepatic=["Cut the dose by one third after 48 hours in severe liver disease."], pregnancy=["It can be used, but low glucose is common and severe. Artesunate is now preferred."], lactation=["It can be used."],
    moa="It stops the parasite from detoxifying haem.",
    adverse={"common": ["Ringing in the ears, deafness, headache and nausea (cinchonism) are common."], "serious": ["Low glucose can cause coma that looks like cerebral malaria.", "Arrhythmia and low pressure can follow fast infusion.", "Blindness can follow overdose.", "Thrombocytopenia and haemolytic uraemic syndrome can occur."]},
    interactions=["Other QT-lengthening drugs add to the risk of arrhythmia.", "It raises the digoxin level.", "It prolongs neuromuscular block."],
    contra=["Do not give it in myasthenia gravis, optic neuritis or a long QT interval, unless there is no other choice.", "Do not give it after blackwater fever or haemolysis from quinine."], cautions=["Never give it as an IV bolus. It has caused death."], boxed=["Quinine for leg cramps has caused fatal blood reactions. Do not use it for cramps."],
    admin=["Dilute it in 5% glucose, or glucose in saline: 250 to 500 mL in an adult.", "Use a pump or a drip counter.", "It can be given IM in the front of the thigh if a drip is not possible, diluted and split between two sites."], monitor=["Check glucose every 2 hours.", "Watch the ECG during the loading dose.", "Check blood pressure and fluid balance."],
    refs=["r10_who_severe", "r10_msf_quinine", "d07_nvbdcp2013"], check=["The dose is of the salt. 10 mg of the dihydrochloride is about 8.2 mg of base"])

add("rifaximin", "Rifaximin", "Gut antibiotic that is barely absorbed", [("Absorption", "Under 1%"), ("Elimination", "Stool, unchanged")],
    summary="Rifaximin changes the bacteria of the gut that make ammonia. Added to lactulose, it halves the risk of another episode of hepatic encephalopathy. It is for prevention after repeated episodes more than for the acute attack.",
    adult=[D("Prevention of recurrent hepatic encephalopathy, with lactulose", ("Oral", ["550 mg twice a day, long term", "In India 400 mg three times a day is also used"])), D("Travellers' diarrhoea from E. coli", ("Oral", ["200 mg three times a day for 3 days"]))],
    paeds_note="Safety and effect for hepatic encephalopathy have not been established under 18 years.", renal=["No change is needed. Data are lacking in severe impairment."], hepatic=["No change is needed, but levels in blood rise in severe disease (Child-Pugh C). Take care."], pregnancy=["Data are lacking. Avoid it when possible."], lactation=["Little is absorbed. Weigh the benefit."],
    moa="It blocks RNA synthesis in gut bacteria, so less ammonia reaches the blood.",
    adverse={"common": ["Nausea, dizziness, bloating, ankle swelling and tiredness are common."], "serious": ["Clostridioides difficile colitis can occur.", "Severe skin reactions are rare."]},
    interactions=["Ciclosporin and other P-glycoprotein inhibitors raise its level a great deal.", "The INR can change in patients on warfarin."], contra=["Do not give it in allergy to rifaximin, rifampicin or rifabutin."], cautions=["Trials left out patients with a MELD score of 25 or more."],
    admin=["Give it with or without food.", "Warn the patient that urine may turn reddish."], monitor=["Count stools and look for new encephalopathy."], refs=["r10_xifaxan", "p7_easl_he"])

add("acetylcysteine", "Acetylcysteine (IV)", "Antidote and glutathione donor", [("Half-life", "About 5.6 h"), ("Best effect", "Within 8 to 10 h of a paracetamol overdose")],
    summary="Acetylcysteine prevents liver failure after paracetamol overdose, and still helps when given late. It also raised survival without transplant in early acute liver failure from other causes. The commonest problem is a flushing, wheezing reaction during the first bag.",
    adult=[D("Paracetamol overdose (three-bag regimen, 300 mg/kg over 21 hours)", ("IV infusion", ["First: 150 mg/kg (maximum 15 g) over 1 hour, in 200 mL", "Second: 50 mg/kg (maximum 5 g) over 4 hours, in 500 mL", "Third: 100 mg/kg (maximum 10 g) over 16 hours, in 1000 mL", "These maximums are for a weight of 100 kg or more"])),
           D("Acute liver failure not due to paracetamol, coma grade 1 or 2 (specialist)", ("IV infusion", ["First: 150 mg/kg over 1 hour", "Then 12.5 mg/kg an hour for 4 hours", "Then 6.25 mg/kg an hour for 67 hours"]))],
    paeds=[D("Paracetamol overdose, 21 to 40 kg", ("IV infusion", ["First: 150 mg/kg over 1 hour, in 100 mL", "Second: 50 mg/kg over 4 hours, in 250 mL", "Third: 100 mg/kg over 16 hours, in 500 mL"])), D("Paracetamol overdose, 5 to 20 kg", ("IV infusion", ["First: 150 mg/kg over 1 hour, in 3 mL/kg", "Second: 50 mg/kg over 4 hours, in 7 mL/kg", "Third: 100 mg/kg over 16 hours, in 14 mL/kg"]))],
    renal=NORENAL, hepatic=["No change is needed."], pregnancy=["Give it without delay. Paracetamol overdose is the greater danger to mother and baby."], lactation=["It can be used."],
    moa="It rebuilds glutathione, which makes the toxic product of paracetamol harmless. It may also improve blood flow in the liver.",
    adverse={"common": ["Nausea, vomiting, flushing and itching are common, mostly in the first 2 hours."], "serious": ["Anaphylactoid reactions with wheeze and low pressure can occur.", "In children, too much diluent has caused low sodium and seizures."]},
    interactions=["Activated charcoal binds oral acetylcysteine, but not the IV form."], contra=["There is no absolute contraindication in paracetamol poisoning. An earlier reaction is not a reason to withhold it."], cautions=["Reactions are more common in asthma. Give the first bag slowly."],
    admin=["Dilute it in 5% glucose, 0.45% saline or water for injection. In a patient with brain swelling, discuss the choice and volume with intensive care.", "If a reaction occurs, stop the infusion, treat it, and restart at half the rate."], monitor=["Check paracetamol level, INR, liver tests, creatinine, glucose and pH before it starts and near the end.", "Go on with the third bag if the INR or liver enzymes are still getting worse.", "Watch sodium in children."],
    refs=["r10_acetadote", "r10_lee2009"], check=["Two-bag and shorter regimens are used in some countries. Follow your poisons centre", "The regimen for other causes of liver failure is from the 2009 trial"])

add("spironolactone", "Spironolactone", "Aldosterone antagonist, potassium-sparing diuretic", [("Half-life", "Active products about 14 to 17 h"), ("Onset", "2 to 3 days")],
    summary="Spironolactone blocks aldosterone, so sodium is lost and potassium is kept. It treats ascites, heart failure and hyperaldosteronism, and prevents attacks in some patients with hypokalaemic periodic paralysis. The danger is hyperkalaemia.",
    adult=[D("Hypokalaemic periodic paralysis, prevention (specialist)", ("Oral", ["25 to 100 mg a day"])), D("Oedema and ascites in cirrhosis", ("Oral", ["Start 100 mg a day in 1 or 2 doses; range 25 to 200 mg a day", "Wait at least 5 days before raising the dose"])), D("Heart failure with reduced ejection fraction", ("Oral", ["25 mg once a day, up to 50 mg if tolerated", "eGFR 30 to 50: consider 25 mg every other day"])),
           D("Hypertension", ("Oral", ["25 to 100 mg a day"])), D("Primary hyperaldosteronism", ("Oral", ["100 to 400 mg a day before surgery; the lowest effective dose long term"]))],
    paeds_note="The label gives no established dose for children. Paediatric units use 1 to 3 mg a day for each kg.", renal=["The risk of hyperkalaemia rises as kidney function falls. Avoid it when eGFR is below 30."], hepatic=["Start in hospital in cirrhosis. A shift in fluid or electrolytes can bring on encephalopathy."],
    pregnancy=["Avoid it. It may affect sexual development of a male baby."], lactation=["Small amounts pass into milk. It can be used if needed."], moa="It blocks the aldosterone receptor in the collecting duct.",
    adverse={"common": ["Breast swelling or pain, irregular periods and dizziness are common."], "serious": ["Hyperkalaemia can be fatal.", "Low sodium and kidney impairment can occur."]},
    interactions=["ACE inhibitors, ARBs, trimethoprim, NSAIDs, heparin and potassium supplements add to hyperkalaemia.", "It raises lithium and digoxin levels."],
    contra=["Do not give it in hyperkalaemia, Addison's disease or with eplerenone."], cautions=["Do not use it in hyperkalaemic periodic paralysis."], admin=["Give it at the same time each day, always with food or always without."], monitor=["Check potassium and creatinine within 1 week, then monthly for 3 months, then every 3 to 6 months.", "Stop it if potassium goes above 5.5 mmol/L."],
    refs=["r10_aldactone", "p7_statland2018"], check=["The figure for children and the limit of 5.5 mmol/L are common practice"])

add("hydrochlorothiazide", "Hydrochlorothiazide", "Thiazide diuretic", [("Half-life", "6 to 15 h"), ("Onset", "2 h, lasts 6 to 12 h")],
    summary="Hydrochlorothiazide is a mild diuretic for hypertension and oedema. In neurology it matters for three reasons. It is a common cause of low sodium and potassium, it prevents attacks of hyperkalaemic periodic paralysis, and it reduces urine in nephrogenic diabetes insipidus.",
    adult=[D("Hyperkalaemic periodic paralysis, prevention (specialist)", ("Oral", ["25 to 75 mg a day"])), D("Nephrogenic diabetes insipidus (off-label)", ("Oral", ["Start 50 mg a day; up to 100 mg a day, with a low-salt diet"])), D("Hypertension", ("Oral", ["12.5 to 25 mg once a day, up to 50 mg a day"])), D("Oedema", ("Oral", ["25 to 100 mg a day in 1 or 2 doses"]))],
    paeds=[D("Hypertension or oedema", ("Oral", ["Under 6 months: up to 3 mg/kg a day in 2 doses, maximum 37.5 mg a day", "6 months to under 2 years: 1 to 2 mg/kg a day in 1 or 2 doses, maximum 37.5 mg a day", "2 to 12 years: 1 to 2 mg/kg a day in 1 or 2 doses, maximum 100 mg a day"]))],
    renal=["It works poorly when eGFR is below 30. Do not give it in anuria."], hepatic=["Take care in severe disease. Electrolyte change can bring on coma."], pregnancy=["Avoid it as routine. It crosses the placenta."], lactation=["Low doses are acceptable. High doses can reduce milk."],
    moa="It blocks sodium and chloride uptake in the distal tubule. In diabetes insipidus, mild volume loss makes the proximal tubule take up more water.",
    adverse={"common": ["Low potassium, passing more urine, dizziness and high uric acid are common."], "serious": ["Severe low sodium can occur, mostly in older women in the first weeks.", "High calcium can occur.", "Acute myopia and angle-closure glaucoma can occur.", "Long use raises the risk of skin cancer other than melanoma."]},
    interactions=["It raises the lithium level and can cause toxicity.", "Carbamazepine, oxcarbazepine and SSRIs add to low sodium.", "Steroids add to low potassium.", "Topiramate levels rise a little.", "NSAIDs weaken it."],
    contra=["Do not give it in anuria.", "Do not give it in sulfonamide allergy, according to the label."], cautions=["Avoid it in anyone who has had low sodium from a thiazide.", "Stop it in hypercalcaemia.", "Avoid thiazides in Andersen-Tawil syndrome."], admin=["Give it in the morning."], monitor=["Check sodium, potassium and creatinine after 1 to 2 weeks, then every 6 to 12 months."],
    refs=["r10_hctz", "p7_statland2018"], check=["The starting dose of 12.5 mg in hypertension is common practice"])

DRUGS = [M(i, m["name"], m["cls"], [], [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]

IND = {
"salbutamol": [(RENAL, [("Severe hyperkalaemia", "with insulin and glucose")]), (RESP, [("Asthma and bronchospasm", None)]), (NEURO, [("Hyperkalaemic periodic paralysis", "inhaler at the start of an attack")])],
"sodium-zirconium-cyclosilicate": [(RENAL, [("Hyperkalaemia", "not alone in an emergency")])],
"calcium-polystyrene-sulfonate": [(RENAL, [("Hyperkalaemia", "slow; not alone in an emergency")])],
"calcium-chloride": [(EM, [("Cardiac arrest from hyperkalaemia", None)]), (RENAL, [("Acute symptomatic hypocalcaemia", "central line")])],
"calcium-oral": [(ENDO, [("Mild hypocalcaemia", None), ("Bone protection", "with vitamin D")])],
"cholecalciferol": [(ENDO, [("Vitamin D deficiency", None), ("Bone protection on antiseizure drugs or steroids", None)]), (PAED, [("Rickets", None)])],
"calcitriol": [(ENDO, [("Hypoparathyroidism", None), ("Hypocalcaemia after neck surgery", None)]), (RENAL, [("Bone disease of kidney failure", None)])],
"pamidronate": [(ONC, [("Hypercalcaemia of cancer", None), ("Bone metastases and myeloma", None)])],
"calcitonin": [(ENDO, [("Severe hypercalcaemia", "first 48 hours")])],
"sodium-chloride-iv": [(NCC, [("Resuscitation and maintenance in brain injury", "0.9%")]), (RENAL, [("Hypovolaemia", "0.9%"), ("Hypernatraemia", "0.45%")])],
"ringers-lactate": [(SURG, [("Fluid for surgery and trauma", "not for large volumes in brain injury")]), (RENAL, [("Hypovolaemia and gastroenteritis", None)])],
"plasma-lyte": [(NCC, [("Fluid when saline has caused high chloride", None)]), (SURG, [("Resuscitation and maintenance", None)])],
"urea-oral": [(NEURO, [("SIADH", "second line")])],
"sulfadiazine": [(NEURO, [("Toxoplasma encephalitis", "with pyrimethamine and leucovorin")])],
"artemether-lumefantrine": [(INF, [("Uncomplicated falciparum malaria", None), ("After IV artesunate in severe malaria", None)])],
"sulfadoxine-pyrimethamine": [(INF, [("Falciparum malaria", "with artesunate")])],
"primaquine": [(INF, [("Vivax malaria, prevention of relapse", None), ("Falciparum malaria, to stop spread", None)])],
"quinine": [(INF, [("Severe malaria", "when artesunate is not available")])],
"rifaximin": [(NEURO, [("Hepatic encephalopathy, prevention of recurrence", "with lactulose")]), (INF, [("Travellers' diarrhoea", None)])],
"acetylcysteine": [(EM, [("Paracetamol overdose", None)]), (NCC, [("Early acute liver failure from other causes", "specialist")])],
"spironolactone": [(CV, [("Heart failure", None), ("Hypertension", None)]), (RENAL, [("Ascites and oedema in cirrhosis", None)]), (ENDO, [("Primary hyperaldosteronism", None)]), (NEURO, [("Hypokalaemic periodic paralysis", "prevention")])],
"hydrochlorothiazide": [(CV, [("Hypertension", None)]), (RENAL, [("Oedema", None), ("Nephrogenic diabetes insipidus", "off-label")]), (NEURO, [("Hyperkalaemic periodic paralysis", "prevention")])],
}
ALERTS = {
"calcium-chloride": [("lasa", "Calcium chloride and calcium gluconate are confused. The same volume of chloride holds three times as much calcium."), ("route", "IV only, by a central line when possible. Leakage causes tissue necrosis.")],
"calcium-oral": [("dose_unit", "Labels give either the salt or elemental calcium. Prescribe elemental calcium.")],
"cholecalciferol": [("dose_unit", "Weekly 60,000-unit sachets taken every day by mistake have caused severe hypercalcaemia. Write the day of the week.")],
"calcitriol": [("dose_unit", "Doses are in micrograms, not milligrams.")],
"sodium-chloride-iv": [("lasa", "Bags of 0.9%, 0.45% and 3% sodium chloride look alike. Read the strength twice.")],
"ringers-lactate": [("boxed", "Never with ceftriaxone in a newborn. Deaths have occurred.")],
"primaquine": [("boxed", "Test for G6PD deficiency before a 14-day course. It can cause severe haemolysis.")],
"quinine": [("route", "Never give it as an IV bolus."), ("dose_unit", "Say whether the dose is of salt or base."), ("boxed", "It can bring on a myasthenic crisis and severe low glucose.")],
"acetylcysteine": [("dose_unit", "Three bags have three different doses and rates. Mistakes are common. Check each bag with a second person.")],
"spironolactone": [("boxed", "Hyperkalaemia, above all with ACE inhibitors, ARBs or kidney impairment.")],
}
TERMS = {"salbutamol": ["salbutamol"], "sodium-zirconium-cyclosilicate": ["sodium zirconium cyclosilicate"], "calcium-polystyrene-sulfonate": ["calcium polystyrene sulfonate"], "calcium-chloride": ["calcium chloride"],
         "calcium-oral": ["oral calcium"], "cholecalciferol": ["cholecalciferol", "vitamin d3"], "calcitriol": ["calcitriol", "alfacalcidol"], "pamidronate": ["pamidronate"], "calcitonin": ["calcitonin"],
         "sodium-chloride-iv": ["0.9% saline", "0.45% saline"], "ringers-lactate": ["ringer's lactate"], "plasma-lyte": ["plasma-lyte"], "urea-oral": ["oral urea"], "sulfadiazine": ["sulfadiazine"],
         "artemether-lumefantrine": ["artemether-lumefantrine"], "sulfadoxine-pyrimethamine": ["sulfadoxine-pyrimethamine"], "primaquine": ["primaquine"], "quinine": ["quinine"], "rifaximin": ["rifaximin"],
         "acetylcysteine": ["acetylcysteine"], "spironolactone": ["spironolactone"], "hydrochlorothiazide": ["hydrochlorothiazide"]}
FAMILIES = [("fluids", None, ["sodium-zirconium-cyclosilicate", "calcium-polystyrene-sulfonate", "calcium-chloride", "sodium-chloride-iv", "ringers-lactate", "plasma-lyte", "urea-oral"]),
            ("antiparasitic", None, ["artemether-lumefantrine", "sulfadoxine-pyrimethamine", "primaquine", "quinine"]), ("antidote", None, ["acetylcysteine"]), ("bronchodilator", "Bronchodilators", ["salbutamol"])]   # the rest are placed by regroup.py
