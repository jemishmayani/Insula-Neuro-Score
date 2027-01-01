# -*- coding: utf-8 -*-
"""Marketed strengths and usual dilutions offered in the dose calculator's strength list (v0.38).

These only turn a dose already on the page into a volume; they never change a dose. The user picks the line that matches
the label in hand, and "Other" lets any strength be typed. Compiled from standard product presentations (Indian products
first, then UK and US) and from the strengths printed on the drug pages. PENDING PHARMACIST REVIEW: brands differ.

One line per strength:  <flag><name>: <amount> <unit> in <mL>
  !  must be diluted first: gives the volume to draw up, never a pump rate
  =  for bolus doses: gives a volume, but no pump rate
  ~  a usual dilution, for infusions
  o  oral liquid: used only for oral doses
  none: ordinary injection or ready-to-use bag
"made up to" means the final volume, so powder displacement does not matter."""
import re

S = {
"aciclovir": "Vial 250 mg made up to 10 mL: 250 mg in 10|Vial 500 mg made up to 20 mL: 500 mg in 20|~Bag, 500 mg in 100 mL: 500 mg in 100",
"adenosine": "Ampoule 6 mg/2 mL: 6 mg in 2",
"adrenaline": "=Ampoule 1 mg/mL (1:1000): 1 mg in 1|=Syringe 1 mg/10 mL (1:10,000): 1 mg in 10|~Syringe pump, 1 mg in 50 mL: 1 mg in 50|~Syringe pump, 4 mg in 50 mL: 4 mg in 50|~Bag, 1 mg in 100 mL: 1 mg in 100",
"alfentanil": "Ampoule 500 micrograms/mL: 500 micrograms in 1",
"albumin": "4.5%: 4.5 g in 100|5%: 5 g in 100|20%: 20 g in 100|25%: 25 g in 100",
"alteplase": "Made up to 1 mg/mL: 50 mg in 50",
"amikacin": "Vial 100 mg/2 mL: 100 mg in 2|Vial 250 mg/2 mL: 250 mg in 2|Vial 500 mg/2 mL: 500 mg in 2",
"aminolevulinic-acid": "oVial 1.5 g made up with 50 mL: 1500 mg in 50",
"amiodarone": "=Ampoule 150 mg/3 mL: 150 mg in 3|~Syringe pump, 300 mg in 50 mL: 300 mg in 50|~Bag, 900 mg in 500 mL: 900 mg in 500",
"amphotericin-b-liposomal": "!Vial 50 mg made up to 4 mg/mL: 50 mg in 12.5|~Diluted to 2 mg/mL: 100 mg in 50",
"ampicillin": "Vial 500 mg made up to 5 mL: 500 mg in 5|Vial 1 g made up to 10 mL: 1000 mg in 10",
"dalteparin": "=Syringe 2500 units/0.2 mL: 2500 units in 0.2|=Syringe 5000 units/0.2 mL: 5000 units in 0.2|=Vial 25000 units/mL: 25000 units in 1",
"insulin-glargine": "=Vial or pen 100 units/mL: 100 units in 1",
"nalbuphine": "=Ampoule 10 mg/mL: 10 mg in 1|=Ampoule 20 mg/mL: 20 mg in 1",
"tobramycin": "!Vial 80 mg/2 mL: 80 mg in 2",
"aminocaproic-acid": "!Vial 250 mg/mL: 250 mg in 1",
"factor-viia": "=Made up to 1 mg/mL: 1 mg in 1",
"levocarnitine": "=Vial 1 g/5 mL: 1000 mg in 5",
"moxifloxacin": "Bag 400 mg/250 mL: 400 mg in 250",
"fondaparinux": "=Syringe 2.5 mg/0.5 mL: 2.5 mg in 0.5|=Syringe 5 mg/0.4 mL: 5 mg in 0.4|=Syringe 7.5 mg/0.6 mL: 7.5 mg in 0.6|=Syringe 10 mg/0.8 mL: 10 mg in 0.8",
"rufinamide": "oSuspension 40 mg/mL: 40 mg in 1",
"nitrofurantoin": "oSuspension 25 mg/5 mL: 25 mg in 5",
"ciclosporin": "oSolution 100 mg/mL: 100 mg in 1",
"carboplatin": "!Vial 150 mg/15 mL: 150 mg in 15|!Vial 450 mg/45 mL: 450 mg in 45",
"ampicillin-sulbactam": "!Vial 1.5 g made up to 4 mL: 1500 mg in 4|!Vial 3 g made up to 8 mL: 3000 mg in 8",
"argatroban": "!Vial 250 mg/2.5 mL: 250 mg in 2.5|~Bag, 1 mg/mL: 250 mg in 250",
"artesunate": "IV, vial 60 mg made up to 6 mL: 60 mg in 6|IM, vial 60 mg made up to 3 mL: 60 mg in 3",
"atracurium": "=Ampoule 25 mg/2.5 mL: 25 mg in 2.5|~Diluted to 1 mg/mL: 50 mg in 50",
"atropine": "Ampoule 0.6 mg/mL: 0.6 mg in 1|Syringe 1 mg/10 mL: 1 mg in 10",
"azithromycin": "oSuspension 100 mg/5 mL: 100 mg in 5|oSuspension 200 mg/5 mL: 200 mg in 5",
"baclofen": "oLiquid 5 mg/5 mL: 5 mg in 5",
"benzylpenicillin": "Vial 1,000,000 units made up to 10 mL: 1000000 units in 10|~Bag, 5,000,000 units in 100 mL: 5000000 units in 100",
"bevacizumab": "!Vial 100 mg/4 mL: 100 mg in 4",
"bivalirudin": "Made up and diluted to 5 mg/mL: 250 mg in 50",
"brivaracetam": "Vial 50 mg/5 mL: 50 mg in 5|oLiquid 10 mg/mL: 10 mg in 1",
"bupivacaine": "0.25% (2.5 mg/mL): 2.5 mg in 1|0.5% (5 mg/mL): 5 mg in 1|0.75% (7.5 mg/mL): 7.5 mg in 1",
"calcium-gluconate": "10%, ampoule 1 g/10 mL: 1 g in 10",
"calcium-chloride": "10%, ampoule 1 g/10 mL: 1000 mg in 10",
"acetylcysteine": "!Ampoule 20%, 2 g/10 mL: 2000 mg in 10|!Ampoule 1 g/5 mL: 1000 mg in 5",
"quinine": "!Ampoule 600 mg/2 mL (salt): 600 mg in 2",
"cangrelor": "Bag, 50 mg in 250 mL: 50 mg in 250",
"cannabidiol": "oLiquid 100 mg/mL: 100 mg in 1",
"carbamazepine": "oSuspension 100 mg/5 mL: 100 mg in 5",
"caspofungin": "!Vial 50 mg made up to 10 mL: 50 mg in 10",
"cefazolin": "Vial 1 g made up to 10 mL: 1000 mg in 10",
"cefepime": "Vial 1 g made up to 10 mL: 1000 mg in 10",
"cefotaxime": "Vial 1 g made up to 10 mL: 1000 mg in 10",
"ceftazidime": "Vial 1 g made up to 10 mL: 1000 mg in 10",
"ceftriaxone": "Vial 1 g made up to 10 mL: 1000 mg in 10|~Bag, 2 g in 100 mL: 2000 mg in 100",
"cefuroxime": "Vial 1.5 g made up to 15 mL: 1500 mg in 15",
"chloramphenicol": "Vial 1 g made up to 10 mL: 1000 mg in 10",
"ciprofloxacin": "Bag 200 mg/100 mL: 200 mg in 100",
"cisatracurium": "Ampoule 10 mg/5 mL: 10 mg in 5",
"clindamycin": "!Ampoule 300 mg/2 mL: 300 mg in 2|~Bag, 600 mg in 50 mL: 600 mg in 50",
"clobazam": "oSuspension 2.5 mg/mL: 2.5 mg in 1|oSuspension 5 mg/5 mL: 5 mg in 5",
"clonazepam": "oLiquid 0.5 mg/5 mL: 0.5 mg in 5|oLiquid 2 mg/5 mL: 2 mg in 5",
"cloxacillin": "Vial 500 mg made up to 10 mL: 500 mg in 10",
"colistin": "!Vial 1,000,000 IU made up to 10 mL: 1000000 IU in 10|~Bag, 1,000,000 IU in 50 mL: 1000000 IU in 50",
"corticotropin": "Gel 80 units/mL: 80 units in 1",
"cyclophosphamide": "Made up to 20 mg/mL: 500 mg in 25",
"cyproheptadine": "oSyrup 2 mg/5 mL: 2 mg in 5",
"dantrolene": "Vial 20 mg with 60 mL water: 20 mg in 60",
"daptomycin": "Vial 500 mg made up to 10 mL: 500 mg in 10",
"deflazacort": "oSuspension 6 mg/5 mL: 6 mg in 5",
"desmopressin": "Ampoule 4 micrograms/mL: 4 micrograms in 1",
"dexamethasone": "Vial 8 mg/2 mL (4 mg/mL): 8 mg in 2",
"dexmedetomidine": "!Ampoule 100 micrograms/mL: 100 micrograms in 1|~Diluted to 4 micrograms/mL: 200 micrograms in 50|~Diluted to 8 micrograms/mL: 400 micrograms in 50",
"diazepam": "Ampoule 10 mg/2 mL: 10 mg in 2|Rectal solution 5 mg/2.5 mL: 5 mg in 2.5",
"digoxin": "Ampoule 500 micrograms/2 mL: 500 micrograms in 2|oLiquid 50 micrograms/mL: 50 micrograms in 1",
"diltiazem": "Vial 25 mg/5 mL: 25 mg in 5",
"dobutamine": "~Syringe pump, 250 mg in 50 mL: 250 mg in 50|~Bag, 250 mg in 250 mL: 250 mg in 250",
"dopamine": "~Syringe pump, 200 mg in 50 mL: 200 mg in 50|~Bag, 200 mg in 250 mL: 200 mg in 250|~Bag, 400 mg in 250 mL: 400 mg in 250",
"doxycycline": "~Bag, 100 mg in 100 mL: 100 mg in 100",
"droperidol": "Ampoule 2.5 mg/mL: 2.5 mg in 1",
"efgartigimod": "!Vial 400 mg/20 mL: 400 mg in 20",
"enoxaparin": "Prefilled syringe 100 mg/mL (40 mg/0.4 mL, 60 mg/0.6 mL): 40 mg in 0.4",
"eptifibatide": "Bolus vial 2 mg/mL: 20 mg in 10|~Infusion vial 75 mg/100 mL: 75 mg in 100",
"ertapenem": "!Vial 1 g made up to 10 mL: 1000 mg in 10",
"erythromycin": "~Diluted to 5 mg/mL: 500 mg in 100",
"esmolol": "Vial 100 mg/10 mL (10 mg/mL): 100 mg in 10|Bag 2 g/100 mL (20 mg/mL): 2000 mg in 100",
"ethosuximide": "oSyrup 250 mg/5 mL: 250 mg in 5",
"etomidate": "Ampoule 20 mg/10 mL: 20 mg in 10",
"famotidine": "!Vial 20 mg/2 mL: 20 mg in 2",
"fentanyl": "Ampoule 100 micrograms/2 mL: 100 micrograms in 2|~Diluted to 10 micrograms/mL: 500 micrograms in 50",
"fibrinogen-concentrate": "Vial 1 g made up to 50 mL: 1000 mg in 50",
"flucloxacillin": "Vial 1 g made up to 20 mL: 1000 mg in 20",
"fluconazole": "Bag 200 mg/100 mL: 200 mg in 100|oSuspension 50 mg/5 mL: 50 mg in 5",
"flumazenil": "Ampoule 0.5 mg/5 mL: 0.5 mg in 5",
"foscarnet": "Bottle 24 mg/mL: 6000 mg in 250|~Diluted to 12 mg/mL: 3000 mg in 250",
"fosphenytoin": "!Vial 50 mg PE/mL: 50 mg in 1",
"furosemide": "Ampoule 20 mg/2 mL: 20 mg in 2",
"gabapentin": "oLiquid 250 mg/5 mL: 250 mg in 5",
"ganciclovir": "!Vial 500 mg made up to 10 mL: 500 mg in 10|~Bag, 500 mg in 100 mL: 500 mg in 100",
"gentamicin": "Ampoule 80 mg/2 mL: 80 mg in 2|Children's vial 20 mg/2 mL: 20 mg in 2",
"glucose-iv": "5%: 5 g in 100|10%: 10 g in 100|25%: 25 g in 100|50%: 50 g in 100",
"glycopyrrolate": "Ampoule 0.2 mg/mL: 0.2 mg in 1|oLiquid 1 mg/5 mL: 1 mg in 5",
"granisetron": "Ampoule 1 mg/mL: 1 mg in 1",
"haloperidol": "oLiquid 2 mg/mL: 2 mg in 1",
"heparin": "=Vial 1000 units/mL: 5000 units in 5|=Vial 5000 units/mL: 25000 units in 5|~Bag, 25,000 units in 500 mL: 25000 units in 500|~Bag, 25,000 units in 250 mL: 25000 units in 250|~Syringe pump, 25,000 units in 50 mL: 25000 units in 50",
"hydralazine": "Ampoule 20 mg/mL: 20 mg in 1",
"hydrocortisone": "Vial 100 mg/2 mL: 100 mg in 2",
"hydroxocobalamin": "Vial 5 g made up with 200 mL: 5000 mg in 200",
"hypertonic-saline": "3%: 3 g in 100|5%: 5 g in 100|7.5%: 7.5 g in 100|20%: 20 g in 100|23.4%: 23.4 g in 100",
"ibuprofen": "!Vial 100 mg/mL: 400 mg in 4|~Diluted to 4 mg/mL: 400 mg in 100|oSuspension 100 mg/5 mL: 100 mg in 5",
"indocyanine-green": "Vial 25 mg made up to 5 mL: 25 mg in 5|Vial 25 mg made up to 10 mL: 25 mg in 10",
"insulin-regular": "~Syringe pump, 50 units in 50 mL (1 unit/mL): 50 units in 50|~Bag, 100 units in 100 mL (1 unit/mL): 100 units in 100",
"isoniazid": "oSyrup 50 mg/5 mL: 50 mg in 5|oSyrup 100 mg/5 mL: 100 mg in 5",
"ivig": "5%: 5 g in 100|10%: 10 g in 100",
"ketamine": "=Vial 10 mg/mL: 10 mg in 1|=Vial 50 mg/mL: 50 mg in 1|=Vial 100 mg/mL: 100 mg in 1|~Diluted to 1 mg/mL: 50 mg in 50",
"labetalol": "=Ampoule 5 mg/mL (20 mg/4 mL): 20 mg in 4|~Diluted to 1 mg/mL: 200 mg in 200",
"lacosamide": "Vial 200 mg/20 mL: 200 mg in 20|oSyrup 10 mg/mL: 10 mg in 1",
"lecanemab": "!Vial 500 mg/5 mL: 500 mg in 5",
"levetiracetam": "!Vial 500 mg/5 mL: 500 mg in 5|oSyrup 100 mg/mL: 100 mg in 1",
"levobupivacaine": "0.25% (2.5 mg/mL): 2.5 mg in 1|0.5% (5 mg/mL): 5 mg in 1|0.75% (7.5 mg/mL): 7.5 mg in 1",
"levofloxacin": "Bag 500 mg/100 mL: 500 mg in 100",
"levosimendan": "~Diluted, 12.5 mg in 500 mL: 12.5 mg in 500|~Diluted, 25 mg in 500 mL: 25 mg in 500",
"lidocaine": "1% (10 mg/mL): 10 mg in 1|2% (20 mg/mL): 20 mg in 1|0.5% (5 mg/mL): 5 mg in 1",
"linezolid": "Bag 600 mg/300 mL: 600 mg in 300|oSuspension 100 mg/5 mL: 100 mg in 5",
"lipid-emulsion": "20%: 20 g in 100",
"lorazepam": "Ampoule 2 mg/mL: 2 mg in 1|Ampoule 4 mg/mL: 4 mg in 1",
"mannitol": "10%: 10 g in 100|20%: 20 g in 100|25%: 25 g in 100",
"meropenem": "Vial 1 g made up to 20 mL: 1000 mg in 20|~Bag, 1 g in 100 mL: 1000 mg in 100",
"methotrexate": "!Vial 25 mg/mL: 500 mg in 20|!Vial 100 mg/mL: 1000 mg in 10",
"methylene-blue": "0.5%, ampoule 50 mg/10 mL: 50 mg in 10|1%, ampoule 100 mg/10 mL: 100 mg in 10",
"methylprednisolone": "!Vial 500 mg/8 mL (62.5 mg/mL): 500 mg in 8|~Bag, 1 g in 100 mL: 1000 mg in 100",
"metoclopramide": "Ampoule 10 mg/2 mL: 10 mg in 2|oSyrup 5 mg/5 mL: 5 mg in 5",
"metronidazole": "Bag 500 mg/100 mL: 500 mg in 100",
"midazolam": "Vial 1 mg/mL: 5 mg in 5|=Ampoule 5 mg/mL: 5 mg in 1|~Diluted to 1 mg/mL: 50 mg in 50",
"milrinone": "!Vial 10 mg/10 mL: 10 mg in 10|~Diluted to 200 micrograms/mL: 10 mg in 50",
"morphine": "=Ampoule 10 mg/mL: 10 mg in 1|=Ampoule 15 mg/mL: 15 mg in 1|~Diluted to 1 mg/mL: 50 mg in 50",
"mycophenolate-mofetil": "oSuspension 1 g/5 mL: 1000 mg in 5",
"naloxone": "=Ampoule 0.4 mg/mL: 0.4 mg in 1|~Bag, 2 mg in 500 mL: 2 mg in 500",
"naproxen": "oSuspension 125 mg/5 mL: 125 mg in 5",
"neostigmine": "Ampoule 0.5 mg/mL: 0.5 mg in 1|Ampoule 2.5 mg/mL: 2.5 mg in 1",
"nicardipine": "!Ampoule 25 mg/10 mL: 25 mg in 10|~Diluted to 0.1 mg/mL: 25 mg in 250",
"noradrenaline": "~Syringe pump, 4 mg base in 50 mL: 4 mg in 50|~Syringe pump, 8 mg base in 50 mL: 8 mg in 50|~Bag, 4 mg base in 250 mL: 4 mg in 250|~Bag, 4 mg base in 1000 mL: 4 mg in 1000",
"ondansetron": "Ampoule 4 mg/2 mL: 4 mg in 2",
"onabotulinumtoxina": "100 units made up to 2 mL: 100 units in 2|100 units made up to 4 mL: 100 units in 4|100 units made up to 10 mL: 100 units in 10",
"oxcarbazepine": "oSuspension 300 mg/5 mL: 300 mg in 5",
"palonosetron": "Vial 250 micrograms/5 mL: 250 micrograms in 5",
"pancuronium": "Ampoule 4 mg/2 mL: 4 mg in 2|Vial 1 mg/mL: 1 mg in 1",
"paracetamol": "Bottle 1 g/100 mL: 1000 mg in 100|oSuspension 120 mg/5 mL: 120 mg in 5|oSuspension 125 mg/5 mL: 125 mg in 5|oSuspension 250 mg/5 mL: 250 mg in 5",
"pcc": "Vial 500 units made up to 20 mL: 500 units in 20",
"pentobarbital": "Vial 50 mg/mL: 1000 mg in 20",
"pethidine": "Ampoule 50 mg/mL: 50 mg in 1",
"phenobarbital": "!Ampoule 200 mg/mL: 200 mg in 1|oSyrup 15 mg/5 mL: 15 mg in 5|oSyrup 20 mg/5 mL: 20 mg in 5",
"phentolamine": "Diluted, 10 mg in 10 mL: 10 mg in 10",
"phenylephrine": "~Bag, 10 mg in 100 mL: 10 mg in 100|~Bag, 10 mg in 500 mL: 10 mg in 500",
"phenytoin": "Ampoule 50 mg/mL (100 mg/2 mL): 100 mg in 2|~Diluted to 5 mg/mL: 500 mg in 100|oSuspension 30 mg/5 mL: 30 mg in 5|oSuspension 125 mg/5 mL: 125 mg in 5",
"phosphate": "!Potassium phosphate vial, 3 mmol phosphate/mL: 3 mmol in 1|Phosphate infusion, 50 mmol in 500 mL: 50 mmol in 500",
"polymyxin-b": "!Vial 500,000 units made up to 10 mL: 500000 units in 10|~Bag, 500,000 units in 500 mL: 500000 units in 500",
"potassium-chloride": "!Ampoule 15%, 20 mmol/10 mL (add to a bag, never give neat): 20 mmol in 10|~Bag, 20 mmol in 100 mL (central line): 20 mmol in 100",
"pralidoxime": "Vial 500 mg/20 mL: 500 mg in 20|Vial 1 g made up to 20 mL: 1000 mg in 20|~Bag, 1 g in 100 mL: 1000 mg in 100",
"prednisolone": "oSyrup 5 mg/5 mL: 5 mg in 5|oSyrup 15 mg/5 mL: 15 mg in 5",
"pregabalin": "oLiquid 20 mg/mL: 20 mg in 1",
"prochlorperazine": "Ampoule 12.5 mg/mL: 12.5 mg in 1|Vial 5 mg/mL: 5 mg in 1|oSyrup 5 mg/5 mL: 5 mg in 5",
"propofol": "1% (10 mg/mL): 200 mg in 20|2% (20 mg/mL): 1000 mg in 50",
"propranolol": "oLiquid 20 mg/5 mL: 20 mg in 5",
"pyridoxine": "Vial 100 mg/mL: 100 mg in 1",
"rabies-immunoglobulin": "Human, 150 IU/mL: 150 IU in 1|Human or equine, 300 IU/mL: 300 IU in 1|Equine, 200 IU/mL: 200 IU in 1",
"remifentanil": "~Diluted to 20 micrograms/mL: 1000 micrograms in 50|~Diluted to 50 micrograms/mL: 2000 micrograms in 40",
"rifampicin": "oSyrup 100 mg/5 mL: 100 mg in 5",
"risdiplam": "oSolution 0.75 mg/mL: 0.75 mg in 1",
"rituximab": "!Vial 10 mg/mL: 500 mg in 50",
"rocuronium": "=Vial 50 mg/5 mL: 50 mg in 5|~Diluted to 1 mg/mL: 50 mg in 50",
"sodium-bicarbonate": "7.5%, 0.9 mmol/mL: 0.9 mmol in 1|8.4%, 1 mmol/mL: 1 mmol in 1|4.2%, 0.5 mmol/mL: 0.5 mmol in 1",
"sodium-nitroprusside": "~Syringe pump, 50 mg in 50 mL: 50 mg in 50|~Bag, 50 mg in 250 mL: 50 mg in 250",
"sufentanil": "Ampoule 50 micrograms/mL: 250 micrograms in 5",
"sugammadex": "Vial 200 mg/2 mL: 200 mg in 2",
"suxamethonium": "Vial 50 mg/mL: 500 mg in 10|Vial 20 mg/mL: 200 mg in 10",
"tenecteplase": "Made up to 5 mg/mL: 50 mg in 10",
"tetanus-immunoglobulin": "Vial 250 units/mL: 250 units in 1",
"thiopental": "2.5%, 500 mg made up to 20 mL: 500 mg in 20|2%, 500 mg made up to 25 mL: 500 mg in 25",
"tirofiban": "Infusion 5 mg/100 mL: 5 mg in 100",
"tocilizumab": "!Vial 20 mg/mL: 400 mg in 20",
"tramadol": "Ampoule 100 mg/2 mL: 100 mg in 2",
"tranexamic-acid": "Ampoule 500 mg/5 mL: 500 mg in 5",
"valproate": "Vial 100 mg/mL: 500 mg in 5|oSyrup 200 mg/5 mL: 200 mg in 5|oSyrup 250 mg/5 mL: 250 mg in 5",
"vancomycin": "!Vial 500 mg made up to 10 mL: 500 mg in 10|~Diluted to 5 mg/mL: 500 mg in 100",
"vecuronium": "Vial 1 mg/mL: 10 mg in 10",
"vincristine": "!Vial 1 mg/mL: 1 mg in 1",
"voriconazole": "!Vial 200 mg made up to 20 mL: 200 mg in 20|~Diluted to 2 mg/mL: 200 mg in 100|oSuspension 200 mg/5 mL: 200 mg in 5",
"zonisamide": "oSuspension 100 mg/5 mL: 100 mg in 5",
}
# Tablets, capsules or blood components: a strength per mL has no use, so the box is not shown.
NO_LIQUID = """candesartan cladribine ethambutol everolimus lomustine metyrapone penicillamine primidone pyrazinamide temozolomide praziquantel
pyrimethamine azathioprine tacrolimus levothyroxine acetazolamide flucytosine lamotrigine topiramate minocycline primaquine sulfadiazine hydrochlorothiazide sulfadoxine-pyrimethamine""".split()


def parse():
    out = {}
    for i, t in S.items():
        rows = []
        for x in t.split("|"):
            f = x[0] if x[0] in "!~=" or (x[0] == "o" and x[1].isupper()) else ""
            m = re.fullmatch(r"(.+): ([\d.]+) (mg|micrograms|g|units|IU|mmol) in ([\d.]+)", x[len(f):])
            if not m: raise SystemExit(f"strengths: cannot read '{x}' ({i})")
            rows.append({"t": m[1], "a": float(m[2]) if "." in m[2] else int(m[2]), "u": m[3], "v": float(m[4]) if "." in m[4] else int(m[4]), "f": f})
        out[i] = rows
    return out


def check(rows, i):
    """The name and the numbers behind it must say the same thing."""
    P = []; K = {"mg": 1, "g": 1000, "micrograms": 0.001}
    for r in rows:
        c = r["a"] * K.get(r["u"], 1) / r["v"]; t = r["t"].replace(",", ""); seen = 0
        for a, u, v in re.findall(r"([\d.]+) (mg|micrograms|g|units?|IU|mmol)(?: base| phosphate| PE)?(?:/| in | made up to | made up with | with )([\d.]*) ?mL", t):
            if u == "unit": u = "units"
            seen += 1
            if abs(float(a) * K.get(u, 1) / float(v or 1) - c) > c * 1e-6: P.append(f"{i}: '{r['t']}' does not match {r['a']} {r['u']} in {r['v']} mL")
        for a in re.findall(r"([\d.]+)%", t):
            seen += 1
            if r["u"] != "mmol" and abs(float(a) * 10 - c) > 1e-6: P.append(f"{i}: '{r['t']}' percentage does not match")
        if not seen: P.append(f"{i}: '{r['t']}' states no strength")
    return P
