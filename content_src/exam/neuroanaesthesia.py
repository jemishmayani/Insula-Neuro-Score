"""Insula Neuro Score: exam and viva topics for neuro anaesthesia.
The notes are in notes/neuroanaesthesia.txt; this file holds the specialty and its sources. Source ids start with na_.
Pending independent clinical review."""



SPECIALTY = {
    "id": "neuroanaesthesia",
    "name": "Neuro anaesthesia",
    "blurb": "Cerebral physiology, drugs and the brain, craniotomy, awake and sitting cases, aneurysms, pituitary, spine and "
             "neuromonitoring, trauma, children, neuroradiology, neuromuscular disease and recovery.",
}

SOURCES = {
    "na_cottrell": "Cottrell JE, Patel P, eds. Cottrell and Patel's Neuroanesthesia. 6th ed. Philadelphia: Elsevier; 2017.",
    "na_miller": "Gropper MA, Eriksson LI, Fleisher LA, Wiener-Kronish JP, Cohen NH, Leslie K, eds. Miller's Anesthesia. 9th ed. Philadelphia: Elsevier; 2020.",
    "na_oxford": "Mashour GA, Engelhard K, eds. Oxford Textbook of Neuroscience and Anaesthesiology. Oxford: Oxford University Press; 2019.",
    "na_willie": "Willie CK, Tzeng YC, Fisher JA, Ainslie PN. Integrative regulation of human brain blood flow. J Physiol. 2014;592(5):841-859.",
    "na_lassen": "Lassen NA. Cerebral blood flow and oxygen consumption in man. Physiol Rev. 1959;39(2):183-238.",
    "na_drummond_dex": "Drummond JC, Dao AV, Roth DM, et al. Effect of dexmedetomidine on cerebral blood flow velocity, cerebral metabolic rate, and carbon dioxide response in normal humans. Anesthesiology. 2008;108(2):225-232.",
    "na_zeiler_ketamine": "Zeiler FA, Teitelbaum J, West M, Gillman LM. The ketamine effect on ICP in traumatic brain injury. Neurocrit Care. 2014;21(1):163-173.",
    "na_petersen": "Petersen KD, Landsfeldt U, Cold GE, et al. Intracranial pressure and cerebral hemodynamic in patients with cerebral tumors: a randomized prospective study of patients subjected to craniotomy in propofol-fentanyl, isoflurane-fentanyl, or sevoflurane-fentanyl anesthesia. Anesthesiology. 2003;98(2):329-336.",
    "na_todd1993": "Todd MM, Warner DS, Sokoll MD, et al. A prospective, comparative trial of three anesthetics for elective supratentorial craniotomy. Propofol/fentanyl, isoflurane/nitrous oxide, and fentanyl/nitrous oxide. Anesthesiology. 1993;78(6):1005-1020.",
    "na_neuromorfeo": "Citerio G, Pesenti A, Latini R, et al. A multicentre, randomised, open-label, controlled trial evaluating equivalence of inhalational and intravenous anaesthesia during elective craniotomy. Eur J Anaesthesiol. 2012;29(8):371-379.",
    "na_ihast": "Todd MM, Hindman BJ, Clarke WR, Torner JC; Intraoperative Hypothermia for Aneurysm Surgery Trial (IHAST) Investigators. Mild intraoperative hypothermia during surgery for intracranial aneurysm. N Engl J Med. 2005;352(2):135-145.",
    "na_gelb_hv": "Gelb AW, Craen RA, Rao GS, et al. Does hyperventilation improve operating condition during supratentorial craniotomy? A multicenter randomized crossover trial. Anesth Analg. 2008;106(2):585-594.",
    "na_rozet": "Rozet I, Tontisirin N, Muangman S, et al. Effect of equiosmolar solutions of mannitol versus hypertonic saline on intraoperative brain relaxation and electrolyte balance. Anesthesiology. 2007;107(5):697-704.",
    "na_basali": "Basali A, Mascha EJ, Kalfas I, Schubert A. Relation between perioperative hypertension and intracranial hemorrhage after craniotomy. Anesthesiology. 2000;93(1):48-54.",
    "na_stevanovic": "Stevanovic A, Rossaint R, Veldeman M, Bilotta F, Coburn M. Anaesthesia management for awake craniotomy: systematic review and meta-analysis. PLoS One. 2016;11(5):e0156448.",
    "na_sato_scalp": "Sato T, Nishiwaki K. Accuracy of landmark scalp blocks performed during asleep-awake-asleep awake craniotomy: a retrospective study. JA Clin Rep. 2021;7(1):8.",
    "na_mirski": "Mirski MA, Lele AV, Fitzsimmons L, Toung TJ. Diagnosis and treatment of vascular air embolism. Anesthesiology. 2007;106(1):164-177.",
    "na_fathi": "Fathi AR, Eshtehardi P, Meier B. Patent foramen ovale and neurosurgery in sitting position: a systematic review. Br J Anaesth. 2009;102(5):588-596.",
    "na_hagen": "Hagen PT, Scholz DG, Edwards WD. Incidence and size of patent foramen ovale during the first 10 decades of life: an autopsy study of 965 normal hearts. Mayo Clin Proc. 1984;59(1):17-20.",
    "na_aha_sah": "Hoh BL, Ko NU, Amin-Hanjani S, et al. 2023 Guideline for the management of patients with aneurysmal subarachnoid hemorrhage: a guideline from the American Heart Association/American Stroke Association. Stroke. 2023;54(7):e314-e370.",
    "na_samson": "Samson D, Batjer HH, Bowman G, et al. A clinical study of the parameters and effects of temporary arterial occlusion in the management of intracranial aneurysms. Neurosurgery. 1994;34(1):22-28.",
    "na_isat": "Molyneux A, Kerr R, Stratton I, et al. International Subarachnoid Aneurysm Trial (ISAT) of neurosurgical clipping versus endovascular coiling in 2143 patients with ruptured intracranial aneurysms: a randomised trial. Lancet. 2002;360(9342):1267-1274.",
    "na_lee_young": "Lee CZ, Young WL. Anesthesia for endovascular neurosurgery and interventional neuroradiology. Anesthesiol Clin. 2012;30(2):127-147.",
    "na_nemergut": "Nemergut EC, Dumont AS, Barry UT, Laws ER. Perioperative management of patients undergoing transsphenoidal pituitary surgery. Anesth Analg. 2005;101(4):1170-1181.",
    "na_schmitt": "Schmitt H, Buchfelder M, Radespiel-Troger M, Fahlbusch R. Difficult intubation in acromegalic patients: incidence and predictability. Anesthesiology. 2000;93(1):110-114.",
    "na_asa_povl": "American Society of Anesthesiologists Task Force on Perioperative Visual Loss, North American Neuro-Ophthalmology Society, Society for Neuroscience in Anesthesiology and Critical Care. Practice advisory for perioperative visual loss associated with spine surgery 2019. Anesthesiology. 2019;130(1):12-30.",
    "na_povl_2012": "Postoperative Visual Loss Study Group. Risk factors associated with ischemic optic neuropathy after spinal fusion surgery. Anesthesiology. 2012;116(1):15-24.",
    "na_levin_ionm": "Levin DN, Strantzas S, Steinberg BE. Intraoperative neuromonitoring in paediatric spinal surgery. BJA Educ. 2019;19(5):165-171.",
    "na_vauzelle": "Vauzelle C, Stagnara P, Jouvinroux P. Functional monitoring of spinal cord activity during spinal surgery. Clin Orthop Relat Res. 1973;(93):173-178.",
    "na_austin_cspine": "Austin N, Krishnamoorthy V, Dagal A. Airway management in cervical spine injury. Int J Crit Illn Inj Sci. 2014;4(1):50-56.",
    "na_das_ati": "Ahmad I, El-Boghdadly K, Bhagrath R, et al. Difficult Airway Society guidelines for awake tracheal intubation (ATI) in adults. Anaesthesia. 2020;75(4):509-528.",
    "na_btf4": "Carney N, Totten AM, O'Reilly C, et al. Guidelines for the management of severe traumatic brain injury, fourth edition. Neurosurgery. 2017;80(1):6-15.",
    "na_chesnut": "Chesnut RM, Marshall LF, Klauber MR, et al. The role of secondary brain injury in determining outcome from severe head injury. J Trauma. 1993;34(2):216-222.",
    "na_crash3": "CRASH-3 trial collaborators. Effects of tranexamic acid on death, disability, vascular occlusive events and other morbidities in patients with acute traumatic brain injury (CRASH-3): a randomised, placebo-controlled trial. Lancet. 2019;394(10210):1713-1723.",
    "na_stricker": "Stricker PA, Goobie SM, Cladis FP, et al. Perioperative outcomes and management in pediatric complex cranial vault reconstruction: a multicenter study from the Pediatric Craniofacial Collaborative Group. Anesthesiology. 2017;126(2):276-287.",
    "na_goobie": "Goobie SM, Meier PM, Pereira LM, et al. Efficacy of tranexamic acid in pediatric craniosynostosis surgery: a double-blind, placebo-controlled trial. Anesthesiology. 2011;114(4):862-871.",
    "na_dadure": "Dadure C, Sauter M, Bringuier S, et al. Intraoperative tranexamic acid reduces blood transfusion in children undergoing craniosynostosis surgery: a randomized double-blind study. Anesthesiology. 2011;114(4):856-861.",
    "na_snacc_evt": "Talke PO, Sharma D, Heyer EJ, Bergese SD, Blackham KA, Stevens RD. Society for Neuroscience in Anesthesiology and Critical Care expert consensus statement: anesthetic management of endovascular treatment for acute ischemic stroke. J Neurosurg Anesthesiol. 2014;26(2):95-108.",
    "na_saga": "Schonenberger S, Lowhagen Henden P, Simonsen CZ, et al. Association of general anesthesia vs procedural sedation with functional outcome among patients with acute ischemic stroke undergoing thrombectomy: a systematic review and meta-analysis. JAMA. 2019;322(13):1283-1293.",
    "na_ametis": "Chabanne R, Geeraerts T, Begard M, et al. Outcomes after endovascular therapy with procedural sedation vs general anesthesia in patients with acute ischemic stroke: the AMETIS randomized clinical trial. JAMA Neurol. 2023;80(5):474-483.",
    "na_leventhal": "Leventhal SR, Orkin FK, Hirsh RA. Prediction of the need for postoperative mechanical ventilation in myasthenia gravis. Anesthesiology. 1980;53(1):26-30.",
    "na_eisenkraft": "Eisenkraft JB, Book WJ, Mann SM, Papatestas AE, Hubbard M. Resistance to succinylcholine in myasthenia gravis: a dose-response study. Anesthesiology. 1988;69(5):760-763.",
    "na_hovgaard": "Hovgaard HL, Juhl-Olsen P. Suxamethonium-induced hyperkalemia: a short review of causes and recommendations for clinical applications. Crit Care Res Pract. 2021;2021:6613118.",
    "na_lawn_gbs": "Lawn ND, Fletcher DD, Henderson RD, Wolter TD, Wijdicks EF. Anticipating mechanical ventilation in Guillain-Barre syndrome. Arch Neurol. 2001;58(6):893-898.",
    "na_hayes_dmd": "Hayes J, Veyckemans F, Bissonnette B. Duchenne muscular dystrophy: an old anesthesia problem revisited. Paediatr Anaesth. 2008;18(2):100-106.",
    "na_emhg": "Glahn K, Girard T, Hellblom A, et al; European Malignant Hyperthermia Group. Recognising and managing a malignant hyperthermia crisis (v2024). EMHG guideline, published 4 November 2024 (emhg.org); updates Glahn KPE et al. Br J Anaesth. 2010;105(4):417-420.",
    "na_gan_ponv": "Gan TJ, Belani KG, Bergese S, et al. Fourth consensus guidelines for the management of postoperative nausea and vomiting. Anesth Analg. 2020;131(2):411-448.",
    "na_prospect": "Mestdagh FP, Lavand'homme PM, Pirard G, Joshi GP, Sauter AR, Van de Velde M; PROSPECT Working Group of the European Society of Regional Anaesthesia and Pain Therapy. Pain management after elective craniotomy: a systematic review with procedure-specific postoperative pain management (PROSPECT) recommendations. Eur J Anaesthesiol. 2023;40(10):747-757.",
}
