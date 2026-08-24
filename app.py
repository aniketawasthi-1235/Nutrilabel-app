import io
import streamlit as st
from gtts import gTTS

# Configure Page Metadata
st.set_page_config(
    page_title="NutriLabel Health Portal",
    page_icon="🩺",
    layout="centered"
)

# Custom Styling for Native Health App UI
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        min-height: 70px;
        font-size: 18px !important;
        font-weight: 700 !important;
        border-radius: 14px !important;
        border: 1px solid #e0e0e0 !important;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.04) !important;
    }
    .health-card {
        background-color: #ffffff;
        padding: 22px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 14px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
    .card-title {
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 12px;
        color: #0f172a;
    }
    .card-body {
        font-size: 16px;
        line-height: 1.8;
        color: #334155;
    }
    .badge-audio {
        background-color: #f0fdf4;
        color: #166534;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 13px;
        display: inline-block;
        margin-bottom: 10px;
    }
    .badge-red {
        background-color: #fef2f2;
        color: #991b1b;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 13px;
        display: inline-block;
        margin-bottom: 10px;
    }
    .badge-orange {
        background-color: #fffbe6;
        color: #b45309;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 13px;
        display: inline-block;
        margin-bottom: 10px;
    }
    .badge-blue {
        background-color: #eff6ff;
        color: #1e40af;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 13px;
        display: inline-block;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 1. 12 INDIAN LANGUAGES CONFIGURATION
# ============================================================

LANGUAGES = [
    {"name": "English", "native": "English", "code": "en"},
    {"name": "Hindi", "native": "हिन्दी", "code": "hi"},
    {"name": "Bengali", "native": "বাংলা", "code": "bn"},
    {"name": "Marathi", "native": "मराठी", "code": "mr"},
    {"name": "Tamil", "native": "தமிழ்", "code": "ta"},
    {"name": "Telugu", "native": "తెలుగు", "code": "te"},
    {"name": "Gujarati", "native": "ગુજરાતી", "code": "gu"},
    {"name": "Kannada", "native": "ಕನ್ನಡ", "code": "kn"},
    {"name": "Malayalam", "native": "മലയാളം", "code": "ml"},
    {"name": "Urdu", "native": "اردو", "code": "ur"},
    {"name": "Punjabi", "native": "ਪੰਜਾਬੀ", "code": "pa"},
    {"name": "Nepali", "native": "नेपाली", "code": "ne"}
]

# Fully Localized Maggi Product Database
PRODUCT_DATA = {
    "maggi": {
        "name": "Maggi 2-Minute Instant Masala Noodles",
        "reports": {
            "en": {
                "back_btn": "⬅️ Choose Another Language",
                "audio_header": "🔊 Complete Audio Safety Warning",
                "audio_sub": "▶️ Tap the play button below to listen to the full safety report.",
                "diseases_title": "🩺 Disease & Medical Restrictions",
                "diseases": "High Risk Warning: This product contains extremely high levels of Sodium (1020 mg per 100g) and Saturated Palm Oil Fat. Strictly NOT recommended for individuals suffering from Hypertension (High Blood Pressure), Chronic Kidney Disease, Cardiovascular Heart Diseases, Type-2 Diabetes, or High Cholesterol.",
                "allergens_title": "🛑 Active Allergen Warnings",
                "allergens": "Critical Allergen Alert: Contains active Wheat Gluten and Hydrolysed Groundnut (Peanut) Protein. May contain cross-contamination traces of Milk, Soy, and Oats.",
                "nutrition_title": "📊 Detailed Nutrition Breakdown (Per 100g)",
                "nutrition": "• Total Energy: 427 kcal\n• Total Carbohydrates: 63.5 g\n  - Dietary Fiber: 3.6 g\n  - Total Sugars: 2.2 g\n  - Added Sugars: 1.1 g\n• Total Fat: 15.7 g\n  - Saturated Fat: 6.8 g\n  - Trans Fat: 0.1 g\n• Protein: 8.0 g\n• Sodium: 1020 mg\n• Wheat Gluten Concentration: High",
                "audio": "Health Warning Report for Maggi Masala Noodles. First, Disease Restrictions: This product is strictly unsafe for people with High Blood Pressure, Kidney Disease, Diabetes, Heart Disease, and High Cholesterol due to excessive sodium and palm oil fat. Second, Allergen Alert: It contains active Wheat Gluten and Groundnut Protein. Third, Detailed Nutrition Breakdown per 100 grams: Total Energy is 427 calories. Carbohydrates are 63.5 grams, including 3.6 grams of fiber, 2.2 grams of total sugars, and 1.1 grams of added sugars. Total Fat is 15.7 grams, with 6.8 grams of saturated fat. Protein is 8 grams, and Sodium is extremely high at 1020 milligrams."
            },
            "hi": {
                "back_btn": "⬅️ दूसरी भाषा चुनें",
                "audio_header": "🔊 संपूर्ण ऑडियो सुरक्षा चेतावनी",
                "audio_sub": "▶️ पूरी रिपोर्ट सुनने के लिए नीचे दिए गए प्ले बटन पर टैप करें।",
                "diseases_title": "🩺 बीमारी और स्वास्थ्य प्रतिबंध",
                "diseases": "स्वास्थ्य जोखिम चेतावनी: इसमें अत्यधिक सोडियम (1020 मिग्रा प्रति 100 ग्राम) और संतृप्त वसा (पाम तेल) है। उच्च रक्तचाप (बीपी), किडनी की बीमारी, हृदय रोग, डायबिटीज (शुगर), और हाई कोलेस्ट्रॉल के रोगियों के लिए यह अत्यंत हानिकारक है।",
                "allergens_title": "🛑 गंभीर एलर्जी चेतावनी",
                "allergens": "गंभीर एलर्जी चेतावनी: इसमें गेहूं का ग्लूटेन (Gluten) और मूंगफली का प्रोटीन (Peanut) शामिल है। इसमें दूध, सोया और ओट्स के अंश हो सकते हैं।",
                "nutrition_title": "📊 विस्तृत पोषण और लैब मान (प्रति 100 ग्राम)",
                "nutrition": "• कुल ऊर्जा: 427 किलोकैलोरी\n• कुल कार्बोहाइड्रेट: 63.5 ग्राम\n  - डाइटरी फाइबर: 3.6 ग्राम\n  - कुल शर्करा (शुगर): 2.2 ग्राम\n  - जोड़ी गई शर्करा (Added Sugars): 1.1 ग्राम\n• कुल वसा (फैट): 15.7 ग्राम\n  - सेच्युरेटेड फैट: 6.8 ग्राम\n  - ट्रांस फैट: 0.1 ग्राम\n• प्रोटीन: 8.0 ग्राम\n• सोडियम: 1020 मिग्रा\n• गेहूं ग्लूटेन मात्रा: अत्यधिक",
                "audio": "मैगी मसाला नूडल्स की विस्तृत स्वास्थ्य रिपोर्ट। सबसे पहले, बीमारी संबंधी चेतावनी: अत्यधिक सोडियम और पाम ऑयल होने के कारण यह हाई ब्लड प्रेशर, किडनी की बीमारी, शुगर, दिल के मरीजों और हाई कोलेस्ट्रॉल वालों के लिए सख्त मना है। दूसरा, एलर्जी चेतावनी: इसमें गेहूं का ग्लूटेन और मूंगफली का प्रोटीन मौजूद है। तीसरा, प्रति 100 ग्राम पोषण संबंधी विवरण: कुल कैलोरी 427 है। कुल कार्बोहाइड्रेट 63.5 ग्राम है, जिसमें 3.6 ग्राम फाइबर, 2.2 ग्राम कुल चीनी और 1.1 ग्राम एडेड शुगर शामिल है। कुल फैट 15.7 ग्राम है जिसमें 6.8 ग्राम सेच्युरेटेड फैट है। प्रोटीन 8 ग्राम है और सोडियम 1020 मिलीग्राम है।"
            },
            "bn": {
                "back_btn": "⬅️ অন্য ভাষা নির্বাচন করুন",
                "audio_header": "🔊 সম্পূর্ণ অডিও সুরক্ষা সতর্কতা",
                "audio_sub": "▶️ পুরো রিপোর্ট শুনতে নিচে প্লে বোতামে আলতো চাপুন।",
                "diseases_title": "🩺 রোগ ও স্বাস্থ্য সম্পর্কিত বিধিনিষেধ",
                "diseases": "স্বাস্থ্য ঝুঁকি: এতে অত্যন্ত উচ্চ মাত্রায় সোডিয়াম (১০২০ মিগ্রা) এবং স্যাচুরেটেড ফ্যাট রয়েছে। উচ্চ রক্তচাপ (BP), কিডনির রোগ, হৃদরোগ, ডায়াবেটিস এবং হাই কোলেস্টেরল রোগীদের জন্য এটি খাওয়া সম্পূর্ণ নিষিদ্ধ।",
                "allergens_title": "🛑 অ্যালার্জেন সতর্কতা",
                "allergens": "অ্যালার্জি সতর্কতা: এতে গমের গ্লুটেন এবং চীনাবাদামের প্রোটিন রয়েছে। এতে দুধ, সয়া এবং ওটসের উপস্থিতি থাকতে পারে।",
                "nutrition_title": "📊 পুষ্টি ও ল্যাব মান (প্রতি ১০০ গ্রামে)",
                "nutrition": "• মোট শক্তি: ৪২৭ কি-ক্যালোরি\n• মোট শর্করা (কার্বোহাইড্রেট): ৬৩.৫ গ্রাম\n  - ডায়েটারি ফাইবার: ৩.৬ গ্রাম\n  - মোট চিনি: ২.২ গ্রাম\n  - যোগ করা চিনি: ১.১ গ্রাম\n• মোট ফ্যাট: ১৫.৭ গ্রাম\n  - স্যাচুরেটেড ফ্যাট: ৬.৮ গ্রাম\n  - ট্রান্স ফ্যাট: ০.১ গ্রাম\n• প্রোটিন: ৮.০ গ্রাম\n• সোডিয়াম: ১০২০ মিগ্রা\n• গমের গ্লুটেনের মাত্রা: অত্যন্ত বেশি",
                "audio": "ম্যাগি নুডুলসের পূর্ণাঙ্গ সতর্কবার্তা। প্রথমত রোগ ঝুঁকি: অতিরিক্ত সোডিয়ামের জন্য এটি উচ্চ রক্তচাপ, কিডনি রোগ ও ডায়াবেটিস রোগীদের জন্য ক্ষতিকর। দ্বিতীয়ত অ্যালার্জি: এতে গমের গ্লুটেন এবং চীনাবাদাম রয়েছে। তৃতীয়ত ১০০ গ্রাম পুষ্টির হিসাব: শক্তি ৪২৭ ক্যালোরি, কার্বোহাইড্রেট ৬৩.৫ গ্রাম, চিনি ২.২ গ্রাম, ফ্যাট ১৫.৭ গ্রাম এবং সোডিয়াম ১০২০ মিলিগ্রাম।"
            },
            "mr": {
                "back_btn": "⬅️ दुसरी भाषा निवडा",
                "audio_header": "🔊 संपूर्ण ऑडिओ सुरक्षा इशारा",
                "audio_sub": "▶️ पूर्ण रिपोर्ट ऐकण्यासाठी खालील प्ले बटणावर टॅप करा.",
                "diseases_title": "🩺 आजार आणि आरोग्य बंधने",
                "diseases": "आरोग्य धोके: यामध्ये सोडियमचे प्रमाण (1020 mg) अतिशय जास्त आहे. उच्च रक्तदाब (BP), किडनी विकार, हृदयविकार, मधुमेह आणि हाय कोलेस्ट्रॉल असलेल्या रुग्णांसाठी हे अत्यंत हानीकारक आहे.",
                "allergens_title": "🛑 ॲलर्जी इशारा",
                "allergens": "ॲलर्जी इशारा: यामध्ये गव्हाचे ग्लूटेन आणि भुईमूग (शेंगदाणा) प्रोटीन आहे. दूध, सोया आणि ओट्सचे अंश असू शकतात.",
                "nutrition_title": "📊 सविस्तर पोषण मूल्ये (प्रति 100 ग्रॅम)",
                "nutrition": "• एकूण ऊर्जा: 427 kcal\n• एकूण कार्बोहायड्रेट्स: 63.5 g\n  - फायबर: 3.6 g\n  - एकूण साखर: 2.2 g\n  - जोडलेली साखर: 1.1 g\n• एकूण फॅट: 15.7 g\n  - सॅच्युरेटेड फॅट: 6.8 g\n  - ट्रान्स फॅट: 0.1 g\n• प्रोटीन: 8.0 g\n• सोडियम: 1020 mg\n• गव्हाचे ग्लूटेन प्रमाण: जास्त",
                "audio": "मॅगी नूडल्सची संपूर्ण माहिती. पहिल्यांदा आजार इशारा: सोडियम जास्त असल्यामुळे बीपी, किडनी आणि डायबिटीसच्या रुग्णांनी हे खाऊ नये. दुसरे ॲलर्जी: यात ग्लूटेन आणि शेंगदाणे आहेत. तिसरे पोषण मूल्य प्रति १०० ग्रॅम: ऊर्जा ४२᱗ कॅलरीज, कार्बोहायड्रेट्स ६३.५ ग्रॅम, साखर २.२ ग्रॅम, फॅट १५.᱗ ग्रॅम आणि सोडियम १०२० मिग्रॅ आहे."
            },
            "ta": {
                "back_btn": "⬅️ வேறு மொழியைத் தேர்ந்தெடுக்கவும்",
                "audio_header": "🔊 முழுமையான ஒலி பாதுகாப்பு எச்சரிக்கை",
                "audio_sub": "▶️ முழு அறிக்கையையும் கேட்க கீழே உள்ள பிளே பொத்தானைத் தட்டவும்.",
                "diseases_title": "🩺 நோய் மற்றும் சுகாதாரக் கட்டுப்பாடுகள்",
                "diseases": "சுகாதார எச்சரிக்கை: அதிக சோடியம் (1020 மி.கி) உள்ளது. ரத்த அழுத்தம் (BP), சிறுநீரக நோய், நீரிழிவு (சர்க்கரை நோய்), இதய நோய் மற்றும் கொலஸ்ட்ரால் நோயாளிகள் சாப்பிடக்கூடாது.",
                "allergens_title": "🛑 ஒவ்வாமை எச்சரிக்கைகள்",
                "allergens": "ஒவ்வாமை எச்சரிக்கை: கோதுமை குளூட்டன் மற்றும் நிலக்கடலை புரதம் உள்ளது. பால் மற்றும் சோயா தடயங்கள் இருக்கலாம்.",
                "nutrition_title": "📊 முழுமையான ஊட்டச்சத்து விவரம் (100 கிராமுக்கு)",
                "nutrition": "• மொத்த ஆற்றல்: 427 kcal\n• கார்போஹைட்ரேட்: 63.5 g\n  - நார்ச்சத்து: 3.6 g\n  - மொத்த சர்க்கரை: 2.2 g\n  - சேர்க்கப்பட்ட சர்க்கரை: 1.1 g\n• மொத்த கொழுப்பு: 15.7 g\n  - நிறைவுற்ற கொழுப்பு: 6.8 g\n  - டிரான்ஸ் கொழுப்பு: 0.1 g\n• புரதம்: 8.0 g\n• சோடியம்: 1020 mg\n• குளூட்டன் அளவு: அதிகம்",
                "audio": "மேகி நூடுல்ஸ் சுகாதார அறிக்கை. முதல் எச்சரிக்கை: அதிக சோடியம் உள்ளதால் உயர் ரத்த அழுத்தம், சிறுநீரக நோய் மற்றும் சர்க்கரை நோயாளிகளுக்கு ஆபத்தானது. இரண்டாவது ஒவ்வாமை: இதில் கோதுமை குளூட்டன் மற்றும் நிலக்கடலை உள்ளது. மூன்றாவது 100 கிராம் ஊட்டச்சத்து: கலோரி 427, கார்போஹைட்ரேட் 63.5 கிராம், சர்க்கரை 2.2 கிராம், கொழுப்பு 15.7 கிராம், சோடியம் 1020 மிகிராம்."
            },
            "te": {
                "back_btn": "⬅️ మరొక భాషను ఎంచుకోండి",
                "audio_header": "🔊 సంపూర్ణ ఆడియో భద్రతా హెచ్చరిక",
                "audio_sub": "▶️ పూర్తి నివేదికను వినడానికి క్రింది ప్లే బటన్‌పై నొక్కండి.",
                "diseases_title": "🩺 వ్యాధి మరియు ఆరోగ్య నిబంధనలు",
                "diseases": "ఆరోగ్య హెచ్చరిక: అధిక సోడియం (1020 mg) ఉంది. బీపీ (రక్తపోటు), కిడ్నీ వ్యాధులు, షుగర్, గుండె జబ్బులు మరియు కొలెస్ట్రాల్ ఉన్నవారికి ఇది సురక్షితం కాదు.",
                "allergens_title": "🛑 అలెర్జీ హెచ్చరికలు",
                "allergens": "అలెర్జీ హెచ్చరిక: గోధుమ గ్లూటెన్ మరియు వేరుశెనగ ప్రొటీన్ కలిగి ఉంది. పాలు మరియు సోయా ఉండే అవకాశం ఉంది.",
                "nutrition_title": "📊 వివరణాత్మక పోషకాహార విలువలు (ప్రతి 100 గ్రాములకు)",
                "nutrition": "• మొత్తం శక్తి: 427 kcal\n• కార్బోహైడ్రేట్లు: 63.5 g\n  - ఫైబర్: 3.6 g\n  - మొత్తం చక్కెర: 2.2 g\n  - కలిపిన చక్కెర: 1.1 g\n• మొత్తం కొవ్వు: 15.7 g\n  - సంతృప్త కొవ్వు: 6.8 g\n  - ట్రాన్స్ కొవ్వు: 0.1 g\n• ప్రొటీన్: 8.0 g\n• సోడియం: 1020 mg\n• గ్లూటెన్ పరిమాణం: అధికం",
                "audio": "మ్యాగీ నూడుల్స్ ఆరోగ్య నివేదిక. మొదట వ్యాధుల హెచ్చరిక: సోడియం ఎక్కువగా ఉన్నందున బిపి, కిడ్నీ మరియు షుగర్ రోగులకు హానికరం. రెండవది అలెర్జీ: ఇందులో గోధుమ గ్లూటెన్ మరియు వేరుశెనగ ఉన్నాయి. మూడవది 100 గ్రాముల పోషకాలు: కేలరీలు 427, కార్బోహైడ్రేట్లు 63.5 గ్రాములు, ఫ్యాట్ 15.7 గ్రాములు మరియు సోడియం 1020 మిలీగ్రాములు."
            },
            "gu": {
                "back_btn": "⬅️ બીજી ભાષા પસંદ કરો",
                "audio_header": "🔊 સંપૂર્ણ ઓડિયો સુરક્ષા ચેતવણી",
                "audio_sub": "▶️ સંપૂર્ણ અહેવાલ સાંભળવા માટે નીચેના પ્લે બટન પર ટેપ કરો.",
                "diseases_title": "🩺 રોગ અને આરોગ્ય નિયંત્રણો",
                "diseases": "આરોગ્ય ચેતવણી: આમાં ખૂબ જ વધુ સોડિયમ (1020 mg) છે. હાઈ બીપી, કિડનીના રોગો, ડાયાબિટીસ, હૃદયના દર્દીઓ અને હાઈ કોલેસ્ટ્રોલ માટે હાનિકારક છે.",
                "allergens_title": "🛑 એલર્જી ચેતવણીઓ",
                "allergens": "એલર્જી ચેતવણી: આમાં ઘઉંનું ગ્લુટેન અને મગફળીનું પ્રોટીન છે. દૂધ અને સોયાના અંશ હોઈ શકે છે.",
                "nutrition_title": "📊 પોષણ અને લેબ મૂલ્યો (પ્રતિ 100 ગ્રામ)",
                "nutrition": "• કુલ ઊર્જા: 427 kcal\n• કુલ કાર્બોહાઇડ્રેટ્સ: 63.5 g\n  - ફાઇબર: 3.6 g\n  - કુલ સાકર: 2.2 g\n  - ઉમેરેલી સાકર: 1.1 g\n• કુલ ફેટ: 15.7 g\n  - સેચ્યુરેટેડ ફેટ: 6.8 g\n  - ટ્રાન્સ ફેટ: 0.1 g\n• પ્રોટીન: 8.0 g\n• સોડિયમ: 1020 mg\n• ગ્લુટેન પ્રમાણ: ઉચ્ચ",
                "audio": "મેગી નૂડલ્સ આરોગ્ય રિપોર્ટ. પ્રથમ બીમારીની વિગત: વધુ સોડિયમના કારણે બીપી, કિડની અને સુગરના દર્દીઓએ આ ન ખાવું. બીજું એલર્જી: આમાં ઘઉંનું ગ્લુટેન અને મગફળી છે. ત્રીજું 100 ગ્રામ પોષણ: કેલરી 427, કાર્બોહાઇડ્રેટ 63.5 ગ્રામ, ફેટ 15.7 ગ્રામ અને સોડિયમ 1020 મિલીગ્રામ છે."
            },
            "kn": {
                "back_btn": "⬅️ మరొక భాషను ఎంచుకోండి / வேறொரு மொழியைத் தேர்ந்தெடுக்கவும்",
                "audio_header": "🔊 ಸಂಪೂರ್ಣ ಆಡಿಯೋ ಸುರಕ್ಷತಾ ಎಚ್ಚರಿಕೆ",
                "audio_sub": "▶️ ಸಂಪೂರ್ಣ ವರದಿಯನ್ನು ಕೇಳಲು ಕೆಳಗಿನ ಪ್ಲೇ ಬಟನ್ தಟಿಸಿ.",
                "diseases_title": "🩺 ರೋಗ ಮತ್ತು ಆರೋಗ್ಯ ನಿರ್ಬಂಧಗಳು",
                "diseases": "ಆರೋಗ್ಯ ಎಚ್ಚರಿಕೆ: ಇದರಲ್ಲಿ ಅತ್ಯಧಿಕ ಸೋಡಿಯಂ (1020 mg) ಇದೆ. ಅಧಿಕ ರಕ್ತದೊತ್ತಡ (BP), ಕಿಡ್ನಿ ಕಾಯಿಲೆ, ಮಧುಮೇಹ (షుగర్) ಮತ್ತು ಕೊಲೆಸ್ಟ್ರಾಲ್ ಇದ್ದವರಿಗೆ ಹಾನಿಕರ.",
                "allergens_title": "🛑 ಅಲರ್ಜಿ ಎಚ್ಚರಿಕೆಗಳು",
                "allergens": "ಅಲರ್ಜಿ ಎಚ್ಚರಿಕೆ: ಗೋಧಿ ಗ್ಲುಟನ್ ಮತ್ತು ಕಡಲೆಕಾಯಿ ಪ್ರೋಟೀನ್ ಒಳಗೊಂಡಿದೆ. ಹಾಲು మరియు ಸೋಯಾ ಅಂಶಗಳಿರಬಹುದು.",
                "nutrition_title": "📊 ವಿವರವಾದ ಪೌಷ್ಟಿಕಾಂಶದ ಮೌಲ್ಯಗಳು (ಪ್ರತಿ 100 ಗ್ರಾಂಗೆ)",
                "nutrition": "• ಒಟ್ಟು ಶಕ್ತಿ: 427 kcal\n• ಒಟ್ಟು ಕಾರ್ಬೋಹೈಡ್ರೇಟ್ಗಳು: 63.5 g\n  - ನಾರಿನಂಶ (ఫైబర్): 3.6 g\n  - ಒಟ್ಟು ಸಕ್ಕರೆ: 2.2 g\n  - ಸೇರಿಸಿದ ಸಕ್ಕರೆ: 1.1 g\n• ಒಟ್ಟು ಕೊಬ್ಬು: 15.7 g\n  - ಸ್ಯಾಚುರೇಟೆಡ್ ಕೊಬ್ಬು: 6.8 g\n  - ಟ್ರಾನ್ಸ್ ಕೊಬ್ಬು: 0.1 g\n• ಪ್ರೋಟೀನ್: 8.0 g\n• ಸೋಡಿಯಂ: 1020 mg\n• ಗ್ಲುಟನ್ ಪ್ರಮಾಣ: ಹೆಚ್ಚು",
                "audio": "ಮ್ಯಾಗಿ ನೂಡಲ್ಸ್ ಆರೋಗ್ಯ ವರದಿ. ಮೊದಲನೆಯದಾಗಿ ಕಾಯಿಲೆಗಳ ಎಚ್ಚರಿಕೆ: ಹೆಚ್ಚು ಉಪ್ಪಿನಂಶ ಇರುವುದರಿಂದ ಬಿಪಿ, ಕಿಡ್ನಿ ಮತ್ತು షುగರ್ ರೋಗಿಗಳಿಗೆ ಅಪಾಯಕಾರಿ. ಎರಡನೆಯದಾಗಿ ಅಲರ್ಜಿ: ಗೋಧಿ ಗ್ಲುಟನ್ ಮತ್ತು ಶೇಂಗಾ ಇದೆ. ಮೂರನೆಯದಾಗಿ ಪೌಷ್ಟಿಕಾಂಶ: ಕ್ಯಾಲೋರಿ 427, ಕಾರ್ಬೋಹೈಡ್ರೇಟ್ 63.5 ಗ್ರಾಂ, ಕೊಬ್ಬು 15.7 ಗ್ರಾಂ ಮತ್ತು ಸೋಡಿಯಂ 1020 ಮಿಲಿಗ್ರಾಂ."
            },
            "ml": {
                "back_btn": "⬅️ മറ്റൊരു ഭാഷ തിരഞ്ഞെടുക്കുക",
                "audio_header": "🔊 സമ്പൂർണ്ണ ഓഡിയോ സുരക്ഷാ മുന്നറിയിപ്പ്",
                "audio_sub": "▶️ മുഴുവൻ റിപ്പോർട്ടും കേൾക്കാൻ താഴെയുള്ള പ്ലേ ബട്ടൺ ടാപ്പ് ചെയ്യുക.",
                "diseases_title": "🩺 രോഗവും ആരോഗ്യ നിയന്ത്രണങ്ങളും",
                "diseases": "ആരോഗ്യ മുന്നറിയിപ്പ്: വളരെ ഉയർന്ന അളവിൽ സോഡിയം (1020 mg) അടങ്ങിയിരിക്കുന്നു. പ്രഷർ (BP), കിഡ്നി രോഗങ്ങൾ, പ്രമേഹം, കൊളസ്ട്രോൾ എന്നിവയുള്ളവർ കഴിക്കരുത്.",
                "allergens_title": "🛑 അലർജി മുന്നറിയിപ്പുകൾ",
                "allergens": "അലർജി മുന്നറിയിപ്പ്: ഗോതമ്പ് ഗ്ലൂറ്റൻ, കപ്പലണ്ടി പ്രോട്ടീൻ എന്നിവ അടങ്ങിയിരിക്കുന്നു. പാൽ, സോയ എന്നിവയുടെ അംശമുണ്ടാകാം.",
                "nutrition_title": "📊 വിശദമായ പോഷകാഹാര വിവരങ്ങൾ (100 ഗ്രാമിൽ)",
                "nutrition": "• മൊത്തം ഊർജ്ജം: 427 kcal\n• കാർബോഹൈഡ്രേറ്റ്: 63.5 g\n  - ഫൈബർ: 3.6 g\n  - മൊത്തം പഞ്ചസാര: 2.2 g\n  - ചേർത്ത പഞ്ചസാര: 1.1 g\n• മൊത്തം കൊഴുപ്പ്: 15.7 g\n  - സാച്ചുറേറ്റഡ് ഫാറ്റ്: 6.8 g\n  - ട്രാൻസ് ഫാറ്റ്: 0.1 g\n• പ്രോട്ടീൻ: 8.0 g\n• സോഡിയം: 1020 mg\n• ഗ്ലൂറ്റൻ അളവ്: ഉയർന്നത്",
                "audio": "മാഗി നൂഡിൽസ് ആരോഗ്യ റിപ്പോർട്ട്. ഒന്നാമതായി രോഗ മുന്നറിയിപ്പ്: ഉയർന്ന സോഡിയം ഉള്ളതിനാൽ ബിപി, കിഡ്നി, പ്രമേഹ രോഗികൾ കഴിക്കരുത്. രണ്ടാമതായി അലർജി: ഗോതമ്പ് ഗ്ലൂറ്റനും കപ്പലണ്ടിയും അടങ്ങിയിരിക്കുന്നു. മൂന്നാമതായി പോഷകാഹാരം: കാലറി 427, കാർബോഹൈഡ്രേറ്റ് 63.5 ഗ്രാം, കൊഴുപ്പ് 15.7 ഗ്രാം, സോഡിയം 1020 മില്ലിഗ്രാം."
            },
            "ur": {
                "back_btn": "⬅️ دوسری زبان منتخب کریں",
                "audio_header": "🔊 مکمل آڈیو حفاظتی انتباہ",
                "audio_sub": "▶️ مکمل رپورٹ سننے کے لیے نیچے پلے بٹن پر ٹیپ کریں۔",
                "diseases_title": "🩺 بیماری اور صحت کی پابندیاں",
                "diseases": "صحت سے متعلق انتباہ: اس میں سوڈیم (1020 ملی گرام) کی مقدار انتہائی زیادہ ہے۔ ہائی بلڈ پریشر، گردے کی بیماری، شوگر، دل کے مریضوں اور ہائی کولیسٹرول کے لیے انتہائی نقصان دہ ہے۔",
                "allergens_title": "🛑 الرجی کی خبرداری",
                "allergens": "الرجی کی خبرداری: اس میں گندم کا گلوٹن اور مونگ پھلی کا پروٹین شامل ہے۔ دودھ اور سویا کے اجزاء بھی ہو سکتے ہیں۔",
                "nutrition_title": "📊 تفصیل کے ساتھ غذائیت کی قدریں (فی 100 گرام)",
                "nutrition": "• کل توانائی: 427 کلو کیلوری\n• کل کاربوہائیڈریٹ: 63.5 گرام\n  - فائبر: 3.6 گرام\n  - کل چینی: 2.2 گرام\n  - شامل شدہ چینی: 1.1 گرام\n• کل چربی (فیٹ): 15.7 گرام\n  - سیچوریٹڈ فیٹ: 6.8 گرام\n  - ٹرانس فیٹ: 0.1 گرام\n• پروٹین: 8.0 گرام\n• سوڈیم: 1020 ملی گرام\n• گلوٹن کی مقدار: زیادہ",
                "audio": "میگی نوڈلز کی صحت سے متعلق مکمل رپورٹ۔ پہلے بیماریوں کی خبرداری: زیادہ سوڈیم کی وجہ سے یہ بلڈ پریشر، گردے اور شوگر کے مریضوں کے لیے نقصان دہ ہے۔ دوسرا الرجی: اس میں گندم اور مونگ پھلی ہے۔ تیسرا غذائیت: کیلوریز 427، کاربوہائیڈریٹ 63.5 گرام، چربی 15.7 گرام اور سوڈیم 1020 ملی گرام ہے۔"
            },
            "pa": {
                "back_btn": "⬅️ ਦੂਜੀ ਭਾਸ਼ਾ ਚੁਣੋ",
                "audio_header": "🔊 ਪੂਰੀ ਆਡੀਓ ਸੁਰੱਖਿਆ ਚੇਤਾਵਨੀ",
                "audio_sub": "▶️ ਪੂਰੀ ਰਿਪੋਰਟ ਸੁਣਨ ਲਈ ਹੇਠਾਂ ਪਲੇ ਬਟਨ 'ਤੇ ਟੈਪ ਕਰੋ।",
                "diseases_title": "🩺 ਬਿਮਾਰੀ ਅਤੇ ਸਿਹਤ ਪਾਬੰਦੀਆਂ",
                "diseases": "ਸਿਹਤ ਚੇਤਾਵਨੀ: ਇਸ ਵਿੱਚ ਬਹੁਤ ਜ਼ਿਆਦਾ ਸੋਡੀਅਮ (1020 mg) ਹੈ। ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (BP), ਗੁਰਦੇ ਦੇ ਰੋਗ, ਸ਼ੂਗਰ ਅਤੇ ਹਾਈ ਕੋਲੇਸਟ੍ਰੋਲ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਹਾਨੀਕਾਰਕ ਹੈ।",
                "allergens_title": "🛑 ਐਲਰਜੀ ਚੇਤਾਵਨੀਆਂ",
                "allergens": "ਐਲਰਜੀ ਚੇਤਾਵਨੀ: ਕਣਕ ਦਾ ਗਲੂਟਨ ਅਤੇ ਮੂੰਗਫਲੀ ਸ਼ਾਮਲ ਹੈ। ਦੁੱਧ ਅਤੇ ਸੋਇਆ ਦੇ ਅੰਸ਼ ਹੋ ਸਕਦੇ ਹਨ।",
                "nutrition_title": "📊 ਪੋਸ਼ਣ ਅਤੇ ਲੈਬ ਮੁੱਲ (ਪ੍ਰਤੀ 100 ਗ੍ਰਾਮ)",
                "nutrition": "• ਕੁੱਲ ਊਰਜਾ: 427 kcal\n• ਕੁੱਲ ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ: 63.5 g\n  - ਫਾਈਬਰ: 3.6 g\n  - ਕੁੱਲ ਚੀਨੀ: 2.2 g\n  - ਜੋੜੀ ਗਈ ਚੀਨੀ: 1.1 g\n• ਕੁੱਲ ਫੈਟ: 15.7 g\n  - ਸੈਚੁਰੇਟਿਡ ਫੈਟ: 6.8 g\n  - ਟ੍ਰਾਂਸ ਫੈਟ: 0.1 g\n• ਪ੍ਰੋਟੀਨ: 8.0 g\n• ਸੋਡੀਅਮ: 1020 mg\n• ਗਲੂਟਨ ਦੀ ਮਾਤਰਾ: ਵਧੇਰੇ",
                "audio": "ਮੈਗੀ ਨੂਡਲਜ਼ ਸਿਹਤ ਰਿਪੋਰਟ। ਪਹਿਲਾਂ ਬਿਮਾਰੀ ਦੀ ਚੇਤਾਵਨੀ: ਵਧੇਰੇ ਸੋਡੀਅਮ ਕਾਰਨ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ, ਗੁਰਦੇ ਅਤੇ ਸ਼ੂਗਰ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਇਹ ਠੀਕ ਨਹੀਂ। ਦੂਜਾ ਐਲਰਜੀ: ਇਸ ਵਿੱਚ ਕਣਕ ਅਤੇ ਮੂੰਗਫਲੀ ਹੈ। ਤੀਜਾ ਪੋਸ਼ਣ: ਕੈਲੋਰੀ 427, ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ 63.5 ਗ੍ਰਾਮ, ਫੈਟ 15.7 ਗ੍ਰਾਮ ਅਤੇ ਸੋਡੀਅਮ 1020 ਮਿਲੀਗ੍ਰਾਮ ਹੈ।"
            },
            "ne": {
                "back_btn": "⬅️ अर्को भाषा छान्नुहोस्",
                "audio_header": "🔊 पूर्ण अडियो सुरक्षा चेतावनी",
                "audio_sub": "▶️ पूरा रिपोर्ट सुन्न तलको प्ले बटनमा ट्याप गर्नुहोस्।",
                "diseases_title": "🩺 रोग तथा स्वास्थ्य प्रतिबन्धहरू",
                "diseases": "स्वास्थ्य जोखिम चेतावनी: यसमा अत्यधिक सोडियम (1020 mg) छ। उच्च रक्तचाप (BP), मिर्गौला (Kidney) रोगी, मधुमेह (Sugar) र उच्च कोलेस्ट्रोल भएकाहरूका लागि पूर्ण रूपमा हानिकारक छ।",
                "allergens_title": "🛑 एलर्जी चेतावनीहरू",
                "allergens": "एलर्जी चेतावनी: गहुँको ग्लाउटेन र बदामको प्रोटिन समावेश छ। दूध र सोयाको अंश हुन सक्छ।",
                "nutrition_title": "📊 विस्तृत पोषण तथा ल्याब मान (प्रति १०० ग्राम)",
                "nutrition": "• कुल ऊर्जा: 427 kcal\n• कुल कार्बोहाइड्रेट: 63.5 g\n  - फाइबर: 3.6 g\n  - कुल चिनी: 2.2 g\n  - थपिएको चिनी: 1.1 g\n• कुल बोसो (Fat): 15.7 g\n  - संतृप्त बोसो: 6.8 g\n  - ट्रान्स बोसो: 0.1 g\n• प्रोटिन: 8.0 g\n• सोडियम: 1020 mg\n• ग्लाउटेनको मात्रा: उच्च",
                "audio": "मैगी चाउचाउ स्वास्थ्य रिपोर्ट। पहिलो रोग चेतावनी: धेरै सोडियम भएकोले उच्च रक्तचाप, मिर्गौला र मधुमेहका बिरामीका लागि यो हानिकारक छ। दोस्रो एलर्जी: यसमा गहुँ र बदाम छ। तेस्रो पोषण: क्यालोरी 427, कार्बोहाइड्रेट 63.5 ग्राम, बोसो 15.7 ग्राम र सोडियम 1020 मिलिग्राम छ।"
            }
        }
    }
}

# ============================================================
# 2. STATE MANAGEMENT & ROUTING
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
# PAGE 1: GRID OF NATIVE LANGUAGE BUTTONS
# ============================================================

if st.session_state.page == "lang_select":
    st.title("🩺 NutriLabel Portal")
    st.markdown(f"### Product: **{product['name']}**")
    st.caption("Tap any language card below to hear audio warnings and view label information.")
    st.markdown("---")

    cols = st.columns(2)
    for index, lang in enumerate(LANGUAGES):
        col = cols[index % 2]
        button_label = f"{lang['native']}\n({lang['name']})"
        if col.button(button_label, key=f"btn_{lang['code']}"):
            st.session_state.selected_lang = lang
            st.session_state.page = "report"
            st.rerun()

# ============================================================
# PAGE 2: NATIVE HEALTH APP REPORT SCREEN
# ============================================================

elif st.session_state.page == "report":
    selected = st.session_state.selected_lang
    lang_code = selected["code"]
    report = product["reports"].get(lang_code, product["reports"]["en"])

    # Localized Back Button
    if st.button(report["back_btn"]):
        st.session_state.page = "lang_select"
        st.rerun()

    st.markdown("---")
    st.title(f"📄 {selected['native']}")
    st.caption(f"Product: {product['name']}")

    # --------------------------------------------------------
    # STEP 1: AUDIO WARNING PLAYER (TOP OF PAGE)
    # --------------------------------------------------------
    st.markdown(f"""
    <div class="health-card">
        <div class="badge-audio">🔊 AUDIO REPORT</div>
        <div class="card-title">{report["audio_header"]}</div>
        <div class="card-body">{report["audio_sub"]}</div>
    </div>
    """, unsafe_allow_html=True)
    
    @st.cache_data(show_spinner="Rendering voice report...")
    def generate_tts(text: str, code: str):
        tts = gTTS(text=text, lang=code, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf

    try:
        audio_data = generate_tts(report["audio"], lang_code)
        st.audio(audio_data, format="audio/mp3")
    except Exception as e:
        st.warning(f"Audio stream error: {e}")

    st.markdown("---")

    # --------------------------------------------------------
    # STEP 2: NATIVE DISEASE & HEALTH RESTRICTIONS CARD
    # --------------------------------------------------------
    st.markdown(f"""
    <div class="health-card">
        <div class="badge-red">🩺 DISEASE RESTRICTIONS</div>
        <div class="card-title">{report["diseases_title"]}</div>
        <div class="card-body">{report["diseases"]}</div>
    </div>
    """, unsafe_allow_html=True)

    # --------------------------------------------------------
    # STEP 3: NATIVE ALLERGEN WARNINGS CARD
    # --------------------------------------------------------
    st.markdown(f"""
    <div class="health-card">
        <div class="badge-orange">🛑 ALLERGEN ALERTS</div>
        <div class="card-title">{report["allergens_title"]}</div>
        <div class="card-body">{report["allergens"]}</div>
    </div>
    """, unsafe_allow_html=True)

    # --------------------------------------------------------
    # STEP 4: NATIVE NUTRITION & LAB BREAKDOWN CARD
    # --------------------------------------------------------
    st.markdown(f"""
    <div class="health-card">
        <div class="badge-blue">📊 LAB NUTRITION VALUES</div>
        <div class="card-title">{report["nutrition_title"]}</div>
        <div class="card-body">{report["nutrition"].replace('\n', '<br>')}</div>
    </div>
    """, unsafe_allow_html=True)
