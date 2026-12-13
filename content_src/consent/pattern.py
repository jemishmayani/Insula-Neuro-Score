# -*- coding: utf-8 -*-
"""Languages, the 'How to put this on paper' sentence pattern, procedure-specific sentences and the resident checklist.

The sentence pattern is NOT copied from the department drafts (the drafts' wording is known to be imperfect).
It keeps the drafts' order (diagnosis -> need -> name -> purpose -> risks -> declaration -> signatures) and adds the
elements a valid consent needs. Every line carries `origin`:
  draft        the drafts had this element; wording rewritten and corrected
  recommended  not in the drafts; added (reason given in `why`)
All non-English wording is drafted for the app and needs review by a native-speaking clinician before use.
"""

# Registry. To add a language: append here, then add the code to every string in terms.py, procedures.py and this file.
# The build fails if a registered language is missing anywhere, so nothing ships half-translated by accident.
LANGUAGES = [
    dict(code="en", name="English", native="English", script="Latn"),
    dict(code="hi", name="Hindi", native="हिन्दी", script="Deva"),
    dict(code="mr", name="Marathi", native="मराठी", script="Deva"),
    dict(code="gu", name="Gujarati", native="ગુજરાતી", script="Gujr"),
]
CODES = [l["code"] for l in LANGUAGES]

PLACEHOLDERS = {
    "doctor":      dict(en="Doctor's name", hi="डॉक्टर का नाम", mr="डॉक्टरांचे नाव", gu="ડૉક્ટરનું નામ"),
    "patient":     dict(en="Patient's name", hi="मरीज़ का नाम", mr="पेशंटचे नाव", gu="દર્દીનું નામ"),
    "diagnosis":   dict(en="Diagnosis, in simple words", hi="बीमारी (सरल शब्दों में)", mr="आजार (सोप्या शब्दांत)", gu="બીમારી (સરળ શબ્દોમાં)"),
    "side":        dict(en="Side / level", hi="बाजू / स्तर", mr="बाजू / पातळी", gu="બાજુ / સ્તર"),
    "language":    dict(en="Language", hi="भाषा", mr="भाषा", gu="ભાષા"),
    "interpreter": dict(en="Interpreter's name", hi="दुभाषिये का नाम", mr="दुभाष्याचे नाव", gu="દુભાષિયાનું નામ"),
    "relation":    dict(en="Relation / role", hi="रिश्ता / भूमिका", mr="नाते / भूमिका", gu="સંબંધ / ભૂમિકા"),
}

# Ordered pattern blocks. kind: line | aims | risks | say (procedure-specific sentences) | signatures
PATTERN = [
    dict(id="title", kind="title", origin="draft",
         en="Consent for operation", hi="ऑपरेशन के लिए सहमति पत्र", mr="शस्त्रक्रियेसाठी संमतीपत्र", gu="ઓપરેશન માટે સંમતિપત્રક"),
    dict(id="diagnosis", kind="line", origin="draft",
         en="I / We have been told by {doctor}, in a language I / we understand, about the illness of the patient {patient}: {diagnosis}, and about the patient's present condition.",
         hi="मुझे / हमें {doctor} ने, मेरी / हमारी समझ में आने वाली भाषा में, मरीज़ {patient} की बीमारी – {diagnosis} – और उनकी वर्तमान स्थिति के बारे में समझाया है।",
         mr="मला / आम्हाला {doctor} यांनी, मला / आम्हाला समजेल अशा भाषेत, पेशंट {patient} यांच्या आजाराबद्दल – {diagnosis} – आणि त्यांच्या सध्याच्या स्थितीबद्दल माहिती दिली आहे.",
         gu="મને / અમને {doctor} દ્વારા, મને / અમને સમજાય તેવી ભાષામાં, દર્દી {patient}ની બીમારી – {diagnosis} – અને તેમની હાલની સ્થિતિ વિશે સમજાવવામાં આવ્યું છે."),
    dict(id="need", kind="line", origin="draft",
         en="The operation that is needed, and the reason for it, have been explained to me / us.",
         hi="ज़रूरी ऑपरेशन और उसकी आवश्यकता का कारण मुझे / हमें समझाया गया है।",
         mr="आवश्यक असलेली शस्त्रक्रिया आणि तिची गरज मला / आम्हाला स्पष्ट करून सांगितली आहे.",
         gu="જરૂરી ઓપરેશન અને તેની જરૂરિયાતનું કારણ મને / અમને સમજાવવામાં આવ્યું છે."),
    dict(id="emergency", kind="line", origin="recommended", optional=True, toggle="emergency",
         en="This is an emergency operation, needed to save life or prevent serious harm.",
         hi="यह आपातकालीन ऑपरेशन है, जो जीवन बचाने या गंभीर नुकसान रोकने के लिए ज़रूरी है।",
         mr="ही तातडीची शस्त्रक्रिया आहे, जी जीव वाचवण्यासाठी किंवा गंभीर हानी टाळण्यासाठी आवश्यक आहे.",
         gu="આ તાત્કાલિક ઓપરેશન છે, જે જીવ બચાવવા અથવા ગંભીર નુકસાન અટકાવવા માટે જરૂરી છે."),
    dict(id="operation", kind="line", origin="draft",
         en="Name of the operation: {operation} ({side})", hi="ऑपरेशन का नाम: {operation} ({side})", mr="शस्त्रक्रियेचे नाव: {operation} ({side})", gu="ઓપરેશનનું નામ: {operation} ({side})"),
    dict(id="plain", kind="line", origin="draft",
         en="In simple words: {plain}", hi="सरल शब्दों में: {plain}", mr="सोप्या शब्दांत: {plain}", gu="સરળ શબ્દોમાં: {plain}"),
    dict(id="aims", kind="aims", origin="draft",
         en="Purpose of the operation:", hi="ऑपरेशन का उद्देश्य:", mr="शस्त्रक्रियेचा हेतू:", gu="ઓપરેશનનો હેતુ:"),
    dict(id="risks", kind="risks", origin="draft",
         en="The following possible risks and complications of this operation have been explained to me / us:",
         hi="इस ऑपरेशन के निम्नलिखित संभावित जोखिम और जटिलताएँ मुझे / हमें समझाई गई हैं:",
         mr="या शस्त्रक्रियेतील खालील संभाव्य धोके व गुंतागुंत मला / आम्हाला समजावून सांगितली आहे:",
         gu="આ ઓપરેશનનાં નીચેનાં સંભવિત જોખમો અને ગૂંચવણો મને / અમને સમજાવવામાં આવ્યાં છે:"),
    dict(id="say", kind="say", origin="draft", en="", hi="", mr="", gu=""),
    dict(id="no_guarantee", kind="line", origin="recommended", why="Patients should know the result cannot be promised; the reference hospital form includes it.",
         en="It has been explained to me / us that no guarantee can be given that the operation will improve the condition.",
         hi="मुझे / हमें समझाया गया है कि ऑपरेशन से स्थिति में सुधार होने की कोई गारंटी नहीं दी जा सकती।",
         mr="शस्त्रक्रियेमुळे स्थिती सुधारेलच अशी हमी देता येत नाही, हे मला / आम्हाला समजावून सांगितले आहे.",
         gu="ઓપરેશનથી સ્થિતિમાં સુધારો થશે જ તેવી કોઈ ખાતરી આપી શકાતી નથી, તે મને / અમને સમજાવવામાં આવ્યું છે."),
    dict(id="alternatives", kind="line", origin="recommended", why="Alternatives and the consequences of refusing are part of valid consent (Samira Kohli, Supreme Court of India, 2008).",
         en="Other treatment options, including not having the operation, and what may happen without the operation, have been explained to me / us.",
         hi="इलाज के अन्य विकल्प, ऑपरेशन न कराने का विकल्प, और ऑपरेशन न कराने पर क्या हो सकता है, यह मुझे / हमें समझाया गया है।",
         mr="उपचारांचे इतर पर्याय, शस्त्रक्रिया न करण्याचा पर्याय आणि शस्त्रक्रिया न केल्यास काय होऊ शकते, हे मला / आम्हाला समजावून सांगितले आहे.",
         gu="સારવારના અન્ય વિકલ્પો, ઓપરેશન ન કરાવવાનો વિકલ્પ અને ઓપરેશન ન કરાવીએ તો શું થઈ શકે, તે મને / અમને સમજાવવામાં આવ્યું છે."),
    dict(id="extension", kind="line", origin="recommended", toggle="extension", why="Consent for one procedure does not cover a different one; state in advance what may be added.",
         en="If an unexpected finding during the operation makes an additional procedure necessary in the patient's interest, I / we agree that it may be done.",
         hi="ऑपरेशन के दौरान कोई अनपेक्षित स्थिति मिलने पर, मरीज़ के हित में कोई अतिरिक्त प्रक्रिया आवश्यक हो, तो उसे करने के लिए मेरी / हमारी सहमति है।",
         mr="शस्त्रक्रियेदरम्यान अनपेक्षित स्थिती आढळल्यास, पेशंटच्या हितासाठी आवश्यक असलेली अतिरिक्त प्रक्रिया करण्यास माझी / आमची संमती आहे.",
         gu="ઓપરેશન દરમિયાન અણધારી સ્થિતિ જણાય અને દર્દીના હિતમાં વધારાની પ્રક્રિયા જરૂરી હોય, તો તે કરવા માટે મારી / અમારી સંમતિ છે."),
    dict(id="blood", kind="line", origin="recommended", toggle="blood", why="Blood transfusion is common in neurosurgery and needs to be mentioned.",
         en="A blood transfusion may be needed during or after the operation, and its risks have been explained to me / us.",
         hi="ऑपरेशन के दौरान या बाद में खून चढ़ाने की ज़रूरत पड़ सकती है, और उसके जोखिम मुझे / हमें समझाए गए हैं।",
         mr="शस्त्रक्रियेदरम्यान किंवा नंतर रक्त देण्याची गरज पडू शकते, व त्याचे धोके मला / आम्हाला समजावून सांगितले आहेत.",
         gu="ઓપરેશન દરમિયાન કે પછી લોહી ચઢાવવાની જરૂર પડી શકે છે, અને તેનાં જોખમો મને / અમને સમજાવવામાં આવ્યાં છે."),
    dict(id="anaesthesia", kind="line", origin="recommended", why="Anaesthesia consent is usually taken separately; say so.",
         en="The anaesthetist will explain the anaesthesia and its risks separately.",
         hi="एनेस्थीसिया (बेहोशी) और उसके जोखिम एनेस्थेटिस्ट अलग से समझाएँगे।",
         mr="भूल (ॲनेस्थेशिया) व तिचे धोके भूलतज्ज्ञ स्वतंत्रपणे समजावून सांगतील.",
         gu="એનેસ્થેસિયા (બેહોશી) અને તેનાં જોખમો એનેસ્થેટિસ્ટ અલગથી સમજાવશે."),
    dict(id="questions", kind="line", origin="recommended", why="Shows the family had the chance to ask questions.",
         en="I / We were able to ask questions, and they have been answered.",
         hi="मुझे / हमें प्रश्न पूछने का अवसर मिला और उनके उत्तर दिए गए हैं।",
         mr="मला / आम्हाला प्रश्न विचारण्याची संधी मिळाली व त्यांची उत्तरे देण्यात आली आहेत.",
         gu="મને / અમને પ્રશ્નો પૂછવાની તક મળી અને તેના જવાબ આપવામાં આવ્યા છે."),
    dict(id="consent", kind="line", origin="draft",
         en="Having understood all of the above, I / we give consent for this operation.",
         hi="उपरोक्त सब समझकर इस ऑपरेशन के लिए मेरी / हमारी सहमति है।",
         mr="वरील सर्व समजून घेऊन या शस्त्रक्रियेसाठी माझी / आमची संमती आहे.",
         gu="ઉપરનું બધું સમજીને આ ઓપરેશન માટે મારી / અમારી સંમતિ છે."),
    dict(id="interpreter", kind="line", origin="draft", optional=True, toggle="interpreter", why="Only when an interpreter was used (one of your drafts records this).",
         en="This was explained in {language} with the help of {interpreter} ({relation}).",
         hi="यह {language} भाषा में {interpreter} ({relation}) की सहायता से समझाया गया।",
         mr="हे {language} भाषेत {interpreter} ({relation}) यांच्या मदतीने समजावून सांगितले.",
         gu="આ {language} ભાષામાં {interpreter} ({relation})ની મદદથી સમજાવવામાં આવ્યું."),
    dict(id="doctor_decl", kind="line", origin="recommended", why="A doctor's declaration with date and time records who explained what.",
         en="Doctor's declaration: I have explained the condition, the proposed operation, its purpose, risks and alternatives to the patient / relatives in a language they understand.",
         hi="डॉक्टर की घोषणा: मैंने मरीज़ / रिश्तेदारों को उनकी समझ की भाषा में बीमारी, प्रस्तावित ऑपरेशन, उसका उद्देश्य, जोखिम और विकल्प समझाए हैं।",
         mr="डॉक्टरांचे निवेदन: मी पेशंट / नातेवाइकांना त्यांना समजेल अशा भाषेत आजार, प्रस्तावित शस्त्रक्रिया, तिचा हेतू, धोके व पर्याय समजावून सांगितले आहेत.",
         gu="ડૉક્ટરની જાહેરાત: મેં દર્દી / સગાંને તેમને સમજાય તેવી ભાષામાં બીમારી, સૂચિત ઓપરેશન, તેનો હેતુ, જોખમો અને વિકલ્પો સમજાવ્યાં છે."),
    dict(id="signatures", kind="signatures", origin="draft", en="", hi="", mr="", gu=""),
]

SIGNATURE = dict(
    roles=[
        dict(id="patient", en="Patient", hi="मरीज़", mr="पेशंट", gu="દર્દી", relation=False),
        dict(id="relative1", en="Relative", hi="रिश्तेदार", mr="नातेवाईक", gu="સગાં", relation=True),
        dict(id="relative2", en="Relative", hi="रिश्तेदार", mr="नातेवाईक", gu="સગાં", relation=True),
        dict(id="witness", en="Witness", hi="गवाह", mr="साक्षीदार", gu="સાક્ષી", relation=False),
        dict(id="interpreter", en="Interpreter (if used)", hi="दुभाषिया (यदि हो)", mr="दुभाषी (असल्यास)", gu="દુભાષિયા (જો હોય તો)", relation=True),
        dict(id="doctor", en="Doctor", hi="डॉक्टर", mr="डॉक्टर", gu="ડૉક્ટર", relation=False),
    ],
    fields=dict(
        name=dict(en="Name", hi="नाम", mr="नाव", gu="નામ"),
        relation=dict(en="Relation to patient", hi="मरीज़ से रिश्ता", mr="पेशंटशी नाते", gu="દર્દી સાથેનો સંબંધ"),
        sign=dict(en="Signature", hi="हस्ताक्षर", mr="सही", gu="સહી"),
        date=dict(en="Date", hi="दिनांक", mr="दिनांक", gu="તારીખ"),
        time=dict(en="Time", hi="समय", mr="वेळ", gu="સમય"),
    ),
)

# Procedure-specific sentences, placed after the risk list. origin as above.
SAY = {
    "moyamoya-edas": [dict(origin="draft",
        en="This operation is only to improve the blood supply to the brain. It is not expected to bring back strength that has already been lost, and how much strength returns cannot be predicted.",
        hi="यह ऑपरेशन केवल मस्तिष्क की रक्त आपूर्ति सुधारने के लिए है। इससे पहले से गई ताकत वापस आने की अपेक्षा नहीं है, और कितनी ताकत लौटेगी यह पहले से बताया नहीं जा सकता।",
        mr="ही शस्त्रक्रिया फक्त मेंदूचा रक्तपुरवठा सुधारण्यासाठी आहे. आधीच गेलेली ताकद यामुळे परत येईल अशी अपेक्षा नाही, आणि ताकद कितपत परत येईल हे आधी सांगता येत नाही.",
        gu="આ ઓપરેશન ફક્ત મગજનો રક્તપુરવઠો સુધારવા માટે છે. પહેલેથી ગયેલી તાકાત પાછી આવે તેવી અપેક્ષા નથી, અને કેટલી તાકાત પાછી આવશે તે અગાઉથી કહી શકાતું નથી.")],
    "depressed-fracture": [dict(origin="draft",
        en="If the bone is broken into many pieces, an implant may be needed in its place.",
        hi="यदि हड्डी कई टुकड़ों में टूटी हो, तो उसकी जगह इम्प्लांट लगाने की ज़रूरत पड़ सकती है।",
        mr="हाडाचे अनेक तुकडे झाले असल्यास, त्या जागी इम्प्लांट बसवण्याची गरज पडू शकते.",
        gu="જો હાડકું ઘણા ટુકડામાં તૂટ્યું હોય, તો તેની જગ્યાએ ઇમ્પ્લાન્ટ મૂકવાની જરૂર પડી શકે.")],
    "dorsal-tumour-fixation": [dict(origin="draft",
        en="Because this tumour is made of blood vessels and can bleed heavily, only part of it may be removed, and radiotherapy will be needed later.",
        hi="यह गांठ रक्त वाहिकाओं से बनी है और इससे बहुत खून बह सकता है, इसलिए इसका केवल कुछ भाग निकाला जा सकता है, और बाद में रेडिएशन थेरेपी की ज़रूरत होगी।",
        mr="ही गाठ रक्तवाहिन्यांची असल्याने मोठ्या प्रमाणात रक्तस्राव होऊ शकतो, त्यामुळे गाठीचे अर्धवट छेदन होऊ शकते, आणि पुढे रेडिएशन थेरपीची गरज लागेल.",
        gu="આ ગાંઠ રક્તવાહિનીઓની બનેલી છે અને તેમાંથી ઘણું લોહી વહી શકે છે, તેથી તેનો થોડો ભાગ જ કાઢી શકાય, અને પછીથી રેડિયેશન થેરાપીની જરૂર પડશે.")],
    "dorsal-tumour-excision": [dict(origin="draft",
        en="How much strength returns in the legs, and when, will only be known with time.",
        hi="पैरों की ताकत कितनी और कब तक लौटेगी, यह समय के साथ ही पता चलेगा।",
        mr="पायांची ताकद किती व कधीपर्यंत परत येईल हे कालांतराने ठरेल.",
        gu="પગની તાકાત કેટલી અને ક્યાં સુધીમાં પાછી આવશે, તે સમય સાથે જ ખબર પડશે.")],
    "dc-stroke": [
        dict(origin="draft",
             en="This is a life-saving operation. It does not reverse the damage already caused by the stroke, and the patient may survive with severe disability.",
             hi="यह जीवन बचाने वाला ऑपरेशन है। इससे स्ट्रोक से हुआ नुकसान ठीक नहीं होता, और मरीज़ गंभीर विकलांगता के साथ जीवित रह सकता है।",
             mr="ही जीव वाचवणारी शस्त्रक्रिया आहे. पक्षाघातामुळे आधीच झालेले नुकसान यामुळे भरून निघत नाही, आणि पेशंट गंभीर अपंगत्वासह जगू शकतो.",
             gu="આ જીવ બચાવનારું ઓપરેશન છે. સ્ટ્રોકથી થયેલું નુકસાન તેનાથી પાછું નથી આવતું, અને દર્દી ગંભીર અપંગતા સાથે જીવી શકે છે."),
        dict(origin="draft",
             en="The removed bone will be kept in the abdomen, thigh or a bone bank, and replaced in a later operation.",
             hi="निकाली गई हड्डी पेट, जाँघ या बोन बैंक में रखी जाएगी और बाद के ऑपरेशन में वापस लगाई जाएगी।",
             mr="काढलेले हाड पोटात, मांडीत किंवा बोन बँकेत ठेवले जाईल व नंतरच्या शस्त्रक्रियेत परत बसवले जाईल.",
             gu="કાઢેલું હાડકું પેટ, સાથળ કે બોન બેંકમાં રાખવામાં આવશે અને પછીના ઓપરેશનમાં પાછું મૂકાશે.")],
    "dc-evacuation": [dict(origin="recommended",
        en="The removed bone will be kept safely and replaced in a later operation.",
        hi="निकाली गई हड्डी सुरक्षित रखी जाएगी और बाद के ऑपरेशन में वापस लगाई जाएगी।",
        mr="काढलेले हाड सुरक्षित ठेवले जाईल व नंतरच्या शस्त्रक्रियेत परत बसवले जाईल.",
        gu="કાઢેલું હાડકું સુરક્ષિત રાખવામાં આવશે અને પછીના ઓપરેશનમાં પાછું મૂકાશે.")],
    "evd": [dict(origin="recommended",
        en="The drain is temporary. A permanent shunt may be needed later.",
        hi="यह नली अस्थायी है। बाद में स्थायी शंट की ज़रूरत पड़ सकती है।",
        mr="ही नळी तात्पुरती आहे. पुढे कायमस्वरूपी शंटची गरज पडू शकते.",
        gu="આ નળી કામચલાઉ છે. પછીથી કાયમી શન્ટની જરૂર પડી શકે.")],
}

# Resident checklist (English: it is for the doctor, not the family).
CHECKLIST = [
    dict(id="before", title="Before you start", items=[
        ("Who consents. A competent adult patient gives their own consent. Relatives consent on the patient's behalf only when the patient cannot (unconscious, lacks capacity) or is under 18; write down why the patient did not sign.", "law"),
        ("Language. Explain in the language the patient and family understand. If you use an interpreter, record their name and relation.", "draft"),
        ("Right operation, side and level. Write them in full, without abbreviations.", "form"),
        ("Who explains. The operating surgeon, or a doctor who knows the operation well, should take the consent.", "practice"),
    ]),
    dict(id="explain", title="What to explain", items=[
        ("The diagnosis and the patient's present neurological condition.", "draft"),
        ("What the operation is, in simple words.", "draft"),
        ("Its purpose, and what it will not do (for example, it will not bring back strength already lost).", "draft"),
        ("The risks: the common ones, and the serious ones even if rare (paralysis, risk to life).", "law"),
        ("Alternatives, including not operating, and what is likely to happen without the operation.", "law"),
        ("Implants, drains, blood transfusion, ICU or ventilator stay, and extra procedures that may be needed.", "draft"),
        ("Treatment that may follow (radiotherapy, cranioplasty, shunt, rehabilitation) and the expected recovery.", "draft"),
        ("Approximate hospital stay and cost, if your hospital requires it.", "practice"),
    ]),
    dict(id="record", title="Recording it", items=[
        ("Each person signing: name, relation to the patient, signature, date and time.", "draft"),
        ("A witness, and the interpreter if one was used.", "form"),
        ("Doctor's name, signature, date and time.", "form"),
        ("Strike through blank lines so nothing can be added later.", "practice"),
        ("Separate consents as your hospital requires (anaesthesia, blood, high-risk, photography or teaching).", "form"),
        ("Take consent again if the plan, the operating surgeon or the patient's condition changes.", "form"),
    ]),
    dict(id="avoid", title="Do not write", items=[
        ("'The doctor is not responsible for any complications', or any waiver of liability. It does not remove the duty of care and can make the consent look unfair.", "practice"),
        ("'We have no complaints about the doctors and staff.' It is not part of consent.", "practice"),
        ("Percentages you cannot source.", "practice"),
        ("Abbreviations only (write 'cerebrospinal fluid leak', not just 'CSF').", "form"),
    ]),
]
CHECK_SOURCES = {
    "law": "Samira Kohli v. Dr Prabha Manchanda, Supreme Court of India, (2008) 2 SCC 1: real and valid consent",
    "draft": "Your department's consent drafts",
    "form": "Reference hospital consent form",
    "practice": "Good practice (editorial)",
}

# "I / We" forms, resolved by who is signing: (combined form, patient signs, relatives sign). Order matters (longest first).
PRONOUNS = {
    "en": [["I / We", "I", "We"], ["I / we", "I", "we"], ["me / us", "me", "us"], ["the patient / relatives", "the patient", "the relatives"], ["my / our", "my", "our"]],
    "hi": [["मुझे / हमें", "मुझे", "हमें"], ["मेरी / हमारी", "मेरी", "हमारी"], ["मरीज़ / रिश्तेदारों", "मरीज़", "रिश्तेदारों"], ["मेरा / हमारा", "मेरा", "हमारा"]],
    "mr": [["मला / आम्हाला", "मला", "आम्हाला"], ["माझी / आमची", "माझी", "आमची"], ["पेशंट / नातेवाइकांना", "पेशंटला", "नातेवाइकांना"], ["माझा / आमचा", "माझा", "आमचा"]],
    "gu": [["મને / અમને", "મને", "અમને"], ["મારી / અમારી", "મારી", "અમારી"], ["દર્દી / સગાંને", "દર્દીને", "સગાંને"], ["મારો / અમારો", "મારો", "અમારો"]],
}
