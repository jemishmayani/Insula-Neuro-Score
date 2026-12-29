# Consent guide

A teaching aid for residents taking consent for neurosurgical procedures. It is **not** a consent form and does not replace the hospital's approved form or consent policy. **Not reviewed:** all Hindi, Marathi and Gujarati wording needs review by native-speaking clinicians before use with patients.

## What the resident sees

Consent tab → sub-specialty → procedure → procedure page:

1. **Language for the patient:** English, हिन्दी, मराठी, ગુજરાતી (remembered on the device).
2. **What to explain:** the purpose of the operation and a description in simple words.
3. **Complications to explain:** procedure-specific complications first, then those common to most operations. Each is shown in the chosen language with the English underneath. A Common / Uncommon / Rare band is shown where the reference hospital form gives one.
4. **Points for this procedure** (English).
5. **Don't forget:** the general checklist (who consents, what to explain, recording, what not to write).
6. **How to put this on paper:** the complete sentence pattern in the chosen language. It covers the diagnosis statement, need, operation name, simple description, purpose, full risk list, procedure-specific sentences, no-guarantee, alternatives and the result of not operating, extension of consent, blood, anaesthesia, questions answered, consent, interpreter (if used), and the doctor's declaration. It ends with a signature block (patient, two relatives, witness, interpreter, doctor: name, relation, signature, date, time). Placeholders are highlighted. **Copy text** copies the whole pattern.

## Sub-specialties and procedures (124)

Re-sorted in v0.20.0 into 12 sub-specialties, each split into groups. Since v0.42.0 a frequency label (common / uncommon / rare) is shown only when a named study of that operation supports it. These are listed in `content_src/consent/figures.py`. The labels taken from the reference hospital forms were removed.

| Sub-specialty | Procedures |
|---|---|
| Neurotrauma & cranial access | *Haematoma:* Burr hole evacuation of haematoma; Twist-drill craniostomy / subdural evacuating port system (SEPS); Craniotomy and evacuation of intracranial haematoma; Decompressive craniectomy with evacuation of haematoma and duraplasty; Exploratory burr holes (diagnostic trephination)<br>*Skull fracture and face:* Elevation of depressed skull fracture ± evacuation of haematoma and duraplasty; Craniotomy, excision of depressed fracture, duraplasty and skull base reconstruction; Pan-facial fracture fixation<br>*Skull repair:* Cranioplasty (replacement of skull bone or implant); Cranioplasty with a custom implant (PEEK, titanium mesh or PMMA)<br>*Vision:* Optic nerve sheath fenestration (ONSF)<br>*Spinal injury:* Posterior stabilisation (fixation) for spinal fracture ± decompression |
| Neuro-oncology | *Tumour removal:* Craniotomy and resection of intrinsic brain lesion; Awake craniotomy with brain mapping; Posterior fossa craniotomy for tumour excision with duraplasty; Pineal region surgery (supracerebellar infratentorial or occipital transtentorial approach)<br>*Biopsy:* Biopsy of brain lesion (stereotactic or open)<br>*Without open surgery:* Stereotactic radiosurgery (Gamma Knife, CyberKnife or LINAC); Laser interstitial thermal therapy (LITT)<br>*Drug delivery:* Ommaya reservoir placement |
| Skull base & pituitary | *Cerebellopontine angle:* Retrosigmoid craniotomy for cerebellopontine angle tumour (e.g. vestibular schwannoma); Translabyrinthine approach for cerebellopontine angle tumour<br>*Pituitary and skull base:* Transsphenoidal (endoscopic) removal of pituitary tumour; Skull base surgery and excision of tumour with duraplasty<br>*Skull base approaches:* Orbitozygomatic (OZ) craniotomy; Far-lateral craniotomy<br>*Optic nerve:* Optic nerve decompression (transcranial or endoscopic)<br>*CSF leak repair:* Endoscopic repair of CSF leak (CSF rhinorrhoea); Craniotomy and repair of anterior cranial fossa floor |
| Neurovascular & endovascular | *Aneurysm:* Craniotomy and clipping of cerebral aneurysm; Endovascular coiling of aneurysm; Transnasal / transoral retrieval of dislodged aneurysm coil ± craniotomy<br>*Stroke and carotid:* Mechanical thrombectomy for acute ischaemic stroke; Decompressive craniectomy for malignant MCA infarct; Carotid endarterectomy (CEA); Carotid artery stenting (CAS)<br>*Bypass and revascularisation:* Craniotomy with EDAS (encephalo-duro-arterio-synangiosis) and duraplasty for moyamoya; Extracranial–intracranial (EC–IC) bypass (STA–MCA or high-flow)<br>*Malformations and fistulas:* Craniotomy and excision of arteriovenous malformation (AVM); Excision of cavernous malformation (cavernoma); Treatment of dural arteriovenous fistula (embolisation or surgical disconnection); Treatment of spinal vascular malformation or spinal dural fistula (embolisation or microsurgery)<br>*Angiography and embolisation:* Diagnostic cerebral angiography (DSA); Middle meningeal artery (MMA) embolisation |
| CSF, hydrocephalus & cysts | *Temporary drainage and tests:* External ventricular drain (EVD) insertion; Lumbar drain insertion; Lumbar infusion test / tap test / extended lumbar drainage (for normal pressure hydrocephalus)<br>*Shunts:* Ventriculoperitoneal (VP) shunt insertion; Ventriculoatrial (VA) or ventriculopleural (VPl) shunt; Subduroperitoneal or cystoperitoneal shunt<br>*Endoscopic and cyst surgery:* Endoscopic procedure ± endoscopic third ventriculostomy (ETV); Fenestration of intracranial arachnoid cyst (endoscopic or open)<br>*Chiari and syrinx:* Posterior fossa decompression (Chiari, cerebellar stroke or bleed); Syrinx shunt insertion |
| Spine & spinal cord | *Craniovertebral junction:* Craniovertebral junction fixation (C1–C2 or occipitocervical fusion)<br>*Cervical: anterior:* Anterior cervical discectomy and fusion (ACDF); Anterior cervical corpectomy and fusion (ACCF)<br>*Cervical: posterior:* Cervical laminectomy; Cervical laminectomy and posterior fusion (lateral mass screws); Cervical laminoplasty; Cervical foraminotomy<br>*Thoracic:* Thoracoscopic or transthoracic corpectomy / discectomy<br>*Lumbar:* Lumbar discectomy / decompression (open or minimally invasive); Lumbar laminectomy, decompression and fusion (PLIF / TLIF / pedicle screws); Anterior lumbar interbody fusion (ALIF); Lateral lumbar interbody fusion (LLIF / XLIF / OLIF); Re-exploration of lumbar spine with repositioning of screw; Lumbar disc replacement<br>*Spinal tumours:* Dorsal laminectomy and fixation for spinal tumour (e.g. haemangioma); Dorsal laminectomy, excision of spinal tumour and fixation (e.g. cavernoma); Excision of intradural spinal tumour (extramedullary or intramedullary); Sacrectomy / en bloc resection of spinal tumour<br>*Spinal cord:* Spinal cord untethering (tethered cord / lipomyelomeningocele release); Dorsal root entry zone (DREZ) lesioning<br>*Osteoporotic fracture:* Vertebroplasty / kyphoplasty |
| Functional, epilepsy & pain | *Trigeminal neuralgia:* Microvascular decompression for trigeminal neuralgia; Percutaneous procedure for trigeminal neuralgia (radiofrequency or glycerol)<br>*Movement disorders:* Deep brain stimulation (DBS); Stereotactic thalamotomy / pallidotomy / capsulotomy (radiofrequency or MR-guided focused ultrasound)<br>*Epilepsy surgery:* Epilepsy surgery (e.g. anterior temporal lobectomy); Anterior temporal lobectomy / selective amygdalohippocampectomy; Corpus callosotomy; Hemispherotomy / functional hemispherectomy<br>*Stimulators and pumps:* Vagus nerve stimulation (VNS): implantation or battery change; Responsive neurostimulation (RNS); Spinal cord stimulation (SCS): trial or permanent implant; Peripheral nerve stimulation (PNS); Intrathecal baclofen (ITB) pump: implantation, refill or revision |
| Peripheral nerve & biopsy | *Nerve entrapment: arm:* Carpal tunnel release; Ulnar nerve decompression at the elbow; Ulnar nerve transposition (subcutaneous or submuscular); Radial tunnel / posterior interosseous nerve decompression<br>*Nerve entrapment: shoulder and leg:* Thoracic outlet or suprascapular nerve decompression; Tarsal tunnel release<br>*Brachial plexus:* Brachial plexus exploration, neurolysis, nerve grafting or nerve transfer<br>*Biopsy:* Muscle biopsy; Nerve biopsy; Temporal artery biopsy |
| Paediatric neurosurgery | *Congenital:* Myelomeningocele (open spina bifida) repair; Encephalocele repair<br>*Craniosynostosis:* Craniosynostosis surgery (cranial vault remodelling); Endoscopic strip craniectomy or spring-assisted cranioplasty<br>*Infant hydrocephalus:* Endoscopic third ventriculostomy with choroid plexus cauterisation (ETV/CPC) |
| Critical care & bedside procedures | *Airway and breathing:* Endotracheal intubation and mechanical ventilation; Surgical (open) tracheostomy; Percutaneous dilatational tracheostomy; Intercostal chest drain insertion<br>*Lines, tubes and catheters:* Central venous catheter (central line) insertion; Arterial line insertion; Nasogastric / orogastric tube insertion; Urinary catheterisation<br>*Brain monitors and drains:* Intracranial pressure (ICP) monitor insertion (intraparenchymal probe or subdural bolt); Brain tissue oxygen (PbtO2) monitor placement; External ventricular drain (EVD) removal or bedside revision<br>*Spinal fluid:* Lumbar puncture<br>*Blood:* Blood and blood product transfusion; Therapeutic plasma exchange (plasmapheresis) |
| Diagnostic & interventional neurology | *Brain, nerve and sleep tests:* EEG and continuous video-EEG monitoring; Electromyography (EMG) and nerve conduction studies (NCS); Polysomnography (overnight sleep study)<br>*Blood-vessel ultrasound:* Carotid Doppler and transcranial Doppler (TCD) ultrasound<br>*Injections:* Botulinum toxin injection (dystonia, spasticity, hemifacial spasm or chronic migraine) |
| General templates | *Templates:* Cranial surgery: general list; Spine surgery: general list |

## Complications added to existing procedures (v0.14)

| Procedure | Added |
|---|---|
| Transsphenoidal surgery | Diabetes insipidus; loss of smell; carotid artery injury; change in nose shape |
| Aneurysm clipping | Bleeding from the aneurysm during surgery; vasospasm; hydrocephalus |
| ACDF | Horner's syndrome; degeneration of other discs |
| Cervical laminectomy, laminoplasty | C5 palsy; neck pain and stiffness |
| Ventricular shunt | Over-drainage; abdominal problems |
| ETV | Injury to nearby blood vessels |
| Decompressive craniectomy (both) | Hydrocephalus; seizures (stroke) |
| Microvascular decompression | Hearing loss; facial weakness; imbalance |
| Tracheostomy | Surgical emphysema; tracheal stenosis |
| Skull base tumour | Facial weakness; hearing loss; vision; swallowing / speech; hydrocephalus; meningitis |
| Posterior fossa decompression | Pseudomeningocele; aseptic meningitis |
| Moyamoya EDAS | Stroke |

## What the app shows (v0.15)

- No sources are shown in the app. They are kept here for review.
- Procedures are grouped inside each sub-specialty, so related variants sit together (for example retrosigmoid and translabyrinthine approaches). Each procedure page links to the others in its group.
- Every complication gives the simple words first and the clinical term in brackets (for example "Low blood sodium (hyponatraemia)" and "Blood clot in the leg veins (deep vein thrombosis, DVT), which can travel to the lungs (pulmonary embolism, PE)"). Hindi, Marathi and Gujarati lines carry the English clinical term in brackets when they do not already have one.
- **How to put this on paper** has a fill-in form:
  - doctor's name, patient's name and side / level;
  - diagnosis in simple words (prefilled per procedure in the chosen language, editable, with "Use suggested text");
  - the operation in simple words (prefilled, editable);
  - who is signing (patient, relatives or both: this also changes "I / We" to the right form in each language);
  - checkboxes for emergency, interpreter (language, name, relation), witness, blood transfusion and additional procedure.

  A live preview updates as you type, and **Copy text** copies the filled-in consent. Typed details stay in memory only and are never written to device storage.

## Native wording (v0.16)

The diagnosis and "operation in simple words" for every procedure are written separately in Hindi, Marathi and Gujarati (`content_src/consent/idiomatic.py`), the way each language describes the condition to families, with the English clinical term in brackets. Complication and aim wording uses everyday vocabulary (`LAY` replacements in the build). Patient titles and the doctor's "Dr." prefix are localised and carried into the signature lines.

## Sources

- **Department consent drafts** (Marathi, Hindi, English): procedure lists, aims, complications and Marathi/Hindi wording.
- **Reference hospital consent forms** (31 English PDFs): complications (their frequency bands were removed in v0.42.0). The forms' wording is not reproduced; complications are written in the app's own words. The forms appear to follow a widely used Australian template and carry the hospital's document codes, so they should not be republished as they are.
- **Standard clinical references:** used for the procedures and complications added in v0.14, which are not in the drafts or forms. Examples: the NEJM *Videos in Clinical Medicine* series (lumbar puncture, central venous catheterisation, arterial line placement, male urethral catheterisation, orotracheal intubation), British Thoracic Society pleural procedures guidance, NHS patient-safety guidance on nasogastric tube placement, ASFA guidelines for therapeutic apheresis, and standard neurosurgical texts. These lists have no frequency bands, and they need the same consultant review as the rest.
- **Samira Kohli v. Dr Prabha Manchanda**, Supreme Court of India, (2008) 2 SCC 1: elements of real and valid consent (nature and purpose, benefits, alternatives, substantial risks, consequences of refusing; consent from the competent patient).

## Decisions made while building

- **Names removed.** Patient and doctor names in the drafts are not reproduced. The build fails if any appear in the output.
- **Sentence pattern rewritten.** The drafts' wording was not copied: the department said it is not fully correct. The pattern keeps the drafts' order and adds the missing elements listed above.
- **Not included:** "The treating doctor is not responsible for any of the complications" and "We have no complaints about the doctors and staff". Waivers like this do not remove the duty of care and can make consent look unfair. They are listed under "Do not write".
- **Percentages in the moyamoya and PLIF drafts are not shown,** because their source is not stated.
- **Quadriparesis was dropped from the L5-S1 lumbar draft.** Lumbar surgery does not put the arms at risk; loss of power in both legs and nerve-root weakness are listed instead.
- **Frequency bands are not shown for aneurysm clipping.** The reference form's bands there are inconsistent (heart attack and death listed as common, rare list blank).
- **Spelling corrected** in draft Marathi and Hindi (for example रक्तस्राव, दुभंगणे, झटके येणे, पुन्हा शस्त्रक्रिया).
- **The drafts' "Neurodeficit / Sensory deficit" item is split into two complications,** because the draft's gloss (संवेदना संबंधित हानी) describes only sensory loss.

## Tracheostomy

The Tracheostomy procedure combines the department's tracheostomy draft with a second draft list the department confirmed is also for tracheostomy. That second list's items for brain and spine surgery are not included: new neurological deficit, quadriplegia, subdural/extradural collection, CSF leak, implant failure or displacement, and recurrence. A further untitled draft (hydrocephalus, quadriplegia) was removed at the department's request.

## Refusal of treatment / LAMA (v0.17)

Source: `content_src/consent/refusal.py`, built into `consent.json` under `refusal`. Each procedure page has a **Refusal of treatment / LAMA** section, built on the same Samira Kohli elements as the consent:

- the diagnosis, the treatment advised and why, and urgency;
- the consequences of refusing or delaying it;
- the alternatives discussed;
- who decided, and their capacity (the patient, or a named relative when the patient cannot decide);
- the decision itself: refusal, or leaving against medical advice;
- the right to change the decision and be treated on return, and the warning signs to come back for;
- for LAMA, a written summary given;
- an optional reason, the interpreter, the doctor's declaration, and signatures with a staff witness.

Risks of refusing (31, in `RISKS`) are ticked by default per procedure (`PROC_RISKS`, which the build requires for every procedure) and listed first; the rest can be ticked. Warning signs are ticked by default to suit the sub-specialty (spine has its own list). All stay editable. There is no liability waiver or "no complaints" wording. The printed sheet adds a "Refused to sign, witnessed by" line and a doctor's note for informing the senior and for MLC / police intimation. The build fails if any refusal string is missing in a registered language. A new language needs these strings too.

## Print / PDF and relatives (v0.17)

**Print / PDF** builds an A4 consent-addendum sheet in memory: a header with the hospital's name (from Settings → Consent forms) and Patient ID / UHID, IPD no., ward / bed and date; the text in the chosen language with boxed purpose and complications; bold **Dr.** and patient titles; and signature blocks with room to sign. It is removed after printing. On Android, the system print service offers Save as PDF. **Relatives signing** (1–4) sets the number of relative signature rows in the preview, the copied text and the printed sheet.

## Adding a language

1. Add it to `LANGUAGES` in `content_src/consent/pattern.py` (code, English name, native name, script).
2. Add the string for that code to every entry in `terms.py`, the aims and simple descriptions in `procedures.py`, the pattern, placeholders, signature labels and procedure-specific sentences in `pattern.py`, and the refusal / LAMA strings in `refusal.py`.
3. Run `python3 content_src/consent/build_consent.py`. It refuses to build while any string is missing, and prints how many strings came from department drafts and how many need review.

The app reads the language list from the content, so no code change is needed. The app bundles Noto Sans Devanagari and Noto Sans Gujarati. A new script may need its Noto font added to `app/assets/fonts`. A new language can be switched on or off in Settings → Consent languages.

## Review status

Build report (v0.14.0): Hindi 16 strings from department drafts and 256 drafted for the app; Marathi 42 and 230; Gujarati 0 and 272. Every non-English string needs review by a native-speaking clinician, and the English content needs review by a consultant neurosurgeon.
