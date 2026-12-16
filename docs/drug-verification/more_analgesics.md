# Verification log: more_analgesics (prefix an_)

Sources read on 2026-12-16 (WebFetch; some pages served from the fetch tool's stored copy).

URLs
- an_apap_iv: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0f67c1bd-915b-4681-88dd-22f5154a80b3 (Baxter, Revised 5/2024)
- an_apap_iv_uk: https://www.medicines.org.uk/emc/product/15148/smpc (B. Braun, revised 18/04/2025)
- an_apap_oral: https://www.medicines.org.uk/emc/product/5164/smpc (Zentiva, revised 24/01/2025)
- an_mhra_apap: https://gov.uk/drug-safety-update/intravenous-paracetamol-perfalgan-risk-of-accidental-overdose
- an_ibu: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=42b6faf5-ef47-6a7a-e063-6394a90ac409 (Major, Rev. 08/25)
- an_ibu_iv: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684 (Caldolor, Revised 1/2026)
- an_diclo_inj: https://www.medicines.org.uk/emc/product/1043/smpc (Voltarol Ampoules, 9 Sep 2025)
- an_diclo_sr: https://www.medicines.org.uk/emc/product/2661/smpc (Dexcel SR 75, 16/04/2026)
- an_ketorolac: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8accbb78-fc64-45d5-69b0-35c23a1d2a2e (Hospira, Revised 11/2024)
- an_naproxen: https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/017581s115,018164s065,020067s064lbl.pdf (Revised 04/2021); also https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0ba19c54-74ec-4bfc-bf83-0e1ba906d719 (generic, Revised 8/2023)
- an_etoricoxib: https://www.medicines.org.uk/emc/product/10618/smpc (Organon, 19 March 2025)
- an_celecoxib: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4af52ae3-6b9d-4bc9-ad6b-c983e4c9dcc7 (Micro Labs, Revised 3/2022); PK cross-checked against repackaged Pfizer Celebrex labels setid 2aea0f50-b823-42ba-ab13-b40168bd55a2 and 14e50e10-bbe0-4a2c-983a-19bfa79bdef7
- an_prospect_spine: https://pmc.ncbi.nlm.nih.gov/articles/PMC8373453
- an_prospect_cranio: https://boris.unibe.ch/184601/1/Pain_management_after_elective_craniotomy__A.112.pdf
- an_acp_lbp: https://acep.org/siteassets/sites/acep/media/clinical-policies/low-back-pain-acp-2017.pdf and https://www.aafp.org/pubs/afp/issues/2017/0915/p407.html
- an_nice_lbp: https://www.nice.org.uk/guidance/ng59/chapter/Recommendation
- ismp_lasa (existing id): https://online.ecri.org/hubfs/ISMP/Resources/ISMP_ConfusedDrugNames.pdf ("Updated through June 2024")

## paracetamol
Dosing
- Oral 1 g, at least 4 h apart, max 4 doses / 4 g: an_apap_oral, "Two tablets every four hours as required"; "Eight tablets in 24 hours"; no more than four doses in 24 h.
- IV >=50 kg: an_apap_iv Table 1: "1000 mg" q6h, "650 mg" q4h, max single 1000 mg, "4000 mg/24 h"; "Administer the contents of the container intravenously over 15 minutes."; daily max includes all routes/products.
- IV <50 kg: an_apap_iv Table 1: "15 mg/kg" q6h, "12.5 mg/kg" q4h, "15 mg/kg (up to 750 mg)", "75 mg/kg/24 h (up to 3750 mg)". an_apap_iv_uk: ">33 kg to <=50 kg: 15 mg/kg ... maximum of 60 mg/kg per day, not exceeding 3 g".
- Risk factors max 3 g: an_apap_iv_uk: "> 50 kg with additional risk factors for hepatotoxicity | 1 g | ... | 3 g"; "The maximum daily dose must not exceed 3000 mg (see section 4.4)" (hepatocellular insufficiency, chronic alcoholism, chronic malnutrition, dehydration).
- Severe renal: an_apap_iv_uk: "The minimum interval between each administration in patients with severe renal insufficiency must be at least 6 hours." an_apap_iv: "longer dosing intervals and a reduced total daily dose of acetaminophen may be warranted."
- Spine/craniotomy regimen: an_prospect_spine: "Systemic analgesia should include paracetamol and non-steroidal anti-inflammatory drugs (NSAIDs)" "administered pre-operatively or intra-operatively and continued postoperatively." an_prospect_cranio: "we recommend paracetamol and NSAIDs/COX-2-selective inhibitors as basic analgesia after craniotomy."
PK
- Oral peak 30 min-2 h, half-life 1-4 h: an_apap_oral ("The elimination half-life varies from about 1 to 4 hours").
- IV onset 5-10 min, duration 4-6 h, half-life 2.7 h: an_apap_iv_uk ("onset of pain relief within 5 to 10 minutes after the start of administration"; "usually 4 to 6 hours"; "Plasma half-life is 2.7 hours").
- Half-life 2.4 h, protein binding 10-25%, CYP2E1/NAPQI, <5% unchanged, >90% in 24 h: an_apap_iv ("binding of acetaminophen to plasma proteins is low (ranging from 10% to 25%)"; "Less than 5% is excreted in the urine as unconjugated (free) acetaminophen"; "more than 90% of the administered dose is excreted within 24 hours").
Alerts: an_apap_iv boxed "WARNING: RISK OF MEDICATION ERRORS AND HEPATOTOXICITY"; "the dose in milligrams (mg) and milliliters (mL) is not confused". an_mhra_apap: "In most of these cases, a 10-fold overdose was reported." ismp_lasa: "acetaminophen acetaZOLAMIDE".
Guideline points: an_nice_lbp 1.2.26 "Do not offer paracetamol alone for managing low back pain." an_acp_lbp: acetaminophen for acute LBP "not found significant".

## ibuprofen
- 400 mg every 4-6 h: an_ibu "400 mg every 4 to 6 hours as necessary for relief of pain."
- RA/OA: an_ibu "1,200 mg to 3,200 mg daily (400 mg, 600 mg or 800 mg tid or qid)."
- Max: an_ibu "Do not exceed 3,200 mg total daily dose."; an_ibu_iv "Maximum daily dose is 3,200 mg."
- IV pain: an_ibu_iv "The dose is 400 mg to 800 mg intravenously every 6 hours as necessary." infusion at least 30 min; "patients must be well hydrated prior to administration".
- IV fever: an_ibu_iv "400 mg intravenously, followed by 400 mg every 4 to 6 hours or 100 mg to 200 mg every 4 hours as necessary."
- Advanced renal disease: an_ibu "treatment with Ibuprofen tablets is not recommended in these patients."
PK: an_ibu "Peak serum ibuprofen levels are generally attained one to two hours after administration."; "The serum half-life is 1.8 to 2.0 hours."; "rapidly metabolized and eliminated in the urine"; "virtually complete 24 hours after the last dose".
LBP: an_acp_lbp "If using pharmacotherapy, choose an NSAID or skeletal muscle relaxer (SMR)." an_nice_lbp 1.2.22 "Consider oral NSAIDs for managing low back pain"; 1.2.24 "lowest effective dose for the shortest possible period of time"; sciatica 1.2.20 "Be aware of the risk of harms and limited evidence of benefit".
Pregnancy 20/30 weeks: class labelling quoted from an_celecoxib section 5.11.

## diclofenac
- IM: an_diclo_inj, one 75 mg ampoule daily deep intragluteal, two in severe cases (alternate buttock); max 150 mg; "should not be given for more than two days".
- IV postoperative: an_diclo_inj, dilute, never bolus; 75 mg over 30 min-2 h, repeat after 4-6 h, max 150 mg/24 h.
- IV prevention: an_diclo_inj, 25-50 mg over 15 min-1 h after surgery, then about 5 mg/hour, up to 150 mg daily.
- Renal colic: an_diclo_inj, 75 mg IM, further ampoule after 30 minutes possible.
- Oral SR: an_diclo_sr, one tablet once or twice daily (75-150 mg); "The recommended maximum daily dose of diclofenac sodium is 150mg."
- Elderly: an_diclo_inj, lowest effective dose, frail/low body weight.
- IV contraindications: an_diclo_inj 4.3 (concomitant NSAIDs or anticoagulants incl low-dose heparin; haemorrhagic diathesis, cerebrovascular bleeding history; operations with high risk of haemorrhage; asthma; creatinine >160 umol/l; hypovolaemia/dehydration).
- CV: an_diclo_inj "Clinical trial and epidemiological data consistently point towards increased risk of arterial thrombotic events".
PK: an_diclo_inj "99.7%"; "The terminal half-life in plasma is 1-2 hours."; "About 60% of the administered dose is excreted in the urine". an_diclo_sr "Peak plasma concentrations occur about 4.5 hours after administration ... when taken with a meal"; "The half-life for the terminal elimination phase is 3 hours." CYP2C9 from an_diclo_inj 4.5 (voriconazole caution).

## ketorolac (an_ketorolac)
- Single dose: IM 60 mg (<65) / 30 mg (>=65, renal, <50 kg); IV 30 mg / 15 mg; IV bolus "no less than 15 seconds".
- Multiple dose <65: 30 mg every 6 h; "The maximum daily dose for these populations should not exceed 120 mg."
- Multiple dose >=65/<50 kg/renal: 15 mg every 6 h; max 60 mg/day; "Doses of ketorolac tromethamine injection are not to exceed 60 mg (total dose per day) in these patients."
- Duration: combined oral and injection "should not exceed 5 days"; "Oral formulation should not be given as an initial dose."; tablets max 40 mg/day.
- Contraindications: "in patients with suspected or confirmed cerebrovascular bleeding"; "CONTRAINDICATED as prophylactic analgesic before any major surgery"; "CONTRAINDICATED for intrathecal or epidural administration due to its alcohol content."; labour and delivery; "Hypovolemia should be corrected prior to the administration".
PK: onset about 30 min, max 1-2 h, duration 4-6 h; half-life 5-6 h racemate; protein binding about 99%; "largely metabolized in the liver"; about 92% in urine.
LASA: ismp_lasa "ketorolac ketamine", "Ketalar ketorolac", "ketorolac methadone", "Foradil Toradol".
Neurosurgery: an_prospect_cranio, for ketorolac the cohort CI "prevented a conclusion on the safety of ketorolac". an_prospect_spine: effect on fusion related to dose and duration; "short-term use of low-dose NSAIDs around the time of spinal fusion is well tolerated and recommended".

## naproxen
- Pain: an_naproxen "The recommended starting dose of NAPROSYN Tablets is 500 mg followed by 250 mg" (every 6-8 h per generic label 0ba19c54); total daily "1250 mg of naproxen".
- Naproxen sodium: generic 0ba19c54: 550 mg, then 550 mg every 12 h or 275 mg every 6-8 h; initial daily max 1375 mg, later 1100 mg; an_naproxen "Thereafter, the total daily dose should not exceed 1100 mg of naproxen sodium."
- RA/OA/AS: generic label 250 mg or 500 mg twice daily.
- Gout: an_naproxen "750 mg ... followed by 250 mg every 8 hours until the attack subsides".
- Renal: an_naproxen "not recommended for use in patients with moderate to severe and severe renal impairment (creatinine clearance <30 mL/min)."
- Equivalence 250 mg = 275 mg sodium: generic label.
PK: an_naproxen "peak plasma levels are attained in 2 to 4 hours"; "ranges from 12 to 17 hours"; "greater than 99% albumin-bound"; "extensively metabolized in the liver to 6-0-desmethyl naproxen"; "Approximately 95% ... excreted in the urine".

## etoricoxib (an_etoricoxib)
- OA: "The recommended dose is 30 mg once daily."; "should not exceed 60 mg daily."
- RA/AS: "The recommended dose is 60 mg once daily."; "should not exceed 90 mg daily."
- Gout: "The recommended dose is 120 mg once daily."; "limited to a maximum of 8 days treatment."
- Dental pain: "The recommended dose is 90 mg once daily, limited to a maximum of 3 days."
- Hepatic: mild max 60 mg daily; moderate max 30 mg daily; severe (Child-Pugh >=10) contraindicated.
- Renal: "No dosage adjustment is necessary for patients with creatinine clearance >= 30 mL/min."; contraindicated <30.
PK: bioavailability about 100%; Tmax "approximately 1 hour"; "a half-life of approximately 22 hours"; about 92% protein bound; <1% unchanged in urine; CYP3A4 contributes; "70 % of radioactivity was recovered in urine and 20 % in faeces."

## celecoxib (an_celecoxib)
- Acute pain: 400 mg initially, then 200 mg if needed on day one; later days 200 mg twice daily as needed.
- OA: 200 mg daily single dose or 100 mg twice daily. RA: 100-200 mg twice daily. AS: 200 mg daily; 400 mg after 6 weeks if no effect.
- Hepatic: moderate (Child-Pugh B) reduce dose by 50%; severe not recommended.
- CYP2C9 poor metabolisers: half the lowest recommended dose.
- Renal 5.6: avoid in advanced renal disease unless benefits outweigh risk.
- Interaction table: hemostasis drugs incl SSRIs/SNRIs, ACEi/ARB/beta blockers, diuretics, lithium, methotrexate, cyclosporine, fluconazole, CYP2D6 substrates.
PK: "Peak plasma levels of celecoxib occur approximately 3 hours after an oral dose."; "primarily metabolized by CYP2C9 with a half-life of approximately 11 hours."; protein binding above 97% (section 10). Repackaged Pfizer label: "highly protein bound (~97%)".
LASA: ismp_lasa "CeleBREX CeleXA", "CeleBREX Cerebyx".

## Unsure / for reviewer
- Brief said etoricoxib "120 mg for acute pain maximum 8 days": the UK SmPC gives 120 mg (max 8 days) for acute gout only; acute dental pain is 90 mg (max 3 days). Written as per SmPC; no back-pain dose given (off-label).
- IV paracetamol under 50 kg: US label (75 mg/kg/day, max 3750 mg) and UK SmPC (60 mg/kg/day, max 3 g for 33-50 kg) differ; both shown.
- Could not find a specific ISMP article on IV acetaminophen mg/mL errors; the alert rests on the FDA boxed warning and the MHRA Drug Safety Update (2010).
- Diclofenac and etoricoxib interaction lists were written from class labelling and general SmPC knowledge; their section 4.5 was not read line by line.
- Ketorolac and spinal fusion: a meta-analysis (Clin Spine Surg 2018;31(2):65-72) reported pseudarthrosis with >=120 mg/day and >2 days; author list could not be confirmed, so it is not cited.
- Ibuprofen: protein binding percentage not stated in the label read; omitted. Celecoxib excretion percentages not in the current label excerpt; omitted.
- PROSPECT craniotomy says bleeding concern "is unwarranted"; many units still avoid NSAIDs early after craniotomy. The entries present this cautiously and defer to surgeon/unit policy.
- Flucloxacillin interaction detail (high anion gap metabolic acidosis) is from general knowledge of the UK SmPC wording; the fetched text only confirmed "Caution".
