# -*- coding: utf-8 -*-
"""Consent complication lexicon.

One entry per complication, shared by every procedure so the same risk is worded the same way everywhere.
Each entry: id -> dict(en, hi, mr, gu, src, general)
  src      languages whose wording was taken from the department's consent drafts (spelling corrected).
           Every other non-English string was drafted for the app and is shown as "needs review".
  general  True for risks common to most neurosurgical operations (listed after the specific risks).
Adding a language: add its code to languages.py and a string here; missing strings fall back to English
and are reported by the build (they are never machine-filled at runtime).
"""

T = {}


def t(id, en, hi, mr, gu, src="", general=False):
    assert id not in T, id
    T[id] = dict(en=en, hi=hi, mr=mr, gu=gu, src=[s for s in src.split(",") if s], general=general)


# ---------------- general (most operations) ----------------
t("bleeding", "Bleeding (haemorrhage), which may need a return to the operating theatre",
  "रक्तस्राव (ज़रूरत पड़ने पर दोबारा ऑपरेशन)", "रक्तस्राव (गरज पडल्यास पुन्हा ऑपरेशन)", "રક્તસ્રાવ (જરૂર પડે તો ફરીથી ઓપરેશન)",
  "hi,mr", True)
t("no_improvement", "No improvement in the current neurological condition",
  "अभी की स्थिति में कोई सुधार न होना", "सध्याच्या स्थितीमध्ये काहीही सुधारणा न होणे", "હાલની સ્થિતિમાં કોઈ સુધારો ન થવો", "hi,mr", True)
t("deterioration", "The condition may continue to worsen despite surgery",
  "ऑपरेशन के बाद भी स्थिति बिगड़ते रहना", "शस्त्रक्रियेनंतरही स्थिती खालावत जाणे", "ઓપરેશન પછી પણ સ્થિતિ બગડતી રહેવી", "", True)
t("infection", "Infection, which may need antibiotics or further surgery",
  "संक्रमण (एंटीबायोटिक या दोबारा ऑपरेशन की ज़रूरत)", "संक्रमण / जंतुसंसर्ग (अँटिबायोटिक किंवा पुन्हा ऑपरेशनची गरज)", "ચેપ (એન્ટિબાયોટિક અથવા ફરીથી ઓપરેશનની જરૂર)", "hi,mr", True)
t("wound_dehiscence", "Wound breakdown (wound opening up)",
  "घाव का खुल जाना", "जखम उघडणे / दुभंगणे", "ઘા ખૂલી જવો", "hi,mr", True)
t("resurgery", "Need for another operation",
  "पुनः ऑपरेशन की ज़रूरत", "पुन्हा शस्त्रक्रियेची गरज", "ફરીથી ઓપરેશનની જરૂર", "hi,mr", True)
t("icu", "Prolonged need for intensive (critical) care",
  "लंबे समय तक आईसीयू (क्रिटिकल केयर) की ज़रूरत पड़ना", "अतिदक्षता विभागाची (ICU) दीर्घकाळ गरज पडणे", "લાંબા સમય સુધી ICU (સઘન સારવાર)ની જરૂર પડવી", "hi,mr", True)
t("ventilator", "Prolonged need for a breathing machine (ventilator)",
  "लंबे समय तक कृत्रिम श्वास (वेंटिलेटर) की ज़रूरत पड़ना", "कृत्रिम श्वासोच्छ्वासाची (व्हेंटिलेटर) दीर्घकाळ गरज पडणे", "લાંબા સમય સુધી કૃત્રિમ શ્વાસ (વેન્ટિલેટર)ની જરૂર પડવી", "hi,mr", True)
t("rehab", "Prolonged need for rehabilitation (physiotherapy)",
  "लंबे समय तक न्यूरो-पुनर्वास (फिज़ियोथेरेपी) की ज़रूरत पड़ना", "न्यूरो-पुनर्वसनाची (फिजिओथेरपी) दीर्घकाळ गरज पडणे", "લાંબા સમય સુધી પુનર્વસન (ફિઝિયોથેરાપી)ની જરૂર પડવી", "hi,mr", True)
t("anaesthesia", "Risks related to anaesthesia (explained separately by the anaesthetist)",
  "एनेस्थीसिया (बेहोशी) से जुड़े जोखिम", "भुलीशी संबंधित धोके", "એનેસ્થેસિયા (બેહોશી) સંબંધિત જોખમ", "mr", True)
t("position", "Risks related to the position on the operating table (pressure areas, nerves, eyes)",
  "ऑपरेशन के दौरान शरीर की स्थिति (पोज़िशन) से जुड़े जोखिम", "शस्त्रक्रियेदरम्यानच्या शरीराच्या स्थितीशी संबंधित धोके", "ઓપરેશન દરમિયાન શરીરની સ્થિતિ (પોઝિશન) સંબંધિત જોખમ", "mr", True)
t("heart_attack", "Heart attack due to the strain of surgery",
  "ऑपरेशन के तनाव से दिल का दौरा", "शस्त्रक्रियेच्या ताणामुळे हृदयविकाराचा झटका", "ઓપરેશનના તાણથી હાર્ટ એટેક", "", True)
t("dvt", "Blood clot in the leg veins (DVT), which can travel to the lungs",
  "पैर की नसों में खून का थक्का (DVT), जो फेफड़ों तक जा सकता है", "पायाच्या शिरांमध्ये रक्ताची गुठळी (DVT), जी फुफ्फुसांपर्यंत जाऊ शकते", "પગની નસોમાં લોહીનો ગઠ્ઠો (DVT), જે ફેફસાં સુધી જઈ શકે", "", True)
t("chest", "Chest infection or partial collapse of the lung",
  "छाती में संक्रमण या फेफड़े का कुछ भाग बैठ जाना", "छातीत संसर्ग किंवा फुफ्फुसाचा काही भाग बसणे", "છાતીમાં ચેપ અથવા ફેફસાંનો થોડો ભાગ બેસી જવો", "", True)
t("death", "Risk to life",
  "जान का खतरा", "जीवाला धोका", "જીવનું જોખમ", "", True)

# ---------------- brain: general cranial ----------------
t("neurodeficit", "New neurological deficit (weakness, numbness, speech or vision problems), temporary or permanent",
  "नई तंत्रिका संबंधी कमी (कमज़ोरी, सुन्नपन, बोलने या देखने में तकलीफ), अस्थायी या स्थायी",
  "मेंदू/मज्जातंतूंच्या कार्यात नवीन कमतरता (कमजोरी, बधिरपणा, बोलण्यात किंवा दिसण्यात त्रास), तात्पुरती किंवा कायमची",
  "નવી ચેતાતંત્ર સંબંધિત ખામી (નબળાઈ, ખાલી ચડવી, બોલવામાં કે જોવામાં તકલીફ), કામચલાઉ કે કાયમી")
t("sensory_deficit", "Loss of sensation (numbness)",
  "संवेदना में कमी (सुन्नपन)", "संवेदना कमी होणे (बधिरपणा)", "સંવેદના ઘટવી (ખાલી ચડવી)", "hi,mr")
t("weakness", "Weakness", "कमज़ोरी", "कमजोरी / अशक्तपणा", "નબળાઈ", "hi,mr")
t("paralysis", "Paralysis", "लकवा (पक्षाघात)", "अर्धांगवायू / पक्षाघात", "લકવો", "mr")
t("stroke", "Stroke or stroke-like weakness of the face, arm or leg",
  "स्ट्रोक या चेहरे, हाथ या पैर में स्ट्रोक जैसी कमज़ोरी", "पक्षाघात (स्ट्रोक) किंवा चेहरा, हात किंवा पाय कमजोर होणे", "સ્ટ્રોક અથવા ચહેરો, હાથ કે પગમાં સ્ટ્રોક જેવી નબળાઈ")
t("brain_injury", "Injury to the brain, important nerves or blood vessels",
  "मस्तिष्क, महत्वपूर्ण नसों या रक्त वाहिकाओं को चोट", "मेंदू, महत्त्वाच्या नसा किंवा रक्तवाहिन्यांना इजा", "મગજ, મહત્વની ચેતાઓ કે રક્તવાહિનીઓને ઈજા")
t("collection", "Collection of blood or fluid over or under the brain covering (extradural / subdural)",
  "मस्तिष्क की झिल्ली के ऊपर या नीचे खून या पानी जमा होना (एक्स्ट्राड्यूरल / सबड्यूरल)",
  "मेंदूच्या आवरणाच्या वर किंवा खाली रक्त किंवा पाणी जमा होणे (एक्स्ट्राड्युरल / सबड्युरल)",
  "મગજના આવરણની ઉપર કે નીચે લોહી અથવા પ્રવાહી ભેગું થવું (એક્સ્ટ્રાડ્યુરલ / સબડ્યુરલ)")
t("recollection", "The blood clot or fluid collecting again",
  "खून या पानी का फिर से जमा होना", "रक्त किंवा पाणी पुन्हा जमा होणे", "લોહી કે પ્રવાહી ફરીથી ભેગું થવું")
t("csf_leak", "Leak of brain/spinal fluid (CSF leak)",
  "मस्तिष्क-मेरु द्रव का रिसाव (CSF लीक)", "मस्तिष्क-मेरुद्रव गळणे (CSF लीक)", "મગજ-કરોડરજ્જુના પ્રવાહીનું લીક થવું (CSF લીક)", "hi,mr")
t("meningitis", "Meningitis (infection of the brain coverings)",
  "मस्तिष्कावरण शोथ (मेनिन्जाइटिस)", "मेंदूच्या आवरणाला संसर्ग (मेनिंजायटिस)", "મગજના આવરણમાં ચેપ (મેનિન્જાઇટિસ)", "hi")
t("aseptic_meningitis", "Aseptic (non-infective) meningitis",
  "बिना संक्रमण के मस्तिष्कावरण की सूजन (एसेप्टिक मेनिन्जाइटिस)", "जंतुसंसर्ग नसलेली मेंदूच्या आवरणाची सूज (ॲसेप्टिक मेनिंजायटिस)", "ચેપ વગરનો મગજના આવરણનો સોજો (એસેપ્ટિક મેનિન્જાઇટિસ)")
t("seizures", "Seizures (fits), which may need medicines, temporarily or permanently",
  "मिर्गी के दौरे / झटके आना (दवा की ज़रूरत)", "झटके (फिट्स) येणे (औषधांची गरज)", "ખેંચ / આંચકી આવવી (દવાની જરૂર)", "hi,mr")
t("hydrocephalus", "Build-up of fluid in the brain (hydrocephalus), which may need a drain or shunt",
  "मस्तिष्क में पानी जमा होना (हाइड्रोसेफलस), जिसके लिए ड्रेन या शंट लगाना पड़ सकता है",
  "मेंदूत पाणी साठणे (हायड्रोसेफलस), ज्यासाठी ड्रेन किंवा शंट लागू शकतो",
  "મગજમાં પાણી ભરાવું (હાઇડ્રોસેફાલસ), જેના માટે ડ્રેન કે શન્ટ મૂકવો પડી શકે")
t("memory", "Memory problems or confusion, temporary or permanent",
  "याददाश्त में कमी या भ्रम, अस्थायी या स्थायी", "स्मरणशक्ती कमी होणे किंवा गोंधळ, तात्पुरता किंवा कायमचा", "યાદશક્તિમાં ઘટાડો કે મૂંઝવણ, કામચલાઉ કે કાયમી")
t("low_sodium", "Low blood sodium (salt), which may need intensive care",
  "खून में सोडियम (नमक) कम होना, जिसके लिए आईसीयू की ज़रूरत पड़ सकती है", "रक्तातील सोडियम (मीठ) कमी होणे, ज्यासाठी अतिदक्षता विभागाची गरज पडू शकते", "લોહીમાં સોડિયમ (મીઠું) ઘટવું, જેના માટે ICUની જરૂર પડી શકે")
t("skull_deformity", "Skull deformity or poor cosmetic result",
  "खोपड़ी का आकार बिगड़ना या दिखावट ठीक न होना", "कवटीचा आकार बिघडणे किंवा दिसण्यात फरक", "ખોપરીનો આકાર બગડવો અથવા દેખાવ બરાબર ન થવો")
t("wound_sensation", "Numbness, tingling or pain around the wound",
  "घाव के आसपास सुन्नपन, झुनझुनी या दर्द", "जखमेभोवती बधिरपणा, मुंग्या येणे किंवा वेदना", "ઘા આસપાસ ખાલી ચડવી, ઝણઝણાટી કે દુખાવો")
t("vision", "Visual disturbance or loss of vision, temporary or permanent",
  "दृष्टि में गड़बड़ी या दृष्टि जाना, अस्थायी या स्थायी", "दृष्टीत बिघाड किंवा दृष्टी जाणे, तात्पुरते किंवा कायमचे", "દ્રષ્ટિમાં તકલીફ અથવા દ્રષ્ટિ જવી, કામચલાઉ કે કાયમી")
t("coma", "Coma", "कोमा (लंबी बेहोशी)", "कोमा (दीर्घ बेशुद्धावस्था)", "કોમા (લાંબી બેભાન અવસ્થા)")
t("abscess", "Brain abscess (pus collection), which may need long antibiotics or drainage",
  "मस्तिष्क में मवाद (एब्सेस), जिसके लिए लंबी एंटीबायोटिक या ऑपरेशन की ज़रूरत", "मेंदूत पू होणे (ॲबसेस), ज्यासाठी दीर्घकाळ अँटिबायोटिक किंवा ऑपरेशनची गरज", "મગજમાં પરુ (એબ્સેસ), જેના માટે લાંબી એન્ટિબાયોટિક અથવા ઓપરેશનની જરૂર")
t("respiratory_failure", "Breathing failure", "सांस लेने में विफलता", "श्वसनक्रिया बिघडणे / श्वास घेता न येणे", "શ્વાસ લેવામાં નિષ્ફળતા")
t("implant_failure", "Implant failure", "इम्प्लांट का असफल होना", "इम्प्लांट अपयशी होणे", "ઇમ્પ્લાન્ટ નિષ્ફળ જવું", "hi,mr")
t("implant_displacement", "Implant displacement", "इम्प्लांट का खिसक जाना", "इम्प्लांट निखळणे / सरकणे", "ઇમ્પ્લાન્ટ ખસી જવું", "hi,mr")
t("recurrence", "The disease or problem coming back (recurrence)",
  "बीमारी का फिर से होना", "आजार पुन्हा उद्भवणे", "બીમારી ફરીથી થવી", "mr")
t("not_cured", "The problem may not be cured and may need further treatment",
  "समस्या पूरी तरह ठीक न होना, आगे इलाज की ज़रूरत", "त्रास पूर्ण बरा न होणे, पुढील उपचारांची गरज", "તકલીફ પૂરી રીતે ન મટવી, આગળ સારવારની જરૂર")

# ---------------- tumour / biopsy ----------------
t("subtotal", "Only part of the tumour may be removed (subtotal removal)",
  "गांठ का केवल कुछ भाग ही निकल पाना", "गाठीचे अर्धवट छेदन होणे", "ગાંઠનો માત્ર થોડો ભાગ જ કાઢી શકાય", "mr")
t("further_treatment", "Further treatment such as radiotherapy or chemotherapy may be needed",
  "आगे रेडियोथेरेपी या कीमोथेरेपी जैसे इलाज की ज़रूरत", "पुढे रेडिओथेरपी किंवा केमोथेरपीसारख्या उपचारांची गरज", "આગળ રેડિયોથેરાપી કે કીમોથેરાપી જેવી સારવારની જરૂર")
t("radiotherapy", "Radiotherapy may be needed later", "बाद में रेडिएशन थेरेपी की ज़रूरत", "पुढे रेडिएशन थेरपीची गरज", "પછીથી રેડિયેશન થેરાપીની જરૂર", "mr")
t("nondiagnostic", "The biopsy may not give a diagnosis and may need to be repeated",
  "बायोप्सी से निदान न मिलना, दोबारा बायोप्सी की ज़रूरत", "बायोप्सीतून निदान न होणे, पुन्हा बायोप्सीची गरज", "બાયોપ્સીથી નિદાન ન મળવું, ફરીથી બાયોપ્સીની જરૂર")
t("target_missed", "The lesion may not be reached (brain shift), needing further surgery",
  "गांठ तक न पहुँच पाना (मस्तिष्क का खिसकना)", "गाठीपर्यंत पोहोचता न येणे (मेंदू सरकल्यामुळे)", "ગાંઠ સુધી ન પહોંચી શકાય (મગજ ખસવાથી)")
t("bulbar", "Bulbar palsy (difficulty swallowing and speaking)",
  "निगलने और बोलने में कठिनाई (बल्बर पाल्सी)", "गिळण्यास व बोलण्यास त्रास (बल्बर पाल्सी)", "ગળવામાં અને બોલવામાં તકલીફ (બલ્બર પાલ્સી)")
t("pseudobulbar", "Pseudobulbar palsy (difficulty swallowing and speaking)",
  "निगलने और बोलने में कठिनाई (स्यूडोबल्बर पाल्सी)", "गिळण्यास व बोलण्यास त्रास (स्यूडोबल्बर पाल्सी)", "ગળવામાં અને બોલવામાં તકલીફ (સ્યુડોબલ્બર પાલ્સી)")
t("cerebellar_mutism", "Cerebellar mutism (inability to speak, usually temporary)",
  "कुछ समय तक बोल न पाना (सेरिबेलर म्यूटिज़्म)", "काही काळ बोलता न येणे (सेरिबेलर म्युटिझम)", "થોડા સમય માટે બોલી ન શકવું (સેરિબેલર મ્યુટિઝમ)")
t("air_embolism", "Air embolism (air entering a vein during surgery)",
  "ऑपरेशन के दौरान नस में हवा जाना (एयर एम्बोलिज़्म)", "शस्त्रक्रियेदरम्यान शिरेत हवा जाणे (एअर एम्बोलिझम)", "ઓપરેશન દરમિયાન નસમાં હવા જવી (એર એમ્બોલિઝમ)")
t("pseudomeningocele", "Fluid swelling under the wound (pseudomeningocele)",
  "घाव के नीचे पानी की सूजन (स्यूडोमेनिंगोसील)", "जखमेखाली पाण्याची सूज (स्यूडोमेनिंगोसील)", "ઘા નીચે પ્રવાહીનો સોજો (સ્યુડોમેનિન્ગોસીલ)")
t("vomiting", "Vomiting after surgery, needing medicines",
  "ऑपरेशन के बाद उल्टी, जिसके लिए दवा की ज़रूरत", "शस्त्रक्रियेनंतर उलट्या, ज्यासाठी औषधांची गरज", "ઓપરેશન પછી ઉલટી, જેના માટે દવાની જરૂર")
t("sleep_apnoea", "Breathing stopping during sleep, which may need long-term ventilation",
  "नींद में सांस रुकना, जिसके लिए लंबे समय तक वेंटिलेटर की ज़रूरत पड़ सकती है", "झोपेत श्वास थांबणे, ज्यासाठी दीर्घकाळ व्हेंटिलेटरची गरज पडू शकते", "ઊંઘમાં શ્વાસ અટકવો, જેના માટે લાંબા સમય સુધી વેન્ટિલેટરની જરૂર પડી શકે")

# ---------------- skull base / pituitary / nose ----------------
t("hormonal", "Hormone (pituitary) problems needing treatment, temporary or permanent",
  "हार्मोन (पिट्यूटरी) की गड़बड़ी, जिसके लिए इलाज की ज़रूरत", "हार्मोन (पिट्युटरी) कार्यात बिघाड, ज्यासाठी उपचारांची गरज", "હોર્મોન (પિટ્યુટરી)માં ગડબડ, જેના માટે સારવારની જરૂર")
t("smell_loss", "Loss of the sense of smell, may be permanent",
  "सूंघने की शक्ति जाना", "वास ओळखण्याची क्षमता जाणे", "સૂંઘવાની શક્તિ જવી")
t("nasal_bleed", "Major bleeding through the nose", "नाक से अधिक खून बहना", "नाकातून जास्त रक्तस्राव", "નાકમાંથી વધુ લોહી વહેવું")
t("nasal_deformity", "Change in the shape of the nose", "नाक का आकार बदलना", "नाकाच्या आकारात बदल", "નાકના આકારમાં ફેરફાર")
t("facial_deformity", "Facial deformity or asymmetry", "चेहरे की बनावट बिगड़ना या असमानता", "चेहऱ्याची ठेवण बिघडणे किंवा असमानता", "ચહેરાનો આકાર બગડવો કે અસમાનતા")
t("orbit_injury", "Injury to the eye socket (orbit)", "आँख के गड्ढे (ऑर्बिट) को चोट", "डोळ्याच्या खोबणीला (ऑर्बिट) इजा", "આંખના ખાડા (ઓર્બિટ)ને ઈજા")
t("eye_swelling", "Swelling and bruising around the eyes (temporary)", "आँखों के आसपास सूजन और नील (अस्थायी)", "डोळ्यांभोवती सूज व काळेनिळे होणे (तात्पुरते)", "આંખોની આસપાસ સોજો અને ભૂરાશ (કામચલાઉ)")
t("csf_leak_persistent", "Brain fluid may keep leaking from the nose, needing further surgery",
  "नाक से मस्तिष्क द्रव का रिसाव जारी रहना, दोबारा ऑपरेशन की ज़रूरत", "नाकातून मेंदूचे पाणी गळत राहणे, पुन्हा ऑपरेशनची गरज", "નાકમાંથી મગજનું પ્રવાહી લીક થતું રહેવું, ફરીથી ઓપરેશનની જરૂર")

# ---------------- vascular ----------------
t("ischaemia", "Reduced blood supply to the brain (ischaemia or infarct)",
  "मस्तिष्क की रक्त आपूर्ति कम होना (इस्कीमिया / इन्फार्क्ट)", "मेंदूचा रक्तपुरवठा कमी होणे (इस्केमिया / इन्फार्क्ट)", "મગજનો રક્તપુરવઠો ઘટવો (ઇસ્કેમિયા / ઇન્ફાર્ક્ટ)")
t("tia", "Temporary drop in blood supply to the brain (TIA)",
  "मस्तिष्क की रक्त आपूर्ति का अस्थायी रूप से कम होना (TIA)", "मेंदूचा रक्तपुरवठा तात्पुरता कमी होणे (TIA)", "મગજનો રક્તપુરવઠો થોડા સમય માટે ઘટવો (TIA)", "mr")
t("no_perfusion_change", "No change in blood flow to the brain", "मस्तिष्क के रक्त प्रवाह में कोई बदलाव न होना", "रक्तप्रवाहामध्ये काहीही बदल न होणे", "મગજના લોહીના પ્રવાહમાં કોઈ ફેરફાર ન થવો", "mr")
t("reduced_perfusion", "Reduced blood flow to the brain", "मस्तिष्क का रक्त प्रवाह कम होना", "रक्तप्रवाह कमी होणे", "મગજનો લોહીનો પ્રવાહ ઘટવો", "mr")
t("incomplete_clipping", "Complete clipping may not be possible, leaving some risk of bleeding",
  "एन्यूरिज़्म का पूरी तरह क्लिप न हो पाना, जिससे रक्तस्राव का कुछ खतरा बना रहे", "ॲन्युरिझम पूर्णपणे क्लिप न होणे, त्यामुळे रक्तस्रावाचा काही धोका राहणे", "એન્યુરિઝમ પૂરેપૂરું ક્લિપ ન થઈ શકે, જેથી રક્તસ્રાવનું થોડું જોખમ રહે")
t("coil_migration", "Coil migration or displacement", "कॉइल का खिसकना", "कॉइल सरकणे / विस्थापित होणे", "કોઇલ ખસી જવી")
t("coil_reextrusion", "The coil coming out again", "कॉइल का फिर से बाहर निकलना", "कॉइल पुन्हा बाहेर येणे", "કોઇલ ફરીથી બહાર આવવી")
t("vessel_injury", "Injury to nearby blood vessels", "आसपास की रक्त वाहिकाओं को चोट", "जवळच्या रक्तवाहिन्यांना इजा", "નજીકની રક્તવાહિનીઓને ઈજા")
t("open_surgery", "Need to convert to open surgery (craniotomy)", "खुली सर्जरी (क्रेनियोटॉमी) की ज़रूरत", "उघडी शस्त्रक्रिया (क्रेनियोटॉमी) करावी लागणे", "ખુલ્લી સર્જરી (ક્રેનિઓટોમી)ની જરૂર")

# ---------------- CSF diversion / monitoring ----------------
t("catheter_block", "The drain or catheter may block", "ड्रेन / कैथेटर का बंद हो जाना", "ड्रेन / कॅथेटर बंद होणे", "ડ્રેન / કેથેટર બંધ થઈ જવું", "mr")
t("catheter_displacement", "The drain or catheter tip may move", "ड्रेन / कैथेटर की नोक का खिसकना", "ड्रेन / कॅथेटरचे टोक सरकणे", "ડ્રેન / કેથેટરનો છેડો ખસી જવો", "mr")
t("permanent_shunt", "A permanent shunt may be needed later", "बाद में स्थायी शंट की ज़रूरत", "पुढे कायमस्वरूपी शंटची गरज", "પછીથી કાયમી શન્ટની જરૂર")
t("shunt_malfunction", "The shunt may block, disconnect or malfunction, needing revision",
  "शंट का बंद होना, अलग होना या ठीक से काम न करना (दोबारा ऑपरेशन)", "शंट बंद पडणे, निसटणे किंवा नीट काम न करणे (पुन्हा ऑपरेशन)", "શન્ટ બંધ થવો, છૂટો પડવો કે બરાબર કામ ન કરવું (ફરીથી ઓપરેશન)")
t("shunt_misplacement", "The shunt or probe may be placed sub-optimally, needing repositioning",
  "शंट / प्रोब का सही जगह न लगना, दोबारा लगाने की ज़रूरत", "शंट / प्रोब योग्य जागी न बसणे, पुन्हा बसवण्याची गरज", "શન્ટ / પ્રોબ યોગ્ય જગ્યાએ ન બેસવો, ફરીથી મૂકવાની જરૂર")
t("shunt_infection", "Shunt infection, needing antibiotics and shunt removal",
  "शंट में संक्रमण, एंटीबायोटिक और शंट निकालने की ज़रूरत", "शंटमध्ये संसर्ग, अँटिबायोटिक व शंट काढण्याची गरज", "શન્ટમાં ચેપ, એન્ટિબાયોટિક અને શન્ટ કાઢવાની જરૂર")
t("tunnel_injury", "Injury to the liver, bowel, lung or heart while passing the tube",
  "नली डालते समय लीवर, आँत, फेफड़े या दिल को चोट", "नळी घालताना यकृत, आतडे, फुफ्फुस किंवा हृदयाला इजा", "નળી પસાર કરતી વખતે લીવર, આંતરડાં, ફેફસાં કે હૃદયને ઈજા")
t("pneumothorax", "Air around the lung (pneumothorax)", "फेफड़े के चारों ओर हवा (न्यूमोथोरैक्स)", "फुफ्फुसाभोवती हवा (न्युमोथोरॅक्स)", "ફેફસાંની આસપાસ હવા (ન્યુમોથોરેક્સ)")
t("pleural_effusion", "Fluid around the lung (pleural effusion)", "फेफड़े के चारों ओर पानी (प्ल्यूरल इफ्यूज़न)", "फुफ्फुसाभोवती पाणी (प्लुरल इफ्युजन)", "ફેફસાંની આસપાસ પ્રવાહી (પ્લ્યુરલ ઇફ્યુઝન)")
t("arrhythmia", "Irregular heart rhythm", "दिल की धड़कन अनियमित होना", "हृदयाचे ठोके अनियमित होणे", "હૃદયના ધબકારા અનિયમિત થવા")
t("endocarditis", "Infection of the heart (endocarditis)", "दिल में संक्रमण (एंडोकार्डाइटिस)", "हृदयाला संसर्ग (एंडोकार्डायटिस)", "હૃદયમાં ચેપ (એન્ડોકાર્ડાઇટિસ)")
t("shunt_nephritis", "Kidney inflammation (shunt nephritis)", "गुर्दे में सूजन (शंट नेफ्राइटिस)", "मूत्रपिंडाला सूज (शंट नेफ्रायटिस)", "કિડનીમાં સોજો (શન્ટ નેફ્રાઇટિસ)")
t("etv_failure", "The fluid pathway may not work well enough, needing further surgery",
  "मस्तिष्क द्रव का रास्ता ठीक से काम न करना, दोबारा ऑपरेशन की ज़रूरत", "मेंदूच्या पाण्याचा मार्ग नीट काम न करणे, पुन्हा ऑपरेशनची गरज", "મગજના પ્રવાહીનો માર્ગ બરાબર કામ ન કરે, ફરીથી ઓપરેશનની જરૂર")
t("probe_malfunction", "The pressure probe may be misplaced or malfunction", "प्रेशर प्रोब का गलत जगह लगना या खराब होना", "प्रेशर प्रोब चुकीच्या जागी बसणे किंवा बिघडणे", "પ્રેશર પ્રોબ ખોટી જગ્યાએ બેસવો કે ખરાબ થવો")
t("syrinx_function", "Bladder, bowel or breathing problems, depending on the cavity's level",
  "गुहा के स्थान के अनुसार पेशाब, शौच या सांस की तकलीफ", "पोकळीच्या पातळीनुसार लघवी, शौच किंवा श्वासाचा त्रास", "પોલાણના સ્થાન મુજબ પેશાબ, ઝાડા કે શ્વાસની તકલીફ")

# ---------------- spine ----------------
t("paraplegia", "Loss of power in both legs (paraplegia), temporary or permanent",
  "दोनों पैरों की ताकत जाना (पैराप्लेजिया)", "दोन्ही पायांची ताकद जाणे (पॅराप्लेजिया)", "બંને પગની તાકાત જવી (પેરાપ્લેજિયા)", "mr")
t("quadriplegia", "Loss of power in arms and legs (quadriparesis / quadriplegia)",
  "दोनों हाथ-पैरों की ताकत जाना (क्वाड्रिप्लेजिया)", "दोन्ही हातापायांची ताकद जाणे (क्वाड्रिप्लेजिया)", "બંને હાથ-પગની તાકાત જવી (ક્વાડ્રિપ્લેજિયા)", "mr")
t("bowel_bladder", "Bladder or bowel problems, temporary or permanent",
  "पेशाब और शौच की क्रिया में गड़बड़ी", "लघवी व शौचाचे कार्य बिघडणे", "પેશાબ અને ઝાડાની ક્રિયામાં તકલીફ", "mr")
t("nerve_root_leg", "Nerve root injury causing leg weakness (such as foot drop) or numbness",
  "नस की जड़ को चोट से पैर में कमज़ोरी (जैसे फुट ड्रॉप) या सुन्नपन", "मज्जातंतूच्या मुळाला इजा होऊन पायात कमजोरी (उदा. फूट ड्रॉप) किंवा बधिरपणा", "ચેતાના મૂળને ઈજાથી પગમાં નબળાઈ (જેમ કે ફૂટ ડ્રોપ) કે ખાલી ચડવી")
t("nerve_root_arm", "Nerve root injury causing arm weakness or numbness",
  "नस की जड़ को चोट से हाथ में कमज़ोरी या सुन्नपन", "मज्जातंतूच्या मुळाला इजा होऊन हातात कमजोरी किंवा बधिरपणा", "ચેતાના મૂળને ઈજાથી હાથમાં નબળાઈ કે ખાલી ચડવી")
t("cord_injury", "Spinal cord injury", "मेरुरज्जु (स्पाइनल कॉर्ड) को चोट", "मज्जारज्जूला (स्पायनल कॉर्ड) इजा", "કરોડરજ્જુ (સ્પાઇનલ કોર્ડ)ને ઈજા")
t("dural_tear", "Tear in the covering of the spinal cord or nerve (dural tear)",
  "मेरुरज्जु / नस की झिल्ली फटना (ड्यूरल टियर)", "मज्जारज्जू / नसेचे आवरण फाटणे (ड्युरल टियर)", "કરોડરજ્જુ / ચેતાનું આવરણ ફાટવું (ડ્યુરલ ટિયર)")
t("persistent_pain", "Back, neck or limb pain may continue after surgery",
  "ऑपरेशन के बाद भी कमर, गर्दन या हाथ-पैर में दर्द बना रहना", "शस्त्रक्रियेनंतरही पाठ, मान किंवा हातापायांत वेदना राहणे", "ઓપરેશન પછી પણ કમર, ગરદન કે હાથ-પગમાં દુખાવો રહેવો")
t("adjacent_disc", "Degeneration of other discs, which may need surgery later",
  "दूसरी डिस्क का खराब होना, बाद में ऑपरेशन की ज़रूरत", "इतर चकत्यांची (डिस्क) झीज, पुढे ऑपरेशनची गरज", "બીજી ડિસ્ક ખરાબ થવી, પછીથી ઓપરેશનની જરૂર")
t("instability", "Spinal instability, which may need fusion surgery",
  "रीढ़ का अस्थिर होना, फ्यूज़न ऑपरेशन की ज़रूरत", "मणका अस्थिर होणे, फ्युजन शस्त्रक्रियेची गरज", "કરોડ અસ્થિર થવી, ફ્યુઝન ઓપરેશનની જરૂર")
t("nonunion", "The bones may not fuse (non-union)", "हड्डियों का न जुड़ना (नॉन-यूनियन)", "हाडे न जुळणे (नॉन-युनियन)", "હાડકાં ન જોડાવાં (નોન-યુનિયન)")
t("graft_site_pain", "Pain at the bone-graft site (usually the hip)", "हड्डी लेने की जगह (आमतौर पर कूल्हा) पर दर्द", "हाड घेतलेल्या जागी (सहसा कंबरेचे हाड) वेदना", "હાડકું લીધેલી જગ્યાએ (સામાન્ય રીતે થાપા) દુખાવો")
t("screw_misplacement", "A screw may be misplaced or irritate a nerve, needing revision",
  "स्क्रू का गलत जगह लगना या नस पर दबाव, दोबारा ऑपरेशन", "स्क्रू चुकीच्या जागी बसणे किंवा नसेवर दाब, पुन्हा ऑपरेशन", "સ્ક્રૂ ખોટી જગ્યાએ બેસવો કે ચેતા પર દબાણ, ફરીથી ઓપરેશન")
t("major_vessel", "Injury to a major blood vessel, needing urgent surgery", "बड़ी रक्त वाहिका को चोट, तुरंत ऑपरेशन की ज़रूरत", "मोठ्या रक्तवाहिनीला इजा, तातडीने ऑपरेशनची गरज", "મોટી રક્તવાહિનીને ઈજા, તાત્કાલિક ઓપરેશનની જરૂર")
t("vertebral_artery", "Injury to the vertebral artery, which may cause a stroke", "वर्टिब्रल धमनी को चोट, जिससे स्ट्रोक हो सकता है", "व्हर्टिब्रल धमनीला इजा, ज्यामुळे पक्षाघात होऊ शकतो", "વર્ટિબ્રલ ધમનીને ઈજા, જેનાથી સ્ટ્રોક થઈ શકે")
t("carotid", "Injury to the carotid artery, which may cause a stroke", "कैरोटिड धमनी को चोट, जिससे स्ट्रोक हो सकता है", "कॅरोटिड धमनीला इजा, ज्यामुळे पक्षाघात होऊ शकतो", "કેરોટિડ ધમનીને ઈજા, જેનાથી સ્ટ્રોક થઈ શકે")
t("dysphagia", "Difficulty swallowing", "निगलने में कठिनाई", "गिळण्यास त्रास होणे", "ગળવામાં તકલીફ", "mr")
t("hoarseness", "Hoarse voice (voice-box nerve injury), usually temporary", "आवाज़ बैठ जाना (स्वरयंत्र की नस को चोट)", "आवाज कर्कश होणे (स्वरयंत्राच्या नसेला इजा)", "અવાજ બેસી જવો (સ્વરપેટીની ચેતાને ઈજા)", "mr")
t("oesophagus", "Injury to the food pipe, or a fistula", "भोजन नली को चोट या फिस्टुला", "अन्ननलिकेला इजा किंवा फिस्टुला", "અન્નનળીને ઈજા કે ફિસ્ટ્યુલા")
t("trachea_fistula", "Injury to the windpipe, or a fistula", "श्वास नली को चोट या फिस्टुला", "श्वासनलिकेला इजा किंवा फिस्टुला", "શ્વાસનળીને ઈજા કે ફિસ્ટ્યુલા")
t("graft_movement", "The graft or cage may move, causing swallowing difficulty", "ग्राफ्ट / केज का खिसकना, जिससे निगलने में तकलीफ", "ग्राफ्ट / केज सरकणे, त्यामुळे गिळण्यास त्रास", "ગ્રાફ્ટ / કેજ ખસી જવું, જેથી ગળવામાં તકલીફ")
t("neck_haematoma_airway", "Breathing difficulty from neck swelling or bleeding, possibly needing a tracheostomy",
  "गर्दन में सूजन या खून जमने से सांस लेने में तकलीफ, ट्रेकियोस्टॉमी की ज़रूरत पड़ सकती है", "मानेत सूज किंवा रक्त साचल्याने श्वास घेण्यास त्रास, ट्रेकिओस्टोमीची गरज पडू शकते", "ગરદનમાં સોજો કે લોહી ભરાવાથી શ્વાસમાં તકલીફ, ટ્રેકિઓસ્ટોમીની જરૂર પડી શકે")
t("retrograde_ejaculation", "Retrograde ejaculation (in men), may be permanent", "पुरुषों में वीर्य का उल्टा जाना (रेट्रोग्रेड इजैक्युलेशन)", "पुरुषांमध्ये वीर्य उलट्या दिशेने जाणे (रेट्रोग्रेड इजॅक्युलेशन)", "પુરુષોમાં વીર્ય ઊલટું જવું (રેટ્રોગ્રેડ ઇજેક્યુલેશન)")
t("sexual_dysfunction", "Sexual dysfunction, may be permanent", "यौन क्रिया में कठिनाई", "लैंगिक कार्यात अडचण", "જાતીય ક્રિયામાં તકલીફ")
t("bowel_injury", "Bowel injury, needing further surgery", "आँत को चोट, दोबारा ऑपरेशन की ज़रूरत", "आतड्याला इजा, पुन्हा ऑपरेशनची गरज", "આંતરડાને ઈજા, ફરીથી ઓપરેશનની જરૂર")
t("prosthesis_migration", "The artificial disc may move", "कृत्रिम डिस्क का खिसकना", "कृत्रिम डिस्क सरकणे", "કૃત્રિમ ડિસ્ક ખસી જવી")
t("listhesis", "Vertebra slipping forward (spondylolisthesis)", "कशेरुका का आगे खिसकना (स्पोंडिलोलिस्थेसिस)", "मणका पुढे सरकणे (स्पॉन्डिलोलिस्थेसिस)", "મણકો આગળ ખસવો (સ્પોન્ડિલોલિસ્થેસિસ)")

# ---------------- functional / pain ----------------
t("partial_success", "The operation may not work, or work only partly", "ऑपरेशन का सफल न होना या आंशिक सफल होना", "शस्त्रक्रिया यशस्वी न होणे किंवा अंशतः यशस्वी होणे", "ઓપરેશન સફળ ન થવું કે આંશિક સફળ થવું")
t("speech", "Speech difficulty, temporary or permanent", "बोलने में तकलीफ", "बोलण्यात अडचण", "બોલવામાં તકલીફ")
t("psych", "Mood, behaviour or memory changes", "मनोदशा, व्यवहार या याददाश्त में बदलाव", "मनःस्थिती, वर्तन किंवा स्मरणशक्तीत बदल", "મૂડ, વર્તન કે યાદશક્તિમાં ફેરફાર")
t("hardware_infection", "Infection of the implanted leads or device, possibly needing removal", "लगाए गए तार / उपकरण में संक्रमण, निकालने की ज़रूरत", "बसवलेल्या तारा / उपकरणाला संसर्ग, काढण्याची गरज", "મૂકેલા વાયર / ઉપકરણમાં ચેપ, કાઢવાની જરૂર")
t("hardware_erosion", "Leads, wires or battery may move or come through the skin", "तार या बैटरी का खिसकना या त्वचा से बाहर आना", "तारा किंवा बॅटरी सरकणे किंवा त्वचेतून बाहेर येणे", "વાયર કે બેટરી ખસી જવી કે ચામડીમાંથી બહાર આવવી")
t("device_malfunction", "The implanted device may malfunction, needing further surgery", "उपकरण का खराब होना, दोबारा ऑपरेशन", "उपकरण बिघडणे, पुन्हा ऑपरेशन", "ઉપકરણ ખરાબ થવું, ફરીથી ઓપરેશન")
t("pain_recurrence", "Facial pain may not be relieved or may come back", "चेहरे का दर्द ठीक न होना या फिर से होना", "चेहऱ्याची वेदना कमी न होणे किंवा पुन्हा होणे", "ચહેરાનો દુખાવો ન મટવો કે ફરીથી થવો")
t("facial_numbness", "Numbness of the face or eye (cranial nerve injury)", "चेहरे या आँख का सुन्न होना (क्रेनियल नस को चोट)", "चेहरा किंवा डोळा बधिर होणे (क्रेनियल नसेला इजा)", "ચહેરો કે આંખ ખાલી પડી જવી (ક્રેનિયલ ચેતાને ઈજા)")
t("chewing_weakness", "Weakness of the chewing muscles, usually temporary", "चबाने की मांसपेशियों में कमज़ोरी", "चावण्याच्या स्नायूंमध्ये कमजोरी", "ચાવવાના સ્નાયુઓમાં નબળાઈ")
t("corneal_numbness", "Numb cornea, which may need eyelid closure", "आँख की पुतली (कॉर्निया) का सुन्न होना", "डोळ्याचा पारदर्शक पडदा (कॉर्निया) बधिर होणे", "આંખના પારદર્શક પડદા (કોર્નિયા)નું ખાલી પડી જવું")
t("anaesthesia_dolorosa", "Severe, persistent burning facial pain", "चेहरे में तेज़, लगातार जलन वाला दर्द", "चेहऱ्यात तीव्र, सतत जळजळणारी वेदना", "ચહેરામાં તીવ્ર, સતત બળતરાવાળો દુખાવો")
t("bradycardia", "Sudden drop in heart rate needing resuscitation", "दिल की धड़कन अचानक बहुत धीमी होना", "हृदयाचे ठोके अचानक खूप मंदावणे", "હૃદયના ધબકારા અચાનક ખૂબ ધીમા થવા")

# ---------------- peripheral nerve / biopsy ----------------
t("persistent_numbness", "Numbness or tingling may persist", "सुन्नपन या झुनझुनी बनी रहना", "बधिरपणा किंवा मुंग्या कायम राहणे", "ખાલી ચડવી કે ઝણઝણાટી ચાલુ રહેવી")
t("nerve_injury", "Injury to the nerve, causing weakness or numbness of the hand", "नस को चोट, जिससे हाथ में कमज़ोरी या सुन्नपन", "नसेला इजा, त्यामुळे हातात कमजोरी किंवा बधिरपणा", "ચેતાને ઈજા, જેથી હાથમાં નબળાઈ કે ખાલી ચડવી")
t("tendon_injury", "Tendon injury, which may need repair", "नस-पट्टी (टेंडन) को चोट, मरम्मत की ज़रूरत", "स्नायुबंधाला (टेंडन) इजा, दुरुस्तीची गरज", "સ્નાયુબંધ (ટેન્ડન)ને ઈજા, સમારકામની જરૂર")
t("scar_pain", "Thick, tender or painful scar", "मोटा, दुखने वाला निशान", "जाड, दुखरा व्रण", "જાડો, દુખતો ડાઘ")
t("crps", "Severe burning pain not responding to treatment (rare)", "तेज़ जलन वाला दर्द जो इलाज से ठीक न हो", "उपचारांनी कमी न होणारी तीव्र जळजळणारी वेदना", "સારવારથી ન મટતો તીવ્ર બળતરાવાળો દુખાવો")
t("wrist_pain", "Wrist or palm pain on gripping, usually temporary", "पकड़ने पर कलाई या हथेली में दर्द", "पकडताना मनगट किंवा तळहातात वेदना", "પકડતી વખતે કાંડા કે હથેળીમાં દુખાવો")
t("biopsy_numb_area", "An area of numbness where the nerve was taken", "जहाँ से नस ली गई वहाँ सुन्नपन", "जिथून नस घेतली तिथे बधिरपणा", "જ્યાંથી ચેતા લીધી ત્યાં ખાલી ચડવી")

# ---------------- trauma: face / airway ----------------
t("facial_weakness", "Facial weakness or paralysis", "चेहरे में कमज़ोरी या लकवा", "चेहऱ्याचे स्नायू कमजोर होणे किंवा लुळे पडणे", "ચહેરામાં નબળાઈ કે લકવો")
t("malocclusion", "Teeth not meeting properly (malocclusion)", "दाँतों का ठीक से न मिलना", "दात नीट न जुळणे", "દાંત બરાબર ન મળવા")
t("malunion", "Bones healing in the wrong position or not healing", "हड्डी का गलत जुड़ना या न जुड़ना", "हाड चुकीचे जुळणे किंवा न जुळणे", "હાડકું ખોટું જોડાવું કે ન જોડાવું")
t("injury_neck_structures", "Injury to surrounding neck structures", "गर्दन की आसपास की संरचनाओं को चोट", "मानेतील आसपासच्या रचनांना इजा", "ગરદનની આસપાસની રચનાઓને ઈજા")
t("neck_vessels", "Injury to the major neck blood vessels", "गर्दन की बड़ी रक्त वाहिकाओं को चोट", "मानेतील मोठ्या रक्तवाहिन्यांना इजा", "ગરદનની મોટી રક્તવાહિનીઓને ઈજા")
t("trachea_injury", "Injury to the windpipe", "श्वास नली को चोट", "श्वासनलिकेला इजा", "શ્વાસનળીને ઈજા")
t("tube_block", "The tube may block", "नली का बंद होना", "नळी बंद होणे", "નળી બંધ થઈ જવી")
t("tube_displacement", "The tube may come out or move", "नली का खिसकना या निकल जाना", "नळी सरकणे किंवा निघणे", "નળી ખસી જવી કે નીકળી જવી")
t("pneumomediastinum", "Air in the chest around the heart (pneumomediastinum)", "छाती के बीच के भाग में हवा (न्यूमोमीडियास्टिनम)", "छातीच्या मधल्या भागात हवा (न्युमोमीडियास्टिनम)", "છાતીના વચ્ચેના ભાગમાં હવા (ન્યુમોમીડિયાસ્ટિનમ)")
t("te_fistula", "Abnormal connection between windpipe and food pipe (tracheo-oesophageal fistula)", "श्वास नली और भोजन नली के बीच छेद (फिस्टुला)", "श्वासनलिका व अन्ननलिकेमध्ये छिद्र (फिस्टुला)", "શ્વાસનળી અને અન્નનળી વચ્ચે છિદ્ર (ફિસ્ટ્યુલા)")

# ======================= v0.14: gaps in existing procedures =======================
t("diabetes_insipidus", "Passing large amounts of urine with thirst (diabetes insipidus), usually temporary",
  "बहुत अधिक पेशाब आना और प्यास लगना (डायबिटीज़ इन्सिपिडस), प्रायः अस्थायी", "खूप लघवी होणे व तहान लागणे (डायबेटिस इन्सिपिडस), बहुधा तात्पुरते", "ખૂબ પેશાબ થવો અને તરસ લાગવી (ડાયાબિટીસ ઇન્સિપિડસ), મોટે ભાગે કામચલાઉ")
t("horner", "Drooping eyelid and small pupil on one side (Horner's syndrome)",
  "एक तरफ पलक झुकना और पुतली छोटी होना (हॉर्नर सिंड्रोम)", "एका बाजूची पापणी खाली येणे व बाहुली लहान होणे (हॉर्नर सिंड्रोम)", "એક બાજુ પોપચું નમી જવું અને કીકી નાની થવી (હોર્નર સિન્ડ્રોમ)")
t("hearing_loss", "Hearing loss on the side of surgery, may be permanent",
  "ऑपरेशन वाली तरफ सुनने की क्षमता कम होना, स्थायी भी हो सकती है", "शस्त्रक्रियेच्या बाजूला ऐकू कमी येणे, कायमचे असू शकते", "ઓપરેશનવાળી બાજુ સાંભળવાની શક્તિ ઘટવી, કાયમી પણ હોઈ શકે")
t("c5_palsy", "Weakness of the shoulder muscles (C5 palsy), usually improves",
  "कंधे की मांसपेशियों में कमज़ोरी (C5 पाल्सी), प्रायः ठीक हो जाती है", "खांद्याच्या स्नायूंमध्ये कमजोरी (C5 पाल्सी), बहुधा सुधारते", "ખભાના સ્નાયુઓમાં નબળાઈ (C5 પાલ્સી), મોટે ભાગે સુધરે છે")
t("axial_neck_pain", "Neck pain and stiffness", "गर्दन में दर्द और अकड़न", "मानदुखी व मान ताठ होणे", "ગરદનમાં દુખાવો અને જકડન")
t("overdrainage", "Too much fluid drainage, causing headache or a blood collection over the brain",
  "ज़्यादा पानी निकलने से सिरदर्द या मस्तिष्क के ऊपर खून जमा होना", "जास्त पाणी निघाल्याने डोकेदुखी किंवा मेंदूवर रक्त साचणे", "વધુ પ્રવાહી નીકળવાથી માથાનો દુખાવો કે મગજ ઉપર લોહી ભેગું થવું")
t("abdominal_shunt", "Abdominal problems from the shunt tube (fluid cyst, infection, hernia, bowel injury)",
  "शंट नली से पेट की समस्याएँ (पानी की थैली, संक्रमण, हर्निया, आँत को चोट)", "शंट नळीमुळे पोटाचे त्रास (पाण्याची पिशवी, संसर्ग, हर्निया, आतड्याला इजा)", "શન્ટ નળીથી પેટની તકલીફો (પ્રવાહીની કોથળી, ચેપ, હર્નિયા, આંતરડાને ઈજા)")
t("tracheal_stenosis", "Narrowing of the windpipe later (tracheal stenosis)", "बाद में श्वास नली का संकरा होना", "नंतर श्वासनलिका अरुंद होणे", "પછીથી શ્વાસનળી સાંકડી થવી")
t("surgical_emphysema", "Air under the skin of the neck or chest (surgical emphysema)", "गर्दन या छाती की त्वचा के नीचे हवा भरना", "मान किंवा छातीच्या त्वचेखाली हवा भरणे", "ગરદન કે છાતીની ચામડી નીચે હવા ભરાવી")
t("aneurysm_rupture", "The aneurysm may bleed during the procedure", "प्रक्रिया के दौरान एन्यूरिज़्म से रक्तस्राव", "प्रक्रियेदरम्यान ॲन्युरिझममधून रक्तस्राव", "પ્રક્રિયા દરમિયાન એન્યુરિઝમમાંથી રક્તસ્રાવ")
t("vasospasm", "Narrowing of brain arteries after the bleed (vasospasm), which can cause a stroke",
  "रक्तस्राव के बाद मस्तिष्क की धमनियों का सिकुड़ना (वैसोस्पाज़्म), जिससे स्ट्रोक हो सकता है", "रक्तस्रावानंतर मेंदूच्या धमन्या आकुंचन पावणे (व्हॅसोस्पाझम), ज्यामुळे पक्षाघात होऊ शकतो", "રક્તસ્રાવ પછી મગજની ધમનીઓ સાંકડી થવી (વાસોસ્પાઝમ), જેનાથી સ્ટ્રોક થઈ શકે")
t("imbalance", "Unsteadiness or imbalance", "चलने में असंतुलन", "चालताना तोल जाणे", "ચાલતાં સંતુલન ગુમાવવું")

# ======================= v0.14: new neurosurgical procedures =======================
t("groin", "Bruising, bleeding or a swelling of the artery (pseudoaneurysm) at the puncture site in the groin or wrist",
  "जाँघ के जोड़ या कलाई में सुई की जगह पर नील, खून बहना या धमनी में सूजन (स्यूडोएन्यूरिज़्म)", "जांघेच्या सांध्यात किंवा मनगटात सुईच्या जागी काळेनिळे होणे, रक्तस्राव किंवा धमनीला फुगवटा (स्यूडोॲन्युरिझम)", "જાંઘના સાંધા કે કાંડામાં સોયની જગ્યાએ ભૂરાશ, લોહી નીકળવું કે ધમનીમાં ફુગાવો (સ્યુડોએન્યુરિઝમ)")
t("contrast_reaction", "Allergic reaction to the contrast dye", "कंट्रास्ट दवा से एलर्जी", "कॉन्ट्रास्ट औषधाची ॲलर्जी", "કોન્ટ્રાસ્ટ દવાથી એલર્જી")
t("contrast_kidney", "Effect of the contrast dye on the kidneys", "कंट्रास्ट दवा का गुर्दों पर असर", "कॉन्ट्रास्ट औषधाचा मूत्रपिंडांवर परिणाम", "કોન્ટ્રાસ્ટ દવાની કિડની પર અસર")
t("dissection", "Tear in the wall of a blood vessel (dissection)", "रक्त वाहिका की दीवार फटना (डिसेक्शन)", "रक्तवाहिनीची भिंत फाटणे (डिसेक्शन)", "રક્તવાહિનીની દીવાલ ફાટવી (ડિસેક્શન)")
t("embolic_stroke", "A clot or air travelling to the brain, causing a stroke", "थक्का या हवा का मस्तिष्क तक जाकर स्ट्रोक करना", "गुठळी किंवा हवा मेंदूपर्यंत जाऊन पक्षाघात होणे", "ગઠ્ઠો કે હવા મગજ સુધી જઈને સ્ટ્રોક થવો")
t("radiation", "X-ray (radiation) exposure; rarely skin redness or temporary hair loss",
  "एक्स-रे (रेडिएशन) का संपर्क; कभी-कभी त्वचा लाल होना या अस्थायी रूप से बाल झड़ना", "एक्स-रे (रेडिएशन) संपर्क; क्वचित त्वचा लाल होणे किंवा तात्पुरते केस गळणे", "એક્સ-રે (રેડિયેશન)નો સંપર્ક; ક્યારેક ચામડી લાલ થવી કે કામચલાઉ વાળ ખરવા")
t("incomplete_occlusion", "The aneurysm may not be closed completely, or may reopen and need re-treatment",
  "एन्यूरिज़्म का पूरी तरह बंद न होना या फिर से खुल जाना, दोबारा इलाज की ज़रूरत", "ॲन्युरिझम पूर्णपणे बंद न होणे किंवा पुन्हा उघडणे, पुन्हा उपचारांची गरज", "એન્યુરિઝમ પૂરેપૂરું બંધ ન થવું કે ફરી ખૂલી જવું, ફરી સારવારની જરૂર")
t("failed_recanalisation", "The blocked artery may not open", "बंद धमनी का न खुल पाना", "बंद धमनी उघडू न शकणे", "બંધ ધમની ન ખૂલવી")
t("haemorrhagic_transformation", "Bleeding into the area of the stroke", "स्ट्रोक वाले भाग में रक्तस्राव", "पक्षाघात झालेल्या भागात रक्तस्राव", "સ્ટ્રોકવાળા ભાગમાં રક્તસ્રાવ")
t("flap_resorption", "The replaced bone may slowly dissolve (resorption) and need replacing",
  "लगाई गई हड्डी का धीरे-धीरे गलना और बदलने की ज़रूरत", "बसवलेले हाड हळूहळू झिजणे व बदलण्याची गरज", "મૂકેલું હાડકું ધીમે ધીમે ઓગળવું અને બદલવાની જરૂર")
t("cement_leak", "Bone cement leaking outside the vertebra, rarely pressing on nerves or travelling to the lungs",
  "हड्डी के सीमेंट का कशेरुका से बाहर रिसना, कभी-कभी नसों पर दबाव या फेफड़ों तक जाना", "हाडाचे सिमेंट मणक्याबाहेर गळणे, क्वचित नसांवर दाब किंवा फुफ्फुसांपर्यंत जाणे", "હાડકાનું સિમેન્ટ મણકાની બહાર લીક થવું, ક્યારેક ચેતા પર દબાણ કે ફેફસાં સુધી જવું")
t("adjacent_fracture", "Fracture of a neighbouring vertebra later", "बाद में पास की कशेरुका का टूटना", "नंतर शेजारच्या मणक्याचे फ्रॅक्चर", "પછીથી બાજુના મણકાનું ફ્રેક્ચર")
t("neck_rotation", "Reduced neck movement (especially turning) after fusion", "फ्यूज़न के बाद गर्दन घुमाने में कमी", "फ्युजननंतर मान फिरवण्यात मर्यादा", "ફ્યુઝન પછી ગરદન ફેરવવામાં ઘટાડો")
t("visual_field", "Loss of part of the field of vision", "दृष्टि के क्षेत्र का कुछ भाग खो जाना", "दृष्टिक्षेत्राचा काही भाग जाणे", "દ્રષ્ટિક્ષેત્રનો થોડો ભાગ જવો")
t("seizures_persist", "Seizures may not stop, or may come back", "दौरे बंद न होना या फिर से आना", "झटके न थांबणे किंवा पुन्हा येणे", "ખેંચ બંધ ન થવી કે ફરી આવવી")
t("residual_avm", "Part of the abnormal vessels may remain and need further treatment",
  "असामान्य रक्त वाहिकाओं का कुछ भाग रह जाना, आगे इलाज की ज़रूरत", "असामान्य रक्तवाहिन्यांचा काही भाग राहणे, पुढील उपचारांची गरज", "અસામાન્ય રક્તવાહિનીઓનો થોડો ભાગ રહી જવો, આગળ સારવારની જરૂર")
t("blood_loss_major", "Major blood loss needing transfusion", "अधिक खून बहना, खून चढ़ाने की ज़रूरत", "मोठ्या प्रमाणात रक्तस्राव, रक्त देण्याची गरज", "વધુ લોહી વહી જવું, લોહી ચઢાવવાની જરૂર")
t("reossification", "The skull may fuse again or the shape may not be fully corrected, needing more surgery",
  "खोपड़ी का फिर से जुड़ जाना या आकार पूरी तरह ठीक न होना, आगे ऑपरेशन", "कवटी पुन्हा जुळणे किंवा आकार पूर्ण दुरुस्त न होणे, पुढे शस्त्रक्रिया", "ખોપરી ફરીથી જોડાઈ જવી કે આકાર પૂરો ન સુધરવો, આગળ ઓપરેશન")
t("tethering", "Re-tethering of the spinal cord later, needing surgery", "बाद में मेरुरज्जु का फिर से चिपकना (टेथरिंग), ऑपरेशन की ज़रूरत", "नंतर मज्जारज्जू पुन्हा चिकटणे (टेथरिंग), शस्त्रक्रियेची गरज", "પછીથી કરોડરજ્જુ ફરી ચોંટી જવી (ટેથરિંગ), ઓપરેશનની જરૂર")
t("existing_deficit", "Existing weakness, numbness, bladder and bowel problems are not expected to improve",
  "पहले से मौजूद कमज़ोरी, सुन्नपन, पेशाब और शौच की समस्याओं में सुधार की अपेक्षा नहीं", "आधीपासून असलेली कमजोरी, बधिरपणा, लघवी व शौचाच्या त्रासात सुधारणा अपेक्षित नाही", "પહેલેથી રહેલી નબળાઈ, ખાલી ચડવી, પેશાબ અને ઝાડાની તકલીફમાં સુધારાની અપેક્ષા નથી")

# ======================= v0.14: critical care procedures =======================
t("pdph", "Headache after the procedure, worse on sitting or standing (usually settles in a few days)",
  "प्रक्रिया के बाद सिरदर्द, बैठने या खड़े होने पर बढ़ना (प्रायः कुछ दिनों में ठीक)", "प्रक्रियेनंतर डोकेदुखी, बसल्यावर किंवा उभे राहिल्यावर वाढणे (बहुधा काही दिवसांत कमी होते)", "પ્રક્રિયા પછી માથાનો દુખાવો, બેસતાં કે ઊભા થતાં વધે (મોટે ભાગે થોડા દિવસમાં મટે)")
t("back_pain", "Pain or bruising at the needle site in the back", "पीठ में सुई की जगह दर्द या नील", "पाठीत सुईच्या जागी वेदना किंवा काळेनिळे होणे", "પીઠમાં સોયની જગ્યાએ દુખાવો કે ભૂરાશ")
t("failed_procedure", "The procedure may not succeed and may need to be repeated or done another way",
  "प्रक्रिया का सफल न होना, दोबारा या दूसरे तरीके से करने की ज़रूरत", "प्रक्रिया यशस्वी न होणे, पुन्हा किंवा दुसऱ्या पद्धतीने करावी लागणे", "પ્રક્રિયા સફળ ન થવી, ફરીથી કે બીજી રીતે કરવી પડે")
t("spinal_haematoma", "Bleeding around the spinal cord (spinal haematoma), rarely causing leg weakness",
  "मेरुरज्जु के आसपास खून जमना (स्पाइनल हीमेटोमा), कभी-कभी पैरों में कमज़ोरी", "मज्जारज्जूभोवती रक्त साचणे (स्पायनल हिमॅटोमा), क्वचित पायांत कमजोरी", "કરોડરજ્જુ આસપાસ લોહી ભેગું થવું (સ્પાઇનલ હિમેટોમા), ક્યારેક પગમાં નબળાઈ")
t("herniation", "Brain shift (herniation) if the pressure in the head is high, which can be life-threatening",
  "सिर में दबाव अधिक होने पर मस्तिष्क का खिसकना (हर्निएशन), जो जानलेवा हो सकता है", "डोक्यातील दाब जास्त असल्यास मेंदू सरकणे (हर्निएशन), जे जीवघेणे ठरू शकते", "માથામાં દબાણ વધુ હોય તો મગજ ખસવું (હર્નિએશન), જે જીવલેણ બની શકે")
t("nerve_root_irritation", "Brief shooting pain or tingling down the leg", "पैर में थोड़ी देर के लिए तेज़ दर्द या झुनझुनी", "पायात थोडा वेळ तीव्र वेदना किंवा मुंग्या", "પગમાં થોડા સમય માટે તીવ્ર દુખાવો કે ઝણઝણાટી")
t("catheter_fracture", "The thin tube may break and a piece may be left inside", "पतली नली का टूटना और उसका टुकड़ा अंदर रह जाना", "पातळ नळी तुटून तिचा तुकडा आत राहणे", "પાતળી નળી તૂટી જવી અને ટુકડો અંદર રહી જવો")
t("pneumocephalus", "Air entering the head (pneumocephalus)", "सिर के अंदर हवा जाना (न्यूमोसेफलस)", "डोक्यात हवा जाणे (न्युमोसेफॅलस)", "માથામાં હવા જવી (ન્યુમોસેફાલસ)")
t("arterial_puncture", "Accidental puncture of an artery, causing bleeding or swelling", "गलती से धमनी में सुई लगना, जिससे खून बहना या सूजन", "चुकून धमनीला सुई लागून रक्तस्राव किंवा सूज", "ભૂલથી ધમનીમાં સોય વાગવી, જેથી લોહી વહે કે સોજો")
t("line_infection", "Infection of the line, which can spread to the blood", "लाइन में संक्रमण, जो खून में फैल सकता है", "लाइनमध्ये संसर्ग, जो रक्तात पसरू शकतो", "લાઇનમાં ચેપ, જે લોહીમાં ફેલાઈ શકે")
t("vein_thrombosis", "Blood clot in the vein around the line", "लाइन वाली नस में खून का थक्का", "लाइन असलेल्या शिरेत रक्ताची गुठळी", "લાઇનવાળી નસમાં લોહીનો ગઠ્ઠો")
t("air_embolism_line", "Air entering the vein through the line (air embolism)", "लाइन से नस में हवा जाना (एयर एम्बोलिज़्म)", "लाइनमधून शिरेत हवा जाणे (एअर एम्बोलिझम)", "લાઇનમાંથી નસમાં હવા જવી (એર એમ્બોલિઝમ)")
t("misplacement", "The line or tube may go to the wrong place and need to be moved", "लाइन या नली का गलत जगह जाना, ठीक करने की ज़रूरत", "लाइन किंवा नळी चुकीच्या जागी जाणे, बदलण्याची गरज", "લાઇન કે નળી ખોટી જગ્યાએ જવી, ખસેડવાની જરૂર")
t("guidewire", "A guidewire left inside, needing removal (rare)", "गाइडवायर अंदर रह जाना, निकालने की ज़रूरत (दुर्लभ)", "गाइडवायर आत राहणे, काढण्याची गरज (दुर्मीळ)", "ગાઇડવાયર અંદર રહી જવો, કાઢવાની જરૂર (ભાગ્યે જ)")
t("haemothorax", "Bleeding into the chest (haemothorax)", "छाती में खून जमना (हीमोथोरैक्स)", "छातीत रक्त साचणे (हिमोथोरॅक्स)", "છાતીમાં લોહી ભેગું થવું (હિમોથોરેક્સ)")
t("local_bleeding", "Bleeding or bruising at the site", "उस जगह पर खून बहना या नील", "त्या जागी रक्तस्राव किंवा काळेनिळे होणे", "તે જગ્યાએ લોહી નીકળવું કે ભૂરાશ")
t("limb_ischaemia", "Reduced blood supply to the hand or foot beyond the line, rarely causing damage",
  "लाइन के आगे हाथ या पैर में रक्त आपूर्ति कम होना, कभी-कभी नुकसान", "लाइनपुढील हात किंवा पायाचा रक्तपुरवठा कमी होणे, क्वचित इजा", "લાઇનથી આગળના હાથ કે પગમાં લોહીનો પુરવઠો ઘટવો, ક્યારેક નુકસાન")
t("artery_block", "Blockage of the artery by a clot", "थक्के से धमनी का बंद होना", "गुठळीमुळे धमनी बंद होणे", "ગઠ્ઠાથી ધમની બંધ થવી")
t("pseudoaneurysm", "A swelling of the artery at the puncture site (pseudoaneurysm)", "सुई की जगह धमनी में सूजन (स्यूडोएन्यूरिज़्म)", "सुईच्या जागी धमनीला फुगवटा (स्यूडोॲन्युरिझम)", "સોયની જગ્યાએ ધમનીમાં ફુગાવો (સ્યુડોએન્યુરિઝમ)")
t("nerve_injury_local", "Injury to a nearby nerve, causing numbness or tingling", "पास की नस को चोट, जिससे सुन्नपन या झुनझुनी", "जवळच्या नसेला इजा, त्यामुळे बधिरपणा किंवा मुंग्या", "નજીકની ચેતાને ઈજા, જેથી ખાલી ચડવી કે ઝણઝણાટી")
t("disconnection_bleed", "Bleeding if the line comes apart", "लाइन अलग हो जाने पर खून बहना", "लाइन निसटल्यास रक्तस्राव", "લાઇન છૂટી પડે તો લોહી વહેવું")
t("uti", "Urine infection", "पेशाब में संक्रमण", "लघवीचा संसर्ग", "પેશાબમાં ચેપ")
t("urethral_injury", "Injury to the urine passage, causing bleeding or a false passage",
  "पेशाब की नली को चोट, जिससे खून आना या गलत रास्ता बनना", "मूत्रमार्गाला इजा, त्यामुळे रक्त येणे किंवा चुकीचा मार्ग तयार होणे", "પેશાબની નળીને ઈજા, જેથી લોહી આવવું કે ખોટો માર્ગ બનવો")
t("stricture", "Narrowing of the urine passage later (stricture)", "बाद में पेशाब की नली का संकरा होना", "नंतर मूत्रमार्ग अरुंद होणे", "પછીથી પેશાબની નળી સાંકડી થવી")
t("paraphimosis", "Foreskin stuck behind the tip of the penis (paraphimosis)", "लिंग की चमड़ी का पीछे फँस जाना (पैराफिमोसिस)", "लिंगाची त्वचा मागे अडकणे (पॅराफिमोसिस)", "લિંગની ચામડી પાછળ ફસાઈ જવી (પેરાફિમોસિસ)")
t("bladder_spasm", "Discomfort or bladder spasms", "बेचैनी या मूत्राशय में ऐंठन", "अस्वस्थता किंवा मूत्राशयात आकडी", "બેચેની કે મૂત્રાશયમાં ખેંચાણ")
t("retention_after", "Difficulty passing urine after the catheter is removed", "कैथेटर निकालने के बाद पेशाब करने में कठिनाई", "कॅथेटर काढल्यानंतर लघवी करण्यास त्रास", "કેથેટર કાઢ્યા પછી પેશાબ કરવામાં તકલીફ")
t("dental", "Damage to teeth, lips or gums", "दाँत, होंठ या मसूड़ों को चोट", "दात, ओठ किंवा हिरड्यांना इजा", "દાંત, હોઠ કે પેઢાંને ઈજા")
t("sore_throat", "Sore throat or hoarse voice", "गले में खराश या आवाज़ बैठना", "घसा दुखणे किंवा आवाज बसणे", "ગળામાં દુખાવો કે અવાજ બેસી જવો")
t("aspiration", "Stomach contents entering the lungs (aspiration), causing pneumonia",
  "पेट की चीज़ें फेफड़ों में जाना (एस्पिरेशन), जिससे निमोनिया", "पोटातील अन्न/पाणी फुफ्फुसात जाणे (ॲस्पिरेशन), त्यामुळे न्यूमोनिया", "પેટની વસ્તુઓ ફેફસાંમાં જવી (એસ્પિરેશન), જેથી ન્યુમોનિયા")
t("difficult_airway", "Difficult or failed intubation, which may need an emergency surgical airway",
  "नली डालने में कठिनाई या असफलता, आपात सर्जिकल श्वास-मार्ग की ज़रूरत", "नळी घालण्यात अडचण किंवा अपयश, तातडीच्या शस्त्रक्रियेद्वारे श्वासमार्गाची गरज", "નળી નાખવામાં મુશ્કેલી કે નિષ્ફળતા, તાત્કાલિક સર્જિકલ શ્વાસમાર્ગની જરૂર")
t("low_oxygen", "Drop in oxygen level during the procedure", "प्रक्रिया के दौरान ऑक्सीजन का स्तर गिरना", "प्रक्रियेदरम्यान ऑक्सिजनची पातळी कमी होणे", "પ્રક્રિયા દરમિયાન ઓક્સિજનનું સ્તર ઘટવું")
t("oesophageal_intubation", "The tube entering the food pipe instead of the windpipe (checked for and corrected)",
  "नली का श्वास नली के बजाय भोजन नली में जाना (जाँच कर ठीक किया जाता है)", "नळी श्वासनलिकेऐवजी अन्ननलिकेत जाणे (तपासून दुरुस्त केले जाते)", "નળી શ્વાસનળીને બદલે અન્નનળીમાં જવી (તપાસીને સુધારાય છે)")
t("low_bp", "Drop in blood pressure or heart rhythm problems, rarely cardiac arrest",
  "रक्तचाप गिरना या धड़कन की गड़बड़ी, कभी-कभी हृदय गति रुकना", "रक्तदाब कमी होणे किंवा हृदयाच्या ठोक्यांत बिघाड, क्वचित हृदयक्रिया बंद पडणे", "બ્લડ પ્રેશર ઘટવું કે ધબકારામાં ગડબડ, ક્યારેક હૃદય બંધ પડવું")
t("airway_spasm", "Spasm of the voice box or airways", "स्वरयंत्र या श्वास नलियों में ऐंठन", "स्वरयंत्र किंवा श्वासनलिकांमध्ये आकडी", "સ્વરપેટી કે શ્વાસનળીઓમાં ખેંચાણ")
t("vap", "Pneumonia related to the breathing machine", "वेंटिलेटर से जुड़ा निमोनिया", "व्हेंटिलेटरशी संबंधित न्यूमोनिया", "વેન્ટિલેટર સંબંધિત ન્યુમોનિયા")
t("barotrauma", "Lung injury from the breathing machine, including air leak (pneumothorax)",
  "वेंटिलेटर से फेफड़ों को चोट, जिसमें हवा का रिसाव (न्यूमोथोरैक्स)", "व्हेंटिलेटरमुळे फुफ्फुसांना इजा, हवेची गळती (न्युमोथोरॅक्स) यासह", "વેન્ટિલેટરથી ફેફસાંને ઈજા, હવાના લીક (ન્યુમોથોરેક્સ) સહિત")
t("icp_rise", "A rise in pressure inside the head during the procedure", "प्रक्रिया के दौरान सिर के अंदर दबाव बढ़ना", "प्रक्रियेदरम्यान डोक्यातील दाब वाढणे", "પ્રક્રિયા દરમિયાન માથાની અંદર દબાણ વધવું")
t("airway_injury", "Injury to the airway or voice box (vocal cords)", "श्वास मार्ग या स्वरयंत्र (वोकल कॉर्ड) को चोट", "श्वासमार्ग किंवा स्वरयंत्राला (व्होकल कॉर्ड) इजा", "શ્વાસમાર્ગ કે સ્વરપેટી (વોકલ કોર્ડ)ને ઈજા")
t("nose_bleed", "Nose bleed", "नाक से खून आना", "नाकातून रक्त येणे", "નાકમાંથી લોહી આવવું")
t("tube_in_lung", "The tube entering the windpipe or lungs instead of the stomach; its position is checked before use",
  "नली का पेट के बजाय श्वास नली या फेफड़ों में जाना; उपयोग से पहले जाँच की जाती है", "नळी पोटाऐवजी श्वासनलिकेत किंवा फुफ्फुसात जाणे; वापरापूर्वी स्थिती तपासली जाते", "નળી પેટને બદલે શ્વાસનળી કે ફેફસાંમાં જવી; વાપરતાં પહેલાં તપાસ થાય છે")
t("intracranial_tube", "With a skull-base fracture, a nose tube can enter the skull (rare); a mouth tube is used instead",
  "खोपड़ी के आधार के फ्रैक्चर में नाक की नली खोपड़ी के अंदर जा सकती है (दुर्लभ); इसलिए मुँह से नली डाली जाती है", "कवटीच्या तळाच्या फ्रॅक्चरमध्ये नाकातील नळी कवटीत जाऊ शकते (दुर्मीळ); म्हणून तोंडातून नळी घातली जाते", "ખોપરીના તળિયાના ફ્રેક્ચરમાં નાકની નળી ખોપરીમાં જઈ શકે (ભાગ્યે જ); તેથી મોઢેથી નળી નાખવામાં આવે છે")
t("sinusitis", "Sinus infection", "साइनस में संक्रमण", "सायनसमध्ये संसर्ग", "સાઇનસમાં ચેપ")
t("discomfort", "Discomfort or pain during and after the procedure", "प्रक्रिया के दौरान और बाद में बेचैनी या दर्द", "प्रक्रियेदरम्यान व नंतर अस्वस्थता किंवा वेदना", "પ્રક્રિયા દરમિયાન અને પછી બેચેની કે દુખાવો")
t("organ_injury", "Injury to the lung, liver, spleen or heart", "फेफड़े, लीवर, तिल्ली या दिल को चोट", "फुफ्फुस, यकृत, प्लीहा किंवा हृदयाला इजा", "ફેફસાં, લીવર, બરોળ કે હૃદયને ઈજા")
t("empyema", "Infection in the chest cavity (empyema)", "छाती की गुहा में मवाद (एम्पाइमा)", "छातीच्या पोकळीत पू (एम्पायमा)", "છાતીના પોલાણમાં પરુ (એમ્પાયમા)")
t("reexpansion", "Fluid in the lung after it re-expands (re-expansion oedema)", "फेफड़ा फैलने के बाद उसमें पानी आना", "फुफ्फुस प्रसरण पावल्यानंतर त्यात पाणी येणे", "ફેફસું ફૂલ્યા પછી તેમાં પાણી આવવું")
t("drain_dislodge", "The drain may fall out or block", "ड्रेन का निकल जाना या बंद होना", "ड्रेन निघणे किंवा बंद होणे", "ડ્રેન નીકળી જવો કે બંધ થવો")
t("citrate", "Tingling, cramps or low calcium from the anticoagulant used", "उपयोग की गई खून पतला करने वाली दवा से झुनझुनी, ऐंठन या कैल्शियम कम होना", "वापरलेल्या रक्त पातळ करणाऱ्या औषधामुळे मुंग्या, पेटके किंवा कॅल्शियम कमी होणे", "વપરાયેલી લોહી પાતળું કરતી દવાથી ઝણઝણાટી, ખેંચાણ કે કેલ્શિયમ ઘટવું")
t("replacement_reaction", "Reaction to the replacement plasma or albumin (fever, rash, rarely severe allergy)",
  "बदले गए प्लाज़्मा या एल्ब्यूमिन से प्रतिक्रिया (बुखार, चकत्ते, कभी गंभीर एलर्जी)", "बदललेल्या प्लाझ्मा किंवा अल्ब्युमिनची प्रतिक्रिया (ताप, पुरळ, क्वचित गंभीर ॲलर्जी)", "બદલેલા પ્લાઝ્મા કે આલ્બ્યુમિનથી પ્રતિક્રિયા (તાવ, ફોલ્લીઓ, ક્યારેક ગંભીર એલર્જી)")
t("clotting_low", "Bleeding tendency from loss of clotting factors", "थक्का बनाने वाले तत्व कम होने से खून बहने की प्रवृत्ति", "रक्त गोठवणारे घटक कमी झाल्याने रक्तस्रावाची प्रवृत्ती", "લોહી જામવાનાં તત્ત્વો ઘટવાથી લોહી વહેવાની વૃત્તિ")
t("electrolyte", "Changes in blood salts (such as potassium or calcium)", "खून के लवणों (जैसे पोटैशियम, कैल्शियम) में बदलाव", "रक्तातील क्षारांमध्ये (उदा. पोटॅशियम, कॅल्शियम) बदल", "લોહીના ક્ષારો (જેમ કે પોટેશિયમ, કેલ્શિયમ)માં ફેરફાર")
t("blood_reaction", "Reaction to the blood (fever, chills, rash; rarely severe)", "खून चढ़ाने से प्रतिक्रिया (बुखार, कँपकँपी, चकत्ते; कभी गंभीर)", "रक्त दिल्याने प्रतिक्रिया (ताप, थंडी, पुरळ; क्वचित गंभीर)", "લોહી ચઢાવવાથી પ્રતિક્રિયા (તાવ, ધ્રુજારી, ફોલ્લીઓ; ક્યારેક ગંભીર)")
t("infection_transmission", "Very small risk of infection from donated blood (such as hepatitis or HIV)",
  "दान किए गए खून से संक्रमण का बहुत कम खतरा (जैसे हेपेटाइटिस या एचआईवी)", "दान केलेल्या रक्तातून संसर्गाचा अत्यल्प धोका (उदा. हिपॅटायटिस किंवा एचआयव्ही)", "દાનમાં મળેલા લોહીથી ચેપનું ખૂબ ઓછું જોખમ (જેમ કે હિપેટાઇટિસ કે HIV)")
t("fluid_overload", "Fluid overload, causing breathlessness", "शरीर में अधिक तरल से सांस फूलना", "शरीरात जास्त द्रव साचून धाप लागणे", "શરીરમાં વધુ પ્રવાહીથી શ્વાસ ચડવો")
t("trali", "Rare lung reaction causing sudden breathlessness (TRALI)", "फेफड़ों की दुर्लभ प्रतिक्रिया से अचानक सांस फूलना (TRALI)", "फुफ्फुसांची दुर्मीळ प्रतिक्रिया, अचानक धाप लागणे (TRALI)", "ફેફસાંની દુર્લભ પ્રતિક્રિયાથી અચાનક શ્વાસ ચડવો (TRALI)")

# ======================= v0.15 =======================
t("total_hearing_loss", "Complete, permanent hearing loss on the operated side; expected with this approach (total sensorineural hearing loss)",
  "ऑपरेशन वाली तरफ सुनने की क्षमता पूरी तरह और स्थायी रूप से जाना; इस तरीके में यह अपेक्षित है", "शस्त्रक्रियेच्या बाजूला ऐकू येणे पूर्णपणे व कायमचे जाणे; या पद्धतीत हे अपेक्षित आहे", "ઓપરેશનવાળી બાજુ સાંભળવાની શક્તિ સંપૂર્ણ અને કાયમી રીતે જવી; આ પદ્ધતિમાં આ અપેક્ષિત છે")
t("tinnitus", "Ringing or noise in the ear (tinnitus)", "कान में घंटी या आवाज़ सुनाई देना", "कानात घंटी किंवा आवाज ऐकू येणे", "કાનમાં ઘંટડી કે અવાજ સંભળાવો")
t("fat_graft_site", "Bruising, fluid collection or infection where fat was taken from the abdomen (donor site complication)",
  "पेट में जहाँ से चर्बी ली गई वहाँ नील, पानी जमा होना या संक्रमण", "पोटातून चरबी घेतलेल्या जागी काळेनिळे होणे, पाणी साचणे किंवा संसर्ग", "પેટમાંથી ચરબી લીધેલી જગ્યાએ ભૂરાશ, પ્રવાહી ભેગું થવું કે ચેપ")
t("taste_change", "Change in taste on one side of the tongue (taste disturbance)", "जीभ के एक तरफ स्वाद में बदलाव", "जिभेच्या एका बाजूला चवीत बदल", "જીભની એક બાજુ સ્વાદમાં ફેરફાર")
