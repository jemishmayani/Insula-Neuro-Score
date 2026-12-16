# Verification log: more_icu (prefix icu_)

Families: new "anticoag" (Anticoagulants: heparin, enoxaparin) and "delirium" (Delirium and agitation: haloperidol, quetiapine); amiodarone, esmolol, hydralazine join "vascular"; lactulose joins "supportive".
All pages read on 16 Dec 2026 with WebFetch. Quotes are as returned by the fetch tool (some are the tool's condensed rendering of table rows). DailyMed's API refused a direct curl; the drugInfo pages were read with WebFetch.

## URLs
- icu_heparin: https://labeling.pfizer.com/ShowLabeling.aspx?id=4309 (Hospira, Revised 6/2025)
- icu_chest_ufh: https://pmc.ncbi.nlm.nih.gov/articles/PMC3278070 (Garcia et al., Chest 2012)
- icu_lovenox: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59 (Revised 5/2025)
- icu_ncs_vte: https://www.guidelinecentral.com/guideline/22057/ (recommendation text); authors from https://experts.mcmaster.ca/display/publication566332; citation from https://pubmed.ncbi.nlm.nih.gov/26646118/
- aha_ich (existing): https://www.heart.org/-/media/Files/Professional/Quality-Improvement/Hemorrhagic--Stroke/2022-Guideline-for-the-Management-of-Patients-With-Spontaneous-ICH-Clinical-Update-Slides.pdf (official AHA clinical update slides)
- btf4 (existing): https://guidelinecentral.com/guideline/24234
- op_padis (existing round-1 id, PADIS 2018): https://guidelinecentral.com/guideline/25064 ; https://www.icudelirium.org/medical-professionals/delirium/management-of-delirium-in-the-icu
- icu_haloperidol_us: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a9970612-0ab3-4a8b-ae84-231738d913a4 (Fresenius Kabi, Revised 4/2026)
- icu_haloperidol_uk: https://www.medicines.org.uk/emc/product/101458/smpc (RPH Pharmaceuticals, emc 11 Nov 2025)
- icu_seroquel: https://nctr-crs.fda.gov/fdalabel/services/spl/set-ids/0584dda8-bc3c-48fe-1a90-79608f78e8a0/spl-doc (Jan 2025, dosing sections) and https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/020639s069lbl.pdf (Jan 2020, sections 2.5, 4, 5, 12.3; the 2025 FDALabel text was cut off before these sections)
- icu_devlin2010: https://pmc.ncbi.nlm.nih.gov/articles/PMC3334759 (Devlin 2011 post-hoc analysis describing and citing the 2010 trial; PubMed 19915454 returned an empty page)
- icu_amio_us: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=51772745-9ea9-42cd-97e6-7266f41ae3ca (Hikma, Revised 4/2024)
- icu_amio_uk: https://www.medicines.org.uk/emc/product/8739/smpc (Bowmed Ibisqus, emc 8 Mar 2022)
- icu_brevibloc: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=220a07b8-5c68-41a3-8705-fd91f14c50b4 (Baxter, Revised 3/2025)
- icu_hydralazine_us: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f3c806a4-b971-421c-bcb9-9979c6d7aaec (Meitheal, updated 27 Feb 2026)
- icu_hydralazine_uk: https://www.medicines.org.uk/emc/product/6710/smpc (ADVANZ, emc 9 Sep 2024, marked discontinued)
- icu_lactulose_us: https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d460b1a2-9091-2ac9-e053-2995a90aa1d2 (Bajaj Medical, updated 26 Dec 2022)
- icu_duphalac: https://www.medicines.org.uk/emc/product/5525/smpc (Viatris, emc 13 Jun 2022)
- ismp_high (existing): https://www.ismp.org/system/files/resources/2024-01/ISMP_HighAlert_AcuteCare_List_010924_MS5760.pdf
- ismp_lasa (existing): https://online.ecri.org/hubfs/ISMP/Resources/ISMP_ConfusedDrugNames.pdf

## heparin
Dosing
- Prophylaxis (icu_heparin): "5,000 units 2 hours before surgery and 5,000 units every 8 to 12 hours thereafter for 7 days".
- Neurosurgical timing (icu_ncs_vte): "We recommend using IPC with either LMWH or UFH within 24 h after craniotomy."; ICH: "prophylactic doses of subcutaneous UFH or LMWH ... in patients with stable hematomas" "and no ongoing coagulopathy beginning within 48 h of hospital admission"; aSAH: "We recommend VTE prophylaxis with UFH at least 24 h after an aneurysm has been secured". aha_ich slides: "low-dose UFH or LMWH prophylaxis at 24 to 48 hrs from ICH onset may be reasonable" (2b); IPC "starting on the day of diagnosis is recommended". The row uses the AHA "24–48 h from onset" wording; NCS says "beginning within 48 h of hospital admission".
- Weight-based IV (icu_chest_ufh): "Initial dosing of IV heparin for VTE is either weight-based (80 units/kg bolus and 18 units/kg/h infusion"; anti-Xa: "Therapeutic aPTT range of 46-70 s corresponded to anti-Xa activity of 0.3-0.7 units/mL."
- Continuous IV (icu_heparin, 68 kg adult table): initial "5,000 units by IV injection"; maintenance "20,000 to 40,000 units per 24 hours".
- SC weight-adjusted (icu_chest_ufh): "an initial subcutaneous dose of 333 units/kg followed by 250 units/kg twice daily thereafter."
- Kidney: the label gives no renal adjustment (statement written as "no renal dose adjustment in the label").
PK
- icu_heparin 12.3: "Peak plasma concentration and the onset of action are achieved immediately after intravenous administration."; "The volume of distribution is 0.07 L/kg."; "Heparin does not undergo enzymatic degradation."; "mainly cleared from the circulation by liver and reticuloendothelial cells"; "The plasma half-life is dose-dependent and it ranges from 0.5 to 2 h."; "not absorbed through the gastrointestinal tract".
- icu_chest_ufh: half-life "increases from approximately 30 min after an IV bolus of 25 units/kg" to about 60 min at 100 units/kg.
Other
- Contraindications, HIT stop rule ("If the platelet count falls below 100,000/mm3 or if recurrent thrombosis develops, promptly discontinue heparin"), hyperkalaemia ("can suppress adrenal secretion of aldosterone"), aPTT "approximately every 4 hours", vial strengths and flush confusion ("Fatal hemorrhages have occurred in pediatric patients due to medication errors"), benzyl alcohol, "Patients over 60 years of age may require lower doses", preservative-free in pregnancy, interactions 7.1–7.3: all icu_heparin.
- Protamine (icu_chest_ufh): one milligram neutralises about 100 units of heparin.
- BTF (btf4): "Low molecular weight heparin (LMWH) or low-dose unfractioned heparin may be used in combination with mechanical prophylaxis."; "an increased risk for expansion of intracranial hemorrhage"; "pharmacologic prophylaxis may be considered if the brain injury is stable"; "There is insufficient evidence to support recommendations regarding the preferred agent, dose, or timing".
- ISMP high-alert: "anticoagulants (e.g., warfarin, low molecular weight heparin, unfractionated heparin)". ISMP LASA: "heparin Hespan".

## enoxaparin (icu_lovenox)
Dosing
- Prophylaxis: abdominal surgery 40 mg SC once daily; medical patients 40 mg SC once daily for 6–11 days.
- DVT: outpatient "1 mg/kg SC every 12 hours"; inpatient 1 mg/kg every 12 h or 1.5 mg/kg once daily.
- Unstable angina/non-Q-wave MI: 1 mg/kg SC every 12 h with aspirin.
- CrCl <30: prophylaxis 30 mg SC once daily; treatment and UA/NQMI 1 mg/kg SC once daily.
- Neuraxial: "Placement or removal of a catheter should be delayed for at least 12 hours after administration of lower doses"; at least 24 h after higher doses; next dose at least 4 h after removal; "consider doubling" intervals at CrCl <30.
- Neurosurgical timing (icu_ncs_vte): craniotomy as for heparin; spinal cord injury: "We recommend LMWH or adjusted dose UFH for VTE prophylaxis as soon as bleeding is controlled." and "as early as possible, within 72 h of injury."; brain tumours: "VTE prophylaxis with either LMWH or UFH upon hospitalization" when low bleeding risk.
PK
- "Maximum anti-Factor Xa and anti-thrombin (anti-Factor IIa) activities occur 3 to 5 hours after" SC injection; bioavailability about 100%; "Elimination half-life based on anti-Factor Xa activity was 4.5 hours after a single subcutaneous dose"; "primarily metabolized in the liver by desulfation and/or depolymerization"; "Renal clearance of active fragments represents about 10% of the administered dose"; CrCl <30: "the AUC at steady state is significantly increased on average by 65%".
Other
- Boxed: "Epidural or spinal hematomas may occur in patients who are anticoagulated with low molecular weight heparins" with listed risk factors. Contraindications, HIT 100-day rule, platelets <100,000 stop, "cannot be used interchangeably (unit for unit) with heparin", low body weight (women <45 kg, men <57 kg), mechanical valves in pregnancy, anti-Xa monitoring, "PT and aPTT are not adequate": icu_lovenox.
- Protamine for LMWH (icu_chest_ufh): 1 mg per 100 anti-Xa units, maximum single dose 50 mg, when LMWH given within 8 h.
- ISMP LASA: "Lovenox Levemir".

## haloperidol
Dosing
- UK delirium (icu_haloperidol_uk): indication "Acute treatment of delirium when non-pharmacological treatments have failed"; "1 to 10 mg intramuscularly"; increases at 2–4 h intervals "up to a maximum of 10 mg/day".
- Older people (icu_haloperidol_uk): "The recommended initial haloperidol dose in elderly patients is half the lowest adult dose."; "The maximum dose is 5 mg/day."
- US IM (icu_haloperidol_us): 2 to 5 mg IM for "prompt control of the acutely agitated schizophrenic patient"; may be repeated "as often as every hour"; "The maximum dose is 20 mg/day." (as returned by the fetch tool).
- IV (icu_haloperidol_us): "HALOPERIDOL INJECTION IS NOT APPROVED FOR INTRAVENOUS ADMINISTRATION."; "Higher than recommended doses of any formulation and intravenous administration of haloperidol injection appear to be associated with a higher risk of QTc interval-prolongation and Torsades de Pointes." No IV dose written.
PK (icu_haloperidol_uk): IM "completely absorbed"; peak 20–40 min; "The terminal elimination half-life of haloperidol is on average 21 hours (range 13 to 36 hours)."; glucuronidation, ketone reduction, CYP3A4 and CYP2D6; after IV dosing 21% faeces and 33% urine, under 3% unchanged.
Other
- Contraindications: US label (severe toxic CNS depression or coma, Parkinson's disease, dementia with Lewy bodies); UK ("Known QTc interval prolongation or congenital long QT syndrome.", "Recent acute myocardial infarction.").
- ECG: "A baseline ECG is recommended before intramuscular dosing."; "continuous ECG monitoring is recommended" for repeated IM doses (icu_haloperidol_uk).
- Boxed: "Elderly patients with dementia-related psychosis treated with antipsychotic drugs are at an increased risk of death." NMS, tardive dyskinesia, levodopa interaction: icu_haloperidol_us.
- PADIS 2018 (op_padis): "We suggest not routinely using haloperidol, an atypical antipsychotic, or a HMG-CoA reductase inhibitor (i.e., a statin) to treat delirium"; "We suggest not using haloperidol, an atypical antipsychotic, ... to prevent delirium in all critically ill adults." The existing round-1 id op_padis (Devlin 2018) was reused; no new PADIS id added.

## quetiapine
Dosing
- ICU delirium (icu_devlin2010 via PMC3334759): "initiated at a dose of 50 mg every 12 hours"; "titrated upwards on a daily basis by increments of 50 mg every 12 hours"; maximum "200 mg every 12 hours"; up to 10 days; as-needed haloperidol in both arms; "shorter time to first resolution of delirium".
- Schizophrenia (icu_seroquel 2025): Day 1 "25 mg twice daily"; "Increase in increments of 25 mg-50 mg divided two or three times on Days 2 and 3 to range of 300-400 mg by Day 4"; range 150–750 mg/day.
- Bipolar mania: "Day 1: Twice daily dosing totaling 100 mg."; "Further dosage adjustments up to 800 mg/day by Day 6 should be in increments of no greater than 200 mg/day."; range 400–800 mg/day.
- Elderly: "Elderly patients should be started on SEROQUEL 50 mg/day and the dose can be increased in increments of 50 mg/day."
- Hepatic: "Patients with hepatic impairment should be started on 25 mg/day."; increments 25–50 mg/day.
- CYP3A4 (2020 label 2.5): "SEROQUEL dose should be reduced to one sixth of original dose when co-medicated with a potent CYP3A4 inhibitor".
- Renal (2020 label 12.3): "Patients with severe renal impairment (Clcr=10-30 mL/min/1.73 m2, n=8) had a 25% lower mean oral clearance"; the dosing sections (2.3 elderly, 2.4 hepatic, 2.5 CYP3A4) give no renal adjustment.
PK (2020 label 12.3): peak "in 1.5 hours"; "mean terminal half-life of about 6 hours"; "83% bound to plasma proteins"; CYP3A4; "Approximately 73% and 20% of the dose was recovered in the urine and feces".
Other: contraindication hypersensitivity only; QT: "should be avoided in combination with other drugs that are known to prolong QTc"; orthostatic hypotension "associated with dizziness, tachycardia and, in some patients, syncope"; anticholinergic effects (5.20); boxed warnings (mortality in dementia; suicidality): icu_seroquel. ISMP LASA rows: Seroquel with Desyrel, Serzone, Sinequan, Seroquel XR; "QUEtiapine OLANZapine".

## amiodarone
Dosing
- US first 24 h (icu_amio_us Table 1): rapid load "150 mg per 100 mL (in D5W) infused over 10 minutes"; "360 mg over the NEXT 6 hours (1 mg/min)"; "540 mg over the REMAINING 18 hours (0.5 mg/min)"; "about 1000 mg over the first 24 hours".
- After 24 h: "continue the maintenance infusion rate of 0.5 mg/min (720 mg per 24 hours)"; use "typically 48 to 96 hours".
- Breakthrough: "use 150 mg supplemental infusions"; "Do not exceed an initial infusion rate of 30 mg/min."
- UK (icu_amio_uk): "The standard recommended dose is 5mg/kg bodyweight given by intravenous infusion over a period of 20 minutes to 2 hours."; "repeat infusion up to 1200 mg (approximately 15 mg/kg bodyweight) in up to 500 ml 5% dextrose per 24 hours"; CPR "is 300 mg" diluted in 20 mL 5% dextrose; central line "Whenever repeated or continuous infusions are intended".
- Kidney: "Renal disease does not influence the pharmacokinetics of amiodarone or DEA."; "Neither amiodarone nor DEA is dialyzable." (icu_amio_us).
PK: protein binding above 96%; IV half-life "9 - 36 days for amiodarone" (icu_amio_us); "approximately 50 days" (icu_amio_uk); CYP3A and CYP2C8 to DEA.
Other: contraindications (US: cardiogenic shock, marked sinus bradycardia, second- or third-degree AV block without pacemaker, iodine hypersensitivity; UK adds thyroid dysfunction and torsades-inducing combinations); warnings (hypotension, bradycardia, liver injury, QTc, ARDS 2%, thyroid, optic neuropathy); interactions (warfarin dose cut by one third to one half, digoxin about 50%, simvastatin myopathy) from icu_amio_us; sofosbuvir from icu_amio_uk ("Life-threatening cases of bradycardia and heart block"); central catheter above 2 mg/mL, in-line filter, DEHP leaching (icu_amio_us). ISMP high-alert "antiarrhythmics, IV (e.g., lidocaine, amiodarone)"; LASA "amantadine amiodarone".

## esmolol (icu_brevibloc)
Dosing
- Immediate control: "Administer 1 mg per kg as a bolus dose over 30 seconds followed by an infusion of 150 mcg per kg per min if necessary."
- Gradual control and SVT: "500 mcg per kg over 1 minute" then "50 mcg per kg per min for 4 min"; titrate to maximum 200 mcg/kg/min.
- Maximum: "maintenance infusion dosages greater than 200 mcg per kg per min are not recommended" (tachycardia); "higher maintenance infusion dosages (250-300 mcg per kg per min) may be required" (hypertension).
- Renal: "No dosage adjustment is required for esmolol in patients with renal impairment"; acid metabolite half-life "increased about 12-fold to 48 hours in patients with ESRD".
PK: "rapid distribution half-life of about 2 minutes and an elimination half-life of about 9 minutes"; "chiefly by the esterases in the cytosol of red blood cells"; acid metabolite clearance "approximately equivalent to the glomerular filtration rate"; steady state within 5 min with loading, about 30 min without; recovery 10–20 min after stopping.
Other: contraindications; interactions (digoxin 10–20%, succinylcholine, clonidine, verapamil "can lead to fatal cardiac arrests", vasoconstrictors); "Massive accidental overdoses of BREVIBLOC injection have resulted from dilution errors"; strengths 10 mg/mL and 20 mg/mL; "Avoid infusions into small veins or through a butterfly catheter"; "beta1-selective (cardioselective)".
- aha_ich slides: "Named antihypertensive drugs: None" (the fetch tool's statement); the guideline gives a systolic target (140 mmHg; 130–150 mmHg range) without naming agents. No claim is made that AHA names esmolol. The 2019 AIS Table 5 could not be read (ahajournals page returned only the table title), so no AIS statement was written.
- ISMP: high-alert class "adrenergic antagonists, IV (e.g., propranolol, metoprolol, labetalol)" (esmolol not named; alert says "the class that includes esmolol"); LASA "Brevibloc Brevital".

## hydralazine
Dosing
- US (icu_hydralazine_us): "20 to 40 mg, repeated as necessary" IM or rapid IV; lower doses with marked renal damage; "Most patients can be transferred to oral hydralazine hydrochloride within 24 to 48 hours."
- UK (icu_hydralazine_uk): "Initially 5 to 10 mg by slow intravenous injection"; "If necessary a repeat injection can be given after an interval of 20-30 minutes."; infusion "beginning with a flow rate of 200-300µg/min", maintenance "usually within the range 50-150µg/min"; renal/hepatic: "the dosage or the dosing interval must be adapted according to the clinical response" (CrCl <30 mL/min).
PK: onset "may begin to fall within a few minutes after injection", average maximal decrease 10–80 min (US); "The plasma half-life generally ranges from 2 to 3 hours", fast acetylators about 45 min, up to 16 h at CrCl <20; protein binding 88–90%; after IV no first-pass effect and acetylator status does not affect levels (UK).
Other: contraindications from both labels; lupus-like syndrome; "Use with caution in patients with cerebrovascular accidents" (US precaution); UK "with cerebrovascular disease" and "a critical reduction in cerebral or utero-placental perfusion"; diazoxide "Profound hypotensive episodes"; MAO inhibitors; beta-blocker cover; pyridoxine/neuritis; blood dyscrasias; CBC and ANA. ISMP LASA rows hydrALAZINE with hydrOXYzine, HYDROmorphone, hydroCHLOROthiazide.
- ICP statement: neither label says anything about intracranial pressure (fetch tool: "The page makes no statement on raised intracranial pressure"). The page states it only as a theoretical concern without data.

## lactulose
Dosing
- Constipation (icu_duphalac): starting "15-45 ml" daily; maintenance "15-30 ml" daily; "Several days (2-3 days) of treatment may be needed before treatment effect occurs."
- HE oral (icu_duphalac): "3 to 4 times daily 30-45 ml"; "to achieve two or three soft stools each day"; US: "30 to 45 mL ... three or four times daily", "produce 2 or 3 soft stools daily".
- Rectal (icu_lactulose_us): retention enema 300 mL with 700 mL water or saline, held 30–60 min, repeatable every 4–6 h.
- Impairment/elderly (icu_duphalac): "No special dosage recommendations exist, since systemic exposure to lactulose is negligible."
PK: "Urinary excretion has been determined to be 3% or less"; "low molecular weight acids"; "causes a decrease in blood ammonia concentration"; HE onset "may occur within 24 hours but may not begin before 48 hours" (icu_lactulose_us); colonic metabolism and some unchanged excretion at higher doses (icu_duphalac).
Other: contraindications (galactosaemia, GI obstruction/perforation, low-galactose diet); electrocautery hydrogen gas; diabetics at HE doses; antacids; other laxatives; hypokalaemia and hypernatraemia with excessive dosing.

## Unsure / for the reviewer
1. Heparin and enoxaparin neurosurgical timing rows combine NCS 2016 and AHA 2022 wording. NCS says ICH prophylaxis "beginning within 48 h of hospital admission"; AHA says "24 to 48 hrs from ICH onset may be reasonable" (2b). Both describe weak evidence. No hour threshold was written for TBI beyond what is quoted (NCS "within 24–48 h of presentation" appears only in this log, not on the page), and BTF's statement that it gives no preferred timing is on the heparin page.
2. NCS recommendation text was read on guidelinecentral.com (a guideline summary publisher), not the journal; the PubMed abstract has no recommendations.
3. Devlin 2010 regimen was read in the authors' 2011 post-hoc paper, not the 2010 paper itself.
4. Haloperidol US maximum 20 mg/day is as returned by the fetch tool's summary.
5. Quetiapine renal statement: the 2025 label's 8.6 was not readable; the row relies on 12.3 of the 2020 label and the absence of a renal dosing section.
6. Written without a fetched source, as general pharmacology or standard practice: heparin "Osteoporosis with long-term use"; IND entries for cerebral venous thrombosis, neuro-endovascular anticoagulation, Tourette and palliative uses of haloperidol, esmolol for aortic dissection, hydralazine with isosorbide dinitrate in heart failure; the LMWH availability note for India; the hydralazine ICP sentence (theoretical, stated as such); "boluses act unpredictably" for hydralazine.
7. Enoxaparin protamine reversal is from CHEST 2012 (anti-Xa units); the Lovenox overdose section was not read.
8. Topic tags: heparin ["reversal"] (UFH and protamine are in that topic's table); esmolol and hydralazine ["cerebrovascular"] (blood pressure in ICH), although neither is named in that topic.
