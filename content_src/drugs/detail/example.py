# -*- coding: utf-8 -*-
"""Format sample for a full drug page (not built). Each batch module d01.py ... d10.py has SOURCES and DETAIL.
Write every line in your own words from the cited sources. Never copy sentences from a label, BNF, Lexicomp or any app."""

# New sources only; reuse ids already in app/assets/content/drugs.json "sources" where they fit.
SOURCES = {
    "d01_mannitol_dm": "Mannitol injection (Osmitrol) prescribing information. DailyMed, US National Library of Medicine; label revised 2023.",
}

DETAIL = {
    "mannitol": {
        # 1 to 3 sentences, shown in the tinted box at the top: what it is and what it is used for.
        "summary": "Osmotic diuretic given intravenously to lower raised intracranial pressure and to relax the brain during neurosurgery. It is also used for raised intraocular pressure.",
        # Adult dosing: one entry per indication; inside it one entry per route or formulation; each line a short instruction.
        "adult": [
            {"for": "Raised intracranial pressure or signs of herniation", "routes": [
                {"route": "IV infusion (20%)", "lines": ["0.25 to 1 g/kg over 15 to 30 minutes", "Repeat every 4 to 6 hours only if needed, guided by serum osmolality and the osmolar gap", "Hold further doses if serum osmolality is above 320 mOsm/kg or the osmolar gap is above 20"]},
            ]},
            {"for": "Brain relaxation during craniotomy", "routes": [
                {"route": "IV infusion (20%)", "lines": ["0.5 to 1 g/kg over 15 to 30 minutes, usually at skin incision or bone flap"]},
            ]},
        ],
        # Same shape as adult. Use [] and paeds_note when there is no paediatric dose.
        "paeds": [
            {"for": "Raised intracranial pressure", "routes": [
                {"route": "IV infusion", "lines": ["0.25 to 1 g/kg over 20 to 30 minutes", "The 2019 paediatric severe TBI guideline found too little evidence to recommend for or against mannitol"]},
            ]},
        ],
        "paeds_note": "",
        "renal": ["Contraindicated in anuria", "Give a small test dose when urine output is poor; stop if output does not rise", "Accumulates in kidney failure and can cause acute kidney injury"],
        "hepatic": ["No dose change needed"],
        "pregnancy": ["Use only if clearly needed; human data are limited"],
        "lactation": ["Unknown whether it passes into breast milk; short courses are unlikely to harm a breastfed infant"],
        "moa": "Raises plasma osmolality so water moves out of brain tissue where the blood-brain barrier is intact. It also lowers blood viscosity at once, improving flow, which lowers ICP before the diuresis begins.",
        # Body system first where useful.
        "adverse": {
            "common": ["Fluid and electrolytes: hyponatraemia early, then hypernatraemia and dehydration with diuresis; hypokalaemia", "Cardiovascular: hypotension after brisk diuresis", "Local: phlebitis"],
            "serious": ["Acute kidney injury, especially with a high osmolar gap or repeated doses", "Pulmonary oedema or heart failure from the early volume load", "Rebound rise in ICP when the barrier is disrupted"],
        },
        "interactions": ["Other nephrotoxic drugs (aminoglycosides, contrast, ciclosporin): higher risk of kidney injury", "Lithium: more lithium excreted, so levels fall", "Loop diuretics: additive fluid and electrolyte loss"],
        "contra": ["Anuria", "Severe dehydration or hypovolaemia", "Pulmonary oedema or severe heart failure", "Active intracranial bleeding, except during craniotomy"],
        "cautions": ["Heart failure", "Existing kidney impairment", "Use an in-line filter; warm the bag to dissolve crystals"],
        "boxed": [],   # a short line per serious regulatory warning, if any
        "admin": ["Give through a filter (5 micron or finer) as an IV infusion", "Do not give with blood in the same line", "Replace urine losses to keep the patient euvolaemic"],
        "monitor": ["Serum sodium, osmolality and osmolar gap before each dose", "Urine output and fluid balance", "Creatinine and potassium daily"],
        "refs": ["d01_mannitol_dm", "btf4", "cook2020"],
        # Optional: points resting on general teaching or a secondary source, shown as "Verify" notes.
        "check": ["The 320 mOsm/kg ceiling is a traditional threshold, not trial-derived"],
    },
}
