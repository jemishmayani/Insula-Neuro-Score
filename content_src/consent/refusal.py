# -*- coding: utf-8 -*-
"""Informed refusal of treatment / Leaving Against Medical Advice (LAMA): wording pattern.

Same principles as the consent pattern (Samira Kohli v. Dr. Prabha Manchanda, 2008): the patient (or, when the
patient cannot decide, the relative deciding) must be told, in a language they understand, the nature of the
illness, the treatment advised and why, the risks of refusing or delaying it, and the alternatives. The record
shows that this was explained and understood, who decided, that the decision may be changed at any time, and
when to return urgently. It contains NO liability waiver or "no complaints" wording.

Pronoun pairs ("I / we", "मुझे / हमें", ...) are resolved by the app from who signs (pattern.PRONOUNS).
Blocks with "mode" appear only for that mode (refuse | lama); "when" names a form switch.
"""

TITLES = dict(
    refuse=dict(en="INFORMED REFUSAL OF TREATMENT", hi="जानकारी समझकर इलाज से इनकार – घोषणा पत्र",
                mr="माहिती समजून उपचार नाकारल्याचे निवेदन", gu="માહિતી સમજીને સારવારનો ઇનકાર – નિવેદન"),
    lama=dict(en="LEAVING AGAINST MEDICAL ADVICE (LAMA)", hi="चिकित्सकीय सलाह के विरुद्ध अस्पताल छोड़ना (LAMA)",
              mr="वैद्यकीय सल्ल्याविरुद्ध रुग्णालय सोडणे (LAMA)", gu="તબીબી સલાહ વિરુદ્ધ હોસ્પિટલ છોડવી (LAMA)"),
)

BLOCKS = [
    dict(id="diagnosis", kind="line",
         en="I / We have been told by {doctor}, in a language I / we understand, about the illness of the patient {patient}: {diagnosis}, and about the patient's present condition.",
         hi="मुझे / हमें {doctor} ने, मेरी / हमारी समझ में आने वाली भाषा में, मरीज़ {patient} की बीमारी – {diagnosis} – और उनकी वर्तमान स्थिति के बारे में समझाया है।",
         mr="मला / आम्हाला {doctor} यांनी, मला / आम्हाला समजेल अशा भाषेत, पेशंट {patient} यांच्या आजाराबद्दल – {diagnosis} – आणि त्यांच्या सध्याच्या स्थितीबद्दल माहिती दिली आहे.",
         gu="મને / અમને {doctor} દ્વારા, મને / અમને સમજાય તેવી ભાષામાં, દર્દી {patient}ની બીમારી – {diagnosis} – અને તેમની હાલની સ્થિતિ વિશે સમજાવવામાં આવ્યું છે."),
    dict(id="advised", kind="line",
         en="The doctor has advised the following treatment: {operation}. In simple words: {plain}",
         hi="डॉक्टर ने यह इलाज करवाने की सलाह दी है: {operation}। सरल शब्दों में: {plain}",
         mr="डॉक्टरांनी पुढील उपचार करण्याचा सल्ला दिला आहे: {operation}. सोप्या शब्दांत: {plain}",
         gu="ડૉક્ટરે નીચેની સારવાર કરાવવાની સલાહ આપી છે: {operation}. સરળ શબ્દોમાં: {plain}"),
    dict(id="urgent", kind="line", when="urgent",
         en="This treatment is needed urgently. Delay can be dangerous.",
         hi="यह इलाज तुरंत ज़रूरी है। देर करना खतरनाक हो सकता है।",
         mr="हे उपचार तातडीने आवश्यक आहेत. उशीर करणे धोकादायक ठरू शकते.",
         gu="આ સારવાર તાત્કાલિક જરૂરી છે. મોડું કરવું જોખમી બની શકે છે."),
    dict(id="risks", kind="risks",
         en="The doctor has explained what may happen if this treatment is not done, or is delayed:",
         hi="डॉक्टर ने समझाया है कि यह इलाज न करवाने पर या इसमें देर होने पर क्या हो सकता है:",
         mr="हे उपचार न केल्यास किंवा त्यांना उशीर झाल्यास काय होऊ शकते, हे डॉक्टरांनी समजावून सांगितले आहे:",
         gu="આ સારવાર ન કરાવીએ અથવા તેમાં મોડું થાય તો શું થઈ શકે, તે ડૉક્ટરે સમજાવ્યું છે:"),
    dict(id="alternatives", kind="line",
         en="Other options, and their limits, have been explained to me / us: {alternatives}",
         hi="अन्य विकल्प और उनकी सीमाएँ मुझे / हमें समझाई गई हैं: {alternatives}",
         mr="इतर पर्याय आणि त्यांच्या मर्यादा मला / आम्हाला समजावून सांगितल्या आहेत: {alternatives}",
         gu="અન્ય વિકલ્પો અને તેમની મર્યાદાઓ મને / અમને સમજાવવામાં આવી છે: {alternatives}"),
    dict(id="questions", kind="line",
         en="I / We were able to ask questions, and they have been answered.",
         hi="मुझे / हमें प्रश्न पूछने का अवसर मिला और उनके उत्तर दिए गए हैं।",
         mr="मला / आम्हाला प्रश्न विचारण्याची संधी मिळाली व त्यांची उत्तरे देण्यात आली आहेत.",
         gu="મને / અમને પ્રશ્નો પૂછવાની તક મળી અને તેના જવાબ આપવામાં આવ્યા છે."),
    dict(id="capacity_patient", kind="line", decider="patient",
         en="The patient is conscious, understands what has been explained, and is able to make this decision.",
         hi="मरीज़ होश में हैं, समझाई गई बातें समझते हैं और यह निर्णय लेने में सक्षम हैं।",
         mr="पेशंट शुद्धीवर आहेत, समजावून सांगितलेले त्यांना समजते आणि हा निर्णय घेण्यास ते सक्षम आहेत.",
         gu="દર્દી ભાનમાં છે, સમજાવેલી વાત સમજે છે અને આ નિર્ણય લેવા સક્ષમ છે."),
    dict(id="capacity_relative", kind="line", decider="relative",
         en="The patient is not able to make this decision. It has been taken by {decider} ({relation}).",
         hi="मरीज़ यह निर्णय लेने की स्थिति में नहीं हैं। यह निर्णय {decider} ({relation}) ने लिया है।",
         mr="पेशंट हा निर्णय घेण्याच्या स्थितीत नाहीत. हा निर्णय {decider} ({relation}) यांनी घेतला आहे.",
         gu="દર્દી આ નિર્ણય લેવાની સ્થિતિમાં નથી. આ નિર્ણય {decider} ({relation}) દ્વારા લેવામાં આવ્યો છે."),
    dict(id="decision_refuse", kind="line", mode="refuse",
         en="Having understood all of the above, of my / our own free will, I / we do not give consent for the treatment advised.",
         hi="उपरोक्त सब समझकर, अपनी इच्छा से, सलाह दिए गए इलाज के लिए मेरी / हमारी सहमति नहीं है।",
         mr="वरील सर्व समजून घेऊन, स्वेच्छेने, सुचवलेल्या उपचारांसाठी माझी / आमची संमती नाही.",
         gu="ઉપરનું બધું સમજીને, સ્વેચ્છાએ, સૂચવેલી સારવાર માટે મારી / અમારી સંમતિ નથી."),
    dict(id="decision_lama", kind="line", mode="lama",
         en="Having understood all of the above, the decision for the patient to leave the hospital against medical advice is my / our own, made freely.",
         hi="उपरोक्त सब समझकर, डॉक्टर की सलाह के विरुद्ध मरीज़ के अस्पताल छोड़ने का निर्णय मेरा / हमारा अपना है, और अपनी इच्छा से लिया गया है।",
         mr="वरील सर्व समजून घेऊन, वैद्यकीय सल्ल्याविरुद्ध पेशंटने रुग्णालय सोडण्याचा निर्णय माझा / आमचा स्वतःचा आहे आणि तो स्वेच्छेने घेतला आहे.",
         gu="ઉપરનું બધું સમજીને, તબીબી સલાહ વિરુદ્ધ દર્દીના હોસ્પિટલ છોડવાનો નિર્ણય મારો / અમારો પોતાનો છે અને સ્વેચ્છાએ લીધેલો છે."),
    dict(id="change_mind", kind="line",
         en="I / We have been told that this decision can be changed at any time, and that the patient will be treated if they come back.",
         hi="मुझे / हमें बताया गया है कि यह निर्णय कभी भी बदला जा सकता है, और वापस आने पर मरीज़ का इलाज किया जाएगा।",
         mr="मला / आम्हाला सांगितले आहे की हा निर्णय कधीही बदलता येतो, आणि परत आल्यावर पेशंटवर उपचार केले जातील.",
         gu="મને / અમને જણાવવામાં આવ્યું છે કે આ નિર્ણય ક્યારેય પણ બદલી શકાય છે, અને પાછા આવતાં દર્દીની સારવાર કરવામાં આવશે."),
    dict(id="return", kind="warn",
         en="I / We have been told to come back at once, or go to the nearest hospital, if any of these happen:",
         hi="मुझे / हमें बताया गया है कि इनमें से कुछ भी होने पर तुरंत वापस आएँ या नज़दीकी अस्पताल जाएँ:",
         mr="यापैकी काहीही झाल्यास लगेच परत यावे किंवा जवळच्या रुग्णालयात जावे, असे मला / आम्हाला सांगितले आहे:",
         gu="આમાંથી કંઈ પણ થાય તો તરત પાછા આવવું અથવા નજીકની હોસ્પિટલમાં જવું, એમ મને / અમને જણાવવામાં આવ્યું છે:"),
    dict(id="summary", kind="line", mode="lama",
         en="I / We have been given a written summary of the illness and the treatment so far.",
         hi="मुझे / हमें बीमारी और अब तक के इलाज का लिखित सारांश दिया गया है।",
         mr="मला / आम्हाला आजार आणि आतापर्यंतच्या उपचारांचा लेखी सारांश देण्यात आला आहे.",
         gu="મને / અમને બીમારી અને અત્યાર સુધીની સારવારનો લેખિત સારાંશ આપવામાં આવ્યો છે."),
    dict(id="reason", kind="line", when="reason",
         en="Reason given: {reason}", hi="बताया गया कारण: {reason}", mr="सांगितलेले कारण: {reason}", gu="જણાવેલું કારણ: {reason}"),
    dict(id="interpreter", kind="line", when="interpreter",
         en="This was explained in {language} with the help of {interpreter} ({relation}).",
         hi="यह {language} भाषा में {interpreter} ({relation}) की सहायता से समझाया गया।",
         mr="हे {language} भाषेत {interpreter} ({relation}) यांच्या मदतीने समजावून सांगितले.",
         gu="આ {language} ભાષામાં {interpreter} ({relation})ની મદદથી સમજાવવામાં આવ્યું."),
    dict(id="doctor_decl", kind="line",
         en="Doctor's declaration: I have explained the condition, the treatment advised, the risks of refusing it and the alternatives to the patient / relatives in a language they understand, and answered their questions.",
         hi="डॉक्टर की घोषणा: मैंने मरीज़ / रिश्तेदारों को उनकी समझ की भाषा में बीमारी, सलाह दिया गया इलाज, उसे न कराने के जोखिम और विकल्प समझाए हैं, और उनके प्रश्नों के उत्तर दिए हैं।",
         mr="डॉक्टरांचे निवेदन: मी पेशंट / नातेवाइकांना त्यांना समजेल अशा भाषेत आजार, सुचवलेले उपचार, ते नाकारण्याचे धोके व पर्याय समजावून सांगितले आहेत, आणि त्यांच्या प्रश्नांची उत्तरे दिली आहेत.",
         gu="ડૉક્ટરની જાહેરાત: મેં દર્દી / સગાંને તેમને સમજાય તેવી ભાષામાં બીમારી, સૂચવેલી સારવાર, તેનો ઇનકાર કરવાનાં જોખમો અને વિકલ્પો સમજાવ્યાં છે, અને તેમના પ્રશ્નોના જવાબ આપ્યા છે."),
    dict(id="signatures", kind="signatures", en="", hi="", mr="", gu=""),
    dict(id="refused_sign", kind="footnote",
         en="Refused to sign – witnessed by:", hi="हस्ताक्षर करने से इनकार किया – गवाह:",
         mr="सही करण्यास नकार दिला – साक्षीदार:", gu="સહી કરવાનો ઇનકાર કર્યો – સાક્ષી:"),
]

# Sub-specialties with their own default lists: "*" items are not ticked for them by default.
OWN_DEFAULTS = ["spine"]

# Risks of refusing or delaying. "default": sub-specialties where it is ticked by default ("*" = every sub-specialty not in OWN_DEFAULTS).
RISKS = [
    dict(id="worse", default=["*", "spine"], en="The illness may get worse.", hi="बीमारी बढ़ सकती है।", mr="आजार वाढू शकतो.", gu="બીમારી વધી શકે છે."),
    dict(id="coma", default=["*"], en="Increasing drowsiness and unconsciousness (coma)", hi="नींद/बेहोशी बढ़ना और पूरी तरह बेहोश हो जाना (कोमा)",
         mr="ग्लानी वाढणे आणि पूर्ण बेशुद्ध होणे (कोमा)", gu="ઘેન વધવું અને સંપૂર્ણ બેભાન થઈ જવું (કોમા)"),
    dict(id="disability", default=["*"], en="Permanent disability, such as weakness of the arms or legs, or loss of speech, vision or memory",
         hi="स्थायी विकलांगता, जैसे हाथ-पैरों में कमज़ोरी, या बोलने, देखने या याददाश्त की क्षमता चली जाना",
         mr="कायमचे अपंगत्व, उदा. हात-पायांत अशक्तपणा, किंवा बोलणे, दृष्टी किंवा स्मरणशक्ती जाणे",
         gu="કાયમી અપંગતા, જેમ કે હાથ-પગમાં નબળાઈ, અથવા બોલવાની, જોવાની કે યાદશક્તિ જતી રહેવી"),
    dict(id="paralysis", default=["spine"], en="Permanent paralysis of the arms and/or legs, and loss of bladder and bowel control",
         hi="हाथ और/या पैरों का स्थायी लकवा, और पेशाब-शौच पर नियंत्रण खो जाना",
         mr="हात आणि/किंवा पायांचा कायमचा लकवा, आणि लघवी-शौचावरील नियंत्रण जाणे",
         gu="હાથ અને/અથવા પગનો કાયમી લકવો, અને પેશાબ-ઝાડા પર નિયંત્રણ ગુમાવવું"),
    dict(id="seizures", default=["*"], en="Fits (seizures)", hi="झटके / दौरे (सीज़र)", mr="झटके / आकडी (सीझर)", gu="આંચકી / ખેંચ (સીઝર)"),
    dict(id="breathing", default=["critical"], en="Breathing difficulty needing a breathing machine (ventilator)",
         hi="साँस लेने में तकलीफ़, जिसके लिए साँस की मशीन (वेंटिलेटर) की ज़रूरत पड़े",
         mr="श्वास घेण्यास त्रास होऊन श्वासयंत्राची (व्हेंटिलेटर) गरज पडणे",
         gu="શ્વાસ લેવામાં તકલીફ, જેના માટે શ્વાસ મશીન (વેન્ટિલેટર)ની જરૂર પડે"),
    dict(id="later", default=["*", "spine"], en="A bigger or more urgent operation may be needed later, with higher risk",
         hi="बाद में बड़ा या ज़्यादा आपातकालीन ऑपरेशन करना पड़ सकता है, जिसमें जोखिम ज़्यादा होगा",
         mr="नंतर मोठी किंवा अधिक तातडीची शस्त्रक्रिया करावी लागू शकते, ज्यात धोका जास्त असेल",
         gu="પછીથી મોટું અથવા વધુ તાત્કાલિક ઓપરેશન કરવું પડી શકે, જેમાં જોખમ વધારે હશે"),
    dict(id="death", default=["*", "spine"], en="Risk to life (death)", hi="जान का खतरा (मृत्यु)", mr="जिवाला धोका (मृत्यू)", gu="જીવનું જોખમ (મૃત્યુ)"),
]

# Warning signs to return for. Same default rule as RISKS.
WARN = [
    dict(id="drowsy", default=["*"], en="Increasing drowsiness or confusion", hi="नींद/बेहोशी बढ़ना या भ्रम होना", mr="ग्लानी वाढणे किंवा गोंधळल्यासारखे होणे", gu="ઘેન વધવું અથવા મૂંઝવણ થવી"),
    dict(id="vomiting", default=["*"], en="Repeated vomiting or severe headache", hi="बार-बार उल्टी या तेज़ सिरदर्द", mr="वारंवार उलट्या किंवा तीव्र डोकेदुखी", gu="વારંવાર ઉલટી અથવા તીવ્ર માથાનો દુખાવો"),
    dict(id="weakness", default=["*", "spine"], en="New weakness, numbness, or difficulty speaking", hi="नई कमज़ोरी, सुन्नपन या बोलने में कठिनाई",
         mr="नवीन अशक्तपणा, बधिरपणा किंवा बोलण्यास त्रास", gu="નવી નબળાઈ, ખાલી ચડવી અથવા બોલવામાં તકલીફ"),
    dict(id="fits", default=["*"], en="Fits (seizures)", hi="झटके / दौरे (सीज़र)", mr="झटके / आकडी (सीझर)", gu="આંચકી / ખેંચ (સીઝર)"),
    dict(id="bladder", default=["spine"], en="Loss of control of urine or stools", hi="पेशाब या शौच पर नियंत्रण न रहना", mr="लघवी किंवा शौचावर नियंत्रण न राहणे", gu="પેશાબ કે ઝાડા પર નિયંત્રણ ન રહેવું"),
    dict(id="breathing", default=["spine", "critical"], en="Difficulty breathing", hi="साँस लेने में तकलीफ़", mr="श्वास घेण्यास त्रास", gu="શ્વાસ લેવામાં તકલીફ"),
    dict(id="fever", default=[], en="Fever, or discharge from the wound", hi="बुखार, या घाव से पानी/मवाद आना", mr="ताप, किंवा जखमेतून पाणी/पू येणे", gu="તાવ, અથવા ઘામાંથી પાણી/પરુ નીકળવું"),
]

PLACEHOLDERS = dict(
    alternatives=dict(en="alternatives discussed", hi="चर्चा किए गए विकल्प", mr="चर्चा केलेले पर्याय", gu="ચર્ચા કરેલા વિકલ્પો"),
    decider=dict(en="name of the person deciding", hi="निर्णय लेने वाले का नाम", mr="निर्णय घेणाऱ्याचे नाव", gu="નિર્ણય લેનારનું નામ"),
    reason=dict(en="reason", hi="कारण", mr="कारण", gu="કારણ"),
)

# Witness for a refusal is a member of staff.
WITNESS = dict(en="Witness (staff)", hi="गवाह (स्टाफ़)", mr="साक्षीदार (कर्मचारी)", gu="સાક્ષી (સ્ટાફ)")

# Doctor's own note (English only, on the printed sheet).
DOCTOR_NOTE = "Doctor's note: senior informed (name, time) ________ · MLC / police intimation, if applicable ________"
