"""Insula Neuro Score - Most-asked viva protocols, medicines and scores, by specialty.

How these lists were drawn up:
- Starting point: the DM Neurology, MCh Neurosurgery, DM Neuroanaesthesia and IDCCM/neurocritical care curricula of the
  National Medical Commission and National Board of Examinations, the topics that recur in published question banks and
  exam books for these courses, and the standard textbooks the app already cites for each specialty.
- Each list is ordered by how often the item comes up in those sources and in typical long-case and table vivas, most often
  asked first. The order is an editorial judgement from that reading, not a count from a published survey of examiners.
- Only items that already have a protocol, drug page or implemented score in the app are listed. Protocol ids are topic ids in
  app/assets/content/drugs.json, drug ids are drug ids there, and score ids are scores with status "implemented" in
  app/assets/content/catalog.json.
- Items may appear under more than one specialty. Pending review by the specialty editors.
"""

VIVA = {
    "neurology": {
        "protocols": [
            "ais-reperfusion", "status", "stroke-secondary", "mg-management", "gbs-acute", "epilepsy-asm", "ich-management",
            "tb-meningitis", "acute-migraine", "headache-prevention", "pd-treatment", "ms-nmosd-relapse", "cvt", "meningitis",
            "encephalitis", "neurocysticercosis", "iih", "wernicke", "wilson", "neuromuscular", "status-refractory",
            "neuropathic-spasticity", "cerebrovascular",
        ],
        "drugs": [
            "alteplase", "tenecteplase", "levetiracetam", "valproate", "phenytoin", "carbamazepine", "lorazepam", "aspirin",
            "clopidogrel", "pyridostigmine", "ivig", "methylprednisolone", "levodopa-carbidopa", "lamotrigine", "sumatriptan",
            "topiramate", "atorvastatin", "rifampicin", "albendazole", "thiamine", "penicillamine", "apixaban", "azathioprine",
            "rituximab", "acetazolamide", "pramipexole", "flunarizine",
        ],
        "scores": [
            "nihss", "mrs", "gcs", "aspects", "abcd2", "mrc", "toast", "ich", "hoehnyahr", "mgfa", "gbsds", "egos",
            "chadsvasc", "hasbled", "ocsp", "race", "mtici", "fazekas", "dragon", "sedan", "stess", "ilae", "engel",
            "ichvolume", "mrcss",
        ],
    },
    "neurosurgery": {
        "protocols": [
            "tbi-initial", "sah-management", "icp-tiers", "steroids", "osmotherapy", "spinal-emergencies", "sci-acute",
            "asm-prophylaxis", "evd-shunt", "csdh", "pituitary-apoplexy", "neuro-oncology", "di-siadh", "sodium",
            "periop-antithrombotic", "reversal", "ich-management", "prophylaxis", "steroid-cover", "vte-neuro",
            "pain-neurosurgery",
        ],
        "drugs": [
            "mannitol", "hypertonic-saline", "dexamethasone", "nimodipine", "levetiracetam", "phenytoin", "tranexamic-acid",
            "desmopressin", "cefazolin", "hydrocortisone", "temozolomide", "pcc", "vitamin-k", "acetazolamide",
            "methylprednisolone", "enoxaparin", "aminolevulinic-acid", "indocyanine-green", "cabergoline", "fludrocortisone",
            "bevacizumab", "methotrexate", "vancomycin",
        ],
        "scores": [
            "gcs", "hunthess", "wfns", "mfisher", "marshall", "rotterdam", "gos", "gose", "spetzler", "markwalder", "simpson",
            "koos", "knosp", "kps", "sins", "frankel", "cchr", "nexus", "slic", "tlics", "rtokuhashi", "tomita", "nurick",
            "mjoa", "fisher", "graeb", "evans", "hardy", "borden", "cognard", "lawtonyoung", "raymondroy", "phases",
        ],
    },
    "neuroanaesthesia": {
        "protocols": [
            "anaes-brain-physiology", "craniotomy-anaes", "aneurysm-anaes", "posterior-fossa-anaes", "vae", "spine-anaes",
            "awake-craniotomy", "pituitary-anaes", "inr-anaes", "neuromonitoring-anaes", "rsi-brain", "malignant-hyperthermia",
            "ponv-craniotomy", "local-anaesthetic", "osmotherapy", "bp-targets", "tbi-initial", "sci-acute", "pd-nbm",
        ],
        "drugs": [
            "propofol", "thiopental", "sevoflurane", "isoflurane", "remifentanil", "fentanyl", "dexmedetomidine", "ketamine",
            "rocuronium", "suxamethonium", "sugammadex", "mannitol", "hypertonic-saline", "lidocaine", "etomidate",
            "nitrous-oxide", "desflurane", "dantrolene", "adenosine", "labetalol", "esmolol", "phenylephrine",
            "noradrenaline", "sufentanil", "ondansetron", "bupivacaine", "neostigmine",
        ],
        "scores": [
            "gcs", "cpp", "mallampati", "cormack", "apfel", "rcri", "hunthess", "wfns", "pupils", "osmolality", "sofa",
            "mfisher",
        ],
    },
    "neurocritical": {
        "protocols": [
            "tbi-initial", "icp-tiers", "status", "status-refractory", "sah-management", "osmotherapy", "sodium",
            "brain-death", "gbs-acute", "mg-management", "bp-targets", "post-arrest", "icu-sedation", "rsi-brain",
            "meningitis", "tetanus", "psh", "neurotoxic-poisoning", "vte-neuro", "delirium", "reversal", "electrolytes",
            "sci-acute", "nms-serotonin", "di-siadh", "encephalitis",
        ],
        "drugs": [
            "mannitol", "hypertonic-saline", "midazolam", "propofol", "levetiracetam", "phenytoin", "fosphenytoin",
            "nimodipine", "noradrenaline", "lorazepam", "ketamine", "thiopental", "dexmedetomidine", "ivig", "nicardipine",
            "labetalol", "fentanyl", "pcc", "atropine", "pralidoxime", "magnesium-sulfate", "tetanus-immunoglobulin",
            "metronidazole", "ceftriaxone", "vancomycin", "desmopressin", "tolvaptan", "pentobarbital", "enoxaparin",
            "anti-snake-venom",
        ],
        "scores": [
            "gcs", "gcsp", "pupils", "cpp", "osmolality", "sofa", "hunthess", "wfns", "mfisher", "marshall", "rotterdam",
            "gos", "gose", "func", "ich", "stess", "vasograde", "gbsds", "egris", "mrcss", "nihss", "mrs",
        ],
    },
}
