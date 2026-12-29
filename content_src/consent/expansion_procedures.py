# -*- coding: utf-8 -*-
"""v0.20 expansion: added procedures (neurology, neurosurgery, neurocritical care).
Each: name, purposes, the operation in simple words (four languages), complications (no frequency bands: the
reference forms do not cover these procedures), the suggested diagnosis (four languages), points for the
resident, search aliases and the usual risks of refusing it. All non-English wording needs review."""
from procedures import proc, pl, GENERAL_TAIL as G
from diagnoses import d
import refusal

LOCAL = [("anaesthesia", None)]        # minor procedures under local anaesthesia or sedation


def add(id, spec, name, aims, plain, risks, dx, refuse, notes=None, aliases=None, src="app"):
    proc(id, spec, name, aims, plain, [(r, None) if isinstance(r, str) else r for r in risks], [src], notes, aliases)
    if dx:
        d(id, *dx)
    refusal.PROC_RISKS[id] = refuse


# ======================= NEUROTRAUMA & CRANIAL ACCESS =======================
add("exploratory-burr-holes", "trauma", "Exploratory burr holes (diagnostic trephination)", ["find_collection", "lower_icp"],
    pl("Small holes are made in the skull to look for a blood collection when a scan is not possible or not clear, and to drain it if found.",
       "जब स्कैन संभव न हो या साफ़ न हो, तब खोपड़ी में छोटे छेद करके खून का जमाव ढूँढा जाता है और मिलने पर निकाला जाता है।",
       "स्कॅन शक्य नसेल किंवा स्पष्ट नसेल तेव्हा कवटीला लहान छिद्रे पाडून रक्ताचा साठा शोधला जातो आणि सापडल्यास काढला जातो.",
       "સ્કેન શક્ય ન હોય કે સ્પષ્ટ ન હોય ત્યારે ખોપરીમાં નાનાં કાણાં પાડી લોહીનો જથ્થો શોધાય છે અને મળે તો કાઢવામાં આવે છે."),
    ["negative_exploration", "bleeding", "brain_injury", "collection", "infection", "seizures", "csf_leak", "resurgery", "death"] + G,
    ("Suspected bleeding inside the head when a scan cannot be done (suspected intracranial haematoma)",
     "सिर के अंदर खून जमा होने का शक, जब स्कैन नहीं हो सकता (संदिग्ध इंट्राक्रेनियल हीमेटोमा)", "डोक्यात रक्त साचल्याचा संशय, जेव्हा स्कॅन करता येत नाही (संशयित इंट्राक्रेनियल हिमॅटोमा)",
     "માથાની અંદર લોહી જમા થયાનો શક, જ્યારે સ્કેન થઈ શકે તેમ નથી (શંકાસ્પદ ઇન્ટ્રાક્રેનિયલ હિમેટોમા)"),
    ["worse", "coma", "herniation", "disability", "death"],
    ["Used only when imaging is unavailable and deterioration is rapid; record why a scan could not be done.", "Explain that nothing may be found."], ["trephination", "exploratory burr hole"])

add("seps", "trauma", "Twist-drill craniostomy / subdural evacuating port system (SEPS)", ["remove_clot", "prevent_recurrence"],
    pl("Under local anaesthesia, a very small hole is drilled in the skull at the bedside or in theatre, and a thin drain lets the old blood collection drain out.",
       "सुन्न करके बिस्तर पर या ऑपरेशन थिएटर में खोपड़ी में बहुत छोटा छेद किया जाता है और पतली नली से पुराना जमा खून बाहर निकाला जाता है।",
       "भूल देऊन खाटेवर किंवा ऑपरेशन थिएटरमध्ये कवटीला अगदी लहान छिद्र पाडले जाते आणि पातळ नळीने जुने साचलेले रक्त बाहेर काढले जाते.",
       "સુન્ન કરીને પથારી પર કે ઓપરેશન થિયેટરમાં ખોપરીમાં ખૂબ નાનું કાણું પાડી પાતળી નળીથી જૂનું જમા લોહી બહાર કાઢવામાં આવે છે."),
    ["recollection", "pneumocephalus", "bleeding", "brain_injury", "infection", "seizures", "catheter_displacement", "failed_procedure", "resurgery"] + LOCAL,
    ("Collection of old blood over the surface of the brain (chronic subdural haematoma)",
     "दिमाग की सतह पर पुराना खून जमा होना (क्रॉनिक सबड्यूरल हीमेटोमा)", "मेंदूच्या पृष्ठभागावर जुने रक्त साचणे (क्रॉनिक सबड्युरल हिमॅटोमा)", "મગજની સપાટી પર જૂનું લોહી જમા થવું (ક્રોનિક સબડ્યુરલ હિમેટોમા)"),
    ["worse", "coma", "disability", "later", "death"], ["Suitable for selected, liquefied chronic subdural haematomas; recurrence may need a burr hole operation."], ["SEPS", "twist drill", "bedside drainage CSDH"])

add("cranioplasty-custom", "trauma", "Cranioplasty with a custom implant (PEEK, titanium mesh or PMMA)", ["restore_skull"],
    pl("The missing part of the skull is rebuilt with an implant made to fit the patient's skull (PEEK, titanium mesh or bone cement).",
       "खोपड़ी के खाली हिस्से को मरीज़ की खोपड़ी के नाप से बने इम्प्लांट (PEEK, टाइटेनियम मेश या बोन सीमेंट) से भरा जाता है।",
       "कवटीचा रिकामा भाग पेशंटच्या कवटीच्या मापाने बनवलेल्या इम्प्लांटने (PEEK, टायटॅनियम मेश किंवा बोन सिमेंट) भरला जातो.",
       "ખોપરીનો ખાલી ભાગ દર્દીની ખોપરીના માપ પ્રમાણે બનાવેલા ઇમ્પ્લાન્ટ (PEEK, ટાઇટેનિયમ મેશ કે બોન સિમેન્ટ)થી ભરવામાં આવે છે."),
    ["infection", "implant_exposure", "implant_displacement", "collection", "skull_deformity", "seizures", "csf_leak", "bleeding", "wound_dehiscence", "resurgery"] + G,
    ("Missing part of the skull after an earlier operation (skull defect after craniectomy)",
     "पहले के ऑपरेशन के बाद खोपड़ी का खाली हिस्सा (क्रेनियेक्टॉमी के बाद स्कल डिफेक्ट)", "आधीच्या शस्त्रक्रियेनंतर कवटीचा रिकामा भाग (क्रेनिएक्टॉमीनंतरचा स्कल डिफेक्ट)",
     "અગાઉના ઓપરેશન પછી ખોપરીનો ખાલી ભાગ (ક્રેનિએક્ટોમી પછી સ્કલ ડિફેક્ટ)"),
    ["cosmetic", "later"], ["Name the implant material; explain that an infected implant usually has to be removed."], ["PEEK", "titanium mesh", "PMMA", "custom implant"])

add("onsf", "trauma", "Optic nerve sheath fenestration (ONSF)", ["protect_vision"],
    pl("A small window is cut in the covering of the optic nerve behind the eye to let fluid escape and relieve pressure on the nerve.",
       "आँख के पीछे आँख की नस की झिल्ली में छोटी खिड़की बनाई जाती है, ताकि पानी निकले और नस पर दबाव कम हो।",
       "डोळ्यामागे डोळ्याच्या नसेच्या आवरणाला लहान खिडकी केली जाते, म्हणजे पाणी बाहेर पडून नसेवरील दाब कमी होईल.",
       "આંખની પાછળ આંખની નસના પડમાં નાની બારી બનાવાય છે, જેથી પાણી નીકળે અને નસ પરનું દબાણ ઘટે."),
    ["vision", "orbital_bleed", "double_vision", "ptosis", "infection", "not_cured", "resurgery"] + G,
    ("Raised pressure around the optic nerve threatening sight (papilloedema, e.g. idiopathic intracranial hypertension)",
     "आँख की नस के आसपास दबाव बढ़ने से दृष्टि को खतरा (पैपिलीडीमा, जैसे इडियोपैथिक इंट्राक्रेनियल हाइपरटेंशन)",
     "डोळ्याच्या नसेभोवती दाब वाढल्याने दृष्टीला धोका (पॅपिलिडिमा, उदा. इडिओपॅथिक इंट्राक्रेनियल हायपरटेन्शन)",
     "આંખની નસની આસપાસ દબાણ વધવાથી દૃષ્ટિને જોખમ (પેપિલીડીમા, જેમ કે ઇડિયોપેથિક ઇન્ટ્રાક્રેનિયલ હાઇપરટેન્શન)"),
    ["vision", "worse"], ["Usually performed with ophthalmology; document visual acuity and fields before surgery."], ["ONSF", "optic nerve sheath"])

# ======================= NEURO-ONCOLOGY =======================
add("awake-craniotomy", "oncology", "Awake craniotomy with brain mapping", ["safe_resection", "diagnosis"],
    pl("The patient is kept comfortable but awake for part of the operation, so that speech and movement can be tested while the tumour is removed from near important areas.",
       "ऑपरेशन के कुछ हिस्से में मरीज़ को आराम से जगाकर रखा जाता है, ताकि ज़रूरी हिस्सों के पास से गाँठ निकालते समय बोलना और हिलना-डुलना जाँचा जा सके।",
       "शस्त्रक्रियेच्या काही भागात पेशंटला आरामात जागे ठेवले जाते, म्हणजे महत्त्वाच्या भागांजवळून गाठ काढताना बोलणे व हालचाल तपासता येईल.",
       "ઓપરેશનના થોડા ભાગમાં દર્દીને આરામથી જાગતા રાખવામાં આવે છે, જેથી મહત્ત્વના ભાગો પાસેથી ગાંઠ કાઢતી વખતે બોલવું અને હલનચલન તપાસી શકાય."),
    ["awake_discomfort", "intraop_seizure", "convert_ga", "neurodeficit", "subtotal", "bleeding", "infection", "seizures", "brain_swelling",
     "csf_leak", "further_treatment", "recurrence", "resurgery", "death"] + G,
    ("Tumour near the speech or movement areas of the brain (eloquent-area glioma or lesion)",
     "दिमाग के बोलने या हिलने-डुलने वाले हिस्से के पास गाँठ (एलोक्वेंट एरिया ग्लियोमा)", "मेंदूच्या बोलण्याच्या किंवा हालचालीच्या भागाजवळ गाठ (एलोक्वेंट एरिया ग्लायोमा)",
     "મગજના બોલવાના કે હલનચલનના ભાગ પાસે ગાંઠ (એલોક્વન્ટ એરિયા ગ્લાયોમા)"),
    ["worse", "tumour", "seizures", "disability", "death"], ["Rehearse the tasks with the patient beforehand; confirm the patient can cooperate."], ["awake", "mapping", "eloquent"])

add("srs", "oncology", "Stereotactic radiosurgery (Gamma Knife, CyberKnife or LINAC)", ["control_lesion"],
    pl("Many narrow beams of radiation are focused precisely on the lesion in one or a few sessions, without a cut; a head frame or a close-fitting mask keeps the head still.",
       "बिना चीरे के, एक या कुछ सत्रों में विकिरण की कई पतली किरणें ठीक बीमारी वाली जगह पर केंद्रित की जाती हैं; सिर स्थिर रखने के लिए फ्रेम या कसा हुआ मास्क लगाया जाता है।",
       "छेद न करता, एक किंवा काही सत्रांत किरणोत्सर्गाची अनेक बारीक किरणे नेमकी आजाराच्या जागी केंद्रित केली जातात; डोके स्थिर ठेवण्यासाठी फ्रेम किंवा घट्ट मास्क लावला जातो.",
       "ચીરા વગર, એક કે થોડાં સત્રોમાં કિરણોત્સર્ગનાં ઘણાં પાતળાં કિરણો બરાબર બીમારીની જગ્યાએ કેન્દ્રિત કરાય છે; માથું સ્થિર રાખવા ફ્રેમ કે ચુસ્ત માસ્ક લગાવાય છે."),
    ["radiation_tiredness", "frame_pins", "radiation_swelling", "seizures", "radionecrosis", "neurodeficit", "delayed_response", "not_cured", "further_treatment"],
    ("Small tumour, metastases or blood-vessel malformation suited to radiosurgery (e.g. brain metastases, vestibular schwannoma, AVM)",
     "छोटी गाँठ, फैली हुई गाँठें या खून की नसों की गड़बड़ी जिसके लिए रेडियोसर्जरी उपयुक्त है (जैसे ब्रेन मेटास्टेसिस, वेस्टिबुलर श्वानोमा, AVM)",
     "लहान गाठ, पसरलेल्या गाठी किंवा रक्तवाहिन्यांची विकृती, ज्यासाठी रेडिओसर्जरी योग्य आहे (उदा. ब्रेन मेटास्टेसिस, व्हेस्टिब्युलर श्वानोमा, AVM)",
     "નાની ગાંઠ, ફેલાયેલી ગાંઠો કે લોહીની નસોની ખામી જેના માટે રેડિયોસર્જરી યોગ્ય છે (જેમ કે બ્રેઇન મેટાસ્ટેસિસ, વેસ્ટિબ્યુલર શ્વાનોમા, AVM)"),
    ["tumour", "worse", "seizures", "death"], ["Explain the delay before any effect, and the follow-up scans needed."], ["SRS", "Gamma Knife", "CyberKnife", "LINAC", "radiosurgery"])

add("litt", "oncology", "Laser interstitial thermal therapy (LITT)", ["control_lesion"],
    pl("A thin laser fibre is passed through a small hole in the skull into the lesion under MRI guidance, and heat destroys the lesion from inside.",
       "MRI की मदद से खोपड़ी के छोटे छेद से पतला लेज़र तार बीमारी वाली जगह में डाला जाता है और गर्मी से उसे अंदर से नष्ट किया जाता है।",
       "MRI च्या मदतीने कवटीच्या लहान छिद्रातून पातळ लेझर तार आजाराच्या जागी घातली जाते आणि उष्णतेने तो भाग आतून नष्ट केला जातो.",
       "MRIની મદદથી ખોપરીના નાના કાણામાંથી પાતળો લેઝર તાર બીમારીની જગ્યામાં નાખી ગરમીથી તેને અંદરથી નષ્ટ કરાય છે."),
    ["brain_swelling", "bleeding", "neurodeficit", "seizures", "infection", "target_missed", "residual_lesion", "further_treatment", "death"] + G,
    ("Deep tumour, radiation damage or a seizure focus suited to laser treatment (e.g. recurrent tumour, radiation necrosis, epilepsy focus)",
     "गहराई में गाँठ, रेडिएशन से नुकसान या दौरे की जड़, जिसके लिए लेज़र इलाज उपयुक्त है", "खोल भागातील गाठ, किरणोत्सर्गामुळे झालेली इजा किंवा झटक्याचे मूळ, ज्यासाठी लेझर उपचार योग्य आहे",
     "ઊંડાણમાં ગાંઠ, રેડિયેશનથી નુકસાન કે આંચકીનું મૂળ, જેના માટે લેઝર સારવાર યોગ્ય છે"), ["tumour", "seizures", "worse"], None, ["LITT", "laser ablation"])

add("ommaya", "oncology", "Ommaya reservoir placement", ["deliver_drug"],
    pl("A small dome-shaped reservoir is placed under the scalp and joined by a thin tube to the fluid space of the brain, so medicine can be given or fluid removed with a fine needle.",
       "सिर की चमड़ी के नीचे छोटा गुंबद जैसा रिज़र्वायर लगाकर पतली नली से दिमाग के पानी वाले हिस्से से जोड़ा जाता है, ताकि बारीक सुई से दवा दी जा सके या पानी निकाला जा सके।",
       "डोक्याच्या त्वचेखाली लहान घुमटासारखा रिझर्व्हॉयर बसवून पातळ नळीने मेंदूतील पाण्याच्या भागाशी जोडला जातो, म्हणजे बारीक सुईने औषध देता येईल किंवा पाणी काढता येईल.",
       "માથાની ચામડી નીચે નાનો ગુંબજ જેવો રિઝર્વોયર મૂકી પાતળી નળીથી મગજના પાણીવાળા ભાગ સાથે જોડાય છે, જેથી બારીક સોયથી દવા આપી શકાય કે પાણી કાઢી શકાય."),
    ["infection", "meningitis", "catheter_block", "catheter_displacement", "bleeding", "aseptic_meningitis", "seizures", "csf_leak", "resurgery"] + G,
    ("Cancer cells in the brain fluid, or fluid that needs repeated draining (leptomeningeal disease / cystic tumour)",
     "दिमाग के पानी में कैंसर की कोशिकाएँ, या बार-बार निकालने लायक पानी (लेप्टोमेनिंजियल डिज़ीज़ / सिस्टिक ट्यूमर)",
     "मेंदूच्या पाण्यात कर्करोगाच्या पेशी, किंवा वारंवार काढावे लागणारे पाणी (लेप्टोमेनिंजियल डिसीज / सिस्टिक ट्यूमर)",
     "મગજના પાણીમાં કેન્સરના કોષો, કે વારંવાર કાઢવું પડે તેવું પાણી (લેપ્ટોમેનિન્જિયલ ડિસીઝ / સિસ્ટિક ટ્યુમર)"),
    ["worse", "hydrocephalus", "infection"], None, ["Ommaya", "intraventricular chemotherapy"])

add("pineal-approach", "oncology", "Pineal region surgery (supracerebellar infratentorial or occipital transtentorial approach)", ["remove_tumour", "diagnosis", "reduce_pressure"],
    pl("The skull is opened at the back of the head to reach a tumour deep in the centre of the brain, between the brain and the cerebellum.",
       "सिर के पीछे की ओर से खोपड़ी खोलकर दिमाग के बीचों-बीच गहराई में स्थित गाँठ तक पहुँचा जाता है।",
       "डोक्याच्या मागच्या बाजूने कवटी उघडून मेंदूच्या मध्यभागी खोलवर असलेल्या गाठीपर्यंत पोहोचले जाते.",
       "માથાની પાછળથી ખોપરી ખોલીને મગજની બરાબર વચ્ચે ઊંડાણમાં આવેલી ગાંઠ સુધી પહોંચાય છે."),
    ["upgaze", "double_vision", "hydrocephalus", "air_embolism", "visual_field", "memory", "neurodeficit", "subtotal", "bleeding", "infection", "csf_leak",
     "further_treatment", "resurgery", "death"] + G,
    ("Tumour of the pineal region (pineal region tumour)", "दिमाग के बीच पीनियल हिस्से की गाँठ (पीनियल रीजन ट्यूमर)", "मेंदूच्या मध्यभागी पिनियल भागातील गाठ (पिनियल रीजन ट्यूमर)",
     "મગજની વચ્ચે પિનિયલ ભાગની ગાંઠ (પિનિયલ રીજન ટ્યુમર)"), ["tumour", "hydrocephalus", "vision", "death"],
    ["Hydrocephalus may need treatment first (ETV or EVD)."], ["pineal", "SCIT", "occipital transtentorial"])

# ======================= SKULL BASE =======================
add("oz-craniotomy", "skullbase", "Orbitozygomatic (OZ) craniotomy", ["remove_tumour", "reduce_pressure", "diagnosis"],
    pl("The skull is opened together with the rim of the eye socket and the cheekbone, which are put back at the end, to reach deep tumours or aneurysms at the base of the brain.",
       "खोपड़ी के साथ आँख के गड्ढे का किनारा और गाल की हड्डी हटाकर दिमाग के निचले हिस्से की गहरी गाँठ या एन्यूरिज़्म तक पहुँचा जाता है; अंत में हड्डियाँ वापस लगाई जाती हैं।",
       "कवटीसोबत डोळ्याच्या खोबणीची कड व गालाचे हाड काढून मेंदूच्या तळाशी असलेल्या खोल गाठीपर्यंत किंवा ॲन्युरिझमपर्यंत पोहोचले जाते; शेवटी हाडे परत बसवली जातात.",
       "ખોપરીની સાથે આંખના ખાડાની કિનારી અને ગાલનું હાડકું ખસેડી મગજના નીચેના ભાગની ઊંડી ગાંઠ કે એન્યુરિઝમ સુધી પહોંચાય છે; અંતે હાડકાં પાછાં મુકાય છે."),
    ["frontal_branch", "jaw_temple", "eye_swelling", "vision", "double_vision", "smell_loss", "csf_leak", "bleeding", "stroke", "infection", "seizures",
     "skull_deformity", "subtotal", "resurgery", "death"] + G,
    ("Deep tumour or aneurysm at the base of the brain (skull base lesion)", "दिमाग के निचले हिस्से में गहरी गाँठ या एन्यूरिज़्म (स्कल बेस लीज़न)",
     "मेंदूच्या तळाशी खोल गाठ किंवा ॲन्युरिझम (स्कल बेस लीजन)", "મગજના નીચેના ભાગમાં ઊંડી ગાંઠ કે એન્યુરિઝમ (સ્કલ બેઝ લીઝન)"), ["tumour", "vision", "disability", "death"],
    None, ["OZ", "orbitozygomatic"])

add("far-lateral", "skullbase", "Far-lateral craniotomy", ["remove_tumour", "reduce_pressure", "diagnosis"],
    pl("The skull is opened low at the back and side of the head, near the top of the neck, to reach tumours or aneurysms in front of the brainstem.",
       "सिर के पीछे और बगल में, गर्दन के ऊपरी हिस्से के पास खोपड़ी खोलकर ब्रेनस्टेम के सामने की गाँठ या एन्यूरिज़्म तक पहुँचा जाता है।",
       "डोक्याच्या मागे व बाजूला, मानेच्या वरच्या भागाजवळ कवटी उघडून ब्रेनस्टेमच्या पुढील गाठीपर्यंत किंवा ॲन्युरिझमपर्यंत पोहोचले जाते.",
       "માથાની પાછળ અને બાજુએ, ગરદનના ઉપરના ભાગ પાસે ખોપરી ખોલી બ્રેઇનસ્ટેમની આગળની ગાંઠ કે એન્યુરિઝમ સુધી પહોંચાય છે."),
    ["bulbar", "hoarseness", "vertebral_artery", "csf_leak", "pseudomeningocele", "imbalance", "neurodeficit", "hydrocephalus", "bleeding", "infection",
     "subtotal", "resurgery", "death"] + G,
    ("Tumour or aneurysm in front of the lower brainstem (foramen magnum / vertebral artery lesion)", "निचले ब्रेनस्टेम के सामने गाँठ या एन्यूरिज़्म (फोरामेन मैग्नम लीज़न)",
     "खालच्या ब्रेनस्टेमच्या पुढे गाठ किंवा ॲन्युरिझम (फोरामेन मॅग्नम लीजन)", "નીચેના બ્રેઇનસ્ટેમની આગળ ગાંઠ કે એન્યુરિઝમ (ફોરામેન મેગ્નમ લીઝન)"),
    ["tumour", "disability", "breathing", "death"], ["Warn about swallowing and voice problems; a feeding tube or tracheostomy may be needed for a time."], ["far lateral", "foramen magnum"])

add("optic-decompression", "skullbase", "Optic nerve decompression (transcranial or endoscopic)", ["protect_vision"],
    pl("Bone or tissue pressing on the optic nerve is removed, either by opening the skull or through the nose with an endoscope.",
       "आँख की नस को दबा रही हड्डी या ऊतक को खोपड़ी खोलकर या नाक के रास्ते दूरबीन (एंडोस्कोप) से हटाया जाता है।",
       "डोळ्याच्या नसेवर दाब देणारे हाड किंवा ऊती कवटी उघडून किंवा नाकातून दुर्बिणीने (एंडोस्कोप) काढले जाते.",
       "આંખની નસને દબાવતું હાડકું કે પેશી ખોપરી ખોલીને કે નાક વાટે દૂરબીન (એન્ડોસ્કોપ)થી દૂર કરાય છે."),
    ["vision", "csf_leak", "meningitis", "nasal_bleed", "carotid", "smell_loss", "not_cured", "infection", "resurgery"] + G,
    ("Pressure on the optic nerve threatening sight (compressive optic neuropathy)", "आँख की नस पर दबाव, जिससे दृष्टि को खतरा (कम्प्रेसिव ऑप्टिक न्यूरोपैथी)",
     "डोळ्याच्या नसेवर दाब, त्यामुळे दृष्टीला धोका (कम्प्रेसिव्ह ऑप्टिक न्यूरोपॅथी)", "આંખની નસ પર દબાણ, જેથી દૃષ્ટિને જોખમ (કમ્પ્રેસિવ ઓપ્ટિક ન્યુરોપથી)"), ["vision", "worse"],
    ["Record visual acuity, fields and colour vision; sight already lost may not return."], ["optic canal", "optic nerve decompression"])

# ======================= NEUROVASCULAR & ENDOVASCULAR =======================
add("cea", "vascular", "Carotid endarterectomy (CEA)", ["open_artery", "prevent_stroke"],
    pl("Through a cut in the side of the neck, the narrowed neck artery is opened and the fatty build-up inside it is removed.",
       "गर्दन के बगल में चीरा लगाकर सँकरी हुई गर्दन की धमनी को खोला जाता है और अंदर जमी परत निकाली जाती है।",
       "मानेच्या बाजूला छेद घेऊन अरुंद झालेली मानेतील धमनी उघडली जाते आणि आत साचलेला थर काढला जातो.",
       "ગરદનની બાજુમાં ચીરો મૂકી સાંકડી થયેલી ગરદનની ધમની ખોલવામાં આવે છે અને અંદર જમા થયેલું પડ કાઢવામાં આવે છે."),
    ["stroke", "heart_attack", "cranial_nerve_neck", "neck_haematoma_airway", "hyperperfusion", "restenosis", "low_bp", "infection", "death"] + G,
    ("Narrowing of the main neck artery (carotid artery stenosis)", "गर्दन की मुख्य धमनी का सँकरा होना (कैरोटिड आर्टरी स्टेनोसिस)", "मानेतील मुख्य धमनी अरुंद होणे (कॅरोटिड आर्टरी स्टेनोसिस)",
     "ગરદનની મુખ્ય ધમની સાંકડી થવી (કેરોટિડ આર્ટરી સ્ટેનોસિસ)"), ["stroke", "disability", "death"], ["Explain the stroke risk of the operation against the risk of not treating."], ["CEA", "endarterectomy", "carotid"])

add("cas", "vascular", "Carotid artery stenting (CAS)", ["open_artery", "prevent_stroke"],
    pl("A thin tube is passed from the groin or wrist artery to the neck, and a small mesh tube (stent) is opened inside the narrowed artery.",
       "जाँघ या कलाई की धमनी से पतली नली गर्दन तक ले जाकर सँकरी धमनी के अंदर जालीदार नली (स्टेंट) खोली जाती है।",
       "जांघेतील किंवा मनगटातील धमनीतून पातळ नळी मानेपर्यंत नेऊन अरुंद धमनीत जाळीची नळी (स्टेंट) उघडली जाते.",
       "જાંઘ કે કાંડાની ધમનીમાંથી પાતળી નળી ગરદન સુધી લઈ જઈ સાંકડી ધમનીમાં જાળીવાળી નળી (સ્ટેન્ટ) ખોલવામાં આવે છે."),
    ["embolic_stroke", "stent_thrombosis", "restenosis", "low_bp", "hyperperfusion", "antiplatelet_bleed", "groin", "contrast_reaction", "contrast_kidney", "dissection",
     "heart_attack", "death"] + LOCAL,
    ("Narrowing of the main neck artery (carotid artery stenosis)", "गर्दन की मुख्य धमनी का सँकरा होना (कैरोटिड आर्टरी स्टेनोसिस)", "मानेतील मुख्य धमनी अरुंद होणे (कॅरोटिड आर्टरी स्टेनोसिस)",
     "ગરદનની મુખ્ય ધમની સાંકડી થવી (કેરોટિડ આર્ટરી સ્ટેનોસિસ)"), ["stroke", "disability", "death"], ["Blood-thinning medicines are needed before and after; check bleeding risk."], ["CAS", "carotid stent"])

add("ecic-bypass", "vascular", "Extracranial–intracranial (EC–IC) bypass (STA–MCA or high-flow)", ["improve_flow", "prevent_stroke"],
    pl("An artery from the scalp (or a graft from the arm or leg) is joined to an artery on the surface of the brain to bring in more blood.",
       "सिर की चमड़ी की धमनी (या बाँह/पैर से ली गई नस) को दिमाग की सतह की धमनी से जोड़ा जाता है, ताकि दिमाग को ज़्यादा खून मिले।",
       "डोक्याच्या त्वचेतील धमनी (किंवा हात/पायातून घेतलेली रक्तवाहिनी) मेंदूच्या पृष्ठभागावरील धमनीला जोडली जाते, म्हणजे मेंदूला जास्त रक्त मिळेल.",
       "માથાની ચામડીની ધમની (કે હાથ/પગમાંથી લીધેલી નસ)ને મગજની સપાટીની ધમની સાથે જોડાય છે, જેથી મગજને વધુ લોહી મળે."),
    ["graft_occlusion", "stroke", "hyperperfusion", "bleeding", "scalp_healing", "seizures", "donor_deficit", "infection", "csf_leak", "resurgery", "death"] + G,
    ("Poor blood supply to part of the brain, or a complex aneurysm needing the artery closed (cerebral hypoperfusion / complex aneurysm)",
     "दिमाग के किसी हिस्से में खून की कमी, या जटिल एन्यूरिज़्म जिसमें धमनी बंद करनी हो (सेरेब्रल हाइपोपरफ्यूज़न / कॉम्प्लेक्स एन्यूरिज़्म)",
     "मेंदूच्या एखाद्या भागाला रक्तपुरवठा कमी, किंवा गुंतागुंतीचा ॲन्युरिझम ज्यात धमनी बंद करावी लागते (सेरेब्रल हायपोपरफ्युजन / कॉम्प्लेक्स ॲन्युरिझम)",
     "મગજના કોઈ ભાગમાં લોહીની ઊણપ, કે જટિલ એન્યુરિઝમ જેમાં ધમની બંધ કરવી પડે (સેરેબ્રલ હાઇપોપરફ્યુઝન / કોમ્પ્લેક્સ એન્યુરિઝમ)"),
    ["stroke", "disability", "death"], ["Avoid tight bandages, spectacles or pressure over the scalp artery afterwards."], ["bypass", "STA-MCA", "EC-IC"])

add("cavernoma", "vascular", "Excision of cavernous malformation (cavernoma)", ["remove_lesion", "prevent_rebleed", "control_seizures"],
    pl("The skull is opened and the small mulberry-like cluster of abnormal blood vessels is removed.",
       "खोपड़ी खोलकर शहतूत जैसा असामान्य खून की नसों का छोटा गुच्छा निकाला जाता है।",
       "कवटी उघडून तुतीसारखा असामान्य रक्तवाहिन्यांचा लहान गुच्छ काढला जातो.",
       "ખોપરી ખોલીને શેતૂર જેવો અસામાન્ય લોહીની નસોનો નાનો ગુચ્છો કાઢવામાં આવે છે."),
    ["neurodeficit", "seizures_persist", "bleeding", "residual_lesion", "double_vision", "bulbar", "infection", "csf_leak", "resurgery", "death"] + G,
    ("Cluster of abnormal blood vessels that can bleed or cause fits (cavernous malformation / cavernoma)", "असामान्य खून की नसों का गुच्छा जिससे रक्तस्राव या दौरे हो सकते हैं (कैवर्नोमा)",
     "असामान्य रक्तवाहिन्यांचा गुच्छ ज्यातून रक्तस्राव किंवा झटके येऊ शकतात (कॅव्हर्नोमा)", "અસામાન્ય લોહીની નસોનો ગુચ્છો જેનાથી રક્તસ્રાવ કે આંચકી આવી શકે (કેવર્નોમા)"),
    ["rebleed", "seizures", "disability", "death"], ["Brainstem cavernomas carry higher risk; discuss observation as an option."], ["cavernoma", "cavernous malformation", "CCM"])

add("davf", "vascular", "Treatment of dural arteriovenous fistula (embolisation or surgical disconnection)", ["close_fistula", "prevent_rebleed"],
    pl("The abnormal connection between arteries and veins in the brain covering is closed from inside the blood vessels with glue or coils, or by an operation.",
       "दिमाग की झिल्ली में धमनी और शिरा के असामान्य जुड़ाव को नसों के अंदर से गोंद या कॉइल डालकर, या ऑपरेशन से बंद किया जाता है।",
       "मेंदूच्या आवरणातील धमनी व शिरा यांचा असामान्य जोड रक्तवाहिन्यांच्या आतून गोंद किंवा कॉइल टाकून, किंवा शस्त्रक्रियेने बंद केला जातो.",
       "મગજના પડમાં ધમની અને શિરાના અસામાન્ય જોડાણને નસોની અંદરથી ગુંદર કે કોઇલ નાખીને, કે ઓપરેશનથી બંધ કરાય છે."),
    ["nontarget_embolism", "venous_infarct", "bleeding", "incomplete_occlusion", "cranial_nerve_neck", "groin", "contrast_reaction", "radiation", "open_surgery", "death"] + G,
    ("Abnormal connection between arteries and veins in the brain covering (dural arteriovenous fistula)", "दिमाग की झिल्ली में धमनी और शिरा का असामान्य जुड़ाव (ड्यूरल आर्टेरियोवीनस फिस्टुला)",
     "मेंदूच्या आवरणात धमनी व शिरा यांचा असामान्य जोड (ड्युरल आर्टेरिओव्हिनस फिस्टुला)", "મગજના પડમાં ધમની અને શિરાનું અસામાન્ય જોડાણ (ડ્યુરલ આર્ટેરિયોવીનસ ફિસ્ટ્યુલા)"),
    ["rebleed", "stroke", "seizures", "death"], None, ["dAVF", "dural fistula", "Onyx"])

add("spinal-avm", "vascular", "Treatment of spinal vascular malformation or spinal dural fistula (embolisation or microsurgery)", ["close_fistula", "decompress_neural"],
    pl("The abnormal blood vessels around the spinal cord are closed from inside the vessels, or through an operation on the spine.",
       "रीढ़ की नस के आसपास की असामान्य खून की नसों को नसों के अंदर से, या रीढ़ के ऑपरेशन से बंद किया जाता है।",
       "मणक्यातील मुख्य नसेभोवतीच्या असामान्य रक्तवाहिन्या रक्तवाहिन्यांच्या आतून, किंवा मणक्याच्या शस्त्रक्रियेने बंद केल्या जातात.",
       "કરોડરજ્જુની આસપાસની અસામાન્ય લોહીની નસોને નસોની અંદરથી, કે કરોડના ઓપરેશનથી બંધ કરાય છે."),
    ["cord_injury", "paraplegia", "bowel_bladder", "venous_infarct", "nontarget_embolism", "residual_avm", "csf_leak", "bleeding", "infection", "contrast_reaction", "resurgery"] + G,
    ("Abnormal blood vessels on the spinal cord causing weakness (spinal dural arteriovenous fistula / spinal AVM)", "रीढ़ की नस पर असामान्य खून की नसें जिनसे कमज़ोरी (स्पाइनल ड्यूरल AV फिस्टुला / स्पाइनल AVM)",
     "मणक्यातील मुख्य नसेवर असामान्य रक्तवाहिन्या ज्यामुळे अशक्तपणा (स्पायनल ड्युरल AV फिस्टुला / स्पायनल AVM)", "કરોડરજ્જુ પર અસામાન્ય લોહીની નસો જેનાથી નબળાઈ (સ્પાઇનલ ડ્યુરલ AV ફિસ્ટ્યુલા / સ્પાઇનલ AVM)"),
    ["paralysis", "worse", "pain"], None, ["spinal dAVF", "spinal AVM", "Foix-Alajouanine"])

add("mma-embolisation", "vascular", "Middle meningeal artery (MMA) embolisation", ["prevent_recurrence"],
    pl("Through a thin tube from the groin or wrist, the artery that feeds the blood collection is blocked with particles or liquid, to stop it coming back.",
       "जाँघ या कलाई से पतली नली डालकर जमाव को खून देने वाली धमनी को कणों या तरल से बंद किया जाता है, ताकि जमाव दोबारा न बने।",
       "जांघेतून किंवा मनगटातून पातळ नळी घालून साठ्याला रक्त देणारी धमनी कणांनी किंवा द्रवाने बंद केली जाते, म्हणजे साठा पुन्हा होणार नाही.",
       "જાંઘ કે કાંડામાંથી પાતળી નળી નાખી જથ્થાને લોહી આપતી ધમનીને કણો કે પ્રવાહીથી બંધ કરાય છે, જેથી જથ્થો ફરી ન બને."),
    ["nontarget_embolism", "recollection", "vision", "facial_weakness", "groin", "contrast_reaction", "contrast_kidney", "radiation", "stroke", "failed_procedure"] + LOCAL,
    ("Collection of old blood over the brain that keeps coming back (chronic subdural haematoma)", "दिमाग की सतह पर बार-बार बनने वाला पुराना खून का जमाव (क्रॉनिक सबड्यूरल हीमेटोमा)",
     "मेंदूवर पुन्हा पुन्हा होणारा जुन्या रक्ताचा साठा (क्रॉनिक सबड्युरल हिमॅटोमा)", "મગજ પર વારંવાર બનતો જૂના લોહીનો જથ્થો (ક્રોનિક સબડ્યુરલ હિમેટોમા)"),
    ["later", "worse"], None, ["MMA", "middle meningeal"])

# ======================= CSF, HYDROCEPHALUS & CYSTS =======================
add("va-vpl-shunt", "csf", "Ventriculoatrial (VA) or ventriculopleural (VPl) shunt", ["divert_csf", "lower_icp"],
    pl("When the abdomen cannot be used, the shunt tube carries extra brain fluid to the heart (through a neck vein) or to the lining of the lung.",
       "जब पेट का रास्ता नहीं लिया जा सकता, तब शंट नली दिमाग का अतिरिक्त पानी गर्दन की शिरा से दिल तक, या फेफड़े की झिल्ली तक ले जाती है।",
       "पोटाचा मार्ग वापरता येत नसल्यास शंट नळी मेंदूतील जास्तीचे पाणी मानेतील शिरेतून हृदयापर्यंत, किंवा फुफ्फुसाच्या आवरणापर्यंत नेते.",
       "પેટનો રસ્તો લઈ ન શકાય ત્યારે શન્ટ નળી મગજનું વધારાનું પાણી ગરદનની શિરા વાટે હૃદય સુધી, કે ફેફસાંના પડ સુધી લઈ જાય છે."),
    ["shunt_malfunction", "shunt_infection", "pneumothorax", "pleural_effusion", "arrhythmia", "endocarditis", "shunt_nephritis", "vein_thrombosis", "overdrainage", "bleeding",
     "seizures", "resurgery", "death"] + G,
    ("Build-up of fluid in the brain when the abdomen cannot take a shunt (hydrocephalus)", "दिमाग में पानी भर जाना, जब पेट में शंट नहीं डाला जा सकता (हाइड्रोसेफलस)",
     "मेंदूत पाणी साचणे, जेव्हा पोटात शंट टाकता येत नाही (हायड्रोसेफलस)", "મગજમાં પાણી ભરાવું, જ્યારે પેટમાં શન્ટ મૂકી શકાય નહીં (હાઇડ્રોસેફાલસ)"),
    ["hydrocephalus", "vision", "coma", "disability"], ["State the planned route (atrial or pleural) and mention only its own risks."], ["VA shunt", "VPl shunt", "ventriculoatrial", "ventriculopleural"])

add("cyst-shunt", "csf", "Subduroperitoneal or cystoperitoneal shunt", ["drain_cyst"],
    pl("A thin tube under the skin drains fluid from a collection over the brain or from a cyst into the abdomen.",
       "त्वचा के नीचे पतली नली दिमाग पर जमा पानी या सिस्ट का पानी पेट में पहुँचाती है।",
       "त्वचेखालील पातळ नळी मेंदूवर साचलेले पाणी किंवा सिस्टमधील पाणी पोटात नेते.",
       "ચામડી નીચેની પાતળી નળી મગજ પર જમા પાણી કે સિસ્ટનું પાણી પેટમાં લઈ જાય છે."),
    ["shunt_malfunction", "shunt_infection", "overdrainage", "abdominal_shunt", "recurrence", "bleeding", "seizures", "resurgery"] + G,
    ("Fluid collection over the brain or a fluid-filled cyst pressing on the brain (subdural hygroma / arachnoid cyst)",
     "दिमाग पर पानी का जमाव या पानी से भरी सिस्ट जो दिमाग पर दबाव डाल रही है (सबड्यूरल हाइग्रोमा / एरेक्नॉइड सिस्ट)",
     "मेंदूवर पाण्याचा साठा किंवा पाण्याने भरलेली सिस्ट जी मेंदूवर दाब देत आहे (सबड्युरल हायग्रोमा / ॲरॅक्नॉइड सिस्ट)",
     "મગજ પર પાણીનો જથ્થો કે પાણીથી ભરેલી સિસ્ટ જે મગજ પર દબાણ કરે છે (સબડ્યુરલ હાઇગ્રોમા / એરેક્નોઇડ સિસ્ટ)"),
    ["worse", "development", "seizures"], None, ["subduroperitoneal", "cystoperitoneal", "hygroma shunt"])

add("cyst-fenestration", "csf", "Fenestration of intracranial arachnoid cyst (endoscopic or open)", ["drain_cyst"],
    pl("The wall of the fluid-filled cyst is opened, with an endoscope or through a small opening in the skull, so its fluid drains into the normal fluid spaces.",
       "दूरबीन से या खोपड़ी में छोटे छेद से पानी भरी सिस्ट की दीवार खोली जाती है, ताकि उसका पानी सामान्य रास्तों में बह जाए।",
       "दुर्बिणीने किंवा कवटीला लहान छिद्र पाडून पाण्याने भरलेल्या सिस्टची भिंत उघडली जाते, म्हणजे तिचे पाणी नेहमीच्या मार्गांत वाहून जाईल.",
       "દૂરબીનથી કે ખોપરીમાં નાના કાણાથી પાણી ભરેલી સિસ્ટની દીવાલ ખોલાય છે, જેથી તેનું પાણી સામાન્ય રસ્તામાં વહી જાય."),
    ["recurrence", "collection", "hydrocephalus", "double_vision", "bleeding", "csf_leak", "infection", "seizures", "resurgery"] + G,
    ("Fluid-filled cyst inside the head (arachnoid cyst)", "सिर के अंदर पानी से भरी थैली (एरेक्नॉइड सिस्ट)", "डोक्याच्या आत पाण्याने भरलेली पिशवी (ॲरॅक्नॉइड सिस्ट)",
     "માથાની અંદર પાણી ભરેલી કોથળી (એરેક્નોઇડ સિસ્ટ)"), ["worse", "seizures", "hydrocephalus"], None, ["arachnoid cyst", "fenestration"])

add("lumbar-infusion", "csf", "Lumbar infusion test / tap test / extended lumbar drainage (for normal pressure hydrocephalus)", ["test_shunt", "measure_csf_pressure"],
    pl("Through a needle or thin tube in the lower back, brain fluid is removed (or fluid is infused) to see whether walking, memory and bladder control improve.",
       "कमर के निचले हिस्से में सुई या पतली नली से दिमाग का पानी निकाला जाता है (या पानी डाला जाता है), यह देखने के लिए कि चलना, याददाश्त और पेशाब पर नियंत्रण सुधरता है या नहीं।",
       "कमरेच्या खालच्या भागात सुई किंवा पातळ नळीने मेंदूचे पाणी काढले जाते (किंवा पाणी सोडले जाते), हे पाहण्यासाठी की चालणे, स्मरणशक्ती व लघवीवरील नियंत्रण सुधारते का.",
       "કમરના નીચેના ભાગમાં સોય કે પાતળી નળીથી મગજનું પાણી કાઢવામાં આવે છે (કે પાણી નાખવામાં આવે છે), એ જોવા કે ચાલવું, યાદશક્તિ અને પેશાબ પર નિયંત્રણ સુધરે છે કે નહીં."),
    ["pdph", "back_pain", "nerve_root_irritation", "inconclusive_test", "meningitis", "overdrainage", "spinal_haematoma", "catheter_fracture", "failed_procedure"],
    ("Possible normal pressure hydrocephalus (walking, memory and bladder problems with enlarged fluid spaces)", "संभावित नॉर्मल प्रेशर हाइड्रोसेफलस (चलने, याददाश्त और पेशाब की समस्या)",
     "संभाव्य नॉर्मल प्रेशर हायड्रोसेफलस (चालणे, स्मरणशक्ती व लघवीच्या समस्या)", "સંભવિત નોર્મલ પ્રેશર હાઇડ્રોસેફાલસ (ચાલવા, યાદશક્તિ અને પેશાબની તકલીફ)"),
    ["diagnosis", "worse"], ["Record walking speed and other tests before and after drainage."], ["NPH", "tap test", "lumbar infusion", "ELD"])

# ======================= SPINE & SPINAL CORD =======================
add("alif", "spine", "Anterior lumbar interbody fusion (ALIF)", ["stabilise", "decompress_neural", "relieve_pain"],
    pl("Through a cut in the front of the abdomen, the worn disc is removed from the front and replaced with a spacer (cage) so the bones fuse.",
       "पेट के आगे चीरा लगाकर सामने से घिसी हुई डिस्क निकाली जाती है और उसकी जगह स्पेसर (केज) लगाया जाता है, ताकि हड्डियाँ जुड़ जाएँ।",
       "पोटाच्या पुढील भागात छेद घेऊन पुढून झिजलेली डिस्क काढली जाते आणि त्या जागी स्पेसर (केज) बसवला जातो, म्हणजे हाडे जुळतील.",
       "પેટના આગળના ભાગમાં ચીરો મૂકી આગળથી ઘસાયેલી ડિસ્ક કાઢી તેની જગ્યાએ સ્પેસર (કેજ) મૂકાય છે, જેથી હાડકાં જોડાય."),
    ["major_vessel", "retrograde_ejaculation", "bowel_injury", "ureter", "ileus", "hernia", "nerve_root_leg", "nonunion", "graft_movement", "persistent_pain",
     "adjacent_disc", "dvt", "infection", "resurgery", "death"] + G,
    ("Worn or slipped disc in the lower back causing pain or nerve pressure (lumbar degenerative disc disease / spondylolisthesis)",
     "कमर की डिस्क घिसने या खिसकने से दर्द या नस पर दबाव (लम्बर डीजेनेरेटिव डिस्क डिज़ीज़ / स्पॉन्डिलोलिस्थेसिस)",
     "कमरेची डिस्क झिजल्याने किंवा सरकल्याने वेदना किंवा नसेवर दाब (लंबर डिजनरेटिव्ह डिस्क डिसीज / स्पॉन्डिलोलिस्थेसिस)",
     "કમરની ડિસ્ક ઘસાવાથી કે ખસવાથી દુખાવો કે નસ પર દબાણ (લંબર ડિજનરેટિવ ડિસ્ક ડિસીઝ / સ્પોન્ડિલોલિસ્થેસિસ)"),
    ["pain", "nerve", "instability", "later"], ["An access (vascular or general) surgeon often opens the abdomen; mention retrograde ejaculation to men."], ["ALIF", "anterior lumbar"])

add("llif", "spine", "Lateral lumbar interbody fusion (LLIF / XLIF / OLIF)", ["stabilise", "decompress_neural", "relieve_pain"],
    pl("Through a cut in the side of the body, the disc is removed and a spacer (cage) is placed, passing through or beside the muscle in front of the spine.",
       "शरीर के बगल में चीरा लगाकर रीढ़ के सामने की मांसपेशी के बीच से या पास से डिस्क निकाली जाती है और स्पेसर (केज) लगाया जाता है।",
       "शरीराच्या बाजूला छेद घेऊन मणक्यासमोरील स्नायूमधून किंवा त्याच्या बाजूने डिस्क काढली जाते आणि स्पेसर (केज) बसवला जातो.",
       "શરીરની બાજુમાં ચીરો મૂકી કરોડની આગળના સ્નાયુમાંથી કે તેની બાજુમાંથી ડિસ્ક કાઢી સ્પેસર (કેજ) મૂકાય છે."),
    ["thigh_symptoms", "hip_flexion", "bowel_injury", "major_vessel", "ureter", "ileus", "nerve_root_leg", "nonunion", "graft_movement", "persistent_pain", "adjacent_disc",
     "infection", "resurgery"] + G,
    ("Worn disc, slipped vertebra or curvature in the lower back (lumbar degenerative disease / scoliosis)", "कमर की डिस्क घिसना, कशेरुका खिसकना या टेढ़ापन (लम्बर डीजेनेरेटिव डिज़ीज़ / स्कोलियोसिस)",
     "कमरेची डिस्क झिजणे, मणका सरकणे किंवा वाकडेपणा (लंबर डिजनरेटिव्ह डिसीज / स्कोलिओसिस)", "કમરની ડિસ્ક ઘસાવી, મણકો ખસવો કે વાંકાપણું (લંબર ડિજનરેટિવ ડિસીઝ / સ્કોલિયોસિસ)"),
    ["pain", "nerve", "instability", "later"], ["Thigh numbness or weakness is common and usually improves; say so plainly."], ["LLIF", "XLIF", "OLIF", "DLIF", "lateral fusion"])

add("thoracic-corpectomy", "spine", "Thoracoscopic or transthoracic corpectomy / discectomy", ["decompress_neural", "stabilise"],
    pl("Through the chest (open or with a camera), a diseased vertebra or disc pressing on the spinal cord is removed and the spine is rebuilt with a cage and screws.",
       "छाती के रास्ते (खुला या कैमरे से) रीढ़ की नस पर दबाव डाल रही बीमार कशेरुका या डिस्क निकाली जाती है और केज व स्क्रू से रीढ़ को फिर से बनाया जाता है।",
       "छातीच्या मार्गाने (उघडून किंवा कॅमेऱ्याने) मणक्यातील मुख्य नसेवर दाब देणारा आजारी मणका किंवा डिस्क काढली जाते आणि केज व स्क्रूने मणका पुन्हा बांधला जातो.",
       "છાતીના રસ્તે (ખુલ્લું કે કેમેરાથી) કરોડરજ્જુ પર દબાણ કરતો બીમાર મણકો કે ડિસ્ક કાઢી કેજ અને સ્ક્રૂથી કરોડ ફરી બનાવાય છે."),
    ["chest_tube", "pneumothorax", "pleural_effusion", "chest", "intercostal_pain", "cord_injury", "paraplegia", "major_vessel", "chyle_leak", "csf_leak", "nonunion",
     "implant_failure", "bowel_bladder", "infection", "resurgery", "death"] + G,
    ("Disease of a vertebra or disc in the chest spine pressing on the spinal cord (thoracic disc herniation / tumour / infection / fracture)",
     "छाती वाली रीढ़ में कशेरुका या डिस्क की बीमारी जिससे रीढ़ की नस पर दबाव (थोरेसिक डिस्क / ट्यूमर / संक्रमण / फ्रैक्चर)",
     "छातीच्या मणक्यातील मणका किंवा डिस्कचा आजार ज्यामुळे मणक्यातील मुख्य नसेवर दाब (थोरॅसिक डिस्क / ट्यूमर / संसर्ग / फ्रॅक्चर)",
     "છાતીવાળા કરોડમાં મણકા કે ડિસ્કની બીમારી જેનાથી કરોડરજ્જુ પર દબાણ (થોરાસિક ડિસ્ક / ટ્યુમર / ચેપ / ફ્રેક્ચર)"),
    ["paralysis", "pain", "instability", "worse"], None, ["thoracoscopic", "transthoracic", "thoracic corpectomy"])

add("intradural-tumour", "spine", "Excision of intradural spinal tumour (extramedullary or intramedullary)", ["remove_tumour", "decompress_neural", "diagnosis"],
    pl("The back of the spine is opened, the covering of the spinal cord is opened, and the tumour beside or inside the spinal cord is removed under the microscope.",
       "रीढ़ का पिछला हिस्सा और रीढ़ की नस की झिल्ली खोलकर माइक्रोस्कोप से नस के पास या अंदर की गाँठ निकाली जाती है।",
       "मणक्याचा मागचा भाग व मणक्यातील मुख्य नसेचे आवरण उघडून सूक्ष्मदर्शकाखाली नसेजवळची किंवा आतली गाठ काढली जाते.",
       "કરોડનો પાછળનો ભાગ અને કરોડરજ્જુનું પડ ખોલી માઇક્રોસ્કોપથી નસ પાસેની કે અંદરની ગાંઠ કાઢવામાં આવે છે."),
    ["cord_injury", "paralysis", "sensory_deficit", "bowel_bladder", "csf_leak", "pseudomeningocele", "subtotal", "recurrence", "instability", "further_treatment",
     "bleeding", "infection", "resurgery"] + G,
    ("Tumour inside the covering of the spinal cord (intradural spinal tumour, e.g. meningioma, schwannoma, ependymoma)", "रीढ़ की नस की झिल्ली के अंदर गाँठ (इंट्राड्यूरल स्पाइनल ट्यूमर)",
     "मणक्यातील मुख्य नसेच्या आवरणाच्या आत गाठ (इंट्राड्युरल स्पायनल ट्यूमर)", "કરોડરજ્જુના પડની અંદર ગાંઠ (ઇન્ટ્રાડ્યુરલ સ્પાઇનલ ટ્યુમર)"),
    ["paralysis", "tumour", "pain", "worse"], ["Intramedullary tumours carry a higher risk of new weakness or numbness."], ["intramedullary", "extramedullary", "IDEM", "ependymoma"])

add("untethering", "spine", "Spinal cord untethering (tethered cord / lipomyelomeningocele release)", ["release_cord"],
    pl("The lower back is opened and the band or fatty tissue holding the spinal cord down is cut, so the cord can move freely.",
       "कमर के निचले हिस्से को खोलकर रीढ़ की नस को नीचे बाँधे रखने वाली पट्टी या चर्बी को काटा जाता है, ताकि नस आज़ादी से हिल सके।",
       "कमरेचा खालचा भाग उघडून मणक्यातील मुख्य नसेला खाली बांधून ठेवणारा पट्टा किंवा चरबी कापली जाते, म्हणजे नस मोकळेपणाने हलू शकेल.",
       "કમરનો નીચેનો ભાગ ખોલી કરોડરજ્જુને નીચે બાંધી રાખતી પટ્ટી કે ચરબી કાપવામાં આવે છે, જેથી નસ મુક્તપણે હલી શકે."),
    ["bowel_bladder", "nerve_root_leg", "csf_leak", "pseudomeningocele", "tethering", "existing_deficit", "infection", "wound_dehiscence", "resurgery"] + G,
    ("Spinal cord held down abnormally at the lower end (tethered cord syndrome / lipomyelomeningocele)", "रीढ़ की नस का निचला सिरा असामान्य रूप से बँधा होना (टेथर्ड कॉर्ड सिंड्रोम / लाइपोमायलोमेनिंगोसील)",
     "मणक्यातील मुख्य नसेचे खालचे टोक असामान्यपणे बांधलेले असणे (टेथर्ड कॉर्ड सिंड्रोम / लायपोमायलोमेनिंगोसील)", "કરોડરજ્જુનો નીચેનો છેડો અસામાન્ય રીતે બંધાયેલો હોવો (ટેથર્ડ કોર્ડ સિન્ડ્રોમ / લાઇપોમાયલોમેનિન્ગોસીલ)"),
    ["paralysis", "worse", "pain"], ["Bladder function is checked before surgery (urodynamics) where possible."], ["tethered cord", "untethering", "lipomyelomeningocele", "LMMC"])

add("drez", "spine", "Dorsal root entry zone (DREZ) lesioning", ["relieve_pain"],
    pl("Through an operation on the spine, tiny controlled burns are made where the injured nerve roots join the spinal cord, to stop severe pain signals.",
       "रीढ़ के ऑपरेशन से, जहाँ चोटिल नसों की जड़ें रीढ़ की नस से मिलती हैं, वहाँ नियंत्रित छोटे-छोटे जलन-बिंदु बनाए जाते हैं, ताकि तेज़ दर्द के संकेत रुकें।",
       "मणक्याच्या शस्त्रक्रियेद्वारे, जिथे इजा झालेल्या नसांची मुळे मणक्यातील मुख्य नसेला मिळतात तिथे नियंत्रित लहान दाह केले जातात, म्हणजे तीव्र वेदनेचे संकेत थांबतील.",
       "કરોડના ઓપરેશનથી, જ્યાં ઈજાગ્રસ્ત નસોનાં મૂળ કરોડરજ્જુને મળે છે ત્યાં નિયંત્રિત નાના દાહ કરાય છે, જેથી તીવ્ર દુખાવાના સંકેત અટકે."),
    ["weakness", "sensory_deficit", "csf_leak", "bowel_bladder", "partial_success", "infection", "resurgery"] + G,
    ("Severe nerve pain after a nerve-root avulsion or spinal cord injury (deafferentation pain, e.g. brachial plexus avulsion)",
     "नसों की जड़ उखड़ने या रीढ़ की चोट के बाद तेज़ नस का दर्द (डीएफ़रेंटेशन पेन)", "नसांची मुळे उपटल्यानंतर किंवा मणक्याच्या इजेनंतर तीव्र नसेची वेदना (डिॲफरेंटेशन पेन)",
     "નસોનાં મૂળ ઊખડ્યા પછી કે કરોડની ઈજા પછી તીવ્ર નસનો દુખાવો (ડીએફરન્ટેશન પેઇન)"), ["pain", "worse"], None, ["DREZ", "deafferentation pain"])

add("sacrectomy", "spine", "Sacrectomy / en bloc resection of spinal tumour", ["remove_tumour", "stabilise"],
    pl("The tumour is removed in one piece together with the affected bone of the spine or sacrum, often with nerves; the spine and pelvis are then rebuilt with rods and screws.",
       "गाँठ को रीढ़ या त्रिकास्थि (सैक्रम) की प्रभावित हड्डी के साथ, अक्सर नसों सहित, एक टुकड़े में निकाला जाता है; फिर रॉड और स्क्रू से रीढ़ व कूल्हे को फिर से बनाया जाता है।",
       "गाठ मणक्याच्या किंवा माकडहाडाच्या (सॅक्रम) बाधित हाडासह, अनेकदा नसांसह, एकाच तुकड्यात काढली जाते; नंतर रॉड व स्क्रूने मणका व कंबर पुन्हा बांधली जाते.",
       "ગાંઠને કરોડ કે ત્રિકાસ્થિ (સેક્રમ)ના અસરગ્રસ્ત હાડકા સાથે, ઘણી વાર નસો સહિત, એક જ ટુકડામાં કાઢવામાં આવે છે; પછી રોડ અને સ્ક્રૂથી કરોડ અને કમર ફરી બનાવાય છે."),
    ["bowel_bladder", "sexual_dysfunction", "nerve_root_leg", "blood_loss_major", "wound_dehiscence", "infection", "csf_leak", "bowel_injury", "instability", "implant_failure",
     "recurrence", "further_treatment", "dvt", "resurgery", "death"] + G,
    ("Tumour of the spine or sacrum needing removal in one piece (e.g. chordoma, chondrosarcoma)", "रीढ़ या त्रिकास्थि की गाँठ जिसे एक टुकड़े में निकालना ज़रूरी है (जैसे कॉर्डोमा, कॉन्ड्रोसार्कोमा)",
     "मणक्याची किंवा माकडहाडाची गाठ जी एकाच तुकड्यात काढणे आवश्यक आहे (उदा. कॉर्डोमा, कॉन्ड्रोसार्कोमा)", "કરોડ કે ત્રિકાસ્થિની ગાંઠ જેને એક જ ટુકડામાં કાઢવી જરૂરી છે (જેમ કે કોર્ડોમા, કોન્ડ્રોસાર્કોમા)"),
    ["tumour", "pain", "paralysis", "death"], ["Explain which nerves may be sacrificed and the expected bladder, bowel and sexual function."], ["sacrectomy", "en bloc", "chordoma"])

# ======================= FUNCTIONAL, EPILEPSY & PAIN =======================
add("vns", "functional", "Vagus nerve stimulation (VNS): implantation or battery change", ["control_seizures", "deliver_stim"],
    pl("A small stimulator is placed under the skin of the upper chest and a wire is wrapped around the vagus nerve in the left side of the neck; it sends regular gentle pulses.",
       "छाती के ऊपरी हिस्से में त्वचा के नीचे छोटा स्टिमुलेटर लगाया जाता है और गर्दन के बाईं ओर वेगस नस पर तार लपेटा जाता है; यह नियमित हल्की तरंगें भेजता है।",
       "छातीच्या वरच्या भागात त्वचेखाली लहान स्टिम्युलेटर बसवला जातो आणि मानेच्या डाव्या बाजूला व्हेगस नसेभोवती तार गुंडाळली जाते; तो नियमित सौम्य तरंग पाठवतो.",
       "છાતીના ઉપરના ભાગમાં ચામડી નીચે નાનું સ્ટિમ્યુલેટર મૂકાય છે અને ગરદનની ડાબી બાજુ વેગસ નસ પર તાર વીંટાળાય છે; તે નિયમિત હળવાં તરંગો મોકલે છે."),
    ["voice_change", "vocal_cord", "dysphagia", "bradycardia", "sleep_apnoea", "hardware_infection", "device_malfunction", "device_battery", "seizures_persist", "mri_limits", "resurgery"] + G,
    ("Epilepsy not controlled by medicines (drug-resistant epilepsy)", "दवाओं से काबू न होने वाली मिर्गी (ड्रग-रेज़िस्टेंट एपिलेप्सी)", "औषधांनी आटोक्यात न येणारी फिट (ड्रग-रेझिस्टंट एपिलेप्सी)",
     "દવાથી કાબૂમાં ન આવતી વાઈ (ડ્રગ-રેઝિસ્ટન્ટ એપિલેપ્સી)"), ["seizures", "symptoms", "worse"], ["VNS reduces seizures in many patients but rarely stops them."], ["VNS", "vagus"])

add("rns", "functional", "Responsive neurostimulation (RNS)", ["control_seizures", "deliver_stim"],
    pl("A small device is fitted into the skull with wires placed where the fits start; it detects the start of a fit and stimulates to stop it.",
       "खोपड़ी में छोटा उपकरण लगाया जाता है और तार वहाँ रखे जाते हैं जहाँ से दौरे शुरू होते हैं; यह दौरे की शुरुआत पहचानकर उत्तेजना देकर उसे रोकता है।",
       "कवटीत लहान उपकरण बसवले जाते आणि तारा जिथून झटके सुरू होतात तिथे ठेवल्या जातात; ते झटक्याची सुरुवात ओळखून उत्तेजना देऊन तो थांबवते.",
       "ખોપરીમાં નાનું ઉપકરણ મૂકાય છે અને તાર જ્યાંથી આંચકી શરૂ થાય છે ત્યાં મૂકાય છે; તે આંચકીની શરૂઆત ઓળખી ઉત્તેજના આપી તેને અટકાવે છે."),
    ["hardware_infection", "bleeding", "seizures_persist", "device_malfunction", "device_battery", "lead_migration", "mri_limits", "neurodeficit", "resurgery"] + G,
    ("Epilepsy not controlled by medicines, starting from one or two areas (drug-resistant focal epilepsy)", "दवाओं से काबू न होने वाली मिर्गी जो दिमाग के एक-दो हिस्सों से शुरू होती है (ड्रग-रेज़िस्टेंट फोकल एपिलेप्सी)",
     "औषधांनी आटोक्यात न येणारी, मेंदूच्या एक-दोन भागांतून सुरू होणारी फिट (ड्रग-रेझिस्टंट फोकल एपिलेप्सी)", "દવાથી કાબૂમાં ન આવતી, મગજના એક-બે ભાગમાંથી શરૂ થતી વાઈ (ડ્રગ-રેઝિસ્ટન્ટ ફોકલ એપિલેપ્સી)"),
    ["seizures", "symptoms"], None, ["RNS", "NeuroPace"])

add("itb-pump", "functional", "Intrathecal baclofen (ITB) pump: implantation, refill or revision", ["reduce_spasticity"],
    pl("A pump is placed under the skin of the abdomen with a thin tube to the fluid around the spinal cord; it gives a small, steady dose of baclofen to relax stiff muscles.",
       "पेट की त्वचा के नीचे पंप लगाया जाता है और पतली नली रीढ़ की नस के आसपास के पानी तक जाती है; यह अकड़ी मांसपेशियों को ढीला करने के लिए बैक्लोफ़ेन की थोड़ी-थोड़ी खुराक देता है।",
       "पोटाच्या त्वचेखाली पंप बसवला जातो आणि पातळ नळी मणक्यातील मुख्य नसेभोवतीच्या पाण्यापर्यंत जाते; तो ताठ स्नायू सैल करण्यासाठी बॅक्लोफेनची थोडी-थोडी मात्रा देतो.",
       "પેટની ચામડી નીચે પંપ મૂકાય છે અને પાતળી નળી કરોડરજ્જુની આસપાસના પાણી સુધી જાય છે; તે જકડાયેલા સ્નાયુઓ ઢીલા કરવા બેક્લોફેનની થોડી-થોડી માત્રા આપે છે."),
    ["pump_malfunction", "baclofen_withdrawal", "baclofen_overdose", "refill_needed", "hardware_infection", "csf_leak", "pdph", "meningitis", "device_battery", "resurgery"] + G,
    ("Severe muscle stiffness and spasms (spasticity, e.g. from cerebral palsy, spinal cord injury or multiple sclerosis)", "मांसपेशियों में बहुत अकड़न और ऐंठन (स्पास्टिसिटी)",
     "स्नायूंमध्ये तीव्र ताठरपणा व आकडी (स्पॅस्टिसिटी)", "સ્નાયુઓમાં ખૂબ જડતા અને ખેંચ (સ્પાસ્ટિસિટી)"), ["symptoms", "pain", "worse"],
    ["A test dose is given first; families must know the warning signs of withdrawal and never miss refills."], ["ITB", "baclofen pump", "intrathecal"])

add("scs", "functional", "Spinal cord stimulation (SCS): trial or permanent implant", ["relieve_pain", "deliver_stim"],
    pl("Thin wires are placed over the spinal cord through a needle or a small operation; after a trial, a small battery is placed under the skin to send gentle pulses that ease pain.",
       "सुई से या छोटे ऑपरेशन से रीढ़ की नस के ऊपर पतले तार रखे जाते हैं; ट्रायल के बाद त्वचा के नीचे छोटी बैटरी लगाई जाती है जो दर्द कम करने के लिए हल्की तरंगें भेजती है।",
       "सुईने किंवा लहान शस्त्रक्रियेने मणक्यातील मुख्य नसेवर पातळ तारा ठेवल्या जातात; ट्रायलनंतर त्वचेखाली लहान बॅटरी बसवली जाते जी वेदना कमी करण्यासाठी सौम्य तरंग पाठवते.",
       "સોયથી કે નાના ઓપરેશનથી કરોડરજ્જુ પર પાતળા તાર મૂકાય છે; ટ્રાયલ પછી ચામડી નીચે નાની બેટરી મૂકાય છે જે દુખાવો ઘટાડવા હળવાં તરંગો મોકલે છે."),
    ["trial_fail", "lead_migration", "hardware_infection", "dural_tear", "pdph", "spinal_haematoma", "device_malfunction", "device_battery", "mri_limits", "partial_success", "paralysis", "resurgery"] + G,
    ("Long-standing nerve pain not helped by other treatment (e.g. persistent pain after spine surgery, complex regional pain syndrome)",
     "लंबे समय से नस का दर्द जो दूसरे इलाज से ठीक नहीं हुआ (जैसे रीढ़ के ऑपरेशन के बाद लगातार दर्द, CRPS)", "दीर्घकाळ नसेची वेदना जी इतर उपचारांनी बरी झाली नाही (उदा. मणक्याच्या शस्त्रक्रियेनंतरची सततची वेदना, CRPS)",
     "લાંબા સમયથી નસનો દુખાવો જે બીજી સારવારથી મટ્યો નથી (જેમ કે કરોડના ઓપરેશન પછીનો સતત દુખાવો, CRPS)"), ["pain", "symptoms"], None, ["SCS", "spinal cord stimulator"])

add("pns", "functional", "Peripheral nerve stimulation (PNS)", ["relieve_pain", "deliver_stim"],
    pl("A thin wire is placed next to the painful nerve, through a needle or a small cut, and connected to a small stimulator that sends gentle pulses.",
       "सुई या छोटे चीरे से दर्द वाली नस के पास पतला तार रखा जाता है और छोटे स्टिमुलेटर से जोड़ा जाता है जो हल्की तरंगें भेजता है।",
       "सुईने किंवा लहान छेदाने वेदनेच्या नसेजवळ पातळ तार ठेवली जाते आणि लहान स्टिम्युलेटरला जोडली जाते जो सौम्य तरंग पाठवतो.",
       "સોયથી કે નાના ચીરાથી દુખાવાવાળી નસ પાસે પાતળો તાર મૂકી નાના સ્ટિમ્યુલેટર સાથે જોડાય છે જે હળવાં તરંગો મોકલે છે."),
    ["trial_fail", "lead_migration", "hardware_infection", "nerve_injury_local", "device_malfunction", "partial_success", "local_bleeding", "resurgery"] + LOCAL,
    ("Long-standing pain from a single nerve (peripheral neuropathic pain)", "किसी एक नस से लंबे समय से दर्द (पेरिफ़ेरल न्यूरोपैथिक पेन)", "एका नसेमुळे दीर्घकाळ वेदना (पेरिफेरल न्यूरोपॅथिक पेन)",
     "કોઈ એક નસથી લાંબા સમયથી દુખાવો (પેરિફેરલ ન્યુરોપેથિક પેઇન)"), ["pain", "symptoms"], None, ["PNS", "occipital nerve stimulation"])

add("temporal-lobectomy", "functional", "Anterior temporal lobectomy / selective amygdalohippocampectomy", ["control_seizures"],
    pl("The skull is opened and the front part of the temporal lobe, or only the deep structures where the fits start, is removed.",
       "खोपड़ी खोलकर टेम्पोरल लोब का अगला हिस्सा, या केवल वे गहरे हिस्से जहाँ से दौरे शुरू होते हैं, निकाले जाते हैं।",
       "कवटी उघडून टेम्पोरल लोबचा पुढचा भाग, किंवा फक्त जिथून झटके सुरू होतात ते खोल भाग, काढले जातात.",
       "ખોપરી ખોલીને ટેમ્પોરલ લોબનો આગળનો ભાગ, કે ફક્ત જ્યાંથી આંચકી શરૂ થાય છે તે ઊંડા ભાગ, કાઢવામાં આવે છે."),
    ["visual_field", "language_memory", "psych", "seizures_persist", "double_vision", "stroke", "neurodeficit", "bleeding", "infection", "csf_leak", "resurgery", "death"] + G,
    ("Epilepsy starting in the temporal lobe, not controlled by medicines (drug-resistant temporal lobe epilepsy, e.g. hippocampal sclerosis)",
     "टेम्पोरल लोब से शुरू होने वाली मिर्गी जो दवाओं से काबू में नहीं (ड्रग-रेज़िस्टेंट टेम्पोरल लोब एपिलेप्सी, जैसे हिप्पोकैम्पल स्क्लेरोसिस)",
     "टेम्पोरल लोबमधून सुरू होणारी, औषधांनी आटोक्यात न येणारी फिट (ड्रग-रेझिस्टंट टेम्पोरल लोब एपिलेप्सी, उदा. हिप्पोकॅम्पल स्क्लेरोसिस)",
     "ટેમ્પોરલ લોબમાંથી શરૂ થતી, દવાથી કાબૂમાં ન આવતી વાઈ (ડ્રગ-રેઝિસ્ટન્ટ ટેમ્પોરલ લોબ એપિલેપ્સી, જેમ કે હિપોકેમ્પલ સ્ક્લેરોસિસ)"),
    ["seizures", "symptoms", "death"], ["Driving after surgery depends on being seizure-free; explain the local rules."], ["ATL", "SAH", "amygdalohippocampectomy", "temporal lobectomy"])

add("callosotomy", "functional", "Corpus callosotomy", ["control_seizures"],
    pl("The skull is opened and the band of nerve fibres joining the two halves of the brain is divided, to stop fits spreading and causing sudden falls.",
       "खोपड़ी खोलकर दिमाग के दोनों हिस्सों को जोड़ने वाली नस-तंतुओं की पट्टी को काटा जाता है, ताकि दौरे फैलकर अचानक गिरने का कारण न बनें।",
       "कवटी उघडून मेंदूच्या दोन्ही भागांना जोडणारा नसांच्या तंतूंचा पट्टा कापला जातो, म्हणजे झटके पसरून अचानक पडणे होणार नाही.",
       "ખોપરી ખોલીને મગજના બંને ભાગોને જોડતી નસ-તંતુઓની પટ્ટી કાપવામાં આવે છે, જેથી આંચકી ફેલાઈને અચાનક પડી જવાનું કારણ ન બને."),
    ["disconnection", "weakness", "speech", "seizures_persist", "hydrocephalus", "bleeding", "stroke", "infection", "aseptic_meningitis", "resurgery", "death"] + G,
    ("Fits causing sudden falls, not controlled by medicines (drug-resistant drop attacks, e.g. Lennox–Gastaut syndrome)", "दवाओं से काबू न होने वाले दौरे जिनसे अचानक गिरना (ड्रॉप अटैक)",
     "औषधांनी आटोक्यात न येणारे, अचानक पाडणारे झटके (ड्रॉप अटॅक)", "દવાથી કાબૂમાં ન આવતી, અચાનક પાડી દેતી આંચકી (ડ્રોપ એટેક)"),
    ["seizures", "symptoms", "death"], ["The aim is fewer dangerous falls; other fits often continue."], ["callosotomy", "corpus callosum"])

add("hemispherotomy", "functional", "Hemispherotomy / functional hemispherectomy", ["control_seizures"],
    pl("The skull is opened and the damaged half of the brain is disconnected from the rest, to stop severe fits; most of the tissue is left in place.",
       "खोपड़ी खोलकर दिमाग के खराब हिस्से (आधे भाग) को बाकी दिमाग से अलग कर दिया जाता है, ताकि गंभीर दौरे रुकें; ज़्यादातर ऊतक अपनी जगह रहता है।",
       "कवटी उघडून मेंदूचा खराब अर्धा भाग उर्वरित मेंदूपासून वेगळा केला जातो, म्हणजे तीव्र झटके थांबतील; बहुतेक ऊती जागेवरच राहते.",
       "ખોપરી ખોલીને મગજનો ખરાબ અડધો ભાગ બાકીના મગજથી અલગ કરાય છે, જેથી ગંભીર આંચકી અટકે; મોટા ભાગની પેશી પોતાની જગ્યાએ રહે છે."),
    ["hemiparesis_expected", "hydrocephalus", "blood_loss_major", "seizures_persist", "aseptic_meningitis", "infection", "csf_leak", "language_memory", "resurgery", "death"] + G,
    ("Severe epilepsy from one damaged half of the brain (hemispheric epilepsy, e.g. Rasmussen encephalitis, hemimegalencephaly, perinatal stroke)",
     "दिमाग के एक खराब आधे हिस्से से गंभीर मिर्गी (हेमिस्फ़ेरिक एपिलेप्सी)", "मेंदूच्या एका खराब अर्ध्या भागातून तीव्र फिट (हेमिस्फेरिक एपिलेप्सी)", "મગજના એક ખરાબ અડધા ભાગમાંથી ગંભીર વાઈ (હેમિસ્ફેરિક એપિલેપ્સી)"),
    ["seizures", "development", "death"], ["Explain which functions are expected to be lost and that this is usually already present."], ["hemispherotomy", "hemispherectomy"])

add("lesioning", "functional", "Stereotactic thalamotomy / pallidotomy / capsulotomy (radiofrequency or MR-guided focused ultrasound)", ["control_symptoms"],
    pl("A tiny, precise area deep in the brain is permanently treated with heat, either through a small hole using a probe or without a cut using focused ultrasound in the MRI scanner.",
       "दिमाग के गहरे हिस्से में एक बहुत छोटी, सटीक जगह को गर्मी से स्थायी रूप से निष्क्रिय किया जाता है, या तो छोटे छेद से प्रोब द्वारा, या बिना चीरे के MRI में फोकस्ड अल्ट्रासाउंड से।",
       "मेंदूच्या खोल भागातील अगदी लहान, अचूक जागा उष्णतेने कायमची निष्क्रिय केली जाते, एकतर लहान छिद्रातून प्रोबने, किंवा छेद न करता MRI मध्ये फोकस्ड अल्ट्रासाउंडने.",
       "મગજના ઊંડા ભાગમાં એક ખૂબ નાની, ચોક્કસ જગ્યાને ગરમીથી કાયમ માટે નિષ્ક્રિય કરાય છે, કાં તો નાના કાણામાંથી પ્રોબથી, કે ચીરા વગર MRIમાં ફોકસ્ડ અલ્ટ્રાસાઉન્ડથી."),
    ["speech_swallow", "gait", "weakness", "sensory_deficit", "bleeding", "stroke", "psych", "partial_success", "frame_pins", "scalp_heating", "infection"] + G,
    ("Tremor, Parkinson's disease or severe obsessive–compulsive disorder not controlled by medicines", "दवाओं से काबू न होने वाला कंपन, पार्किंसन रोग या गंभीर OCD",
     "औषधांनी आटोक्यात न येणारा कंप, पार्किन्सन आजार किंवा तीव्र OCD", "દવાથી કાબૂમાં ન આવતી ધ્રુજારી, પાર્કિન્સન રોગ કે ગંભીર OCD"), ["symptoms", "worse"],
    ["Treating both sides carries a higher risk of speech and swallowing problems."], ["thalamotomy", "pallidotomy", "capsulotomy", "MRgFUS", "focused ultrasound", "radiofrequency"])

# ======================= PERIPHERAL NERVE & BIOPSY =======================
add("ulnar-transposition", "peripheral", "Ulnar nerve transposition (subcutaneous or submuscular)", ["free_nerve"],
    pl("The trapped nerve at the elbow is freed and moved to the front of the elbow, under the skin or under the muscle, so it is no longer stretched or pressed.",
       "कोहनी में दबी नस को मुक्त करके कोहनी के आगे, त्वचा या मांसपेशी के नीचे ले जाया जाता है, ताकि उस पर खिंचाव या दबाव न रहे।",
       "कोपरातील दबलेली नस मोकळी करून कोपराच्या पुढे, त्वचेखाली किंवा स्नायूखाली नेली जाते, म्हणजे तिच्यावर ताण किंवा दाब राहणार नाही.",
       "કોણીમાં દબાયેલી નસને મુક્ત કરી કોણીની આગળ, ચામડી નીચે કે સ્નાયુ નીચે ખસેડાય છે, જેથી તેના પર ખેંચાણ કે દબાણ ન રહે."),
    ["persistent_numbness", "nerve_injury", "elbow_stiffness", "scar_pain", "crps", "local_bleeding", "infection", "not_cured", "resurgery"] + LOCAL,
    ("Pressure on the ulnar nerve at the elbow (cubital tunnel syndrome)", "कोहनी पर अल्नर नस का दबना (क्यूबिटल टनल सिंड्रोम)", "कोपरावर अल्नर नस दबणे (क्युबिटल टनल सिंड्रोम)",
     "કોણી પર અલ્નર નસ દબાવી (ક્યુબિટલ ટનલ સિન્ડ્રોમ)"), ["nerve", "pain", "worse"], None, ["ulnar transposition", "cubital tunnel"])

add("radial-tunnel", "peripheral", "Radial tunnel / posterior interosseous nerve decompression", ["free_nerve", "relieve_pain"],
    pl("Through a cut on the forearm below the elbow, tight bands pressing on the radial nerve branch are released.",
       "कोहनी के नीचे बाँह पर चीरा लगाकर रेडियल नस की शाखा को दबा रही कसी पट्टियाँ ढीली की जाती हैं।",
       "कोपराखाली हातावर छेद घेऊन रेडियल नसेच्या फांदीवर दाब देणारे घट्ट पट्टे सैल केले जातात.",
       "કોણી નીચે હાથ પર ચીરો મૂકી રેડિયલ નસની શાખાને દબાવતી કડક પટ્ટીઓ ઢીલી કરાય છે."),
    ["persistent_pain", "nerve_injury", "scar_pain", "crps", "local_bleeding", "infection", "not_cured"] + LOCAL,
    ("Pressure on a branch of the radial nerve in the forearm (radial tunnel syndrome / posterior interosseous nerve syndrome)", "बाँह में रेडियल नस की शाखा का दबना (रेडियल टनल सिंड्रोम)",
     "हातात रेडियल नसेची फांदी दबणे (रेडियल टनल सिंड्रोम)", "હાથમાં રેડિયલ નસની શાખા દબાવી (રેડિયલ ટનલ સિન્ડ્રોમ)"), ["nerve", "pain"], None, ["radial tunnel", "PIN", "posterior interosseous"])

add("tarsal-tunnel", "peripheral", "Tarsal tunnel release", ["free_nerve", "relieve_pain"],
    pl("Through a cut on the inner side of the ankle, the band pressing on the nerve to the sole of the foot is released.",
       "टखने के अंदरूनी हिस्से पर चीरा लगाकर पैर के तलवे की नस को दबा रही पट्टी ढीली की जाती है।",
       "घोट्याच्या आतल्या बाजूला छेद घेऊन तळपायाच्या नसेवर दाब देणारा पट्टा सैल केला जातो.",
       "પગની ઘૂંટીની અંદરની બાજુએ ચીરો મૂકી પગના તળિયાની નસને દબાવતી પટ્ટી ઢીલી કરાય છે."),
    ["persistent_numbness", "foot_nerve", "scar_pain", "wound_dehiscence", "crps", "infection", "not_cured"] + LOCAL,
    ("Pressure on the tibial nerve at the ankle (tarsal tunnel syndrome)", "टखने पर टिबियल नस का दबना (टार्सल टनल सिंड्रोम)", "घोट्यावर टिबियल नस दबणे (टार्सल टनल सिंड्रोम)",
     "ઘૂંટી પર ટિબિયલ નસ દબાવી (ટાર્સલ ટનલ સિન્ડ્રોમ)"), ["nerve", "pain"], None, ["tarsal tunnel"])

add("tos-suprascapular", "peripheral", "Thoracic outlet or suprascapular nerve decompression", ["free_nerve", "relieve_pain"],
    pl("Through a cut above the collarbone or over the shoulder blade, the muscle, band or extra rib pressing on the nerves (or vessels) to the arm is released or removed.",
       "हँसली के ऊपर या कंधे की हड्डी पर चीरा लगाकर बाँह की नसों (या खून की नसों) को दबा रही मांसपेशी, पट्टी या अतिरिक्त पसली को ढीला किया जाता है या निकाला जाता है।",
       "गळ्याच्या हाडावर किंवा खांद्याच्या हाडावर छेद घेऊन हाताच्या नसांवर (किंवा रक्तवाहिन्यांवर) दाब देणारा स्नायू, पट्टा किंवा जास्तीची बरगडी सैल केली जाते किंवा काढली जाते.",
       "હાંસડી ઉપર કે ખભાના હાડકા પર ચીરો મૂકી હાથની નસો (કે લોહીની નસો)ને દબાવતો સ્નાયુ, પટ્ટી કે વધારાની પાંસળી ઢીલી કરાય છે કે કાઢવામાં આવે છે."),
    ["brachial_plexus_injury", "pneumothorax", "major_vessel", "chyle_leak", "diaphragm", "persistent_pain", "scar_pain", "infection", "not_cured", "resurgery"] + G,
    ("Pressure on the nerves or vessels to the arm at the neck or shoulder (thoracic outlet syndrome / suprascapular neuropathy)", "गर्दन या कंधे पर बाँह की नसों का दबना (थोरेसिक आउटलेट सिंड्रोम / सुप्रास्कैपुलर न्यूरोपैथी)",
     "मानेवर किंवा खांद्यावर हाताच्या नसा दबणे (थोरॅसिक आउटलेट सिंड्रोम / सुप्रास्कॅप्युलर न्यूरोपॅथी)", "ગરદન કે ખભા પર હાથની નસો દબાવી (થોરાસિક આઉટલેટ સિન્ડ્રોમ / સુપ્રાસ્કેપ્યુલર ન્યુરોપથી)"),
    ["nerve", "pain", "worse"], None, ["thoracic outlet", "TOS", "suprascapular", "cervical rib"])

add("brachial-plexus", "peripheral", "Brachial plexus exploration, neurolysis, nerve grafting or nerve transfer", ["restore_function"],
    pl("The nerves to the arm are explored in the neck and shoulder; scarred nerves are freed, gaps are bridged with nerve grafts, or a working nerve is joined to a damaged one.",
       "गर्दन और कंधे में बाँह की नसों की जाँच की जाती है; चिपकी नसों को मुक्त किया जाता है, टूटे हिस्से को नस के टुकड़े (ग्राफ्ट) से जोड़ा जाता है, या काम करने वाली नस को खराब नस से जोड़ा जाता है।",
       "मानेत व खांद्यात हाताच्या नसा तपासल्या जातात; चिकटलेल्या नसा मोकळ्या केल्या जातात, तुटलेला भाग नसेच्या तुकड्याने (ग्राफ्ट) जोडला जातो, किंवा काम करणारी नस खराब नसेला जोडली जाते.",
       "ગરદન અને ખભામાં હાથની નસોની તપાસ કરાય છે; ચોંટેલી નસો મુક્ત કરાય છે, તૂટેલો ભાગ નસના ટુકડા (ગ્રાફ્ટ)થી જોડાય છે, કે કામ કરતી નસને ખરાબ નસ સાથે જોડાય છે."),
    ["slow_recovery", "donor_deficit", "brachial_plexus_injury", "diaphragm", "major_vessel", "pneumothorax", "chyle_leak", "persistent_pain", "infection", "resurgery"] + G,
    ("Injury to the nerves of the arm (brachial plexus injury)", "बाँह की नसों के जाल में चोट (ब्रेकियल प्लेक्सस इंजरी)", "हाताच्या नसांच्या जाळ्याला इजा (ब्रेकियल प्लेक्सस इंजरी)",
     "હાથની નસોના જાળમાં ઈજા (બ્રેકિયલ પ્લેક્સસ ઇન્જરી)"), ["nerve", "pain", "disability"], ["Timing matters: results are better when nerves are repaired early; explain the long rehabilitation."],
    ["brachial plexus", "nerve transfer", "nerve graft", "neurolysis", "Oberlin"])

add("temporal-artery-biopsy", "peripheral", "Temporal artery biopsy", ["diagnosis"],
    pl("Under local anaesthesia, a small cut is made at the temple and a short piece of the artery is removed for testing.",
       "सुन्न करके कनपटी पर छोटा चीरा लगाया जाता है और धमनी का छोटा टुकड़ा जाँच के लिए निकाला जाता है।",
       "भूल देऊन कानशिलावर लहान छेद घेतला जातो आणि धमनीचा लहान तुकडा तपासणीसाठी काढला जातो.",
       "સુન્ન કરીને લમણા પર નાનો ચીરો મૂકી ધમનીનો નાનો ટુકડો તપાસ માટે કાઢવામાં આવે છે."),
    ["frontal_branch", "local_bleeding", "nondiagnostic", "scar_pain", "infection", "scalp_healing"] + LOCAL,
    ("Suspected inflammation of the arteries of the head (giant cell arteritis)", "सिर की धमनियों में सूजन का शक (जायंट सेल आर्टेराइटिस)", "डोक्याच्या धमन्यांना सूज आल्याचा संशय (जायंट सेल आर्टेरायटिस)",
     "માથાની ધમનીઓમાં સોજાનો શક (જાયન્ટ સેલ આર્ટેરાઇટિસ)"), ["diagnosis", "vision"], ["Steroids are usually started before the biopsy; do not delay treatment for it."], ["TAB", "giant cell arteritis", "GCA"])

# ======================= PAEDIATRIC NEUROSURGERY =======================
add("encephalocele", "paediatric", "Encephalocele repair", ["close_defect"],
    pl("The sac containing brain covering (and sometimes brain) that bulges through a gap in the skull is repaired, and the gap is closed.",
       "खोपड़ी के छेद से बाहर निकली थैली (जिसमें दिमाग की झिल्ली और कभी-कभी दिमाग होता है) की मरम्मत की जाती है और छेद बंद किया जाता है।",
       "कवटीच्या छिद्रातून बाहेर आलेली पिशवी (ज्यात मेंदूचे आवरण व कधी मेंदू असतो) दुरुस्त केली जाते आणि छिद्र बंद केले जाते.",
       "ખોપરીના કાણામાંથી બહાર આવેલી કોથળી (જેમાં મગજનું પડ અને ક્યારેક મગજ હોય છે)નું સમારકામ કરી કાણું બંધ કરાય છે."),
    ["csf_leak", "hydrocephalus", "infection", "meningitis", "bleeding", "blood_loss_major", "development_delay", "existing_deficit", "seizures", "skull_deformity", "resurgery", "death"] + G,
    ("Bulge of brain covering or brain through a gap in the skull, present at birth (encephalocele)", "जन्म से खोपड़ी के छेद से दिमाग की झिल्ली या दिमाग का बाहर निकलना (एनसेफ़ेलोसील)",
     "जन्मतः कवटीच्या छिद्रातून मेंदूचे आवरण किंवा मेंदू बाहेर येणे (एन्सेफॅलोसील)", "જન્મથી ખોપરીના કાણામાંથી મગજનું પડ કે મગજ બહાર આવવું (એન્સેફેલોસીલ)"),
    ["infection", "hydrocephalus", "development", "death"], None, ["encephalocele"])

add("strip-craniectomy", "paediatric", "Endoscopic strip craniectomy or spring-assisted cranioplasty", ["reshape_skull"],
    pl("Through one or two small cuts, the fused strip of skull bone is removed with an endoscope (followed by a moulding helmet), or springs are placed to widen the skull.",
       "एक या दो छोटे चीरों से दूरबीन की मदद से जुड़ी हुई खोपड़ी की हड्डी की पट्टी निकाली जाती है (बाद में आकार देने वाला हेलमेट), या खोपड़ी चौड़ी करने के लिए स्प्रिंग लगाए जाते हैं।",
       "एक-दोन लहान छेदांतून दुर्बिणीच्या मदतीने जुळलेली कवटीच्या हाडाची पट्टी काढली जाते (नंतर आकार देणारे हेल्मेट), किंवा कवटी रुंद करण्यासाठी स्प्रिंग बसवले जातात.",
       "એક-બે નાના ચીરાથી દૂરબીનની મદદથી જોડાયેલી ખોપરીના હાડકાની પટ્ટી કાઢવામાં આવે છે (પછી આકાર આપતું હેલ્મેટ), કે ખોપરી પહોળી કરવા સ્પ્રિંગ મૂકાય છે."),
    ["blood_loss_major", "dural_tear", "csf_leak", "air_embolism", "helmet", "reossification", "infection", "skull_deformity", "resurgery"] + G,
    ("Early fusion of the skull bones causing an abnormal head shape (craniosynostosis)", "खोपड़ी की हड्डियों का जल्दी जुड़ना, जिससे सिर का आकार असामान्य (क्रेनियोसिनोस्टोसिस)",
     "कवटीची हाडे लवकर जुळल्याने डोक्याचा आकार असामान्य (क्रेनिओसिनोस्टोसिस)", "ખોપરીનાં હાડકાં વહેલાં જોડાવાથી માથાનો આકાર અસામાન્ય (ક્રેનિઓસિનોસ્ટોસિસ)"),
    ["development", "cosmetic", "vision"], ["Best done in early infancy; helmet use for months is part of the treatment."], ["strip craniectomy", "spring", "endoscopic craniosynostosis"])

add("etv-cpc", "paediatric", "Endoscopic third ventriculostomy with choroid plexus cauterisation (ETV/CPC)", ["bypass_block", "divert_csf"],
    pl("Through a small hole, an endoscope is used to make a new pathway for brain fluid and to reduce the tissue that makes the fluid, so that a shunt may not be needed.",
       "छोटे छेद से दूरबीन डालकर दिमाग के पानी के लिए नया रास्ता बनाया जाता है और पानी बनाने वाले ऊतक को कम किया जाता है, ताकि शंट की ज़रूरत न पड़े।",
       "लहान छिद्रातून दुर्बीण घालून मेंदूच्या पाण्यासाठी नवीन मार्ग केला जातो आणि पाणी तयार करणारी ऊती कमी केली जाते, म्हणजे शंटची गरज पडणार नाही.",
       "નાના કાણામાંથી દૂરબીન નાખી મગજના પાણી માટે નવો રસ્તો બનાવાય છે અને પાણી બનાવતી પેશી ઘટાડાય છે, જેથી શન્ટની જરૂર ન પડે."),
    ["etv_failure", "permanent_shunt", "bleeding", "hypothalamic", "double_vision", "memory", "infection", "csf_leak", "seizures", "resurgery", "death"] + G,
    ("Build-up of fluid in a baby's brain (infant hydrocephalus)", "बच्चे के दिमाग में पानी भरना (इन्फ़ेंट हाइड्रोसेफलस)", "बाळाच्या मेंदूत पाणी साचणे (इन्फंट हायड्रोसेफलस)",
     "બાળકના મગજમાં પાણી ભરાવું (ઇન્ફન્ટ હાઇડ્રોસેફાલસ)"), ["hydrocephalus", "development", "vision", "death"], ["Explain the chance that a shunt will still be needed later."], ["ETV/CPC", "choroid plexus"])

# ======================= CRITICAL CARE & BEDSIDE =======================
add("perc-tracheostomy", "critical", "Percutaneous dilatational tracheostomy", ["secure_airway"],
    pl("At the bedside, a needle and widening tubes are passed through the front of the neck into the windpipe, and a breathing tube is placed, usually with a camera view from inside the airway.",
       "बिस्तर पर ही गर्दन के आगे से सुई और चौड़ा करने वाली नलियों से साँस की नली में रास्ता बनाकर साँस की ट्यूब डाली जाती है, आमतौर पर साँस की नली के अंदर कैमरे से देखते हुए।",
       "खाटेवरच मानेच्या पुढच्या भागातून सुई व रुंद करणाऱ्या नळ्यांनी श्वासनलिकेत मार्ग करून श्वासाची नळी घातली जाते, साधारणपणे श्वासनलिकेच्या आत कॅमेऱ्याने पाहत.",
       "પથારી પર જ ગરદનના આગળના ભાગમાંથી સોય અને પહોળી કરતી નળીઓથી શ્વાસનળીમાં રસ્તો બનાવી શ્વાસની ટ્યુબ મૂકાય છે, સામાન્ય રીતે શ્વાસનળીની અંદર કેમેરાથી જોતાં."),
    ["local_bleeding", "low_oxygen", "difficult_airway", "trachea_injury", "oesophagus", "pneumothorax", "surgical_emphysema", "tube_displacement", "convert_open", "tracheal_stenosis", "infection", "death"],
    ("Need for long-term breathing support or airway protection (prolonged mechanical ventilation)", "लंबे समय तक साँस की मशीन या साँस की नली की सुरक्षा की ज़रूरत (प्रोलॉन्ग्ड मैकेनिकल वेंटिलेशन)",
     "दीर्घकाळ श्वासयंत्र किंवा श्वासमार्गाच्या संरक्षणाची गरज (प्रोलॉन्ग्ड मेकॅनिकल व्हेंटिलेशन)", "લાંબા સમય સુધી શ્વાસ મશીન કે શ્વાસનળીના રક્ષણની જરૂર (પ્રોલોન્ગ્ડ મિકેનિકલ વેન્ટિલેશન)"),
    ["airway", "breathing", "aspiration", "death"], ["Not suitable for everyone (difficult neck anatomy, unstable spine, high oxygen needs); the open method may be chosen instead."], ["PDT", "percutaneous tracheostomy"])

add("evd-removal", "critical", "External ventricular drain (EVD) removal or bedside revision", ["remove_drain"],
    pl("The drain from the brain is taken out (or moved or replaced) once it is no longer needed, and the skin is stitched to stop fluid leaking.",
       "दिमाग की नली (ड्रेन) की ज़रूरत न रहने पर उसे निकाला जाता है (या सही जगह या बदला जाता है), और पानी न रिसे इसलिए त्वचा पर टाँका लगाया जाता है।",
       "मेंदूतील नळीची (ड्रेन) गरज न राहिल्यावर ती काढली जाते (किंवा योग्य जागी किंवा बदलली जाते), आणि पाणी गळू नये म्हणून त्वचेला टाका घातला जातो.",
       "મગજની નળી (ડ્રેન)ની જરૂર ન રહે ત્યારે તેને કાઢવામાં આવે છે (કે યોગ્ય જગ્યાએ કે બદલાય છે), અને પાણી ન ઝરે તે માટે ચામડી પર ટાંકો મૂકાય છે."),
    ["csf_leak", "hydrocephalus", "bleeding", "infection", "meningitis", "catheter_fracture", "failed_procedure"],
    ("Brain drain that is no longer needed, or has blocked or moved (external ventricular drain in place)", "दिमाग की नली जिसकी अब ज़रूरत नहीं, या जो बंद हो गई या खिसक गई (EVD)",
     "मेंदूतील नळी जिची आता गरज नाही, किंवा जी बंद पडली किंवा सरकली (EVD)", "મગજની નળી જેની હવે જરૂર નથી, કે જે બંધ થઈ ગઈ કે ખસી ગઈ (EVD)"),
    ["infection", "hydrocephalus", "coma"], ["Watch for a rise in pressure and for fluid leak from the site after removal."], ["EVD removal", "EVD revision", "drain removal"])

add("pbto2", "critical", "Brain tissue oxygen (PbtO2) monitor placement", ["monitor_oxygen", "monitor_icp"],
    pl("Through a small hole in the skull, a thin probe is placed into the brain tissue to measure its oxygen level (often with a pressure probe) during intensive care.",
       "खोपड़ी के छोटे छेद से पतली प्रोब दिमाग के ऊतक में डाली जाती है, ताकि गहन चिकित्सा के दौरान उसमें ऑक्सीजन का स्तर मापा जा सके (अक्सर दबाव मापने वाली प्रोब के साथ)।",
       "कवटीच्या लहान छिद्रातून पातळ प्रोब मेंदूच्या ऊतीत घातली जाते, म्हणजे अतिदक्षता उपचारांदरम्यान तिथली ऑक्सिजनची पातळी मोजता येईल (अनेकदा दाब मोजणाऱ्या प्रोबसोबत).",
       "ખોપરીના નાના કાણામાંથી પાતળી પ્રોબ મગજની પેશીમાં મૂકાય છે, જેથી સઘન સારવાર દરમિયાન તેમાં ઓક્સિજનનું પ્રમાણ માપી શકાય (ઘણી વાર દબાણ માપતી પ્રોબ સાથે)."),
    ["probe_malfunction", "bleeding", "infection", "catheter_displacement", "failed_procedure"],
    ("Severe brain injury needing oxygen and pressure monitoring (severe traumatic brain injury / subarachnoid haemorrhage)", "गंभीर दिमागी चोट जिसमें ऑक्सीजन और दबाव मापना ज़रूरी है",
     "मेंदूला गंभीर इजा, ज्यात ऑक्सिजन व दाब मोजणे आवश्यक आहे", "મગજની ગંભીર ઈજા જેમાં ઓક્સિજન અને દબાણ માપવું જરૂરી છે"), ["monitoring", "coma", "death"], None, ["PbtO2", "Licox", "brain oxygen"])

# ======================= DIAGNOSTIC & INTERVENTIONAL NEUROLOGY =======================
add("eeg", "neurology", "EEG and continuous video-EEG monitoring", ["record_brain"],
    pl("Small metal discs (electrodes) are fixed to the scalp with paste or glue to record the brain's electrical activity; for video-EEG this continues for days with a camera, sometimes with medicines reduced.",
       "सिर की त्वचा पर पेस्ट या गोंद से छोटी धातु की डिस्क (इलेक्ट्रोड) लगाकर दिमाग की विद्युत गतिविधि रिकॉर्ड की जाती है; वीडियो-EEG में यह कैमरे के साथ कई दिनों तक चलता है, कभी-कभी दवाएँ कम करके।",
       "डोक्याच्या त्वचेवर पेस्ट किंवा गोंदाने लहान धातूच्या चकत्या (इलेक्ट्रोड) लावून मेंदूची विद्युत क्रिया नोंदवली जाते; व्हिडिओ-EEG मध्ये हे कॅमेऱ्यासह अनेक दिवस चालते, कधी औषधे कमी करून.",
       "માથાની ચામડી પર પેસ્ટ કે ગુંદરથી નાની ધાતુની ચકતીઓ (ઇલેક્ટ્રોડ) લગાવી મગજની વિદ્યુત પ્રવૃત્તિ નોંધાય છે; વીડિયો-EEGમાં આ કેમેરા સાથે ઘણા દિવસ ચાલે છે, ક્યારેક દવાઓ ઘટાડીને."),
    ["electrode_skin", "provoked_seizure", "seizure_injury", "failed_procedure"],
    ("Fits or unexplained episodes needing assessment (suspected epilepsy / paroxysmal events)", "दौरे या बिना कारण के दौरे जैसे प्रकरण जिनकी जाँच ज़रूरी है (संदिग्ध मिर्गी)",
     "झटके किंवा कारण न कळणारे प्रसंग ज्यांची तपासणी आवश्यक आहे (संशयित फिट)", "આંચકી કે કારણ વગરના પ્રસંગો જેની તપાસ જરૂરી છે (શંકાસ્પદ વાઈ)"),
    ["diagnosis", "seizures"], ["For video-EEG with medicine reduction: explain fall precautions, rescue medicines and that a staff member will watch."], ["EEG", "video EEG", "VEEG", "LTM"])

add("emg-ncs", "neurology", "Electromyography (EMG) and nerve conduction studies (NCS)", ["test_nerves"],
    pl("Small electrical pulses are given over the nerves through the skin, and a fine needle is placed into some muscles to record their activity.",
       "त्वचा के ऊपर से नसों पर हल्की विद्युत तरंगें दी जाती हैं, और कुछ मांसपेशियों में बारीक सुई डालकर उनकी गतिविधि रिकॉर्ड की जाती है।",
       "त्वचेवरून नसांवर सौम्य विद्युत तरंग दिले जातात, आणि काही स्नायूंमध्ये बारीक सुई घालून त्यांची क्रिया नोंदवली जाते.",
       "ચામડી ઉપરથી નસો પર હળવાં વિદ્યુત તરંગો અપાય છે, અને કેટલાક સ્નાયુઓમાં બારીક સોય નાખી તેમની પ્રવૃત્તિ નોંધાય છે."),
    ["discomfort", "local_bleeding", "needle_infection", "pneumothorax", "failed_procedure"],
    ("Weakness, numbness or tingling needing nerve and muscle testing (suspected neuropathy, radiculopathy or myopathy)", "कमज़ोरी, सुन्नपन या झनझनाहट जिसके लिए नस और मांसपेशी की जाँच ज़रूरी है (न्यूरोपैथी / मायोपैथी का शक)",
     "अशक्तपणा, बधिरपणा किंवा मुंग्या ज्यासाठी नस व स्नायूंची तपासणी आवश्यक आहे (न्यूरोपॅथी / मायोपॅथीचा संशय)", "નબળાઈ, ખાલી ચડવી કે ઝણઝણાટી જેના માટે નસ અને સ્નાયુની તપાસ જરૂરી છે (ન્યુરોપથી / માયોપથીનો શક)"),
    ["diagnosis"], ["Tell the doctor about blood thinners, a pacemaker or a bleeding disorder before the test."], ["EMG", "NCS", "nerve conduction"])

add("psg", "neurology", "Polysomnography (overnight sleep study)", ["study_sleep"],
    pl("Sensors are fixed to the head, face, chest and finger to record breathing, oxygen, heart rhythm and brain activity while the patient sleeps overnight.",
       "रात भर नींद के दौरान साँस, ऑक्सीजन, दिल की धड़कन और दिमाग की गतिविधि रिकॉर्ड करने के लिए सिर, चेहरे, छाती और उँगली पर सेंसर लगाए जाते हैं।",
       "रात्रभर झोपेत श्वास, ऑक्सिजन, हृदयाचे ठोके व मेंदूची क्रिया नोंदवण्यासाठी डोके, चेहरा, छाती व बोटावर सेन्सर लावले जातात.",
       "આખી રાત ઊંઘ દરમિયાન શ્વાસ, ઓક્સિજન, હૃદયના ધબકારા અને મગજની પ્રવૃત્તિ નોંધવા માથા, ચહેરા, છાતી અને આંગળી પર સેન્સર લગાવાય છે."),
    ["electrode_skin", "sleep_lab", "failed_procedure"],
    ("Suspected sleep disorder (e.g. sleep apnoea, narcolepsy, abnormal movements in sleep)", "नींद की बीमारी का शक (जैसे स्लीप एपनिया, नार्कोलेप्सी)", "झोपेच्या आजाराचा संशय (उदा. स्लीप ॲप्निया, नार्कोलेप्सी)",
     "ઊંઘની બીમારીનો શક (જેમ કે સ્લીપ એપ્નિયા, નાર્કોલેપ્સી)"), ["diagnosis", "breathing"], None, ["PSG", "sleep study", "polysomnography"])

add("botox", "neurology", "Botulinum toxin injection (dystonia, spasticity, hemifacial spasm or chronic migraine)", ["relax_muscles"],
    pl("Small doses of botulinum toxin are injected with a fine needle into the overactive muscles (sometimes guided by EMG or ultrasound); the effect starts in days and lasts about three months.",
       "बारीक सुई से ज़्यादा सक्रिय मांसपेशियों में बोटुलिनम टॉक्सिन की छोटी खुराकें डाली जाती हैं (कभी EMG या अल्ट्रासाउंड की मदद से); असर कुछ दिनों में शुरू होकर लगभग तीन महीने रहता है।",
       "बारीक सुईने जास्त सक्रिय स्नायूंमध्ये बोटुलिनम टॉक्सिनच्या लहान मात्रा दिल्या जातात (कधी EMG किंवा अल्ट्रासाउंडच्या मदतीने); परिणाम काही दिवसांत सुरू होऊन साधारण तीन महिने टिकतो.",
       "બારીક સોયથી વધુ સક્રિય સ્નાયુઓમાં બોટ્યુલિનમ ટોક્સિનની નાની માત્રા અપાય છે (ક્યારેક EMG કે અલ્ટ્રાસાઉન્ડની મદદથી); અસર થોડા દિવસમાં શરૂ થઈ લગભગ ત્રણ મહિના રહે છે."),
    ["excess_weakness", "ptosis", "dysphagia", "flu_like", "local_bleeding", "toxin_spread", "waning_effect", "not_cured"],
    ("Overactive muscles or chronic migraine (dystonia / spasticity / hemifacial spasm / chronic migraine)", "ज़्यादा सक्रिय मांसपेशियाँ या पुराना माइग्रेन (डिस्टोनिया / स्पास्टिसिटी / हेमीफ़ेशियल स्पाज़्म / क्रॉनिक माइग्रेन)",
     "जास्त सक्रिय स्नायू किंवा जुनाट मायग्रेन (डिस्टोनिया / स्पॅस्टिसिटी / हेमिफेशियल स्पॅझम / क्रॉनिक मायग्रेन)", "વધુ સક્રિય સ્નાયુઓ કે જૂનો માઇગ્રેન (ડિસ્ટોનિયા / સ્પાસ્ટિસિટી / હેમિફેશિયલ સ્પાઝમ / ક્રોનિક માઇગ્રેન)"),
    ["symptoms", "pain"], ["Avoid in pregnancy, breastfeeding and myasthenia gravis; ask about aminoglycoside antibiotics."], ["Botox", "botulinum", "dystonia", "migraine injection"])

add("doppler", "neurology", "Carotid Doppler and transcranial Doppler (TCD) ultrasound", ["assess_vessels"],
    pl("A small probe with gel is moved over the neck and the sides of the head to measure blood flow in the arteries using sound waves; there is no needle and no radiation.",
       "जेल के साथ छोटी प्रोब गर्दन और सिर के किनारों पर घुमाकर ध्वनि तरंगों से धमनियों में खून का बहाव मापा जाता है; इसमें न सुई है, न रेडिएशन।",
       "जेल लावून लहान प्रोब मानेवर व डोक्याच्या बाजूंवर फिरवून ध्वनिलहरींनी धमन्यांमधील रक्तप्रवाह मोजला जातो; यात सुई नाही आणि किरणोत्सर्ग नाही.",
       "જેલ સાથે નાની પ્રોબ ગરદન અને માથાની બાજુઓ પર ફેરવી ધ્વનિ તરંગોથી ધમનીઓમાં લોહીનો પ્રવાહ મપાય છે; તેમાં સોય કે રેડિયેશન નથી."),
    ["minimal_risk", "poor_window"],
    ("Narrowing of the neck or brain arteries, or vessel spasm after a brain bleed (carotid stenosis / vasospasm)", "गर्दन या दिमाग की धमनियों का सँकरा होना, या दिमाग में खून बहने के बाद नसों का सिकुड़ना (कैरोटिड स्टेनोसिस / वैसोस्पाज़्म)",
     "मान किंवा मेंदूतील धमन्या अरुंद होणे, किंवा मेंदूत रक्तस्रावानंतर रक्तवाहिन्या आकुंचणे (कॅरोटिड स्टेनोसिस / व्हॅसोस्पॅझम)", "ગરદન કે મગજની ધમનીઓ સાંકડી થવી, કે મગજમાં રક્તસ્રાવ પછી નસો સંકોચાવી (કેરોટિડ સ્ટેનોસિસ / વેસોસ્પાઝમ)"),
    ["diagnosis", "stroke"], None, ["Doppler", "TCD", "carotid ultrasound", "transcranial"])

# ======================= INFECTION (v0.42) =======================
add("abscess-drainage", "trauma", "Drainage of a brain abscess or subdural empyema (burr hole aspiration or craniotomy)", ["clear_infection", "identify_germ", "lower_icp"],
    pl("A small hole or a larger opening is made in the skull, and the pus in or over the brain is taken out with a needle or washed out. The pus is sent to the laboratory to find the germ.",
       "खोपड़ी में छोटा छेद या बड़ा रास्ता बनाकर मस्तिष्क के अंदर या ऊपर जमा मवाद सुई से निकाला जाता है या धोकर साफ़ किया जाता है। कीटाणु की पहचान के लिए मवाद प्रयोगशाला भेजा जाता है।",
       "कवटीला लहान छिद्र किंवा मोठी जागा उघडून मेंदूच्या आत किंवा वर साचलेला पू सुईने काढला जातो किंवा धुऊन स्वच्छ केला जातो. जंतू ओळखण्यासाठी पू प्रयोगशाळेत पाठवला जातो.",
       "ખોપરીમાં નાનું કાણું કે મોટો ભાગ ખોલીને મગજની અંદર કે ઉપર જમા થયેલું પરુ સોયથી કાઢવામાં આવે છે કે ધોઈને સાફ કરવામાં આવે છે. જંતુ ઓળખવા પરુ લેબોરેટરીમાં મોકલાય છે."),
    ["infection_persists", "long_antibiotics", "bleeding", "neurodeficit", "seizures", "meningitis", "hydrocephalus", "stroke", "resurgery", "death"] + G,
    ("Pus collected in or over the brain (brain abscess / subdural empyema)", "मस्तिष्क के अंदर या ऊपर मवाद जमा होना (ब्रेन एब्सेस / सबड्यूरल एम्पायमा)", "मेंदूच्या आत किंवा वर पू साचणे (ब्रेन ॲब्सेस / सबड्युरल एम्पायमा)",
     "મગજની અંદર કે ઉપર પરુ જમા થવું (બ્રેઇન એબ્સેસ / સબડ્યુરલ એમ્પાયમા)"),
    ["worse", "coma", "herniation", "seizures", "disability", "death"],
    ["Say that more than one aspiration may be needed, and that scans will be repeated for weeks.", "Name the likely source (ear, sinus, teeth, heart) and explain if it also needs treatment."],
    ["brain abscess", "empyema", "abscess aspiration", "pus"])

add("infected-flap-washout", "trauma", "Washout of an infected head wound, with removal of an infected bone flap", ["clear_infection", "identify_germ"],
    pl("The old wound is opened again, the pus and dead tissue are removed, and the area is washed. If the bone or a plate is infected, it is taken out and replaced months later, once the infection has cleared.",
       "पुराना घाव फिर से खोलकर मवाद और मरा हुआ ऊतक निकाला जाता है और जगह को धोया जाता है। अगर हड्डी या प्लेट में संक्रमण है, तो उसे निकाल दिया जाता है और संक्रमण ठीक होने के कुछ महीनों बाद फिर लगाया जाता है।",
       "जुनी जखम पुन्हा उघडून पू व मृत ऊती काढल्या जातात आणि जागा धुतली जाते. हाड किंवा प्लेटला संसर्ग झाला असेल तर ते काढले जाते व संसर्ग बरा झाल्यावर काही महिन्यांनी पुन्हा बसवले जाते.",
       "જૂનો ઘા ફરી ખોલીને પરુ અને મૃત પેશી કાઢવામાં આવે છે અને જગ્યા ધોવાય છે. હાડકા કે પ્લેટમાં ચેપ હોય તો તે કાઢી નાખવામાં આવે છે અને ચેપ મટ્યાના થોડા મહિના પછી ફરી બેસાડાય છે."),
    ["infection_persists", "long_antibiotics", "no_skull_months", "bleeding", "csf_leak", "meningitis", "neurodeficit", "seizures", "wound_dehiscence", "resurgery", "death"] + G,
    ("Infection of the wound or bone after a head operation (surgical site infection / infected bone flap)", "सिर के ऑपरेशन के बाद घाव या हड्डी में संक्रमण (सर्जिकल साइट इन्फ़ेक्शन / इन्फ़ेक्टेड बोन फ़्लैप)", "डोक्याच्या शस्त्रक्रियेनंतर जखमेत किंवा हाडात संसर्ग (सर्जिकल साइट इन्फेक्शन / इन्फेक्टेड बोन फ्लॅप)",
     "માથાના ઓપરેશન પછી ઘા કે હાડકામાં ચેપ (સર્જિકલ સાઇટ ઇન્ફેક્શન / ઇન્ફેક્ટેડ બોન ફ્લેપ)"),
    ["worse", "seizures", "disability", "death"],
    ["Say plainly that this is an infection after the earlier operation. Tell the family before they ask.", "Record that the bone may be discarded, and that the later skull repair will need a separate consent."],
    ["bone flap infection", "osteomyelitis", "wound washout", "debridement", "SSI"])

add("spinal-infection-surgery", "spine", "Surgery for spinal infection (drainage, decompression and fixation)", ["clear_infection", "identify_germ", "decompress_neural", "stabilise"],
    pl("Through a cut in the back, or through the front or side, the pus and infected bone are removed to free the spinal cord and nerves. Screws and rods, or a cage, are placed if the spine is weak.",
       "पीठ से, या आगे या बगल से चीरा लगाकर मवाद और संक्रमित हड्डी निकाली जाती है ताकि मेरुरज्जु और नसें मुक्त हों। रीढ़ कमज़ोर हो तो स्क्रू और रॉड या केज लगाया जाता है।",
       "पाठीतून, किंवा पुढून वा बाजूने छेद घेऊन पू व संसर्ग झालेले हाड काढले जाते, जेणेकरून मज्जारज्जू व नसा मोकळ्या होतील. मणका कमकुवत असल्यास स्क्रू व रॉड किंवा केज बसवला जातो.",
       "પીઠમાંથી, કે આગળથી કે બાજુથી ચીરો મૂકી પરુ અને ચેપ લાગેલું હાડકું કાઢવામાં આવે છે જેથી કરોડરજ્જુ અને ચેતાઓ મુક્ત થાય. કરોડ નબળી હોય તો સ્ક્રૂ અને રોડ કે કેજ મૂકાય છે."),
    ["infection_persists", "long_antibiotics", "existing_deficit", "paraplegia", "bowel_bladder", "dural_tear", "screw_misplacement", "implant_failure", "hardware_infection", "nonunion", "persistent_pain", "bleeding", "resurgery", "death"] + G,
    ("Infection of the spine with pus or bone damage pressing on the nerves (spinal tuberculosis / discitis / epidural abscess)", "रीढ़ का संक्रमण, जिसमें मवाद या हड्डी के नुकसान से नसों पर दबाव है (स्पाइनल टीबी / डिस्काइटिस / एपिड्यूरल एब्सेस)",
     "मणक्याचा संसर्ग, ज्यात पू किंवा हाडाच्या नुकसानीमुळे नसांवर दाब आहे (स्पायनल टीबी / डिस्कायटिस / एपिड्युरल ॲब्सेस)", "કરોડનો ચેપ, જેમાં પરુ કે હાડકાના નુકસાનથી ચેતાઓ પર દબાણ છે (સ્પાઇનલ ટીબી / ડિસ્કાઇટિસ / એપિડ્યુરલ એબ્સેસ)"),
    ["paralysis", "worse", "pain", "disability", "death"],
    ["Say how long the medicine will go on: usually 6 weeks for bacterial infection, and about 12 months for tuberculosis.", "Weakness that is already complete may not recover. Record the power in both legs before surgery."],
    ["Pott's spine", "spinal TB", "epidural abscess", "discitis", "spondylodiscitis"])
