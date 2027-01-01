# -*- coding: utf-8 -*-
"""Pharmacological classes (v0.36). Two broad families, "Antimicrobials" and "Supportive care and secondary prevention", are
replaced by their real classes. A drug named here leaves the family its batch gave it. A family left empty disappears."""

CLASSES = [
    # antimicrobials
    ("penicillins", "Penicillins", ["benzylpenicillin", "ampicillin", "ampicillin-sulbactam", "cloxacillin", "flucloxacillin", "co-amoxiclav", "piperacillin-tazobactam"]),
    ("cephalosporins", "Cephalosporins", ["cefazolin", "cefuroxime", "ceftriaxone", "cefotaxime", "ceftazidime", "ceftazidime-avibactam", "cefoperazone-sulbactam", "cefepime"]),
    ("carbapenems", "Carbapenems and monobactams", ["meropenem", "imipenem", "ertapenem", "aztreonam"]),
    ("gram_positive", "Glycopeptides, oxazolidinones and lipopeptides", ["vancomycin", "teicoplanin", "linezolid", "daptomycin"]),
    ("aminoglycosides", "Aminoglycosides", ["amikacin", "gentamicin", "tobramycin"]),
    ("polymyxins", "Polymyxins", ["colistin", "polymyxin-b"]),
    ("macrolides", "Macrolides and lincosamides", ["azithromycin", "erythromycin", "clindamycin"]),
    ("tetracyclines", "Tetracyclines and glycylcyclines", ["doxycycline", "minocycline", "tigecycline"]),
    ("quinolones", "Fluoroquinolones", ["ciprofloxacin", "levofloxacin", "moxifloxacin"]),
    ("other_antibacterials", "Other antibacterials", ["metronidazole", "co-trimoxazole", "chloramphenicol", "fosfomycin", "sulfadiazine", "rifaximin", "fidaxomicin", "nitrofurantoin"]),
    ("antifungals", "Antifungals", ["amphotericin-b-liposomal", "amphotericin-b", "flucytosine", "fluconazole", "voriconazole", "posaconazole", "caspofungin"]),
    ("antivirals", "Antivirals", ["aciclovir", "valaciclovir", "ganciclovir", "foscarnet"]),
    # what "supportive care" really held
    ("antiplatelets", "Antiplatelets", ["aspirin", "clopidogrel", "prasugrel", "ticagrelor", "cangrelor", "cilostazol", "dipyridamole", "tirofiban", "eptifibatide"]),
    ("lipid", "Lipid-lowering medicines (statins)", ["atorvastatin", "rosuvastatin"]),
    ("diuretics", "Diuretics", ["acetazolamide", "furosemide", "spironolactone", "hydrochlorothiazide"]),
    ("antiemetics", "Antiemetics and vertigo medicines", ["ondansetron", "granisetron", "palonosetron", "aprepitant", "metoclopramide", "domperidone", "prochlorperazine", "droperidol", "betahistine"]),
    ("acid", "Acid suppressants", ["pantoprazole", "esomeprazole", "famotidine"]),
    ("laxatives", "Laxatives", ["lactulose", "macrogol", "bisacodyl"]),
    ("bladder", "Bladder medicines (antimuscarinics)", ["oxybutynin", "solifenacin", "tolterodine", "trospium", "darifenacin"]),
    ("alphablock", "Bladder medicines (alpha blockers)", ["tamsulosin", "alfuzosin"]),
    ("bladderother", "Bladder medicines (beta-3 agonist, cholinergic)", ["mirabegron", "bethanechol"]),
    ("neuroprotectants", "Neuroprotectants", ["citicoline"]),
    ("bone", "Bone and calcium medicines", ["zoledronic-acid", "pamidronate", "denosumab", "calcitonin", "calcium-oral", "cholecalciferol", "calcitriol"]),
]
RENAME = {"immuno": "Immunoglobulins and vaccines"}
RETIRED = ("antimicrobial", "supportive")   # must end up empty


def apply(fams):
    """fams: list of [id, title, [drug ids]] in order. Returns the regrouped list and a list of problems."""
    moved = {}
    P = []
    for cid, _, ids in CLASSES:
        for i in ids:
            if i in moved: P.append(f"regroup: {i} is in both {moved[i]} and {cid}")
            moved[i] = cid
    out = [[f, RENAME.get(f, t), [i for i in ids if i not in moved]] for f, t, ids in fams]
    P += [f"regroup: {i} still sits in the retired family {f}" for f, _, ids in out if f in RETIRED for i in ids]
    return [x for x in out if x[2]] + [[c, t, list(ids)] for c, t, ids in CLASSES], P
