# -*- coding: utf-8 -*-
"""Indications for every drug, across all specialties (not only neuro), grouped by clinical area.
Each item: (indication, note). Notes are short qualifiers: "off-label", "first line", "adjunct", a time window, etc.
Sources: each drug's product information (pi) and the guideline references already on the drug page.
Replaces the neuro-only 'indications' list from monographs.py at build time."""

NEURO = "Neurology and neurosurgery"
NCC = "Neurocritical care"
ICU = "Critical care and anaesthesia"
CV = "Cardiovascular"
HAEM = "Haematology and bleeding"
ENDO = "Endocrine"
INF = "Infection"
PSY = "Psychiatry"
RESP = "Respiratory"
IMM = "Immunology and rheumatology"
ONC = "Oncology and supportive care"
OBS = "Obstetrics and gynaecology"
SURG = "Surgery and perioperative care"
RENAL = "Renal, fluids and metabolic"
EM = "Emergency medicine"
PAED = "Paediatrics and neonatology"

IND = {
"alteplase": [
    (NEURO, [("Acute ischaemic stroke", "within 4.5 h of onset in eligible patients")]),
    (CV, [("Acute ST-elevation myocardial infarction", "when primary PCI is not available"), ("Massive pulmonary embolism with haemodynamic instability", None)]),
    (HAEM, [("Occluded central venous access devices", "low-dose catheter clearance product")]),
],
"tenecteplase": [
    (NEURO, [("Acute ischaemic stroke", "0.25 mg/kg; guideline-supported alternative to alteplase")]),
    (CV, [("Acute ST-elevation myocardial infarction", "weight-band dosing up to 50 mg")]),
],
"andexanet": [
    (HAEM, [("Life-threatening or uncontrolled bleeding on apixaban or rivaroxaban", None)]),
    (NEURO, [("Intracerebral haemorrhage on a factor Xa inhibitor", "ANNEXA-I: better haemostasis, more thrombotic events")]),
],
"idarucizumab": [
    (HAEM, [("Life-threatening or uncontrolled bleeding on dabigatran", None)]),
    (SURG, [("Emergency surgery or urgent procedures on dabigatran", None)]),
    (NEURO, [("Intracranial haemorrhage on dabigatran", None), ("Before thrombolysis in stroke patients on dabigatran", "selected centres; off-label")]),
],
"pcc": [
    (HAEM, [("Urgent reversal of warfarin and other vitamin K antagonists in major bleeding", "with IV vitamin K"),
            ("Bleeding on a factor Xa inhibitor when andexanet is unavailable", "off-label"),
            ("Congenital deficiency of factors II, IX or X", "where specific concentrates are unavailable")]),
    (SURG, [("Urgent surgery in patients on vitamin K antagonists", None)]),
    (NEURO, [("Intracranial haemorrhage on a vitamin K antagonist", "preferred over plasma")]),
],
"vitamin-k": [
    (HAEM, [("Reversal of warfarin and other vitamin K antagonists", "oral for high INR without bleeding; IV for bleeding"),
            ("Vitamin K deficiency coagulopathy", "malabsorption, cholestasis, malnutrition, antibiotics")]),
    (PAED, [("Prevention of vitamin K deficiency bleeding in newborns", "single IM dose at birth")]),
    (NEURO, [("Intracranial haemorrhage on a vitamin K antagonist", "with PCC")]),
],
"protamine": [
    (HAEM, [("Reversal of unfractionated heparin", "full reversal"), ("Partial reversal of low-molecular-weight heparin", "about 60% of anti-Xa effect")]),
    (SURG, [("Reversal of heparin after cardiopulmonary bypass or vascular surgery", None)]),
    (NEURO, [("Intracranial haemorrhage on heparin or LMWH", None)]),
],
"tranexamic-acid": [
    (NEURO, [("Traumatic brain injury within 3 h of injury", "CRASH-3: mild to moderate TBI")]),
    (EM, [("Major trauma with significant haemorrhage within 3 h", "CRASH-2")]),
    (OBS, [("Postpartum haemorrhage within 3 h of birth", "WOMAN trial"), ("Heavy menstrual bleeding", "oral")]),
    (SURG, [("Reducing blood loss in orthopaedic, cardiac and spine surgery", None)]),
    (HAEM, [("Bleeding in haemophilia and von Willebrand disease, including dental extraction", None), ("Hereditary angioedema prophylaxis", "second line"), ("Epistaxis", "topical; off-label")]),
],
"desmopressin": [
    (ENDO, [("Central (cranial) diabetes insipidus", "including after pituitary surgery or brain injury")]),
    (HAEM, [("Mild haemophilia A and type 1 von Willebrand disease", "bleeding or before procedures"), ("Uraemic platelet dysfunction", None)]),
    (NEURO, [("Intracranial haemorrhage on antiplatelet drugs", "may be considered; weak evidence")]),
    (RENAL, [("Primary nocturnal enuresis", "children"), ("Nocturia from nocturnal polyuria", "adults; hyponatraemia risk")]),
    (ENDO, [("Water deprivation test: telling cranial from nephrogenic diabetes insipidus", "diagnostic")]),
],
"dexamethasone": [
    (NEURO, [("Vasogenic oedema from brain metastases or primary brain tumours", None), ("Malignant spinal cord compression", None),
             ("Adjunct in bacterial meningitis", "started with or before the first antibiotic")]),
    (ONC, [("Prevention of chemotherapy-induced nausea and vomiting", None), ("Part of myeloma and lymphoma regimens", None)]),
    (SURG, [("Prevention of postoperative nausea and vomiting", None), ("Airway oedema before extubation", "selected patients")]),
    (RESP, [("Croup in children", "single oral or IM dose"), ("COVID-19 needing oxygen", "RECOVERY trial")]),
    (OBS, [("Fetal lung maturation before preterm birth", "with betamethasone as alternative")]),
    (ENDO, [("Dexamethasone suppression test for Cushing's syndrome", "diagnostic"), ("Congenital adrenal hyperplasia", "selected adults")]),
    (IMM, [("Severe allergic and inflammatory conditions", None)]),
],
"methylprednisolone": [
    (NEURO, [("Multiple sclerosis relapse", "high-dose pulse"), ("Optic neuritis", "speeds recovery"), ("Autoimmune encephalitis, CNS vasculitis and other inflammatory CNS disease", "pulse therapy"),
             ("Acute spinal cord injury", "selected patients within 8 h; not standard everywhere")]),
    (IMM, [("Flares of lupus, vasculitis and inflammatory arthritis", "pulse therapy"), ("Solid organ transplant rejection", None)]),
    (RESP, [("Acute asthma and COPD exacerbation", "when oral steroids cannot be taken")]),
    ("Allergy and anaphylaxis", [("Anaphylaxis", "adjunct after adrenaline; benefit uncertain")]),
],
"hydrocortisone": [
    (ENDO, [("Adrenal crisis", None), ("Primary and secondary adrenal insufficiency (replacement)", None),
            ("Steroid cover after pituitary surgery or with suspected hypopituitarism", None), ("Stress dosing in patients on long-term steroids", "sick-day rules and surgery")]),
    (ICU, [("Septic shock needing ongoing vasopressors", None)]),
    ("Allergy and anaphylaxis", [("Anaphylaxis and severe allergic reactions", "adjunct after adrenaline")]),
    (RESP, [("Acute severe asthma", None)]),
    ("Gastroenterology", [("Acute severe ulcerative colitis and Crohn's flare", "IV or rectal")]),
    ("Dermatology", [("Inflammatory skin disease", "topical")]),
],
"lorazepam": [
    (NEURO, [("Status epilepticus", "first line, IV")]),
    (PSY, [("Acute agitation", None), ("Short-term treatment of anxiety", None), ("Catatonia", "first line")]),
    (ICU, [("Premedication and sedation before procedures", None), ("Alcohol withdrawal", "useful in liver impairment")]),
    (ONC, [("Anticipatory and breakthrough nausea with chemotherapy", "adjunct")]),
],
"midazolam": [
    (NEURO, [("Status epilepticus without IV access", "IM, intranasal or buccal"), ("Refractory status epilepticus", "infusion")]),
    (ICU, [("Procedural sedation", None), ("ICU sedation", "infusion"), ("Premedication and induction of anaesthesia", None)]),
    (ONC, [("Palliative care: terminal agitation and palliative sedation", "subcutaneous")]),
],
"diazepam": [
    (NEURO, [("Status epilepticus", "IV or rectal; first line"), ("Seizure clusters", "rectal or intranasal rescue"), ("Muscle spasm and spasticity", "including tetanus")]),
    (PSY, [("Anxiety disorders", "short-term"), ("Alcohol withdrawal", None)]),
    (ICU, [("Premedication and sedation before procedures", None)]),
    (OBS, [("Eclampsia", "only when magnesium sulfate is unavailable")]),
],
"levetiracetam": [
    (NEURO, [("Focal epilepsy", "monotherapy or add-on"), ("Myoclonic seizures in juvenile myoclonic epilepsy", "add-on"),
             ("Primary generalised tonic–clonic seizures", "add-on"), ("Established status epilepticus", "second line"),
             ("Seizure prophylaxis after brain injury or craniotomy", "off-label; weaker evidence than phenytoin in TBI")]),
    (PAED, [("Focal seizures from 1 month of age", None)]),
],
"lacosamide": [
    (NEURO, [("Focal epilepsy", "monotherapy or add-on"), ("Primary generalised tonic–clonic seizures", "add-on"),
             ("Established or refractory status epilepticus", "off-label; second or third line")]),
    (PAED, [("Focal seizures from 4 years (or younger in some labels)", None)]),
],
"phenytoin": [
    (NEURO, [("Established status epilepticus", "second line"), ("Prevention of early post-traumatic seizures after severe TBI", "7 days"),
             ("Focal and generalised tonic–clonic epilepsy", None), ("Seizure prophylaxis around neurosurgery", "off-label")]),
    (CV, [("Digoxin-induced ventricular arrhythmias", "historical; rarely used")]),
    ("Pain", [("Trigeminal neuralgia", "second line, when carbamazepine is unsuitable")]),
],
"fosphenytoin": [
    (NEURO, [("Established status epilepticus", "second line"), ("Loading or short-term replacement when oral phenytoin is not possible", None),
             ("Prevention and treatment of seizures during neurosurgery", None)]),
],
"valproate": [
    (NEURO, [("Generalised epilepsy, including absence and myoclonic seizures", None), ("Focal epilepsy", None), ("Established status epilepticus", "second line"),
             ("Migraine prophylaxis", "avoid in women who could become pregnant")]),
    (PSY, [("Acute mania and maintenance in bipolar disorder", None)]),
],
"phenobarbital": [
    (NEURO, [("Established status epilepticus", "second line, or when other options are unavailable"), ("Generalised and focal epilepsy", "where cost and access matter")]),
    (PAED, [("Neonatal seizures", "first line in many guidelines")]),
    (PSY, [("Alcohol withdrawal", "selected protocols")]),
],
"pentobarbital": [
    (NCC, [("Refractory and super-refractory status epilepticus", "anaesthetic infusion"), ("Refractory intracranial hypertension", "high-dose barbiturate therapy")]),
    (ICU, [("Sedation for procedures in children", "selected centres")]),
],
"propofol": [
    (ICU, [("Induction and maintenance of general anaesthesia", None), ("Procedural sedation", None), ("ICU sedation of ventilated adults", None)]),
    (NCC, [("Refractory status epilepticus", "infusion"), ("Sedation for ICP control", None)]),
],
"mannitol": [
    (NCC, [("Raised intracranial pressure and cerebral oedema", None), ("Signs of herniation before definitive treatment", None)]),
    (SURG, [("Brain relaxation during neurosurgery", None)]),
    ("Ophthalmology", [("Acute angle-closure glaucoma and raised intraocular pressure", "short-term")]),
    (RENAL, [("Promoting diuresis in selected poisonings and rhabdomyolysis", "historical; limited evidence")]),
    (RESP, [("Bronchial challenge testing and cystic fibrosis", "inhaled powder")]),
],
"hypertonic-saline": [
    (NCC, [("Raised intracranial pressure and cerebral oedema", None)]),
    (RENAL, [("Severe symptomatic hyponatraemia", "3% NaCl bolus"), ("Hyponatraemia in SIADH or cerebral salt wasting", "slow infusion, with close monitoring")]),
    (RESP, [("Bronchiolitis in infants and cystic fibrosis", "nebulised 3–7%")]),
],
"nimodipine": [
    (NEURO, [("Prevention of delayed cerebral ischaemia after aneurysmal subarachnoid haemorrhage", "21 days")]),
],
"labetalol": [
    (NEURO, [("Blood pressure lowering in intracerebral haemorrhage", None), ("Blood pressure control before, during and after thrombolysis", None)]),
    (CV, [("Hypertensive emergency", "IV"), ("Chronic hypertension", "oral")]),
    (OBS, [("Hypertension in pregnancy and pre-eclampsia", "first line")]),
],
"nicardipine": [
    (NEURO, [("Blood pressure lowering in intracerebral haemorrhage and around thrombolysis", None), ("Blood pressure control after aneurysm securing", None)]),
    (CV, [("Hypertensive emergency", "IV infusion"), ("Chronic stable angina and hypertension", "oral")]),
    (SURG, [("Perioperative hypertension", None)]),
],
"ivig": [
    (NEURO, [("Guillain–Barré syndrome", "within 2 weeks of onset"), ("Myasthenic crisis or severe exacerbation", None),
             ("Chronic inflammatory demyelinating polyneuropathy", None), ("Multifocal motor neuropathy", None)]),
    (IMM, [("Primary immunodeficiency", "replacement"), ("Kawasaki disease", "with aspirin"), ("Dermatomyositis", None)]),
    (HAEM, [("Immune thrombocytopenia", "rapid platelet rise before surgery or in bleeding")]),
],
"cefazolin": [
    (SURG, [("Surgical prophylaxis: neurosurgery (craniotomy, spine, shunts)", None), ("Surgical prophylaxis: cardiac, orthopaedic, general and obstetric (caesarean) surgery", None)]),
    (INF, [("Skin and soft tissue infections", None), ("Bone and joint infections", None), ("Meticillin-susceptible Staphylococcus aureus bacteraemia and endocarditis", None),
           ("Urinary tract infections", None)]),
],
}
