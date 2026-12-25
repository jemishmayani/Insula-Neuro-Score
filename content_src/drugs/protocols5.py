# -*- coding: utf-8 -*-
"""v0.33 and v0.34: short points added to existing protocols for medicines from more_r5_gaps.py and more_r6_named.py that belongs there,
so a protocol never lists a drug that its text does not mention. No new protocol pages."""
from topics import P, TOPICS

SOURCES, LINKS = {}, {}
POINTS = {
    "acute-migraine": [P("When triptans fail: rimegepant 75 mg once (no more than one in 24 hours) does not constrict vessels, though serious heart disease was little studied. Dihydroergotamine 1 mg by injection is an option without vascular disease, never within 24 hours of a triptan.", ["r5_nurtec", "r5_dhe"])],
    "headache-prevention": [P("Rimegepant 75 mg every other day is an oral CGRP blocker for preventing episodic migraine.", ["r5_nurtec"])],
    "stroke-secondary": [P("Edoxaban, for atrial fibrillation: 60 mg once daily, or 30 mg when CrCl is 15 to 50 mL/min. The US label says not to use it when CrCl is above 95 mL/min, because more ischaemic strokes occurred than with warfarin.", ["r5_savaysa"])],
    "evd-shunt": [P("Resistant Gram-negative ventriculitis: polymyxin B barely enters CSF, so it needs a dose into the CSF, 50,000 units (5 mg) once daily at first, with microbiology advice.", ["r5_polymyxin", "ab_idsa2017"])],
    "neuro-oncology": [P("Recurrent glioblastoma: lomustine is a standard option, 130 mg/m² as one oral dose every 6 weeks as a single agent; marrow suppression is delayed to 4 to 6 weeks. It is also part of PCV with radiotherapy for oligodendroglioma.", ["r5_gleostine", "p4_eano_glioma"]),
                       P("Grade 2 IDH-mutant astrocytoma or oligodendroglioma after surgery alone: vorasidenib 40 mg once daily delayed progression and the next treatment in the INDIGO trial.", ["r5_indigo", "r5_voranigo"]),
                       P("High-dose methotrexate needs leucovorin rescue: 15 mg every 6 hours from 24 hours after the infusion starts, until methotrexate is below 0.05 micromol/L or as your protocol says. Never give leucovorin intrathecally.", ["r6_leucovorin"])],
    "meningitis": [P("Once the organism is proven penicillin-susceptible (meningococcus or pneumococcus), benzylpenicillin 24 million units/day IV in divided doses is an option. Do not use it empirically.", ["r5_peng", "tunkel"]),
                   P("Cefotaxime 2 g IV every 4 to 6 hours (maximum 12 g/day) is an alternative to ceftriaxone, and is preferred in newborns.", ["r6_cefotaxime", "tunkel"])],
    "nms-serotonin": [P("Triggers that are easy to miss: methylene blue, linezolid and pethidine, and fluoxetine, whose effect lasts about 5 weeks after the last dose.", ["r6_provayblue", "r6_fluoxetine", "r6_demerol"])],
    "ms-nmosd-relapse": [P("After an NMOSD attack, long-term prevention is needed. Satralizumab 120 mg SC at weeks 0, 2 and 4, then every 4 weeks, is one option when AQP4 antibodies are present.", ["r5_enspryng"])],
    "local-anaesthetic": [P("Levobupivacaine (UK label): no more than 150 mg as a single dose and 400 mg in 24 hours in adults.", ["r5_levobupi"])],
    "awake-craniotomy": [P("Levobupivacaine is an alternative to bupivacaine or ropivacaine for the scalp block; the adult single-dose maximum is 150 mg.", ["r5_levobupi"])],
    "epilepsy-asm": [P("Eslicarbazepine is a once-daily relative of oxcarbazepine for focal seizures (800 to 1600 mg/day). Check sodium.", ["r5_aptiom"])],
}
for _t in TOPICS:
    for _p in POINTS.get(_t["id"], []):
        _t["points"].append(_p)
_missing = set(POINTS) - {t["id"] for t in TOPICS}
if _missing: raise SystemExit(f"protocols5: unknown protocols {sorted(_missing)}")
