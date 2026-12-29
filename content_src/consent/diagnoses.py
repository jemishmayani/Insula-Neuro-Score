# -*- coding: utf-8 -*-
"""Suggested diagnosis (simple words + clinical term) per procedure, used to prefill 'How to put this on paper'.
The resident can edit it. Procedures without an entry show an empty, editable field."""

_D = {}


def d(ids, en, hi, mr, gu):
    for i in ids.split():
        _D[i] = dict(en=en, hi=hi, mr=mr, gu=gu)


d("burr-hole-sdh", "Collection of blood over the surface of the brain (chronic subdural haematoma)",
  "मस्तिष्क की सतह पर खून जमा होना (क्रॉनिक सबड्यूरल हीमेटोमा)", "मेंदूच्या पृष्ठभागावर रक्त साचणे (क्रॉनिक सबड्युरल हिमॅटोमा)", "મગજની સપાટી પર લોહી ભેગું થવું (ક્રોનિક સબડ્યુરલ હિમેટોમા)")
d("craniotomy-haematoma", "Bleeding inside the head (intracranial haematoma)",
  "सिर के अंदर रक्तस्राव (इंट्राक्रेनियल हीमेटोमा)", "डोक्याच्या आत रक्तस्राव (इंट्राक्रेनियल हिमॅटोमा)", "માથાની અંદર રક્તસ્રાવ (ઇન્ટ્રાક્રેનિયલ હિમેટોમા)")
d("dc-evacuation", "Bleeding in the brain with dangerous brain swelling (intracranial haemorrhage with raised intracranial pressure)",
  "मस्तिष्क में रक्तस्राव और खतरनाक सूजन (बढ़ा हुआ इंट्राक्रेनियल प्रेशर)", "मेंदूत रक्तस्राव व धोकादायक सूज (वाढलेला इंट्राक्रेनियल प्रेशर)", "મગજમાં રક્તસ્રાવ અને જોખમી સોજો (વધેલું ઇન્ટ્રાક્રેનિયલ પ્રેશર)")
d("depressed-fracture", "Pushed-in fracture of the skull with bleeding (depressed skull fracture)",
  "खोपड़ी की हड्डी टूटकर अंदर धँसना और रक्तस्राव (डिप्रेस्ड स्कल फ्रैक्चर)", "कवटीचे हाड फ्रॅक्चर होऊन आत घुसणे व रक्तस्राव (डिप्रेस्ड स्कल फ्रॅक्चर)", "ખોપરીનું હાડકું તૂટી અંદર દબાવું અને રક્તસ્રાવ (ડિપ્રેસ્ડ સ્કલ ફ્રેક્ચર)")
d("depressed-fracture-skullbase", "Pushed-in skull fracture reaching the base of the skull (depressed fracture with skull base fracture)",
  "खोपड़ी के आधार तक फैला धँसा हुआ फ्रैक्चर (स्कल बेस फ्रैक्चर)", "कवटीच्या तळापर्यंत पसरलेले आत घुसलेले फ्रॅक्चर (स्कल बेस फ्रॅक्चर)", "ખોપરીના તળિયા સુધી ફેલાયેલું અંદર દબાયેલું ફ્રેક્ચર (સ્કલ બેઝ ફ્રેક્ચર)")
d("icp-monitor", "Severe head injury needing pressure monitoring (severe traumatic brain injury)",
  "गंभीर सिर की चोट जिसमें दबाव मापना ज़रूरी है (गंभीर ट्रॉमैटिक ब्रेन इंजरी)", "डोक्याला गंभीर इजा, ज्यात दाब मोजणे आवश्यक आहे (गंभीर ट्रॉमॅटिक ब्रेन इंजरी)", "માથામાં ગંભીર ઈજા જેમાં દબાણ માપવું જરૂરી છે (ગંભીર ટ્રોમેટિક બ્રેન ઇન્જરી)")
d("panfacial", "Multiple fractures of the face bones (pan-facial fractures)",
  "चेहरे की कई हड्डियों का टूटना (पैन-फेशियल फ्रैक्चर)", "चेहऱ्याची अनेक हाडे तुटणे (पॅन-फेशियल फ्रॅक्चर)", "ચહેરાનાં ઘણાં હાડકાં તૂટવાં (પેન-ફેશિયલ ફ્રેક્ચર)")
d("cranioplasty", "Missing part of the skull after an earlier operation (skull defect after craniectomy)",
  "पहले के ऑपरेशन के बाद खोपड़ी का खाली भाग (क्रेनियेक्टॉमी के बाद स्कल डिफेक्ट)", "आधीच्या शस्त्रक्रियेनंतर कवटीचा रिकामा भाग (क्रेनिएक्टॉमीनंतरचा स्कल डिफेक्ट)", "અગાઉના ઓપરેશન પછી ખોપરીનો ખાલી ભાગ (ક્રેનિએક્ટોમી પછી સ્કલ ડિફેક્ટ)")
d("spine-fracture-fixation", "Fracture of the spine, with or without spinal cord injury (vertebral fracture)",
  "रीढ़ की हड्डी का फ्रैक्चर, मेरुरज्जु की चोट के साथ या बिना (वर्टिब्रल फ्रैक्चर)", "मणक्याचे फ्रॅक्चर, मज्जारज्जूच्या इजेसह किंवा विना (व्हर्टिब्रल फ्रॅक्चर)", "કરોડનું ફ્રેક્ચર, કરોડરજ્જુની ઈજા સાથે કે વગર (વર્ટિબ્રલ ફ્રેક્ચર)")
d("pf-tumour", "Tumour at the back of the brain (posterior fossa tumour)",
  "मस्तिष्क के पिछले भाग में गांठ (पोस्टीरियर फॉसा ट्यूमर)", "मेंदूच्या मागील भागात गाठ (पोस्टेरियर फॉसा ट्यूमर)", "મગજના પાછળના ભાગમાં ગાંઠ (પોસ્ટીરિયર ફોસા ટ્યુમર)")
d("craniotomy-tumour", "Tumour or growth inside the brain (intracranial space-occupying lesion)",
  "मस्तिष्क के अंदर गांठ (इंट्राक्रेनियल स्पेस ऑक्युपाइंग लीज़न)", "मेंदूत गाठ (इंट्राक्रेनियल स्पेस ऑक्युपायिंग लीजन)", "મગજની અંદર ગાંઠ (ઇન્ટ્રાક્રેનિયલ સ્પેસ ઓક્યુપાઇંગ લીઝન)")
d("brain-biopsy", "A growth in the brain whose type is not yet known (brain lesion of uncertain nature)",
  "मस्तिष्क में गांठ जिसका प्रकार अभी पता नहीं (ब्रेन लीज़न)", "मेंदूत गाठ, जिचा प्रकार अजून माहीत नाही (ब्रेन लीजन)", "મગજમાં ગાંઠ જેનો પ્રકાર હજી ખબર નથી (બ્રેન લીઝન)")
d("skullbase-tumour", "Tumour at the base of the skull (skull base tumour)",
  "खोपड़ी के आधार की गांठ (स्कल बेस ट्यूमर)", "कवटीच्या तळाशी गाठ (स्कल बेस ट्यूमर)", "ખોપરીના તળિયાની ગાંઠ (સ્કલ બેઝ ટ્યુમર)")
d("transsphenoidal", "Tumour of the pituitary gland (pituitary adenoma)",
  "पिट्यूटरी ग्रंथि की गांठ (पिट्यूटरी एडेनोमा)", "पिट्युटरी ग्रंथीची गाठ (पिट्युटरी ॲडेनोमा)", "પિટ્યુટરી ગ્રંથિની ગાંઠ (પિટ્યુટરી એડેનોમા)")
d("csf-leak-repair acf-repair", "Leak of brain fluid through the nose (CSF rhinorrhoea)",
  "नाक से मस्तिष्क द्रव का रिसाव (CSF राइनोरिया)", "नाकातून मेंदूचे पाणी गळणे (CSF ऱ्हायनोरिया)", "નાકમાંથી મગજના પ્રવાહીનું લીક થવું (CSF રાઇનોરિયા)")
d("cpa-tumour translab", "Tumour near the hearing and balance nerve (cerebellopontine angle tumour, e.g. vestibular schwannoma)",
  "सुनने और संतुलन की नस के पास गांठ (सीपी एंगल ट्यूमर, जैसे वेस्टिबुलर श्वानोमा)", "ऐकण्याच्या व तोलाच्या नसेजवळ गाठ (सीपी अँगल ट्यूमर, उदा. व्हेस्टिब्युलर श्वानोमा)", "સાંભળવાની અને સંતુલનની ચેતા પાસે ગાંઠ (સીપી એંગલ ટ્યુમર, જેમ કે વેસ્ટિબ્યુલર શ્વાનોમા)")
d("aneurysm-clipping coiling", "Ballooning of a brain artery, with or without bleeding (cerebral aneurysm / subarachnoid haemorrhage)",
  "मस्तिष्क की धमनी का फूलना, रक्तस्राव के साथ या बिना (सेरेब्रल एन्यूरिज़्म / सबएरेक्नॉइड हेमरेज)", "मेंदूची धमनी फुगणे, रक्तस्रावासह किंवा विना (सेरेब्रल ॲन्युरिझम / सबॲरॅक्नॉइड हॅमरेज)", "મગજની ધમની ફૂલવી, રક્તસ્રાવ સાથે કે વગર (સેરેબ્રલ એન્યુરિઝમ / સબએરેક્નોઇડ હેમરેજ)")
d("coil-retrieval", "A coil from earlier aneurysm treatment has moved out of place (dislodged coil)",
  "पहले के एन्यूरिज़्म इलाज की कॉइल खिसक गई है (डिस्लॉज्ड कॉइल)", "आधीच्या ॲन्युरिझम उपचारातील कॉइल सरकली आहे (डिस्लॉज्ड कॉइल)", "અગાઉની એન્યુરિઝમ સારવારની કોઇલ ખસી ગઈ છે (ડિસ્લોજ્ડ કોઇલ)")
d("avm-excision", "Tangle of abnormal blood vessels in the brain (arteriovenous malformation, AVM)",
  "मस्तिष्क में असामान्य रक्त वाहिकाओं का गुच्छा (आर्टेरियोवीनस मालफॉर्मेशन, AVM)", "मेंदूत असामान्य रक्तवाहिन्यांचा गुंता (आर्टेरिओव्हिनस मालफॉर्मेशन, AVM)", "મગજમાં અસામાન્ય રક્તવાહિનીઓનું ગૂંચળું (આર્ટેરિયોવિનસ માલફોર્મેશન, AVM)")
d("dsa", "Suspected problem of the brain blood vessels needing detailed pictures (cerebrovascular disease)",
  "मस्तिष्क की रक्त वाहिकाओं में संदिग्ध समस्या (सेरेब्रोवैस्कुलर रोग)", "मेंदूच्या रक्तवाहिन्यांमध्ये संशयित दोष (सेरेब्रोव्हॅस्क्युलर आजार)", "મગજની રક્તવાહિનીઓમાં શંકાસ્પદ તકલીફ (સેરેબ્રોવાસ્ક્યુલર રોગ)")
d("thrombectomy", "Stroke due to a clot blocking a large brain artery (acute ischaemic stroke, large vessel occlusion)",
  "मस्तिष्क की बड़ी धमनी में थक्का जमने से स्ट्रोक (एक्यूट इस्कीमिक स्ट्रोक)", "मेंदूच्या मोठ्या धमनीत गुठळी अडकल्याने पक्षाघात (ॲक्युट इस्केमिक स्ट्रोक)", "મગજની મોટી ધમનીમાં ગઠ્ઠાથી સ્ટ્રોક (એક્યુટ ઇસ્કેમિક સ્ટ્રોક)")
d("moyamoya-edas", "Narrowing of the main brain arteries with poor blood supply (moyamoya disease)",
  "मस्तिष्क की मुख्य धमनियों का संकरा होना और रक्त आपूर्ति कम होना (मोयामोया रोग)", "मेंदूच्या मुख्य धमन्या अरुंद होऊन रक्तपुरवठा कमी होणे (मोयामोया आजार)", "મગજની મુખ્ય ધમનીઓ સાંકડી થઈ રક્તપુરવઠો ઘટવો (મોયામોયા રોગ)")
d("dc-stroke", "Large stroke with dangerous brain swelling (malignant middle cerebral artery infarct)",
  "बड़ा स्ट्रोक और मस्तिष्क में खतरनाक सूजन (मैलिग्नेंट MCA इन्फार्क्ट)", "मोठा पक्षाघात व मेंदूत धोकादायक सूज (मॅलिग्नंट MCA इन्फार्क्ट)", "મોટો સ્ટ્રોક અને મગજમાં જોખમી સોજો (મેલિગ્નન્ટ MCA ઇન્ફાર્ક્ટ)")
d("evd", "Fluid or blood in the brain's fluid spaces with raised pressure (hydrocephalus / intraventricular haemorrhage)",
  "मस्तिष्क के पानी वाले भाग में पानी या खून जमा होना और दबाव बढ़ना (हाइड्रोसेफलस / इंट्रावेंट्रिकुलर हेमरेज)", "मेंदूच्या पाण्याच्या पोकळ्यांत पाणी किंवा रक्त साचून दाब वाढणे (हायड्रोसेफलस / इंट्राव्हेंट्रिक्युलर हॅमरेज)", "મગજના પ્રવાહીવાળા ભાગમાં પાણી કે લોહી ભેગું થઈ દબાણ વધવું (હાઇડ્રોસેફાલસ / ઇન્ટ્રાવેન્ટ્રિક્યુલર હેમરેજ)")
d("vp-shunt", "Build-up of fluid in the brain (hydrocephalus)",
  "मस्तिष्क में पानी जमा होना (हाइड्रोसेफलस)", "मेंदूत पाणी साठणे (हायड्रोसेफलस)", "મગજમાં પાણી ભરાવું (હાઇડ્રોસેફાલસ)")
d("etv", "Blocked flow of brain fluid (obstructive hydrocephalus)",
  "मस्तिष्क द्रव के बहाव में रुकावट (ऑब्सट्रक्टिव हाइड्रोसेफलस)", "मेंदूच्या पाण्याच्या प्रवाहात अडथळा (ऑब्स्ट्रक्टिव्ह हायड्रोसेफलस)", "મગજના પ્રવાહીના પ્રવાહમાં અવરોધ (ઓબ્સ્ટ્રક્ટિવ હાઇડ્રોસેફાલસ)")
d("pf-decompression", "Crowding at the base of the brain, or swelling or bleeding in the cerebellum (Chiari malformation / cerebellar infarct or haemorrhage)",
  "मस्तिष्क के निचले भाग में दबाव, या सेरिबेलम में सूजन या रक्तस्राव (कियारी मालफॉर्मेशन / सेरिबेलर इन्फार्क्ट या हेमरेज)", "मेंदूच्या तळाशी दाटी, किंवा सेरिबेलममध्ये सूज किंवा रक्तस्राव (कियारी मालफॉर्मेशन / सेरिबेलर इन्फार्क्ट किंवा हॅमरेज)", "મગજના તળિયે દબાણ, અથવા સેરિબેલમમાં સોજો કે રક્તસ્રાવ (કિયારી માલફોર્મેશન / સેરિબેલર ઇન્ફાર્ક્ટ કે હેમરેજ)")
d("syrinx-shunt", "Fluid-filled cavity inside the spinal cord (syringomyelia)",
  "मेरुरज्जु के अंदर पानी भरी गुहा (सिरिंगोमाइलिया)", "मज्जारज्जूत पाण्याने भरलेली पोकळी (सिरिंगोमायलिया)", "કરોડરજ્જુની અંદર પાણી ભરેલું પોલાણ (સિરિંગોમાયેલિયા)")
d("lumbar-drain", "Leak of brain fluid, or another condition needing spinal fluid drainage (CSF leak)",
  "मस्तिष्क द्रव का रिसाव या मेरु द्रव निकालने की ज़रूरत वाली अन्य स्थिति (CSF लीक)", "मेंदूच्या पाण्याची गळती किंवा मेरुद्रव काढण्याची गरज असलेली इतर स्थिती (CSF गळती)", "મગજના પ્રવાહીનું લીક અથવા કરોડરજ્જુનું પ્રવાહી કાઢવાની જરૂર હોય તેવી અન્ય સ્થિતિ (CSF લીક)")
d("acdf", "Disc in the neck pressing on the spinal cord or nerves (cervical disc prolapse with myelopathy or radiculopathy)",
  "गर्दन की डिस्क का मेरुरज्जु या नसों पर दबाव (सर्वाइकल डिस्क प्रोलैप्स)", "मानेतील चकतीचा मज्जारज्जू किंवा नसांवर दाब (सर्व्हायकल डिस्क प्रोलॅप्स)", "ગરદનની ડિસ્કનું કરોડરજ્જુ કે ચેતાઓ પર દબાણ (સર્વાઇકલ ડિસ્ક પ્રોલેપ્સ)")
d("accf", "Narrowing behind the neck vertebrae pressing on the spinal cord (cervical spondylotic myelopathy / OPLL)",
  "गर्दन की कशेरुकाओं के पीछे संकराव से मेरुरज्जु पर दबाव (सर्वाइकल मायलोपैथी / OPLL)", "मानेच्या मणक्यांमागे अरुंदपणामुळे मज्जारज्जूवर दाब (सर्व्हायकल मायलोपॅथी / OPLL)", "ગરદનના મણકા પાછળ સાંકડાપણાથી કરોડરજ્જુ પર દબાણ (સર્વાઇકલ માયલોપથી / OPLL)")
d("cervical-laminectomy posterior-cervical-fusion cervical-laminoplasty", "Narrowing of the spinal canal in the neck pressing on the spinal cord (cervical canal stenosis / cervical myelopathy)",
  "गर्दन में रीढ़ की नली संकरी होकर मेरुरज्जु पर दबाव (सर्वाइकल कैनाल स्टेनोसिस)", "मानेतील मणक्याची नळी अरुंद होऊन मज्जारज्जूवर दाब (सर्व्हायकल कॅनाल स्टेनोसिस)", "ગરદનમાં કરોડની નળી સાંકડી થઈ કરોડરજ્જુ પર દબાણ (સર્વાઇકલ કેનાલ સ્ટેનોસિસ)")
d("cervical-foraminotomy", "A pinched nerve in the neck (cervical radiculopathy)",
  "गर्दन की नस दबना (सर्वाइकल रेडिकुलोपैथी)", "मानेतील नस दबणे (सर्व्हायकल रॅडिक्युलोपॅथी)", "ગરદનની ચેતા દબાવી (સર્વાઇકલ રેડિક્યુલોપથી)")
d("lumbar-discectomy", "Slipped disc in the lower back pressing on nerves (lumbar disc prolapse / PIVD)",
  "कमर की डिस्क खिसककर नसों पर दबाव (लम्बर डिस्क प्रोलैप्स / PIVD)", "कमरेतील चकती सरकून नसांवर दाब (लंबर डिस्क प्रोलॅप्स / PIVD)", "કમરની ડિસ્ક ખસીને ચેતાઓ પર દબાણ (લમ્બર ડિસ્ક પ્રોલેપ્સ / PIVD)")
d("lumbar-fusion", "Narrowing and slipping of the lower spine pressing on nerves (lumbar canal stenosis / spondylolisthesis)",
  "कमर की रीढ़ का संकरा होना और खिसकना, जिससे नसों पर दबाव (लम्बर कैनाल स्टेनोसिस / स्पोंडिलोलिस्थेसिस)", "कमरेच्या मणक्याची नळी अरुंद होणे व मणका सरकणे, त्यामुळे नसांवर दाब (लंबर कॅनाल स्टेनोसिस / स्पॉन्डिलोलिस्थेसिस)", "કમરની કરોડ સાંકડી થવી અને મણકો ખસવો, જેથી ચેતાઓ પર દબાણ (લમ્બર કેનાલ સ્ટેનોસિસ / સ્પોન્ડિલોલિસ્થેસિસ)")
d("lumbar-revision", "Problem with a screw from earlier spine surgery (malpositioned screw)",
  "पहले की रीढ़ सर्जरी के स्क्रू में समस्या (मालपोज़िशन्ड स्क्रू)", "आधीच्या मणक्याच्या शस्त्रक्रियेतील स्क्रूमध्ये दोष (मालपोझिशन्ड स्क्रू)", "અગાઉની કરોડની સર્જરીના સ્ક્રૂમાં તકલીફ (માલપોઝિશન્ડ સ્ક્રૂ)")
d("disc-replacement", "Worn-out disc in the lower back causing pain (lumbar degenerative disc disease)",
  "कमर की घिसी हुई डिस्क से दर्द (लम्बर डिजेनरेटिव डिस्क डिज़ीज़)", "कमरेतील झिजलेल्या चकतीमुळे वेदना (लंबर डिजनरेटिव्ह डिस्क डिसीज)", "કમરની ઘસાયેલી ડિસ્કથી દુખાવો (લમ્બર ડિજનરેટિવ ડિસ્ક ડિસીઝ)")
d("dorsal-tumour-fixation", "Blood-vessel tumour of the spine pressing on the spinal cord (vertebral haemangioma with cord compression)",
  "रीढ़ की रक्त वाहिकाओं की गांठ से मेरुरज्जु पर दबाव (वर्टिब्रल हेमैन्जियोमा)", "मणक्यातील रक्तवाहिन्यांची गाठ, मज्जारज्जूवर दाब (व्हर्टिब्रल हिमँजिओमा)", "કરોડની રક્તવાહિનીઓની ગાંઠથી કરોડરજ્જુ પર દબાણ (વર્ટિબ્રલ હેમેન્જિયોમા)")
d("dorsal-tumour-excision", "Tumour in the spine pressing on the spinal cord (spinal tumour, e.g. cavernoma)",
  "रीढ़ में गांठ से मेरुरज्जु पर दबाव (स्पाइनल ट्यूमर, जैसे कैवर्नोमा)", "मणक्यात गाठ, मज्जारज्जूवर दाब (स्पायनल ट्यूमर, उदा. कॅव्हर्नोमा)", "કરોડમાં ગાંઠથી કરોડરજ્જુ પર દબાણ (સ્પાઇનલ ટ્યુમર, જેમ કે કેવર્નોમા)")
d("cvj-fixation", "Instability or abnormality where the skull joins the neck, pressing on the spinal cord (craniovertebral junction anomaly / atlantoaxial dislocation)",
  "खोपड़ी और गर्दन के जोड़ में अस्थिरता या असामान्यता से मेरुरज्जु पर दबाव (CVJ एनोमली / एटलांटोएक्सियल डिस्लोकेशन)", "कवटी व मानेच्या सांध्यात अस्थिरता किंवा दोष, मज्जारज्जूवर दाब (CVJ ॲनोमली / ॲटलांटोॲक्सियल डिस्लोकेशन)", "ખોપરી અને ગરદનના સાંધામાં અસ્થિરતા કે ખામીથી કરોડરજ્જુ પર દબાણ (CVJ એનોમલી / એટલાન્ટોએક્સિયલ ડિસ્લોકેશન)")
d("vertebroplasty", "Painful collapse of a weak vertebra (osteoporotic vertebral compression fracture)",
  "कमज़ोर कशेरुका का दर्दनाक दबना (ऑस्टियोपोरोटिक वर्टिब्रल फ्रैक्चर)", "कमकुवत मणका दबून वेदना (ऑस्टिओपोरोटिक व्हर्टिब्रल फ्रॅक्चर)", "નબળા મણકાનું પીડાદાયક દબાવું (ઓસ્ટિઓપોરોટિક વર્ટિબ્રલ ફ્રેક્ચર)")
d("dbs", "Movement disorder not controlled by medicines (e.g. Parkinson's disease, dystonia)",
  "दवाओं से नियंत्रित न होने वाला गति विकार (जैसे पार्किंसन रोग, डिस्टोनिया)", "औषधांनी नियंत्रणात न येणारा हालचालीचा विकार (उदा. पार्किन्सन्स आजार, डिस्टोनिया)", "દવાથી કાબૂમાં ન આવતો હલનચલનનો રોગ (જેમ કે પાર્કિન્સન રોગ, ડિસ્ટોનિયા)")
d("mvd percutaneous-tn", "Severe electric-shock-like facial pain (trigeminal neuralgia)",
  "चेहरे में बिजली के झटके जैसा तेज़ दर्द (ट्राइजेमिनल न्यूराल्जिया)", "चेहऱ्यात विजेच्या झटक्यासारखी तीव्र वेदना (ट्रायजेमिनल न्युराल्जिया)", "ચહેરામાં વીજળીના આંચકા જેવો તીવ્ર દુખાવો (ટ્રાઇજેમિનલ ન્યુરાલ્જિયા)")
d("epilepsy-surgery", "Seizures not controlled by medicines (drug-resistant epilepsy)",
  "दवाओं से नियंत्रित न होने वाले दौरे (ड्रग-रेज़िस्टेंट एपिलेप्सी)", "औषधांनी नियंत्रणात न येणारे झटके (ड्रग-रेझिस्टंट एपिलेप्सी)", "દવાથી કાબૂમાં ન આવતી ખેંચ (ડ્રગ-રેઝિસ્ટન્ટ એપિલેપ્સી)")
d("carpal-tunnel", "Trapped nerve at the wrist (carpal tunnel syndrome)",
  "कलाई पर दबी नस (कार्पल टनल सिंड्रोम)", "मनगटावर दबलेली नस (कार्पल टनेल सिंड्रोम)", "કાંડા પર દબાયેલી ચેતા (કાર્પલ ટનલ સિન્ડ્રોમ)")
d("ulnar-decompression", "Trapped nerve at the elbow (cubital tunnel syndrome)",
  "कोहनी पर दबी नस (क्यूबिटल टनल सिंड्रोम)", "कोपरावर दबलेली नस (क्युबिटल टनेल सिंड्रोम)", "કોણી પર દબાયેલી ચેતા (ક્યુબિટલ ટનલ સિન્ડ્રોમ)")
d("muscle-biopsy", "Suspected muscle disease (myopathy)", "संदिग्ध मांसपेशी रोग (मायोपैथी)", "संशयित स्नायूंचा आजार (मायोपॅथी)", "શંકાસ્પદ સ્નાયુ રોગ (માયોપથી)")
d("nerve-biopsy", "Suspected nerve disease (peripheral neuropathy)", "संदिग्ध नस रोग (पेरिफेरल न्यूरोपैथी)", "संशयित नसांचा आजार (पेरिफेरल न्युरोपॅथी)", "શંકાસ્પદ ચેતા રોગ (પેરિફેરલ ન્યુરોપથી)")
d("tracheostomy", "Need for long-term breathing support or airway protection (prolonged ventilation)",
  "लंबे समय तक सांस की सहायता या श्वास मार्ग की सुरक्षा की ज़रूरत (प्रोलॉन्ग्ड वेंटिलेशन)", "दीर्घकाळ श्वासाचा आधार किंवा श्वासमार्गाच्या संरक्षणाची गरज (प्रोलॉन्ग्ड व्हेंटिलेशन)", "લાંબા સમય સુધી શ્વાસની મદદ કે શ્વાસમાર્ગના રક્ષણની જરૂર (પ્રોલોન્ગ્ડ વેન્ટિલેશન)")
d("lumbar-puncture", "Suspected infection, bleeding or another condition needing spinal fluid tests (e.g. meningitis)",
  "संदिग्ध संक्रमण, रक्तस्राव या अन्य स्थिति जिसमें मेरु द्रव की जाँच ज़रूरी है (जैसे मेनिन्जाइटिस)", "संशयित संसर्ग, रक्तस्राव किंवा मेरुद्रव तपासणी आवश्यक असलेली इतर स्थिती (उदा. मेनिंजायटिस)", "શંકાસ્પદ ચેપ, રક્તસ્રાવ કે કરોડરજ્જુના પ્રવાહીની તપાસ જરૂરી હોય તેવી અન્ય સ્થિતિ (જેમ કે મેનિન્જાઇટિસ)")
d("central-line", "Critical illness needing medicines and fluids through a large vein (critical illness)",
  "गंभीर बीमारी जिसमें बड़ी नस से दवाएँ और तरल देना ज़रूरी है", "गंभीर आजार, ज्यात मोठ्या शिरेतून औषधे व द्रव देणे आवश्यक आहे", "ગંભીર બીમારી જેમાં મોટી નસ દ્વારા દવાઓ અને પ્રવાહી આપવાં જરૂરી છે")
d("arterial-line", "Critical illness needing close blood pressure monitoring (haemodynamic monitoring)",
  "गंभीर बीमारी जिसमें रक्तचाप पर लगातार नज़र ज़रूरी है", "गंभीर आजार, ज्यात रक्तदाबावर सतत लक्ष ठेवणे आवश्यक आहे", "ગંભીર બીમારી જેમાં બ્લડ પ્રેશર પર સતત નજર જરૂરી છે")
d("urinary-catheter", "Need to drain urine or measure urine output (urinary retention / critical illness)",
  "पेशाब निकालने या उसकी मात्रा मापने की ज़रूरत (यूरिनरी रिटेंशन)", "लघवी काढण्याची किंवा मोजण्याची गरज (युरिनरी रिटेन्शन)", "પેશાબ કાઢવાની કે માપવાની જરૂર (યુરિનરી રિટેન્શન)")
d("intubation", "Unable to breathe adequately or protect the airway (respiratory failure / reduced consciousness)",
  "ठीक से सांस न ले पाना या श्वास मार्ग की रक्षा न कर पाना (रेस्पिरेटरी फेल्योर)", "पुरेसा श्वास घेता न येणे किंवा श्वासमार्ग सुरक्षित न ठेवता येणे (रेस्पिरेटरी फेल्युअर)", "પૂરતો શ્વાસ ન લઈ શકવો કે શ્વાસમાર્ગનું રક્ષણ ન કરી શકવું (રેસ્પિરેટરી ફેલ્યોર)")
d("ng-tube", "Unable to swallow safely, needing tube feeding (dysphagia)",
  "सुरक्षित रूप से निगल न पाना, नली से खाने की ज़रूरत (डिस्फेजिया)", "सुरक्षितपणे गिळता न येणे, नळीने अन्न देण्याची गरज (डिसफेजिया)", "સુરક્ષિત રીતે ગળી ન શકવું, નળીથી ખોરાકની જરૂર (ડિસફેજિયા)")
d("chest-drain", "Air, blood or fluid around the lung (pneumothorax / haemothorax / pleural effusion)",
  "फेफड़े के चारों ओर हवा, खून या पानी (न्यूमोथोरैक्स / हीमोथोरैक्स / प्ल्यूरल इफ्यूज़न)", "फुफ्फुसाभोवती हवा, रक्त किंवा पाणी (न्युमोथोरॅक्स / हिमोथोरॅक्स / प्लुरल इफ्युजन)", "ફેફસાંની આસપાસ હવા, લોહી કે પ્રવાહી (ન્યુમોથોરેક્સ / હિમોથોરેક્સ / પ્લ્યુરલ ઇફ્યુઝન)")
d("plasma-exchange", "Nerve or muscle weakness caused by the body's own antibodies (e.g. Guillain-Barré syndrome, myasthenia gravis)",
  "शरीर की अपनी एंटीबॉडी से नस या मांसपेशियों में कमज़ोरी (जैसे गुलियन-बैरे सिंड्रोम, मायस्थीनिया ग्रेविस)", "शरीराच्या स्वतःच्या अँटिबॉडीमुळे नसा किंवा स्नायूंमध्ये कमजोरी (उदा. गुलियन-बॅरे सिंड्रोम, मायस्थेनिया ग्रॅव्हिस)", "શરીરની પોતાની એન્ટિબોડીથી ચેતા કે સ્નાયુઓમાં નબળાઈ (જેમ કે ગુલિયન-બારે સિન્ડ્રોમ, માયસ્થેનિયા ગ્રેવિસ)")
d("transfusion", "Low blood count, blood loss or a clotting problem (anaemia / haemorrhage / coagulopathy)",
  "खून की कमी, रक्तस्राव या थक्का बनने में समस्या (एनीमिया / हेमरेज / कोएगुलोपैथी)", "रक्ताची कमतरता, रक्तस्राव किंवा रक्त गोठण्यात दोष (ॲनिमिया / हॅमरेज / कोॲग्युलोपॅथी)", "લોહીની ઊણપ, રક્તસ્રાવ કે લોહી જામવામાં તકલીફ (એનિમિયા / હેમરેજ / કોએગ્યુલોપથી)")
d("mmc-repair", "Open defect of the spine present at birth (myelomeningocele / open spina bifida)",
  "जन्म से रीढ़ में खुला दोष (मायलोमेनिंगोसील)", "जन्मतः मणक्यात उघडा दोष (मायलोमेनिंगोसील)", "જન્મથી કરોડમાં ખુલ્લી ખામી (માયલોમેનિન્ગોસીલ)")
d("craniosynostosis", "Early fusion of the skull bones causing an abnormal head shape (craniosynostosis)",
  "खोपड़ी की हड्डियों का जल्दी जुड़ना, जिससे सिर का आकार असामान्य (क्रेनियोसिनोस्टोसिस)", "कवटीची हाडे लवकर जुळल्याने डोक्याचा आकार असामान्य (क्रेनिओसिनोस्टोसिस)", "ખોપરીનાં હાડકાં વહેલાં જોડાવાથી માથાનો આકાર અસામાન્ય (ક્રેનિઓસિનોસ્ટોસિસ)")

DX = _D

# Related procedures shown together inside each sub-specialty (minor variants next to each other).
GROUPS = {
    "trauma": [("Haematoma", ["burr-hole-sdh", "seps", "craniotomy-haematoma", "dc-evacuation", "exploratory-burr-holes"]),
               ("Skull fracture and face", ["depressed-fracture", "depressed-fracture-skullbase", "panfacial"]),
               ("Skull repair", ["cranioplasty", "cranioplasty-custom"]), ("Infection", ["abscess-drainage", "infected-flap-washout"]), ("Vision", ["onsf"]), ("Spinal injury", ["spine-fracture-fixation"])],
    "oncology": [("Tumour removal", ["craniotomy-tumour", "awake-craniotomy", "pf-tumour", "pineal-approach"]), ("Biopsy", ["brain-biopsy"]),
                 ("Without open surgery", ["srs", "litt"]), ("Drug delivery", ["ommaya"])],
    "skullbase": [("Cerebellopontine angle", ["cpa-tumour", "translab"]), ("Pituitary and skull base", ["transsphenoidal", "skullbase-tumour"]),
                  ("Skull base approaches", ["oz-craniotomy", "far-lateral"]), ("Optic nerve", ["optic-decompression"]),
                  ("CSF leak repair", ["csf-leak-repair", "acf-repair"])],
    "vascular": [("Aneurysm", ["aneurysm-clipping", "coiling", "coil-retrieval"]), ("Stroke and carotid", ["thrombectomy", "dc-stroke", "cea", "cas"]),
                 ("Bypass and revascularisation", ["moyamoya-edas", "ecic-bypass"]),
                 ("Malformations and fistulas", ["avm-excision", "cavernoma", "davf", "spinal-avm"]),
                 ("Angiography and embolisation", ["dsa", "mma-embolisation"])],
    "csf": [("Temporary drainage and tests", ["evd", "lumbar-drain", "lumbar-infusion"]), ("Shunts", ["vp-shunt", "va-vpl-shunt", "cyst-shunt"]),
            ("Endoscopic and cyst surgery", ["etv", "cyst-fenestration"]), ("Chiari and syrinx", ["pf-decompression", "syrinx-shunt"])],
    "spine": [("Craniovertebral junction", ["cvj-fixation"]), ("Cervical: anterior", ["acdf", "accf"]),
              ("Cervical: posterior", ["cervical-laminectomy", "posterior-cervical-fusion", "cervical-laminoplasty", "cervical-foraminotomy"]),
              ("Thoracic", ["thoracic-corpectomy"]),
              ("Lumbar", ["lumbar-discectomy", "lumbar-fusion", "alif", "llif", "lumbar-revision", "disc-replacement"]),
              ("Spinal tumours", ["dorsal-tumour-fixation", "dorsal-tumour-excision", "intradural-tumour", "sacrectomy"]),
              ("Spinal infection", ["spinal-infection-surgery"]), ("Spinal cord", ["untethering", "drez"]), ("Osteoporotic fracture", ["vertebroplasty"])],
    "functional": [("Trigeminal neuralgia", ["mvd", "percutaneous-tn"]), ("Movement disorders", ["dbs", "lesioning"]),
                   ("Epilepsy surgery", ["epilepsy-surgery", "temporal-lobectomy", "callosotomy", "hemispherotomy"]),
                   ("Stimulators and pumps", ["vns", "rns", "scs", "pns", "itb-pump"])],
    "peripheral": [("Nerve entrapment: arm", ["carpal-tunnel", "ulnar-decompression", "ulnar-transposition", "radial-tunnel"]),
                   ("Nerve entrapment: shoulder and leg", ["tos-suprascapular", "tarsal-tunnel"]), ("Brachial plexus", ["brachial-plexus"]),
                   ("Biopsy", ["muscle-biopsy", "nerve-biopsy", "temporal-artery-biopsy"])],
    "paediatric": [("Congenital", ["mmc-repair", "encephalocele"]), ("Craniosynostosis", ["craniosynostosis", "strip-craniectomy"]),
                   ("Infant hydrocephalus", ["etv-cpc"])],
    "critical": [("Airway and breathing", ["intubation", "tracheostomy", "perc-tracheostomy", "chest-drain"]),
                 ("Lines, tubes and catheters", ["central-line", "arterial-line", "ng-tube", "urinary-catheter"]),
                 ("Brain monitors and drains", ["icp-monitor", "pbto2", "evd-removal"]),
                 ("Spinal fluid", ["lumbar-puncture"]), ("Blood", ["transfusion", "plasma-exchange"])],
    "neurology": [("Brain, nerve and sleep tests", ["eeg", "emg-ncs", "psg"]), ("Blood-vessel ultrasound", ["doppler"]), ("Injections", ["botox"])],
    "general": [("Templates", ["general-craniotomy", "general-spine"])],
}
EMERGENCY_DEFAULT = ["dc-evacuation", "dc-stroke", "craniotomy-haematoma", "thrombectomy", "evd", "exploratory-burr-holes"]
