# -*- coding: utf-8 -*-
"""Weight-based dose helpers for drugs whose pages come from the monograph batches (v0.32).
Doses are the ones on each drug's own page and its cited product information; the helper only multiplies by weight.
Strengths vary between makers for some drugs, so every rule names the strength it uses and the page tells the user
to check their vial. build_drugs.py merges CALC into the drugs and schema.py checks every rule.
Children's rules without a maximum stop at 50 kg (maxKg) and point to the adult dose, the weight at which product
information such as lacosamide's and paracetamol's switches to adult dosing."""


def R(label, kind, group, **k):
    d = {"label": label, "kind": kind, "group": group}; d.update(k); return d


CALC = {
    "rocuronium": [
        R("Intubation 0.6 mg/kg; rapid sequence intubation 1.2 mg/kg", "dose", "adult", perKg=[0.6, 1.2], unit="mg", conc=10, concLabel="10 mg/mL"),
        R("Children under 50 kg: intubation 0.6 mg/kg (rapid sequence not recommended by the label)", "dose", "paediatric", perKg=0.6, unit="mg", conc=10, concLabel="10 mg/mL", maxKg=50),
    ],
    "suxamethonium": [
        R("Rapid sequence intubation: 1 mg/kg IV", "dose", "adult", perKg=1, unit="mg", conc=50, concLabel="50 mg/mL (100 mg in 2 mL; some vials are 20 mg/mL)"),
        R("Infants and small children: 2 mg/kg IV", "dose", "paediatric", perKg=2, unit="mg", conc=50, concLabel="50 mg/mL (100 mg in 2 mL; some vials are 20 mg/mL)", maxKg=50),
        R("Older children and adolescents under 50 kg: 1 mg/kg IV", "dose", "paediatric", perKg=1, unit="mg", conc=50, concLabel="50 mg/mL (100 mg in 2 mL; some vials are 20 mg/mL)", maxKg=50),
    ],
    "ketamine": [
        R("Induction or rapid sequence intubation: 1–2 mg/kg IV (lower in severe shock; label range 1–4.5 mg/kg)", "dose", "adult", perKg=[1, 2], unit="mg", conc=50, concLabel="50 mg/mL (vials also come as 10 mg/mL)"),
        R("Children under 50 kg, procedural sedation: 1.5–2 mg/kg IV over 30–60 seconds (ACEP)", "dose", "paediatric", perKg=[1.5, 2], unit="mg", conc=50, concLabel="50 mg/mL (vials also come as 10 mg/mL)", maxKg=50),
    ],
    "etomidate": [
        R("Induction or rapid sequence intubation: usually 0.3 mg/kg IV (range 0.2–0.6; adults and children over 10)", "dose", "both", perKg=0.3, unit="mg", conc=2, concLabel="2 mg/mL"),
    ],
    "fentanyl": [
        R("At induction for minor procedures: about 2 micrograms/kg IV", "dose", "adult", perKg=2, unit="micrograms", conc=50, concLabel="50 micrograms/mL"),
        R("Children 2 to 11 years under 50 kg, anaesthesia: 1–3 micrograms/kg IV", "dose", "paediatric", perKg=[1, 3], unit="micrograms", conc=50, concLabel="50 micrograms/mL", maxKg=50),
    ],
    "sugammadex": [
        R("Moderate block (second twitch back): 2 mg/kg, actual body weight", "dose", "both", perKg=2, unit="mg", conc=100, concLabel="100 mg/mL"),
        R("Deep block (1–2 post-tetanic counts): 4 mg/kg, actual body weight", "dose", "both", perKg=4, unit="mg", conc=100, concLabel="100 mg/mL"),
        R("Immediate reversal about 3 minutes after rocuronium 1.2 mg/kg: 16 mg/kg (adults only)", "dose", "adult", perKg=16, unit="mg", conc=100, concLabel="100 mg/mL"),
    ],
    "alfentanil": [
        R("Blunting the response to intubation, ventilated: 20–50 micrograms/kg IV", "dose", "adult", perKg=[20, 50], unit="micrograms", conc=500, concLabel="500 micrograms/mL"),
    ],
    "argatroban": [
        R("HIT, normal liver function: 2 micrograms/kg/min", "rate", "adult", perKgMin=[2, 2], conc=1, concLabel="1 mg/mL"),
        R("HIT, moderate or severe liver impairment: 0.5 micrograms/kg/min", "rate", "adult", perKgMin=[0.5, 0.5], conc=1, concLabel="1 mg/mL"),
    ],
    "diltiazem": [
        R("First bolus: 0.25 mg/kg over 2 minutes (actual body weight)", "dose", "adult", perKg=0.25, unit="mg", conc=5, concLabel="5 mg/mL"),
        R("Second bolus after 15 minutes if needed: 0.35 mg/kg over 2 minutes", "dose", "adult", perKg=0.35, unit="mg", conc=5, concLabel="5 mg/mL"),
    ],
    "methylene-blue": [
        R("Methaemoglobinaemia: 1 mg/kg IV over 5 to 30 minutes", "dose", "both", perKg=1, unit="mg", conc=5, concLabel="5 mg/mL (0.5%; 1% ampoules are 10 mg/mL)"),
    ],
    "risdiplam": [
        R("Under 2 months: 0.15 mg/kg once daily", "dose", "paediatric", perKg=0.15, unit="mg", conc=0.75, concLabel="0.75 mg/mL oral solution", max=5),
        R("2 months to under 2 years: 0.2 mg/kg once daily", "dose", "paediatric", perKg=0.2, unit="mg", conc=0.75, concLabel="0.75 mg/mL oral solution", max=5),
        R("2 years and over, under 20 kg: 0.25 mg/kg once daily (20 kg or more: 5 mg)", "dose", "paediatric", perKg=0.25, unit="mg", conc=0.75, concLabel="0.75 mg/mL oral solution", max=5),
    ],
    "cannabidiol": [
        R("Starting dose, given twice daily: 2.5 mg/kg", "dose", "both", perKg=2.5, unit="mg", conc=100, concLabel="100 mg/mL oral solution"),
        R("Lennox-Gastaut or Dravet, maintenance, given twice daily: 5–10 mg/kg", "dose", "both", perKg=[5, 10], unit="mg", conc=100, concLabel="100 mg/mL oral solution"),
        R("Tuberous sclerosis, target, given twice daily: 12.5 mg/kg", "dose", "both", perKg=12.5, unit="mg", conc=100, concLabel="100 mg/mL oral solution"),
    ],
    "eptifibatide": [
        R("Coronary use: bolus 180 micrograms/kg (label maximum 22.6 mg)", "dose", "adult", perKg=0.18, unit="mg", conc=2, concLabel="2 mg/mL", max=22.6),
        R("Coronary use: 2 micrograms/kg/min (label maximum 15 mg/h)", "hourly", "adult", perKg=0.12, unit="mg/h", conc=0.75, concLabel="0.75 mg/mL", max=15),
        R("Coronary use, CrCl under 50 mL/min: 1 microgram/kg/min (label maximum 7.5 mg/h)", "hourly", "adult", perKg=0.06, unit="mg/h", conc=0.75, concLabel="0.75 mg/mL", max=7.5),
    ],
    "bivalirudin": [
        R("Coronary intervention: bolus 0.75 mg/kg", "dose", "adult", perKg=0.75, unit="mg", conc=5, concLabel="5 mg/mL"),
        R("Coronary intervention, normal kidneys: 1.75 mg/kg/h", "hourly", "adult", perKg=1.75, unit="mg/h", conc=5, concLabel="5 mg/mL"),
    ],
    "tocilizumab": [
        R("Cytokine release syndrome, 30 kg or more: 8 mg/kg IV (maximum 800 mg)", "dose", "adult", perKg=8, unit="mg", conc=20, concLabel="20 mg/mL, then diluted", max=800),
        R("Cytokine release syndrome, children under 30 kg: 12 mg/kg IV", "dose", "paediatric", perKg=12, unit="mg", conc=20, concLabel="20 mg/mL, then diluted", maxKg=30),
        R("Giant cell arteritis: 6 mg/kg IV every 4 weeks (maximum 600 mg)", "dose", "adult", perKg=6, unit="mg", conc=20, concLabel="20 mg/mL, then diluted", max=600),
    ],
    "pancuronium": [
        R("Intubation: 0.06–0.1 mg/kg IV", "dose", "adult", perKg=[0.06, 0.1], unit="mg", conc=2, concLabel="2 mg/mL (some ampoules are 1 mg/mL)"),
        R("Top-up: 0.01 mg/kg IV, guided by train-of-four", "dose", "adult", perKg=0.01, unit="mg", conc=2, concLabel="2 mg/mL (some ampoules are 1 mg/mL)"),
    ],
    "rabies-immunoglobulin": [
        R("Human product (HRIG): up to 20 IU/kg, once", "dose", "both", perKg=20, unit="IU", conc=150, concLabel="150 IU/mL (some vials are 300 IU/mL)"),
        R("Equine product (ERIG): up to 40 IU/kg, once", "dose", "both", perKg=40, unit="IU", conc=300, concLabel="300 IU/mL (some vials are 200 IU/mL)"),
    ],
    "daptomycin": [
        R("Skin infection: 4 mg/kg once daily", "dose", "adult", perKg=4, unit="mg", conc=50, concLabel="50 mg/mL"),
        R("S. aureus bacteraemia: 6 mg/kg once daily", "dose", "adult", perKg=6, unit="mg", conc=50, concLabel="50 mg/mL"),
    ],
    "cangrelor": [
        R("Coronary intervention: bolus 30 micrograms/kg", "dose", "adult", perKg=0.03, unit="mg", conc=0.2, concLabel="0.2 mg/mL (50 mg in 250 mL)"),
        R("Coronary intervention: 4 micrograms/kg/min", "hourly", "adult", perKg=0.24, unit="mg/h", conc=0.2, concLabel="0.2 mg/mL (50 mg in 250 mL)"),
    ],
    "ceftazidime-avibactam": [
        R("2 to 17 years, normal kidneys: 62.5 mg/kg every 8 hours (maximum 2.5 g)", "dose", "paediatric", perKg=62.5, unit="mg", conc=209.1, concLabel="209 mg/mL of both drugs together (167.3 + 41.8), then diluted", max=2500),
    ],
}
