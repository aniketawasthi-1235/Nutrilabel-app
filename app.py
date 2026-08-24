import io
import qrcode
import streamlit as st
from gtts import gTTS

# Configure Page Layout & Styling
st.set_page_config(
    page_title="NutriLabel QR",
    page_icon="🏷️",
    layout="centered"
)

# Custom Mobile Card & Button CSS
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        height: 75px;
        font-size: 18px !important;
        font-weight: bold !important;
        border-radius: 12px !important;
        margin-bottom: 8px;
    }
    .report-card {
        padding: 16px;
        border-radius: 10px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 1. 12-LANGUAGE DICTIONARY & COMPREHENSIVE LOCALIZED DATA
# ============================================================

LANGUAGES = [
    {"name": "English", "native": "English", "code": "en"},
    {"name": "Hindi", "native": "हिन्दी", "code": "hi"},
    {"name": "Bengali", "native": "বাংলা", "code": "bn"},
    {"name": "Marathi", "native": "मराठी", "code": "mr"},
    {"name": "Tamil", "native": "தமிழ்", "code": "ta"},
    {"name": "Telugu", "native": "తెలుగు", "code": "te"},
    {"name": "Gujarati", "native": "ગુજરાતી", "code": "gu"},
    {"name": "Kannada", "native": "કન્નડ / ಕನ್ನಡ", "code": "kn"},
    {"name": "Malayalam", "native": "മലയാളം", "code": "ml"},
    {"name": "Urdu", "native": "اردو", "code": "ur"},
    {"name": "Punjabi", "native": "ਪੰਜਾਬੀ", "code": "pa"},
    {"name": "Nepali", "native": "नेपाली", "code": "ne"}
]

PRODUCT_DATA = {
    "maggi": {
        "name": "Maggi 2-Minute Instant Masala Noodles",
        "reports": {
            "en": {
                "allergens": "🛑 ALLERGEN WARNING: Contains Wheat (Gluten) and Groundnut (Peanut). May contain traces of Milk, Soy, and Oats.",
                "conditions": "⚠️ HEALTH RESTRICTIONS: Unsafe for Hypertension (High Sodium: 1000 mg/100g) and Kidney Disease. Not suitable for Diabetes or High Cholesterol.",
                "ingredients": "• Noodle Cake: Refined Wheat Flour (Maida), Palm Oil, Salt, Wheat Gluten, INS 508, 412, 501i, 500i, 451i.\n• Tastemaker: Mixed Spices (26.2%) (Onion, Coriander, Chilli, Turmeric, Garlic, Cumin, Aniseed, Ginger, Black Pepper, Clove, Cardamom, Nutmeg), Hydrolysed Groundnut Protein, Sugar, Starch.",
                "audio": "Warning report for Maggi Masala Noodles. Contains wheat gluten and peanut protein. High in sodium and saturated fats. Not recommended for blood pressure, kidney disease, or diabetes patients."
            },
            "hi": {
                "allergens": "🛑 एलर्जी चेतावनी: इसमें गेहूं (ग्लूटेन) और मूंगफली का प्रोटीन शामिल है। इसमें दूध और सोया के अंश हो सकते हैं।",
                "conditions": "⚠️ स्वास्थ्य प्रतिबंध: उच्च सोडियम (1000mg) के कारण हाई बीपी और किडनी रोगियों के लिए हानिकारक। डायबिटीज और कोलेस्ट्रॉल में अनुशंसित नहीं।",
                "ingredients": "• नूडल्स: मैदा, पाम तेल, नमक, गेहूं का ग्लूटेन, INS 508, 412, 501i, 500i, 451i।\n• मसाला: मिश्रित मसाले (26.2%) (प्याज, धनिया, मिर्च, हल्दी, लहसुन, जीरा, सौंफ, अदरक, काली मिर्च, लौंग), मूंगफली प्रोटीन, चीनी।",
                "audio": "मैगी मसाला नूडल्स की स्वास्थ्य चेतावनी। इसमें गेहूं का ग्लूटेन और मूंगफली है। सोडियम अधिक होने के कारण बीपी, किडनी और शुगर के मरीजों के लिए हानिकारक है।"
            },
            "bn": {
                "allergens": "🛑 অ্যালার্জেন সতর্কতা: এতে গম (গ্লুটেন) এবং বাদাম (চীনাবাদাম) রয়েছে। দুধ ও সয়ার অংশ থাকতে পারে।",
                "conditions": "⚠️ স্বাস্থ্য ঝুঁকি: উচ্চ সোডিয়াম যুক্ত হওয়ায় উচ্চ রক্তচাপ ও কিডনি রোগীদের জন্য ক্ষতিকর। ডায়াবেটিস ও হৃদরোগীদের জন্য অনুপযোগী।",
                "ingredients": "• নুডুলস: ময়দা, পাম অয়েল, লবণ, গমের গ্লুটেন, থিকনার।\n• মশলা: মিশ্র মশলা (২৬.২%) (পেঁয়াজ, ধনে, লঙ্কা, হলুদ, রসুন, জিরে, আদা, গোলমরিচ), বাদাম প্রোটিন, চিনি।",
                "audio": "ম্যাগি নুডুলসের স্বাস্থ্য সতর্কবার্তা। এতে গম ও চীনাবাদাম রয়েছে। অতিরিক্ত সোডিয়ামের কারণে উচ্চ রক্তচাপ, কিডনি ও ডায়াবেটিস রোগীদের খাওয়া নিষেধ।"
            },
            "mr": {
                "allergens": "🛑 ॲलर्जी इशारा: यामध्ये गव्हाचे ग्लूटेन आणि भुईमूग (शेंगदाणा) समाविष्ट आहे. दूध व सोयाचे अंश असू शकतात.",
                "conditions": "⚠️ आरोग्य धोके: जास्त सोडियममुळे (1000mg) उच्च रक्तदाब आणि मूत्रपिंड (किडनी) विकारांवर अत्यंत हानिकारक. मधुमेह असलेल्यांनी टाळावे.",
                "ingredients": "• नूडल्स: मैदा, पाम तेल, मीठ, गव्हाचे ग्लूटेन, INS 508, 412.\n• मसाला: मिश्रित मसाले (26.2%) (कांदा, कोथिंबीर, मिरची, हळद, लसूण, जिरे, आले), भुईमूग प्रोटीन, साखर.",
                "audio": "मॅगी नूडल्सची आरोग्य माहिती. यात ग्लूटेन आणि शेंगदाणे आहेत. जास्त मिठा मुळे बीपी, किडनी आणि डायबिटीसच्या रुग्णांसाठी हे सुरक्षित नाही."
            },
            "ta": {
                "allergens": "🛑 ஒவ்வாமை எச்சரிக்கை: கோதுமை (குளூட்டன்) மற்றும் நிலக்கடலை உள்ளது. பால் மற்றும் சோயா தடயங்கள் இருக்கலாம்.",
                "conditions": "⚠️ சுகாதார எச்சரிக்கை: அதிக சோடியம் உள்ளதால் உயர் ரத்த அழுத்தம் மற்றும் சிறுநீரக நோயாளிகளுக்கு பாதுகாப்பற்றது. சர்க்கரை நோயாளிகள் தவிர்க்கவும்.",
                "ingredients": "• நூடுல்ஸ்: சுத்திகரிக்கப்பட்ட கோதுமை மாவு, பாம் ஆயில், உப்பு, கோதுமை குளூட்டன்.\n• மசாலா: கலப்பு மசாலா பொருட்கள் (26.2%) (வெங்காயம், கொத்தமல்லி, மிளகாய், மஞ்சள், பூண்டு, சீரகம், இஞ்சி), நிலக்கடலை புரதம், சர்க்கரை.",
                "audio": "மேகி நூடுல்ஸ் எச்சரிக்கை அறிக்கை. இதில் கோதுமை மற்றும் நிலக்கடலை உள்ளது. அதிக உப்பு இருப்பதால் ரத்த அழுத்தம் மற்றும் சர்க்கரை நோயாளிகளுக்கு உகந்ததல்ல."
            },
            "te": {
                "allergens": "🛑 అలెర్జీ హెచ్చరిక: ఇందులో గోధుమ (గ్లూటెన్) మరియు వేరుశెనగ ఉన్నాయి. పాలు మరియు సోయా ఉండే అవకాశం ఉంది.",
                "conditions": "⚠️ ఆరోగ్య పరిమితులు: అధిక సోడియం కారణంగా బీపీ (రక్తపోటు) మరియు కిడ్నీ రోగులకు సురక్షితం కాదు. షుగర్ ఉన్నవారు వాడకూడదు.",
                "ingredients": "• నూడుల్స్: మైదా, పామ్ ఆయిల్, ఉప్పు, గోధుమ గ్లూటెన్.\n• మసాలా: మిశ్రమ మసాలాలు (26.2%) (ఉల్లిపాయ, ధనియాలు, మిరపకాయ, పసుపు, వెల్లుల్లి, జీలకర్ర, అల్లం), వేరుశెనగ ప్రొటీన్, చక్కెర.",
                "audio": "మ్యాగీ నూడుల్స్ ఆరోగ్య నివేదిక. ఇందులో గోధుమ గ్లూటెన్ మరియు వేరుశెనగ ఉన్నాయి. ఎక్కువ సోడియం ఉన్నందున బిపి మరియు కిడ్నీ రోగులకు ప్రమాదకరం."
            },
            "gu": {
                "allergens": "🛑 એલર્જી ચેતવણી: આમાં ઘઉં (ગ્લુટેન) અને સીંગદાણા (મગફળી) છે. દૂધ અને સોયાના અંશ હોઈ શકે છે.",
                "conditions": "⚠️ આરોગ્ય ચેતવણી: વધુ સોડિયમને કારણે હાઇ બીપી અને કિડનીના દર્દીઓ માટે હાનિકારક. ડાયાબિટીસમાં આહાર યોગ્ય નથી.",
                "ingredients": "• નૂડલ્સ: મેંદો, પામ તેલ, મીઠું, ઘઉંનું ગ્લુટેન.\n• મસાલો: મિશ્ર મસાલા (26.2%) (ડુંગળી, ધાણા, મરચું, હળદર, લસણ, જીરું, આદુ), મગફળી પ્રોટીન, ખાંડ.",
                "audio": "મેગી નૂડલ્સ માટે આરોગ્ય ચેતવણી. આમાં ઘઉં અને મગફળી છે. વધુ સોડિયમ હોવાથી હાઈ બીપી અને કિડનીના દર્દીઓએ આ ન ખાવું."
            },
            "kn": {
                "allergens": "🛑 ಅಲರ್ಜಿ ಎಚ್ಚರಿಕೆ: ಇದರಲ್ಲಿ ಗೋಧಿ (ಗ್ಲುಟನ್) ಮತ್ತು ಕಡಲೆಕಾಯಿ (ಶೇಂಗಾ) ಸೇರಿದೆ. ಹಾಲು ಮತ್ತು ಸೋಯಾ ಅಂಶಗಳಿರಬಹುದು.",
                "conditions": "⚠️ ಆರೋಗ್ಯ ಎಚ್ಚರಿಕೆ: ಹೆಚ್ಛಿನ ಸೋಡಿಯಂ ಇರುವುದರಿಂದ ಅಧಿಕ ರಕ್ತದೊತ್ತಡ (BP) ಮತ್ತು ಮೂತ್ರಪಿಂಡ (ಕಿಡ್ನಿ) ರೋಗಿಗಳಿಗೆ ಸುರಕ್ಷಿತವಲ್ಲ.",
                "ingredients": "• ನೂಡಲ್ಸ್: ಮೈದಾ ಹಿಟ್ಟು, ಪಾಮ್ ಎಣ್ಣೆ, ಉಪ್ಪು, ಗೋಧಿ ಗ್ಲುಟನ್.\n• ಮಸಾಲೆ: ಮಿಶ್ರ ಮಸಾಲೆಗಳು (ಆಲೂಗಡ್ಡೆ, ಈರುಳ್ಳಿ, ಕೊತ್ತಂಬರಿ, ಮೆಣಸಿನಕಾಯಿ, ಅರಿಶಿನ, ಬೆಳ್ಳುಳ್ಳಿ, ಶುಂಠಿ), ಕಡಲೆಕಾಯಿ ಪ್ರೋಟೀನ್, ಸಕ್ಕರೆ.",
                "audio": "ಮ್ಯಾಗಿ ನೂಡಲ್ಸ್ ಆರೋಗ್ಯ ವರದಿ. ಇದರಲ್ಲಿ ಗೋಧಿ ಮತ್ತು ಶೇಂಗಾ ಇದೆ. ಅಧಿಕ ಉಪ್ಪಿನಂಶ ಇರುವುದರಿಂದ ಬಿಪಿ ಮತ್ತು ಕಿಡ್ನಿ ರೋಗಿಗಳಿಗೆ ಇದು ಒಳ್ಳೆಯದಲ್ಲ."
            },
            "ml": {
                "allergens": "🛑 അലർജി മുന്നറിയിപ്പ്: ഗോതമ്പ് (ഗ്ലൂറ്റൻ), നിലക്കടല (കപ്പലണ്ടി) അടങ്ങിയിരിക്കുന്നു. പാൽ, സോയ എന്നിവയുടെ അംശമുണ്ടാകാം.",
                "conditions": "⚠️ ആരോഗ്യ മുന്നറിയിപ്പ്: കൂടുതൽ സോഡിയം ഉള്ളതിനാൽ ഉയർന്ന രക്തസമ്മർദ്ദം (BP), കിഡ്നി രോഗികൾക്ക് ഹാനികരം. പ്രമേഹ രോഗികൾ ഒഴിവാക്കുക.",
                "ingredients": "• നൂഡിൽസ്: മൈദ, പാം ഓയിൽ, ഉപ്പ്, ഗോതമ്പ് ഗ്ലൂറ്റൻ.\n• മസാല: മിശ്രിത മസാലകൾ (26.2%) (ഉള്ളി, മല്ലി, മുളക്, മഞ്ഞൾ, വെളുത്തുള്ളി, ജീരകം, ഇഞ്ചി), നിലക്കടല പ്രോട്ടീൻ, പഞ്ചസാര.",
                "audio": "മാഗി നൂഡിൽസ് ആരോഗ്യ മുന്നറിയിപ്പ്. ഗോതമ്പും കപ്പലണ്ടിയും അടങ്ങിയിരിക്കുന്നു. കൂടുതൽ ഉപ്പുള്ളതിനാൽ ബിപിയും കിഡ്നി രോഗവുമുള്ളവർ കഴിക്കരുത്."
            },
            "ur": {
                "allergens": "🛑 الرجی کی خبرداری: اس میں گندم (گلوٹن) اور مونگ پھلی شامل ہیں۔ دودھ اور سویا کے اجزاء بھی ہو سکتے ہیں۔",
                "conditions": "⚠️ صحت کی ہنگامی تنبیہ: زیادہ سوڈیم کی وجہ سے ہائی بلڈ پریشر اور گردے کے مریضوں کے لیے نقصان دہ ہے۔ شوگر والے افراد پرہیز کریں۔",
                "ingredients": "• نوڈلز: میدہ، پام آئل، نمک، گندم کا گلوٹن۔\n• مصالحہ: مخلوط مصالحے (پیاز، دھنیا، مرچ، ہلدی، لہسن، زیرہ، ادرک)، مونگ پھلی کا پروٹین، چینی۔",
                "audio": "میگی نوڈلز کی صحت سے متعلق رپورٹ۔ اس میں گندم اور مونگ پھلی شامل ہے۔ زیادہ نمک کی وجہ سے یہ بلڈ پریشر اور گردے کے مریضوں کے لیے ٹھیک نہیں ہے۔"
            },
            "pa": {
                "allergens": "🛑 ਐਲਰਜੀ ਚੇਤਾਵਨੀ: ਇਸ ਵਿੱਚ ਕਣਕ (ਗਲੂਟਨ) ਅਤੇ ਮੂੰਗਫਲੀ ਸ਼ਾਮਲ ਹੈ। ਦੁੱਧ ਅਤੇ ਸੋਇਆ ਦੇ ਅੰਸ਼ ਹੋ ਸਕਦੇ ਹਨ।",
                "conditions": "⚠️ ਸਿਹਤ ਚੇਤਾਵਨੀ: ਵਧੇਰੇ ਸੋਡੀਅਮ ਕਾਰਨ ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (BP) ਅਤੇ ਗੁਰਦੇ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਨੁਕਸਾਨਦੇਹ। ਸ਼ੂਗਰ ਵਾਲਿਆਂ ਲਈ ਠੀਕ ਨਹੀਂ।",
                "ingredients": "• ਨੂਡਲਜ਼: ਮੈਦਾ, ਪਾਮ ਤੇਲ, ਨਮਕ, ਕਣਕ ਦਾ ਗਲੂਟਨ।\n• ਮਸਾਲਾ: ਮਿਸ਼ਰਤ ਮਸਾਲੇ (ਪਿਆਜ਼, ਧਨੀਆ, ਮਿਰਚ, ਹਲਦੀ, ਲਸਣ, ਜੀਰਾ, ਅਦਰਕ), ਮੂੰਗਫਲੀ ਪ੍ਰੋਟੀਨ, ਚੀਨੀ।",
                "audio": "ਮੈਗੀ ਨੂਡਲਜ਼ ਦੀ ਸਿਹਤ ਰਿਪੋਰਟ। ਇਸ ਵਿੱਚ ਕਣਕ ਅਤੇ ਮੂੰਗਫਲੀ ਹੈ। ਵਧੇਰੇ ਨਮਕ ਹੋਣ ਕਰਕੇ ਇਹ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ ਅਤੇ ਗੁਰਦੇ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਹਾਨੀਕਾਰਕ ਹੈ।"
            },
            "ne": {
                "allergens": "🛑 एलर्जी चेतावनी: यसमा गहुँ (ग्लाउटेन) र बदाम (मूंगफली) समावेश छ। दूध र सोयाको अंश हुन सक्छ।",
                "conditions": "⚠️ स्वास्थ्य जोखिम: उच्च सोडियमको कारणले उच्च रक्तचाप (BP) र मिर्गौला (Kidney) रोगीहरूका लागि हानिकारक। मधुमेह भएकाहरूले प्रयोग नगर्नुहोला।",
                "ingredients": "• चाउचाउ: मैदा, पाम तेल, नुन, गहुँको ग्लाउटेन।\n• मसला: मिश्रित मसला (प्याजा, धनियाँ, खुर्सानी, बेसार, लसुन, जीरा, अदुवा), बदाम प्रोटिन, चिनी।",
                "audio": "मैगी चाउचाउको स्वास्थ्य चेतावनी। यसमा गहुँ र बदाम छ। धेरै नुन भएकोले उच्च रक्तचाप र मिर्गौलाका रोगीका लागि यो हानिकारक छ।"
            }
        }
    }
}

# ============================================================
# 2. STATE MANAGEMENT & PARSING
# ============================================================

query_params = st.query_params
product_id = query_params.get("product", "maggi").lower()

if product_id not in PRODUCT_DATA:
    st.error(f"Product '{product_id}' not found.")
    st.stop()

product = PRODUCT_DATA[product_id]

if "page" not in st.session_state:
    st.session_state.page = "lang_select"
if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = LANGUAGES[0]

# ============================================================
# PAGE 1: GRID OF BIG LANGUAGE BUTTONS (INSTANT REDIRECT)
# ============================================================

if st.session_state.page == "lang_select":
    st.title("🏷️ NutriLabel Safety Portal")
    st.markdown(f"### Product: **{product['name']}**")
    st.caption("Tap any language card below to instantly view safety warnings and hear audio.")
    st.markdown("---")

    # Render 2-column grid of large buttons
    cols = st.columns(2)
    for index, lang in enumerate(LANGUAGES):
        col = cols[index % 2]
        button_label = f"{lang['native']}\n({lang['name']})"
        if col.button(button_label, key=f"btn_{lang['code']}"):
            st.session_state.selected_lang = lang
            st.session_state.page = "report"
            st.rerun()

# ============================================================
# PAGE 2: STEP-BY-STEP REPORT & TTS AUDIO SCREEN
# ============================================================

elif st.session_state.page == "report":
    selected = st.session_state.selected_lang
    lang_code = selected["code"]
    report = product["reports"].get(lang_code, product["reports"]["en"])

    # Navigation header
    if st.button("⬅️ Choose Another Language"):
        st.session_state.page = "lang_select"
        st.rerun()

    st.markdown("---")
    st.title(f"📄 Safety Report: {selected['native']}")
    st.caption(f"Product: {product['name']} | Selected Language: {selected['name']}")

    # STEP 1: AUDIO WARNING PLAYER
    st.markdown("### Step 1: Listen to Voice Warning")
    
    @st.cache_data(show_spinner="Generating audio warning...")
    def generate_tts(text: str, code: str):
        tts = gTTS(text=text, lang=code, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf

    try:
        audio_data = generate_tts(report["audio"], lang_code)
        st.audio(audio_data, format="audio/mp3")
        st.caption("▶️ Tap the play button above to listen in " + selected["name"])
    except Exception as e:
        st.warning(f"Audio stream failed for {selected['name']}: {e}")

    st.markdown("---")

    # STEP 2: CRITICAL ALLERGEN ALERTS
    st.markdown("### Step 2: Critical Allergen Alerts")
    st.error(report["allergens"])

    # STEP 3: UNSAFE HEALTH CONDITIONS
    st.markdown("### Step 3: Disease & Health Warnings")
    st.warning(report["conditions"])

    # STEP 4: INGREDIENTS BREAKDOWN
    st.markdown("### Step 4: Complete Ingredients Breakdown")
    st.info(report["ingredients"])

    # ADMIN QR GENERATOR (BOTTOM TOOL)
    st.markdown("---")
    with st.expander("🔗 Admin: Get Maggi QR Code"):
        base_url = st.text_input("Your Published Streamlit App Link:", "https://nutrilabel-app.streamlit.app")
        final_url = f"{base_url}/?product={product_id}"
        st.code(final_url)
        
        qr = qrcode.QRCode(box_size=6, border=2)
        qr.add_data(final_url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        
        img_buf = io.BytesIO()
        img.save(img_buf, format="PNG")
        st.image(img_buf.getvalue(), caption="Scan to direct scan product link", width=180)
