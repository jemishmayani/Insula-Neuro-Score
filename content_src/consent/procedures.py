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
    ("trauma", "Neurotrauma", "tbi", "Head injury, haematomas, skull fractures, ICP monitoring"),
    ("oncology", "Neuro-oncology", "oncology", "Brain tumours and biopsy"),
    ("skullbase", "Skull base & pituitary", "consciousness", "Skull base tumours, pituitary and CSF leak repair"),
    ("vascular", "Neurovascular", "sah", "Aneurysm, moyamoya, decompressive craniectomy for stroke"),
    ("csf", "CSF & hydrocephalus", "ich", "EVD, shunts, ETV, Chiari and syrinx"),
    ("spine", "Spine", "spine", "Cervical, thoracic and lumbar spine, including spinal tumours"),
    ("functional", "Functional & pain", "neurology", "Deep brain stimulation and trigeminal neuralgia"),
    ("peripheral", "Peripheral nerve & biopsy", "exam", "Entrapment neuropathies, nerve and muscle biopsy"),
    ("critical", "Neurocritical care procedures", "icu", "Tracheostomy"),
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
      ("implant_displacement", None), ("death", None)] + GENERAL_TAIL,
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

proc("icp-monitor", "trauma", "Intracranial pressure (ICP) monitor insertion",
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
      ("sensory_deficit", None), ("weakness", None), ("paralysis", None), ("infection", None), ("wound_dehiscence", None), ("recurrence", None),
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
      ("meningitis", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("nasal_bleed", "r"), ("death", "r")] + GENERAL_TAIL,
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
      ("wound_sensation", None), ("incomplete_clipping", None), ("vision", None), ("meningitis", None), ("low_sodium", None),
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
     [("seizures", None), ("no_perfusion_change", None), ("reduced_perfusion", None), ("tia", None), ("ischaemia", None), ("bleeding", None),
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
      ("infection", None), ("wound_dehiscence", None), ("resurgery", None), ("death", None)] + GENERAL_TAIL,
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

proc("vp-shunt", "csf", "Ventricular shunt insertion (peritoneal, pleural or atrial)",
     ["divert_csf", "lower_icp"],
     pl("A thin tube (shunt) is placed under the skin to drain extra fluid from the brain to the abdomen, the chest lining or the heart.",
        "त्वचा के नीचे पतली नली (शंट) लगाकर मस्तिष्क का अतिरिक्त पानी पेट, छाती की झिल्ली या दिल तक पहुँचाया जाता है।",
        "त्वचेखालून पातळ नळी (शंट) बसवून मेंदूतील जास्तीचे पाणी पोट, छातीचे आवरण किंवा हृदयापर्यंत वळवले जाते.",
        "ચામડી નીચે પાતળી નળી (શન્ટ) મૂકી મગજનું વધારાનું પ્રવાહી પેટ, છાતીના આવરણ કે હૃદય સુધી લઈ જવાય છે."),
     [("infection", "c"), ("bleeding", "c"), ("shunt_misplacement", "u"), ("shunt_infection", "u"), ("shunt_malfunction", "u"), ("wound_sensation", "u"),
      ("csf_leak", "u"), ("chest", "u"), ("dvt", "u"), ("pneumothorax", None), ("pleural_effusion", None), ("arrhythmia", None), ("endocarditis", None),
      ("shunt_nephritis", None), ("heart_attack", "r"), ("stroke", "r"), ("seizures", "r"), ("tunnel_injury", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"],
     ["Pleural shunt: air or fluid around the lung. Atrial shunt: rhythm problems, heart infection, kidney inflammation. Mention only those for the planned route.",
      "Shunts often need revision over a lifetime: say so."],
     ["VP shunt", "VA shunt", "hydrocephalus"])

proc("etv", "csf", "Endoscopic procedure ± endoscopic third ventriculostomy (ETV)",
     ["bypass_block", "diagnosis"],
     pl("An endoscope is passed into the fluid spaces of the brain to make a new opening for the fluid to flow, and to inspect, biopsy or drain cysts where needed.",
        "एंडोस्कोप को मस्तिष्क के पानी वाले भाग में डालकर पानी के बहाव के लिए नया रास्ता बनाया जाता है; ज़रूरत हो तो जाँच, बायोप्सी या सिस्ट निकाला जाता है।",
        "एंडोस्कोप मेंदूच्या पाण्याच्या पोकळीत घालून पाण्याच्या प्रवाहासाठी नवीन मार्ग केला जातो; गरज असल्यास तपासणी, बायोप्सी किंवा सिस्ट काढली जाते.",
        "એન્ડોસ્કોપ મગજના પ્રવાહીવાળા ભાગમાં મૂકી પ્રવાહી વહેવા માટે નવો માર્ગ બનાવાય છે; જરૂર હોય તો તપાસ, બાયોપ્સી કે સિસ્ટ કાઢવામાં આવે છે."),
     [("infection", "c"), ("bleeding", "c"), ("hormonal", "c"), ("stroke", "u"), ("seizures", "u"), ("etv_failure", "u"), ("heart_attack", "u"),
      ("chest", "u"), ("dvt", "u"), ("meningitis", "r"), ("vision", "r"), ("brain_injury", "r"), ("csf_leak", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["If ETV fails, a shunt may be needed: consent for that possibility if it may be done at the same sitting."], ["ETV", "neuroendoscopy"])

proc("pf-decompression", "csf", "Posterior fossa decompression (Chiari, cerebellar stroke or bleed)",
     ["reduce_pressure"],
     pl("Bone at the back of the skull (and sometimes the top of the neck) is removed to relieve pressure at the base of the brain.",
        "खोपड़ी के पीछे (और कभी-कभी गर्दन के ऊपरी भाग) की हड्डी निकालकर मस्तिष्क के निचले भाग पर दबाव कम किया जाता है।",
        "कवटीच्या मागील (व कधी मानेच्या वरच्या) भागाचे हाड काढून मेंदूच्या तळावरील दाब कमी केला जातो.",
        "ખોપરીના પાછળના (અને ક્યારેક ગરદનના ઉપરના) ભાગનું હાડકું કાઢીને મગજના નીચેના ભાગ પરનું દબાણ ઘટાડાય છે."),
     [("infection", "c"), ("bleeding", "c"), ("vomiting", "c"), ("csf_leak", "c"), ("stroke", "u"), ("hydrocephalus", "u"), ("not_cured", "u"),
      ("deterioration", "u"), ("vision", "u"), ("low_sodium", "u"), ("skull_deformity", "u"), ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"),
      ("cerebellar_mutism", "r"), ("sleep_apnoea", "r"), ("death", "r")] + GENERAL_TAIL,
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
      ("implant_failure", None), ("implant_displacement", None)] + GENERAL_TAIL,
     ["draft", "form"], ["Write the levels (for example C5-6) and whether a plate or a stand-alone cage is planned."], ["ACDF", "cervical disc"])

proc("cervical-laminectomy", "spine", "Cervical laminectomy",
     ["decompress_neural"],
     pl("Bone at the back of the neck is removed to relieve pressure on the spinal cord.",
        "गर्दन के पीछे की हड्डी निकालकर मेरुरज्जु पर दबाव कम किया जाता है।",
        "मानेच्या मागील बाजूचे हाड काढून मज्जारज्जूवरील दाब कमी केला जातो.",
        "ગરદનના પાછળના ભાગનું હાડકું કાઢીને કરોડરજ્જુ પરનું દબાણ ઘટાડાય છે."),
     [("infection", "c"), ("bleeding", "u"), ("stroke", "u"), ("nerve_root_arm", "u"), ("persistent_pain", "u"), ("deterioration", "u"), ("vision", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("csf_leak", "r"), ("instability", "r"), ("quadriplegia", "r"), ("vertebral_artery", "r"),
      ("meningitis", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], None, ["CSM", "cervical myelopathy"])

proc("cervical-laminoplasty", "spine", "Cervical laminoplasty",
     ["decompress_neural"],
     pl("The bony arch at the back of the neck is opened and held open to make more room for the spinal cord.",
        "गर्दन के पीछे की हड्डी की कमान को खोलकर खुला रखा जाता है, ताकि मेरुरज्जु को अधिक जगह मिले।",
        "मानेच्या मागील हाडाची कमान उघडून उघडी ठेवली जाते, जेणेकरून मज्जारज्जूला जास्त जागा मिळेल.",
        "ગરદનના પાછળના હાડકાની કમાન ખોલીને ખુલ્લી રાખવામાં આવે છે, જેથી કરોડરજ્જુને વધુ જગ્યા મળે."),
     [("infection", "c"), ("graft_site_pain", "c"), ("bleeding", "u"), ("stroke", "u"), ("persistent_pain", "u"), ("deterioration", "u"), ("vision", "u"),
      ("heart_attack", "u"), ("chest", "u"), ("dvt", "u"), ("csf_leak", "r"), ("instability", "r"), ("quadriplegia", "r"), ("vertebral_artery", "r"),
      ("meningitis", "r"), ("death", "r")] + GENERAL_TAIL,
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
      ("seizures", "r"), ("hydrocephalus", "r"), ("bradycardia", "r"), ("death", "r")] + GENERAL_TAIL,
     ["form"], ["Hearing loss is a recognised risk of MVD; the reference form does not list it. Add it if your unit counsels for it."], ["MVD", "trigeminal neuralgia"])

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
proc("tracheostomy", "critical", "Tracheostomy (surgical or percutaneous)", ["secure_airway"],
     pl("An opening is made in the front of the neck into the windpipe and a breathing tube is placed.",
        "गर्दन के आगे श्वास नली में छेद करके सांस की नली (ट्यूब) लगाई जाती है।",
        "मानेच्या पुढील बाजूने श्वासनलिकेत छिद्र करून श्वासाची नळी बसवली जाते.",
        "ગરદનના આગળના ભાગે શ્વાસનળીમાં કાણું કરી શ્વાસની નળી મૂકવામાં આવે છે."),
     [("bleeding", None), ("infection", None), ("injury_neck_structures", None), ("neck_vessels", None), ("trachea_injury", None), ("tube_block", None),
      ("tube_displacement", None), ("pneumothorax", None), ("pneumomediastinum", None), ("te_fistula", None), ("death", None), ("anaesthesia", None)],
     ["draft"], ["Explain the plan for weaning and decannulation, and tracheostomy care if the patient goes home with it."], ["trach", "PCT"])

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

# Drafts not built (procedure not named in the draft):
NOT_BUILT = [
    "Untitled list with oesophageal and tracheal fistula, respiratory failure and quadriplegia (probably an anterior cervical or craniovertebral junction operation): procedure name needed.",
    "Untitled Marathi list with hydrocephalus, respiratory failure and quadriplegia: procedure name needed.",
]
