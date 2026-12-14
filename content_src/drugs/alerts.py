# -*- coding: utf-8 -*-
"""Safety alerts per drug. Shown in the app as small tappable indicators that open the full text (never as banners).
Types: high_alert (ISMP high-alert medication), lasa (look-alike / sound-alike name), route (wrong-route danger),
boxed (boxed or major regulatory warning), pregnancy (teratogen or pregnancy programme), dose_unit (unit confusion).
Sources: ismp_high, ismp_lasa, ismp_txa and the product information (pi)."""

TYPES = {"high_alert", "lasa", "route", "boxed", "pregnancy", "dose_unit"}

ALERTS = {
"hypertonic-saline": [("high_alert", "Concentrated sodium chloride (above 0.9%) is an ISMP high-alert medicine. Store it separately, label the concentration clearly, and double-check the strength (3%, 7.5%, 20%, 23.4%) before giving.")],
"midazolam": [("high_alert", "IV sedation agents such as midazolam are ISMP high-alert medicines. Vials come as 1 mg/mL and 5 mg/mL: check the strength before drawing up."),
              ("boxed", "Respiratory depression and arrest, especially with opioids or in older patients. Give only where breathing can be monitored and supported.")],
"lorazepam": [("high_alert", "IV sedation agents including lorazepam are ISMP high-alert medicines."),
              ("boxed", "With opioids: profound sedation, respiratory depression, coma and death. Monitor breathing.")],
"diazepam": [("boxed", "With opioids: profound sedation, respiratory depression, coma and death. Monitor breathing.")],
"propofol": [("high_alert", "IV anaesthetic agents such as propofol are ISMP high-alert medicines. Give only where the airway and ventilation can be managed.")],
"alteplase": [("high_alert", "Thrombolytics are ISMP high-alert medicines. Confirm the drug, the measured weight and the dose with a second person."),
              ("lasa", "Activase (alteplase) and TNKase (tenecteplase) have been confused; their doses differ. Alteplase is also sold as a low-dose catheter-clearance product (Cathflo): do not substitute.")],
"tenecteplase": [("high_alert", "Thrombolytics are ISMP high-alert medicines. Confirm the drug, weight and dose with a second person."),
                 ("lasa", "TNKase and Activase have been confused. The stroke dose (0.25 mg/kg, maximum 25 mg) is lower than the heart-attack dose.")],
"levetiracetam": [("lasa", "levETIRAcetam can be confused with levOCARNitine and levoFLOXacin (ISMP). Use Tall Man lettering and check the indication.")],
"fosphenytoin": [("lasa", "Cerebyx (fosphenytoin) can be confused with Celebrex (celecoxib) and Celexa (citalopram)."),
                 ("dose_unit", "Prescribe and give in mg PE (phenytoin sodium equivalents). Mix-ups between mg and mg PE have caused fatal overdoses."),
                 ("boxed", "Cardiovascular risk with rapid infusion: hypotension and arrhythmias. Do not exceed 150 mg PE/min in adults; monitor ECG and blood pressure.")],
"phenytoin": [("boxed", "Cardiovascular risk with rapid IV infusion: hypotension and arrhythmias. Do not exceed 50 mg/min in adults (1–3 mg/kg/min or 50 mg/min in children); monitor ECG and blood pressure.")],
"nimodipine": [("route", "Never give nimodipine capsule contents intravenously: this has caused cardiac arrest and death. Use oral (enteral) syringes only."),
               ("lasa", "niMODipine can be confused with NIFEdipine and niCARdipine (ISMP).")],
"nicardipine": [("lasa", "niCARdipine can be confused with NIFEdipine and niMODipine (ISMP).")],
"dexamethasone": [("lasa", "dexAMETHasone can be confused with dexmedeTOMIDine (ISMP). Check the drug and the route.")],
"tranexamic-acid": [("route", "Tranexamic acid given intrathecally by mistake (vial mix-ups with spinal anaesthetics) causes seizures, arrhythmia and death. IV or oral only; store away from neuraxial drugs (ISMP).")],
"valproate": [("pregnancy", "Valproate causes birth defects and developmental disorders. A pregnancy prevention programme applies to girls and women who could become pregnant."),
              ("boxed", "Hepatotoxicity (highest risk under 2 years and with mitochondrial disease, such as POLG mutations) and pancreatitis.")],
"labetalol": [("high_alert", "IV adrenergic antagonists such as labetalol are ISMP high-alert medicines.")],
"andexanet": [("boxed", "Thromboembolic events, ischaemic events, cardiac arrest and sudden death. Restart anticoagulation as soon as it is safe.")],
"pcc": [("boxed", "Arterial and venous thromboembolic complications. Weigh the bleeding risk against the thrombotic risk.")],
"ivig": [("boxed", "Thrombosis, and kidney dysfunction or failure (higher with sucrose-containing products). Hydrate, give at the slowest practical rate and check kidney function.")],
"protamine": [("boxed", "Severe hypotension, cardiovascular collapse, pulmonary oedema and pulmonary hypertension. Give slowly; higher risk with fish allergy, prior protamine or protamine insulin, and vasectomy.")],
"vitamin-k": [("boxed", "Severe, sometimes fatal reactions, including anaphylaxis, with IV use. Give IV slowly and only when another route is not suitable.")],
"desmopressin": [("boxed", "Hyponatraemia, which can cause seizures, coma and death. Restrict fluids and check sodium.")],
"pentobarbital": [("high_alert", "Anaesthetic-dose barbiturates need continuous monitoring and airway control; hypotension is common.")],
}
