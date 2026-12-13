# -*- coding: utf-8 -*-
"""Consent procedures, grouped by sub-specialty.

Sources (recorded per procedure, never shown as copied text):
  draft  the department's own consent drafts (Marathi / Hindi / English). Patient and doctor names removed.
  form   a reference hospital consent form (English). Used for the risk list and frequency band only;
         the form's wording is not reproduced.
Risk entries: (term_id, band) with band "c" common (>5%), "u" uncommon (1-5%), "r" rare (<1%) or None
(not stated). Bands come only from the reference form; draft-only risks carry no band.
"""

SPECIALTIES = [
    ("trauma", "Neurotrauma & cranial access", "tbi", "Head injury, haematomas, burr holes, skull fractures and skull repair"),
    ("oncology", "Neuro-oncology", "oncology", "Brain tumours, awake surgery, biopsy, radiosurgery and laser therapy"),
    ("skullbase", "Skull base & pituitary", "consciousness", "Skull base approaches, pituitary, optic nerve and CSF leak repair"),
    ("vascular", "Neurovascular & endovascular", "sah", "Aneurysm, AVM, fistulas, carotid, bypass and stroke"),
    ("csf", "CSF, hydrocephalus & cysts", "ich", "Drains, shunts, ETV, cysts, NPH tests, Chiari and syrinx"),
    ("spine", "Spine & spinal cord", "spine", "Cervical, thoracic, lumbar and sacral spine, fusions and spinal cord tumours"),
    ("functional", "Functional, epilepsy & pain", "functional", "Stimulators, pumps, epilepsy surgery, lesioning and trigeminal neuralgia"),
    ("peripheral", "Peripheral nerve & biopsy", "exam", "Nerve entrapments, brachial plexus, nerve and muscle biopsy"),
    ("paediatric", "Paediatric neurosurgery", "consciousness", "Congenital defects, craniosynostosis and infant hydrocephalus"),
    ("critical", "Critical care & bedside procedures", "icu", "Airway, lines, tubes, ICP and brain oxygen monitors, drains, plasma exchange, transfusion"),
    ("neurology", "Diagnostic & interventional neurology", "neurology", "EEG, EMG/NCS, sleep study, botulinum toxin, Doppler"),
    ("general", "General templates", "guide", "Start here when no specific procedure fits"),
]

# ---------- aims (purpose of the operation), 4 languages ----------
A = {}


def aim(id, en, hi, mr, gu, src=""):
    A[id] = dict(en=en, hi=hi, mr=mr, gu=gu, src=[s for s in src.split(",") if s])


aim("remove_tumour", "To remove the tumour", "गांठ को निकालना", "गाठ काढणे", "ગાંઠ કાઢવી", "mr")
aim("reduce_pressure", "To reduce the pressure on the brain", "मस्तिष्क पर दबाव कम करना", "मेंदूवरील दाब / प्रेशर कमी करणे", "મગજ પરનું દબાણ ઘટાડવું", "mr")
aim("diagnosis", "To obtain tissue for diagnosis (histopathology)", "जाँच (हिस्टोपैथोलॉजी) के लिए ऊतक लेना", "तपासणीसाठी (हिस्टोपॅथॉलॉजी) ऊतीचा नमुना घेणे", "તપાસ (હિસ્ટોપેથોલોજી) માટે પેશીનો નમૂનો લેવો", "mr")
aim("remove_clot", "To remove the blood clot", "जमा हुआ खून (रक्त का थक्का) निकालना", "साचलेले रक्त (रक्ताची गुठळी) काढणे", "જમા થયેલું લોહી (ગઠ્ઠો) કાઢવું", "hi,mr")
aim("lower_icp", "To lower raised pressure inside the head", "सिर के अंदर बढ़ा हुआ दबाव कम करना", "डोक्यातील वाढलेले प्रेशर कमी करणे", "માથાની અંદર વધેલું દબાણ ઘટાડવું", "mr")
aim("elevate_fracture", "To lift the pushed-in part of the skull", "खोपड़ी के अंदर धँसे हुए भाग को ऊपर उठाना", "कवटीचा आत घुसलेला भाग वर उचलणे", "ખોપરીનો અંદર દબાયેલો ભાગ ઉપર ઉઠાવવો", "mr")
aim("life_saving", "Life-saving surgery", "जीवन बचाने के लिए ऑपरेशन", "जीव वाचवण्यासाठी शस्त्रक्रिया", "જીવ બચાવવા માટે ઓપરેશન", "mr")
aim("collaterals", "To form new (collateral) blood supply to the brain", "मस्तिष्क को दूसरे रास्ते से (कोलेटरल) रक्त आपूर्ति बनाना", "पर्यायी मार्गाने मेंदूला रक्तपुरवठा तयार करणे", "મગજને બીજા રસ્તે (કોલેટરલ) રક્તપુરવઠો ઊભો કરવો", "mr")
aim("secure_aneurysm", "To close off the aneurysm and protect it from bleeding", "एन्यूरिज़्म को बंद करके रक्तस्राव से बचाना", "ॲन्युरिझम बंद करून रक्तस्रावापासून बचाव करणे", "એન્યુરિઝમ બંધ કરીને રક્તસ્રાવથી બચાવવું")
aim("retrieve_coil", "To remove the dislodged coil", "खिसकी हुई कॉइल को निकालना", "सरकलेली कॉइल काढणे", "ખસી ગયેલી કોઇલ કાઢવી")
aim("drain_csf", "To drain fluid from the brain and lower pressure", "मस्तिष्क का पानी निकालकर दबाव कम करना", "मेंदूतील पाणी काढून प्रेशर कमी करणे", "મગજનું પ્રવાહી કાઢીને દબાણ ઘટાડવું")
aim("divert_csf", "To divert brain fluid permanently (shunt)", "मस्तिष्क के पानी को स्थायी रूप से दूसरी जगह ले जाना (शंट)", "मेंदूचे पाणी कायमस्वरूपी दुसरीकडे वळवणे (शंट)", "મગજનું પ્રવાહી કાયમી રીતે બીજે વાળવું (શન્ટ)")
aim("bypass_block", "To bypass the blockage to the flow of brain fluid", "मस्तिष्क द्रव के बहाव की रुकावट को बायपास करना", "मेंदूच्या पाण्याच्या प्रवाहातील अडथळा टाळून मार्ग करणे", "મગજના પ્રવાહીના પ્રવાહમાં અવરોધને બાયપાસ કરવો")
aim("monitor_icp", "To measure the pressure inside the head", "सिर के अंदर का दबाव मापना", "डोक्यातील प्रेशर मोजणे", "માથાની અંદરનું દબાણ માપવું")
aim("decompress_neural", "To relieve pressure on the spinal cord or nerves", "मेरुरज्जु या नसों पर दबाव कम करना", "मज्जारज्जू / मज्जातंतूंवरील दाब कमी करणे", "કરોડરજ્જુ કે ચેતાઓ પરનું દબાણ ઘટાડવું", "mr")
aim("stabilise", "To stabilise the spine", "रीढ़ को स्थिर करना", "मणका स्थिर करणे", "કરોડને સ્થિર કરવી", "mr")
aim("relieve_pain", "To relieve pain", "दर्द से राहत देना", "वेदना कमी करणे", "દુખાવામાં રાહત આપવી", "")
aim("early_mobilisation", "To allow early movement and rehabilitation", "जल्दी चलने-फिरने और पुनर्वास के लिए", "लवकर हालचाल व पुनर्वसनासाठी", "વહેલું હલનચલન અને પુનર્વસન શક્ય બનાવવા", "mr")
aim("prevent_rebleed", "To prevent further bleeding", "आगे रक्तस्राव रोकना", "पुढील रक्तस्राव थांबवणे", "આગળ રક્તસ્રાવ અટકાવવો", "mr")
aim("repair_leak", "To repair the leak of brain fluid", "मस्तिष्क द्रव के रिसाव की मरम्मत करना", "मेंदूच्या पाण्याची गळती बंद करणे", "મગજના પ્રવાહીનું લીક બંધ કરવું")
aim("control_symptoms", "To control movement-disorder symptoms", "गति विकार के लक्षणों को नियंत्रित करना", "हालचालीच्या विकाराची लक्षणे नियंत्रित करणे", "હલનચલનના રોગનાં લક્ષણો નિયંત્રિત કરવાં")
aim("free_nerve", "To free the trapped nerve", "दबी हुई नस को मुक्त करना", "दबलेली नस मोकळी करणे", "દબાયેલી ચેતાને મુક્ત કરવી")
aim("fix_fractures", "To fix the facial fractures and restore shape and bite", "चेहरे की टूटी हड्डियों को जोड़कर आकार और दाँतों का मेल ठीक करना", "चेहऱ्याची तुटलेली हाडे जोडून आकार व दातांची जुळवणी पूर्ववत करणे", "ચહેરાનાં તૂટેલાં હાડકાં જોડીને આકાર અને દાંતનો મેળ સુધારવો")
aim("secure_airway", "To provide a secure airway for breathing and long-term ventilation", "सांस के लिए सुरक्षित रास्ता बनाना और लंबे समय तक वेंटिलेशन", "श्वासासाठी सुरक्षित मार्ग व दीर्घकाळ व्हेंटिलेशन", "શ્વાસ માટે સુરક્ષિત માર્ગ અને લાંબા સમય સુધી વેન્ટિલેશન")
aim("repair_skull_base", "To repair the skull base and the brain covering", "खोपड़ी के आधार और मस्तिष्क की झिल्ली की मरम्मत करना", "कवटीचा तळ व मेंदूचे आवरण दुरुस्त करणे", "ખોપરીના તળિયા અને મગજના આવરણનું સમારકામ")

GENERAL_TAIL = [("icu", None), ("ventilator", None), ("rehab", None), ("anaesthesia", None), ("position", None)]

P = []


def proc(id, spec, name, aims, plain, risks, sources, notes=None, aliases=None, band_note=None):
    P.append(dict(id=id, specialty=spec, name=name, aims=aims, plain=plain, risks=risks, sources=sources,
                  notes=notes or [], aliases=aliases or [], bandNote=band_note))


def pl(en, hi, mr, gu, src=""):
    return dict(en=en, hi=hi, mr=mr, gu=gu, src=[s for s in src.split(",") if s])


# ======================= NEUROTRAUMA =======================
proc("burr-hole-sdh", "trauma", "Burr hole evacuation of haematoma",
     ["remove_clot", "lower_icp"],
     pl("A small hole is made in the skull to wash out the blood collected over the brain; a small drain may be left for a day or two.",
        "खोपड़ी में छोटा छेद करके मस्तिष्क के ऊपर जमा खून निकाला जाता है; एक-दो दिन के लिए छोटी नली (ड्रेन) रखी जा सकती है।",
        "कवटीला छिद्र पाडून मेंदूवर साचलेले रक्त काढले जाते; एक-दोन दिवसांसाठी लहान नळी (ड्रेन) ठेवली जाऊ शकते.",
        "ખોપરીમાં નાનું કાણું પાડી મગજ ઉપર ભેગું થયેલું લોહી કાઢવામાં આવે છે; એક-બે દિવસ માટે નાની નળી (ડ્રેન) રાખી શકાય.", "mr"),
     [("bleeding", "c"), ("infection", "c"), ("recollection", "c"), ("stroke", "u"), ("no_improvement", "u"), ("deterioration", "u"),
      ("low_sodium", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("collection", None), ("csf_leak", "r"), ("seizures", "r"),
      ("meningitis", "r"), ("neurodeficit", None), ("paralysis", None), ("wound_dehiscence", None), ("resurgery", None), ("death", "r")] + GENERAL_TAIL,
     ["draft", "form"],
     ["Ask about blood thinners (aspirin, clopidogrel, warfarin, newer anticoagulants); bleeding and recurrence are more likely with them.",
      "Recurrence of the collection is common enough to state plainly."],
     ["CSDH", "chronic subdural", "burr hole"])

proc("craniotomy-haematoma", "trauma", "Craniotomy and evacuation of intracranial haematoma",
     ["remove_clot", "lower_icp"],
     pl("The skull is opened to remove a blood clot from the surface of or within the brain (extradural, subdural or intracerebral).",
        "खोपड़ी खोलकर मस्तिष्क के ऊपर या अंदर जमा खून का थक्का निकाला जाता है।",
        "कवटी उघडून मेंदूच्या वर किंवा आत साचलेली रक्ताची गुठळी काढली जाते.",
        "ખોપરી ખોલીને મગજ ઉપર કે અંદર જમા થયેલો લોહીનો ગઠ્ઠો કાઢવામાં આવે છે."),
     [("bleeding", "c"), ("infection", "c"), ("stroke", "u"), ("csf_leak", "u"), ("wound_sensation", "u"), ("memory", "u"), ("low_sodium", "u"),
      ("skull_deformity", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("seizures", "r"), ("abscess", "r"), ("death", "r"),
      ("no_improvement", None), ("resurgery", None)] + GENERAL_TAIL,
     ["form"], ["Name the type of haematoma (EDH / SDH / ICH) and the side."], ["EDH", "ASDH", "ICH evacuation"])

proc("dc-evacuation", "trauma", "Decompressive craniectomy with evacuation of haematoma and duraplasty",
     ["remove_clot", "lower_icp"],
     pl("A large part of the skull bone is removed to remove the clot and give the swollen brain room; the brain covering is patched (duraplasty). The bone is replaced in a later operation.",
        "खोपड़ी की हड्डी का बड़ा भाग निकालकर खून का थक्का निकाला जाता है और सूजे हुए मस्तिष्क को जगह दी जाती है; झिल्ली की मरम्मत (ड्यूराप्लास्टी) की जाती है। हड्डी बाद के ऑपरेशन में वापस लगाई जाती है।",
        "कवटीच्या हाडाचा मोठा भाग काढून रक्ताची गुठळी काढली जाते व सुजलेल्या मेंदूला जागा दिली जाते; आवरणाची दुरुस्ती (ड्युराप्लास्टी) केली जाते. हाड नंतरच्या शस्त्रक्रियेत परत बसवले जाते.",
        "ખોપરીના હાડકાનો મોટો ભાગ કાઢીને લોહીનો ગઠ્ઠો કાઢવામાં આવે છે અને સોજાવાળા મગજને જગ્યા અપાય છે; આવરણનું સમારકામ (ડ્યુરાપ્લાસ્ટી) થાય છે. હાડકું પછીના ઓપરેશનમાં પાછું મૂકાય છે.", "hi"),
     [("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None), ("weakness", None), ("paralysis", None),
      ("infection", None), ("seizures", None), ("meningitis", None), ("wound_dehiscence", None), ("resurgery", None), ("implant_failure", None),
      ("implant_displacement", None), ("hydrocephalus", None), ("death", None)] + GENERAL_TAIL,
     ["draft"],
     ["Explain that a second operation (cranioplasty) will be needed to replace the bone, and where the bone flap is kept.",
      "If this is an emergency, life-saving operation, say so in the consent and record the time."],
     ["DC", "craniectomy", "decompressive craniectomy"])

proc("depressed-fracture", "trauma", "Elevation of depressed skull fracture ± evacuation of haematoma and duraplasty",
     ["elevate_fracture", "remove_clot"],
     pl("The skull is opened, the pushed-in bone pieces are lifted and fixed with plates, screws or sutures, any clot is removed and the brain covering is repaired.",
        "खोपड़ी खोलकर अंदर धँसे हड्डी के टुकड़े ऊपर उठाकर प्लेट, स्क्रू या टाँकों से जोड़े जाते हैं, खून निकाला जाता है और झिल्ली की मरम्मत की जाती है।",
        "कवटी उघडून आत घुसलेले हाडाचे तुकडे वर उचलून प्लेट, स्क्रू किंवा टाक्यांनी जोडले जातात, साचलेले रक्त काढले जाते व आवरणाची दुरुस्ती केली जाते.",
        "ખોપરી ખોલીને અંદર દબાયેલા હાડકાના ટુકડા ઉપર ઉઠાવી પ્લેટ, સ્ક્રૂ કે ટાંકાથી જોડાય છે, લોહી કાઢવામાં આવે છે અને આવરણનું સમારકામ થાય છે.", "mr"),
     [("bleeding", "c"), ("infection", "c"), ("skull_deformity", "c"), ("stroke", "u"), ("csf_leak", "u"), ("seizures", "u"), ("wound_sensation", "u"),
      ("memory", "u"), ("low_sodium", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("abscess", "r"), ("death", "r"),
      ("no_improvement", None), ("collection", None), ("neurodeficit", None), ("weakness", None), ("paralysis", None), ("wound_dehiscence", None),
      ("resurgery", None), ("implant_failure", None), ("implant_displacement", None)] + GENERAL_TAIL,
     ["draft", "form"],
     ["If the bone is badly broken into many pieces, an implant (plate, mesh or bone substitute) may be needed: say so in advance."],
     ["compound fracture", "DSF"])

proc("depressed-fracture-skullbase", "trauma", "Craniotomy, excision of depressed fracture, duraplasty and skull base reconstruction",
     ["elevate_fracture", "repair_skull_base"],
     pl("The skull is opened, the broken bone is removed or lifted, the brain covering is repaired and the skull base is rebuilt.",
        "खोपड़ी खोलकर टूटी हड्डी निकाली या उठाई जाती है, झिल्ली की मरम्मत होती है और खोपड़ी के आधार को फिर से बनाया जाता है।",
        "कवटी उघडून तुटलेले हाड काढले किंवा उचलले जाते, आवरणाची दुरुस्ती केली जाते व कवटीचा तळ पुन्हा तयार केला जातो.",
        "ખોપરી ખોલીને તૂટેલું હાડકું કાઢી કે ઉઠાવી, આવરણનું સમારકામ અને ખોપરીના તળિયાનું પુનઃનિર્માણ થાય છે."),
     [("bleeding", None), ("no_improvement", None), ("weakness", None), ("paralysis", None), ("collection", None), ("implant_failure", None),
      ("implant_displacement", None), ("infection", None), ("csf_leak", None), ("recurrence", None), ("wound_dehiscence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["draft"], ["Ask which problem 'recurrence' refers to in your unit's draft (CSF leak or fracture-related) and say it in those words."])

proc("icp-monitor", "critical", "Intracranial pressure (ICP) monitor insertion (intraparenchymal probe or subdural bolt)",
     ["monitor_icp"],
     pl("A thin pressure probe is placed through a small hole in the skull to measure the pressure inside the head.",
        "खोपड़ी में छोटे छेद से पतला प्रोब डालकर सिर के अंदर का दबाव मापा जाता है।",
        "कवटीतील लहान छिद्रातून पातळ प्रोब घालून डोक्यातील प्रेशर मोजले जाते.",
        "ખોપરીમાં નાના કાણામાંથી પાતળો પ્રોબ મૂકી માથાની અંદરનું દબાણ માપવામાં આવે છે."),
     [("infection", "u"), ("bleeding", "u"), ("stroke", "u"), ("csf_leak", "u"), ("probe_malfunction", "u"), ("heart_attack", "u"), ("chest", "u"),
      ("dvt", "u"), ("seizures", "r"), ("brain_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], None, ["ICP bolt", "Camino"])

proc("panfacial", "trauma", "Pan-facial fracture fixation",
     ["fix_fractures"],
     pl("The broken bones of the face are put back in place and fixed with plates and screws.",
        "चेहरे की टूटी हड्डियों को सही जगह लाकर प्लेट और स्क्रू से जोड़ा जाता है।",
        "चेहऱ्याची तुटलेली हाडे जागेवर आणून प्लेट व स्क्रूने जोडली जातात.",
        "ચહેરાનાં તૂટેલાં હાડકાં યોગ્ય જગ્યાએ લાવી પ્લેટ અને સ્ક્રૂથી જોડાય છે."),
     [("bleeding", None), ("no_improvement", None), ("neurodeficit", None), ("facial_weakness", None), ("infection", None), ("csf_leak", None),
      ("collection", None), ("recollection", None), ("facial_deformity", None), ("malocclusion", None), ("malunion", None), ("implant_failure", None),
      ("implant_displacement", None), ("meningitis", None), ("vision", None), ("wound_dehiscence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["draft"], ["Check whether a joint consent with maxillofacial / ENT / ophthalmology is needed."], ["facial fracture"])

# ======================= NEURO-ONCOLOGY =======================
proc("pf-tumour", "oncology", "Posterior fossa craniotomy for tumour excision with duraplasty",
     ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The back of the skull is opened to remove the tumour from the back of the brain (cerebellum / brainstem region); the brain covering is patched.",
        "खोपड़ी के पीछे के भाग को खोलकर मस्तिष्क के पिछले भाग (सेरिबेलम / ब्रेनस्टेम) की गांठ निकाली जाती है; झिल्ली की मरम्मत की जाती है।",
        "कवटीचा मागील भाग उघडून मेंदूच्या मागील भागातील (सेरिबेलम / ब्रेनस्टेम) गाठ काढली जाते; आवरणाची दुरुस्ती केली जाते.",
        "ખોપરીનો પાછળનો ભાગ ખોલી મગજના પાછળના ભાગ (સેરિબેલમ / બ્રેનસ્ટેમ)ની ગાંઠ કાઢવામાં આવે છે; આવરણનું સમારકામ થાય છે."),
     [("subtotal", None), ("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("bulbar", None),
      ("pseudobulbar", None), ("cerebellar_mutism", None), ("air_embolism", None), ("neurodeficit", None), ("sensory_deficit", None), ("weakness", None),
      ("paralysis", None), ("hydrocephalus", None), ("infection", None), ("aseptic_meningitis", None), ("pseudomeningocele", None), ("wound_dehiscence", None),
      ("recurrence", None), ("seizures", None), ("further_treatment", None), ("death", None)] + GENERAL_TAIL,
     ["draft"],
     ["Sitting or prone position: position-related risks and air embolism need specific mention.",
      "An EVD or shunt may be needed for hydrocephalus before or after the operation."],
     ["posterior fossa tumour", "medulloblastoma", "cerebellar tumour"])

proc("craniotomy-tumour", "oncology", "Craniotomy and resection of intrinsic brain lesion",
     ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The skull is opened to remove a tumour or lesion from within the brain.",
        "खोपड़ी खोलकर मस्तिष्क के अंदर की गांठ निकाली जाती है।",
        "कवटी उघडून मेंदूच्या आतील गाठ काढली जाते.",
        "ખોપરી ખોલીને મગજની અંદરની ગાંઠ કાઢવામાં આવે છે."),
     [("bleeding", "c"), ("infection", "c"), ("stroke", "c"), ("brain_injury", "c"), ("memory", "c"), ("csf_leak", "c"), ("seizures", "c"),
      ("wound_sensation", "c"), ("subtotal", "c"), ("further_treatment", "c"), ("heart_attack", "c"), ("skull_deformity", "u"), ("low_sodium", "u"),
      ("chest", "u"), ("dvt", "u"), ("meningitis", "r"), ("vision", "r"), ("coma", "r"), ("death", "r"),
      ("no_improvement", None), ("recurrence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["form", "draft"],
     ["State the side and lobe, and whether awake mapping or neuronavigation is planned.",
      "Discuss that the final diagnosis depends on histopathology and that further treatment may follow."],
     ["glioma", "brain tumour", "craniotomy"])

proc("brain-biopsy", "oncology", "Biopsy of brain lesion (stereotactic or open)",
     ["diagnosis"],
     pl("A small sample is taken from the lesion in the brain, through a small hole (stereotactic) or an opening in the skull, to find out what it is.",
        "मस्तिष्क की गांठ से छोटा नमूना (बायोप्सी) छोटे छेद से या खोपड़ी खोलकर लिया जाता है, ताकि पता चले कि गांठ क्या है।",
        "मेंदूतील गाठीचा लहान नमुना (बायोप्सी) लहान छिद्रातून किंवा कवटी उघडून घेतला जातो, जेणेकरून गाठ कसली आहे ते कळेल.",
        "મગજની ગાંઠમાંથી નાનો નમૂનો (બાયોપ્સી) નાના કાણામાંથી કે ખોપરી ખોલીને લેવાય છે, જેથી ગાંઠ શું છે તે ખબર પડે."),
     [("nondiagnostic", "c"), ("target_missed", "c"), ("infection", "u"), ("bleeding", "u"), ("heart_attack", "u"), ("csf_leak", "u"), ("chest", "u"),
      ("dvt", "u"), ("seizures", "r"), ("stroke", "r"), ("brain_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["Biopsy gives a diagnosis; it does not treat the lesion. Say what treatment may follow."], ["stereotactic biopsy"])

# ======================= SKULL BASE =======================
proc("skullbase-tumour", "skullbase", "Skull base surgery and excision of tumour with duraplasty",
     ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The tumour at the base of the skull is removed through an opening in the skull or the nose; the brain covering is repaired.",
        "खोपड़ी के आधार की गांठ को खोपड़ी या नाक के रास्ते निकाला जाता है; झिल्ली की मरम्मत की जाती है।",
        "कवटीच्या तळाशी असलेली गाठ कवटी किंवा नाकाच्या मार्गाने काढली जाते; आवरणाची दुरुस्ती केली जाते.",
        "ખોપરીના તળિયાની ગાંઠ ખોપરી કે નાકના રસ્તે કાઢવામાં આવે છે; આવરણનું સમારકામ થાય છે.", "mr"),
     [("subtotal", None), ("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None),
      ("sensory_deficit", None), ("weakness", None), ("paralysis", None), ("facial_weakness", None), ("hearing_loss", None), ("vision", None),
      ("bulbar", None), ("hydrocephalus", None), ("meningitis", None), ("infection", None), ("wound_dehiscence", None), ("recurrence", None),
      ("seizures", None), ("further_treatment", None), ("death", None)] + GENERAL_TAIL,
     ["draft"],
     ["Name the cranial nerves at risk for this tumour (for example vision, eye movement, facial nerve, hearing, swallowing).",
      "Your draft marks implant failure and displacement with '??': add them only if skull base reconstruction with an implant is planned."],
     ["meningioma", "vestibular schwannoma", "acoustic neuroma"])

proc("transsphenoidal", "skullbase", "Transsphenoidal (endoscopic) removal of pituitary tumour",
     ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The pituitary tumour is removed by working through the nose, usually with an endoscope.",
        "पिट्यूटरी गांठ को नाक के रास्ते, आमतौर पर एंडोस्कोप से, निकाला जाता है।",
        "पिट्युटरी गाठ नाकाच्या मार्गाने, सहसा एंडोस्कोपने, काढली जाते.",
        "પિટ્યુટરી ગાંઠ નાકના રસ્તે, સામાન્ય રીતે એન્ડોસ્કોપથી, કાઢવામાં આવે છે."),
     [("infection", "c"), ("bleeding", "c"), ("hormonal", "c"), ("csf_leak", "c"), ("subtotal", "c"), ("stroke", "u"), ("vision", "u"),
      ("meningitis", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("nasal_bleed", "r"), ("death", "r"),
      ("diabetes_insipidus", None), ("smell_loss", None), ("carotid", None), ("nasal_deformity", None)] + GENERAL_TAIL,
     ["form"], ["Long-term hormone replacement may be needed: say who will follow this up (endocrinology)."], ["pituitary adenoma", "TSS", "endoscopic pituitary"])

proc("csf-leak-repair", "skullbase", "Endoscopic repair of CSF leak (CSF rhinorrhoea)",
     ["repair_leak"],
     pl("The leak of brain fluid through the nose is repaired through the nose with an endoscope, using tissue grafts.",
        "नाक से हो रहे मस्तिष्क द्रव के रिसाव की मरम्मत एंडोस्कोप से नाक के रास्ते की जाती है।",
        "नाकातून होणारी मेंदूच्या पाण्याची गळती एंडोस्कोपने नाकाच्या मार्गाने बंद केली जाते.",
        "નાકમાંથી થતું મગજના પ્રવાહીનું લીક એન્ડોસ્કોપ વડે નાકના રસ્તે બંધ કરવામાં આવે છે."),
     [("bleeding", None), ("no_improvement", None), ("neurodeficit", None), ("infection", None), ("meningitis", None), ("csf_leak_persistent", None),
      ("collection", None), ("nasal_deformity", None), ("facial_deformity", None), ("orbit_injury", None), ("recurrence", None), ("resurgery", None),
      ("icu", None), ("ventilator", None), ("anaesthesia", None)],
     ["draft"], ["A lumbar drain may be used after surgery: include it if planned."], ["CSF rhinorrhoea"])

proc("acf-repair", "skullbase", "Craniotomy and repair of anterior cranial fossa floor",
     ["repair_leak", "repair_skull_base"],
     pl("The skull is opened at the front to repair the floor of the skull and stop brain fluid leaking through the nose.",
        "खोपड़ी के आगे के भाग को खोलकर खोपड़ी के तल की मरम्मत की जाती है, ताकि नाक से मस्तिष्क द्रव का रिसाव रुके।",
        "कवटीचा पुढचा भाग उघडून कवटीच्या तळाची दुरुस्ती केली जाते, जेणेकरून नाकातून मेंदूचे पाणी गळणे थांबेल.",
        "ખોપરીનો આગળનો ભાગ ખોલી ખોપરીના તળિયાનું સમારકામ થાય છે, જેથી નાકમાંથી મગજનું પ્રવાહી લીક થતું અટકે."),
     [("infection", "c"), ("bleeding", "c"), ("eye_swelling", "c"), ("smell_loss", "c"), ("stroke", "u"), ("seizures", "u"), ("memory", "u"),
      ("csf_leak_persistent", "u"), ("meningitis", "u"), ("low_sodium", "u"), ("skull_deformity", "u"), ("wound_sensation", "u"), ("heart_attack", "u"),
      ("chest", "u"), ("dvt", "u"), ("brain_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], None, ["anterior skull base repair"])

# ======================= NEUROVASCULAR =======================
proc("aneurysm-clipping", "vascular", "Craniotomy and clipping of cerebral aneurysm",
     ["secure_aneurysm"],
     pl("The skull is opened and a small titanium clip is placed across the neck of the aneurysm to stop it bleeding.",
        "खोपड़ी खोलकर एन्यूरिज़्म की गर्दन पर छोटी टाइटेनियम क्लिप लगाई जाती है, ताकि उससे रक्तस्राव न हो।",
        "कवटी उघडून ॲन्युरिझमच्या मानेवर लहान टायटॅनियम क्लिप लावली जाते, जेणेकरून त्यातून रक्तस्राव होणार नाही.",
        "ખોપરી ખોલીને એન્યુરિઝમની ગરદન પર નાની ટાઇટેનિયમ ક્લિપ મૂકવામાં આવે છે, જેથી તેમાંથી રક્તસ્રાવ ન થાય."),
     [("bleeding", None), ("infection", None), ("stroke", None), ("brain_injury", None), ("memory", None), ("csf_leak", None), ("seizures", None),
      ("wound_sensation", None), ("incomplete_clipping", None), ("aneurysm_rupture", None), ("vasospasm", None), ("hydrocephalus", None),
      ("vision", None), ("meningitis", None), ("low_sodium", None),
      ("skull_deformity", None), ("heart_attack", None), ("chest", None), ("dvt", None), ("coma", None), ("death", None),
      ("no_improvement", None), ("resurgery", None)] + GENERAL_TAIL,
     ["form"],
     ["Discuss endovascular coiling as an alternative, and why clipping is advised for this aneurysm.",
      "Vasospasm and delayed ischaemia after SAH are disease-related; explain them separately from operative risks."],
     ["SAH", "aneurysm"],
     band_note="Frequency bands not shown: the reference form's bands for this procedure are inconsistent (heart attack and death listed as common, rare list blank).")

proc("coil-retrieval", "vascular", "Transnasal / transoral retrieval of dislodged aneurysm coil ± craniotomy",
     ["retrieve_coil"],
     pl("The coil that has moved out of place is removed through the nose or mouth; if this is not possible, the skull may need to be opened.",
        "अपनी जगह से खिसकी कॉइल को नाक या मुँह के रास्ते निकाला जाता है; यह संभव न हो तो खोपड़ी खोलनी पड़ सकती है।",
        "जागेवरून सरकलेली कॉइल नाक किंवा तोंडाच्या मार्गाने काढली जाते; ते शक्य न झाल्यास कवटी उघडावी लागू शकते.",
        "જગ્યાએથી ખસી ગયેલી કોઇલ નાક કે મોઢાના રસ્તે કાઢવામાં આવે છે; તે શક્ય ન હોય તો ખોપરી ખોલવી પડી શકે."),
     [("bleeding", None), ("no_improvement", None), ("coil_migration", None), ("coil_reextrusion", None), ("neurodeficit", None), ("ischaemia", None),
      ("stroke", None), ("vision", None), ("hormonal", None), ("smell_loss", None), ("vessel_injury", None), ("weakness", None), ("paralysis", None),
      ("infection", None), ("meningitis", None), ("csf_leak", None), ("collection", None), ("recurrence", None), ("open_surgery", None),
      ("resurgery", None)] + GENERAL_TAIL,
     ["draft"], ["Consent for the open (craniotomy) step at the same sitting, since the plan may change during the procedure."])

proc("moyamoya-edas", "vascular", "Craniotomy with EDAS (encephalo-duro-arterio-synangiosis) and duraplasty for moyamoya",
     ["collaterals"],
     pl("A scalp artery is laid on the surface of the brain so that new blood vessels can grow into the brain over the following months (indirect revascularisation).",
        "सिर की त्वचा की एक धमनी को मस्तिष्क की सतह पर रखा जाता है, ताकि अगले कुछ महीनों में मस्तिष्क में नई रक्त वाहिकाएँ बनें (अप्रत्यक्ष रिवैस्कुलराइज़ेशन)।",
        "डोक्याच्या त्वचेतील एक धमनी मेंदूच्या पृष्ठभागावर ठेवली जाते, जेणेकरून पुढील काही महिन्यांत मेंदूत नवीन रक्तवाहिन्या तयार होतील (अप्रत्यक्ष रिव्हॅस्क्युलरायझेशन).",
        "માથાની ચામડીની એક ધમનીને મગજની સપાટી પર મૂકવામાં આવે છે, જેથી આગામી મહિનાઓમાં મગજમાં નવી રક્તવાહિનીઓ બને (પરોક્ષ રિવાસ્ક્યુલરાઇઝેશન)."),
     [("seizures", None), ("no_perfusion_change", None), ("reduced_perfusion", None), ("tia", None), ("ischaemia", None), ("stroke", None), ("bleeding", None),
      ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None), ("infection", None), ("wound_dehiscence", None),
      ("icu", None), ("ventilator", None), ("rehab", None), ("anaesthesia", None), ("position", None)],
     ["draft"],
     ["Explain both options, direct and indirect revascularisation, and why this one was chosen.",
      "Say clearly that the operation aims to improve blood supply; it is not expected to restore weakness that has already happened.",
      "Your draft gives percentages for each risk. They are not shown here because their source is not stated; quote figures only from a source you can name."],
     ["moyamoya", "EDAS", "revascularisation"])

proc("dc-stroke", "vascular", "Decompressive craniectomy for malignant MCA infarct",
     ["lower_icp", "life_saving"],
     pl("A large part of the skull bone is removed so the swollen brain has room; the bone is stored (in the abdomen or thigh, or a bone bank) and replaced later.",
        "खोपड़ी की हड्डी का बड़ा भाग निकाला जाता है ताकि सूजे हुए मस्तिष्क को जगह मिले; हड्डी पेट या जाँघ में (या बोन बैंक में) रखी जाती है और बाद में वापस लगाई जाती है।",
        "कवटीच्या हाडाचा मोठा भाग काढला जातो जेणेकरून सुजलेल्या मेंदूला जागा मिळेल; हाड पोटात किंवा मांडीत (किंवा बोन बँकेत) ठेवले जाते व नंतर परत बसवले जाते.",
        "ખોપરીના હાડકાનો મોટો ભાગ કાઢવામાં આવે છે જેથી સોજાવાળા મગજને જગ્યા મળે; હાડકું પેટ કે સાથળમાં (અથવા બોન બેંકમાં) રાખી પછીથી પાછું મૂકાય છે.", "mr"),
     [("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None), ("paralysis", None),
      ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("hydrocephalus", None), ("seizures", None), ("death", None)] + GENERAL_TAIL,
     ["draft"],
     ["The operation is done to save life; it does not reverse the stroke. Discuss the likely level of disability honestly, including survival with severe disability.",
      "Record where the bone flap will be kept and that a second operation (cranioplasty) is planned."],
     ["malignant MCA", "hemicraniectomy", "DC"])

# ======================= CSF & HYDROCEPHALUS =======================
proc("evd", "csf", "External ventricular drain (EVD) insertion",
     ["drain_csf", "lower_icp"],
     pl("A thin tube is passed through a small hole in the skull into the fluid space of the brain to drain fluid and lower the pressure.",
        "खोपड़ी में छोटे छेद से पतली नली मस्तिष्क के पानी वाले भाग में डाली जाती है, ताकि पानी निकले और दबाव कम हो।",
        "कवटीला छिद्र पाडून त्यातून नळी टाकली जाते, जेणेकरून मेंदूतील पाणी निघून वाढलेले प्रेशर कमी होईल.",
        "ખોપરીમાં નાના કાણામાંથી પાતળી નળી મગજના પ્રવાહીવાળા ભાગમાં મૂકાય છે, જેથી પ્રવાહી નીકળે અને દબાણ ઘટે.", "mr"),
     [("infection", "c"), ("meningitis", "c"), ("catheter_displacement", "c"), ("bleeding", "u"), ("stroke", "u"), ("csf_leak", "u"),
      ("catheter_block", "u"), ("permanent_shunt", "u"), ("seizures", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"),
      ("brain_injury", "r"), ("death", "r"), ("no_improvement", None), ("collection", None), ("neurodeficit", None), ("paralysis", None),
      ("wound_dehiscence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["draft", "form"], ["Explain that the drain is temporary and that a permanent shunt may be needed later."], ["EVD", "ventriculostomy"])

proc("vp-shunt", "csf", "Ventriculoperitoneal (VP) shunt insertion",
     ["divert_csf", "lower_icp"],
     pl("A thin tube (shunt) is placed under the skin to drain extra fluid from the brain to the abdomen.",
        "त्वचा के नीचे पतली नली (शंट) लगाकर मस्तिष्क का अतिरिक्त पानी पेट तक पहुँचाया जाता है।",
        "त्वचेखालून पातळ नळी (शंट) बसवून मेंदूतील जास्तीचे पाणी पोटापर्यंत वळवले जाते.",
        "ચામડી નીચે પાતળી નળી (શન્ટ) મૂકી મગજનું વધારાનું પ્રવાહી પેટ સુધી લઈ જવાય છે."),
     [("infection", "c"), ("bleeding", "c"), ("shunt_misplacement", "u"), ("shunt_infection", "u"), ("shunt_malfunction", "u"), ("wound_sensation", "u"),
      ("csf_leak", "u"), ("chest", "u"), ("dvt", "u"), ("overdrainage", None), ("abdominal_shunt", None), ("heart_attack", "r"), ("stroke", "r"), ("seizures", "r"), ("tunnel_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"],
     ["For an atrial or pleural shunt, use the separate VA / VPl shunt entry.", "Shunts often need revision over a lifetime: say so."],
     ["VP shunt", "hydrocephalus", "ventriculoperitoneal"])

proc("etv", "csf", "Endoscopic procedure ± endoscopic third ventriculostomy (ETV)",
     ["bypass_block", "diagnosis"],
     pl("An endoscope is passed into the fluid spaces of the brain to make a new opening for the fluid to flow, and to inspect, biopsy or drain cysts where needed.",
        "एंडोस्कोप को मस्तिष्क के पानी वाले भाग में डालकर पानी के बहाव के लिए नया रास्ता बनाया जाता है; ज़रूरत हो तो जाँच, बायोप्सी या सिस्ट निकाला जाता है।",
        "एंडोस्कोप मेंदूच्या पाण्याच्या पोकळीत घालून पाण्याच्या प्रवाहासाठी नवीन मार्ग केला जातो; गरज असल्यास तपासणी, बायोप्सी किंवा सिस्ट काढली जाते.",
        "એન્ડોસ્કોપ મગજના પ્રવાહીવાળા ભાગમાં મૂકી પ્રવાહી વહેવા માટે નવો માર્ગ બનાવાય છે; જરૂર હોય તો તપાસ, બાયોપ્સી કે સિસ્ટ કાઢવામાં આવે છે."),
     [("infection", "c"), ("bleeding", "c"), ("hormonal", "c"), ("stroke", "u"), ("seizures", "u"), ("etv_failure", "u"), ("heart_attack", "u"),
      ("chest", "u"), ("dvt", "u"), ("meningitis", "r"), ("vision", "r"), ("brain_injury", "r"), ("csf_leak", "r"), ("vessel_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["If ETV fails, a shunt may be needed: consent for that possibility if it may be done at the same sitting."], ["ETV", "neuroendoscopy"])

proc("pf-decompression", "csf", "Posterior fossa decompression (Chiari, cerebellar stroke or bleed)",
     ["reduce_pressure"],
     pl("Bone at the back of the skull (and sometimes the top of the neck) is removed to relieve pressure at the base of the brain.",
        "खोपड़ी के पीछे (और कभी-कभी गर्दन के ऊपरी भाग) की हड्डी निकालकर मस्तिष्क के निचले भाग पर दबाव कम किया जाता है।",
        "कवटीच्या मागील (व कधी मानेच्या वरच्या) भागाचे हाड काढून मेंदूच्या तळावरील दाब कमी केला जातो.",
        "ખોપરીના પાછળના (અને ક્યારેક ગરદનના ઉપરના) ભાગનું હાડકું કાઢીને મગજના નીચેના ભાગ પરનું દબાણ ઘટાડાય છે."),
     [("infection", "c"), ("bleeding", "c"), ("vomiting", "c"), ("csf_leak", "c"), ("stroke", "u"), ("hydrocephalus", "u"), ("not_cured", "u"),
      ("deterioration", "u"), ("vision", "u"), ("low_sodium", "u"), ("skull_deformity", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"),
      ("cerebellar_mutism", "r"), ("sleep_apnoea", "r"), ("death", "r"), ("pseudomeningocele", None), ("aseptic_meningitis", None)] + GENERAL_TAIL,
     ["form"], None, ["Chiari", "PFD", "foramen magnum decompression"])

proc("syrinx-shunt", "csf", "Syrinx shunt insertion",
     ["divert_csf"],
     pl("A small tube is placed into the fluid-filled cavity inside the spinal cord to let the fluid drain away.",
        "मेरुरज्जु के अंदर पानी भरी गुहा में छोटी नली डालकर पानी निकाला जाता है।",
        "मज्जारज्जूतील पाण्याने भरलेल्या पोकळीत लहान नळी घालून पाणी बाहेर काढले जाते.",
        "કરોડરજ્જુની અંદર પાણી ભરેલા પોલાણમાં નાની નળી મૂકી પ્રવાહી કાઢવામાં આવે છે."),
     [("infection", "c"), ("no_improvement", "c"), ("deterioration", "c"), ("neurodeficit", "c"), ("bleeding", "u"), ("stroke", "u"), ("paraplegia", "u"),
      ("syrinx_function", "u"), ("shunt_misplacement", "u"), ("shunt_malfunction", "u"), ("csf_leak", "u"), ("vision", "u"), ("heart_attack", "u"),
      ("chest", "u"), ("dvt", "u"), ("death", "r")] + GENERAL_TAIL,
     ["form"], None, ["syringomyelia"])

# ======================= SPINE =======================
proc("acdf", "spine", "Anterior cervical discectomy and fusion (ACDF)",
     ["decompress_neural", "stabilise"],
     pl("Through a cut in the front of the neck, the damaged disc is removed to free the spinal cord or nerves, and a cage or bone graft is placed to fuse the bones.",
        "गर्दन के आगे चीरा लगाकर खराब डिस्क निकाली जाती है ताकि मेरुरज्जु या नसें मुक्त हों, और हड्डियाँ जोड़ने के लिए केज या हड्डी का टुकड़ा लगाया जाता है।",
        "मानेच्या पुढील बाजूने छेद घेऊन खराब चकती (डिस्क) काढली जाते, जेणेकरून मज्जारज्जू / नसांवरील दाब कमी होईल, व मणके जोडण्यासाठी केज किंवा हाडाचा तुकडा बसवला जातो.",
        "ગરદનના આગળના ભાગે ચીરો મૂકી ખરાબ ડિસ્ક કાઢવામાં આવે છે જેથી કરોડરજ્જુ કે ચેતાઓ મુક્ત થાય, અને હાડકાં જોડવા કેજ કે હાડકાનો ટુકડો મૂકાય છે.", "mr"),
     [("infection", "c"), ("graft_site_pain", "c"), ("bleeding", "u"), ("stroke", "u"), ("hoarseness", "u"), ("oesophagus", "u"), ("carotid", "u"),
      ("quadriplegia", "u"), ("nerve_root_arm", "u"), ("persistent_pain", "u"), ("nonunion", "u"), ("graft_movement", "u"), ("dysphagia", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("neck_haematoma_airway", "r"), ("death", "r"),
      ("no_improvement", None), ("csf_leak", None), ("neurodeficit", None), ("weakness", None), ("bowel_bladder", None), ("wound_dehiscence", None),
      ("implant_failure", None), ("implant_displacement", None), ("horner", None), ("adjacent_disc", None)] + GENERAL_TAIL,
     ["draft", "form"], ["Write the levels (for example C5-6) and whether a plate or a stand-alone cage is planned."], ["ACDF", "cervical disc"])

proc("cervical-laminectomy", "spine", "Cervical laminectomy",
     ["decompress_neural"],
     pl("Bone at the back of the neck is removed to relieve pressure on the spinal cord.",
        "गर्दन के पीछे की हड्डी निकालकर मेरुरज्जु पर दबाव कम किया जाता है।",
        "मानेच्या मागील बाजूचे हाड काढून मज्जारज्जूवरील दाब कमी केला जातो.",
        "ગરદનના પાછળના ભાગનું હાડકું કાઢીને કરોડરજ્જુ પરનું દબાણ ઘટાડાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_arm", "u"), ("persistent_pain", "u"), ("deterioration", "u"), ("vision", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("csf_leak", "r"), ("instability", "r"), ("quadriplegia", "r"), ("vertebral_artery", "r"),
      ("meningitis", "r"), ("death", "r"), ("c5_palsy", None), ("axial_neck_pain", None)] + GENERAL_TAIL,
     ["form"], None, ["CSM", "cervical myelopathy"])

proc("cervical-laminoplasty", "spine", "Cervical laminoplasty",
     ["decompress_neural"],
     pl("The bony arch at the back of the neck is opened and held open to make more room for the spinal cord.",
        "गर्दन के पीछे की हड्डी की कमान को खोलकर खुला रखा जाता है, ताकि मेरुरज्जु को अधिक जगह मिले।",
        "मानेच्या मागील हाडाची कमान उघडून उघडी ठेवली जाते, जेणेकरून मज्जारज्जूला जास्त जागा मिळेल.",
        "ગરદનના પાછળના હાડકાની કમાન ખોલીને ખુલ્લી રાખવામાં આવે છે, જેથી કરોડરજ્જુને વધુ જગ્યા મળે."),
     [("infection", "c"), ("graft_site_pain", "c"), ("bleeding", "u"), ("stroke", "u"), ("persistent_pain", "u"), ("deterioration", "u"), ("vision", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("csf_leak", "r"), ("instability", "r"), ("quadriplegia", "r"), ("vertebral_artery", "r"),
      ("meningitis", "r"), ("death", "r"), ("c5_palsy", None), ("axial_neck_pain", None)] + GENERAL_TAIL,
     ["form"], None, ["laminoplasty"])

proc("cervical-foraminotomy", "spine", "Cervical foraminotomy",
     ["decompress_neural", "relieve_pain"],
     pl("Bone and tissue pressing on a nerve root in the neck are removed to free the nerve.",
        "गर्दन में नस की जड़ पर दबाव डाल रही हड्डी और ऊतक निकालकर नस को मुक्त किया जाता है।",
        "मानेतील नसेच्या मुळावर दाब देणारे हाड व ऊती काढून नस मोकळी केली जाते.",
        "ગરદનમાં ચેતાના મૂળ પર દબાણ કરતું હાડકું અને પેશી કાઢીને ચેતાને મુક્ત કરાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_arm", "u"), ("persistent_pain", "u"), ("deterioration", "u"), ("vision", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("csf_leak", "r"), ("instability", "r"), ("quadriplegia", "r"), ("vertebral_artery", "r"),
      ("meningitis", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], None, ["foraminotomy", "radiculopathy"])

proc("lumbar-discectomy", "spine", "Lumbar discectomy / decompression (open or minimally invasive)",
     ["decompress_neural", "relieve_pain"],
     pl("The part of the disc (and any bone) pressing on the nerves in the lower back is removed.",
        "कमर में नसों पर दबाव डाल रहे डिस्क के भाग (और हड्डी) को निकाला जाता है।",
        "कमरेतील नसांवर दाब देणारा चकतीचा (डिस्क) भाग (व हाड) काढला जातो.",
        "કમરમાં ચેતાઓ પર દબાણ કરતો ડિસ્કનો ભાગ (અને હાડકું) કાઢવામાં આવે છે.", "mr"),
     [("infection", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_leg", "u"), ("bowel_bladder", "u"), ("dural_tear", "u"), ("persistent_pain", "u"),
      ("recurrence", "u"), ("csf_leak", "u"), ("vision", "u"), ("adjacent_disc", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"),
      ("paraplegia", "r"), ("instability", "r"), ("death", "r"), ("no_improvement", None), ("weakness", None), ("wound_dehiscence", None)] + GENERAL_TAIL,
     ["form", "draft"],
     ["Write the level and side (for example left L5-S1).",
      "Your L5-S1 draft lists quadriparesis / quadriplegia. Lumbar surgery does not put the arms at risk, so it is left out here; 'loss of power in both legs' and nerve-root weakness cover the real risk."],
     ["PIVD", "slipped disc", "microdiscectomy", "MIS discectomy", "lumbar canal stenosis"])

proc("lumbar-fusion", "spine", "Lumbar laminectomy, decompression and fusion (PLIF / TLIF / pedicle screws)",
     ["decompress_neural", "stabilise", "relieve_pain"],
     pl("Bone pressing on the nerves in the lower back is removed and the spine is fixed with metal screws, rods and a cage so the bones fuse.",
        "कमर में नसों पर दबाव डाल रही हड्डी निकाली जाती है और रीढ़ को धातु के स्क्रू, रॉड और केज से स्थिर किया जाता है, ताकि हड्डियाँ जुड़ें।",
        "कमरेतील नसांवर दाब देणारे हाड काढले जाते व मणका धातूचे स्क्रू, रॉड व केजने स्थिर केला जातो, जेणेकरून मणके जुळतील.",
        "કમરમાં ચેતાઓ પર દબાણ કરતું હાડકું કાઢીને કરોડને ધાતુના સ્ક્રૂ, રોડ અને કેજથી સ્થિર કરાય છે, જેથી હાડકાં જોડાય."),
     [("infection", "c"), ("graft_site_pain", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_leg", "u"), ("bowel_bladder", "u"), ("dural_tear", "u"),
      ("persistent_pain", "u"), ("csf_leak", "u"), ("adjacent_disc", "u"), ("screw_misplacement", "u"), ("implant_failure", "u"), ("nonunion", "u"),
      ("vision", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("paraplegia", "r"), ("major_vessel", "r"), ("death", "r"),
      ("no_improvement", None), ("implant_displacement", None), ("recurrence", None), ("wound_dehiscence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["draft", "form"],
     ["Write the levels and the type of fusion.",
      "Your PLIF draft gives a percentage for each risk. They are not shown here because their source is not stated."],
     ["PLIF", "TLIF", "listhesis", "pedicle screw"])

proc("lumbar-revision", "spine", "Re-exploration of lumbar spine with repositioning of screw",
     ["decompress_neural", "stabilise"],
     pl("The previous operation site is reopened and the screw is adjusted or replaced.",
        "पहले के ऑपरेशन की जगह फिर से खोलकर स्क्रू को ठीक किया या बदला जाता है।",
        "आधीच्या शस्त्रक्रियेची जागा पुन्हा उघडून स्क्रू व्यवस्थित केला किंवा बदलला जातो.",
        "અગાઉના ઓપરેશનની જગ્યા ફરી ખોલી સ્ક્રૂ ગોઠવવામાં કે બદલવામાં આવે છે."),
     [("bleeding", None), ("no_improvement", None), ("paraplegia", None), ("bowel_bladder", None), ("infection", None), ("csf_leak", None),
      ("implant_failure", None), ("implant_displacement", None), ("recurrence", None), ("wound_dehiscence", None), ("resurgery", None)] + GENERAL_TAIL,
     ["draft"], ["Revision surgery carries higher risks of CSF leak and infection than the first operation: say so."], ["revision", "screw malposition"])

proc("disc-replacement", "spine", "Lumbar disc replacement",
     ["relieve_pain"],
     pl("The damaged disc is removed through the abdomen and replaced with an artificial disc.",
        "पेट के रास्ते खराब डिस्क निकालकर कृत्रिम डिस्क लगाई जाती है।",
        "पोटाच्या मार्गाने खराब चकती काढून कृत्रिम चकती बसवली जाते.",
        "પેટના રસ્તે ખરાબ ડિસ્ક કાઢીને કૃત્રિમ ડિસ્ક મૂકવામાં આવે છે."),
     [("infection", "c"), ("persistent_pain", "c"), ("adjacent_disc", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_leg", "u"),
      ("bowel_bladder", "u"), ("bowel_injury", "u"), ("dural_tear", "u"), ("csf_leak", "u"), ("retrograde_ejaculation", "u"), ("sexual_dysfunction", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("meningitis", "r"), ("prosthesis_migration", "r"), ("listhesis", "r"), ("major_vessel", "r"),
      ("paraplegia", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["Discuss retrograde ejaculation and sexual dysfunction privately and in plain words."], ["ADR", "artificial disc"])

proc("dorsal-tumour-fixation", "spine", "Dorsal laminectomy and fixation for spinal tumour (e.g. haemangioma)",
     ["decompress_neural", "stabilise"],
     pl("Bone at the back of the spine is removed to relieve pressure on the spinal cord, and the spine is fixed with screws and rods.",
        "रीढ़ के पीछे की हड्डी निकालकर मेरुरज्जु पर दबाव कम किया जाता है और रीढ़ को स्क्रू और रॉड से स्थिर किया जाता है।",
        "मणक्याच्या मागील बाजूचे हाड काढून मज्जातंतूवरील दाब कमी केला जातो व मणका स्क्रू व रॉडने स्थिर केला जातो.",
        "કરોડના પાછળના ભાગનું હાડકું કાઢીને કરોડરજ્જુ પરનું દબાણ ઘટાડાય છે અને કરોડને સ્ક્રૂ અને રોડથી સ્થિર કરાય છે.", "mr"),
     [("subtotal", None), ("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None),
      ("sensory_deficit", None), ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("recurrence", None), ("radiotherapy", None),
      ("paraplegia", None), ("bowel_bladder", None), ("implant_failure", None), ("implant_displacement", None)] + GENERAL_TAIL,
     ["draft"],
     ["Vascular tumours can bleed heavily, so only part may be removed: explain this and the possible need for radiotherapy.",
      "State the current power and bladder/bowel status, and that recovery is uncertain.",
      "Preoperative embolisation, if planned, needs its own consent."],
     ["haemangioma", "vertebral haemangioma", "spinal tumour"])

proc("dorsal-tumour-excision", "spine", "Dorsal laminectomy, excision of spinal tumour and fixation (e.g. cavernoma)",
     ["decompress_neural", "stabilise", "diagnosis", "early_mobilisation", "prevent_rebleed"],
     pl("Bone at the back of the spine is removed, the tumour pressing on the spinal cord is taken out, and the spine is fixed with screws and rods.",
        "रीढ़ के पीछे की हड्डी निकालकर मेरुरज्जु पर दबाव डाल रही गांठ निकाली जाती है और रीढ़ को स्क्रू और रॉड से स्थिर किया जाता है।",
        "मणक्याच्या मागील बाजूचे हाड काढून मज्जातंतूवरील गाठ काढली जाते, दाब कमी केला जातो व मणका स्थिर केला जातो.",
        "કરોડના પાછળના ભાગનું હાડકું કાઢી કરોડરજ્જુ પર દબાણ કરતી ગાંઠ કાઢવામાં આવે છે અને કરોડને સ્ક્રૂ અને રોડથી સ્થિર કરાય છે.", "mr"),
     [("subtotal", None), ("bleeding", None), ("no_improvement", None), ("collection", None), ("csf_leak", None), ("neurodeficit", None),
      ("sensory_deficit", None), ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("recurrence", None), ("paraplegia", None),
      ("bowel_bladder", None), ("implant_failure", None), ("implant_displacement", None)] + GENERAL_TAIL,
     ["draft"],
     ["State the current power and bladder/bowel status, and that how much and when strength returns will only be known with time."],
     ["cavernoma", "spinal cavernoma", "intramedullary"])

# ======================= FUNCTIONAL =======================
proc("dbs", "functional", "Deep brain stimulation (DBS)",
     ["control_symptoms"],
     pl("Thin wires are placed in a specific target deep in the brain and connected to a battery under the skin of the chest to control movement-disorder symptoms.",
        "मस्तिष्क के अंदर एक खास जगह पर पतले तार लगाए जाते हैं और छाती की त्वचा के नीचे बैटरी से जोड़े जाते हैं, ताकि गति विकार के लक्षण नियंत्रित हों।",
        "मेंदूतील विशिष्ट जागी पातळ तारा बसवून छातीच्या त्वचेखालील बॅटरीला जोडल्या जातात, जेणेकरून हालचालीच्या विकाराची लक्षणे नियंत्रित होतील.",
        "મગજની અંદર ચોક્કસ જગ્યાએ પાતળા વાયર મૂકી છાતીની ચામડી નીચેની બેટરી સાથે જોડાય છે, જેથી હલનચલનના રોગનાં લક્ષણો નિયંત્રિત થાય."),
     [("infection", "c"), ("partial_success", "c"), ("bleeding", "u"), ("stroke", "u"), ("vision", "u"), ("memory", "u"), ("psych", "u"), ("speech", "u"),
      ("hardware_infection", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("hardware_erosion", "r"), ("device_malfunction", "r"),
      ("seizures", "r"), ("csf_leak", "r"), ("brain_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["Explain battery replacement in the future and programming visits.", "If the operation is done awake, explain what the patient will experience."], ["DBS", "Parkinson"])

proc("mvd", "functional", "Microvascular decompression for trigeminal neuralgia",
     ["relieve_pain"],
     pl("Through a small opening behind the ear, the blood vessel pressing on the facial (trigeminal) nerve is moved and separated with a small cushion.",
        "कान के पीछे छोटे से छेद से चेहरे की (ट्राइजेमिनल) नस पर दबाव डाल रही रक्त वाहिका को हटाकर छोटे गद्दे से अलग किया जाता है।",
        "कानामागील लहान छिद्रातून चेहऱ्याच्या (ट्रायजेमिनल) नसेवर दाब देणारी रक्तवाहिनी बाजूला करून लहान गादीने वेगळी केली जाते.",
        "કાનની પાછળના નાના કાણામાંથી ચહેરાની (ટ્રાઇજેમિનલ) ચેતા પર દબાણ કરતી રક્તવાહિનીને ખસેડી નાની ગાદીથી અલગ કરાય છે."),
     [("infection", "c"), ("bleeding", "c"), ("pain_recurrence", "c"), ("facial_numbness", "c"), ("stroke", "u"), ("csf_leak", "u"), ("chewing_weakness", "u"),
      ("corneal_numbness", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("anaesthesia_dolorosa", "r"), ("meningitis", "r"),
      ("seizures", "r"), ("hydrocephalus", "r"), ("bradycardia", "r"), ("death", "r"), ("hearing_loss", None), ("facial_weakness", None), ("imbalance", None)] + GENERAL_TAIL,
     ["form"], None, ["MVD", "trigeminal neuralgia"])

proc("percutaneous-tn", "functional", "Percutaneous procedure for trigeminal neuralgia (radiofrequency or glycerol)",
     ["relieve_pain"],
     pl("A needle is passed through the cheek to the trigeminal nerve, which is treated with heat or glycerol to reduce pain.",
        "गाल से सुई को ट्राइजेमिनल नस तक पहुँचाकर गर्मी या ग्लिसरॉल से नस का इलाज किया जाता है ताकि दर्द कम हो।",
        "गालातून सुई ट्रायजेमिनल नसेपर्यंत नेऊन उष्णता किंवा ग्लिसरॉलने नसेवर उपचार केले जातात, जेणेकरून वेदना कमी होईल.",
        "ગાલમાંથી સોય ટ્રાઇજેમિનલ ચેતા સુધી લઈ જઈ ગરમી કે ગ્લિસરોલથી ચેતાની સારવાર થાય છે, જેથી દુખાવો ઘટે."),
     [("infection", "c"), ("bleeding", "c"), ("pain_recurrence", "c"), ("facial_numbness", "c"), ("stroke", "u"), ("chewing_weakness", "u"),
      ("corneal_numbness", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("anaesthesia_dolorosa", "r"), ("meningitis", "r"),
      ("bradycardia", "r"), ("death", "r"), ("anaesthesia", None)],
     ["form"], None, ["RF rhizotomy", "glycerol rhizolysis"])

# ======================= PERIPHERAL NERVE & BIOPSY =======================
proc("carpal-tunnel", "peripheral", "Carpal tunnel release", ["free_nerve", "relieve_pain"],
     pl("The ligament over the median nerve at the wrist is cut to free the nerve.",
        "कलाई पर मीडियन नस के ऊपर की पट्टी (लिगामेंट) काटकर नस को मुक्त किया जाता है।",
        "मनगटावरील मीडियन नसेवरील पट्टा (लिगामेंट) कापून नस मोकळी केली जाते.",
        "કાંડા પર મીડિયન ચેતા ઉપરનો પટ્ટો (લિગામેન્ટ) કાપીને ચેતાને મુક્ત કરાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("persistent_numbness", "u"), ("not_cured", "u"), ("tendon_injury", "u"), ("nerve_injury", "u"),
      ("wrist_pain", "u"), ("scar_pain", "u"), ("crps", "r"), ("death", "r"), ("anaesthesia", None)],
     ["form"], ["Write the side."], ["CTS", "median nerve"])

proc("ulnar-decompression", "peripheral", "Ulnar nerve decompression at the elbow", ["free_nerve"],
     pl("The ulnar nerve at the elbow is freed from the tissues trapping it.",
        "कोहनी पर अल्नर नस को दबाने वाले ऊतकों से मुक्त किया जाता है।",
        "कोपरावरील अल्नर नस दाबणाऱ्या ऊतींपासून मोकळी केली जाते.",
        "કોણી પર અલ્નર ચેતાને દબાવતી પેશીઓથી મુક્ત કરાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("nerve_injury", "u"), ("persistent_numbness", "u"), ("tendon_injury", "u"), ("scar_pain", "u"),
      ("recurrence", "u"), ("not_cured", "u"), ("chest", "u"), ("dvt", "u"), ("crps", "r"), ("heart_attack", "r"), ("stroke", "r"), ("death", "r"), ("anaesthesia", None)],
     ["form"], ["Write the side."], ["cubital tunnel"])

proc("muscle-biopsy", "peripheral", "Muscle biopsy", ["diagnosis"],
     pl("A small piece of muscle is taken through a small cut to diagnose a muscle disease.",
        "मांसपेशी की बीमारी के निदान के लिए छोटे चीरे से मांसपेशी का छोटा टुकड़ा लिया जाता है।",
        "स्नायूंच्या आजाराच्या निदानासाठी लहान छेदातून स्नायूचा लहान तुकडा घेतला जातो.",
        "સ્નાયુના રોગના નિદાન માટે નાના ચીરામાંથી સ્નાયુનો નાનો ટુકડો લેવાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("nondiagnostic", "u"), ("nerve_injury", "u"), ("death", "r"), ("anaesthesia", None)],
     ["form"], ["Name the muscle and side."], None)

proc("nerve-biopsy", "peripheral", "Nerve biopsy", ["diagnosis"],
     pl("A small piece of a sensory nerve (usually at the ankle) is taken to diagnose a nerve disease.",
        "नस की बीमारी के निदान के लिए संवेदी नस (आमतौर पर टखने पर) का छोटा टुकड़ा लिया जाता है।",
        "नसेच्या आजाराच्या निदानासाठी संवेदी नसेचा (सहसा घोट्याजवळ) लहान तुकडा घेतला जातो.",
        "ચેતાના રોગના નિદાન માટે સંવેદી ચેતા (સામાન્ય રીતે ઘૂંટી પાસે)નો નાનો ટુકડો લેવાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("nondiagnostic", "u"), ("biopsy_numb_area", "u"), ("death", "r"), ("anaesthesia", None)],
     ["form"], ["Name the nerve and side; the numb area is expected, explain where it will be."], ["sural nerve biopsy"])

# ======================= NEUROCRITICAL CARE =======================
proc("tracheostomy", "critical", "Surgical (open) tracheostomy", ["secure_airway"],
     pl("An opening is made in the front of the neck into the windpipe and a breathing tube is placed.",
        "गर्दन के आगे श्वास नली में छेद करके सांस की नली (ट्यूब) लगाई जाती है।",
        "मानेच्या पुढील बाजूने श्वासनलिकेत छिद्र करून श्वासाची नळी बसवली जाते.",
        "ગરદનના આગળના ભાગે શ્વાસનળીમાં કાણું કરી શ્વાસની નળી મૂકવામાં આવે છે."),
     [("bleeding", None), ("infection", None), ("injury_neck_structures", None), ("neck_vessels", None), ("trachea_injury", None), ("tube_block", None),
      ("tube_displacement", None), ("pneumothorax", None), ("pneumomediastinum", None), ("te_fistula", None), ("oesophagus", None), ("trachea_fistula", None),
      ("respiratory_failure", None), ("surgical_emphysema", None), ("tracheal_stenosis", None), ("no_improvement", None), ("wound_dehiscence", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["draft"], ["Explain the plan for weaning and decannulation, and tracheostomy care if the patient goes home with it."], ["trach", "open tracheostomy", "surgical tracheostomy"])

# ======================= GENERAL TEMPLATES =======================
proc("general-craniotomy", "general", "Cranial surgery: general list", ["reduce_pressure"],
     pl("Write the planned operation in simple words here.", "यहाँ नियोजित ऑपरेशन सरल शब्दों में लिखें।", "येथे नियोजित शस्त्रक्रिया सोप्या शब्दांत लिहा.", "અહીં આયોજિત ઓપરેશન સરળ શબ્દોમાં લખો."),
     [("bleeding", None), ("no_improvement", None), ("neurodeficit", None), ("weakness", None), ("paralysis", None), ("infection", None), ("csf_leak", None),
      ("collection", None), ("recollection", None), ("wound_dehiscence", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["draft"], ["Start from this list only when no specific procedure fits, and add the risks specific to the operation."], ["generic", "template"])

proc("general-spine", "general", "Spine surgery: general list", ["decompress_neural"],
     pl("Write the planned operation in simple words here.", "यहाँ नियोजित ऑपरेशन सरल शब्दों में लिखें।", "येथे नियोजित शस्त्रक्रिया सोप्या शब्दांत लिहा.", "અહીં આયોજિત ઓપરેશન સરળ શબ્દોમાં લખો."),
     [("bleeding", None), ("no_improvement", None), ("neurodeficit", None), ("weakness", None), ("paraplegia", None), ("bowel_bladder", None), ("infection", None),
      ("csf_leak", None), ("implant_failure", None), ("implant_displacement", None), ("recurrence", None), ("wound_dehiscence", None), ("resurgery", None),
      ("death", None)] + GENERAL_TAIL,
     ["draft"], ["For cervical or high thoracic surgery, add loss of power in arms and legs and breathing problems."], ["generic", "template"])


# ======================= v0.14 aims =======================
aim("csf_sample", "To collect spinal fluid for tests", "जाँच के लिए मेरु द्रव का नमूना लेना", "तपासणीसाठी मेरुद्रवाचा नमुना घेणे", "તપાસ માટે કરોડરજ્જુના પ્રવાહીનો નમૂનો લેવો")
aim("measure_csf", "To measure or lower the spinal fluid pressure", "मेरु द्रव का दबाव मापना या कम करना", "मेरुद्रवाचा दाब मोजणे किंवा कमी करणे", "કરોડરજ્જુના પ્રવાહીનું દબાણ માપવું કે ઘટાડવું")
aim("lumbar_drain", "To drain spinal fluid for a few days (for example, to help a CSF leak heal)", "कुछ दिनों तक मेरु द्रव निकालना (जैसे CSF लीक ठीक होने में मदद के लिए)", "काही दिवस मेरुद्रव काढणे (उदा. CSF गळती भरून येण्यासाठी)", "થોડા દિવસ કરોડરજ્જુનું પ્રવાહી કાઢવું (જેમ કે CSF લીક રૂઝાવા માટે)")
aim("central_access", "To give medicines, fluids and nutrition into a large vein, and to monitor pressures", "बड़ी नस में दवाएँ, तरल और पोषण देना तथा दबाव मापना", "मोठ्या शिरेत औषधे, द्रव व पोषण देणे आणि दाब मोजणे", "મોટી નસમાં દવાઓ, પ્રવાહી અને પોષણ આપવું તથા દબાણ માપવું")
aim("bp_monitoring", "To monitor blood pressure continuously and take blood samples", "लगातार रक्तचाप मापना और खून के नमूने लेना", "सतत रक्तदाब मोजणे व रक्ताचे नमुने घेणे", "સતત બ્લડ પ્રેશર માપવું અને લોહીના નમૂના લેવા")
aim("drain_urine", "To drain urine and measure urine output", "पेशाब निकालना और उसकी मात्रा मापना", "लघवी बाहेर काढणे व तिचे प्रमाण मोजणे", "પેશાબ કાઢવો અને તેનું પ્રમાણ માપવું")
aim("airway_support", "To protect the airway and support breathing with a ventilator", "श्वास मार्ग की रक्षा करना और वेंटिलेटर से सांस में सहायता देना", "श्वासमार्गाचे संरक्षण करणे व व्हेंटिलेटरने श्वासाला आधार देणे", "શ્વાસમાર્ગનું રક્ષણ કરવું અને વેન્ટિલેટરથી શ્વાસમાં મદદ કરવી")
aim("enteral_access", "To give feeds and medicines, or to empty the stomach", "खाना और दवाएँ देना, या पेट खाली करना", "अन्न व औषधे देणे किंवा पोट रिकामे करणे", "ખોરાક અને દવાઓ આપવી, અથવા પેટ ખાલી કરવું")
aim("drain_chest", "To drain air, blood or fluid from around the lung", "फेफड़े के चारों ओर से हवा, खून या पानी निकालना", "फुफ्फुसाभोवतीची हवा, रक्त किंवा पाणी काढणे", "ફેફસાંની આસપાસથી હવા, લોહી કે પ્રવાહી કાઢવું")
aim("remove_antibodies", "To remove harmful antibodies from the blood (for example in GBS or myasthenia)", "खून से हानिकारक एंटीबॉडी निकालना (जैसे GBS या मायस्थीनिया में)", "रक्तातील हानिकारक अँटिबॉडी काढणे (उदा. GBS किंवा मायस्थेनियामध्ये)", "લોહીમાંથી હાનિકારક એન્ટિબોડી કાઢવી (જેમ કે GBS કે માયસ્થેનિયામાં)")
aim("transfuse", "To replace blood loss or correct low blood counts or clotting", "खून की कमी पूरी करना या रक्त कोशिकाओं / थक्के की कमी ठीक करना", "रक्तस्रावाची भरपाई करणे किंवा रक्तपेशी / गोठण्याची कमतरता दूर करणे", "લોહીની ખોટ પૂરી કરવી કે રક્તકણો / જામવાની ઊણપ સુધારવી")
aim("image_vessels", "To show the blood vessels of the brain in detail", "मस्तिष्क की रक्त वाहिकाओं को विस्तार से देखना", "मेंदूच्या रक्तवाहिन्या सविस्तर पाहणे", "મગજની રક્તવાહિનીઓ વિગતે જોવી")
aim("remove_clot_artery", "To remove the clot blocking a brain artery", "मस्तिष्क की धमनी को बंद करने वाले थक्के को निकालना", "मेंदूची धमनी बंद करणारी गुठळी काढणे", "મગજની ધમની બંધ કરતો ગઠ્ઠો કાઢવો")
aim("restore_skull", "To replace the missing part of the skull, protect the brain and restore shape", "खोपड़ी के निकाले गए भाग को वापस लगाना, मस्तिष्क की रक्षा और आकार ठीक करना", "कवटीचा काढलेला भाग पुन्हा बसवणे, मेंदूचे संरक्षण व आकार पूर्ववत करणे", "ખોપરીનો કાઢેલો ભાગ ફરી મૂકવો, મગજનું રક્ષણ અને આકાર સુધારવો")
aim("strengthen_vertebra", "To strengthen the broken vertebra and relieve pain", "टूटी कशेरुका को मज़बूत करना और दर्द कम करना", "तुटलेला मणका मजबूत करणे व वेदना कमी करणे", "તૂટેલા મણકાને મજબૂત કરવો અને દુખાવો ઘટાડવો")
aim("control_seizures", "To stop or reduce seizures", "दौरों को रोकना या कम करना", "झटके थांबवणे किंवा कमी करणे", "ખેંચ બંધ કરવી કે ઘટાડવી")
aim("remove_avm", "To remove the abnormal blood vessels and prevent bleeding", "असामान्य रक्त वाहिकाओं को निकालना और रक्तस्राव रोकना", "असामान्य रक्तवाहिन्या काढणे व रक्तस्राव टाळणे", "અસામાન્ય રક્તવાહિનીઓ કાઢવી અને રક્તસ્રાવ અટકાવવો")
aim("close_defect", "To close the open defect on the back and prevent infection", "पीठ पर खुले दोष को बंद करना और संक्रमण रोकना", "पाठीवरील उघडा दोष बंद करणे व संसर्ग टाळणे", "પીઠ પરની ખુલ્લી ખામી બંધ કરવી અને ચેપ અટકાવવો")
aim("reshape_skull", "To reshape the skull and give the brain room to grow", "खोपड़ी को सही आकार देना और मस्तिष्क को बढ़ने की जगह देना", "कवटीला योग्य आकार देणे व मेंदूला वाढण्यासाठी जागा देणे", "ખોપરીને યોગ્ય આકાર આપવો અને મગજને વધવા જગ્યા આપવી")

LOCAL_TAIL = []   # bedside procedures under local anaesthetic or sedation: no operating-table items

# ======================= CRITICAL CARE (v0.14) =======================
proc("lumbar-puncture", "critical", "Lumbar puncture", ["csf_sample", "measure_csf"],
     pl("A thin needle is passed between the bones of the lower back, under local anaesthetic, to collect spinal fluid.",
        "लोकल एनेस्थीसिया देकर कमर की हड्डियों के बीच पतली सुई डालकर मेरु द्रव निकाला जाता है।",
        "स्थानिक भूल देऊन कमरेच्या मणक्यांमधून पातळ सुई घालून मेरुद्रव काढले जाते.",
        "લોકલ એનેસ્થેસિયા આપી કમરના મણકા વચ્ચેથી પાતળી સોય નાખીને કરોડરજ્જુનું પ્રવાહી કાઢવામાં આવે છે."),
     [("pdph", None), ("back_pain", None), ("failed_procedure", None), ("nerve_root_irritation", None), ("spinal_haematoma", None), ("infection", None),
      ("meningitis", None), ("csf_leak", None), ("herniation", None)],
     ["clinical"],
     ["If raised intracranial pressure or a mass lesion is possible, image the brain first.",
      "Check platelets, clotting and anticoagulant or antiplatelet drugs before the procedure."],
     ["LP", "spinal tap"])

proc("central-line", "critical", "Central venous catheter (central line) insertion", ["central_access"],
     pl("A thin tube is placed into a large vein in the neck, chest or groin, usually with ultrasound guidance, under local anaesthetic.",
        "लोकल एनेस्थीसिया देकर, आमतौर पर अल्ट्रासाउंड की मदद से, गर्दन, छाती या जाँघ की बड़ी नस में पतली नली डाली जाती है।",
        "स्थानिक भूल देऊन, सहसा अल्ट्रासाऊंडच्या मदतीने, मान, छाती किंवा जांघेतील मोठ्या शिरेत पातळ नळी घातली जाते.",
        "લોકલ એનેસ્થેસિયા આપી, સામાન્ય રીતે અલ્ટ્રાસાઉન્ડની મદદથી, ગરદન, છાતી કે જાંઘની મોટી નસમાં પાતળી નળી મૂકવામાં આવે છે."),
     [("local_bleeding", None), ("arterial_puncture", None), ("pneumothorax", None), ("haemothorax", None), ("line_infection", None), ("vein_thrombosis", None),
      ("air_embolism_line", None), ("arrhythmia", None), ("misplacement", None), ("guidewire", None), ("nerve_injury_local", None), ("failed_procedure", None)],
     ["clinical"],
     ["With raised intracranial pressure, avoid a steep head-down position and prefer a site that does not obstruct neck veins if possible.",
      "Confirm the tip position before use."],
     ["CVC", "CVP line", "central line"])

proc("arterial-line", "critical", "Arterial line insertion", ["bp_monitoring"],
     pl("A thin tube is placed in an artery, usually at the wrist, to measure blood pressure beat by beat and take blood samples.",
        "आमतौर पर कलाई की धमनी में पतली नली डाली जाती है, ताकि हर धड़कन का रक्तचाप मापा जा सके और खून के नमूने लिए जा सकें।",
        "सहसा मनगटातील धमनीत पातळ नळी घातली जाते, जेणेकरून प्रत्येक ठोक्याचा रक्तदाब मोजता येईल व रक्ताचे नमुने घेता येतील.",
        "સામાન્ય રીતે કાંડાની ધમનીમાં પાતળી નળી મૂકાય છે, જેથી દરેક ધબકારાનું બ્લડ પ્રેશર માપી શકાય અને લોહીના નમૂના લઈ શકાય."),
     [("local_bleeding", None), ("limb_ischaemia", None), ("artery_block", None), ("line_infection", None), ("pseudoaneurysm", None),
      ("nerve_injury_local", None), ("disconnection_bleed", None), ("failed_procedure", None)],
     ["clinical"], ["Check the circulation of the hand before and after (for example, a modified Allen test, by local practice)."], ["art line", "radial line", "IBP"])

proc("urinary-catheter", "critical", "Urinary catheterisation", ["drain_urine"],
     pl("A soft tube is passed through the urine passage into the bladder, using local anaesthetic gel, and held with a small balloon.",
        "लोकल एनेस्थीसिया जेल लगाकर पेशाब की नली से मूत्राशय में मुलायम नली डाली जाती है और छोटे गुब्बारे से रोकी जाती है।",
        "स्थानिक भुलीचे जेल लावून मूत्रमार्गातून मूत्राशयात मऊ नळी घातली जाते व लहान फुग्याने धरून ठेवली जाते.",
        "લોકલ એનેસ્થેસિયા જેલ લગાવી પેશાબની નળીમાંથી મૂત્રાશયમાં નરમ નળી મૂકાય છે અને નાના ફુગ્ગાથી રોકી રખાય છે."),
     [("discomfort", None), ("uti", None), ("urethral_injury", None), ("catheter_block", None), ("bladder_spasm", None), ("paraphimosis", None),
      ("stricture", None), ("retention_after", None), ("failed_procedure", None)],
     ["clinical"], ["If it cannot be passed, do not force it; a urology opinion or a suprapubic catheter may be needed.", "Remove the catheter as soon as it is no longer needed."],
     ["Foley", "catheter", "urinary catheterization"])

proc("intubation", "critical", "Endotracheal intubation and mechanical ventilation", ["airway_support"],
     pl("After medicines to sedate and relax the patient, a breathing tube is passed through the mouth into the windpipe and connected to a ventilator.",
        "बेहोशी और मांसपेशियों को ढीला करने की दवा देने के बाद मुँह से श्वास नली में नली डालकर वेंटिलेटर से जोड़ी जाती है।",
        "भूल व स्नायू शिथिल करणारी औषधे दिल्यानंतर तोंडातून श्वासनलिकेत नळी घालून व्हेंटिलेटरला जोडली जाते.",
        "બેહોશી અને સ્નાયુ ઢીલા કરવાની દવા આપ્યા પછી મોઢેથી શ્વાસનળીમાં નળી નાખી વેન્ટિલેટર સાથે જોડાય છે."),
     [("dental", None), ("sore_throat", None), ("airway_injury", None), ("low_oxygen", None), ("difficult_airway", None), ("oesophageal_intubation", None),
      ("aspiration", None), ("low_bp", None), ("airway_spasm", None), ("icp_rise", None), ("vap", None), ("barotrauma", None), ("tracheal_stenosis", None),
      ("ventilator", None), ("death", None)],
     ["clinical"],
     ["In trauma, keep the cervical spine protected (manual in-line stabilisation).",
      "Explain that a tracheostomy may be needed if ventilation is prolonged."],
     ["ETT", "intubation", "ventilation", "mechanical ventilation"])

proc("ng-tube", "critical", "Nasogastric / orogastric tube insertion", ["enteral_access"],
     pl("A thin tube is passed through the nose (or mouth) into the stomach. Its position is checked (pH or X-ray) before it is used.",
        "नाक (या मुँह) से पतली नली पेट तक डाली जाती है। उपयोग से पहले उसकी स्थिति जाँची जाती है (pH या एक्स-रे)।",
        "नाकातून (किंवा तोंडातून) पातळ नळी पोटापर्यंत घातली जाते. वापरापूर्वी तिची स्थिती तपासली जाते (pH किंवा एक्स-रे).",
        "નાક (કે મોઢા)માંથી પાતળી નળી પેટ સુધી નાખવામાં આવે છે. વાપરતાં પહેલાં તેની સ્થિતિ તપાસાય છે (pH કે એક્સ-રે)."),
     [("discomfort", None), ("nose_bleed", None), ("tube_in_lung", None), ("aspiration", None), ("intracranial_tube", None), ("oesophagus", None),
      ("sinusitis", None), ("tube_displacement", None), ("tube_block", None)],
     ["clinical"], ["Never feed before the position is confirmed.", "Use the mouth (orogastric) route if a skull-base fracture is suspected."], ["NG tube", "Ryle's tube", "OG tube", "feeding tube"])

proc("chest-drain", "critical", "Intercostal chest drain insertion", ["drain_chest"],
     pl("A tube is placed between the ribs into the chest, under local anaesthetic, to drain air, blood or fluid.",
        "लोकल एनेस्थीसिया देकर पसलियों के बीच से छाती में नली डाली जाती है, ताकि हवा, खून या पानी निकले।",
        "स्थानिक भूल देऊन बरगड्यांमधून छातीत नळी घातली जाते, जेणेकरून हवा, रक्त किंवा पाणी बाहेर येईल.",
        "લોકલ એનેસ્થેસિયા આપી પાંસળીઓ વચ્ચેથી છાતીમાં નળી મૂકાય છે, જેથી હવા, લોહી કે પ્રવાહી નીકળે."),
     [("discomfort", None), ("local_bleeding", None), ("haemothorax", None), ("organ_injury", None), ("infection", None), ("empyema", None),
      ("surgical_emphysema", None), ("reexpansion", None), ("drain_dislodge", None), ("misplacement", None), ("failed_procedure", None), ("death", None)],
     ["clinical"], ["Ultrasound guidance is recommended for fluid."], ["ICD", "intercostal drain", "chest tube"])

proc("plasma-exchange", "critical", "Therapeutic plasma exchange (plasmapheresis)", ["remove_antibodies"],
     pl("Blood is passed through a machine through a large-vein catheter; the plasma is removed and replaced with albumin or donor plasma. Usually 5 sessions over several days.",
        "बड़ी नस की नली से खून मशीन से गुज़ारा जाता है; प्लाज़्मा निकालकर एल्ब्यूमिन या दाता के प्लाज़्मा से बदला जाता है। आमतौर पर कुछ दिनों में 5 सत्र।",
        "मोठ्या शिरेतील नळीद्वारे रक्त यंत्रातून फिरवले जाते; प्लाझ्मा काढून अल्ब्युमिन किंवा दात्याच्या प्लाझ्माने बदलला जातो. सहसा काही दिवसांत 5 सत्रे.",
        "મોટી નસની નળી દ્વારા લોહી મશીનમાંથી પસાર કરાય છે; પ્લાઝ્મા કાઢી આલ્બ્યુમિન કે દાતાના પ્લાઝ્માથી બદલાય છે. સામાન્ય રીતે થોડા દિવસોમાં 5 સત્ર."),
     [("low_bp", None), ("citrate", None), ("replacement_reaction", None), ("clotting_low", None), ("electrolyte", None), ("line_infection", None),
      ("arterial_puncture", None), ("pneumothorax", None), ("vein_thrombosis", None), ("partial_success", None)],
     ["clinical"], ["The catheter insertion carries the central-line risks: consent for both.", "Explain intravenous immunoglobulin as the main alternative."], ["PLEX", "TPE", "plasmapheresis", "GBS", "myasthenia"])

proc("transfusion", "critical", "Blood and blood product transfusion", ["transfuse"],
     pl("Donated blood, platelets or plasma, tested and matched, are given through a vein.",
        "जाँचा और मिलान किया गया दान का खून, प्लेटलेट या प्लाज़्मा नस से दिया जाता है।",
        "तपासलेले व जुळवलेले दान केलेले रक्त, प्लेटलेट किंवा प्लाझ्मा शिरेतून दिले जाते.",
        "તપાસેલું અને મેળવેલું દાનનું લોહી, પ્લેટલેટ કે પ્લાઝ્મા નસ દ્વારા અપાય છે."),
     [("blood_reaction", None), ("infection_transmission", None), ("fluid_overload", None), ("trali", None), ("death", None)],
     ["clinical"], ["Ask about previous reactions and religious or personal objections to blood."], ["blood transfusion", "PRBC", "FFP", "platelets"])

proc("lumbar-drain", "csf", "Lumbar drain insertion", ["lumbar_drain"],
     pl("A thin tube is passed into the spinal fluid space in the lower back, under local anaesthetic, and connected to a closed drainage bag.",
        "लोकल एनेस्थीसिया देकर कमर में मेरु द्रव वाले भाग में पतली नली डालकर बंद थैली से जोड़ी जाती है।",
        "स्थानिक भूल देऊन कमरेत मेरुद्रवाच्या जागेत पातळ नळी घालून बंद पिशवीला जोडली जाते.",
        "લોકલ એનેસ્થેસિયા આપી કમરમાં કરોડરજ્જુના પ્રવાહીવાળા ભાગમાં પાતળી નળી મૂકી બંધ થેલી સાથે જોડાય છે."),
     [("overdrainage", None), ("herniation", None), ("pdph", None), ("nerve_root_irritation", None), ("infection", None), ("meningitis", None),
      ("catheter_block", None), ("catheter_displacement", None), ("catheter_fracture", None), ("csf_leak", None), ("pneumocephalus", None), ("spinal_haematoma", None)],
     ["clinical"], ["Image the brain first: a lumbar drain is unsafe with obstructive hydrocephalus or a mass lesion."], ["lumbar drain", "LD"])

# ======================= NEUROSURGICAL GAPS (v0.14) =======================
proc("cranioplasty", "trauma", "Cranioplasty (replacement of skull bone or implant)", ["restore_skull"],
     pl("The skin over the skull defect is reopened and the patient's own stored bone, or an implant (titanium, PMMA or PEEK), is fixed in place.",
        "खोपड़ी के खाली भाग की त्वचा फिर से खोलकर मरीज़ की अपनी रखी हुई हड्डी या इम्प्लांट (टाइटेनियम, PMMA या PEEK) लगाया जाता है।",
        "कवटीच्या रिकाम्या भागावरील त्वचा पुन्हा उघडून पेशंटचे स्वतःचे ठेवलेले हाड किंवा इम्प्लांट (टायटॅनियम, PMMA किंवा PEEK) बसवले जाते.",
        "ખોપરીના ખાલી ભાગ પરની ચામડી ફરી ખોલી દર્દીનું પોતાનું રાખેલું હાડકું કે ઇમ્પ્લાન્ટ (ટાઇટેનિયમ, PMMA કે PEEK) મૂકવામાં આવે છે."),
     [("infection", None), ("bleeding", None), ("collection", None), ("flap_resorption", None), ("implant_failure", None), ("implant_displacement", None),
      ("skull_deformity", None), ("seizures", None), ("csf_leak", None), ("hydrocephalus", None), ("neurodeficit", None), ("wound_dehiscence", None),
      ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Say whether the patient's own bone or an implant will be used, and that an infected flap or implant may need removal."], ["cranioplasty", "bone flap"])

proc("spine-fracture-fixation", "trauma", "Posterior stabilisation (fixation) for spinal fracture ± decompression", ["stabilise", "decompress_neural", "early_mobilisation"],
     pl("Screws and rods are placed in the vertebrae above and below the fracture to hold the spine, and bone pressing on the cord or nerves is removed if needed.",
        "फ्रैक्चर के ऊपर और नीचे की कशेरुकाओं में स्क्रू और रॉड लगाकर रीढ़ को स्थिर किया जाता है, और ज़रूरत हो तो नसों पर दबाव डाल रही हड्डी निकाली जाती है।",
        "फ्रॅक्चरच्या वरील व खालील मणक्यांत स्क्रू व रॉड बसवून मणका स्थिर केला जातो, व गरज असल्यास नसांवर दाब देणारे हाड काढले जाते.",
        "ફ્રેક્ચરની ઉપર અને નીચેના મણકામાં સ્ક્રૂ અને રોડ મૂકી કરોડને સ્થિર કરાય છે, અને જરૂર હોય તો ચેતા પર દબાણ કરતું હાડકું કાઢવામાં આવે છે."),
     [("no_improvement", None), ("neurodeficit", None), ("paraplegia", None), ("bowel_bladder", None), ("screw_misplacement", None), ("implant_failure", None),
      ("implant_displacement", None), ("nonunion", None), ("dural_tear", None), ("csf_leak", None), ("persistent_pain", None), ("bleeding", None), ("infection", None),
      ("wound_dehiscence", None), ("resurgery", None), ("dvt", None), ("chest", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["State the present neurological level and grade, and that recovery depends mainly on the injury."], ["spine fracture", "pedicle screw fixation", "TLICS"])

proc("cvj-fixation", "spine", "Craniovertebral junction fixation (C1–C2 or occipitocervical fusion)", ["decompress_neural", "stabilise"],
     pl("The top of the neck is fixed with screws and rods (between the first two vertebrae, or from the skull to the neck) to make it stable and relieve pressure on the spinal cord.",
        "गर्दन के ऊपरी भाग को स्क्रू और रॉड से (पहली दो कशेरुकाओं के बीच, या खोपड़ी से गर्दन तक) स्थिर किया जाता है, ताकि मेरुरज्जु पर दबाव कम हो।",
        "मानेचा वरचा भाग स्क्रू व रॉडने (पहिल्या दोन मणक्यांमध्ये, किंवा कवटीपासून मानेपर्यंत) स्थिर केला जातो, जेणेकरून मज्जारज्जूवरील दाब कमी होईल.",
        "ગરદનનો ઉપરનો ભાગ સ્ક્રૂ અને રોડથી (પહેલા બે મણકા વચ્ચે, કે ખોપરીથી ગરદન સુધી) સ્થિર કરાય છે, જેથી કરોડરજ્જુ પરનું દબાણ ઘટે."),
     [("vertebral_artery", None), ("quadriplegia", None), ("respiratory_failure", None), ("dysphagia", None), ("neck_rotation", None), ("screw_misplacement", None),
      ("implant_failure", None), ("nonunion", None), ("csf_leak", None), ("no_improvement", None), ("bleeding", None), ("infection", None), ("wound_dehiscence", None),
      ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["If transoral decompression is planned, consent for it separately (nasal / oral wound, swallowing, CSF leak, meningitis)."], ["CVJ", "AAD", "atlantoaxial", "basilar invagination", "occipitocervical"])

proc("vertebroplasty", "spine", "Vertebroplasty / kyphoplasty", ["strengthen_vertebra"],
     pl("Under X-ray guidance, a needle is passed into the broken vertebra and bone cement is injected to strengthen it.",
        "एक्स-रे की मदद से टूटी कशेरुका में सुई डालकर हड्डी का सीमेंट भरा जाता है ताकि वह मज़बूत हो।",
        "एक्स-रेच्या मदतीने तुटलेल्या मणक्यात सुई घालून हाडाचे सिमेंट भरले जाते, जेणेकरून तो मजबूत होईल.",
        "એક્સ-રેની મદદથી તૂટેલા મણકામાં સોય નાખી હાડકાનું સિમેન્ટ ભરાય છે, જેથી તે મજબૂત થાય."),
     [("cement_leak", None), ("not_cured", None), ("adjacent_fracture", None), ("nerve_root_leg", None), ("paraplegia", None), ("bleeding", None),
      ("infection", None), ("radiation", None), ("death", None), ("anaesthesia", None)],
     ["clinical"], ["Look for and mention osteoporosis treatment afterwards."], ["kyphoplasty", "vertebroplasty", "osteoporotic fracture"])

proc("cpa-tumour", "skullbase", "Retrosigmoid craniotomy for cerebellopontine angle tumour (e.g. vestibular schwannoma)", ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The skull is opened behind the ear to remove the tumour lying between the brainstem and the inner ear, close to the facial and hearing nerves.",
        "कान के पीछे खोपड़ी खोलकर ब्रेनस्टेम और अंदरूनी कान के बीच की गांठ निकाली जाती है, जो चेहरे और सुनने की नसों के पास होती है।",
        "कानामागे कवटी उघडून ब्रेनस्टेम व आतील कान यांच्यामधील गाठ काढली जाते, जी चेहऱ्याच्या व ऐकण्याच्या नसांजवळ असते.",
        "કાનની પાછળ ખોપરી ખોલી બ્રેનસ્ટેમ અને અંદરના કાન વચ્ચેની ગાંઠ કાઢવામાં આવે છે, જે ચહેરા અને સાંભળવાની ચેતાઓની નજીક હોય છે."),
     [("facial_weakness", None), ("hearing_loss", None), ("imbalance", None), ("facial_numbness", None), ("corneal_numbness", None), ("bulbar", None),
      ("subtotal", None), ("csf_leak", None), ("meningitis", None), ("hydrocephalus", None), ("bleeding", None), ("stroke", None), ("air_embolism", None),
      ("recurrence", None), ("further_treatment", None), ("infection", None), ("wound_dehiscence", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Discuss observation and radiosurgery as alternatives for suitable tumours.", "Facial weakness may need eye care (lubricants, taping) and sometimes later surgery."],
     ["CP angle", "vestibular schwannoma", "acoustic neuroma", "retrosigmoid"])

proc("avm-excision", "vascular", "Craniotomy and excision of arteriovenous malformation (AVM)", ["remove_avm"],
     pl("The skull is opened and the tangle of abnormal blood vessels is disconnected and removed.",
        "खोपड़ी खोलकर असामान्य रक्त वाहिकाओं के गुच्छे को अलग करके निकाला जाता है।",
        "कवटी उघडून असामान्य रक्तवाहिन्यांचा गुंता वेगळा करून काढला जातो.",
        "ખોપરી ખોલી અસામાન્ય રક્તવાહિનીઓના ગૂંચળાને અલગ કરીને કાઢવામાં આવે છે."),
     [("bleeding", None), ("stroke", None), ("neurodeficit", None), ("seizures", None), ("residual_avm", None), ("vision", None), ("speech", None),
      ("memory", None), ("collection", None), ("csf_leak", None), ("infection", None), ("hydrocephalus", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Discuss embolisation and radiosurgery as alternatives or additions; preoperative embolisation needs its own consent.", "A check angiogram after surgery is usually needed."], ["AVM", "arteriovenous malformation"])

proc("dsa", "vascular", "Diagnostic cerebral angiography (DSA)", ["image_vessels"],
     pl("A thin tube is passed from an artery in the groin or wrist up to the neck, and dye is injected while X-ray pictures are taken.",
        "जाँघ या कलाई की धमनी से पतली नली गर्दन तक ले जाकर कंट्रास्ट दवा डाली जाती है और एक्स-रे चित्र लिए जाते हैं।",
        "जांघ किंवा मनगटातील धमनीतून पातळ नळी मानेपर्यंत नेऊन कॉन्ट्रास्ट औषध दिले जाते व एक्स-रे फोटो घेतले जातात.",
        "જાંઘ કે કાંડાની ધમનીમાંથી પાતળી નળી ગરદન સુધી લઈ જઈ કોન્ટ્રાસ્ટ દવા અપાય છે અને એક્સ-રે ચિત્રો લેવાય છે."),
     [("groin", None), ("contrast_reaction", None), ("contrast_kidney", None), ("embolic_stroke", None), ("dissection", None), ("radiation", None),
      ("failed_procedure", None), ("death", None)],
     ["clinical"], ["Check kidney function, contrast allergy, and pregnancy where relevant."], ["DSA", "angiogram", "cerebral angiography", "four vessel"])

proc("coiling", "vascular", "Endovascular coiling of aneurysm", ["secure_aneurysm"],
     pl("Through a tube from the groin or wrist, soft platinum coils (sometimes with a stent or balloon) are placed inside the aneurysm to close it off.",
        "जाँघ या कलाई से नली के रास्ते एन्यूरिज़्म के अंदर प्लैटिनम कॉइल (कभी स्टेंट या बैलून के साथ) रखकर उसे बंद किया जाता है।",
        "जांघ किंवा मनगटातून नळीच्या मार्गाने ॲन्युरिझममध्ये प्लॅटिनम कॉइल (कधी स्टेंट किंवा बलूनसह) ठेवून ते बंद केले जाते.",
        "જાંઘ કે કાંડામાંથી નળીના રસ્તે એન્યુરિઝમની અંદર પ્લેટિનમ કોઇલ (ક્યારેક સ્ટેન્ટ કે બલૂન સાથે) મૂકી તેને બંધ કરાય છે."),
     [("aneurysm_rupture", None), ("embolic_stroke", None), ("coil_migration", None), ("incomplete_occlusion", None), ("vasospasm", None), ("hydrocephalus", None),
      ("dissection", None), ("groin", None), ("contrast_reaction", None), ("contrast_kidney", None), ("radiation", None), ("open_surgery", None), ("death", None),
      ("icu", None), ("ventilator", None), ("rehab", None), ("anaesthesia", None)],
     ["clinical"], ["If a stent is used, blood-thinning medicines are needed afterwards: explain the bleeding risk.", "Discuss clipping as the alternative."], ["coiling", "endovascular", "EVT aneurysm"])

proc("thrombectomy", "vascular", "Mechanical thrombectomy for acute ischaemic stroke", ["remove_clot_artery"],
     pl("Through a tube from the groin or wrist, the clot blocking the brain artery is pulled out or sucked out with a special device.",
        "जाँघ या कलाई से नली के रास्ते खास उपकरण से मस्तिष्क की धमनी को बंद करने वाला थक्का खींचकर या खींच-सोख कर निकाला जाता है।",
        "जांघ किंवा मनगटातून नळीच्या मार्गाने विशेष उपकरणाने मेंदूची धमनी बंद करणारी गुठळी ओढून किंवा शोषून काढली जाते.",
        "જાંઘ કે કાંડામાંથી નળીના રસ્તે ખાસ ઉપકરણથી મગજની ધમની બંધ કરતો ગઠ્ઠો ખેંચીને કે ચૂસીને કાઢવામાં આવે છે."),
     [("haemorrhagic_transformation", None), ("failed_recanalisation", None), ("embolic_stroke", None), ("dissection", None), ("no_improvement", None),
      ("groin", None), ("contrast_reaction", None), ("contrast_kidney", None), ("radiation", None), ("death", None),
      ("icu", None), ("ventilator", None), ("rehab", None), ("anaesthesia", None)],
     ["clinical"], ["Time matters: consent should not delay treatment; if the patient cannot consent and family are not available, follow emergency treatment policy."], ["thrombectomy", "MT", "stroke"])

proc("epilepsy-surgery", "functional", "Epilepsy surgery (e.g. anterior temporal lobectomy)", ["control_seizures"],
     pl("The skull is opened and the part of the brain causing the seizures is removed.",
        "खोपड़ी खोलकर मस्तिष्क का वह भाग निकाला जाता है जिससे दौरे आते हैं।",
        "कवटी उघडून झटके निर्माण करणारा मेंदूचा भाग काढला जातो.",
        "ખોપરી ખોલી મગજનો તે ભાગ કાઢવામાં આવે છે જેનાથી ખેંચ આવે છે."),
     [("seizures_persist", None), ("visual_field", None), ("memory", None), ("speech", None), ("psych", None), ("stroke", None), ("neurodeficit", None),
      ("bleeding", None), ("collection", None), ("infection", None), ("csf_leak", None), ("wound_dehiscence", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Antiseizure medicines usually continue after surgery.", "Mention driving rules where relevant."], ["ATL", "temporal lobectomy", "epilepsy"])

# ======================= PAEDIATRIC (v0.14) =======================
proc("mmc-repair", "paediatric", "Myelomeningocele (open spina bifida) repair", ["close_defect"],
     pl("The open sac on the baby's back is closed in layers, covering the spinal cord with skin.",
        "बच्चे की पीठ पर खुली थैली को परतों में बंद करके मेरुरज्जु को त्वचा से ढका जाता है।",
        "बाळाच्या पाठीवरील उघडी पिशवी थरांमध्ये बंद करून मज्जारज्जू त्वचेने झाकला जातो.",
        "બાળકની પીઠ પરની ખુલ્લી કોથળી સ્તરોમાં બંધ કરી કરોડરજ્જુને ચામડીથી ઢાંકવામાં આવે છે."),
     [("existing_deficit", None), ("hydrocephalus", None), ("csf_leak", None), ("wound_dehiscence", None), ("infection", None), ("meningitis", None),
      ("tethering", None), ("bleeding", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Most babies need a shunt or ETV for hydrocephalus: explain this before surgery.", "Explain long-term follow-up (bladder, orthopaedics, physiotherapy)."], ["MMC", "spina bifida", "meningomyelocele"])

proc("craniosynostosis", "paediatric", "Craniosynostosis surgery (cranial vault remodelling)", ["reshape_skull"],
     pl("The fused skull bones are removed, reshaped and fixed back (or released) so the skull has a better shape and the brain has room to grow.",
        "आपस में जुड़ी खोपड़ी की हड्डियों को निकालकर, आकार देकर फिर से लगाया (या खोला) जाता है, ताकि खोपड़ी का आकार ठीक हो और मस्तिष्क बढ़ सके।",
        "एकमेकांना जुळलेली कवटीची हाडे काढून, आकार देऊन पुन्हा बसवली (किंवा मोकळी केली) जातात, जेणेकरून कवटीचा आकार सुधारेल व मेंदूला वाढायला जागा मिळेल.",
        "એકબીજા સાથે જોડાયેલાં ખોપરીનાં હાડકાં કાઢી, આકાર આપી ફરી મૂકાય (કે છૂટાં કરાય) છે, જેથી ખોપરીનો આકાર સુધરે અને મગજને વધવા જગ્યા મળે."),
     [("blood_loss_major", None), ("air_embolism", None), ("csf_leak", None), ("eye_swelling", None), ("infection", None), ("reossification", None),
      ("skull_deformity", None), ("seizures", None), ("brain_injury", None), ("implant_failure", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Explain the blood transfusion plan; most children need blood.", "Swelling of the face and eyes for a few days is expected."], ["craniosynostosis", "CVR", "synostosis"])


# ======================= v0.15: related variants =======================
proc("translab", "skullbase", "Translabyrinthine approach for cerebellopontine angle tumour", ["remove_tumour", "reduce_pressure", "diagnosis"],
     pl("The bone behind the ear, including the hearing and balance organ, is drilled away to reach and remove the tumour; the opening is sealed with fat from the abdomen.",
        "कान के पीछे की हड्डी, सुनने और संतुलन के अंग सहित, ड्रिल करके हटाई जाती है और गांठ निकाली जाती है; छेद को पेट की चर्बी से बंद किया जाता है।",
        "कानामागचे हाड, ऐकण्याच्या व तोलाच्या अवयवासह, ड्रिलने काढून गाठ काढली जाते; छिद्र पोटातील चरबीने बंद केले जाते.",
        "કાનની પાછળનું હાડકું, સાંભળવા અને સંતુલનના અંગ સહિત, ડ્રિલથી કાઢી ગાંઠ કાઢવામાં આવે છે; કાણું પેટની ચરબીથી બંધ કરાય છે."),
     [("total_hearing_loss", None), ("facial_weakness", None), ("imbalance", None), ("tinnitus", None), ("taste_change", None), ("facial_numbness", None),
      ("corneal_numbness", None), ("bulbar", None), ("subtotal", None), ("csf_leak", None), ("meningitis", None), ("fat_graft_site", None),
      ("hydrocephalus", None), ("bleeding", None), ("stroke", None), ("recurrence", None), ("further_treatment", None), ("infection", None),
      ("wound_dehiscence", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Chosen when useful hearing is already poor: confirm the hearing status and that the patient understands hearing on that side will be lost.",
                    "Compare with the retrosigmoid approach, which can try to preserve hearing."], ["translabyrinthine", "vestibular schwannoma", "acoustic neuroma", "CP angle"])

proc("accf", "spine", "Anterior cervical corpectomy and fusion (ACCF)", ["decompress_neural", "stabilise"],
     pl("Through a cut in the front of the neck, one or more vertebral bodies and the discs are removed to free the spinal cord, and the gap is filled with a cage or bone graft and fixed with a plate.",
        "गर्दन के आगे चीरा लगाकर एक या अधिक कशेरुकाएँ और डिस्क निकालकर मेरुरज्जु को मुक्त किया जाता है, और जगह केज या हड्डी से भरकर प्लेट से जोड़ी जाती है।",
        "मानेच्या पुढील बाजूने छेद घेऊन एक किंवा अधिक मणके व चकत्या काढून मज्जारज्जू मोकळा केला जातो, व जागा केज किंवा हाडाने भरून प्लेटने स्थिर केली जाते.",
        "ગરદનના આગળના ભાગે ચીરો મૂકી એક કે વધુ મણકા અને ડિસ્ક કાઢી કરોડરજ્જુ મુક્ત કરાય છે, અને જગ્યા કેજ કે હાડકાથી ભરી પ્લેટથી જોડાય છે."),
     [("dysphagia", None), ("hoarseness", None), ("oesophagus", None), ("carotid", None), ("vertebral_artery", None), ("quadriplegia", None),
      ("c5_palsy", None), ("nerve_root_arm", None), ("csf_leak", None), ("graft_movement", None), ("nonunion", None), ("implant_failure", None),
      ("horner", None), ("neck_haematoma_airway", None), ("persistent_pain", None), ("adjacent_disc", None), ("no_improvement", None), ("bleeding", None),
      ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Write the levels removed. CSF leak is more likely with ossified posterior longitudinal ligament (OPLL)."], ["ACCF", "corpectomy", "OPLL"])

proc("posterior-cervical-fusion", "spine", "Cervical laminectomy and posterior fusion (lateral mass screws)", ["decompress_neural", "stabilise"],
     pl("Bone at the back of the neck is removed to relieve pressure on the spinal cord, and the spine is fixed with screws and rods.",
        "गर्दन के पीछे की हड्डी निकालकर मेरुरज्जु पर दबाव कम किया जाता है और रीढ़ को स्क्रू और रॉड से स्थिर किया जाता है।",
        "मानेच्या मागील बाजूचे हाड काढून मज्जारज्जूवरील दाब कमी केला जातो व मणका स्क्रू व रॉडने स्थिर केला जातो.",
        "ગરદનના પાછળના ભાગનું હાડકું કાઢી કરોડરજ્જુ પરનું દબાણ ઘટાડાય છે અને કરોડને સ્ક્રૂ અને રોડથી સ્થિર કરાય છે."),
     [("c5_palsy", None), ("quadriplegia", None), ("vertebral_artery", None), ("nerve_root_arm", None), ("screw_misplacement", None), ("implant_failure", None),
      ("nonunion", None), ("axial_neck_pain", None), ("neck_rotation", None), ("csf_leak", None), ("persistent_pain", None), ("no_improvement", None),
      ("bleeding", None), ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
     ["clinical"], ["Write the levels decompressed and fused."], ["lateral mass", "posterior cervical fusion", "laminectomy and fusion"])

NOT_BUILT = []
