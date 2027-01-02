# Changelog

All notable changes to Insula Neuro Score. Versions follow the Android `versionName`.
The app is **not clinically ready** in any version listed here; see [docs/MEDICAL-CONTENT-AUDIT.md](docs/MEDICAL-CONTENT-AUDIT.md).

## [0.51.0] - 2027-01-02

### Added
- **Numbers at a glance:** 15 Library pages. Vital signs by age, brain pressure and blood flow, CSF, brain scan measurements, skull base and spine, surgical landmarks, arteries and Doppler, nerve tests and brain waves, child growth and milestones, critical care, time limits, results that cannot wait, body formulas, needle, tube and suture sizes, and writing numbers safely.
- **Two unit systems side by side:** values such as mmol/L and mg/dL are shown together, here and on the laboratory and CSF pages. Choose which comes first on the page or in Settings, Appearance. Drug doses do not change.
- **Body size calculator:** body mass index, surface area, ideal and adjusted weight, and tidal volume.
- **Unit converter:** temperature, weight, height, haemoglobin, albumin, CSF pressure and energy.
- **Favourites for everything:** protocols, drugs, infusions, consent, library pages, exam notes and document templates, as well as scores and guides. Each has a list with a filter, and can be put in order in Settings. Consent and document pages now have a star.
- Now 109 Library pages.

### Changed
- Tables of short figures in four columns now show as a grid on a phone.

## [0.50.0] - 2027-01-01

### Added
- **Brain and spine implants:** Library pages on the brain-spine interface, brain-computer interfaces, spinal stimulation after cord injury, the trials side by side and who may be suitable, with two drawings. Protocols for a patient with an implanted stimulator, stimulator problems, the baclofen pump emergency, and referral for deep brain and spinal cord stimulation.
- **Bladder:** Library pages on how the bladder works, neurogenic bladder by level and by disease, assessment and urodynamics, with two drawings. Protocols for urine retention, bladder medicines and botulinum toxin, and catheter infection.
- **Vasculitis and secondary headache:** protocols for headache red flags, thunderclap headache, headache from vasculitis, primary angiitis of the central nervous system, systemic vasculitis with Behçet disease and lupus, infections that cause vasculitis, and hypertrophic pachymeningitis. A comparison of vasculitis, vasoconstriction and atherosclerosis.
- **6 medicines (405 in all):** mirabegron, tolterodine, trospium, darifenacin, bethanechol, alfuzosin.
- **3 viva notes** and **2 leaflets** in four languages: "Can a chip make me walk again?" and emptying the bladder with a catheter yourself.
- Now 149 protocols in 16 themes and 94 Library pages.

### Fixed
- In some protocols the step numbers started again at 1 after a table or a list. They now go on.

## [0.49.0] - 2027-01-01

### Added
- **26 protocols (134 in all).**
- **Neurocritical care:** the unconscious patient, ventilation and tracheostomy, sepsis, fever, feeding and stress ulcer prevention, anaphylaxis, alcohol withdrawal, acute dystonia and status dystonicus.
- **Head injury and spine:** mild head injury and concussion, clearing the cervical spine, thoracic and lumbar fractures, transverse myelitis, bladder and bowel care after spinal cord injury.
- **Stroke and vascular:** unruptured aneurysm, brain AVM and cavernoma, carotid stenosis, carotid and vertebral dissection, moyamoya disease.
- **Seizures:** febrile seizure, epilepsy in pregnancy, rash on an antiseizure medicine.
- **Others:** animal bite and rabies, blood transfusion, pulmonary embolism after neurosurgery, acromegaly and Cushing disease, newborn with myelomeningocele.
- Each page links to its medicines, scores and consent forms where the app has them.

## [0.48.0] - 2027-01-01

### Added
- **36 medicines (399 in all):** amlodipine, telmisartan, midodrine, fondaparinux, moxifloxacin, nitrofurantoin, levocarnitine, caffeine, escitalopram, sertraline, mirtazapine, risperidone, melatonin, rufinamide, procarbazine, carboplatin, ciclosporin, siponimod, tamsulosin, metformin, acenocoumarol, dalteparin, activated prothrombin complex concentrate, recombinant factor VIIa, aminocaproic acid, insulin glargine, nalbuphine, bisacodyl, venlafaxine, aripiprazole, tobramycin, selumetinib, dabrafenib, trametinib, opicapone, inebilizumab.
- **Reversing antithrombotic drugs:** rows for dalteparin, fondaparinux, argatroban, bivalirudin, alteplase, tenecteplase, tirofiban, eptifibatide and cangrelor. Acenocoumarol is reversed as warfarin. A table for a high INR without bleeding. The page now says that andexanet left the US market in December 2025.
- **Heparin-induced thrombocytopenia:** a new protocol with the 4Ts score as a table, what to stop and what to give in its place.
- **Lumbar puncture and spinal procedures on blood thinners:** a new protocol with when to stop and restart each medicine.

### Changed
- New groups: diabetes medicines, and bladder medicines (alpha blockers).
- In protocol tables a long drug name no longer touches the next column.

## [0.47.0] - 2026-12-31

### Fixed: could have given a wrong amount
- **Dose calculator:** a strength typed with a comma, such as 25,000 units in 5 mL, was read as 25, so the volume came out 1000 times too large. The app now asks for the number to be typed again.
- **Loading dose (Infusions):** a maximum typed with a comma, such as 1,500 mg, was ignored without a word, so a dose above it was shown. A maximum that cannot be read now stops the result.
- **Phenytoin corrected for albumin:** an albumin of 8 to 10 g/L was read as g/dL, so the corrected level came out about seven times too low.
- **Small calculators:** 1,000 mL was read as 1 mL, and 16abc as 16. Both are now refused with a reason.
- **Documents:** a drain of 12,5 mL was written as 125 mL, and a urine output of 1,500 mL as 1.500. Both are now right. Typing 120/80 in one box fills both blood pressure boxes.

### Fixed
- **Score calculators:** after Reset, + and − changed the number by 2, then 4. A second Reset could not be undone.
- **Timers:** starting a seventh timer removed one that was running. Now it is refused. Reset all settings also clears the vibrations already set on the phone, and an old backup no longer brings back old timers.
- **Names:** Drashti was cut to "ashti" and Drishti to "ishti", in Settings and on printed consent. Names saved by an earlier version stay cut: check them once in Settings, Consent forms.
- **Consent:** names saved in Settings now appear in a form that was already open. The refusal form has the date field.
- **Documents:** saving a template no longer wipes what was filled in.
- **Infusions:** a syringe never lasts "1 h 60 min". The backward check in Prepare and Loading dose is now a real sum.
- **Settings:** a score listed in two groups has a switch in each, and they now move together. Clear all history works when only pages were opened, and opened pages have their own row.
- **Recents** lists exam pages. **Back** closes the letterhead cropper before it leaves the page.
- Evans index, haematoma volume and osmolar gap show one more decimal when the result lies beside a threshold.

### Added
- **Clear the form** on consent and refusal forms, with Undo, for the next patient.
- **Start fresh:** a score calculator says when it still holds answers from more than five minutes ago.
- **Search** finds the app's tools and document templates (timer, discharge, LAMA), and the names Clexane and Ecosprin.
- **Infusions** says when a dose could not be compared with the drug page, and asks for the weight.

## [0.46.1] - 2026-12-31

### Added
- **Dropdown menus** in the app's own design for every list, with a search box and folding groups on long lists.
- **Documents:** date and time fields have a picker and a Now button. Vitals have number boxes with units already filled in, and an "Add a vital" list. Drains ask for site, amount and fluid once "in place" is chosen, for as many drains as there are. Progress notes ask about the bone defect: soft, full, tense or other.
- **Consent:** an optional date and time at the top of the sheet. Signature dates stay blank for the signer.
- **Timers** vibrate at each mark, also with the screen off. This can be switched off on the Timers page.
- **Examination:** fuller theory on all 26 pages.
- **Two drug pages:** fidaxomicin and ampicillin-sulbactam.
- **Medicine links** in the Library and in Exam & viva.

### Changed
- The bar of section names marks the section being read and slides along with it.
- Library and Exam sections name themselves once, and a section with one group is a plain list.
- Patient leaflets show one language at a time, with Share and Print.

### Fixed
- Part numbers no longer print over the text on instrument and implant drawings.
- The small bar on Home no longer covers the header.
- Row labels in the both-sides charts no longer touch the edge.

### Permissions
- The app now asks Android for vibration and exact alarms. Both are used only by Timers.

## [0.46.0] - 2026-12-30

### Added
- **Infusions.** Pump rate from a dose, dose from a pump rate, how to make up a syringe, and loading doses, for 36 drugs or any drug you enter. You confirm the units before a result shows. Each result is worked backwards by a separate sum, and a second person can enter their own answer. Ranges and limits come from the app's own drug pages.
- **Library**, 81 pages in seven sections:
  - Clinical examination: 26 pages, from higher functions to the comatose patient, many with original drawings.
  - 22 landmark trials, and guideline maps for the Brain Trauma Foundation, AHA/ASA, Neurocritical Care Society and EANO.
  - 11 side-by-side comparisons.
  - Antibiotic cover by organism and by drug, normal laboratory values, a unit converter, and cerebrospinal fluid.
  - EEG, nerve conduction and EMG, evoked potentials, tumour histology, and molecular markers.
  - Instruments and implants: 18 drawings with numbered parts, and a button that hides the names so you can test yourself.
  - Leaflets for patients on five conditions, in English, Hindi, Marathi and Gujarati.
- **Documents.** 25 templates for admission, progress, operation, counselling, discharge, referral, handover and procedures. Fill in, copy, share or print, or change the template itself. Patient details stay in memory only.
- **Timers** for emergencies, theatre, ICU and exam practice.
- **My note** on every protocol, drug, library, exam and score guide page. Notes are saved on the phone and are part of the settings backup.
- **Icon shortcuts.** Press and hold the app icon to open your four main scores (Android 7.1 or later).

### Changed
- **Home** has a shorter header and tighter spacing. Urgent protocols can be added, removed and reordered. Today's read is one small card that can be bookmarked. Score guides has moved from the Home tiles to the Scores tab.
- **Search** corrects spelling, knows synonyms, abbreviations and US spelling, takes words in any order, and can be narrowed to one specialty.
- Favourites can hold library and exam pages.

## [0.45.0] - 2026-12-30

### Added
- **Fluids and electrolytes: 10 new protocols.** Choosing IV fluids for brain and spine patients, fluids and sodium in children, high sodium, low potassium, high potassium, low calcium, high calcium, refeeding, acid-base disorders, and blood glucose in the injured brain.
- **Hyponatraemia** now also covers treating SIADH without severe symptoms, treating salt wasting, and spotting overcorrection.
- **Four calculators:** maintenance fluid by weight, free water deficit, albumin-adjusted calcium, and anion gap with expected PaCO2. What you type is not stored.
- **22 drug pages**, for the medicines and fluids these protocols name, each with doses, cautions, monitoring and the dose calculator:
  - Potassium: salbutamol, sodium zirconium cyclosilicate, calcium polystyrene sulfonate, calcium chloride, spironolactone, hydrochlorothiazide.
  - Calcium: oral calcium, cholecalciferol, calcitriol and alfacalcidol, pamidronate, calcitonin.
  - Fluids: sodium chloride 0.9% and 0.45%, Ringer's lactate, Plasma-Lyte 148. Low sodium: oral urea.
  - Infection and liver: sulfadiazine, artemether-lumefantrine, sulfadoxine-pyrimethamine, primaquine, quinine, rifaximin, acetylcysteine.
- **17 new condition protocols:**
  - Stroke: PRES and reversible cerebral vasoconstriction.
  - Seizures: first seizure in an adult, and eclampsia.
  - Infection: cerebral malaria, and cerebral toxoplasmosis in HIV.
  - Spine: degenerative cervical myelopathy, and sciatica.
  - Neuromuscular: CIDP, and periodic paralysis.
  - Headache and neurology: trigeminal neuralgia, giant cell arteritis, low-pressure headache, acute vertigo, hepatic encephalopathy, and vitamin B12 deficiency.
  - Neurosurgery: normal pressure hydrocephalus, and brain metastases.

### Changed
- **Protocols.** The heading Spine emergencies is now Spine.

Some sources were not re-read for this version. Those pages say so under Points to verify.

The app is **not clinically ready**. Drug pages are pending pharmacist review, and every other page is pending clinician review.

## [0.44.0] - 2026-12-30

### Changed
- **Protocols.** Hyponatraemia, sodium after pituitary surgery, and potassium, magnesium and phosphate replacement now sit together under their own heading, Fluids and electrolytes. The steroid and pituitary protocols that shared the old heading are under Hormones and steroids.

No medical text or dose was changed, and no page was added.

The app is **not clinically ready**. Drug pages are pending pharmacist review, and every other page is pending clinician review.

## [0.43.0] - 2026-12-30

### Rewritten
- **Drug pages.** The other 294 drug pages are now in whole sentences, like the 45 main neuro drugs. This covers what each drug is, how it works, kidney and liver disease, pregnancy and breastfeeding, side effects, interactions, contraindications, warnings, giving and monitoring.
- **Dose lines.** Every adult and child dose is the same as in 0.42.0. Lines that give a dose for a level of kidney or liver function are also unchanged, and stay short so that they can be compared.
- **Points to verify** now read as sentences too. Where only the main dose of a page was checked against its source, the page says so plainly.

No medical fact was meant to change in this version.

The app is **not clinically ready**. Drug pages are pending pharmacist review, and every other page is pending clinician review.

## [0.42.0] - 2026-12-30

### Rewritten to be read, not decoded
- **Protocols.** All 79 are now full articles in whole sentences, with headings, numbered steps and bullets where they help, and a table only where figures must be compared.
- **Exam notes.** All 147 earlier notes are rewritten the same way, in place of short key points.
- **Drug pages.** A new layout: what the drug is for, the doses, then when not to use it, unwanted effects and how to give it. The 45 main neuro drugs are fully rewritten. The other pages have the new layout and corrected sentences, but their lines are still short.
- **Score results.** The stock line about the clinical situation and local protocol is gone. Each result now says what to look at next.
- **Sources by name.** Guidelines and trials are named in full where they are mentioned, for example the fourth edition of the Brain Trauma Foundation guideline (2016).

### Added
- **Today's read** on Home: one protocol or exam note a day. Nothing about it is stored.
- **Share** in About: a short message for a colleague that says what the app is, with the download link.
- **Four protocols:** brain abscess and subdural empyema, spinal infection, open skull fracture and penetrating injury, and emergencies in children.
- **Eleven exam notes:** craniovertebral junction, spinal cord tumours, craniopharyngioma, pineal tumours, colloid cyst, epidermoid and dermoid cysts, dural and carotid-cavernous fistula, tethered cord, growing skull fracture, cranioplasty and syndrome of the trephined, and fungal infection of the brain.
- **Two calculators:** ETV Success Score and SOFA-2 (2025).
- **Seven drugs:** cefoperazone-sulbactam, imipenem, aztreonam, intravenous fosfomycin, conventional amphotericin B, etamsylate and citicoline. The last two say plainly how weak the evidence is.
- **Three consent procedures** in four languages: brain abscess drainage, surgery for spinal infection, and washout of an infected wound or bone flap. The Hindi, Marathi and Gujarati text still needs a native-speaking clinician.

### Corrected
- Midazolam and fentanyl in the ICU sedation table.
- Consent: the common, uncommon and rare labels came from a general hospital form and were too low for several operations. A label now appears only where a study of that operation supports it.
- Intraventricular colistin is written in international units: 125,000 IU.
- Blood pressure after thrombectomy, the Indian tenecteplase dose, dantrolene, steroid cover for surgery, haemoglobin in acute brain injury, seizure prevention after head injury, treatment length for spinal tuberculosis, the status epilepticus table, valproate in men, temperature after cardiac arrest, aciclovir in children, blood pressure during brain death testing, and aprepitant.

The app is **not clinically ready**. Drug pages are pending pharmacist review, and every other page is pending clinician review.

## [0.41.0] - 2026-12-30

### Added
- **ASPECTS on the scan.** A CT-style slice with the ten regions outlined. Tap a region to mark it, and the score follows. Switch between a right and a left stroke, and between the basal ganglia level and the level above it.

The basal ganglia slice is from the Insula illustration library. The library has no slice at the level above, so that one is traced from the MNI152 reference brain and styled to match. Borders between the M regions are approximate. The pictures show where to look; they are not patient scans. Sources and licences: `content_src/scans/README.md` and Settings, About.

## [0.40.0] - 2026-12-29

### Changed: five corrections from a check of the papers still pending
- **CHA₂DS₂-VA (ESC 2024).** Vascular disease now counts angina, a stent or bypass and significant coronary disease, as well as previous MI, peripheral disease and complex aortic plaque. Heart failure counts at any ejection fraction, and so does an ejection fraction of 40% or less without symptoms. The earlier wording could miss 1 point. CHA₂DS₂-VASc keeps its 2010 definitions.
- **Levine-Edwards type III.** Facet dislocation on one or both sides, not only both.
- **Pantoprazole.** Says who needs stress ulcer prevention (SCCM/ASHP 2024) and gives the REVISE results. The dose is unchanged.
- **Engel.** Class IIC is rare seizures for the last 2 years. Notes added on early postoperative seizures and on judging a worthwhile improvement.
- **TRISS.** The 1995 reference has its correct title. The coefficients are unchanged.

Still open: the alcohol item of HAS-BLED (drinks or units per week) waits for the 2010 paper.

Drug pages are still **pending pharmacist review**, and scores **pending clinician review**.

## [0.39.0] - 2026-12-29

### Changed: content checked against the original papers and the 2026 guidelines
- **Stroke (AHA/ASA 2026).** Reasons not to give thrombolysis are now three short tables: do not give, decide case by case, benefit usually outweighs risk. Thrombectomy at 6 to 24 hours, basilar occlusion, M2 occlusion and earlier disability follow the 2026 wording.
- **Brain haemorrhage (AHA/ASA 2026).** Blood pressure above 220, reversal within 60 minutes, who should have surgery or a drain, craniectomy, seizures, and holding new limits on care for 48 hours.
- **Reversal of anticoagulants (2026 update).** INR 2.0 as the main threshold, 4-factor PCC over andexanet, and the limits of platelets and desmopressin.
- Delirium (2025 update), restarting anticoagulants, head injury seizure prevention, postoperative nausea, neuroleptic malignant syndrome, local anaesthetic toxicity, sodium overshoot, myasthenia and migraine prevention.
- Drug pages: vancomycin (children, obesity), thiopental, hydralazine, dantrolene, bromocriptine, amantadine and others.
- Scores: Gardner-Robertson uses the poorer of the two results, as the original paper says. EGOS has its four outcome groups. DRAGON, RTS, Simpson, GPA, ISS, Modic, Hardy, Chiari and posterior circulation ASPECTS wording and sources corrected.

### Added
- **Five protocols:** early care after ischaemic stroke, cryptococcal meningitis, prolactinoma, Bell's palsy, and vancomycin levels.
- **Published figures for 18 scores.** After a result, a small table shows what happened to the patients in the original paper, with the matching row marked. The guide shows the same table.

### Look and movement
- Softer card shadows in place of outlines, a calmer result card, and tables without a box inside a box.
- The result bar joins the bottom bar and fills as items are answered.
- The gold mark glides between tabs, screens arrive more smoothly, and buttons give slightly when pressed.
- Drugs and Protocols load quietly after the first screen, so they open at once.
- Options in scores that add up show the points they add, not a code word.

Drug and protocol pages are still **pending pharmacist review**.

## [0.38.0] - 2026-12-28

### Added
- **Pick the strength from a list in the dose calculator (166 drugs).** Marketed ampoules, vials, bags and syrups, and usual pump dilutions. The volume or pump rate follows. "Other strength" still lets you type one.
  - Hypertonic saline lists 3%, 5%, 7.5%, 20% and 23.4%. Choosing one shows the doses for that strength. Where the page has none, it gives the volume holding the same salt as 3%, and says it is not a published dose.
  - A vial that must be diluted shows "Draw up, then dilute" and never a pump rate. Oral liquids are used only for oral doses.
- The strength box is gone from drugs that come only as tablets or capsules.

The strength list is **pending pharmacist review**. Brands differ, so match it to the label in hand.

## [0.37.0] - 2026-12-27
### Added
- **A dose calculator on every drug (332).** Tap "Dose calculator" at the top of a drug page. It opens as a panel, so the page is no longer than before.
  - Weight is enough. An adult with normal kidneys is assumed, or a child under 40 kg, and the panel says so with a switch to change it. Age is optional. Fixed-dose drugs need nothing typed.
  - It shows the page's own dosing lines for that patient, with the result under each: a single dose, the 24-hour total and each divided dose, or an infusion rate.
  - Other boxes appear only on drugs that use them: height (body surface area and ideal weight), sex, creatinine (creatinine clearance, with the matching kidney line picked out) and the strength in hand (volume or pump rate).
  - Without a height, a body-surface-area dose is an estimate from weight and says so. An ideal-weight dose uses actual weight and says that this is too high if overweight.
  - Lines for other ages and weights are left out. Drugs with a fixed dose say so and show it.
  - Maximums printed on the page are applied, including one printed on another line. A child of 50 kg or more with no stated maximum is sent to the adult dose. A weight that does not suit the age is questioned.
  - Nothing typed is saved. It clears when you leave the page.

### Changed
- The folding "Weight-based dose" section on 33 drugs moved into the same panel.
- Albendazole with praziquantel now states the 1200 mg daily maximum for albendazole.

The calculator only does arithmetic on doses already on the page. It adds none. Those pages are still **pending review**, so check a result before using it.

## [0.36.0] - 2026-12-27
### Changed
- **New navigation.** The bottom bar is now Home, Scores, Protocols, Drugs and Consent, docked to the edge so no text shows behind it. Protocols and drugs were three taps deep under Guide. The score guides are a switch inside Scores, instead of a second copy of the same list.
- **Protocols redesigned.** Eight urgent protocols come first, then all 70 in 12 clinical themes (stroke, head injury, seizures, infection and so on). Each page has a short title, a jump bar that stays in view, and doses and cautions already open. Points open on a bold lead where the text has one.
- **Protocols link to scores and consent.** For example, subarachnoid haemorrhage links WFNS, Hunt and Hess and modified Fisher, and the clipping, coiling and EVD consents.
- **Drugs** can be browsed by class, under six heads, or A to Z.
- **Antimicrobials are split into 14 classes** (penicillins, cephalosporins, carbapenems, macrolides, antifungals, antivirals and so on).
- **"Supportive care and secondary prevention" is gone.** Its medicines now sit in their own classes: antiplatelets, statins, diuretics, antiemetics, acid suppressants, laxatives, bladder and bone medicines.
- **Feels more like an app.** Screens slide in and Back slides them out, presses ripple, tabs and stars give a light tick (following the phone's vibration setting), panels rise from the bottom, and lists are filled shapes with fewer outlines. Motion stops when the phone asks for reduced motion, and high contrast keeps its outlines.
- **Home** shows urgent protocols, the last three things you opened, and tools the bottom bar does not already have. Empty boxes are gone.
- **Quieter text.** Medicine links are a soft teal in normal weight, not the gold used for the app itself. Reference numbers are small and grey; tap one to read its source. "See also" on drug pages is grey. "Verify" notes fold to one line. Score guides no longer stamp "Important" on every limitation.
- **One layout everywhere:** the same heading style, spacing, row height and arrow position on every list, and clearer icons for skull base, children, nerve and anaesthesia.

### Added
- **20 more drugs (332 in all):**
  - Osmotic agents: glycerol.
  - Immunoglobulins and vaccines: rabies vaccine and rabies immunoglobulin.
  - Antimicrobials: cloxacillin, co-amoxiclav, ceftazidime-avibactam, ertapenem, daptomycin, minocycline, tigecycline, chloramphenicol, posaconazole, caspofungin.
  - Others: cangrelor, rosuvastatin, domperidone, esomeprazole, macrogol, solifenacin, denosumab.
- Weight-based helpers for rabies immunoglobulin, daptomycin, cangrelor and ceftazidime-avibactam.
- Protocol points for chloramphenicol, rosuvastatin, cangrelor and denosumab.
- Protocols and drugs can be starred as favourites, and appear in Recents (page name and time only).
- Start-up screen can be Protocols or Drugs.

### Fixed
- Every medicine named in a dose table now links to its page. Before, a medicine already linked higher up (such as paracetamol and ketorolac on the pain protocol) stayed plain.
- Search fields no longer touch the text below them, search hints are no longer cut off, and table text no longer sits on its frame.

### Checked against current guidelines (27 December 2026)
- **Brain haemorrhage:** blood pressure target now 130 to 140 mmHg within 30 to 60 minutes (AHA/ASA 2026, published this month). No platelet transfusion for patients on antiplatelets who are not having emergency surgery. Andexanet is marked as no longer available in the US.
- **Thrombectomy within 6 hours:** ASPECTS 3 to 10 (was 6 or more, from 2019), with wording for larger cores (AHA/ASA 2026).
- **SAH before the aneurysm is secured:** no fixed target in AHA 2023. The 160 mmHg figure is now labelled as custom.
- **Neurocysticercosis:** albendazole maximum for a single enhancing lesion is 800 mg/day. The guideline's two different praziquantel doses are flagged.
- **Chronic subdural:** middle meningeal artery embolisation now carries a society recommendation as an add-on to surgery.
- **Metastatic cord compression:** dexamethasone 16 mg at once, then 16 mg daily until surgery or radiotherapy (NICE).
- **Greenberg's Handbook (11th edition) used as a cross-check** for 38 neurosurgery exam notes. Points it supports are no longer flagged; points it did not cover are named. Where it is behind current guidance (tranexamic acid and blood pressure before securing an aneurysm, praziquantel dose, haemorrhage blood pressure), the app follows the newer guideline or the original trial and says so.
- **Ventriculitis:** new table of intraventricular antibiotic doses by drug, ventricle size and drain output, checked against the book and an IDSA-based hospital guideline.
- **Meningitis:** WHO 2025 advice on when to stop steroids, when to scan first, and against routine glycerol and fluid restriction.
- **Exam notes:** tetanus immunoglobulin dose, UK valproate and topiramate rules, penetrating brain injury (2026), snakebite infusion time.

The main dose of each new drug was checked against a label or guideline on 27 December 2026. The rest of each new page was drafted from general references and not checked line by line. No label was found for glycerol's IV or oral dose. All drug pages stay **pending review**.

No score was changed.

## [0.35.0] - 2026-12-25
### Added
- **20 more drugs (312 in all)** across the five specialties:
  - **Neurology:** nusinersen, risdiplam, ofatumumab, fampridine, lecanemab, safinamide, cannabidiol, zolmitriptan, betahistine and oxybutynin (neurogenic bladder).
  - **Neurosurgery and neuro-oncology:** vincristine, everolimus and zoledronic acid.
  - **Neurocritical care and neurointervention:** eptifibatide, bivalirudin, tocilizumab and olanzapine.
  - **Infection:** teicoplanin and flucloxacillin.
  - **Neuro anaesthesia:** pancuronium.
  - The main labelled dose of each was checked against its US label or UK product summary on 25 December 2026. Dose points not re-read that day are listed under Points to verify.
- **Weight-based helpers** for risdiplam (by age band), cannabidiol, eptifibatide (coronary doses), bivalirudin, tocilizumab and pancuronium.
- **New protocol points:** anti-amyloid antibodies before stroke thrombolysis, vincristine for IV use only, cannabidiol and everolimus in rare epilepsies, olanzapine in delirium, zoledronic acid for spinal metastases, IIb/IIIa rescue in neurointervention, and nasal zolmitriptan when a migraine causes vomiting.

### Review status
- All drug content, including these 20 pages, is **pending pharmacist and clinician review**.

## [0.34.0] - 2026-12-25
### Added
- **20 more drugs (292 in all)**, the ones the app's own pages mentioned most often without a page:
  - **Heart rate and blood pressure:** digoxin, diltiazem and nifedipine.
  - **Mood and psychosis (new family):** lithium, clozapine and fluoxetine.
  - **Infection:** ciprofloxacin, levofloxacin, cefotaxime, clindamycin, foscarnet and valaciclovir.
  - **Antidotes and rescue:** cyproheptadine, methylene blue and leucovorin.
  - **Opioids:** methadone and pethidine.
  - **Antiemetic, antiplatelet and dementia:** palonosetron, dipyridamole and galantamine.
  - The main adult dose of each was checked against its US label or UK product summary on 25 December 2026. Dose points not re-read that day are listed under Points to verify.
- **Links from existing pages:** wherever interaction, protocol or dosing text already named one of these drugs, the name now opens its page.
- **Weight-based helpers** for diltiazem boluses and methylene blue.
- **New protocol points:** cefotaxime as an alternative in meningitis, leucovorin rescue after high-dose methotrexate, and easily missed triggers of serotonin syndrome.

### Review status
- All drug content, including these 20 pages, is **pending pharmacist and clinician review**.

## [0.33.0] - 2026-12-25
### Added
- **20 more drugs (272 in all)**, chosen from medicines the app's own protocols and exam notes name without a page, or that daily practice uses:
  - **Neurology:** rotigotine, selegiline, eslicarbazepine, rimegepant, dihydroergotamine, satralizumab, hydroxocobalamin (vitamin B12) and modafinil.
  - **Neurosurgery and neuro-oncology:** lomustine and vorasidenib.
  - **Neurocritical care, infection and stroke:** argatroban, polymyxin B, flucytosine, benzylpenicillin and edoxaban.
  - **Neurotrauma and vasopressor safety:** phentolamine, including the antidote dose for leaking noradrenaline.
  - **Neuro anaesthesia:** alfentanil, remimazolam, levobupivacaine and aprepitant.
  - The main adult dose of each was checked against its US label or UK product summary on 25 December 2026. Points not re-read that day are listed under Points to verify where they affect a dose.
- **Weight-based helpers** for argatroban (mL/h, with the lower rate for liver impairment) and alfentanil.
- **New points in 10 protocols** that name and link these drugs, for example lomustine and vorasidenib in the glioma page and polymyxin B in the drain infection page.

### Changed
- **Indications come first and start open** on every drug page, grouped by specialty. They were near the bottom under "All uses".
- **One quiet alert indicator per drug:** a drug with several alerts shows, for example, "3 safety alerts"; tap it to read each one. The red boxed-warning panel is now plain text under Contraindications and warnings.
- **More non-neurological indications** for drugs that listed only neurological ones: cladribine, natalizumab, dimethyl fumarate, efgartigimod, pyridostigmine, gabapentin, flunarizine, aminolevulinic acid and zinc.

### Fixed
- Everyday words no longer link to drug pages: "platelets" opened platelet transfusion, and "dopamine agonist" opened the dopamine infusion page.
- The Expand all button and the search filter chips are taller, so they are easier to tap.

### Review status
- All drug content, including these 20 pages, is **pending pharmacist and clinician review**.

## [0.32.0] - 2026-12-22
### Added
- **Back up or move settings:** Settings, History and data has Export settings and Import settings. The file holds your preferences, saved hospitals and doctors with their letterheads, favourites and recent items, never patient details, so a new phone or a reinstall can get them back (Android backups do not include the app). On Android the file is saved where you choose with the system Save to picker. An import asks first, checks every value, refuses files that are not a backup or come from a newer app, and keeps your settings if the new ones do not fit.
- **The app is tested on Android emulators:** every push runs the APK on Android 8.0 (API 26) and Android 16 (API 36), and every release runs the signed APK on Android 15 before it is published: start, landscape, dark mode, Back from Home, restart and no crash, with screenshots kept on the run. A five-minute real-phone checklist is in docs/RELEASE-CHECKLIST.md.
- **Weight-based dose helpers for intubation drugs:** rocuronium (0.6–1.2 mg/kg; children 0.6 mg/kg), suxamethonium (1 mg/kg; infants and small children 2 mg/kg), ketamine (1–2 mg/kg; children's sedation 1.5–2 mg/kg), etomidate (0.3 mg/kg), fentanyl (2 micrograms/kg; children 1–3 micrograms/kg) and sugammadex (2, 4 or 16 mg/kg). Each shows the dose and the volume at the strength it names, with a reminder to check the vial; suxamethonium and ketamine name their other common strengths. Every helper's rule is now checked by the drug build, not only the original 14.

### Fixed
- **Children's dose helpers no longer give a dose for adult weights:** children's rules without a maximum (suxamethonium, rocuronium, ketamine, fentanyl, 3% saline) now stop at 50 kg and say to use the adult dose, the weight at which product information such as lacosamide's and paracetamol's switches to adult dosing. Suxamethonium is shown as the label gives it: 2 mg/kg for infants and small children, 1 mg/kg for older children. The drug build now refuses a children's rule with neither a maximum nor a weight limit.
- **Phenytoin loading is capped at 1800 mg** in the weight calculator and on its page, the maximum an NHS Scotland status epilepticus guideline uses. Before, 20 mg/kg had no cap, so 100 kg gave 2000 mg.

### Changed
- **The speed test runs on GitHub on every push** (tests.yml, perf job), with three new measures: first opening of a drug list, opening a drug page, and search once all content is loaded. The timings show on the run page.
- **README** brought up to date (status, latest release notes, file layout); the consistency check now fails if the README's version or release-notes link differs from the app version.


## [0.31.0] - 2026-12-18
### Changed
- **Score guides and consent pages fold too:** each score guide is one page of 14 folding sections with Overview open, and each consent procedure has four (Explain to the patient, Risks, Before you take consent, On paper) with Explain open. Expand all opens the rest. The sections you opened stay open when you go back, and a fresh visit starts closed again.

## [0.30.0] - 2026-12-18
### Added
- **A full page for every drug (252):** a short summary, then folding sections in the order of a printed drug reference: adult dosing by indication and route, children's dosing, kidney and liver, pregnancy and breastfeeding, how it works, side effects (common and serious), interactions, contraindications and warnings (with any boxed warning), how to give it, monitoring, all uses, related pages, points to verify and sources. Adult dosing starts open, and Expand all opens the rest. Page text loads when the drug is opened (content/drug-pages/). Written from cited labels and guidelines in the app's own words, pending pharmacist review.
- **Most asked in vivas:** each Exam & viva specialty now opens on ranked lists of the protocols, medicines and scores examiners ask about most, each opening the app's own page. The order is an editorial reading of the curricula, question banks and textbooks, pending review by the specialty editors.
- **30 new protocols (70 in all)** for viva-favourite subjects, among them ICH, myasthenic crisis, GBS, refractory status, aneurysmal SAH, the first hour of TBI, brain stem death certification (India), tetanus, pituitary apoplexy, EVD and shunt care, cord compression and cauda equina, chronic subdural haematoma, and neuro anaesthesia for craniotomy, aneurysm, posterior fossa, transsphenoidal, spine and neurointervention cases with neuromonitoring and TIVA.
- **19 new drugs** asked in vivas: temozolomide, bevacizumab, methotrexate, 5-ALA, indocyanine green, adenosine, papaverine, tirofiban, sufentanil, eculizumab, tacrolimus, amifampridine, deflazacort, corticotropin, apomorphine, primidone, penicillamine, trientine and zinc.

### Changed
- **Calmer pages:** protocol pages and exam notes use the same folding sections in place of tabs, with key points open first.

### Removed
- **Viva questions and answers** from Exam & viva. The revision notes keep their key points, pitfalls, Verify notes, links and sources.

## [0.29.0] - 2026-12-18
### Added
- **One search for everything:** the search on Home and Guide now finds drugs, protocols and calculators, consent procedures and exam topics as well as scores. Results are grouped by kind, the group with the best match comes first, each group shows five rows with Show all, and filter chips narrow to one kind. The Calculate tab still searches scores only.
- **Exam & viva** (new Home tile and Guide row): 147 commonly asked topics for neurology (38), neurosurgery (43), neuro anaesthesia (30) and neurocritical care (36). Each topic has key points, viva questions with tap-to-reveal answers, links to related scores, drugs and consent, and cited sources. Pending clinician review.
- **13 new scores and grades (104 in all):** SEDAN and DRAGON (stroke thrombolysis), Ottawa SAH Rule, VASOGRADE, PHASES, Boston criteria v2.0 for CAA, EGRIS (GBS ventilation), Simplified Apfel (PONV), RCRI, Modified Mallampati, Cormack-Lehane, and PECARN head injury rules for children under 2 and 2 years and over. A new **Neuro anaesthesia and perioperative** group holds the anaesthesia items.
- **80 new drug monographs (233 in all)** in new families: multiple sclerosis disease-modifying therapies, motor neurone disease, vitamins in neurology, antituberculosis, antiparasitic and antimalarial medicines, and antidotes, antivenom and toxicology, each citing a label or guideline and marked pending pharmacist review.
- **17 new protocols (41 in all):** acute ischaemic stroke reperfusion, cerebral venous thrombosis, TB meningitis, neurocysticercosis, encephalitis, Wernicke encephalopathy, MS and NMOSD relapse, tiered ICP management, acute spinal cord injury, neurotoxic snakebite and organophosphate poisoning, NMS and serotonin syndrome, perioperative antithrombotics, Parkinson's disease when nil by mouth, and a new **Neuro anaesthesia** group: malignant hyperthermia, awake craniotomy, PONV after craniotomy and venous air embolism. Points resting on general teaching carry a Verify note.

### Changed
- **Calmer Home:** a shorter header line and smaller tiles, three across on a phone, so all nine tiles fit on one screen. List rows show at most two lines of description.
- Search ties now keep each group's core scales first (for example Hunt & Hess before VASOGRADE).

### Fixed
- Text typed in the Home search box was white on white.
- A protocol with its own calculator (for example osmotherapy) showed the calculator twice in search results.

## [0.28.0] - 2026-12-17
### Added
- **14 new drug protocols (24 in all)**, each citing its sources and marked pending pharmacist review, with doses taken from the linked monograph pages so the two never disagree: pain after craniotomy and spine surgery; sedation and analgesia in the neuro ICU; intubation in brain injury and reversal of neuromuscular block; local anaesthetic doses and toxicity (LAST); opioid overdose and naloxone; blood pressure targets and vasopressors (TBI, spinal cord injury, ICH, SAH); potassium, magnesium and phosphate replacement; diabetes insipidus and SIADH after pituitary surgery; steroid cover and adrenal crisis; first antibiotics for meningitis and ventriculitis; acute migraine; neuropathic pain and spasticity; delirium and agitation; VTE prophylaxis and restarting anticoagulation. Points resting on general teaching carry a Verify note.

### Changed
- **Calmer design on every page except Home:** each score, guide, drug, protocol and consent page opens with a plain header and a row of tabs (for example Overview, Scoring, Results, More on a guide; Overview, Dosing, Safety, More on a drug), so one part shows at a time instead of a long stack of coloured sections. Sections are flat white blocks with thin rules; icons, numbered badges and tinted panels are gone from lists and guides. A tab remembers its place when you go back, and starts on the first tab when you open a page afresh.
- **Drug monographs are listed by family** (antiseizure, opioids, antimicrobials and so on), each family on its own page, in place of one long filtered list.
- **Consent pages** split into Explain, Risks, Checklist and Paper tabs; related procedures moved into the Explain tab.

### Fixed
- **The same point said twice on one page.** EVD's purpose said lowering pressure twice; it now reads "To drain fluid from the brain" and "To lower raised pressure inside the head". Three other consent purposes were fixed the same way (cyst shunt, lumbar infusion test, nerve and spinal cord stimulators), in English, Hindi, Marathi and Gujarati. 21 risks that repeated a broader risk on the same procedure (for example "weakness" beside "new weakness, numbness or speech problems") were removed from 17 procedures, and the consent build now refuses these pairs.
- **Drug pages:** 26 drugs no longer list the same effect, check or warning twice on one tab (for example "Other adverse effects" repeating the neurological effects above it). The More tab no longer repeats the mechanism from Overview or administration rows already shown under pharmacokinetics. Three protocol tables that only restated the key points were removed.
- **Score guides:** 42 points in 30 guides that repeated another point on the same tab were removed or reworded, mostly "When to use" boxes that restated the intended population (for example the Canadian C-Spine Rule, NEXUS and Modified Fisher) and common mistakes that repeated a confounder (for example ASPECTS and the plantar response).
- The new and reworded text is pending clinician review, and the Hindi, Marathi and Gujarati consent text pending review by native speakers.

## [0.27.0] - 2026-12-17
### Added
- **Check for updates** in Settings → About: reads the latest release number from the app's public GitHub release page and, when a newer version exists, shows its version and date with buttons to download the APK or read what is new. This is the only time the app goes online, and only when the button is tapped; the app now holds Android's INTERNET permission for it. Nothing about the user or patients is sent.
- **Editable operation name on consent and refusal / LAMA forms:** the standard name is filled in and can be changed to match the operation planned (approach, side, level). The edited name is used in the preview, Copy text and Print / PDF, and "Use the standard name" puts it back. Like every other detail typed on these forms it stays on the screen only.
- **123 new drug monographs (153 in all)**, each with doses checked against a cited label (DailyMed, UK SmPC) or guideline and marked pending pharmacist review:
  - **Antimicrobials:** ceftriaxone, cefuroxime, cefepime, ceftazidime, meropenem, piperacillin-tazobactam, vancomycin, linezolid, metronidazole, ampicillin, aciclovir, with separate CNS (meningitis and ventriculitis) doses.
  - **Corticosteroids:** prednisolone, fludrocortisone.
  - **Antiseizure medicines:** carbamazepine, oxcarbazepine, lamotrigine, topiramate, clobazam, clonazepam, brivaracetam.
  - **Outpatient neuro and spine:** pregabalin, gabapentin, amitriptyline, duloxetine, baclofen, tizanidine, acetazolamide, pantoprazole, ondansetron, aspirin, clopidogrel, atorvastatin.
  - **Paracetamol and NSAIDs:** paracetamol, ibuprofen, diclofenac, ketorolac, naproxen, etoricoxib, celecoxib.
  - **Opioids and reversal:** morphine, fentanyl, remifentanil, tramadol, tapentadol, naloxone.
  - **Sedatives, induction and anaesthetic agents:** dexmedetomidine, ketamine, etomidate, thiopental, sevoflurane.
  - **Local anaesthetics:** lidocaine, bupivacaine, ropivacaine.
  - **Paralytics and reversal:** rocuronium, suxamethonium, vecuronium, atracurium, cisatracurium, sugammadex, neostigmine, glycopyrronium.
  - **Fluids, electrolytes and glucose:** potassium chloride, phosphate, magnesium sulfate, calcium gluconate, sodium bicarbonate, tolvaptan, oral sodium chloride, furosemide, regular insulin, IV glucose, albumin.
  - **Pituitary and neuroendocrine:** cabergoline, bromocriptine, octreotide, lanreotide, pegvisomant, pasireotide, metyrapone, osilodrostat, levothyroxine.
  - **Vasopressors and inotropes:** noradrenaline, adrenaline, phenylephrine, vasopressin, dopamine, dobutamine, milrinone, ephedrine.
  - **Migraine and headache:** sumatriptan, rizatriptan, propranolol, flunarizine, candesartan, metoclopramide, prochlorperazine, erenumab, galcanezumab, onabotulinumtoxinA.
  - **More opioids and spine pain:** oxycodone, hydromorphone, buprenorphine, codeine, nortriptyline, capsaicin, methylcobalamin, tolperisone, thiocolchicoside, cyclobenzaprine.
  - **ICU:** heparin, enoxaparin, haloperidol, quetiapine, amiodarone, esmolol, hydralazine, lactulose.
  - **Parkinson's disease, dementia and resistant infection:** levodopa with carbidopa, donepezil, memantine, colistin, liposomal amphotericin B, fluconazole.

### Changed
- **About is organised into sections:** the app card with the installed version, Updates, What is inside (counts read from the content itself, so they never go stale), Privacy and safety, and More (release notes and source code, design system).

### Fixed
- **Dark mode no longer flashes light when printing:** pressing Print / PDF on a consent or refusal / LAMA form switched the whole app to the light theme for a moment before the print screen opened. The printed sheet already uses its own fixed black-on-white colours, so the theme is now left alone.

## [0.26.0] - 2026-12-16
### Added
- **CHA₂DS₂-VA score** (2024 ESC atrial fibrillation guideline): CHA₂DS₂-VASc without the sex category, 0–8, with the guideline's advice (score 1: consider anticoagulation; 2 or more: anticoagulation recommended). Listed under Stroke → Risk next to CHA₂DS₂-VASc, which now links to it. Pending clinician review like every score.

### Changed
- **Targets Android 16 (API 36)**, which Google Play requires for new apps and updates from 31 August 2026:
  - On Android 15 and later the app is drawn edge to edge; the page now sits inside the status bar, navigation bar, camera cut-out and keyboard, and the bar areas keep the theme colours.
  - On Android 16 the back gesture and button go through the new back callback, so open sheets and screens still close before the app is left.
- **Settings are no longer copied into Android backups** (`allowBackup` off), so hospital letterheads and other settings stay on the phone.
- **Every push now builds the APK** in CI, so a build problem shows before a release.

### Fixed
- **Lacosamide child dose:** the weight calculator now gives 50 mg twice daily from 50 kg, as the product information says. Before, it went up to 100 mg per dose for heavier children. A row for 50 kg or more was added to the children's dosing table.

## [0.25.1] - 2026-12-16
### Fixed
- **Settings stop saving after a large letterhead:** when a hospital letterhead image does not fit in device storage, the app now undoes that one change and keeps your other settings saving. Before, every later change (favourites, recents, theme) failed to save until the app was closed, and was then lost. The message now suggests cropping the image smaller or removing another header.

### Changed
- **All screen tests run on every push and before every release** (`tests/run_ui.sh`): shell, calculator, Home, library, guide, journey, consent, redesign and drugs. Before, CI ran only the drugs screen tests, and a release could publish without any screen test. Screenshots are kept when a screen test fails. The performance and layout audits are still run by hand.

## [0.25.0] - 2026-12-14
### Changed
- **Drugs is now two sections:**
  - **Clinical protocols & calculators:** the 10 guideline-based dosing protocols (steroids, status epilepticus, osmotherapy, reversal, stroke, neuromuscular emergencies, sodium, prophylaxis) and the 3 calculators, which now also open on their own pages.
  - **Drug monographs:** all 30 drugs, grouped by family (antiseizure, sedatives, osmotic agents, corticosteroids, haemostasis and reversal, thrombolytics, calcium-channel blockers and antihypertensives, immunotherapy, antimicrobials), with a family filter.
- **Links both ways:** drug names in protocol text and tables link to their monographs. Each monograph links to its protocols, drugs in the same family, related scores and consent procedures. Each calculator links to its protocol and drugs.
- **Drug pages redesigned** with one layout for all 30 drugs:
  - A header card shows the class, other names, specialty tags, review status, a plain-language summary and at-a-glance route, onset and half-life.
  - A bar of section shortcuts stays at the top while you scroll.
  - Each section folds away: Indications, Dosing, Dose calculator, Pharmacology, Administration, Safety and organ adjustment, Interactions, Monitoring, Related, References.
- **Indications cover every specialty, not only neurology:** grouped by area (for example cardiovascular, obstetrics, haematology, endocrine, psychiatry), each with a short qualifier such as "off-label", "second line" or a time window.
- **Alerts are quiet:**
  - Safety alerts (high-alert medicine, look-alike name, wrong route, boxed warning, pregnancy risk, dose-unit confusion) show as small indicators; tapping one opens the full alert, and Back closes it.
  - In lists, a drug with alerts shows a small mark instead of a coloured tag.
  - Calculator notices now show the same way.
  - Remaining notes are flatter, and "Limitations" in the guide contents is no longer highlighted.

### Fixed
- Long drug names and headings wrap at large text sizes; wide tables no longer cause sideways scrolling at 200% text.

### Review status
- All drug content, including the new indications and alerts, is **pending pharmacist and clinician review**.

## [0.24.0] - 2026-12-14
### Added
- **Drugs module (was "Medicines"):** 30 drug pages. 15 high-yield neuro drugs have full pages: mannitol, 3% hypertonic saline, levetiracetam, phenytoin, fosphenytoin, valproate, lacosamide (new), nimodipine, dexamethasone, tranexamic acid, alteplase, tenecteplase, midazolam, propofol and lorazepam.
  - **Header:** generic name, other names (brands), class, sub-specialty tags, review status badge, and a High-Alert / look-alike banner where ISMP lists the drug (for example concentrated saline, thrombolytics, midazolam, propofol, Cerebyx/Celebrex, nimodipine never IV, tranexamic acid never intrathecal).
  - **Clinical and dosing reference:** mechanism of action, neuro indications, adult loading and maintenance doses with maximums and rates, and paediatric weight-based references with adult caps.
  - **Weight-based helper:** type a weight to see the reference dose and volume (or pump rate in mL/h), with the maximum applied. The weight stays in the input only; it is never saved and is cleared when you leave the page.
  - **Administration and compatibility, Safety and organ adjustments** (kidney and liver tables, major neuro adverse effects), **Monitoring and pitfalls** (bedside targets, interactions, practical pitfalls, plain-language summary), and links to related scores and consent procedures.
  - The other 15 drugs keep detailed pharmacology pages (pharmacodynamics, pharmacokinetics, indications, doses by condition, contraindications, interactions, adverse effects, monitoring).
  - **References** fold away at the bottom of every topic and drug page; open them when needed.
- **Content pipeline:** drug content now lives in `content_src/drugs/` and is built by `build_drugs.py`, which refuses to build on missing fields, placeholder text, unknown references or broken links to scores and consent procedures. `tools/consistency_check.py` and CI check that the shipped file matches.
- **Tests:** `tests/drugs.test.py` (pages, search, banner, helper, no storage of the weight, phone tables) and `tests/engine/dosecalc.test.js` (dose arithmetic, caps, rates, bad input). Drug pages added to the screen audit.

### Fixed
- **Drug tables on phones:** tables with four or more columns (such as steroid equivalence) now show as one card per row instead of squeezed columns; words no longer split mid-word; two-column tables (such as reversal) fit the screen without sideways scrolling.
- The steroid converter's drop-down text no longer runs under its arrow.

### Review status
- Every drug page is marked **Pending review**. Doses and adjustments are drafted from the cited guidelines and product information and need pharmacist and clinician sign-off before clinical use.

## [0.23.2] - 2026-12-14
### Fixed
- **Copy and Share could fail silently:** where the clipboard was blocked or a share was cancelled, the error went unhandled and no message appeared. Copy now falls back to a second method and says "Copy failed" if both fail; a cancelled share is ignored.
- **Calculator memory leak:** each calculator you opened kept a hidden watcher alive after you left it. It is now released when you leave.
- **Android:** the app now pauses background work when you switch away (not during printing), releases the web view when closed, and no longer risks a crash if Android rotates or presses Back while the view is being torn down.

### Performance
- **Consent procedure pages open about 40–50% faster:** "How to put this on paper" and "Refusal / LAMA" are built only when you first open them (about 600 fewer elements on each page).
- **Typing in consent forms is about 35% lighter:** previews are redrawn only when visible and only when the text changed; a closed preview is updated when you open it.
- **Fewer layout passes everywhere:** the sliding-toggle tracker now reacts only to changes that can move a toggle, instead of every change on the page. Calculator taps update only the parts of the page that changed.
- **Fonts preloaded** for the first screen, so text no longer reflows when fonts arrive.

### Added
- **Search finds medicines:** searching on Home or Guide (e.g. "mannitol", "nimodipine") also lists matching medication-reference topics.

## [0.23.1] - 2026-12-14
### Changed
- Medication reference: the large yellow warning banner is gone from every page. A single one-line note stays on the list page, and "Verify" flags are now small grey text under the item.

## [0.23.0] - 2026-12-14
### Added
- **Medication reference** (Home tile "Medicines", and a Reference card on Guide): educational dosing ranges with the source cited on every point and table. Not a prescription; each page carries that warning.
  - Corticosteroids: equivalence table, dexamethasone for brain metastases, and where steroids are not recommended (TBI, chronic subdural, spinal cord injury). Includes a steroid equivalence converter.
  - Status epilepticus: benzodiazepines, second-line loading doses with maximums (ESETT / AES 2016), refractory infusions.
  - Seizure prophylaxis: TBI, aneurysmal SAH, ICH, brain metastases.
  - Phenytoin levels: reference ranges and albumin correction, with an estimate tool.
  - Osmotherapy: mannitol and hypertonic saline doses, solution sodium and osmolarity, mannitol volumes, and an osmolar-load tool.
  - Antithrombotic reversal and tranexamic acid (CRASH-3).
  - Cerebrovascular: nimodipine, ICH blood pressure, tenecteplase and alteplase (2026 AHA/ASA).
  - Neuromuscular: IVIg and plasma exchange for GBS and myasthenic crisis.
  - Severe hyponatraemia: 3% saline boluses and correction limits.
  - Surgical antibiotic prophylaxis (cefazolin).
- Values confirmed only from secondary material are marked "Verify" on screen.

### Changed
- Home now has eight tiles, two per row (Medicines added; Case notes no longer spans the row).

## [0.22.0] - 2026-12-14
### Added
- **Both-sides chart** for MRC power, reflexes, clonus, spasticity (Ashworth), House–Brackmann and plantar response. Switch between "One at a time" and "Both sides chart". The chart lists every site, with left and right columns and one grade per cell; save the whole chart to case notes in one tap. MRC power is charted by muscle group (shoulder abduction to ankle plantarflexion). Empty cells are not recorded, and the chart shows what is already saved.
- **Case notes grouped by site:** a score saved for several sites becomes one block, e.g. "Reflex grade – Biceps: L 2+, R 3+".
- **Evans index:** frontal horn width ÷ inner skull diameter on the same slice, with a measurement diagram. Bands follow Evans: ≤0.25 not enlarged, 0.26–0.30 borderline, >0.30 ventriculomegaly.
- **FOHR (frontal and occipital horn ratio):** (frontal + occipital) ÷ (2 × biparietal), with a diagram. Shows the reported normal value (about 0.37) without inventing a cut-off.
- **Pupils:** size in mm and light reaction (brisk, sluggish, fixed, or not assessable) for each eye. Gives the Pupil Reactivity Score used in GCS-P, and flags asymmetry ≥1 mm and a dilated pupil >4 mm (Brain Trauma Foundation definitions). Listed under Traumatic brain injury, Neurotrauma and Quick exam.

### Changed
- **Side and site are no longer asked twice:** in lateralised scores the separate Side, Reflex, Joint and Muscle fields are removed from the form; the "Record for" picker sets them.
- **Case notes block moved up:** it now sits straight under the result card, so you can save each site without scrolling.

## [0.21.0] - 2026-12-14
### Added
- **Measurement diagrams** in the calculator and the guide for four imaging scores, showing where the lines and calipers go:
  - **ICH volume (ABC/2):** A and B on the largest axial slice with B at 90° to A, and the slice stack for C with Kothari weights (1, ½, 0).
  - **Knosp:** coronal view with the medial tangent, intercarotid line and lateral tangent through the supraclinoid and cavernous ICA, and zones 0 to 4. The chosen grade's zone lights up.
  - **Meyerding:** the lower vertebra's endplate in quarters (I–IV, V beyond) and the back lower corner of the slipped vertebra. The chosen grade lights up.
  - **Anderson and D'Alonzo:** fracture levels at the tip, base and body of C2. The chosen type lights up.
- Typing A, B or C in ABC/2 highlights that line. The diagrams follow light and dark themes, carry a text description for screen readers, and are schematic, not to scale.

## [0.20.1] - 2026-12-14
### Added
- **Case-note sites:** scores graded one side at a time show a "Record for" grid under the result. MRC power shows left/right upper and lower limb. Reflexes, clonus and spasticity show side by reflex, joint or muscle. House–Brackmann and plantar response show left and right. Tap a site and save: the note is labelled for you, with no typing. Saved sites are ticked and show their grade; the others are marked "not saved". Nothing is required, so you record only what you examined. An extra label (e.g. "deltoid", "Day 2") is optional.
- **Refusal / LAMA:** a "Staff witness present" tick box. Untick it to leave out the witness signature block.

### Fixed
- **"More risks to add" would not close:** a panel inside an open section stayed open whatever you tapped. Each panel now opens and closes on its own.

## [0.20.0] - 2026-12-14
### Added
- **56 new consent procedures** (124 in all), each with purpose, the operation in simple words, complications and a suggested diagnosis in English, Hindi, Marathi and Gujarati, points for the resident, and the usual risks of refusing it:
  - neurotrauma and cranial access: exploratory burr holes, twist-drill / SEPS drainage, custom-implant cranioplasty, ONSF;
  - neuro-oncology: awake craniotomy with mapping, radiosurgery, LITT, Ommaya reservoir, pineal region surgery;
  - skull base: orbitozygomatic and far-lateral craniotomy, optic nerve decompression;
  - neurovascular: CEA, carotid stenting, EC–IC bypass, cavernoma, dural AV fistula, spinal vascular malformation, MMA embolisation;
  - CSF: VA / VPl shunt, subduroperitoneal / cystoperitoneal shunt, arachnoid cyst fenestration, lumbar infusion / tap test;
  - spine: ALIF, LLIF / XLIF / OLIF, thoracic corpectomy, intradural tumour, untethering, DREZ, sacrectomy / en bloc resection;
  - functional: VNS, RNS, intrathecal baclofen pump, SCS, PNS, temporal lobectomy / SAH, corpus callosotomy, hemispherotomy, thalamotomy / pallidotomy / capsulotomy;
  - peripheral nerve: ulnar transposition, radial tunnel / PIN, tarsal tunnel, thoracic outlet / suprascapular, brachial plexus surgery, temporal artery biopsy;
  - paediatric: encephalocele, endoscopic strip craniectomy / springs, ETV/CPC;
  - critical care: percutaneous tracheostomy, EVD removal / revision, brain oxygen (PbtO2) monitor;
  - new **Diagnostic & interventional neurology** section: EEG / video-EEG, EMG / NCS, polysomnography, botulinum toxin, carotid and transcranial Doppler.

### Changed
- **Re-sorted procedure list:** 12 sub-specialties, each split into smaller groups (for example Lumbar, Spinal tumours and Spinal cord under Spine; Stimulators and pumps under Functional).
- ICP monitor moved to Critical care. Tracheostomy is now "Surgical (open) tracheostomy", with percutaneous tracheostomy listed separately. Ventricular shunt is now the VP shunt; atrial and pleural shunts, with their own risks, have their own entry.

### Notes
- The new procedures have no frequency bands, because the reference forms do not cover them. All new non-English wording needs review by native-speaking clinicians.

## [0.19.4] - 2026-12-14
### Fixed
- **PDF margins:** the printed sheet now has its own 14 mm margins on every page and a fixed A4 width, so text no longer runs to the paper's edge or gets cut off on the right.
- **Search bar:** on Calculate, Guide and Consent it stayed half-shrunk as an empty box at the top of the page. It now stays full until you scroll, never shrinks while you are typing, and the Home compact bar appears as soon as the header scrolls away.
- **Home:** removed the large "All Home sections are hidden" card under the tiles.
- **Tick-box rows:** the box and its text sit side by side, with the text wrapping in its own column.
- **Refusal / LAMA panel:** fewer nested frames, so the risk lists no longer show stacked borders down the sides.

## [0.19.3] - 2026-12-14
### Added
- **Docking search:** as you scroll down Calculate, Guide or Consent, the search bar shrinks away and a magnifier appears beside Settings. Tapping it scrolls back up and puts the cursor in the search box. On Home, a compact bar (logo, magnifier, Settings) slides in once the header has scrolled away.

### Changed
- **Refusal / LAMA risks:** the usual risks for the procedure are listed first and ticked. All the others sit in a closed "More risks to add" panel, grouped under Brain; Spine, nerves and pain; Infection and fluid leaks; Breathing, feeding and the body; Diagnosis and care; and General. Each risk is a tidy row.
- **Language picker:** it is now on each procedure page only, not at the top of the Consent section.
- **Result bar on calculators:** a rounded floating card above the navigation bar, matching its shape.
- **Paper preview:** the coloured strip at the top is removed, leaving an even sheet of paper.

### Fixed
- **Bottom navigation animation:** the new tab's gold background briefly flashed before the pill slid, so two tabs looked selected. Now only the sliding pill moves.
- **Lines split across pages:** printed text no longer breaks mid-line across pages. Lists are laid out so a page break falls between lines, and paragraphs are not split at the bottom of a page.
- **Empty "alternatives discussed":** when left empty, this line is left out of the preview, the copied text and the PDF.

## [0.19.2] - 2026-12-14
### Fixed
- **Blanks on the printed sheet** (for example, "alternatives discussed" when left empty) are now neat writing lines with a small grey hint. They sit on the same line as the sentence, and the full stop follows the line.

## [0.19.1] - 2026-12-14
Print margins, animations, titles and the consent preview.

### Fixed
- **PDF margins:** in the dark theme, the page margins printed in the app's background colour. Printing now always uses a white page: the app switches to the light theme and a white background while printing, then restores your theme.
- **Sliding animations:** the gold thumb on toggles (including the consent language) and the bottom navigation pill now slide smoothly on phones. Previously the app cut the slide short on its next update.
- **Consent preview:** all four corners are evenly rounded, with a navy strip along the top.

### Changed
- **Titles, corrected in every language:**
  - English: "Consent for Operation", "Informed Refusal of Treatment", "Leaving Against Medical Advice (LAMA)".
  - Gujarati: "ઓપરેશન માટે સંમતિપત્ર".
  - Hindi and Marathi: the refusal and LAMA titles are now declarations (घोषणा-पत्र / घोषणापत्र), for example:
    - "सलाह दिए गए इलाज से इनकार का घोषणा-पत्र";
    - "वैद्यकीय सल्ल्याविरुद्ध रुग्णालय सोडण्याचे घोषणापत्र (LAMA)".
- **Preview marking:**
  - The title is bold and centred with a short gold rule, not underlined.
  - Details from the form are shown in bold on a soft blue mark instead of heavy underlines.
  - Blanks keep a soft yellow mark.
- **More motion** (all of it switches off if the phone asks for reduced motion):
  - Home tiles fade in one after another.
  - Buttons, cards and chips press in slightly.
  - Toasts slide up.
  - Switches move more smoothly.
  - Hidden form fields (interpreter, relatives, who decided) ease in.

## [0.19.0] - 2026-12-13
Settings pages, a sliding navigation bar, a header cropper and print fixes.

### Added
- **Crop the hospital header:** choosing a header image opens a cropper. Drag the box over the letterhead and drag a corner to resize, or keep the whole image.
- **Sliding navigation bar:** the gold pill slides between Home, Calculate, Guide and Consent when you change tab.

### Changed
- **Settings is organised into pages**, each opened from a list:
  - Appearance;
  - Home and startup;
  - Favourites;
  - Score groups;
  - Consent forms (languages, hospitals with their headers, doctors);
  - History and data;
  - About.
- **Previews look like paper:** "How to put this on paper" and the refusal / LAMA previews sit on a cream sheet with a navy top edge, so they stand apart from the app in both themes.
- **Hospital and doctor fields:** the label and the Saved / Type toggle share one row, with more space between fields.

### Fixed
- **Patient's name:** the name box was hidden behind the title dropdown, so the name could not be typed. The title is now a small dropdown beside the name box.
- **Print margins in dark theme:** the margins printed in dark colours when the app used the dark theme. Printing now always uses a white page.

## [0.18.0] - 2026-12-13
Home, sliding toggles, a calmer dark theme, a redesigned print sheet, saved names and case-note labels.

### Added
- **Recents tile:** recently used calculators, viewed guides and opened consents, each with the time. Only the item and the time are kept, never inputs or names.
- **Settings → Consent forms: hospitals and doctors.**
  - Save hospital and doctor names, and choose a default for each. The defaults are filled in on new forms.
  - On the consent and refusal forms, a **Saved / Type** toggle picks a name from the list or lets you type one.
  - Only these names are saved, never patients' details.
- **Refusal / LAMA, procedure-specific risks:** 31 risks of refusing or delaying, in all four languages.
  - Each of the 68 procedures has its own risks ticked by default and listed first, for example:
    - EVD: hydrocephalus, coma, brain herniation, loss of vision and death;
    - aneurysm: re-bleeding, stroke and hydrocephalus;
    - tracheostomy: airway, aspiration and breathing.
  - Any risk can be ticked or unticked.
- **Hospital letterheads:** each saved hospital can have its own header image, uploaded in Settings → Consent forms (PNG or JPEG; scaled and stored on the device as part of the settings). Choosing that hospital on the form prints its header at the top of the PDF.
- **Case notes:**
  - an optional label per score, so the same score can be kept once per limb, side or time (for example, MRC power for each limb);
  - an option to include each item of the score;
  - a free-text "Other notes" box (power, pupils, plantars and similar). It stays in memory only.

### Changed
- **Home:**
  - The favourites and recents lists below the tiles are removed; they open from the Favourites and Recents tiles.
  - Home shows the tiles, then priority groups and priority scores.
- **One sliding toggle style across the app:**
  - consent language;
  - Calculate / Guide;
  - appearance and startup screen;
  - who is signing;
  - refusal or LAMA;
  - who decided;
  - Saved / Type;
  - yes / no inputs.

  The gold thumb slides when you tap. With reduced motion, it moves without animation.
- The "Check the Hindi / Marathi / Gujarati wording" note is removed from the consent pages.
- **Complications** are listed most common first: common, uncommon, rare, then not stated, within each group.
- **Dark theme** is lighter and calmer: a slate-navy page, a brighter navy header, blue-grey tiles and softer semantic colours.
- **Printed sheet (PDF):**
  - Proper page margins, including on Android's print service.
  - The hospital's letterhead (if uploaded), then a tinted details band with space for the hospital name, patient name, UHID / patient ID, ward / bed no. and date. The hospital and patient names are filled in when known.
  - A navy title with a gold rule; tinted boxes around the purpose and the complications (and, on the refusal form, the risks and warning signs); numbered lists in two columns for long lists.
  - **Dr.** and the patient's title in bold.
  - One tinted card per signer instead of a table, with generous space for name and signature. Relation appears only for relatives and the interpreter.
  - Tints print in colour or grey; the layout reads well in black and white.
  - The "Prepared with…" and "approved form" footer is removed.

## [0.17.0] - 2026-12-13
Redesign ("Island"), print and PDF, refusal of treatment / LAMA records, and case notes.

### Added
- **New look, light and dark:** the Island logo and app icon, a navy header with contour lines, the "Your pocket neuro companion." headline, and a floating capsule navigation bar. Settings has System, Light and Dark.
- **Fonts, bundled for offline use:** Poppins for headings, Noto Sans for body text (the same family as the Hindi, Marathi and Gujarati text), and Bebas Neue for the INSULA wordmark.
- **Home tiles:** Calculate, Guide, Consent, Quick exam, Case notes and Favourites. Tiles show headings only and give press feedback, and each section opens with a zoom out of the tapped tile. With reduced motion switched on, sections open without the zoom.
- **Case notes:** add any completed score with "Add to case notes", then copy or share one note for the admission sheet (for example GCS, Marshall, Rotterdam and ISS). A recalculated score replaces its earlier line. Case notes are kept in memory only and cleared by Clear (with Undo) or when the app closes.
- **Favourites screen:** your favourite scores and guides together in one place.
- **Consent, Print / PDF:** an A4 sheet laid out as a hospital consent addendum, with fields for hospital, UHID, IPD no. and ward / bed, the full text in the chosen language, and a signature table (name, relation, signature, date, time). The sheet is built only when you print and removed afterwards; Android's print service offers Save as PDF.
- **Consent, relatives signing:** choose 1–4 relatives. The preview, the copied text and the printed sheet then show one signature row per relative, numbered when there is more than one.
- **Refusal of treatment / LAMA:** on every procedure page, in all four languages, built on the same Samira Kohli principles as the consent. The record covers:
  - the diagnosis, the treatment advised and why, and whether it is urgent;
  - the risks of refusing or delaying it (ticked by default to suit the sub-specialty and editable, with space for other risks), and the alternatives discussed;
  - who decided (the patient, or a named relative when the patient cannot decide);
  - the decision itself (refusal, or leaving against medical advice);
  - the right to change the decision and be treated on return, the warning signs to come back for, and a written summary given (LAMA);
  - an optional reason, the interpreter, the doctor's declaration and signatures (with a staff witness);
  - a "Refused to sign, witnessed by" line.

  The printed sheet adds a doctor's note for informing the senior and for MLC / police intimation. There is no liability-waiver wording.
- **Settings, consent languages:** switch each consent language on or off. At least one always stays on, and languages added in future updates will appear here.

### Changed
- **Consent language picker:** a single sliding toggle, with a gold thumb that slides to the chosen language.
- **Complications:** each has a coloured dot on the left (common, uncommon, rare, or frequency not stated), with a key at the end of the list. Screen readers read each dot's meaning aloud.
- **Result cards:** a bolder, full-width coloured header with a larger number.

### Notes
- All refusal / LAMA wording in Hindi, Marathi and Gujarati is new and needs review by native-speaking clinicians, like the rest of the consent text.
- Typed names, case notes and printed sheets are never written to device storage.

## [0.16.0] - 2026-12-13
Consent guide: name titles and natively written descriptions.

### Added
- **Doctor's name** has a fixed "Dr." in front. It appears as Dr. / डॉ. / ડૉ. in the consent text and in the doctor's signature line.
- **Patient's title:** Mr., Mrs., Ms., Miss, Master, Baby, Baby of, Dr. Shown in the chosen language (for example श्री / श्रीमती / कु., શ્રી / શ્રીમતી) in the consent text and the patient's signature line.

### Changed
- **Diagnosis and "operation in simple words" are rewritten for all 68 procedures in Hindi, Marathi and Gujarati** the way each language describes the condition to a family, not word-for-word from English. For example, Hindi "दिमाग में पानी भर जाना (Hydrocephalus)" instead of a literal translation, and Marathi "मेंदूची अर्धी कवटी काढली जाते…".
- Hindi and Marathi complication wording uses everyday words, for example:
  - Hindi: दिमाग for मस्तिष्क, "रीढ़ की मुख्य नस" for मेरुरज्जु, "दिमाग की झिल्ली में संक्रमण" for मस्तिष्कावरण शोथ;
  - Marathi: "मणक्यातील मुख्य नस" for मज्जारज्जू.

### Notes
- All Hindi, Marathi and Gujarati wording still needs review by native-speaking clinicians.

## [0.15.0] - 2026-12-13
Consent guide: fill-in form, clinical terms and grouped procedures.

### Added
- **How to put this on paper:** a form to fill in:
  - doctor's name, patient's name and side / level;
  - the diagnosis in simple words (prefilled for each procedure in the chosen language, editable);
  - the operation in simple words;
  - who is signing (patient, relatives or both), which also sets the right "I / We" wording in each language;
  - checkboxes for emergency, interpreter (language, name, relation), witness, blood transfusion and additional procedure.

  A live preview updates as you type; **Copy text** copies the completed consent. Typed details are never saved on the device.
- Translabyrinthine approach for CP angle tumour (next to retrosigmoid), anterior cervical corpectomy (ACCF), and cervical laminectomy with posterior fusion: 68 procedures.
- Procedures are grouped inside each sub-specialty so related variants sit together, and each procedure page links to the others in its group.

### Changed
- Every complication now gives simple words with the clinical term in brackets, for example:
  - "Need for another operation (re-surgery)";
  - "Low blood sodium (hyponatraemia)";
  - "Blood clot in the leg veins (deep vein thrombosis, DVT), which can travel to the lungs (pulmonary embolism, PE)";
  - "Wound breakdown (wound dehiscence)";
  - "Chest infection (pneumonia) or partial collapse of the lung (atelectasis)";
  - windpipe (trachea), food pipe (oesophagus).

  Hindi, Marathi and Gujarati lines carry the English clinical term too.
- No sources are shown in the consent section.
- Layout: collapsible sections have proper inner padding. Frequency tags sit beside each complication. Bullets are now dots instead of checkbox-like squares.

## [0.14.0] - 2026-12-13
Consent guide: 65 procedures. Critical care procedures added, and gaps filled.

### Added
- **Critical care procedures** (renamed from Neurocritical care): lumbar puncture, central venous catheter, arterial line, urinary catheterisation, endotracheal intubation and mechanical ventilation, nasogastric / orogastric tube, intercostal chest drain, therapeutic plasma exchange, blood and blood product transfusion, plus tracheostomy.
- **Neurosurgical procedures that were missing:**
  - cranioplasty and posterior fixation for spinal fracture (Neurotrauma);
  - retrosigmoid craniotomy for CP angle tumour (Skull base);
  - endovascular coiling, diagnostic cerebral angiography (DSA), mechanical thrombectomy and AVM excision (Neurovascular);
  - lumbar drain (CSF);
  - craniovertebral junction fixation and vertebroplasty / kyphoplasty (Spine);
  - epilepsy surgery (Functional).
- **New Paediatric neurosurgery group:** myelomeningocele repair, craniosynostosis surgery.
- Every new procedure has aims, a plain-language description, complications and the paper pattern in English, Hindi, Marathi and Gujarati, plus points to remember.

### Changed
- Complications added to existing procedures, including:
  - diabetes insipidus and carotid injury (transsphenoidal);
  - intraoperative rupture, vasospasm and hydrocephalus (clipping);
  - Horner's syndrome (ACDF);
  - C5 palsy (cervical laminectomy, laminoplasty);
  - over-drainage and abdominal problems (shunt);
  - hearing loss and facial weakness (MVD, skull base);
  - tracheal stenosis (tracheostomy).
  
  The full list is in docs/CONSENT.md.

### Notes
- New content uses standard clinical references (listed in docs/CONSENT.md) and needs consultant review. All non-English wording needs review by native speakers.

## [0.13.1] - 2026-12-13
Tracheostomy consent completed.

### Changed
- Tracheostomy now also lists injury to the food pipe, injury to the windpipe or a fistula, breathing failure, no improvement in the current condition, wound breakdown, need for another operation, and the standard intensive care, ventilator, rehabilitation, anaesthesia and position items (22 complications in all 4 languages). These come from a second tracheostomy draft; its brain and spine items are not included.
- Removed the untitled draft with hydrocephalus and quadriplegia, at the department's request.

## [0.13.0] - 2026-12-13
Consent guide: what to explain and how to write it, for 43 neurosurgical procedures in English, Hindi, Marathi and Gujarati.

### Added
- **Consent tab** (fourth tab): 10 sub-specialties (Neurotrauma, Neuro-oncology, Skull base & pituitary, Neurovascular, CSF & hydrocephalus, Spine, Functional & pain, Peripheral nerve & biopsy, Neurocritical care, General templates). Tap one to see its procedures.
- **Procedure page:**
  - Language picker (English · हिन्दी · मराठी · ગુજરાતી), remembered on the device.
  - What to explain: purpose and a plain-language description.
  - Complications in the chosen language with English underneath. Procedure-specific complications come first, then those common to most operations. Common / Uncommon / Rare bands are shown where the reference form gives them.
  - Points for this procedure.
  - A "Don't forget" checklist.
  - **How to put this on paper:** the complete sentence pattern in the chosen language, with highlighted placeholders, the full risk list, procedure-specific sentences and a signature block, plus Copy text.
- **Before you take consent:** who consents, what to explain, what to record and what not to write. Based on Samira Kohli v. Dr Prabha Manchanda (Supreme Court of India, 2008).
- Search across procedures by name, alias or sub-specialty. Consent can be the startup screen.
- Extensible language registry: adding a language is a content change. The build refuses missing strings and any patient or doctor name from the source drafts.
- `tests/consent.test.py`: every procedure in every language, the paper pattern, copy, search, navigation and persistence. Consent screens were added to the accessibility audit.

### Notes
- Built from the department's consent drafts and 31 reference hospital consent forms. The sentence pattern is rewritten, not copied from the drafts. Liability-waiver and "no complaints" sentences are left out. Unsourced percentages are not shown. See docs/CONSENT.md.
- All Hindi, Marathi and Gujarati wording needs review by native-speaking clinicians before use with patients. It is a teaching aid, not a consent form.
- Two untitled drafts were not built: their procedure names are needed.

## [0.12.1] - 2026-10-13
Result screen polish: aligned scale meters and collapsible sections.

### Changed
- **Scale meters aligned.** The bar segments and their range labels now share one grid, so each label sits centred under its own segment (GOSE, GCS, mRS, SINS and every other meter). The ▲ marker sits inside the active segment, and narrow bands keep a minimum width so their labels stay readable.
- **Collapsible result sections.** Breakdown, Interpretation, Clinical context, Important considerations, Limitations, Confounders and "What it does not tell you" are now cards. Each heading is a full-width button with an icon, an item count, an "Important" flag where it applies, and a chevron. Tapping the heading opens or closes the section with a smooth animation (instant under reduced motion). These replace the separate "Show N more / Show fewer" links.
- Sections that hold an important or result-specific item always start open; the others start closed, so the result screen is shorter and easier to scan. Your open or closed choice is kept while you change inputs.
- Headings expose `aria-expanded` and `aria-controls`; collapsed content is hidden from screen readers and keyboard focus.

### Tests
- New checks: meter labels centred on their segments; the heading chevron expands and collapses sections; no important card starts hidden. Engine 445/445; UI suites and the accessibility audit pass (0 findings).

## [0.12.0] - 2026-10-13
Viva-yield expansion: 37 new licence-free scores and grades (87 in total).

### Added
- **Stroke:** TOAST, Oxfordshire (Bamford), CHA₂DS₂-VASc, HAS-BLED, mTICI, ASITN/SIR collateral grade, Fazekas.
- **ICH:** ICH volume (ABC/2), BAT score.
- **Vascular neurosurgery:** Suzuki moyamoya stages, Raymond-Roy occlusion classes.
- **Neurotrauma and spine trauma:** Canadian CT Head Rule, NEXUS, Canadian C-spine Rule, SLIC, TLICS, Anderson-D'Alonzo, Levine-Edwards.
- **Degenerative spine:** Pfirrmann, Modic, Meyerding, Schizas.
- **Neuro-oncology:** Koos, Simpson grade, Knosp (modified, 3A/3B), Hardy (with Wilson's extrasellar stages), Lansky.
- **Neurocritical care:** STESS, cerebral perfusion pressure (CPP), calculated osmolality and osmolar gap (SI or US units).
- **General neurology (new group):** Hoehn & Yahr (original 1967), GBS disability scale, EGOS, MGFA clinical classification.
- **Other:** Chiari types I–IV, Seddon and Sunderland nerve injury classifications.
- New item type **Decision rule** (Canadian CT Head, NEXUS, Canadian C-spine) and a **Measurement** result type (ICH volume, CPP, osmolality).
- Sub-sections in the Stroke, Spine and Neuro-oncology groups; new Peripheral nerve section in Neurosurgical Examination & Grades.
- 116 new hand-calculated test cases; the calculation audit and engine tests now cover decimal and unit-based inputs.

### Not built (recorded as withheld with the reason)
- Licensing: AO Spine classifications, EDSS, ALSFRS-R, CAM-ICU.
- Version or verification: Paediatric GCS, EMSE.
- Scope: RANO, McDonald 2017, WHO CNS5 grading table, brain death checklist.

### Notes
- Checked against sources before implementation; flagged items are listed in the medical content audit. Still not clinically ready.

## [0.11.0] - 2026-10-08
Scores & Grades: item types, quick groups and a consistency clean-up.

### Added
- **Item types.** Every item is labelled **Score**, **Grade**, **Classification** or **Measurement** on its card, detail page and guide. Grades such as MRC 0–5 and House-Brackmann are no longer presented as scores. Types are searchable (e.g. "grade").
- **Quick groups**, shown above the Scores & Grades groups and on Home by default:
  - Quick Clinical Examination: GCS, MRC power, House-Brackmann, reflex grade, Modified Ashworth
  - Neurotrauma: GCS, GCS-P, Marshall, Rotterdam, ISS
  - Vascular: Hunt & Hess, WFNS, Modified Fisher, Spetzler-Martin, Borden, Cognard
- Home shows priority groups first. New installs start with the three quick groups; they can be removed or reordered in Settings.
- `tools/consistency_check.py` (run in CI and before every release): fails if the catalogue, shipped JSON, related links, groups, fixtures, audit evidence or app defaults disagree.
- Release workflow: a push to `main` with a new `versionName` (or a pushed `v*` tag) builds, tests, signs and publishes the APK to GitHub Releases as the latest release.

### Changed
- **Optional inputs reviewed.** Descriptive details (side, muscle group, reflex, joint, beat count, follow-up) are grouped under "Details for your note". They are left out of the breakdown when not entered, never change the result, and are listed separately in the guide, not as scoring components. Long detail lists use a dropdown. Optional inputs that do change the result (Lawton-Young's Spetzler-Martin grade, ILAE class 1a, Borden subtype, Modified Tardieu R1) stay with the scored inputs and say what they add.
- Guides name the table column by what it holds (Points, Grade, Class or Code), drop a code column that only repeats the option, and give ranges as clinicians read them (MAS 0–4, Cognard I–V, plantar response "4 categories"), not internal ordinal numbers. The result card uses the same ranges.
- Group and list counts say "items" instead of "scores".

### Fixed
- **RASS state made consistent.** RASS is withheld for licensing. Its verified content had stayed inside the built library with a licensing note saying "no restrictions identified", while the catalogue listed it as withheld. It now lives only in `content_src/withheld.py` (never built), with its licensing note corrected. Its tests moved to `tests/engine/fixtures-withheld/`, and related links and the audit treat it as withheld. No RASS JSON ships.
- Removed links and cluster entries pointing to withheld scores from the related-score source, plus the "sedation" search keyword (no sedation scale ships). Removed the single-member "Spinal cord injury" cluster.
- Home test race (seeding storage before the first load finished).

## [0.10.0] - 2026-10-08
Neurosurgical Examination & Grades. Under-review scores removed from the app.

### Added
- **Neurosurgical Examination & Grades** group, split into sub-sections, with 16 newly implemented items (each with Calculator, Guide, sources, limitations, common errors and hand-checked tests):
  - Motor: MRC muscle power (0–5), MRC sum score (0–60, with the <48 ICU-acquired weakness threshold)
  - Reflexes: deep tendon reflex grade (NINDS Myotatic Reflex Scale, 0–4+), clonus (absent / unsustained / sustained), plantar response
  - Tone and spasticity: Modified Ashworth Scale, Modified Tardieu Scale (X, R1, R2, R2−R1)
  - Facial nerve: House-Brackmann I–VI
  - Hearing and CPA: Gardner-Robertson I–V
  - Vascular neurosurgery: Spetzler-Martin, Lawton-Young supplementary grade (with combined Supp-SM), Borden, Cognard
  - Neurotrauma: Markwalder chronic SDH grade (also listed under Traumatic brain injury)
  - Functional and neuro-oncology: KPS and ECOG (existing scores, cross-listed, unchanged)
  - Epilepsy surgery: Engel, ILAE outcome (with class 1a)
- New result type **Examination grade**: describes a bedside finding, not a prognosis.
- Category groups can have sub-sections and can list scores from other groups. Search, favourites and recent items work for every listed score.
- Future queue with catalogue IDs reserved (not shown in the app): Helsinki CT, Stockholm CT, IMPACT, CRASH, SCIM III, WISCI II, RPA, Evans Index, FOHR.
- `CHANGELOG.md` and release notes in `docs/releases/`.

### Changed
- The Calculate and Guide lists are headed **Scores & Grades**.
- The catalogue lists implemented scores only. Scores that are not implemented are kept in `catalog.json → withheld` with the reason, and are not shown.
- Gardner-Robertson reports both classes when the pure-tone average and speech discrimination fall in different classes, because published rules conflict.

### Removed (from the app)
- Under-review cards, badges and banners.
- FOUR, Modified Graeb, ASIA/AIS (ISNCSCI), ODI, Tokuhashi (1990), RASS, JOA, SOFA-2 and DS-GPA. Reasons are kept in the catalogue and audit.
- Related-score links to those scores, and stale "(under review)" labels.

### Not implemented
- Sunnybrook Facial Grading System: item points not confirmed from a primary source, the stated range does not match its weights, and licensing is unclear.

### Fixed
- The formula line no longer shows "=" when the result is not a sum (Modified Tardieu, TRISS).
- The calculation audit now tests optional inputs left blank and states that share a total.

### Notes
- This APK is signed with a new key. Uninstall earlier versions before installing.
- Tests: engine 328/328 (72 new hand-calculated cases); calculation audit 50 scores, about 1.04 million combinations, 0 issues; all UI suites pass.

## [0.9.2] - 2026-10-02
### Added
- TRISS (1995 MTOS coefficients), original SOFA (Sepsis-3 table), Graeb (1982), FAST-ED, mJOA (Benzel 1991), original GPA (Sperduto 2008).
- CI workflow: rebuild content, engine tests and calculation audit on every push.
### Fixed
- Score detail badge bug.
### Notes
- Revised Tokuhashi: conflicting reproductions of the vertebral-body item are flagged in the calculator. Scoring unchanged pending review.
- Audit evidence (2026-10-08): textbook corroboration recorded for Graeb, mJOA bands and SOFA.

## [0.9.1] - 2026-10-02
### Added
- Medical content audit: per-score evidence ledger, calculation audit across all input combinations, and a list of issues needing clinician review. Status set to **not clinically ready**.
### Changed
- RASS held back pending licensing review. GCS-P severe band labelled as not defined in the original publication.

## [0.9.0] - 2026-10-02
### Added
- Final UX and performance: responsive layouts (phone, tablet, landscape), 200% text, high-contrast tokens, larger touch targets, result bar, undoable reset.
- Accessibility audit (585 renders), performance tests under 4× CPU throttle, full user-journey tests.

## [0.8.0] - 2026-10-02
### Added
- Guide experience: 14 standard sections per score, related-score clusters, Guide ↔ Calculate navigation, guide search.

## [0.7.0] - 2026-10-02
### Added
- Library expansion to 29 implemented scores, each verified against cited sources; content audit generated from shipped data.

## [0.6.0] - 2026-10-02
### Added
- Personalized Home: favourite scores and guides, recent items, priority scores and groups, reorderable and hideable sections.

## [0.5.0] - 2026-10-02
### Added
- Clinical insight engine: result → interpretation → context → considerations → limitations → confounders, with tone policies per result type.

## [0.4.0] - 2026-10-01
### Added
- Fully implemented GCS, NIHSS, mRS and SINS. New logo.

## [0.3.0] - 2026-10-01
### Added
- Data-driven score engine (safe expression language, input types, not-testable handling, result model).

## [0.2.0] - 2026-10-01
### Added
- App shell and design system: Home, Calculate, Guide, Settings; themes; offline-first WebView shell; Gradle-free APK build.
