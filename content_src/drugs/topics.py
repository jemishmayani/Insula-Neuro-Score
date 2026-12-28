# -*- coding: utf-8 -*-
"""Drugs module — topic pages (educational ranges, not prescriptions). Built by build_drugs.py.

Every table and point names its sources by id (SOURCES below). Values are copied from the cited guideline, trial or
review as published; derived numbers (osmolarity of a solution) are arithmetic and say so. Where a value was confirmed
only from secondary material, the item carries "check": the text shown to the user flags it for verification.

"""

REVIEWED = "2026-12-29"

SOURCES = {
    "btf4": "Carney N, Totten AM, O'Reilly C, et al. Guidelines for the Management of Severe Traumatic Brain Injury, Fourth Edition. Neurosurgery. 2017;80(1):6-15 (Brain Trauma Foundation, 2016).",
    "btf3": "Brain Trauma Foundation. Guidelines for the Management of Severe Traumatic Brain Injury, 3rd Edition. J Neurotrauma. 2007;24(Suppl 1).",
    "aes2016": "Glauser T, Shinnar S, Gloss D, et al. Evidence-based guideline: treatment of convulsive status epilepticus in children and adults. Report of the Guideline Committee of the American Epilepsy Society. Epilepsy Curr. 2016;16(1):48-61.",
    "esett": "Kapur J, Elm J, Chamberlain JM, et al. Randomized trial of three anticonvulsant medications for status epilepticus (ESETT). N Engl J Med. 2019;381(22):2103-2113.",
    "ncs_se": "Brophy GM, Bell R, Claassen J, et al. Guidelines for the evaluation and management of status epilepticus. Neurocrit Care. 2012;17(1):3-23.",
    "liu2013": "Liu D, Ahmet A, Ward L, et al. A practical guide to the monitoring and management of the complications of systemic corticosteroid therapy. Allergy Asthma Clin Immunol. 2013;9(1):30.",
    "cns_mets": "Ryken TC, Kuo JS, Prabhu RS, et al. Congress of Neurological Surgeons systematic review and evidence-based guideline on the role of steroids in the treatment of adults with metastatic brain tumors. Neurosurgery. 2019;84(3):E189-E191. Endorsed by ASCO and SNO (J Clin Oncol. 2019).",
    "dexcsdh": "Hutchinson PJ, Edlmann E, Bulters D, et al. Trial of dexamethasone for chronic subdural hematoma (Dex-CSDH). N Engl J Med. 2020;383(27):2616-2627.",
    "aospine": "Fehlings MG, Wilson JR, Tetreault LA, et al. A clinical practice guideline for the management of patients with acute spinal cord injury: recommendations on the use of methylprednisolone sodium succinate. Global Spine J. 2017;7(3 Suppl):203S-211S.",
    "cook2020": "Cook AM, Morgan Jones G, Hawryluk GWJ, et al. Guidelines for the acute treatment of cerebral edema in neurocritical care patients. Neurocrit Care. 2020;32(3):647-666.",
    "nsw_tbi": "NSW Agency for Clinical Innovation. Moderate to severe traumatic brain injury: initial management (aci.health.nsw.gov.au), accessed 2026.",
    "frontera2016": "Frontera JA, Lewin JJ 3rd, Rabinstein AA, et al. Guideline for reversal of antithrombotics in intracranial hemorrhage: a statement for healthcare professionals from the Neurocritical Care Society and Society of Critical Care Medicine. Neurocrit Care. 2016;24(1):6-46.",
    "crash3": "CRASH-3 trial collaborators. Effects of tranexamic acid on death, disability, vascular occlusive events and other morbidities in patients with acute traumatic brain injury (CRASH-3). Lancet. 2019;394(10210):1713-1723.",
    "aha_sah": "Hoh BL, Ko NU, Amin-Hanjani S, et al. 2023 Guideline for the management of patients with aneurysmal subarachnoid hemorrhage. Stroke. 2023;54(7):e314-e370.",
    "v_greenberg11": "Greenberg MS, Agarwal N, editors. Greenberg's Handbook of Neurosurgery. 11th ed. New York: Thieme; 2027.",
    "v_who_men25": "World Health Organization. WHO guidelines on meningitis diagnosis, treatment and care. Geneva: WHO; 2025.",
    "v_ucd_ivt": "UC Davis Health. Adult meningitis guideline: intraventricular dosing table and drain-output schedule, after IDSA 2017.",
    "v_garcia2014": "Garcia HH, Gonzales I, Lescano AG, et al. Efficacy of combined antiparasitic therapy with praziquantel and albendazole for neurocysticercosis: a double-blind, randomised controlled trial. Lancet Infect Dis. 2014;14(8):687-695.",
    "aha_ich26": "Ziai WC, et al. 2026 Guideline for the management of spontaneous intracerebral hemorrhage: a guideline from the American Heart Association/American Stroke Association. Stroke. 2026. doi:10.1161/STR.0000000000000541.",
    "v_snis_mma": "Society of NeuroInterventional Surgery Standards and Guidelines Committee. Current state of the field and recommendations for middle meningeal artery embolization in chronic subdural hematoma (endorsed by ANZSNR and ESMINT).",
    "v_napse": "Ministry of Health and Family Welfare, Government of India. National Action Plan for Prevention and Control of Snakebite Envenoming (NAPSE). National Centre for Disease Control.",
    "ncs_rev26": "Caylor Vallejo M, Kennedy LS, Dengler B, et al. Treatment of antithrombotic-associated intracranial hemorrhage in adults: a focused guideline update from the Neurocritical Care Society and the Society of Critical Care Medicine. Neurocrit Care. 2026. doi:10.1007/s12028-026-02601-4 (read as the accepted preprint).",
    "aha_ich": "Greenberg SM, Ziai WC, Cordonnier C, et al. 2022 Guideline for the management of patients with spontaneous intracerebral hemorrhage. Stroke. 2022;53(7):e282-e361.",
    "aha_ais": "Prabhakaran S, Gonzalez NR, Zachrison KS, et al. 2026 Guideline for the early management of patients with acute ischemic stroke. Stroke. 2026;57:e316-e436. doi:10.1161/STR.0000000000000513.",
    "ean_gbs": "van Doorn PA, Van den Bergh PYK, Hadden RDM, et al. European Academy of Neurology/Peripheral Nerve Society guideline on diagnosis and treatment of Guillain-Barré syndrome. Eur J Neurol. 2023;30(12):3646-3674.",
    "mg_consensus": "Narayanaswami P, Sanders DB, Wolfe G, et al. International consensus guidance for management of myasthenia gravis: 2020 update. Neurology. 2021;96(3):114-122.",
    "hypona": "Spasovski G, Vanholder R, Allolio B, et al. Clinical practice guideline on diagnosis and treatment of hyponatraemia. Eur J Endocrinol. 2014;170(3):G1-G47 (also Nephrol Dial Transplant. 2014;29 Suppl 2:i1-i39).",
    "bratzler": "Bratzler DW, Dellinger EP, Olsen KM, et al. Clinical practice guidelines for antimicrobial prophylaxis in surgery. Am J Health Syst Pharm. 2013;70(3):195-283.",
    "anderson1997": "Anderson GD, Pak C, Doane KW, et al. Revised Winter-Tozer equation for normalized phenytoin concentrations in trauma and elderly patients with hypoalbuminemia. Ann Pharmacother. 1997;31(3):279-284.",
    "phenytoin_tdm": "Phenytoin therapeutic drug monitoring: total 10–20 mg/L and free 1–2 mg/L are the widely used reference ranges (e.g. Barra ME et al., novel phenytoin correction equation in critically ill patients, 2020).",
    "arith": "Derived by arithmetic from the stated concentration (NaCl 58.44 g/mol; mannitol 182.17 g/mol), assuming full dissociation of NaCl and ignoring the osmotic coefficient. Real measured osmolality is slightly lower.",
}

DISCLAIMER = "Educational ranges from the cited sources; follow your hospital protocol and the product information."


def T(title, cols, rows, src, note=None, check=None):
    d = {"title": title, "cols": cols, "rows": rows, "src": src}
    if note: d["note"] = note
    if check: d["check"] = check
    return d


TOPICS = []
def topic(id, group, title, summary, points, tables, cautions, src, tool=None, keywords=None):
    TOPICS.append({"id": id, "group": group, "title": title, "summary": summary, "points": points, "tables": tables, "cautions": cautions,
                   "src": src, "tool": tool, "keywords": keywords or []})


def P(text, src, check=None):
    d = {"text": text, "src": src}
    if check: d["check"] = check
    return d


# ---------------------------------------------------------------------------------------------- corticosteroids
topic("steroids", "Perioperative neurosurgery", "Corticosteroids: equivalence and neurosurgical use",
      "Equivalent glucocorticoid doses, and where steroids help or harm in neurosurgical conditions.",
      [P("Dexamethasone is used for symptomatic vasogenic oedema from brain metastases: a starting dose of 4–8 mg/day is suggested for mild symptoms; 16 mg/day or more may be considered for severe symptoms of raised pressure. Taper when symptoms allow.", ["cns_mets"]),
       P("Steroids are not recommended to improve outcome or lower ICP in traumatic brain injury (Level I).", ["btf4", "btf3"]),
       P("Chronic subdural haematoma: in Dex-CSDH, a 2-week tapering dexamethasone course (from 8 mg twice daily) gave fewer favourable outcomes and more adverse events than placebo at 6 months, despite fewer repeat operations.", ["dexcsdh"]),
       P("Acute spinal cord injury: AO Spine (2017) suggests a 24-hour infusion of high-dose methylprednisolone started within 8 hours of injury as a treatment option, and suggests not offering it beyond 8 hours or as a 48-hour infusion. Other societies advise against routine use.", ["aospine"])],
      [T("Approximate equivalent glucocorticoid doses (oral or IV)", ["Drug", "Equivalent dose", "Glucocorticoid potency", "Mineralocorticoid", "Duration"],
         [["Hydrocortisone", "20 mg", "1", "1", "Short (8–12 h)"],
          ["Prednisolone / prednisone", "5 mg", "4", "0.8", "Intermediate (12–36 h)"],
          ["Methylprednisolone", "4 mg", "5", "Minimal", "Intermediate (12–36 h)"],
          ["Dexamethasone", "0.75 mg", "25–30", "Minimal", "Long (36–72 h)"]],
         ["liu2013"], note="Equivalence is for glucocorticoid (anti-inflammatory) effect only. Sources give dexamethasone potency as 25 or 30.")],
      ["Hyperglycaemia, infection, GI bleeding, psychosis, myopathy and adrenal suppression with prolonged use: taper after more than a short course.",
       "Steroids before biopsy can hide lymphoma: discuss with the treating team when lymphoma is possible."],
      ["liu2013", "cns_mets", "btf4", "dexcsdh", "aospine"], tool="steroid", keywords=["dexamethasone", "methylprednisolone", "prednisolone", "hydrocortisone", "steroid", "oedema", "edema", "decadron"])

# ---------------------------------------------------------------------------------------------- status epilepticus
topic("status", "Neurocritical care", "Status epilepticus: drug doses by stage",
      "Benzodiazepine first, then a second-line antiseizure medication, then anaesthetic infusions for refractory status.",
      [P("A benzodiazepine is the initial therapy of choice. Give an adequate first dose; under-dosing is common.", ["aes2016", "ncs_se"]),
       P("For established status after a benzodiazepine, levetiracetam 60 mg/kg, valproate 40 mg/kg and fosphenytoin 20 mg PE/kg were similarly effective (ESETT).", ["esett"]),
       P("Refractory status needs continuous EEG and anaesthetic infusions titrated to seizure control or burst suppression.", ["ncs_se"])],
      [T("First line (benzodiazepines)", ["Drug", "Dose", "Maximum", "Notes"],
         [["Lorazepam IV", "0.1 mg/kg", "4 mg per dose", "May repeat once"],
          ["Midazolam IM", "10 mg (>40 kg); 5 mg (13–40 kg)", "Single dose", "When there is no IV access"],
          ["Diazepam IV", "0.15–0.2 mg/kg", "10 mg per dose", "May repeat once"]], ["aes2016"]),
       T("Second line (established status)", ["Drug", "Loading dose", "Maximum", "Rate / notes"],
         [["Levetiracetam IV", "60 mg/kg", "4500 mg", "Over about 10–15 min"],
          ["Fosphenytoin IV", "20 mg PE/kg", "1500 mg PE", "Up to 150 mg PE/min; monitor ECG and BP"],
          ["Phenytoin IV", "20 mg/kg", "—", "Up to 50 mg/min (slower in elderly or cardiac disease); monitor ECG and BP"],
          ["Valproate IV", "40 mg/kg", "3000 mg", "Avoid in liver disease, pregnancy and suspected mitochondrial disease"],
          ["Phenobarbital IV", "15–20 mg/kg", "—", "Respiratory depression and hypotension"]],
         ["esett", "aes2016", "ncs_se"], note="Maximum doses are those used in ESETT and the AES 2016 algorithm."),
       T("Refractory status: continuous infusions", ["Drug", "Load", "Infusion range", "Watch for"],
         [["Midazolam", "0.2 mg/kg (at 2 mg/min)", "0.05–2 mg/kg/h", "Tachyphylaxis, hypotension"],
          ["Propofol", "1–2 mg/kg", "30–200 mcg/kg/min", "Propofol infusion syndrome with high doses or long use"],
          ["Pentobarbital", "5–15 mg/kg", "0.5–5 mg/kg/h", "Hypotension, ileus, long half-life"]],
         ["ncs_se"], check="Infusion ranges taken from the NCS 2012 guideline table via secondary summaries; confirm against the guideline before use.")],
      ["All loading doses use actual body weight in the trials; hospital protocols differ for obesity.",
       "Intubation, airway and blood pressure support are part of treatment, not an afterthought."],
      ["aes2016", "esett", "ncs_se"], keywords=["status epilepticus", "lorazepam", "midazolam", "diazepam", "levetiracetam", "keppra", "fosphenytoin", "phenytoin", "valproate", "phenobarbital", "propofol", "pentobarbital", "seizure"])

# ---------------------------------------------------------------------------------------------- seizure prophylaxis
topic("asm-prophylaxis", "Perioperative neurosurgery", "Seizure prophylaxis: when guidelines support it",
      "Which neurosurgical conditions have guideline support for prophylactic antiseizure medication, and for how long.",
      [P("Severe TBI: phenytoin is recommended to reduce early post-traumatic seizures (within 7 days) when the benefit is thought to outweigh the risks. Prophylaxis does not prevent late seizures. Evidence is insufficient to prefer levetiracetam over phenytoin.", ["btf4"]),
       P("Aneurysmal SAH: for new-onset seizures after aSAH, antiseizure medication for 7 days is recommended.", ["aha_sah"]),
       P("Spontaneous ICH: prophylactic antiseizure medication is not recommended in patients without seizures.", ["aha_ich"]),
       P("Brain metastases: prophylactic antiseizure medication is not recommended for routine use in patients who have not had a seizure.", ["cns_mets"])],
      [],
      ["Practice varies for craniotomy for tumour without seizures; follow local policy.", "Levetiracetam can cause irritability and mood change; phenytoin has many interactions and needs levels."],
      ["btf4", "aha_sah", "aha_ich", "cns_mets"], keywords=["seizure prophylaxis", "antiepileptic", "anticonvulsant", "levetiracetam", "phenytoin", "post-traumatic seizure"])

# ---------------------------------------------------------------------------------------------- phenytoin levels
topic("phenytoin-levels", "Neurocritical care", "Phenytoin levels and albumin correction",
      "Reference ranges and the albumin-corrected total phenytoin estimate.",
      [P("Phenytoin is highly protein bound and has non-linear kinetics: a small dose increase can cause a large rise in level.", ["phenytoin_tdm"]),
       P("With low albumin, the free (active) fraction rises, so a 'normal' total level may be toxic. Measure a free level when you can; correction equations are estimates and tend to over- or under-predict.", ["anderson1997", "phenytoin_tdm"])],
      [T("Reference ranges", ["Measure", "Usual range"], [["Total phenytoin", "10–20 mg/L (40–80 µmol/L)"], ["Free phenytoin", "1–2 mg/L"]], ["phenytoin_tdm"]),
       T("Albumin correction (estimate)", ["Equation", "Formula (albumin in g/dL)", "Use"],
         [["Winter–Tozer (traditional)", "Measured ÷ (0.2 × albumin + 0.1)", "General adult use"],
          ["Revised Winter–Tozer", "Measured ÷ (0.25 × albumin + 0.1)", "Trauma and elderly (Anderson 1997)"]],
         ["anderson1997"], note="Albumin 35 g/L = 3.5 g/dL. Severe kidney failure changes binding further: measure free phenytoin.")],
      ["Valproate displaces phenytoin from albumin.", "Check for nystagmus, ataxia and drowsiness as signs of toxicity."],
      ["phenytoin_tdm", "anderson1997"], tool="phenytoin", keywords=["phenytoin level", "albumin", "winter tozer", "sheiner tozer", "dilantin", "eptoin"])

# ---------------------------------------------------------------------------------------------- osmotherapy
topic("osmotherapy", "Neurocritical care", "Osmotherapy: mannitol and hypertonic saline",
      "Doses, solution strengths and osmolar load for raised ICP and cerebral oedema.",
      [P("Mannitol is effective for raised ICP at 0.25–1 g/kg. Before ICP monitoring, restrict mannitol to signs of herniation or progressive neurological decline not due to extracranial causes.", ["btf3", "btf4"]),
       P("Evidence is insufficient to prefer one hyperosmolar agent; hyperosmolar therapy can reduce ICP and oedema, but neurological outcome does not appear to change.", ["btf4", "cook2020"]),
       P("Hypertonic saline bolus options used in practice include 3% at 3 mL/kg, 7.5% 250 mL or 20% 10–20 mL, each over about 10 minutes (central line preferred for strong solutions).", ["nsw_tbi"])],
      [T("Solutions and osmolar content", ["Solution", "Na (mmol/L)", "mOsm/L"],
         [["0.9% NaCl", "154", "308"], ["3% NaCl", "513", "1027"], ["5% NaCl", "856", "1711"], ["7.5% NaCl", "1283", "2567"], ["23.4% NaCl", "4004", "8008"],
          ["10% mannitol", "—", "549"], ["20% mannitol", "—", "1098"]], ["arith"],
         note="Calculated from concentration; ideal values that ignore the osmotic coefficient."),
       T("Mannitol 20%: volume for common doses", ["Dose", "Volume of 20% mannitol"], [["0.25 g/kg", "1.25 mL/kg"], ["0.5 g/kg", "2.5 mL/kg"], ["1 g/kg", "5 mL/kg"]], ["arith", "btf4"],
         note="20% mannitol contains 0.2 g per mL.")],
      ["Mannitol causes diuresis and can cause hypotension and hypovolaemia: replace losses and keep euvolaemia.",
       "Many protocols hold mannitol when serum osmolality exceeds about 320 mOsm/kg or sodium about 155 mmol/L; these thresholds rest on weak evidence.",
       "Hypertonic saline: watch sodium, chloride (hyperchloraemic acidosis), fluid overload and avoid rapid swings in chronic hyponatraemia."],
      ["btf4", "btf3", "cook2020", "nsw_tbi", "arith"], tool="osmolar", keywords=["mannitol", "hypertonic saline", "3% saline", "23.4%", "osmotherapy", "icp", "cerebral oedema", "cerebral edema"])

# ---------------------------------------------------------------------------------------------- bleeding / reversal
topic("reversal", "Neurocritical care", "Antithrombotic reversal and tranexamic acid",
      "Reversal of anticoagulants and antiplatelets in intracranial haemorrhage, and tranexamic acid after head injury.",
      [P("Vitamin K antagonist with INR 2.0 or more: 4-factor prothrombin complex concentrate (PCC) is recommended over fresh frozen plasma. With INR 1.3 to 1.9, PCC may be reasonable. Give vitamin K 10 mg IV once, straight after the factor replacement.", ["aha_ich26"]),
       P("Timing: start reversal within 60 minutes of arrival when it is indicated.", ["aha_ich26"]),
       P("Dabigatran: idarucizumab 5 g IV. If unavailable, or for other direct thrombin inhibitors, activated PCC or 4-factor PCC 50 units/kg.", ["frontera2016"]),
       P("Factor Xa inhibitors (apixaban, rivaroxaban, edoxaban): 4-factor PCC is suggested over andexanet in both spontaneous and traumatic bleeding (2026 update). Studies used 25 to 50 units/kg; the 2016 guideline used 50 units/kg.", ["ncs_rev26", "aha_ich26", "frontera2016"]),
       P("Antiplatelet, no surgery planned: do not transfuse platelets in spontaneous ICH; it caused harm.", ["ncs_rev26", "aha_ich26"]),
       P("On aspirin and going for neurosurgery for spontaneous ICH: platelet transfusion is suggested. In traumatic bleeding the 2026 update makes no recommendation either way.", ["ncs_rev26", "aha_ich26"]),
       P("Desmopressin for antiplatelet bleeding: benefit is uncertain, and the 2026 update makes no recommendation. The 2016 guideline used 0.4 mcg/kg IV once.", ["ncs_rev26", "aha_ich26", "frontera2016"]),
       P("Traumatic intracranial bleeding with a clotting problem: treatment guided by viscoelastic tests (TEG or ROTEM) is suggested where they are available.", ["ncs_rev26"]),
       P("Traumatic brain injury within 3 hours (CRASH-3): tranexamic acid 1 g IV over 10 minutes, then 1 g over 8 hours. Benefit is greatest when given early.", ["crash3"])],
      [T("Quick table", ["Drug", "Reversal (as in the cited guideline)"],
         [["Warfarin, INR 2.0 or more", "4-factor PCC, then vitamin K 10 mg IV once"],
          ["Warfarin, INR 1.3–1.9", "PCC may be reasonable, with vitamin K 10 mg IV"],
          ["Dabigatran", "Idarucizumab 5 g IV"],
          ["Apixaban, rivaroxaban, edoxaban", "4-factor PCC, suggested over andexanet"],
          ["Unfractionated heparin", "Protamine (dose by heparin given in the previous hours)"],
          ["Aspirin, P2Y12 inhibitors", "No platelets unless on aspirin and going for neurosurgery; desmopressin uncertain"],
          ["TBI ≤3 h from injury", "Tranexamic acid 1 g over 10 min, then 1 g over 8 h"]], ["aha_ich26", "ncs_rev26", "frontera2016", "crash3"])],
      ["PCC dosing differs by product and INR: follow the product information and local protocol.", "Recheck INR or anti-Xa activity after reversal; thrombotic risk follows reversal."],
      ["aha_ich26", "ncs_rev26", "frontera2016", "crash3"], keywords=["reversal", "warfarin", "pcc", "vitamin k", "dabigatran", "idarucizumab", "apixaban", "rivaroxaban", "andexanet", "tranexamic", "txa", "protamine", "desmopressin", "platelet"])

# ---------------------------------------------------------------------------------------------- cerebrovascular
topic("cerebrovascular", "Neurology & stroke", "Cerebrovascular: nimodipine, blood pressure and thrombolysis",
      "Common doses in aneurysmal SAH, intracerebral haemorrhage and acute ischaemic stroke.",
      [P("Aneurysmal SAH: enteral nimodipine is beneficial to prevent delayed cerebral ischaemia and improve outcome; the usual regimen is 60 mg every 4 hours for 21 days, started early.", ["aha_sah"]),
       P("Spontaneous ICH: with a starting systolic pressure of 140 to 220 mmHg, bring it to 130 to 140 mmHg within 30 to 60 minutes of starting treatment, smoothly (AHA 2026). Avoid large drops and avoid going below 130 mmHg.", ["aha_ich26", "aha_ich"]),
       P("Acute ischaemic stroke within 4.5 hours: tenecteplase 0.25 mg/kg (maximum 25 mg) as a single IV bolus, or alteplase 0.9 mg/kg (maximum 90 mg), 10% as a bolus and the rest over 60 minutes.", ["aha_ais"])],
      [T("Doses", ["Drug", "Dose", "Context"],
         [["Nimodipine (enteral)", "60 mg every 4 h for 21 days", "Aneurysmal SAH"],
          ["Tenecteplase IV", "0.25 mg/kg, maximum 25 mg, single bolus", "Ischaemic stroke ≤4.5 h"],
          ["Alteplase IV", "0.9 mg/kg, maximum 90 mg: 10% bolus, 90% over 60 min", "Ischaemic stroke ≤4.5 h"]], ["aha_sah", "aha_ais"])],
      ["Nimodipine can lower blood pressure: smaller, more frequent doses are often used if hypotension occurs.",
       "Thrombolysis eligibility, blood pressure limits before and after treatment, and exclusions: use the full guideline or your stroke protocol."],
      ["aha_sah", "aha_ich", "aha_ais"], keywords=["nimodipine", "vasospasm", "sah", "ich", "blood pressure", "alteplase", "tenecteplase", "thrombolysis", "tpa", "tnk", "stroke"])

# ---------------------------------------------------------------------------------------------- neuromuscular
topic("neuromuscular", "Neurology & stroke", "Neuromuscular emergencies: GBS and myasthenic crisis",
      "Immunotherapy doses for Guillain–Barré syndrome and myasthenic crisis.",
      [P("Guillain–Barré syndrome, unable to walk unaided: IVIg 0.4 g/kg daily for 5 days (within 2 weeks of weakness onset), or plasma exchange 12–15 L in four to five exchanges over 1–2 weeks (within 4 weeks).", ["ean_gbs"]),
       P("Myasthenic crisis or impending crisis: IVIg (total 2 g/kg, usually over 2–5 days) or plasma exchange are used as short-term treatments.", ["mg_consensus"], check="IVIg dose confirmed from secondary sources only; confirm against the consensus guidance.")],
      [T("Doses", ["Condition", "Treatment", "Dose"],
         [["GBS", "IVIg", "0.4 g/kg/day for 5 days (2 g/kg total)"],
          ["GBS", "Plasma exchange", "12–15 L in 4–5 exchanges over 1–2 weeks"],
          ["Myasthenic crisis", "IVIg", "2 g/kg total over 2–5 days"]], ["ean_gbs", "mg_consensus"])],
      ["Monitor vital capacity and bulbar function: falling vital capacity needs early ICU review.", "Check IgA deficiency and kidney function before IVIg where possible; watch for thrombosis and aseptic meningitis."],
      ["ean_gbs", "mg_consensus"], keywords=["ivig", "immunoglobulin", "plasma exchange", "plex", "guillain", "gbs", "myasthenia", "crisis"])

# ---------------------------------------------------------------------------------------------- sodium
topic("sodium", "Neurocritical care", "Severe symptomatic hyponatraemia",
      "Hypertonic saline boluses and safe correction limits.",
      [P("Severe symptoms (vomiting, seizures, reduced consciousness): 150 mL of 3% saline IV over 20 minutes; check sodium and repeat up to twice until sodium has risen by about 5 mmol/L.", ["hypona"]),
       P("Limit the rise to 10 mmol/L in the first 24 hours and 8 mmol/L in each 24 hours after that, to avoid osmotic demyelination.", ["hypona"]),
       P("After neurosurgery or SAH, distinguish SIADH from cerebral salt wasting by volume status: fluid restriction can harm a patient who is salt-wasting.", ["hypona"], check="The SIADH versus salt-wasting point is general teaching; the 2014 guideline does not address SAH specifically.")],
      [T("Correction limits", ["Period", "Maximum rise in sodium"], [["First 24 h", "10 mmol/L"], ["Each following 24 h", "8 mmol/L"]], ["hypona"])],
      ["Check sodium at about 6 and 12 hours and daily until stable.", "If sodium rises by more than 10 mmol/L in the first 24 hours, or 8 mmol/L in any later 24 hours, stop the active treatment and get expert help at once. Options are 10 mL/kg of electrolyte-free water (such as 5% glucose) over 1 hour, and desmopressin 2 micrograms IV, not repeated within 8 hours."],
      ["hypona"], keywords=["hyponatraemia", "hyponatremia", "sodium", "siadh", "cerebral salt wasting", "3% saline"])

# ---------------------------------------------------------------------------------------------- antibiotic prophylaxis
topic("prophylaxis", "Perioperative neurosurgery", "Surgical antibiotic prophylaxis",
      "Usual cefazolin prophylaxis for clean neurosurgical procedures.",
      [P("Cefazolin 2 g IV (3 g if 120 kg or more) within 60 minutes before incision.", ["bratzler"]),
       P("Redose cefazolin every 4 hours during long operations (normal kidney function), or after major blood loss.", ["bratzler"]),
       P("A single preoperative dose is usually enough; prophylaxis is not continued beyond 24 hours.", ["bratzler"])],
      [T("Cefazolin", ["Weight", "Dose", "Timing", "Redose"], [["Under 120 kg", "2 g IV", "≤60 min before incision", "Every 4 h"], ["120 kg or more", "3 g IV", "≤60 min before incision", "Every 4 h"]], ["bratzler"])],
      ["Serious beta-lactam allergy: vancomycin or clindamycin are used instead; vancomycin starts up to 120 minutes before incision.", "Follow local resistance patterns and hospital policy, including for shunts and implants."],
      ["bratzler"], keywords=["cefazolin", "antibiotic", "prophylaxis", "surgical site infection", "vancomycin"])
