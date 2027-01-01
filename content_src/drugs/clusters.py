# -*- coding: utf-8 -*-
"""How the protocols are browsed (v0.36): clinical themes, the time-critical set shown first, and the scores and consent
procedures each protocol opens. Navigation only: no clinical wording lives here. build_drugs.py fails if a protocol is in no
theme or in two, or if a linked score or consent procedure does not exist."""

# (id, title, icon, protocols in reading order)
CLUSTERS = [
    ("stroke", "Stroke and vascular", "stroke", ["ais-reperfusion", "stroke-early-care", "ich-management", "sah-management", "cvt", "pres-rcvs", "cerebrovascular", "bp-targets", "stroke-secondary", "carotid-stenosis", "cervical-dissection", "unruptured-aneurysm", "avm-cavernoma", "moyamoya"]),
    ("trauma", "Head injury and raised ICP", "tbi", ["tbi-initial", "mild-head-injury", "icp-tiers", "osmotherapy", "csdh", "open-skull-fracture", "child-neuro-emergencies", "psh"]),
    ("spine", "Spine", "spine", ["sci-acute", "cspine-clearance", "thoracolumbar-fracture", "spinal-emergencies", "spinal-infection", "transverse-myelitis", "cervical-myelopathy", "sciatica"]),
    ("seizures", "Seizures and epilepsy", "seizure", ["status", "status-refractory", "first-seizure", "epilepsy-asm", "asm-prophylaxis", "febrile-seizure", "epilepsy-pregnancy", "eclampsia", "asm-rash", "phenytoin-levels"]),
    ("infection", "Infection", "infection", ["meningitis", "brain-abscess", "encephalitis", "tb-meningitis", "crypto-meningitis", "neurocysticercosis", "cerebral-malaria", "toxoplasmosis", "tetanus", "rabies", "vancomycin-levels", "prophylaxis"]),
    ("clotting", "Bleeding and clotting", "ich", ["reversal", "periop-antithrombotic", "lp-antithrombotic", "vte-neuro", "pulmonary-embolism", "hit", "transfusion-brain"]),
    ("fluids", "Fluids and electrolytes", "flask", ["fluid-therapy", "child-fluids", "sodium", "hypernatraemia", "di-siadh", "hypokalaemia", "hyperkalaemia", "electrolytes",
                                                     "hypocalcaemia", "hypercalcaemia", "refeeding", "acid-base", "glucose-brain"]),
    ("hormones", "Hormones and steroids", "pill", ["steroids", "steroid-cover", "pituitary-apoplexy", "prolactinoma", "acromegaly-cushing"]),
    ("icu", "Neurocritical care", "icu", ["coma", "ventilation-brain", "sepsis-neuro", "fever-neuro", "nutrition-neuro", "anaphylaxis", "icu-sedation", "delirium", "alcohol-withdrawal", "nms-serotonin", "status-dystonicus", "opioid-reversal", "neurotoxic-poisoning", "post-arrest", "brain-death"]),
    ("neuromuscular", "Neuromuscular and immune", "nerve", ["neuromuscular", "gbs-acute", "mg-management", "cidp", "periodic-paralysis", "ms-nmosd-relapse"]),
    ("neurology", "Headache, movement and general neurology", "neurology", ["acute-migraine", "headache-prevention", "trigeminal-neuralgia", "low-pressure-headache", "iih", "acute-vertigo", "pd-treatment", "pd-nbm", "neuropathic-spasticity", "bells-palsy", "wernicke", "b12-deficiency", "hepatic-encephalopathy", "wilson"]),
    ("bladder", "Bladder and bowel", "flask", ["urinary-retention", "neurogenic-bladder-medicines", "catheter-infection", "neurogenic-bladder-bowel"]),
    ("vasculitis", "Vasculitis and secondary headache", "neurology", ["headache-red-flags", "thunderclap-headache", "vasculitis-headache", "giant-cell-arteritis", "cns-vasculitis", "systemic-vasculitis-neuro", "infectious-vasculitis", "pachymeningitis"]),
    ("surgery", "Neurosurgery: around the operation", "skull", ["evd-shunt", "nph", "myelomeningocele", "neuro-oncology", "brain-metastases", "pain-neurosurgery", "local-anaesthetic", "ponv-craniotomy"]),
    ("implants", "Stimulators and pumps", "nerve", ["implanted-stimulator", "stimulator-problems", "itb-emergency", "dbs-selection", "scs-selection"]),
    ("anaesthesia", "Neuro anaesthesia", "anaes", ["rsi-brain", "craniotomy-anaes", "awake-craniotomy", "aneurysm-anaes", "posterior-fossa-anaes", "pituitary-anaes", "spine-anaes", "inr-anaes",
                                                "neuromonitoring-anaes", "anaes-brain-physiology", "vae", "malignant-hyperthermia"]),
]

# time-critical protocols, shown first on the Protocols page and on Home: (protocol, short label)
URGENT = [("status", "Status epilepticus"), ("icp-tiers", "Raised ICP"), ("ais-reperfusion", "Ischaemic stroke"), ("ich-management", "Brain haemorrhage"),
          ("sah-management", "Subarachnoid haemorrhage"), ("tbi-initial", "Head injury"), ("sci-acute", "Spinal cord injury"), ("reversal", "Reverse anticoagulants")]

SCORES = {
    "thunderclap-headache": ["ottawasah", "wfns"], "cns-vasculitis": ["nihss", "mrs"],
    "dbs-selection": ["hoehnyahr"], "itb-emergency": ["mas"],
    "coma": ["gcs", "gcsp", "pupils"], "mild-head-injury": ["gcs", "cchr", "pecarnu2", "pecarn2"], "cspine-clearance": ["nexus", "ccsr", "andersondalonzo", "slic"], "thoracolumbar-fracture": ["tlics", "mrc"], "sepsis-neuro": ["sofa"],
    "unruptured-aneurysm": ["phases"], "avm-cavernoma": ["spetzler"], "moyamoya": ["suzuki"], "acromegaly-cushing": ["knosp", "hardy"], "transverse-myelitis": ["mrc"], "cervical-dissection": ["nihss"], "carotid-stenosis": ["abcd2", "nihss"],
    "nph": ["evans"], "cervical-myelopathy": ["mjoa", "nurick"], "sciatica": ["pfirrmann", "mrc"], "brain-metastases": ["gpa", "kps", "ecog"], "cerebral-malaria": ["gcs"], "toxoplasmosis": ["gcs"],
    "hypernatraemia": ["osmolality"], "sodium": ["osmolality"], "acid-base": ["osmolality"], "acute-vertigo": ["nihss", "abcd2"], "periodic-paralysis": ["mrc"], "cidp": ["mrcss"], "pres-rcvs": ["ottawasah"], "hepatic-encephalopathy": ["gcs"],
    "stroke-early-care": ["nihss", "gcs", "aspects", "mrs"], "bells-palsy": ["hb"], "prolactinoma": ["knosp", "hardy"], "crypto-meningitis": ["gcs"],
    "ais-reperfusion": ["nihss", "aspects", "pcaspects", "mrs", "mtici"], "ich-management": ["ich", "ichvolume", "func", "gcs"], "sah-management": ["wfns", "hunthess", "mfisher", "vasograde"],
    "stroke-secondary": ["abcd2", "chadsvasc", "hasbled", "toast"], "cerebrovascular": ["nihss"], "bp-targets": ["cpp"], "tbi-initial": ["gcs", "gcsp", "pupils", "marshall", "rotterdam", "cchr"],
    "icp-tiers": ["cpp", "gcs", "marshall"], "osmotherapy": ["osmolality"], "csdh": ["markwalder", "gcs"], "sci-acute": ["frankel", "slic", "tlics", "mrc"],
    "spinal-emergencies": ["sins", "tomita", "rtokuhashi", "mrc"], "status": ["stess"], "status-refractory": ["stess"], "gbs-acute": ["gbsds", "egos", "egris"], "neuromuscular": ["gbsds", "egris", "mgfa"],
    "mg-management": ["mgfa"], "pd-treatment": ["hoehnyahr"], "neuro-oncology": ["kps", "ecog", "gpa"], "periop-antithrombotic": ["chadsvasc", "hasbled"], "ponv-craniotomy": ["apfel"],
    "rsi-brain": ["mallampati", "cormack", "gcs"], "neuropathic-spasticity": ["mas", "mts"], "post-arrest": ["gcs"], "evd-shunt": ["evans", "fohr"], "brain-abscess": ["gcs"], "spinal-infection": ["frankel", "mrc"], "open-skull-fracture": ["gcs"], "child-neuro-emergencies": ["gcs", "pecarnu2", "pecarn2", "cpp"], "spine-anaes": ["mallampati"],
}
CONSENT = {
    "cns-vasculitis": ["brain-biopsy", "dsa", "lumbar-puncture"], "thunderclap-headache": ["lumbar-puncture", "dsa"], "vasculitis-headache": ["temporal-artery-biopsy", "dsa", "lumbar-puncture"], "systemic-vasculitis-neuro": ["nerve-biopsy", "emg-ncs"], "infectious-vasculitis": ["lumbar-puncture"], "pachymeningitis": ["brain-biopsy"],
    "urinary-retention": ["urinary-catheter"], "catheter-infection": ["urinary-catheter"], "neurogenic-bladder-medicines": ["botox"],
    "implanted-stimulator": ["dbs", "scs", "vns", "rns"], "stimulator-problems": ["dbs", "scs", "infected-flap-washout"], "itb-emergency": ["itb-pump", "lumbar-puncture"], "dbs-selection": ["dbs", "lesioning"], "scs-selection": ["scs", "pns"],
    "unruptured-aneurysm": ["aneurysm-clipping", "coiling", "dsa"], "avm-cavernoma": ["avm-excision", "cavernoma", "srs", "dsa"], "carotid-stenosis": ["cea", "cas"], "moyamoya": ["moyamoya-edas", "ecic-bypass"], "acromegaly-cushing": ["transsphenoidal"], "myelomeningocele": ["mmc-repair", "vp-shunt", "etv-cpc"],
    "ventilation-brain": ["tracheostomy", "perc-tracheostomy", "intubation"], "transfusion-brain": ["transfusion"], "thoracolumbar-fracture": ["spine-fracture-fixation", "vertebroplasty"], "cspine-clearance": ["cvj-fixation", "spine-fracture-fixation"], "transverse-myelitis": ["lumbar-puncture", "plasma-exchange"], "neurogenic-bladder-bowel": ["urinary-catheter"], "febrile-seizure": ["lumbar-puncture"], "nutrition-neuro": ["ng-tube"], "status-dystonicus": ["dbs", "itb-pump"],
    "nph": ["vp-shunt", "lumbar-drain", "va-vpl-shunt"], "cervical-myelopathy": ["acdf", "cervical-laminectomy", "cervical-laminoplasty"], "sciatica": ["lumbar-discectomy"], "trigeminal-neuralgia": ["mvd", "percutaneous-tn", "srs"],
    "brain-metastases": ["craniotomy-tumour", "srs", "brain-biopsy"], "giant-cell-arteritis": ["temporal-artery-biopsy"], "toxoplasmosis": ["brain-biopsy"], "cidp": ["plasma-exchange", "emg-ncs", "nerve-biopsy"], "first-seizure": ["eeg"],
    "stroke-early-care": ["dc-stroke"], "crypto-meningitis": ["lumbar-puncture"], "prolactinoma": ["transsphenoidal"],
    "evd-shunt": ["evd", "vp-shunt", "etv"], "csdh": ["burr-hole-sdh", "mma-embolisation"], "sah-management": ["aneurysm-clipping", "coiling", "evd"], "ich-management": ["craniotomy-haematoma", "evd"],
    "ais-reperfusion": ["thrombectomy", "dc-stroke"], "tbi-initial": ["dc-evacuation", "icp-monitor"], "icp-tiers": ["icp-monitor", "evd"], "awake-craniotomy": ["awake-craniotomy"],
    "meningitis": ["lumbar-puncture"], "gbs-acute": ["plasma-exchange", "lumbar-puncture"], "mg-management": ["plasma-exchange"], "pituitary-apoplexy": ["transsphenoidal"], "iih": ["lumbar-puncture", "vp-shunt", "onsf"],
    "neuro-oncology": ["craniotomy-tumour", "brain-biopsy"], "sci-acute": ["spine-fracture-fixation"],
}


def check(topic_ids, score_ids, consent_ids):
    """Returns a list of problems (empty when the map is complete)."""
    P, seen = [], {}
    for cid, title, icon, tops in CLUSTERS:
        for t in tops:
            if t not in topic_ids: P.append(f"clusters: unknown protocol {t!r} in {cid}")
            if t in seen: P.append(f"clusters: {t} is in both {seen[t]} and {cid}")
            seen[t] = cid
    P += [f"clusters: protocol {t} is in no theme" for t in topic_ids if t not in seen]
    P += [f"clusters: unknown urgent protocol {t}" for t, _ in URGENT if t not in topic_ids]
    for name, table, known in (("score", SCORES, score_ids), ("consent procedure", CONSENT, consent_ids)):
        for t, ids in table.items():
            if t not in topic_ids: P.append(f"clusters: unknown protocol {t!r} with linked {name}s")
            P += [f"clusters: {t} links unknown {name} {i}" for i in ids if i not in known]
    return P
