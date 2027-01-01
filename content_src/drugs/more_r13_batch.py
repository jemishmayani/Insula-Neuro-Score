# -*- coding: utf-8 -*-
"""Round 13: 16 more medicines. Four close gaps in blood thinners and their reversal (acenocoumarol, dalteparin is in the
batch, activated PCC, factor VIIa, aminocaproic acid). Names are generic only. Layout as in more_r12_common.py.
Doses were read against the cited label or guideline on 1 January 2027. Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, NCC, ICU, CV, HAEM, ENDO, INF, PSY, IMM, ONC, SURG, ICU as AN, SURG as GI
from more_r12_common import READ, SUI

SOURCES = {
    "r13_aceno": "Acenocoumarol 1 mg tablets, UK summary of product characteristics (emc 2058), updated July 2025.",
    "r13_aceno_in": "Acenocoumarol: a review. J Assoc Physicians India (pharmacokinetics and Indian dosing).",
    "r13_dalteparin": "Dalteparin sodium injection, US prescribing information (DailyMed setid 23527b8b-9b28-4e6d-9751-33b143975ac7).",
    "r13_dalteparin_uk": "Dalteparin sodium 100,000 IU/4 mL multidose vial, UK summary of product characteristics (emc 4253).",
    "r13_apcc": "Anti-inhibitor coagulant complex (activated prothrombin complex concentrate), AHFS monograph.",
    "r13_apcc_rev": "Awad NI, Cocchio C. Activated prothrombin complex concentrates for the reversal of anticoagulant-associated coagulopathy. P T. 2013;38(11):696-701.",
    "r13_fviia": "Coagulation factor VIIa (recombinant) injection, US prescribing information, Novo Nordisk.",
    "r13_eaca": "Aminocaproic acid injection, US prescribing information, and AHFS monograph.",
    "r13_glargine": "Insulin glargine 100 units/mL injection, US prescribing information, 2026.",
    "r13_nalbuphine": "Nalbuphine hydrochloride injection, US prescribing information (DailyMed setid 6025e8d4-5083-4c3a-58a0-050e7b0b6150).",
    "r13_bisacodyl": "Bisacodyl 5 mg tablets and 10 mg suppositories, Medsafe New Zealand data sheet, April 2024; UK summary of product characteristics (emc 2341).",
    "r13_venlafaxine": "Venlafaxine extended-release capsules, US prescribing information (DailyMed setid d962f5af-7642-4c6e-b7be-3e089fe48873), updated October 2025.",
    "r13_aripiprazole": "Aripiprazole tablets, US prescribing information (DailyMed setid 52cc86ba-2c4f-1aba-e063-6294a90a844e), updated May 2026.",
    "r13_tobramycin": "Tobramycin injection, US prescribing information, Pfizer; UK summary of product characteristics (emc 10194).",
    "r13_idsa17": "Tunkel AR, Hasbun R, Bhimraj A, et al. 2017 Infectious Diseases Society of America's clinical practice guidelines for healthcare-associated ventriculitis and meningitis. Clin Infect Dis. 2017;64(6):e34-e65.",
    "r13_selumetinib": "Selumetinib capsules and oral granules, US prescribing information, 2026.",
    "r13_selumetinib_eu": "Selumetinib hard capsules, EU summary of product characteristics (European Medicines Agency).",
    "r13_dabrafenib": "Dabrafenib capsules and tablets for oral suspension, US prescribing information, 2026.",
    "r13_dabrafenib_eu": "Dabrafenib 10 mg dispersible tablets, EU summary of product characteristics (European Medicines Agency).",
    "r13_trametinib": "Trametinib tablets and oral solution, US prescribing information, 2026.",
    "r13_opicapone": "Opicapone capsules, US prescribing information, updated February 2025.",
    "r13_inebilizumab": "Inebilizumab injection, US prescribing information, and EU summary of product characteristics (European Medicines Agency).",
}
META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", ""); page["check"] = page["check"] + [READ]
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


CLOT = "Every agent that reverses a blood thinner can cause a clot, in an artery or a vein."
# ---------------- blood thinners ----------------
add("acenocoumarol", "Acenocoumarol", "Vitamin K antagonist (short-acting)",
    [("Peak", "1 to 3 h"), ("Half-life", "8 to 11 h"), ("Protein binding", "About 98%"), ("Metabolism", "Liver, mainly by CYP2C9"), ("Effect on the INR", "Begins in 1 to 2 days; fades about 2 days after stopping")], ["reversal", "periop-antithrombotic"],
    summary="Acenocoumarol works like warfarin and is used for the same reasons, often in India. It is steered by the INR. It leaves the body faster, so it is stopped for a shorter time before surgery. A missed dose shows sooner. Bleeding into the brain is reversed exactly as with warfarin, with prothrombin complex concentrate and vitamin K.",
    adult=[D("Atrial fibrillation, venous thrombosis, mechanical valve", ("Oral", ["Start 2 to 4 mg once a day, with no loading dose", "Adjust by the INR; most people need 1 to 8 mg a day", "Target INR 2 to 3; higher for some mechanical valves", "Lower starting doses in older, frail or malnourished patients"])),
           D("Intracranial haemorrhage on acenocoumarol", ("Reversal", ["Stop it", "INR 2 or more: 4-factor prothrombin complex concentrate by INR and weight", "Vitamin K 10 mg IV once, straight after", "Repeat the INR at 15 to 60 minutes and at 6 to 8 hours"]))],
    paeds_note="Children need specialist dosing with frequent INR checks.", renal=["Use it with care. It is not advised in severe disease if the risk of bleeding is higher than the benefit."], hepatic=["Liver disease raises the effect. It is not used in severe disease."],
    pregnancy=["It is contraindicated. It can harm the fetus, as warfarin does."], lactation=["Very little passes into milk. Give the baby vitamin K as advised locally."],
    moa="It blocks vitamin K epoxide reductase, so the liver makes inactive factors II, VII, IX and X and proteins C and S.",
    adverse={"common": ["Minor bleeding and bruising are common."], "serious": ["Major bleeding can occur, including in the brain.", "Skin necrosis can occur in the first days, rarely."]},
    interactions=["Azoles, metronidazole, co-trimoxazole, macrolides, quinolones and amiodarone raise the INR.", "Carbamazepine, phenobarbital, phenytoin and rifampicin lower it.", "Antiplatelets, NSAIDs and SSRIs add to bleeding without changing the INR."],
    contra=["Do not give it in pregnancy.", "Do not give it with active bleeding.", "Do not give it just before or after surgery on the brain, spine or eye."], cautions=["1 mg of acenocoumarol is not equal to 1 mg of warfarin. Never swap tablet for tablet.", "Falls, age and uncontrolled blood pressure raise the risk of bleeding in the brain."],
    admin=["Give it at the same time each day.", "Before elective neurosurgery it is usually stopped 2 to 3 days ahead, with an INR check the day before."], monitor=["Check the INR every day at first, and then at least once a month.", "Check it after any new antibiotic or antiseizure medicine."],
    boxed=["It can cause major or fatal bleeding, so the INR must be checked regularly."], refs=["r13_aceno", "r13_aceno_in", "frontera2016", "p3_douketis2022"])

add("dalteparin", "Dalteparin", "Low molecular weight heparin",
    [("Bioavailability", "About 87% under the skin"), ("Peak", "3 to 5 h"), ("Half-life", "3 to 5 h; longer in kidney failure"), ("Excretion", "Urine")], ["vte-neuro", "reversal"],
    summary="Dalteparin prevents and treats clots, like enoxaparin, but is measured in units and not in milligrams. In neurosurgery it is used mainly for prevention, once the surgeon agrees. Protamine reverses only about 60% of it.",
    adult=[D("Preventing deep vein thrombosis, medical patients and surgery", ("Under the skin", ["5000 units once a day", "Lower risk surgery: 2500 units once a day"])), D("Treating venous thrombosis", ("Under the skin", ["200 units/kg once a day, up to 18000 units a day", "Higher risk of bleeding: 100 units/kg twice a day", "In cancer: 200 units/kg once a day for 30 days, then 150 units/kg once a day, up to 18000 units a day"]))],
    paeds=[D("Treating venous thrombosis", ("Under the skin, twice a day", ["Birth to under 2 years: 150 units/kg a dose", "2 to under 8 years: 125 units/kg a dose", "8 to under 17 years: 100 units/kg a dose"]))], paeds_note="Adjust to the anti-Xa level. Vials that contain benzyl alcohol must not be used in newborns.",
    renal=["CrCl under 30 mL/min: check the anti-Xa level and lower the dose, or use unfractionated heparin."], hepatic=["Use it with care in severe disease."], pregnancy=["It does not cross the placenta and is widely used. Avoid vials with benzyl alcohol."], lactation=["Very little passes into milk."],
    moa="It strengthens antithrombin, which then blocks factor Xa and, less, thrombin.",
    adverse={"common": ["Bleeding and bruising at the injection site are common.", "Liver enzymes may rise for a time."], "serious": ["Bleeding in the brain or round the spinal cord can occur.", "Heparin-induced thrombocytopenia can occur."]},
    interactions=["Antiplatelets, NSAIDs, SSRIs and other anticoagulants add to bleeding.", "ACE inhibitors, ARBs and spironolactone add to high potassium."], contra=["Do not give it with active major bleeding.", "Do not give it after heparin-induced thrombocytopenia.", "Do not give treatment doses around spinal or epidural anaesthesia."],
    cautions=["To reverse it: protamine 1 mg for each 100 units given in the last 8 hours, up to 50 mg, by slow IV injection.", "If bleeding goes on, a second dose of 0.5 mg for each 100 units can be given."],
    admin=["Inject it under the skin, and change the site each day.", "Do not inject it into muscle.", "Do not swap it unit for unit with another heparin."], monitor=["Follow platelets, haemoglobin and creatinine.", "If an anti-Xa level is needed, take it 4 to 6 hours after the third or fourth dose."],
    boxed=["Bleeding round the spinal cord can follow spinal or epidural anaesthesia or lumbar puncture, with lasting paralysis."], refs=["r13_dalteparin", "r13_dalteparin_uk", "frontera2016"])

# ---------------- reversal and haemostasis ----------------
add("activated-pcc", "Activated prothrombin complex concentrate", "Clotting factor concentrate (factors II, IX, X and activated VII)",
    [("Onset", "15 to 30 min"), ("Effect", "About 8 to 12 h"), ("Source", "Human plasma, treated against viruses")], ["reversal"],
    summary="Activated prothrombin complex concentrate already contains active factor VII, so it can start clotting when factor VIII cannot be used. It is made for haemophilia with inhibitors. In intracranial haemorrhage it is a second choice for dabigatran when idarucizumab is not available, and the suggested agent for fondaparinux. It is not the same as ordinary 4-factor prothrombin complex concentrate.",
    adult=[D("Intracranial haemorrhage on fondaparinux (off-label)", ("IV", ["20 units/kg once"])), D("Intracranial haemorrhage on dabigatran, when idarucizumab is not available (off-label)", ("IV", ["50 units/kg once"])), D("Haemophilia with inhibitors", ("IV", ["50 to 100 units/kg every 6 to 12 hours, by site of bleeding", "No more than 100 units/kg a dose and 200 units/kg a day"]))],
    paeds_note="Children with haemophilia and inhibitors are treated by a haematologist with the same dose for each kg.", renal=["No change is described."], hepatic=["Clotting and DIC are more likely. Take specialist advice."], pregnancy=["Use it only when clearly needed."], lactation=["There are no data."],
    moa="It supplies factors that act after factor VIII in the clotting chain, some of them already active, so thrombin is made directly.",
    adverse={"common": ["Headache, dizziness, nausea and rash may occur."], "serious": ["Stroke, heart attack, pulmonary embolism and DIC can occur, mostly above 200 units/kg a day.", "Allergy can occur."]},
    interactions=["Tranexamic acid and aminocaproic acid add to the risk of clots. Leave 6 to 12 hours between them.", "With emicizumab it has caused clots and thrombotic microangiopathy."], contra=["Do not give it in DIC.", "Do not give it with a fresh clot or embolism, unless the bleeding threatens life."],
    cautions=[CLOT, "Write the full name. Staff have confused it with 4-factor prothrombin complex concentrate."], admin=["Give it by slow IV injection or infusion, no faster than 2 units/kg a minute.", "Use a plastic syringe, and give it within 3 hours of mixing."], monitor=["Watch for chest pain, breathlessness and new deficits.", "Repeat the CT to judge the effect. The clotting tests do not follow it well."],
    boxed=["Clots in arteries and veins, mostly with high doses or in people at risk."], refs=["r13_apcc", "r13_apcc_rev", "frontera2016"], check=["Supply in India is limited and mostly for haemophilia centres"])

add("factor-viia", "Recombinant factor VIIa", "Activated clotting factor",
    [("Half-life", "About 2 to 3 h"), ("Onset", "Within 10 min")], ["reversal"],
    summary="Recombinant factor VIIa treats bleeding in haemophilia with inhibitors, factor VII deficiency and Glanzmann thrombasthenia. In ordinary intracerebral haemorrhage it slowed growth of the haematoma but did not improve outcome, and it caused more arterial clots. It is not advised for warfarin or for direct thrombin inhibitors. It is a fallback for fondaparinux.",
    adult=[D("Haemophilia with inhibitors", ("IV", ["90 micrograms/kg every 2 hours until bleeding stops"])), D("Factor VII deficiency", ("IV", ["15 to 30 micrograms/kg every 4 to 6 hours"])), D("Glanzmann thrombasthenia when platelets do not work", ("IV", ["90 micrograms/kg every 2 to 6 hours"])), D("Intracranial haemorrhage on fondaparinux, when activated prothrombin complex concentrate cannot be given (off-label)", ("IV", ["90 micrograms/kg once"]))],
    paeds=[D("Haemophilia with inhibitors", ("IV", ["90 micrograms/kg every 2 hours until bleeding stops"]))], paeds_note="It is given by a haematologist.", renal=["No change is described."], hepatic=["Clots are more likely in severe disease."], pregnancy=["Use it only when clearly needed. Clots have been reported after delivery."], lactation=["There are no data."],
    moa="It binds to tissue factor at the injury and to active platelets, and makes thrombin directly.",
    adverse={"common": ["Fever and pain at the injection site may occur."], "serious": ["Heart attack, stroke and other arterial clots can occur, more in older people.", "Venous clots can occur."]},
    interactions=["Do not give it together with prothrombin complex concentrates.", "Antifibrinolytics add to the risk of clots."], contra=["None is listed in the US label. Do not give it after an allergy to it."], cautions=[CLOT, "It corrects the INR in the laboratory without replacing the other factors, so a normal INR can mislead."],
    admin=["Give it as an IV injection over 2 to 5 minutes, within 3 hours of mixing.", "Do not mix it with other infusions."], monitor=["Watch for clots, and judge the effect by the bleeding and the CT."], boxed=["Serious clots in arteries and veins can follow it."], refs=["r13_fviia", "frontera2016"])

add("aminocaproic-acid", "Aminocaproic acid", "Antifibrinolytic",
    [("Absorption", "Complete by mouth"), ("Peak", "About 1.2 h"), ("Half-life", "About 2 h"), ("Excretion", "Mostly unchanged in urine")], ["reversal", "ais-reperfusion"],
    summary="Aminocaproic acid stops clots from dissolving, like tranexamic acid, but is about ten times weaker. Its place in neuroscience is bleeding in the brain after alteplase or tenecteplase, when cryoprecipitate cannot be given or is not enough. Early use in subarachnoid haemorrhage lowered rebleeding in older studies but has not been shown to improve outcome.",
    adult=[D("Bleeding in the brain after a thrombolytic (off-label)", ("IV", ["4 to 5 g over 1 hour", "Then 1 g an hour for 8 hours or until bleeding is controlled", "No more than 30 g in 24 hours"])), D("Bleeding from excess fibrinolysis", ("Oral or IV", ["5 g in the first hour", "Then 1 to 1.25 g an hour for about 8 hours", "No more than 30 g in 24 hours"]))],
    paeds=[D("Bleeding from excess fibrinolysis (off-label)", ("IV", ["100 mg/kg in the first hour, up to 5 g", "Then 33.3 mg/kg an hour"]))], paeds_note="The label gives no established dose for children. Ask a haematologist.", renal=["It builds up. Reduce the dose and watch for muscle damage and seizures."], hepatic=["No change is described."], pregnancy=["Use it only when clearly needed."], lactation=["It is not known whether it passes into milk."],
    moa="It fills the lysine sites of plasminogen, so plasmin cannot attach to fibrin and dissolve it.",
    adverse={"common": ["Nausea, diarrhoea, a blocked nose and low blood pressure may occur."], "serious": ["Clots can occur.", "Muscle damage can occur with long use.", "Seizures can occur with fast injection or high doses."]},
    interactions=["Prothrombin complex concentrates and factor IX add to the risk of clots."], contra=["Do not give it with an active clotting process such as DIC.", "Do not give it with bleeding from the upper urinary tract, because clots can block it."], cautions=[CLOT],
    admin=["Dilute 4 to 5 g in 250 mL and give it over 1 hour. Never inject it fast.", "Use 0.9% saline or 5% glucose."], monitor=["Check fibrinogen, creatinine and creatine kinase on longer courses."], refs=["r13_eaca", "frontera2016"], check=["Tranexamic acid is easier to get in India and is used in the same way"])

# ---------------- diabetes, pain, bowel ----------------
add("insulin-glargine", "Insulin glargine", "Long-acting insulin",
    [("Onset", "1 to 2 h"), ("Peak", "Almost none"), ("Duration", "About 24 h"), ("Metabolism", "Broken down under the skin to active products")], ["glucose-brain"],
    summary="Insulin glargine gives a steady background of insulin for about a day from one injection. In the neuro ICU it is used once feeding and glucose are steady, to come off an insulin infusion. It is never given into a vein. Low glucose harms the injured brain, so start low when feeding may stop.",
    adult=[D("Type 2 diabetes, first insulin", ("Under the skin", ["0.2 units/kg once a day, up to 10 units"])), D("Type 1 diabetes", ("Under the skin", ["About one third of the total daily insulin, once a day", "Give the rest as short-acting insulin with meals"])), D("Changing from twice-daily isophane insulin", ("Under the skin", ["80% of the total daily isophane dose, once a day"]))],
    paeds_note="Children are started by a specialist, with about one third of the daily insulin as glargine in type 1 diabetes.", renal=["Needs fall as the kidneys fail. Start lower and check glucose more often."], hepatic=["Needs may fall. Start lower and check glucose more often."], pregnancy=["It is used in pregnancy. Needs change with each trimester."], lactation=["It is safe to use. Needs may fall."],
    moa="It forms tiny crystals under the skin that release insulin slowly. Insulin moves glucose into muscle and fat and stops the liver from making more.",
    adverse={"common": ["Low glucose is the main side effect.", "Weight gain and lumps at the injection site may occur."], "serious": ["Severe low glucose can cause seizures, coma and brain injury.", "Low potassium can occur."]},
    interactions=["Steroids, such as dexamethasone, raise the need for insulin.", "Beta-blockers can hide the signs of low glucose.", "ACE inhibitors, quinolones and salicylates can lower glucose further."], contra=["Do not give it during low glucose."], cautions=["When steroids are reduced, cut the insulin at the same time.", "If tube feeding stops, start 10% glucose and check glucose each hour."],
    admin=["Give it once a day at the same time.", "Do not mix or dilute it, and never give it IV or by pump.", "Always write units in full.", "The 300 units/mL form is different and is not exchanged unit for unit."], monitor=["Check glucose at least 4 times a day, and every 4 to 6 hours on tube feeds."], refs=["r13_glargine"])

add("nalbuphine", "Nalbuphine", "Opioid (kappa agonist, mu antagonist)",
    [("Onset", "2 to 3 min IV; under 15 min IM"), ("Duration", "3 to 6 h"), ("Half-life", "About 5 h"), ("Metabolism", "Liver")], ["pain-neurosurgery"],
    summary="Nalbuphine is about as strong as morphine for pain, but its effect on breathing levels off at about 30 mg. It is widely used in Indian theatres. It blocks the mu receptor, so it can undo fentanyl or morphine and start withdrawal in someone who takes opioids. Sedation can hide a change in consciousness.",
    adult=[D("Moderate to severe pain", ("IV, IM or under the skin", ["10 mg for a 70 kg adult, every 3 to 6 hours as needed", "No more than 20 mg a dose and 160 mg a day"])), D("Added to general anaesthesia", ("IV", ["0.3 to 3 mg/kg over 10 to 15 minutes at induction", "Then 0.25 to 0.5 mg/kg as needed"]))],
    paeds_note="The US label gives no established dose under 18 years.", renal=["Use less, and watch for sedation."], hepatic=["Use less, because the liver clears it."], pregnancy=["Use near delivery can slow the baby's breathing and heart."], lactation=["Small amounts pass into milk. Watch the baby for sleepiness."],
    moa="It relieves pain through kappa receptors. It blocks mu receptors, which limits its effect on breathing and lets it reverse itching from other opioids.",
    adverse={"common": ["Sleepiness is the most common (36%).", "Sweating, nausea, dizziness and a dry mouth may occur."], "serious": ["Breathing can slow or stop, most with other sedatives.", "Withdrawal can start in people who depend on opioids."]},
    interactions=["Benzodiazepines, propofol, alcohol and other sedatives add to slow breathing.", "It weakens fentanyl, morphine and other mu opioids.", "Serotonergic medicines can add to serotonin syndrome."], contra=["Do not give it in severe respiratory depression or severe asthma.", "Do not give it in a blocked bowel."],
    cautions=["With raised intracranial pressure, carbon dioxide from slow breathing raises it further.", "Do not give it to a patient on regular opioids."], admin=["Inject it slowly.", "Keep naloxone ready. It reverses nalbuphine."], monitor=["Watch breathing rate, oxygen, sedation and pupils."], boxed=["Slow breathing, addiction, and deep sedation with benzodiazepines."], refs=["r13_nalbuphine"])

add("bisacodyl", "Bisacodyl", "Stimulant laxative",
    [("Onset by mouth", "6 to 12 h"), ("Onset of suppository", "About 20 min (10 to 30)"), ("Absorption", "Very little")], [],
    summary="Bisacodyl makes the large bowel contract. In neurosurgery it prevents straining on opioids, and the suppository starts a planned bowel routine after spinal cord injury. It is not for a blocked bowel.",
    adult=[D("Constipation", ("Oral", ["5 to 10 mg at night"]), ("Rectal", ["One 10 mg suppository in the morning"])), D("Bowel routine after spinal cord injury", ("Rectal", ["One 10 mg suppository at the same time each day or every second day", "Follow it with digital stimulation if reflexes are present"]))],
    paeds=[D("Constipation, 4 to 10 years, on medical advice", ("Oral", ["5 mg at night"]), ("Rectal", ["One 5 mg suppository in the morning"]))], paeds_note="From 10 years the adult dose is used. Do not use it under 4 years.", renal=["No change is needed."], hepatic=["No change is needed."], pregnancy=["Occasional use is accepted when diet and macrogol fail."], lactation=["It does not pass into milk in amounts that matter."],
    moa="Bacteria and enzymes in the bowel change it into a form that stimulates nerves in the wall and draws water into the bowel.",
    adverse={"common": ["Cramps, diarrhoea and nausea may occur."], "serious": ["Low potassium and dehydration can follow long use.", "Fainting has been reported."]},
    interactions=["Milk, antacids and acid suppressants can dissolve the coating too early. Leave 1 hour between them.", "Diuretics and steroids add to low potassium."], contra=["Do not give it in a blocked bowel, acute abdomen or severe dehydration."], cautions=["In cord injury above T6, rectal treatment can set off autonomic dysreflexia. Use lidocaine gel, and watch the blood pressure.", "In a flaccid bowel (conus or cauda equina) the suppository often does not work."],
    admin=["Swallow the tablet whole. Do not crush it for a feeding tube.", "Place the suppository against the bowel wall and not inside stool."], monitor=["Keep a stool chart, and check potassium in long use."], refs=["r13_bisacodyl"])

# ---------------- mood ----------------
add("venlafaxine", "Venlafaxine", "Serotonin and noradrenaline reuptake inhibitor (SNRI)",
    [("Half-life", "About 5 h; active form 11 h"), ("Protein binding", "About 27%"), ("Metabolism", "Liver, by CYP2D6, to desvenlafaxine"), ("Excretion", "Urine")], ["headache-prevention"],
    summary="Venlafaxine treats depression and anxiety, and is also used to prevent migraine. It raises blood pressure as the dose goes up, which matters after a stroke or haemorrhage. It causes more withdrawal symptoms than most antidepressants, so a missed dose can look like a new illness.",
    adult=[D("Depression, generalised anxiety, panic", ("Oral, extended-release", ["Start 37.5 to 75 mg once a day with food", "Increase by up to 75 mg, at least 4 days apart", "Maximum 225 mg a day"])), D("Social anxiety", ("Oral, extended-release", ["75 mg once a day"])), D("Migraine prevention (off-label)", ("Oral, extended-release", ["Start 37.5 mg once a day", "Increase each week to 75 to 150 mg once a day"]))],
    paeds_note="It is not approved in children.", renal=["Reduce the daily dose by 25 to 50%.", "Severe disease or dialysis: by 50% or more."], hepatic=["Mild or moderate disease: half the dose.", "Severe disease or cirrhosis: less than half."], pregnancy=["Late use can cause breathing trouble and jitteriness in the newborn. It may raise the risk of high blood pressure in the mother."], lactation=["It passes into milk. Watch the baby for sleepiness and weight."],
    moa="It blocks the serotonin transporter, and at higher doses the noradrenaline transporter too.",
    adverse={"common": ["Nausea, sweating, dry mouth, poor sleep and dizziness are common."], "serious": ["Blood pressure can rise for as long as it is taken.", "Low sodium can occur.", "Bleeding can occur.", "Serotonin syndrome can occur.", "Seizures and arrhythmia can occur in overdose."]},
    interactions=["Never give it with an MAO inhibitor or within 14 days of one. Linezolid and IV methylene blue count as MAO inhibitors.", "After stopping it, wait 7 days before an MAO inhibitor.", "Tramadol, triptans and lithium add to serotonin effects.", "Aspirin, NSAIDs and anticoagulants add to bleeding."],
    contra=["Do not give it with an MAO inhibitor."], cautions=["Control blood pressure before starting it.", "It can start mania in bipolar disorder."], admin=["Swallow the capsule whole with food. Do not crush it.", "Stop it slowly over weeks."], monitor=["Follow blood pressure and sodium.", "Review mood and suicidal thoughts in the first month."], boxed=[SUI], refs=["r13_venlafaxine"], check=["The migraine dose comes from trials and guidelines, and not from a label"])

add("aripiprazole", "Aripiprazole", "Antipsychotic (partial dopamine agonist)",
    [("Bioavailability", "87%"), ("Half-life", "75 h; active form 94 h; longer in CYP2D6 poor metabolisers"), ("Protein binding", "Over 99%"), ("Metabolism", "Liver, by CYP2D6 and CYP3A4")], [],
    summary="Aripiprazole treats schizophrenia, mania and the tics of Tourette disorder. It causes less weight gain than olanzapine and does not raise prolactin, so it suits patients with a prolactinoma better than risperidone. Restlessness is the usual complaint. It can still worsen Parkinson's disease.",
    adult=[D("Schizophrenia", ("Oral", ["10 to 15 mg once a day", "Maximum 30 mg a day"])), D("Mania", ("Oral", ["15 mg once a day, or 10 to 15 mg with lithium or valproate", "Maximum 30 mg a day"])), D("Depression, added to an antidepressant", ("Oral", ["Start 2 to 5 mg once a day", "Usual 5 to 10 mg, maximum 15 mg a day"]))],
    paeds=[D("Tourette disorder, 6 years and older", ("Oral, once a day", ["Under 50 kg: start 2 mg, then 5 mg, maximum 10 mg", "50 kg and over: start 2 mg, then 10 mg, maximum 20 mg"])), D("Irritability in autism, 6 years and older", ("Oral, once a day", ["Start 2 mg, then 5 to 10 mg, maximum 15 mg"]))], paeds_note="It needs a specialist.",
    renal=["No change is needed."], hepatic=["No change is needed."], pregnancy=["Late use can cause stiffness, tremor and poor feeding in the newborn."], lactation=["It passes into milk and may reduce the supply."],
    moa="It partly stimulates dopamine D2 and serotonin 5-HT1A receptors and blocks 5-HT2A receptors. It calms an overactive dopamine system without shutting it down.",
    adverse={"common": ["Restlessness, poor sleep, headache and nausea are common."], "serious": ["Stroke and death can occur in older people with dementia.", "Neuroleptic malignant syndrome and tardive dyskinesia can occur.", "Strong urges to gamble, eat or spend can appear.", "Seizures can occur."]},
    interactions=["Carbamazepine and other CYP3A4 inducers: double the dose over 1 to 2 weeks.", "Strong CYP2D6 or CYP3A4 inhibitors, such as paroxetine and clarithromycin: halve the dose.", "It opposes levodopa."],
    contra=["Do not give it in allergy to aripiprazole."], cautions=["Known CYP2D6 poor metabolisers need half the dose.", "It takes about 2 weeks to reach a steady level, so do not change the dose quickly.", "Avoid it in Parkinson's disease where you can."], admin=["Give it once a day, with or without food."], monitor=["Follow weight, glucose, lipids and restlessness."], boxed=["Older people with dementia-related psychosis have a higher risk of death on antipsychotics.", SUI], refs=["r13_aripiprazole"])

# ---------------- infection ----------------
add("tobramycin", "Tobramycin", "Aminoglycoside antibacterial",
    [("Half-life", "About 2 h; much longer in kidney failure"), ("Protein binding", "Almost none"), ("CSF", "Poor, even with inflamed meninges"), ("Excretion", "Unchanged in urine")], [],
    summary="Tobramycin acts on Gram-negative germs and is a little stronger than gentamicin against Pseudomonas. It barely enters the CSF. In ventriculitis it is given straight into the ventricle, along with an IV antibiotic. It can damage the kidney, hearing and balance.",
    adult=[D("Serious Gram-negative infection", ("IV or IM", ["1 mg/kg every 8 hours", "Life-threatening infection: up to 1.66 mg/kg every 8 hours, then reduce", "No more than 5 mg/kg a day unless levels are checked"])), D("Ventriculitis, with an IV antibiotic (off-label)", ("Into the ventricle", ["5 to 20 mg once a day, by ventricle size and drain output", "Use only a preservative-free product, and clamp the drain for 15 to 60 minutes"]))],
    paeds=[D("Serious Gram-negative infection, over 1 week of age", ("IV or IM", ["2 to 2.5 mg/kg every 8 hours"])), D("Newborn, under 1 week", ("IV or IM", ["Up to 4 mg/kg a day in 2 divided doses"]))], paeds_note="Adjust to levels.",
    renal=["Give a normal first dose, then lengthen the interval by levels."], hepatic=["No change is needed."], pregnancy=["It can damage the hearing of the fetus. Avoid it."], lactation=["Small amounts pass into milk, and little is absorbed."],
    moa="It binds the 30S ribosome, so bacteria make faulty proteins and die. The higher the peak, the faster the kill.",
    adverse={"common": ["Creatinine may rise."], "serious": ["Kidney damage can occur, usually reversible.", "Loss of hearing or balance can be lasting.", "Muscle weakness and stopped breathing can occur."]},
    interactions=["Vancomycin, amphotericin B, NSAIDs, contrast and furosemide add to kidney or ear damage.", "It prolongs muscle relaxants.", "Penicillins inactivate it in the same bag or line."], contra=["Do not give it in allergy to any aminoglycoside."],
    cautions=["Avoid it in myasthenia gravis.", "In obesity, use lean weight plus 40% of the excess."], admin=["Give each IV dose in 50 to 100 mL over 20 to 60 minutes."], monitor=["Check creatinine every 1 to 2 days, and peak and trough levels.", "Ask about hearing and balance each day."], boxed=["Damage to the kidney, hearing and balance, and blocked breathing muscles. Harm to the fetus."], refs=["r13_tobramycin", "r13_idsa17"], check=["Many units give one large daily dose of 5 to 7 mg/kg guided by levels. This is practice, and not the label"])

# ---------------- tumours ----------------
PREG = "It can harm the fetus. Use effective contraception."
add("selumetinib", "Selumetinib", "MEK1 and MEK2 inhibitor",
    [("Bioavailability", "About 62%"), ("Half-life", "About 6 h"), ("Protein binding", "About 98%"), ("Metabolism", "Liver, by CYP3A4 and others")], ["neuro-oncology"],
    summary="Selumetinib shrinks plexiform neurofibromas in neurofibromatosis type 1 that cause symptoms and cannot be removed. Most children respond within a year, with less pain. The heart, the eyes and the skin need regular checks.",
    adult=[D("Plexiform neurofibroma in neurofibromatosis type 1", ("Oral", ["25 mg/m2 twice a day, up to 50 mg a dose", "Continue while it helps"]))],
    paeds=[D("Plexiform neurofibroma in neurofibromatosis type 1, 1 year and older", ("Oral", ["25 mg/m2 twice a day, up to 50 mg a dose", "Capsules by surface area: 0.55 to 0.69 m2, 20 mg morning and 10 mg evening", "0.70 to 0.89 m2, 20 mg twice a day", "0.90 to 1.09 m2, 25 mg twice a day", "1.10 to 1.29 m2, 30 mg twice a day"]))], paeds_note="Capsules must be swallowed whole. Granules are for younger children.",
    renal=["No change is needed."], hepatic=["Moderate disease: 20 mg/m2 twice a day.", "Severe disease: no dose is known."], pregnancy=[PREG], lactation=["Do not breastfeed during treatment or for 1 week after."],
    moa="Loss of neurofibromin leaves the RAS pathway switched on. Selumetinib blocks MEK, further down that pathway, and slows growth.",
    adverse={"common": ["Vomiting, diarrhoea, rash, dry skin and sore nails are common."], "serious": ["The heart can pump less well, often without symptoms.", "Fluid under the retina or a blocked retinal vein can take sight.", "Muscle damage can occur."]},
    interactions=["Fluconazole, clarithromycin, itraconazole and grapefruit raise its level. Reduce the dose.", "Carbamazepine, phenytoin and rifampicin lower its level. Avoid them.", "The capsules hold vitamin E, which adds to bleeding with warfarin or aspirin."], contra=["None is listed in the US label."], cautions=["Blurred vision needs an eye examination within days."],
    admin=["Give it every 12 hours. The current US label allows it with or without food."], monitor=["Echocardiogram before, every 3 months in the first year, then every 6 months.", "Eye examination before and regularly after.", "Check creatine kinase before and if muscles hurt."], refs=["r13_selumetinib", "r13_selumetinib_eu"])

add("dabrafenib", "Dabrafenib", "BRAF inhibitor",
    [("Bioavailability", "95%"), ("Half-life", "About 8 h"), ("Protein binding", "Over 99%"), ("Metabolism", "Liver, by CYP2C8 and CYP3A4; it speeds up CYP3A4")], ["neuro-oncology"],
    summary="Dabrafenib is given with trametinib for tumours that carry the BRAF V600E mutation, including glioma in children. In low-grade glioma the pair worked better than carboplatin with vincristine. Test the tumour first. It makes a tumour without the mutation grow faster. Fever is the usual problem.",
    adult=[D("BRAF V600E tumour, with trametinib", ("Oral", ["150 mg twice a day"]))],
    paeds=[D("BRAF V600E glioma, 1 year and older, with trametinib: capsules", ("Oral, twice a day", ["26 to 37 kg: 75 mg a dose", "38 to 50 kg: 100 mg a dose", "51 kg and over: 150 mg a dose"])), D("The same: 10 mg dispersible tablets", ("Oral, twice a day", ["8 to 9 kg: 20 mg a dose", "10 to 13 kg: 30 mg a dose", "14 to 17 kg: 40 mg a dose", "18 to 21 kg: 50 mg a dose", "22 to 25 kg: 60 mg a dose", "26 to 29 kg: 70 mg a dose", "30 to 33 kg: 80 mg a dose", "34 to 37 kg: 90 mg a dose", "38 to 41 kg: 100 mg a dose", "42 to 45 kg: 110 mg a dose", "46 to 50 kg: 130 mg a dose", "51 kg and over: 150 mg a dose"]))], paeds_note="Capsules and dispersible tablets are not exchanged milligram for milligram.",
    renal=["No change in mild or moderate disease."], hepatic=["No change in mild disease. It was not studied beyond that."], pregnancy=[PREG + " It weakens hormonal contraceptives."], lactation=["Do not breastfeed during treatment or for 2 weeks after."],
    moa="It blocks the mutated BRAF enzyme, which otherwise signals the cell to divide without stopping.",
    adverse={"common": ["Fever, tiredness, rash, headache and joint pain are common."], "serious": ["Severe fever with low blood pressure can occur.", "New skin cancers can occur.", "Bleeding can occur, in the brain too.", "High glucose and inflammation in the eye can occur."]},
    interactions=["It lowers dexamethasone, hormonal contraceptives, warfarin and many other medicines.", "Ketoconazole, clarithromycin and gemfibrozil raise its level.", "Phenytoin, carbamazepine and rifampicin lower its level. Levetiracetam does not."], contra=["Do not give it for a tumour without a BRAF V600 mutation."], cautions=["Stop it during fever, and start again when the fever has gone for 24 hours.", "Take care in G6PD deficiency."],
    admin=["Give it on an empty stomach: 1 hour before or 2 hours after food.", "Do not open or crush the capsule."], monitor=["Skin check before and every 2 months.", "Glucose, echocardiogram (with trametinib) and eyes."], refs=["r13_dabrafenib", "r13_dabrafenib_eu"])

add("trametinib", "Trametinib", "MEK1 and MEK2 inhibitor",
    [("Bioavailability", "72%"), ("Half-life", "About 4 to 5 days"), ("Protein binding", "97%"), ("Metabolism", "Mostly by hydrolysis, and not by CYP enzymes"), ("Excretion", "Faeces")], ["neuro-oncology"],
    summary="Trametinib is the partner of dabrafenib for BRAF V600E tumours, including glioma in children. It lasts for days, so it is given once a day and side effects fade slowly. Watch the heart and the eyes.",
    adult=[D("BRAF V600E tumour, with dabrafenib", ("Oral", ["2 mg once a day"]))],
    paeds=[D("BRAF V600E glioma, 1 year and older, with dabrafenib: tablets", ("Oral, once a day", ["26 to 37 kg: 1 mg", "38 to 50 kg: 1.5 mg", "51 kg and over: 2 mg"])), D("The same: oral solution 0.05 mg/mL", ("Oral, once a day", ["8 kg: 0.3 mg (6 mL)", "9 to 10 kg: 0.35 mg (7 mL)", "11 kg: 0.4 mg (8 mL)", "12 to 13 kg: 0.45 mg (9 mL)", "14 to 17 kg: 0.55 mg (11 mL)"]))], paeds_note="For the solution from 18 kg up, use the table in the label.",
    renal=["No change in mild or moderate disease."], hepatic=["No change in mild disease. There is no agreed dose beyond that."], pregnancy=[PREG], lactation=["Do not breastfeed during treatment or for 4 months after."],
    moa="It blocks MEK, the next step after BRAF. Blocking both delays resistance and reduces skin cancers from the BRAF inhibitor alone.",
    adverse={"common": ["Rash, diarrhoea, swelling, fever and tiredness are common."], "serious": ["The heart can pump less well.", "A blocked retinal vein or detached retina can take sight.", "Lung inflammation, bleeding and clots can occur."]},
    interactions=["It has few interactions of its own. Those of dabrafenib apply."], contra=["None is listed in the US label."], cautions=["A blocked retinal vein means stopping it for good.", "Stop it during fever, with dabrafenib."],
    admin=["Give it on an empty stomach: 1 hour before or 2 hours after food.", "Give it with one of the two dabrafenib doses.", "Keep the tablets in a refrigerator, in their own bottle."], monitor=["Echocardiogram before, after 1 month, then every 2 to 3 months.", "Blood pressure, eyes and skin."], refs=["r13_trametinib"])

# ---------------- movement, immune ----------------
add("opicapone", "Opicapone", "COMT inhibitor (once daily)",
    [("Half-life", "1 to 2 h; the effect on the enzyme lasts over 24 h"), ("Protein binding", "Over 99%"), ("Metabolism", "Sulphation"), ("Excretion", "Mostly faeces")], ["pd-treatment"],
    summary="Opicapone makes each dose of levodopa last longer, and so shortens the off time in Parkinson's disease. It is taken once at night, where entacapone is taken with every levodopa dose. More movement (dyskinesia) is the usual side effect, and is treated by lowering levodopa.",
    adult=[D("Parkinson's disease with off periods, added to levodopa", ("Oral", ["50 mg once a day at bedtime"]))], paeds_note="It is not used in children.", renal=["No change down to a CrCl of 15 mL/min. Avoid it in end-stage disease."], hepatic=["Moderate disease: 25 mg once a day.", "Severe disease: avoid it."], pregnancy=["There are few data."], lactation=["It is not known whether it passes into milk."],
    moa="It blocks the enzyme COMT outside the brain for more than a day, so more levodopa reaches the brain.",
    adverse={"common": ["Dyskinesia is the most common.", "Constipation, dry mouth and weight loss may occur."], "serious": ["Low blood pressure and fainting can occur.", "Hallucinations and strong urges can appear.", "Falling asleep suddenly can occur."]},
    interactions=["Do not give it with a non-selective MAO inhibitor. Rasagiline and selegiline in usual doses are allowed.", "Adrenaline, noradrenaline, dobutamine and isoprenaline may act more strongly.", "Iron should be taken at a different time."], contra=["Do not give it with a non-selective MAO inhibitor.", "Do not give it in phaeochromocytoma or paraganglioma.", "The EU label adds past neuroleptic malignant syndrome or non-traumatic muscle breakdown."],
    cautions=["Do not stop it suddenly. Fever and rigidity like neuroleptic malignant syndrome can follow.", "Tell the anaesthetist, because of the effect on adrenaline."], admin=["Take it at bedtime, at least 1 hour away from food and from levodopa."], monitor=["Review dyskinesia in the first weeks, and lower levodopa if needed.", "Check blood pressure lying and standing."], refs=["r13_opicapone"])

add("inebilizumab", "Inebilizumab", "Anti-CD19 B-cell depleting antibody",
    [("Half-life", "About 18 days"), ("Effect", "B cells stay low for 6 months or more"), ("Metabolism", "Broken down like other antibodies")], [],
    summary="Inebilizumab lowers relapses in neuromyelitis optica spectrum disorder with aquaporin-4 antibodies. It is also licensed for generalised myasthenia gravis and IgG4-related disease. After two starting doses it is given only twice a year. Screen for hepatitis B, tuberculosis and low immunoglobulins first.",
    adult=[D("Neuromyelitis optica, myasthenia gravis, IgG4-related disease", ("IV infusion", ["300 mg on day 1", "300 mg on day 15", "Then 300 mg every 6 months, counted from the first dose"]))], paeds_note="Safety in children is not established.", renal=["No change is needed."], hepatic=["No change is needed."], pregnancy=["It can lower the baby's B cells. Use contraception during treatment and for 6 months after."], lactation=["It is not known whether it passes into milk."],
    moa="It binds CD19 on B cells and plasmablasts and marks them for destruction. This reaches some antibody-making cells that rituximab misses.",
    adverse={"common": ["Urine infection, joint pain, headache and infusion reactions are common."], "serious": ["Serious infection can occur.", "Hepatitis B can return.", "PML is possible.", "Immunoglobulins fall with time."]},
    interactions=["Other medicines that lower immunity add to infection.", "Give live vaccines at least 4 weeks before the first dose, and none during treatment."], contra=["Do not give it with active hepatitis B.", "Do not give it with active or untreated latent tuberculosis.", "Do not give it after a life-threatening infusion reaction to it."], cautions=["Delay a dose while there is an active infection."],
    admin=["Give methylprednisolone 80 to 125 mg IV 30 minutes before, and an antihistamine and paracetamol 30 to 60 minutes before.", "Dilute 300 mg in 250 mL of 0.9% saline.", "Rate: 42 mL/h for 30 minutes, 125 mL/h for 30 minutes, then 333 mL/h to the end."], monitor=["Watch for 1 hour after each infusion.", "Follow immunoglobulins, blood count and infections."], refs=["r13_inebilizumab"])

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]
IND = {
"acenocoumarol": [(HAEM, [("Treatment and prevention of venous thrombosis", None)]), (CV, [("Atrial fibrillation", None), ("Mechanical heart valve", None)])],
"dalteparin": [(HAEM, [("Prevention and treatment of venous thrombosis", None), ("Thrombosis in cancer", None)]), (CV, [("Unstable angina", "with aspirin")])],
"activated-pcc": [(HAEM, [("Haemophilia with inhibitors", None)]), (NEURO, [("Intracranial haemorrhage on fondaparinux", "off-label"), ("Intracranial haemorrhage on dabigatran", "when idarucizumab is not available, off-label")])],
"factor-viia": [(HAEM, [("Haemophilia with inhibitors", None), ("Factor VII deficiency", None), ("Glanzmann thrombasthenia", None)]), (NEURO, [("Intracranial haemorrhage on fondaparinux", "second choice, off-label")])],
"aminocaproic-acid": [(HAEM, [("Bleeding from excess fibrinolysis", None)]), (NEURO, [("Bleeding in the brain after a thrombolytic", "off-label")])],
"insulin-glargine": [(ENDO, [("Type 1 diabetes", "with short-acting insulin"), ("Type 2 diabetes", None)])],
"nalbuphine": [(AN, [("Moderate to severe pain", None), ("Part of general anaesthesia", None)])],
"bisacodyl": [(GI, [("Constipation", None), ("Emptying the bowel before a procedure", None)]), (NEURO, [("Bowel routine after spinal cord injury", "suppository")])],
"venlafaxine": [(PSY, [("Depression", None), ("Generalised and social anxiety, panic", None)]), (NEURO, [("Migraine prevention", "off-label")])],
"aripiprazole": [(PSY, [("Schizophrenia", None), ("Mania", None), ("Irritability in autism", None)]), (NEURO, [("Tourette disorder", None)])],
"tobramycin": [(INF, [("Serious Gram-negative infection", None)]), (NEURO, [("Gram-negative ventriculitis", "into the ventricle, off-label")])],
"selumetinib": [(NEURO, [("Plexiform neurofibroma in neurofibromatosis type 1", "cannot be removed, with symptoms")])],
"dabrafenib": [(NEURO, [("Glioma with BRAF V600E", "children, with trametinib")]), (ONC, [("Melanoma, lung and thyroid cancer with BRAF V600E", None)])],
"trametinib": [(NEURO, [("Glioma with BRAF V600E", "children, with dabrafenib")]), (ONC, [("Melanoma, lung and thyroid cancer with BRAF V600E", None)])],
"opicapone": [(NEURO, [("Parkinson's disease with off periods", "added to levodopa")])],
"inebilizumab": [(NEURO, [("Neuromyelitis optica spectrum disorder", "aquaporin-4 positive"), ("Generalised myasthenia gravis", "AChR or MuSK positive")]), (IMM, [("IgG4-related disease", None)])],
}
HA = "%s are ISMP high-alert medicines. Check the drug, the dose and the weight with a second person."
CYTO = "Cancer medicines are an ISMP high-alert class. Prescribe and give it only with trained staff and a double check."
ALERTS = {
"acenocoumarol": [("high_alert", HA % "Anticoagulants"), ("dose_unit", "1 mg of acenocoumarol is not equal to 1 mg of warfarin."), ("pregnancy", "It can harm the fetus."), ("boxed", "Major or fatal bleeding. Check the INR regularly.")],
"dalteparin": [("high_alert", HA % "Anticoagulants"), ("dose_unit", "It is ordered in units, and enoxaparin in milligrams. They are not exchanged."), ("boxed", "Bleeding round the spinal cord after spinal or epidural anaesthesia or lumbar puncture.")],
"activated-pcc": [("lasa", "It can be confused with ordinary 4-factor prothrombin complex concentrate. The doses and uses differ."), ("boxed", "Clots in arteries and veins.")],
"factor-viia": [("boxed", "Serious clots in arteries and veins.")],
"insulin-glargine": [("high_alert", HA % "Insulins"), ("route", "Under the skin only. Given IV it causes severe low glucose."), ("dose_unit", "Write units in full. The 100 and 300 units/mL forms are not exchanged.")],
"nalbuphine": [("high_alert", HA % "Opioids"), ("boxed", "Slow breathing, addiction, and deep sedation with benzodiazepines.")],
"venlafaxine": [("boxed", SUI)],
"aripiprazole": [("boxed", "Higher risk of death in older people with dementia-related psychosis."), ("lasa", "ARIPiprazole can be confused with RABEprazole (ISMP).")],
"tobramycin": [("boxed", "Damage to the kidney, hearing and balance, and blocked breathing muscles."), ("route", "Into the ventricle: preservative-free product only."), ("pregnancy", "It can damage the hearing of the fetus.")],
"selumetinib": [("high_alert", CYTO), ("pregnancy", PREG)], "dabrafenib": [("high_alert", CYTO), ("pregnancy", PREG)], "trametinib": [("high_alert", CYTO), ("pregnancy", PREG)],
}
TERMS = {i: [META[i]["name"].lower()] for i in META}
TERMS["acenocoumarol"] += ["nicoumalone", "acenocumarol"]; TERMS["activated-pcc"] += ["aPCC"]; TERMS["factor-viia"] += ["factor VIIa", "rFVIIa"]; TERMS["aminocaproic-acid"] += ["epsilon-aminocaproic acid"]
FAMILIES = [("anticoag", None, ["acenocoumarol", "dalteparin"]), ("haemostasis", None, ["activated-pcc", "factor-viia", "aminocaproic-acid"]), ("diabetes", None, ["insulin-glargine"]), ("opioid", None, ["nalbuphine"]),
    ("mood", None, ["venlafaxine", "aripiprazole"]), ("neuro_onc", None, ["selumetinib", "dabrafenib", "trametinib"]), ("neurodegen", None, ["opicapone"]), ("neuroimmunology", None, ["inebilizumab"])]
