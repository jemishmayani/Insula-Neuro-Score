# -*- coding: utf-8 -*-
"""v0.20 expansion: complications needed by the added procedures (same format as terms.py).
English: simple words first, clinical term last in brackets (appended to Hindi/Marathi/Gujarati by the build).
All non-English wording is drafted for the app and needs review by native-speaking clinicians."""
from terms import t

# ---- devices, stimulators, pumps ----
t("device_battery", "The battery will need replacing in a minor operation every few years (battery replacement)",
  "कुछ वर्षों में बैटरी बदलने के लिए छोटा ऑपरेशन करना पड़ेगा", "काही वर्षांनी बॅटरी बदलण्यासाठी छोटी शस्त्रक्रिया करावी लागेल", "થોડાં વર્ષે બેટરી બદલવા માટે નાનું ઓપરેશન કરવું પડશે")
t("lead_migration", "The wire (lead) may move, so the treatment stops working and the lead must be repositioned (lead migration)",
  "तार (लीड) अपनी जगह से खिसक सकता है, जिससे इलाज काम करना बंद कर दे और उसे फिर से ठीक जगह लगाना पड़े",
  "तार (लीड) जागेवरून सरकू शकते, त्यामुळे उपचार काम करणे थांबेल व ती पुन्हा योग्य जागी बसवावी लागेल",
  "તાર (લીડ) પોતાની જગ્યાએથી ખસી શકે, જેથી સારવાર કામ કરતી બંધ થાય અને તેને ફરી યોગ્ય જગ્યાએ મૂકવો પડે")
t("voice_change", "Hoarse voice, cough or a tickle in the throat while the stimulator is on (voice change)",
  "स्टिमुलेटर चालू होने पर आवाज़ बैठना, खाँसी या गले में खराश", "स्टिम्युलेटर चालू असताना आवाज बसणे, खोकला किंवा घशात खवखव", "સ્ટિમ્યુલેટર ચાલુ હોય ત્યારે અવાજ બેસી જવો, ઉધરસ કે ગળામાં ખરાશ")
t("vocal_cord", "Weakness of a vocal cord, causing a hoarse voice or difficulty swallowing (vocal cord palsy)",
  "स्वर-तंत्री में कमज़ोरी, जिससे आवाज़ बैठना या निगलने में तकलीफ़", "स्वरतंतूत अशक्तपणा, त्यामुळे आवाज बसणे किंवा गिळण्यास त्रास", "સ્વરતંતુમાં નબળાઈ, જેથી અવાજ બેસી જવો કે ગળવામાં તકલીફ")
t("pump_malfunction", "The pump or its tube may fail, block or disconnect, needing surgery (pump or catheter malfunction)",
  "पंप या उसकी नली खराब, बंद या अलग हो सकती है, जिसके लिए ऑपरेशन करना पड़े", "पंप किंवा त्याची नळी बिघडू, बंद पडू किंवा निसटू शकते, त्यासाठी शस्त्रक्रिया करावी लागेल",
  "પંપ કે તેની નળી બગડી, બંધ કે છૂટી પડી શકે, જેના માટે ઓપરેશન કરવું પડે")
t("baclofen_withdrawal", "Sudden stopping of the medicine if the pump fails or runs empty: high fever, severe stiffness, confusion; this is an emergency (baclofen withdrawal)",
  "पंप बंद होने या दवा खत्म होने पर दवा अचानक रुक जाना: तेज़ बुखार, बहुत अकड़न, भ्रम; यह आपातकाल है",
  "पंप बिघडल्यास किंवा औषध संपल्यास औषध अचानक थांबणे: जास्त ताप, तीव्र ताठरपणा, गोंधळ; ही आणीबाणी आहे",
  "પંપ બંધ થાય કે દવા ખૂટે તો દવા અચાનક બંધ થવી: તીવ્ર તાવ, ખૂબ જડતા, મૂંઝવણ; આ ઇમરજન્સી છે")
t("baclofen_overdose", "Too much medicine: drowsiness, floppy muscles, slow breathing (baclofen overdose)",
  "दवा ज़्यादा हो जाना: नींद, मांसपेशियाँ ढीली पड़ना, साँस धीमी होना", "औषध जास्त होणे: झोप येणे, स्नायू सैल पडणे, श्वास मंदावणे", "દવા વધારે થવી: ઘેન, સ્નાયુઓ ઢીલા પડવા, શ્વાસ ધીમો થવો")
t("refill_needed", "Regular hospital visits to refill the pump, for as long as it is used (pump refills)",
  "जब तक पंप लगा है, उसे भरवाने के लिए नियमित रूप से अस्पताल आना होगा", "पंप वापरला जात आहे तोपर्यंत तो भरण्यासाठी नियमितपणे रुग्णालयात यावे लागेल", "પંપ રહે ત્યાં સુધી તેને ભરાવવા નિયમિત હોસ્પિટલ આવવું પડશે")
t("trial_fail", "The trial may show that the treatment does not help enough; the permanent device is then not implanted (unsuccessful trial)",
  "ट्रायल में पर्याप्त फ़ायदा न दिखे, तो स्थायी उपकरण नहीं लगाया जाएगा", "ट्रायलमध्ये पुरेसा फायदा न दिसल्यास कायमचे उपकरण बसवले जाणार नाही", "ટ્રાયલમાં પૂરતો ફાયદો ન દેખાય તો કાયમી ઉપકરણ મૂકવામાં નહીં આવે")
t("mri_limits", "Some MRI scans may not be possible, or only under special conditions (MRI restrictions)",
  "कुछ MRI जाँचें संभव नहीं होंगी, या केवल विशेष शर्तों पर होंगी", "काही MRI तपासण्या करता येणार नाहीत, किंवा फक्त विशेष अटींवर करता येतील", "કેટલીક MRI તપાસ શક્ય નહીં બને, કે ફક્ત ખાસ શરતો હેઠળ થશે")
# ---- epilepsy and functional surgery ----
t("language_memory", "Difficulty finding words or remembering, temporary or permanent (language or memory decline)",
  "शब्द ढूँढने या याद रखने में कठिनाई, अस्थायी या स्थायी", "शब्द आठवण्यात किंवा लक्षात ठेवण्यात अडचण, तात्पुरती किंवा कायमची", "શબ્દ શોધવામાં કે યાદ રાખવામાં તકલીફ, થોડા સમય માટે કે કાયમી")
t("disconnection", "Problems coordinating the two sides of the body, or with speech, usually temporary (disconnection syndrome)",
  "शरीर के दोनों हिस्सों के तालमेल या बोलने में कठिनाई, आमतौर पर अस्थायी", "शरीराच्या दोन्ही बाजूंच्या समन्वयात किंवा बोलण्यात अडचण, साधारणपणे तात्पुरती", "શરીરની બંને બાજુના તાલમેલ કે બોલવામાં તકલીફ, સામાન્ય રીતે થોડા સમય માટે")
t("hemiparesis_expected", "Weakness of one side of the body and loss of half of the field of vision; often present already and expected after surgery (hemiparesis / hemianopia)",
  "शरीर के एक तरफ़ कमज़ोरी और आधे दृष्टि-क्षेत्र का चले जाना; अक्सर पहले से होता है और ऑपरेशन के बाद अपेक्षित है",
  "शरीराच्या एका बाजूला अशक्तपणा व अर्धे दृष्टिक्षेत्र जाणे; अनेकदा आधीपासून असते आणि शस्त्रक्रियेनंतर अपेक्षित आहे",
  "શરીરની એક બાજુ નબળાઈ અને અડધું દૃષ્ટિ-ક્ષેત્ર જતું રહેવું; ઘણી વાર પહેલેથી હોય છે અને ઓપરેશન પછી અપેક્ષિત છે")
t("speech_swallow", "Slurred speech or difficulty swallowing (dysarthria / dysphagia)",
  "बोली लड़खड़ाना या निगलने में तकलीफ़", "बोलणे अडखळणे किंवा गिळण्यास त्रास", "બોલવામાં લથડાટ કે ગળવામાં તકલીફ")
t("gait", "Unsteady walking or poor balance (gait disturbance)", "चलने में लड़खड़ाहट या संतुलन की कमी", "चालताना अडखळणे किंवा तोल जाणे", "ચાલવામાં લથડાટ કે સંતુલનની ઊણપ")
t("scalp_heating", "Scalp discomfort, heat or headache during the focused ultrasound treatment (scalp heating)",
  "फोकस्ड अल्ट्रासाउंड इलाज के दौरान सिर की त्वचा में गर्मी, बेचैनी या सिरदर्द", "फोकस्ड अल्ट्रासाउंड उपचारादरम्यान डोक्याच्या त्वचेत उष्णता, अस्वस्थता किंवा डोकेदुखी",
  "ફોકસ્ડ અલ્ટ્રાસાઉન્ડ સારવાર દરમિયાન માથાની ચામડીમાં ગરમી, અસુવિધા કે માથાનો દુખાવો")
t("awake_discomfort", "Discomfort, anxiety or pain while awake during part of the operation (intraoperative discomfort)",
  "ऑपरेशन के कुछ हिस्से में जागते समय बेचैनी, घबराहट या दर्द", "शस्त्रक्रियेच्या काही भागात जागे असताना अस्वस्थता, भीती किंवा वेदना", "ઓપરેશનના થોડા ભાગમાં જાગતા હોઈએ ત્યારે અસુવિધા, ગભરાટ કે દુખાવો")
t("convert_ga", "Change to full general anaesthesia if needed (conversion to general anaesthesia)",
  "ज़रूरत पड़ने पर पूरी बेहोशी देनी पड़ सकती है", "गरज पडल्यास पूर्ण भूल द्यावी लागू शकते", "જરૂર પડે તો સંપૂર્ણ બેભાન કરવું પડી શકે")
t("intraop_seizure", "A fit during the operation, usually stopped quickly (intraoperative seizure)",
  "ऑपरेशन के दौरान दौरा (झटका) आना, जो आमतौर पर जल्दी रोक दिया जाता है", "शस्त्रक्रियेदरम्यान झटका येणे, जो साधारणपणे लवकर थांबवला जातो", "ઓપરેશન દરમિયાન આંચકી આવવી, જે સામાન્ય રીતે ઝડપથી રોકી દેવાય છે")
# ---- radiosurgery, laser, oncology ----
t("radiation_swelling", "Swelling of the brain around the treated area, causing headache or worse symptoms, usually treated with medicines (radiation-induced oedema)",
  "इलाज वाली जगह के आसपास दिमाग में सूजन, जिससे सिरदर्द या लक्षण बढ़ें; आमतौर पर दवाओं से ठीक", "उपचार केलेल्या भागाभोवती मेंदूला सूज, त्यामुळे डोकेदुखी किंवा लक्षणे वाढणे; साधारणपणे औषधांनी बरी",
  "સારવારવાળી જગ્યાની આસપાસ મગજમાં સોજો, જેથી માથાનો દુખાવો કે લક્ષણો વધે; સામાન્ય રીતે દવાથી મટે")
t("radionecrosis", "Damage to brain tissue from radiation, appearing months later (radiation necrosis)",
  "विकिरण (रेडिएशन) से महीनों बाद दिमाग के ऊतक को नुकसान", "किरणोत्सर्गामुळे काही महिन्यांनी मेंदूच्या ऊतीला इजा", "કિરણોત્સર્ગથી મહિનાઓ પછી મગજની પેશીને નુકસાન")
t("frame_pins", "Pain, swelling or a small bleed where the head frame is fixed (pin-site complications)",
  "सिर का फ्रेम लगाने की जगह पर दर्द, सूजन या थोड़ा खून आना", "डोक्याची फ्रेम बसवलेल्या जागी वेदना, सूज किंवा थोडे रक्त येणे", "માથાની ફ્રેમ લગાવવાની જગ્યાએ દુખાવો, સોજો કે થોડું લોહી નીકળવું")
t("radiation_tiredness", "Tiredness, nausea or headache for a few days (acute radiation effects)",
  "कुछ दिनों तक थकान, जी मिचलाना या सिरदर्द", "काही दिवस थकवा, मळमळ किंवा डोकेदुखी", "થોડા દિવસ થાક, ઊબકા કે માથાનો દુખાવો")
t("delayed_response", "The treatment takes months to years to show its effect on the lesion (delayed response)",
  "बीमारी पर इलाज का असर दिखने में महीनों से वर्षों तक लग सकते हैं", "आजारावर उपचाराचा परिणाम दिसायला काही महिने ते वर्षे लागू शकतात", "બીમારી પર સારવારની અસર દેખાવામાં મહિનાઓથી વર્ષો લાગી શકે")
t("brain_swelling", "Brain swelling, which may need medicines or, rarely, further surgery (cerebral oedema)",
  "दिमाग में सूजन, जिसके लिए दवाएँ या कभी-कभी दोबारा ऑपरेशन की ज़रूरत पड़े", "मेंदूला सूज, त्यासाठी औषधे किंवा क्वचित पुन्हा शस्त्रक्रिया लागू शकते", "મગજમાં સોજો, જેના માટે દવાઓ કે ક્યારેક ફરી ઓપરેશનની જરૂર પડે")
t("upgaze", "Difficulty looking upwards, or double vision (Parinaud's syndrome)", "ऊपर देखने में कठिनाई या दोहरा दिखना", "वर पाहण्यात अडचण किंवा दुहेरी दिसणे", "ઉપર જોવામાં તકલીફ કે બેવડું દેખાવું")
t("double_vision", "Double vision from weakness of a nerve that moves the eye, usually temporary (diplopia)",
  "आँख घुमाने वाली नस की कमज़ोरी से दोहरा दिखना, आमतौर पर अस्थायी", "डोळा फिरवणाऱ्या नसेच्या अशक्तपणामुळे दुहेरी दिसणे, साधारणपणे तात्पुरते", "આંખ ફેરવતી નસની નબળાઈથી બેવડું દેખાવું, સામાન્ય રીતે થોડા સમય માટે")
# ---- skull base and orbit ----
t("frontal_branch", "Weakness of the forehead, so the eyebrow cannot be raised on one side (frontal nerve palsy)",
  "माथे में कमज़ोरी, जिससे एक तरफ़ की भौंह न उठे", "कपाळात अशक्तपणा, त्यामुळे एका बाजूची भुवई उचलता न येणे", "કપાળમાં નબળાઈ, જેથી એક બાજુની ભ્રમર ઊંચી ન થાય")
t("jaw_temple", "Jaw pain, difficulty opening the mouth, or a hollow at the temple (temporalis muscle atrophy)",
  "जबड़े में दर्द, मुँह खोलने में कठिनाई, या कनपटी का धँस जाना", "जबड्यात वेदना, तोंड उघडण्यास अडचण, किंवा कानशिलाजवळ खोलगटपणा", "જડબામાં દુખાવો, મોં ખોલવામાં તકલીફ, કે લમણું બેસી જવું")
t("orbital_bleed", "Bleeding behind the eye, which can threaten sight and need urgent surgery (orbital haematoma)",
  "आँख के पीछे खून जमा होना, जिससे दृष्टि को खतरा हो और तुरंत ऑपरेशन की ज़रूरत पड़े", "डोळ्यामागे रक्त साचणे, त्यामुळे दृष्टीला धोका व तातडीने शस्त्रक्रियेची गरज",
  "આંખની પાછળ લોહી જમા થવું, જેથી દૃષ્ટિને જોખમ અને તાત્કાલિક ઓપરેશનની જરૂર")
# ---- vascular and endovascular ----
t("cranial_nerve_neck", "Injury to nerves in the neck, causing hoarseness, tongue weakness or drooping at the corner of the mouth, usually temporary (cranial nerve injury)",
  "गर्दन की नसों में चोट, जिससे आवाज़ बैठना, जीभ में कमज़ोरी या मुँह का कोना झुकना; आमतौर पर अस्थायी",
  "मानेतील नसांना इजा, त्यामुळे आवाज बसणे, जिभेत अशक्तपणा किंवा तोंडाचा कोपरा वाकडा होणे; साधारणपणे तात्पुरते",
  "ગરદનની નસોમાં ઈજા, જેથી અવાજ બેસી જવો, જીભમાં નબળાઈ કે મોંનો ખૂણો નમી જવો; સામાન્ય રીતે થોડા સમય માટે")
t("hyperperfusion", "Headache, fits or bleeding from a sudden rise in blood flow to the brain (hyperperfusion syndrome)",
  "दिमाग में खून का बहाव अचानक बढ़ने से सिरदर्द, दौरे या रक्तस्राव", "मेंदूतील रक्तप्रवाह अचानक वाढल्याने डोकेदुखी, झटके किंवा रक्तस्राव", "મગજમાં અચાનક લોહીનો પ્રવાહ વધવાથી માથાનો દુખાવો, આંચકી કે રક્તસ્રાવ")
t("restenosis", "The artery may narrow again later (restenosis)", "धमनी बाद में फिर से सँकरी हो सकती है", "धमनी नंतर पुन्हा अरुंद होऊ शकते", "ધમની પછીથી ફરી સાંકડી થઈ શકે")
t("stent_thrombosis", "The stent may block or narrow, or a clot may form in it (stent thrombosis)",
  "स्टेंट बंद या सँकरा हो सकता है, या उसमें थक्का बन सकता है", "स्टेंट बंद किंवा अरुंद होऊ शकतो, किंवा त्यात गुठळी होऊ शकते", "સ્ટેન્ટ બંધ કે સાંકડો થઈ શકે, કે તેમાં ગઠ્ઠો બની શકે")
t("antiplatelet_bleed", "Bleeding from the blood-thinning medicines that must be taken afterwards (antiplatelet-related bleeding)",
  "बाद में ज़रूरी खून पतला करने वाली दवाओं से रक्तस्राव", "नंतर घ्याव्या लागणाऱ्या रक्त पातळ करणाऱ्या औषधांमुळे रक्तस्राव", "પછીથી લેવી પડતી લોહી પાતળું કરતી દવાઓથી રક્તસ્રાવ")
t("graft_occlusion", "The bypass may block (graft occlusion)", "बायपास (ग्राफ्ट) बंद हो सकता है", "बायपास (ग्राफ्ट) बंद होऊ शकतो", "બાયપાસ (ગ્રાફ્ટ) બંધ થઈ શકે")
t("scalp_healing", "Poor healing of the scalp because its artery is used for the bypass (scalp necrosis)",
  "बायपास के लिए सिर की चमड़ी की धमनी इस्तेमाल होने से घाव ठीक से न भरना", "बायपाससाठी डोक्याच्या त्वचेतील धमनी वापरल्याने जखम नीट न भरणे", "બાયપાસ માટે માથાની ચામડીની ધમની વપરાતાં ઘા બરાબર ન રૂઝાવો")
t("residual_lesion", "Part of the lesion may remain or grow back, needing further treatment (residual lesion)",
  "बीमारी का कुछ हिस्सा रह जाना या फिर से बढ़ना, जिसके लिए आगे इलाज", "आजाराचा काही भाग राहणे किंवा पुन्हा वाढणे, त्यासाठी पुढील उपचार", "બીમારીનો થોડો ભાગ રહી જવો કે ફરી વધવો, જેના માટે આગળ સારવાર")
t("venous_infarct", "Blockage of a draining vein, causing swelling or bleeding in the brain or spinal cord (venous infarction)",
  "खून वापस ले जाने वाली शिरा बंद होने से दिमाग या रीढ़ की नस में सूजन या रक्तस्राव", "रक्त परत नेणारी शिरा बंद झाल्याने मेंदूत किंवा मणक्यातील मुख्य नसेत सूज किंवा रक्तस्राव",
  "લોહી પાછું લઈ જતી શિરા બંધ થવાથી મગજ કે કરોડરજ્જુમાં સોજો કે રક્તસ્રાવ")
t("nontarget_embolism", "The material used to block the vessel may reach a normal vessel, causing stroke, nerve weakness or loss of vision (non-target embolisation)",
  "नस बंद करने वाली दवा किसी सामान्य नस में पहुँचकर लकवा, नस की कमज़ोरी या दृष्टि जाना", "रक्तवाहिनी बंद करण्याचे औषध सामान्य रक्तवाहिनीत जाऊन पक्षाघात, नसेचा अशक्तपणा किंवा दृष्टी जाणे",
  "નસ બંધ કરતી દવા સામાન્ય નસમાં પહોંચી લકવો, નસની નબળાઈ કે દૃષ્ટિ જવી")
# ---- CSF ----
t("inconclusive_test", "The test may not show a clear benefit, even though surgery might still help (inconclusive test)",
  "जाँच से साफ़ फ़ायदा न दिखे, जबकि ऑपरेशन से फिर भी लाभ हो सकता है", "चाचणीतून स्पष्ट फायदा न दिसणे, तरीही शस्त्रक्रियेने फायदा होऊ शकतो", "તપાસમાં સ્પષ્ટ ફાયદો ન દેખાય, છતાં ઓપરેશનથી ફાયદો થઈ શકે")
t("negative_exploration", "No collection may be found, and further scans or surgery may be needed (negative exploration)",
  "खून का जमाव न मिले, और आगे जाँच या ऑपरेशन की ज़रूरत पड़े", "रक्ताचा साठा न सापडणे, आणि पुढील तपासणी किंवा शस्त्रक्रियेची गरज पडणे", "લોહીનો જથ્થો ન મળે, અને આગળ તપાસ કે ઓપરેશનની જરૂર પડે")
t("implant_exposure", "The implant may come through the skin or become infected, needing removal (implant exposure)",
  "इम्प्लांट त्वचा से बाहर दिखने लगे या उसमें संक्रमण हो, जिससे उसे निकालना पड़े", "इम्प्लांट त्वचेतून बाहेर दिसू लागणे किंवा त्याला संसर्ग होऊन तो काढावा लागणे", "ઇમ્પ્લાન્ટ ચામડીમાંથી બહાર દેખાવા લાગે કે તેમાં ચેપ લાગે, જેથી તેને કાઢવું પડે")
# ---- spine ----
t("ileus", "The bowel may stop working for a few days, causing bloating and vomiting (ileus)",
  "कुछ दिनों के लिए आँतें काम करना बंद कर दें, जिससे पेट फूलना और उल्टी", "काही दिवस आतड्यांचे काम थांबणे, त्यामुळे पोट फुगणे व उलट्या", "થોડા દિવસ આંતરડાં કામ કરતાં બંધ થાય, જેથી પેટ ફૂલવું અને ઉલટી")
t("hernia", "A bulge at the abdominal wound later (incisional hernia)", "बाद में पेट के घाव की जगह उभार आना", "नंतर पोटाच्या जखमेच्या जागी फुगवटा येणे", "પછીથી પેટના ઘાની જગ્યાએ ઊપસવું")
t("ureter", "Injury to the tube from the kidney to the bladder (ureteric injury)", "गुर्दे से मूत्राशय तक जाने वाली नली में चोट", "मूत्रपिंडापासून मूत्राशयापर्यंतच्या नळीला इजा", "કિડનીથી મૂત્રાશય સુધીની નળીમાં ઈજા")
t("thigh_symptoms", "Numbness, pain or weakness in the front of the thigh, usually improving (lumbar plexus irritation)",
  "जाँघ के आगे के हिस्से में सुन्नपन, दर्द या कमज़ोरी, आमतौर पर ठीक हो जाती है", "मांडीच्या पुढच्या भागात बधिरपणा, वेदना किंवा अशक्तपणा, साधारणपणे बरा होतो", "સાથળના આગળના ભાગમાં ખાલી ચડવી, દુખાવો કે નબળાઈ, સામાન્ય રીતે મટી જાય છે")
t("hip_flexion", "Weakness lifting the leg at the hip, usually temporary (psoas weakness)", "कूल्हे से पैर उठाने में कमज़ोरी, आमतौर पर अस्थायी", "कमरेपासून पाय उचलण्यात अशक्तपणा, साधारणपणे तात्पुरता", "થાપાથી પગ ઊંચો કરવામાં નબળાઈ, સામાન્ય રીતે થોડા સમય માટે")
t("chest_tube", "A tube in the chest may be needed for a few days (chest drain)", "कुछ दिनों के लिए छाती में नली लगानी पड़ सकती है", "काही दिवस छातीत नळी ठेवावी लागू शकते", "થોડા દિવસ માટે છાતીમાં નળી મૂકવી પડી શકે")
t("intercostal_pain", "Pain or numbness along the ribs near the wound (intercostal neuralgia)", "घाव के पास पसलियों के साथ-साथ दर्द या सुन्नपन", "जखमेजवळ बरगड्यांच्या बाजूने वेदना किंवा बधिरपणा", "ઘા પાસે પાંસળીઓની સાથે દુખાવો કે ખાલી ચડવી")
# ---- peripheral nerve ----
t("elbow_stiffness", "Stiffness of the elbow, usually temporary (elbow stiffness)", "कोहनी में अकड़न, आमतौर पर अस्थायी", "कोपरात ताठरपणा, साधारणपणे तात्पुरता", "કોણીમાં જડતા, સામાન્ય રીતે થોડા સમય માટે")
t("foot_nerve", "Nerve injury causing numbness or weakness of the sole of the foot (tibial nerve injury)", "नस में चोट से पैर के तलवे में सुन्नपन या कमज़ोरी", "नसेला इजा होऊन तळपायात बधिरपणा किंवा अशक्तपणा", "નસમાં ઈજાથી પગના તળિયામાં ખાલી ચડવી કે નબળાઈ")
t("brachial_plexus_injury", "Injury to the nerves of the arm, causing weakness or numbness of the arm or hand (brachial plexus injury)",
  "हाथ की नसों के जाल में चोट, जिससे बाँह या हाथ में कमज़ोरी या सुन्नपन", "हाताच्या नसांच्या जाळ्याला इजा, त्यामुळे बाहू किंवा हातात अशक्तपणा किंवा बधिरपणा", "હાથની નસોના જાળમાં ઈજા, જેથી બાવડા કે હાથમાં નબળાઈ કે ખાલી ચડવી")
t("chyle_leak", "Leak of lymph fluid in the neck (chyle leak)", "गर्दन में लसीका द्रव का रिसाव", "मानेत लसिका द्रवाची गळती", "ગરદનમાં લસિકા પ્રવાહીનું ઝરવું")
t("diaphragm", "Weakness of the breathing muscle on one side (phrenic nerve palsy)", "एक तरफ़ साँस की मांसपेशी (डायाफ्राम) में कमज़ोरी", "एका बाजूच्या श्वसनाच्या स्नायूत (डायाफ्राम) अशक्तपणा", "એક બાજુના શ્વાસના સ્નાયુ (ડાયાફ્રામ)માં નબળાઈ")
t("donor_deficit", "Weakness or numbness where a nerve or graft was taken (donor-site deficit)", "जहाँ से नस (ग्राफ्ट) ली गई वहाँ कमज़ोरी या सुन्नपन", "जिथून नस (ग्राफ्ट) घेतली तिथे अशक्तपणा किंवा बधिरपणा", "જ્યાંથી નસ (ગ્રાફ્ટ) લીધી ત્યાં નબળાઈ કે ખાલી ચડવી")
t("slow_recovery", "Recovery is slow (months to years) and may be partial (incomplete recovery)", "सुधार धीरे होता है (महीनों से वर्षों तक) और अधूरा हो सकता है", "सुधारणा हळूहळू होते (काही महिने ते वर्षे) आणि अपूर्ण असू शकते", "સુધારો ધીમો થાય છે (મહિનાઓથી વર્ષો) અને અધૂરો રહી શકે")
# ---- paediatric ----
t("development_delay", "Delay in the child's development, often from the condition itself (developmental delay)", "बच्चे के विकास में देरी, अक्सर बीमारी के कारण ही", "बाळाच्या विकासात उशीर, अनेकदा आजारामुळेच", "બાળકના વિકાસમાં વિલંબ, ઘણી વાર બીમારીને કારણે જ")
t("helmet", "Wearing a moulding helmet for several months, or a second operation to remove the springs (helmet therapy / spring removal)",
  "कई महीनों तक हेलमेट पहनना, या स्प्रिंग निकालने के लिए दूसरा ऑपरेशन", "अनेक महिने हेल्मेट घालणे, किंवा स्प्रिंग काढण्यासाठी दुसरी शस्त्रक्रिया", "ઘણા મહિના હેલ્મેટ પહેરવું, કે સ્પ્રિંગ કાઢવા બીજું ઓપરેશન")
t("hypothalamic", "Hormone or body-temperature problems from irritation of the deep brain centres, usually temporary (hypothalamic dysfunction)",
  "दिमाग के गहरे केंद्रों पर असर से हार्मोन या शरीर के तापमान की समस्या, आमतौर पर अस्थायी", "मेंदूच्या खोल केंद्रांवर परिणाम होऊन संप्रेरक किंवा शरीराच्या तापमानाच्या समस्या, साधारणपणे तात्पुरत्या",
  "મગજનાં ઊંડાં કેન્દ્રો પર અસરથી હોર્મોન કે શરીરના તાપમાનની તકલીફ, સામાન્ય રીતે થોડા સમય માટે")
# ---- critical care ----
t("convert_open", "The procedure may need to change to an open surgical tracheostomy (conversion to open)",
  "प्रक्रिया को खुले ऑपरेशन वाली ट्रेकियोस्टॉमी में बदलना पड़ सकता है", "प्रक्रिया उघड्या शस्त्रक्रियेच्या ट्रेकिओस्टॉमीमध्ये बदलावी लागू शकते", "પ્રક્રિયાને ખુલ્લા ઓપરેશનવાળી ટ્રેકિયોસ્ટોમીમાં ફેરવવી પડી શકે")
# ---- neurology tests and injections ----
t("electrode_skin", "Mild redness, itching or marks on the skin from the electrodes or glue (skin irritation)",
  "इलेक्ट्रोड या गोंद से त्वचा पर हल्की लालिमा, खुजली या निशान", "इलेक्ट्रोड किंवा गोंदामुळे त्वचेवर हलकी लाली, खाज किंवा खुणा", "ઇલેક્ટ્રોડ કે ગુંદરથી ચામડી પર હળવી લાલાશ, ખંજવાળ કે નિશાન")
t("provoked_seizure", "A fit may be triggered by flashing lights, deep breathing or lack of sleep during the test (provoked seizure)",
  "जाँच के दौरान चमकती रोशनी, गहरी साँस या नींद की कमी से दौरा आ सकता है", "चाचणीदरम्यान चमकणारा प्रकाश, दीर्घ श्वसन किंवा झोपेच्या अभावामुळे झटका येऊ शकतो", "તપાસ દરમિયાન ઝબકતો પ્રકાશ, ઊંડા શ્વાસ કે ઊંઘની ઊણપથી આંચકી આવી શકે")
t("seizure_injury", "Medicines may be reduced to record fits; a fit may cause a fall or injury, or a long fit needing emergency treatment (seizure-related injury / status epilepticus)",
  "दौरे रिकॉर्ड करने के लिए दवाएँ कम की जा सकती हैं; दौरे से गिरना, चोट, या लंबा दौरा जिसके लिए आपात इलाज",
  "झटके नोंदवण्यासाठी औषधे कमी केली जाऊ शकतात; झटक्यामुळे पडणे, इजा, किंवा दीर्घ झटका ज्यासाठी तातडीचे उपचार",
  "આંચકી નોંધવા દવાઓ ઘટાડી શકાય; આંચકીથી પડી જવું, ઈજા, કે લાંબી આંચકી જેના માટે ઇમરજન્સી સારવાર")
t("needle_infection", "Infection where a needle was inserted, rare (local infection)", "सुई वाली जगह पर संक्रमण, दुर्लभ", "सुईच्या जागी संसर्ग, क्वचित", "સોયની જગ્યાએ ચેપ, ભાગ્યે જ")
t("sleep_lab", "Difficulty sleeping in the sleep laboratory, which may make the test less accurate (first-night effect)",
  "स्लीप लैब में नींद न आना, जिससे जाँच कम सटीक हो सकती है", "स्लीप लॅबमध्ये झोप न लागणे, त्यामुळे चाचणी कमी अचूक होऊ शकते", "સ્લીપ લેબમાં ઊંઘ ન આવવી, જેથી તપાસ ઓછી ચોક્કસ થઈ શકે")
t("excess_weakness", "Too much weakness of the injected or nearby muscles, lasting weeks (excess weakness)",
  "इंजेक्शन वाली या पास की मांसपेशियों में कुछ हफ़्तों तक ज़रूरत से ज़्यादा कमज़ोरी", "इंजेक्शन दिलेल्या किंवा जवळच्या स्नायूंमध्ये काही आठवडे गरजेपेक्षा जास्त अशक्तपणा",
  "ઇન્જેક્શનવાળા કે નજીકના સ્નાયુઓમાં થોડાં અઠવાડિયાં જરૂર કરતાં વધુ નબળાઈ")
t("ptosis", "Drooping of the eyelid or eyebrow, temporary (ptosis)", "पलक या भौंह झुकना, अस्थायी", "पापणी किंवा भुवई खाली येणे, तात्पुरते", "પાંપણ કે ભ્રમર નમી જવી, થોડા સમય માટે")
t("flu_like", "Flu-like illness, headache or tiredness for a few days (flu-like symptoms)", "कुछ दिनों तक फ्लू जैसे लक्षण, सिरदर्द या थकान", "काही दिवस फ्लूसारखी लक्षणे, डोकेदुखी किंवा थकवा", "થોડા દિવસ ફ્લૂ જેવાં લક્ષણો, માથાનો દુખાવો કે થાક")
t("toxin_spread", "Rarely, weakness away from the injection, including difficulty swallowing or breathing; seek help at once (distant spread of toxin)",
  "कभी-कभी इंजेक्शन से दूर की मांसपेशियों में कमज़ोरी, निगलने या साँस लेने में तकलीफ़ सहित; तुरंत डॉक्टर को दिखाएँ",
  "क्वचित इंजेक्शनपासून दूरच्या स्नायूंमध्ये अशक्तपणा, गिळण्यास किंवा श्वास घेण्यास त्रासासह; लगेच डॉक्टरांना दाखवा",
  "ક્યારેક ઇન્જેક્શનથી દૂરના સ્નાયુઓમાં નબળાઈ, ગળવા કે શ્વાસ લેવામાં તકલીફ સહિત; તરત ડૉક્ટરને બતાવો")
t("waning_effect", "The effect wears off after about three months, and repeated injections may work less well over time (waning effect / antibody resistance)",
  "असर लगभग तीन महीने में कम हो जाता है, और बार-बार इंजेक्शन का असर समय के साथ घट सकता है", "परिणाम साधारण तीन महिन्यांत कमी होतो, आणि वारंवार इंजेक्शनचा परिणाम कालांतराने कमी होऊ शकतो",
  "અસર લગભગ ત્રણ મહિનામાં ઘટે છે, અને વારંવાર ઇન્જેક્શનની અસર સમય જતાં ઓછી થઈ શકે")
t("minimal_risk", "No known harmful effects; only mild pressure from the probe or cold gel (minimal risk)",
  "कोई ज्ञात हानिकारक असर नहीं; केवल प्रोब का हल्का दबाव या ठंडा जेल", "कोणताही ज्ञात अपायकारक परिणाम नाही; फक्त प्रोबचा हलका दाब किंवा थंड जेल", "કોઈ જાણીતી નુકસાનકારક અસર નથી; ફક્ત પ્રોબનું હળવું દબાણ કે ઠંડું જેલ")
t("poor_window", "A clear picture may not be possible (for example, through a thick skull), needing another test (inadequate acoustic window)",
  "साफ़ तस्वीर न मिल पाए (जैसे मोटी खोपड़ी के कारण), जिसके लिए दूसरी जाँच करनी पड़े", "स्पष्ट प्रतिमा न मिळणे (उदा. जाड कवटीमुळे), त्यासाठी दुसरी चाचणी करावी लागेल", "સ્પષ્ટ ચિત્ર ન મળે (જેમ કે જાડી ખોપરીને કારણે), જેના માટે બીજી તપાસ કરવી પડે")

# ---- infection surgery (v0.42) ----
t("long_antibiotics", "Antibiotics through a drip for several weeks after the operation, with their own side effects (prolonged intravenous antibiotics)",
  "ऑपरेशन के बाद कई हफ़्तों तक ड्रिप से एंटीबायोटिक देनी पड़ेगी, जिनके अपने दुष्प्रभाव हो सकते हैं", "शस्त्रक्रियेनंतर अनेक आठवडे सलाईनमधून अँटिबायोटिक्स द्यावी लागतील, ज्यांचे स्वतःचे दुष्परिणाम असू शकतात",
  "ઓપરેશન પછી ઘણાં અઠવાડિયાં સુધી ડ્રિપથી એન્ટિબાયોટિક આપવી પડશે, જેની પોતાની આડઅસર થઈ શકે")
t("infection_persists", "The infection may not clear or may come back, needing another operation (persistent or recurrent infection)",
  "संक्रमण पूरी तरह ठीक न हो या दोबारा हो जाए, जिससे फिर ऑपरेशन करना पड़े", "संसर्ग पूर्ण बरा न होणे किंवा पुन्हा होणे, ज्यामुळे पुन्हा शस्त्रक्रिया करावी लागेल", "ચેપ પૂરો ન મટે કે ફરી થાય, જેથી ફરી ઓપરેશન કરવું પડે")
t("no_skull_months", "A part of the skull may be left out for some months, with a helmet to protect the head, and a later operation to replace it (delayed cranioplasty)",
  "खोपड़ी का एक हिस्सा कुछ महीनों तक निकाला हुआ रह सकता है; सिर की सुरक्षा के लिए हेलमेट पहनना होगा और बाद में उसे लगाने का ऑपरेशन करना होगा", "कवटीचा एक भाग काही महिने काढलेला राहू शकतो; डोक्याच्या संरक्षणासाठी हेल्मेट घालावे लागेल व नंतर तो बसवण्याची शस्त्रक्रिया करावी लागेल",
  "ખોપરીનો એક ભાગ થોડા મહિના સુધી કાઢેલો રહી શકે; માથાના રક્ષણ માટે હેલ્મેટ પહેરવું પડશે અને પછી તે ફરી બેસાડવાનું ઓપરેશન કરવું પડશે")
