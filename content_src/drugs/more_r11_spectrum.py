# -*- coding: utf-8 -*-
"""Round 11 (v0.46.1): the two medicines named in the Library's antibiotic chart that had no page: fidaxomicin and
ampicillin-sulbactam. Same layout as more_r9_india.py. Doses were read against the cited label on 31 December 2026.
Pending pharmacist review."""
from monographs import M
from more_r5_gaps import D, _dosing
from indications import NEURO, INF, OBS, SURG

SOURCES = {
    "r11_dificid": "Dificid (fidaxomicin) tablets and oral suspension, US prescribing information, Merck, updated October 2024 (DailyMed setid dd966338-c820-4270-b704-09ef75fa3ceb).",
    "r11_dificlir": "Dificlir (fidaxomicin) 200 mg film-coated tablets, EU summary of product characteristics (European Medicines Agency).",
    "r11_cdi": "Johnson S, Lavergne V, Skinner AM, et al. Clinical practice guideline by the IDSA and SHEA: 2021 focused update guidelines on management of Clostridioides difficile infection in adults. Clin Infect Dis. 2021;73(5):e1029-e1044.",
    "r11_unasyn": "Unasyn (ampicillin and sulbactam) for injection, US prescribing information, Pfizer (DailyMed setid 155c7ec0-5862-404f-b1d0-f278f8a8bbda).",
    "r11_idsa_amr": "Tamma PD, Heil EL, Justo JA, et al. Infectious Diseases Society of America 2024 guidance on the treatment of antimicrobial-resistant Gram-negative infections. Clin Infect Dis. 2024.",
    "r11_sulbactam": "Sulbactam for carbapenem-resistant Acinetobacter baumannii infections: a literature review. JAC Antimicrob Resist. 2025;7(2):dlaf055.",
    "r11_crab_csf": "Ampicillin-sulbactam for treatment of carbapenem-resistant Acinetobacter baumannii meningitis. Cureus. 2025. doi:10.7759/cureus.97017 (single case).",
}
META, PAGES = {}, {}


def add(id, name, cls, pk, topics, **page):
    for k in ("paeds", "cautions", "boxed", "check"): page.setdefault(k, [])
    page.setdefault("paeds_note", "")
    META[id] = dict(name=name, cls=cls, pk=pk, topics=topics); PAGES[id] = page


add("fidaxomicin", "Fidaxomicin", "Macrolide antibacterial (acts only in the gut)",
    [("Absorption", "Minimal; it stays in the gut"), ("Half-life", "About 11.7 h; active metabolite 11.2 h"), ("Metabolism", "Hydrolysed to OP-1118, which is active; not by CYP enzymes"), ("Excretion", "Over 92% in faeces, under 1% in urine")], [],
    summary="Fidaxomicin treats Clostridioides difficile diarrhoea and nothing else, because almost none of it leaves the gut. It cures as often as oral vancomycin, but the diarrhoea comes back less often. The 2021 IDSA and SHEA update suggests it first, with oral vancomycin as an accepted alternative. Cost and supply usually decide, so check that your hospital can get it.",
    adult=[D("Clostridioides difficile infection, first episode or recurrence", ("Oral", ["200 mg twice a day for 10 days"])),
           D("Recurrence, extended-pulsed course", ("Oral", ["200 mg twice a day on days 1 to 5", "No dose on day 6", "Then 200 mg once every other day on days 7 to 25"]))],
    paeds=[D("Clostridioides difficile infection, 6 months and older", ("Oral, twice a day for 10 days", ["4 to under 7 kg: 80 mg a dose", "7 to under 9 kg: 120 mg a dose", "9 to under 12.5 kg: 160 mg a dose", "12.5 kg and over: 200 mg a dose"]))],
    renal=["No change is needed."],
    hepatic=["It has not been studied in liver disease. The US label expects little effect; the EU label advises care in moderate to severe disease."],
    pregnancy=["There are few data in people. Animal studies showed no harm."],
    lactation=["It is not known whether it passes into milk. Very little is absorbed."],
    moa="It binds bacterial RNA polymerase and stops RNA synthesis, which kills C. difficile. The effect lasts 6 to 10 hours after the drug has gone. It has little action on most other gut bacteria.",
    adverse={"common": ["Nausea (11%) and vomiting (7%) may occur.", "Abdominal pain (6%) may occur."],
             "serious": ["Gut bleeding was reported in 4%, against 2% with vancomycin.", "Anaemia or neutropenia can occur (about 2% each).", "Allergy with rash, breathlessness or angioedema can occur."]},
    interactions=["Ciclosporin raises its level about twofold. The US label advises no dose change.", "Digoxin, warfarin, midazolam and omeprazole are not affected."],
    contra=["Do not give it in allergy to fidaxomicin."],
    cautions=["Take care in allergy to another macrolide, because some patients reacted to both.", "It does not work for any infection outside the gut."],
    admin=["Give it with or without food.", "Stop the antibiotic that started the diarrhoea if you can.", "Shake the suspension well. Once made up, keep it in a refrigerator for up to 12 days."],
    monitor=["Follow stool frequency, fluid balance, white cell count and creatinine."],
    refs=["r11_dificid", "r11_dificlir", "r11_cdi"], check=["Supply in India could not be confirmed. Ask your pharmacy", "Fulminant disease with ileus or shock was not covered by these trials: guidelines use high-dose oral vancomycin with IV metronidazole"])

add("ampicillin-sulbactam", "Ampicillin-sulbactam", "Aminopenicillin with a beta-lactamase inhibitor",
    [("Half-life", "About 1 h each; 5 h at CrCl 15 to 29 mL/min, 9 h at 5 to 14"), ("Protein binding", "Ampicillin 28%, sulbactam 38%"), ("CSF", "Both enter when the meninges are inflamed"), ("Excretion", "75 to 85% unchanged in urine within 8 h")], [],
    summary="Ampicillin-sulbactam covers streptococci, enterococcus, sensitive staphylococci, many gut Gram-negatives and anaerobes. Its special use is Acinetobacter: sulbactam itself kills it, but only at doses well above the label. For a resistant strain it is given with a second active drug. In meningitis the evidence is only case reports, so involve microbiology.",
    adult=[D("Skin, abdominal or gynaecological infection", ("IV or IM", ["1.5 to 3 g of the combination every 6 hours", "No more than 4 g of sulbactam a day, which is 12 g of the combination"])),
           D("Carbapenem-resistant Acinetobacter (off-label high dose, with a second drug)", ("IV", ["9 g of the combination every 8 hours, each over 4 hours", "Or 27 g over 24 hours as a continuous infusion", "Mild infection with a sensitive strain: 3 g every 4 hours"]))],
    paeds=[D("Skin infection, 1 year and older", ("IV", ["300 mg/kg a day of the combination, divided every 6 hours, up to 12 g a day", "40 kg and over: use the adult dose"]))],
    paeds_note="The label covers skin infection only, for no more than 14 days as a routine. IM use is not established.",
    renal=["These are label doses. There is no agreed adjustment for the high-dose regimen.", "CrCl 30 mL/min or more: 1.5 to 3 g every 6 to 8 hours", "CrCl 15 to 29 mL/min: 1.5 to 3 g every 12 hours", "CrCl 5 to 14 mL/min: 1.5 to 3 g every 24 hours"],
    hepatic=["Follow liver tests in liver disease.", "Do not use it if it caused jaundice or liver injury before."],
    pregnancy=["Animal studies showed no harm. Use it when it is clearly needed."],
    lactation=["Small amounts pass into milk, so use it with caution."],
    moa="Ampicillin blocks bacterial cell wall synthesis. Sulbactam protects it from many beta-lactamases, and in Acinetobacter it also binds penicillin-binding proteins 1 and 3 and kills the organism itself.",
    adverse={"common": ["The IM injection hurts (16%).", "Diarrhoea (3%) and vein irritation (3%) may occur.", "Rash (under 2%) may occur."],
             "serious": ["Anaphylaxis can occur.", "Hepatitis or cholestatic jaundice can occur, rarely fatal.", "Severe skin reactions can occur.", "Clostridioides difficile colitis can follow, up to two months later.", "Seizures can occur when levels are high, mostly in kidney failure."]},
    interactions=["Probenecid raises its levels.", "Allopurinol makes an ampicillin rash more likely.", "Aminoglycosides are inactivated if mixed in the same bag or line. Give them separately."],
    contra=["Do not give it after anaphylaxis or Stevens-Johnson syndrome with any beta-lactam.", "Do not give it if it caused jaundice or liver injury before."],
    cautions=["Avoid it in infectious mononucleosis, because a rash is very likely.", "Each 3 g holds about 230 mg (10 mmol) of sodium, so the high dose gives about 90 mmol a day."],
    admin=["Inject it slowly over at least 10 to 15 minutes, or infuse it in 50 to 100 mL over 15 to 30 minutes.", "Give each 9 g high dose over 4 hours.", "In 5% glucose it lasts only 2 hours at room temperature, so use saline for long infusions."],
    monitor=["Follow kidney function, sodium, liver tests and blood count on long or high-dose courses.", "Ask the laboratory for the MIC when treating Acinetobacter."],
    refs=["r11_unasyn", "r11_idsa_amr", "r11_sulbactam", "r11_crab_csf"], check=["The high dose is above the licensed sulbactam limit of 4 g a day", "Sulbactam-durlobactam is preferred by IDSA for resistant Acinetobacter where it is sold", "Read the high-dose figures again in the current IDSA guidance before use"])

DRUGS = [M(i, m["name"], m["cls"], list(m["topics"]), [PAGES[i]["moa"]], m["pk"], ["see IND"], _dosing(PAGES[i]), PAGES[i]["contra"], PAGES[i]["interactions"],
           PAGES[i]["adverse"]["common"] + PAGES[i]["adverse"]["serious"], PAGES[i]["monitor"], PAGES[i]["cautions"], PAGES[i]["refs"]) for i, m in META.items()]
IND = {
"fidaxomicin": [(INF, [("Clostridioides difficile infection", None)])],
"ampicillin-sulbactam": [(INF, [("Skin, abdominal and gynaecological infection", None), ("Acinetobacter infection", "high dose, off-label, with a second drug")]), (NEURO, [("Acinetobacter meningitis or ventriculitis", "case reports only")])],
}
ALERTS = {
"ampicillin-sulbactam": [("dose_unit", "3 g means ampicillin 2 g with sulbactam 1 g. Write the total and say it is the combination.")],
}
TERMS = {"fidaxomicin": ["fidaxomicin"], "ampicillin-sulbactam": ["ampicillin-sulbactam"]}
FAMILIES = []   # placed by regroup.py
