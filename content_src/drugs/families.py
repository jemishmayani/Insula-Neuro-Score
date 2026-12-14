# -*- coding: utf-8 -*-
"""Drug families (for browsing monographs) and the words that link to each drug from other pages."""
FAMILIES = [
    ("antiseizure", "Antiseizure medicines", ["levetiracetam", "phenytoin", "fosphenytoin", "valproate", "lacosamide", "phenobarbital"]),
    ("sedation", "Benzodiazepines, sedatives and anaesthetics", ["lorazepam", "midazolam", "diazepam", "propofol", "pentobarbital"]),
    ("osmotic", "Osmotic agents", ["mannitol", "hypertonic-saline"]),
    ("steroid", "Corticosteroids", ["dexamethasone", "methylprednisolone", "hydrocortisone"]),
    ("haemostasis", "Haemostasis and anticoagulant reversal", ["vitamin-k", "pcc", "idarucizumab", "andexanet", "protamine", "desmopressin", "tranexamic-acid"]),
    ("thrombolytic", "Thrombolytics", ["alteplase", "tenecteplase"]),
    ("vascular", "Calcium-channel blockers and antihypertensives", ["nimodipine", "labetalol", "nicardipine"]),
    ("immuno", "Immunotherapy", ["ivig"]),
    ("antimicrobial", "Antimicrobials", ["cefazolin"]),
]
# words on other pages that link to the drug (matched whole-word, case-insensitive; ALL-CAPS terms match exactly)
TERMS = {
    "hypertonic-saline": ["hypertonic saline", "3% NaCl", "3% saline"], "pcc": ["prothrombin complex concentrate", "PCC", "4F-PCC"],
    "ivig": ["IVIg", "intravenous immunoglobulin"], "vitamin-k": ["vitamin K", "phytomenadione"], "desmopressin": ["desmopressin", "DDAVP"],
    "tranexamic-acid": ["tranexamic acid", "TXA"], "valproate": ["valproate", "valproic acid"], "andexanet": ["andexanet"], "protamine": ["protamine"],
}
