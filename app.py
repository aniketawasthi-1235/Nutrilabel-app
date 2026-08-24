import io
import qrcode
import streamlit as st
from gtts import gTTS

# Configure Page Metadata
st.set_page_config(
    page_title="NutriLabel Health Portal",
    page_icon="🩺",
    layout="centered"
)

# Custom Styling for Health App UI
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        min-height: 70px;
        font-size: 18px !important;
        font-weight: 700 !important;
        border-radius: 14px !important;
        border: 1px solid #e0e0e0 !important;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.05) !important;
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
        margin-bottom: 10px;
        color: #0f172a;
    }
    .card-body {
        font-size: 16px;
        line-height: 1.7;
        color: #334155;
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

# Comprehensive Localized Database for Maggi 2-Minute Masala Noodles
PRODUCT_DATA = {
    "maggi": {
        "name": "Maggi 2-Minute Instant Masala Noodles",
        "reports": {
            "en": {
                "diseases": "High Risk Warning: This product contains extremely high levels of Sodium (1020 mg per 100g) and Saturated Fats. Strictly NOT recommended for individuals suffering from Hypertension (High Blood Pressure), Chronic Kidney Disease, Cardiovascular Heart Diseases, Type-2 Diabetes, or Hyperlipidemia (High Cholesterol).",
                "allergens": "Critical Allergen Alert: Contains active Wheat Gluten and Hydrolysed Groundnut (Peanut) Protein. May contain cross-contamination traces of Milk, Soy, and Oats.",
                "nutrition": "Full Nutritional Profile (Per 100g):\n• Energy: 427 kcal\n• Total Carbohydrates: 63.5 g\n  - Dietary Fiber: 3.6 g\n  - Total Sugars: 2.2 g\n  - Added Sugars: 1.1 g\n• Total Fat: 15.7 g\n  - Saturated Fat: 6.8 g\n  - Trans Fat: 0.1 g\n• Protein: 8.0 g\n• Sodium: 1020 mg\n• Wheat Gluten Concentration: High",
                "audio": "Health Warning Report for Maggi Masala Noodles. First, Disease Restrictions: This product is strictly unsafe for people with High Blood Pressure, Kidney Disease, Diabetes, Heart Disease, and High Cholesterol due to excessive sodium and palm oil fat. Second, Allergen Alert: It contains active Wheat Gluten and Groundnut Protein. Third, Detailed Nutrition Breakdown per 100 grams: Total Energy is 427 calories. Carbohydrates are 63.5 grams, including 3.6 grams of fiber, 2.2 grams of total sugars, and 1.1 grams of added sugars. Total Fat is 15.7 grams, with 6.8 grams of saturated fat. Protein is 8 grams, and Sodium is extremely high at 1020 milligrams."
            },
            "hi": {
                "diseases": "स्वास्थ्य प्रतिबंध चेतावनी: इसमें अत्यधिक सोडियम (1020 मिग्रा प्रति 100 ग्राम) और संतृप्त वसा (पाम तेल) है। उच्च रक्तचाप (बीपी), किडनी की बीमारी, दिल की बीमारी, डायबिटीज (शुगर), और हाई कोलेस्ट्रॉल के रोगियों के लिए यह बहुत हानिकारक है।",
                "allergens": "गंभीर एलर्जी चेतावनी: इसमें गेहूं का ग्लूटेन (Gluten) और मूंगफली का प्रोटीन (Peanut) शामिल है। इसमें दूध, सोया और ओट्स के अंश हो सकते हैं।",
                "nutrition": "पोषण विवरण (प्रति 100 ग्राम):\n• कुल ऊर्जा: 427 किलोकैलोरी\n• कुल कार्बोहाइड्रेट: 63.5 ग्राम\n  - डाइटरी फाइबर: 3.6 ग्राम\n  - कुल शर्करा (शुगर): 2.2 ग्राम\n  - जोड़ी गई शर्करा (Added Sugars): 1.1 ग्राम\n• कुल वसा (फैट): 15.7 ग्राम\n  - सेच्युरेटेड फैट: 6.8 ग्राम\n  - ट्रांस फैट: 0.1 ग्राम\n• प्रोटीन: 8.0 ग्राम\n• सोडियम: 1020 मिग्रा\n• गेहूं ग्लूटेन मात्रा: अत्यधिक",
                "audio": "मैगी मसाला नूडल्स की विस्तृत स्वास्थ्य रिपोर्ट। सबसे पहले, बीमारी संबंधी चेतावनी: अत्यधिक सोडियम और पाम ऑयल होने के कारण यह हाई ब्लड प्रेशर, किडनी की बीमारी, शुगर, दिल के मरीजों और हाई कोलेस्ट्रॉल वालों के लिए सख्त मना है। दूसरा, एलर्जी चेतावनी: इसमें गेहूं का ग्लूटेन और मूंगफली का प्रोटीन मौजूद है। तीसरा, प्रति 100 ग्राम पोषण संबंधी विवरण: कुल कैलोरी 427 है। कुल कार्बोहाइड्रेट 63.5 ग्राम है, जिसमें 3.6 ग्राम फाइबर, 2.2 ग्राम कुल चीनी और 1.1 ग्राम एडेड शुगर शामिल है। कुल फैट 15.7 ग्राम है जिसमें 6.8 ग्राम सेच्युरेटेड फैट है। प्रोटीन 8 ग्राम है और सोडियम 1020 मिलीग्राम है।"
            },
            "bn": {
                "diseases": "স্বাস্থ্য ঝুঁকি: এতে অত্যন্ত উচ্চ মাত্রায় সোডিয়াম (১০২০ মিগ্রা) এবং স্যাচুরেটেড ফ্যাট রয়েছে। উচ্চ রক্তচাপ, কিডনির রোগ, ডায়াবেটিস এবং হৃদরোগীদের জন্য এটি খাওয়া নিষিদ্ধ।",
                "allergens": "অ্যালার্জি সতর্কতা: এতে গমের গ্লুটেন এবং চীনাবাদামের প্রোটিন রয়েছে। দুধ ও সয়ার উপস্থিতি থাকতে পারে।",
                "nutrition": "পুষ্টির বিবরণ (প্রতি ১০০ গ্রামে):\n• শক্তি: ৪২৭ কি-ক্যালোরি\n• শর্করা (কার্বোহাইড্রেট): ৬৩.৫ গ্রাম\n  - ফাইবার: ৩.৬ গ্রাম\n  - মোট চিনি: ২.২ গ্রাম\n  - অতিরিক্ত চিনি: ১.১ গ্রাম\n• ফ্যাট: ১৫.৭ গ্রাম (স্যাচুরেটেড ফ্যাট: ৬.৮ গ্রাম)\n• প্রোটিন: ৮.০ গ্রাম\n• সোডিয়াম: ১০২০ মিগ্রা",
                "audio": "ম্যাগি নুডুলসের পূর্ণাঙ্গ সতর্কবার্তা। প্রথমত রোগ ঝুঁকি: অতিরিক্ত সোডিয়ামের জন্য এটি উচ্চ রক্তচাপ, কিডনি রোগ ও ডায়াবেটিস রোগীদের জন্য ক্ষতিকর। দ্বিতীয়ত অ্যালার্জি: এতে গমের গ্লুটেন এবং চীনাবাদাম রয়েছে। তৃতীয়ত ১০০ গ্রাম পুষ্টির হিসাব: শক্তি ৪২৭ ক্যালোরি, কার্বোহাইড্রেট ৬৩.৫ গ্রাম, চিনি ২.২ গ্রাম, ফ্যাট ১৫.৭ গ্রাম এবং সোডিয়াম ১০২০ মিলিগ্রাম।"
            },
            "mr": {
                "diseases": "आरोग्य धोके: यामध्ये सोडियमचे प्रमाण (1020 mg) अतिशय जास्त आहे. उच्च रक्तदाब (BP), किडनी विकार, हृदयविकार आणि मधुमेह असलेल्या रुग्णांसाठी हे अत्यंत हानीकारक आहे.",
                "allergens": "ॲलर्जी इशारा: यामध्ये गव्हाचे ग्लूटेन आणि भुईमूग (शेंगदाणा) प्रोटीन आहे. दूध आणि सोयाचे अंश असू शकतात.",
                "nutrition": "पोषण मूल्ये (प्रति 100 ग्रॅम):\n• ऊर्जा: 427 kcal\n• एकूण कार्बोहायड्रेट्स: 63.5 g\n  - फायबर: 3.6 g\n  - एकूण साखर: 2.2 g\n  - जोडलेली साखर: 1.1 g\n• एकूण फॅट: 15.7 g (सॅच्युरेटेड फॅट: 6.8 g)\n• प्रोटीन: 8.0 g\n• सोडियम: 1020 mg",
                "audio": "मॅगी नूडल्सची संपूर्ण माहिती. पहिल्यांदा आजार इशारा: सोडियम जास्त असल्यामुळे बीपी, किडनी आणि डायबिटीसच्या रुग्णांनी हे खाऊ नये. दुसरे ॲलर्जी: यात ग्लूटेन आणि शेंगदाणे आहेत. तिसरे पोषण मूल्य प्रति १०० ग्रॅम: ऊर्जा ४२७ कॅलरीज, कार्बोहायड्रेट्स ६३.५ ग्रॅम, साखर २.२ ग्रॅम, फॅट १५.७ ग्रॅम आणि सोडियम १०२० मिग्रॅ आहे."
            },
            "ta": {
                "diseases": "சுகாதார எச்சரிக்கை: அதிக சோடியம் (1020 மி.கி) உள்ளது. ரத்த அழுத்தம், சிறுநீரக நோய், நீரிழிவு (சர்க்கரை நோய்) மற்றும் இதய நோயாளிகள் சாப்பிடக்கூடாது.",
                "allergens": "ஒவ்வாமை எச்சரிக்கை: கோதுமை குளூட்டன் மற்றும் நிலக்கடலை புரதம் உள்ளது.",
                "nutrition": "ஊட்டச்சத்து விவரம் (100 கிராமுக்கு):\n• ஆற்றல்: 427 kcal\n• கார்போஹைட்ரேட்: 63.5 g (சர்க்கரை: 2.2 g)\n• கொழுப்பு: 15.7 g (நிறைவுற்ற கொழுப்பு: 6.8 g)\n• புரதம்: 8.0 g\n• சோடியம்: 1020 mg",
                "audio": "மேகி நூடுல்ஸ் சுகாதார அறிக்கை. முதல் எச்சரிக்கை: அதிக சோடியம் உள்ளதால் உயர் ரத்த அழுத்தம், சிறுநீரக நோய் மற்றும் சர்க்கரை நோயாளிகளுக்கு ஆபத்தானது. இரண்டாவது ஒவ்வாமை: இதில் கோதுமை குளூட்டன் மற்றும் நிலக்கடலை உள்ளது. மூன்றாவது 100 கிராம் ஊட்டச்சத்து: கலோரி 427, கார்போஹைட்ரேட் 63.5 கிராம், சர்க்கரை 2.2 கிராம், கொழுப்பு 15.7 கிராம், சோடியம் 1020 மிகிராம்."
            },
            "te": {
                "diseases": "ఆరోగ్య హెచ్చరిక: అధిక సోడియం (1020 mg) ఉంది. బీపీ (రక్తపోటు), కిడ్నీ వ్యాధులు, షుగర్ మరియు గుండె జబ్బులు ఉన్నవారికి ఇది సురక్షితం కాదు.",
                "allergens": "అలెర్జీ హెచ్చరిక: గోధుమ గ్లూటెన్ మరియు వేరుశెనగ ప్రొటీన్ కలిగి ఉంది.",
                "nutrition": "పోషకాహార వివరాలు (ప్రతి 100 గ్రాములకు):\n• శక్తి: 427 kcal\n• పిండి పదార్థాలు (కార్బోహైడ్రేట్లు): 63.5 g (చక్కెర: 2.2 g)\n• క్రొవ్వులు (ఫ్యాట్): 15.7 g (సంతృప్త కొవ్వు: 6.8 g)\n• ప్రొటీన్: 8.0 g\n• సోడియం: 1020 mg",
                "audio": "మ్యాగీ నూడుల్స్ ఆరోగ్య నివేదిక. మొదట వ్యాధుల హెచ్చరిక: సోడియం ఎక్కువగా ఉన్నందున బిపి, కిడ్నీ మరియు షుగర్ రోగులకు హానికరం. రెండవది అలెర్జీ: ఇందులో గోధుమ గ్లూటెన్ మరియు వేరుశెనగ ఉన్నాయి. మూడవది 100 గ్రాముల పోషకాలు: కేలరీలు 427, కార్బోహైడ్రేట్లు 63.5 గ్రాములు, ఫ్యాట్ 15.7 గ్రాములు మరియు సోడియం 1020 మిలీగ్రాములు."
            },
            "gu": {
                "diseases": "આરોગ્ય ચેતવણી: આમાં ખૂબ જ વધુ સોડિયમ (1020 mg) છે. હાઈ બીપી, કિડનીના રોગો, ડાયાબિટીસ અને હૃદયના દર્દીઓ માટે હાનિકારક છે.",
                "allergens": "એલર્જી ચેતવણી: આમાં ઘઉંનું ગ્લુટેન અને મગફળીનું પ્રોટીન છે.",
                "nutrition": "પોષણ વિગતો (પ્રતિ 100 ગ્રામ):\n• ઊર્જા: 427 kcal\n• કાર્બોહાઇડ્રેટ્સ: 63.5 g (સાકર: 2.2 g)\n• ફેટ: 15.7 g (સેચ્યુરેટેડ ફેટ: 6.8 g)\n• પ્રોટીન: 8.0 g\n• સોડિયમ: 1020 mg",
                "audio": "મેગી નૂડલ્સ આરોગ્ય રિપોર્ટ. પ્રથમ બીમારીની વિગત: વધુ સોડિયમના કારણે બીપી, કિડની અને સુગરના દર્દીઓએ આ ન ખાવું. બીજું એલર્જી: આમાં ઘઉંનું ગ્લુટેન અને મગફળી છે. ત્રીજું 100 ગ્રામ પોષણ: કેલરી 427, કાર્બોહાઇડ્રેટ 63.5 ગ્રામ, ફેટ 15.7 ગ્રામ અને સોડિયમ 1020 મિલીગ્રામ છે."
            },
            "kn": {
                "diseases": "ಆರೋಗ್ಯ ಎಚ್ಚರಿಕೆ: ಇದರಲ್ಲಿ ಅತ್ಯಧಿಕ ಸೋಡಿಯಂ (1020 mg) ಇದೆ. ಅಧಿಕ ರಕ್ತದೊತ್ತಡ (BP), ಕಿಡ್ನಿ ಕಾಯಿಲೆ, ಮಧುಮೇಹ (షుగర్) ಇದ್ದವರಿಗೆ ಹಾನಿಕರ.",
                "allergens": "ಅಲರ್ಜಿ ಎಚ್ಚರಿಕೆ: ಗೋಧಿ ಗ್ಲುಟನ್ ಮತ್ತು ಕಡಲೆಕಾಯಿ ಪ್ರೋಟೀನ್ ಒಳಗೊಂಡಿದೆ.",
                "nutrition": "ಪೌಷ್ಟಿಕಾಂಶದ ವಿವರ (ಪ್ರತಿ 100 ಗ್ರಾಂಗೆ):\n• ಶಕ್ತಿ: 427 kcal\n• ಕಾರ್ಬೋಹೈಡ್ರೇಟ್ಗಳು: 63.5 g (ಸಕ್ಕರೆ: 2.2 g)\n• ಕೊಬ್ಬು: 15.7 g (ಸಂತೃಪ್ತ ಕೊಬ್ಬು: 6.8 g)\n• ಪ್ರೋಟೀನ್: 8.0 g\n• ಸೋಡಿಯಂ: 1020 mg",
                "audio": "ಮ್ಯಾಗಿ ನೂಡಲ್ಸ್ ಆರೋಗ್ಯ ವರದಿ. ಮೊದಲನೆಯದಾಗಿ ಕಾಯಿಲೆಗಳ ಎಚ್ಚರಿಕೆ: ಹೆಚ್ಚು ಉಪ್ಪಿನಂಶ ಇರುವುದರಿಂದ ಬಿಪಿ, ಕಿಡ್ನಿ ಮತ್ತು షుగർ ರೋಗಿಗಳಿಗೆ ಅಪಾಯಕಾರಿ. ಎರಡನೆಯದಾಗಿ ಅಲರ್ಜಿ: ಗೋಧಿ ಗ್ಲುಟನ್ ಮತ್ತು ಶೇಂಗಾ ಇದೆ. ಮೂರನೆಯದಾಗಿ ಪೌಷ್ಟಿಕಾಂಶ: ಕ್ಯಾಲೋರಿ 427, ಕಾರ್ಬೋಹೈಡ್ರೇಟ್ 63.5 ಗ್ರಾಂ, ಕೊಬ್ಬು 15.7 ಗ್ರಾಂ ಮತ್ತು ಸೋಡಿಯಂ 1020 ಮಿಲಿಗ್ರಾಂ."
            },
            "ml": {
                "diseases": "ആരോഗ്യ മുന്നറിയിപ്പ്: വളരെ ഉയർന്ന അളവിൽ സോഡിയം (1020 mg) അടങ്ങിയിരിക്കുന്നു. പ്രഷർ, കിഡ്നി രോഗങ്ങൾ, പ്രമേഹം എന്നിവയുള്ളവർ കഴിക്കരുത്.",
                "allergens": "അലർജി മുന്നറിയിപ്പ്: ഗോതമ്പ് ഗ്ലൂറ്റൻ, കപ്പലണ്ടി പ്രോട്ടീൻ എന്നിവ അടങ്ങിയിരിക്കുന്നു.",
                "nutrition": "പോഷകാഹാര വിവരങ്ങൾ (100 ഗ്രാമിൽ):\n• ഊർജ്ജം: 427 kcal\n• കാർബോഹൈഡ്രേറ്റ്: 63.5 g (പഞ്ചസാര: 2.2 g)\n• കൊഴുപ്പ്: 15.7 g (സാച്ചുറേറ്റഡ് ഫാറ്റ്: 6.8 g)\n• പ്രോട്ടീൻ: 8.0 g\n• സോഡിയം: 1020 mg",
                "audio": "മാഗി നൂഡിൽസ് ആരോഗ്യ റിപ്പോർട്ട്. ഒന്നാമതായി രോഗ മുന്നറിയിപ്പ്: ഉയർന്ന സോഡിയം ഉള്ളതിനാൽ ബിപി, കിഡ്നി, പ്രമേഹ രോഗികൾ കഴിക്കരുത്. രണ്ടാമതായി അലർജി: ഗോതമ്പ് ഗ്ലൂറ്റനും കപ്പലണ്ടിയും അടങ്ങിയിരിക്കുന്നു. മൂന്നാമതായി പോഷകാഹാരം: കാലറി 427, കാർബോഹൈഡ്രേറ്റ് 63.5 ഗ്രാം, കൊഴുപ്പ് 15.7 ഗ്രാം, സോഡിയം 1020 മില്ലിഗ്രാം."
            },
            "ur": {
                "diseases": "صحت سے متعلق انتباہ: اس میں سوڈیم (1020 ملی گرام) کی مقدار انتہائی زیادہ ہے۔ ہائی بلڈ پریشر، گردے کی بیماری، شوگر اور دل کے مریضوں کے لیے انتہائی نقصان دہ ہے۔",
                "allergens": "الرجی کی خبرداری: اس میں گندم کا گلوٹن اور مونگ پھلی کا پروٹین شامل ہے۔",
                "nutrition": "غذائیت کی تفصیل (فی 100 گرام):\n• توانائی: 427 کلو کیلوری\n• کاربوہائیڈریٹ: 63.5 گرام (چینی: 2.2 گرام)\n• چربی (فیٹ): 15.7 گرام\n• پروٹین: 8.0 گرام\n• سوڈیم: 1020 ملی گرام",
                "audio": "میگی نوڈلز کی صحت سے متعلق مکمل رپورٹ۔ پہلے بیماریوں کی خبرداری: زیادہ سوڈیم کی وجہ سے یہ بلڈ پریشر، گردے اور شوگر کے مریضوں کے لیے نقصان دہ ہے۔ دوسرا الرجی: اس میں گندم اور مونگ پھلی ہے۔ تیسرا غذائیت: کیلوریز 427، کاربوہائیڈریٹ 63.5 گرام، چربی 15.7 گرام اور سوڈیم 1020 ملی گرام ہے۔"
            },
            "pa": {
                "diseases": "ਸਿਹਤ ਚੇਤਾਵਨੀ: ਇਸ ਵਿੱਚ ਬਹੁਤ ਜ਼ਿਆਦਾ ਸੋਡੀਅਮ (1020 mg) ਹੈ। ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (BP), ਗੁਰਦੇ ਦੇ ਰੋਗ ਅਤੇ ਸ਼ੂਗਰ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਹਾਨੀਕਾਰਕ ਹੈ।",
                "allergens": "ਐਲਰਜੀ ਚੇਤਾਵਨੀ: ਕਣਕ ਦਾ ਗਲੂਟਨ ਅਤੇ ਮੂੰਗਫਲੀ ਸ਼ਾਮਲ ਹੈ।",
                "nutrition": "ਪੋਸ਼ਣ ਸੰਬੰਧੀ ਵੇਰਵਾ (ਪ੍ਰਤੀ 100 ਗ੍ਰਾਮ):\n• ਊਰਜਾ: 427 kcal\n• ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ: 63.5 g (ਚੀਨੀ: 2.2 g)\n• ਫੈਟ: 15.7 g (ਸੈਚੁਰੇਟਿਡ ਫੈਟ: 6.8 g)\n• ਪ੍ਰੋਟੀਨ: 8.0 g\n• ਸੋਡੀਅਮ: 1020 mg",
                "audio": "ਮੈਗੀ ਨੂਡਲਜ਼ ਸਿਹਤ ਰਿਪੋਰਟ। ਪਹਿਲਾਂ ਬਿਮਾਰੀ ਦੀ ਚੇਤਾਵਨੀ: ਵਧੇਰੇ ਸੋਡੀਅਮ ਕਾਰਨ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ, ਗੁਰਦੇ ਅਤੇ ਸ਼ੂਗਰ ਦੇ ਮਰੀਜ਼ਾਂ ਲਈ ਇਹ ਠੀਕ ਨਹੀਂ। ਦੂਜਾ ਐਲਰਜੀ: ਇਸ ਵਿੱਚ ਕਣਕ ਅਤੇ ਮੂੰਗਫਲੀ ਹੈ। ਤੀਜਾ ਪੋਸ਼ਣ: ਕੈਲੋਰੀ 427, ਕਾਰਬੋਹਾਈਡ੍ਰੇਟ 63.5 ਗ੍ਰਾਮ, ਫੈਟ 15.7 ਗ੍ਰਾਮ ਅਤੇ ਸੋਡੀਅਮ 1020 ਮਿਲੀਗ੍ਰਾਮ ਹੈ।"
            },
            "ne": {
                "diseases": "स्वास्थ्य चेतावनी: यसमा अत्यधिक सोडियम (1020 mg) छ। उच्च रक्तचाप (BP), मिर्गौला (Kidney) रोगी र मधुमेह (Sugar) का बिरामीहरूका लागि हानिकारक छ।",
                "allergens": "एलर्जी चेतावनी: गहुँको ग्लाउटेन र बदामको प्रोटिन समावेश छ।",
                "nutrition": "पोषण विवरण (प्रति १०० ग्राम):\n• ऊर्जा: 427 kcal\n• कार्बोहाइड्रेट: 63.5 g (चिनी: 2.2 g)\n• बोसो (Fat): 15.7 g (संतृप्त बोसो: 6.8 g)\n• प्रोटिन: 8.0 g\n• सोडियम: 1020 mg",
                "audio": "मैगी चाउचाउ स्वास्थ्य रिपोर्ट। पहिलो रोग चेतावनी: धेरै सोडियम भएकोले उच्च रक्तचाप, मिर्गौला र मधुमेहका बिरामीका लागि यो हानिकारक छ। दोस्रो एलर्जी: यसमा गहुँ र बदाम छ। तेस्रो पोषण: क्यालोरी 427, कार्बोहाइड्रेट 63.5 ग्राम, बोसो 15.7 ग्राम र सोडियम 1020 मिलिग्राम छ।"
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
# PAGE 1: GRID OF BIG LANGUAGE BUTTONS
# ============================================================

if st.session_state.page == "lang_select":
    st.title("🩺 NutriLabel Safety Portal")
    st.markdown(f"### Product Detected: **{product['name']}**")
    st.caption("Tap any language card below to view the health assessment and hear audio warnings.")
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
# PAGE 2: CONTINUOUS HEALTH APP UI & DETAILED AUDIO SCREEN
# ============================================================

elif st.session_state.page == "report":
    selected = st.session_state.selected_lang
    lang_code = selected["code"]
    report = product["reports"].get(lang_code, product["reports"]["en"])

    if st.button("⬅️ Choose Another Language"):
        st.session_state.page = "lang_select"
        st.rerun()

    st.markdown("---")
    st.title(f"📄 Health Assessment ({selected['native']})")
    st.caption(f"Product: {product['name']} | Selected Language: {selected['name']}")

    # CONTINUOUS AUDIO PLAYER
    st.markdown("### 🔊 Listen to Complete Audio Warning")
    
    @st.cache_data(show_spinner="Rendering full voice report...")
    def generate_tts(text: str, code: str):
        tts = gTTS(text=text, lang=code, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf

    try:
        audio_data = generate_tts(report["audio"], lang_code)
        st.audio(audio_data, format="audio/mp3")
        st.caption("▶️ Tap Play: Speech covers Diseases ➔ Allergens ➔ Nutrition Summary")
    except Exception as e:
        st.warning(f"Audio playback error: {e}")

    st.markdown("---")

    # HEALTH APP PARAGRAPH CARD (DISEASES & CONDITIONS)
    st.markdown("""
    <div class="health-card">
        <div class="badge-red">🩺 DISEASE & MEDICAL RESTRICTIONS</div>
        <div class="card-title">Unsafe Health Conditions</div>
        <div class="card-body">{}</div>
    </div>
    """.format(report["diseases"].replace('\n', '<br>')), unsafe_allow_html=True)

    # HEALTH APP PARAGRAPH CARD (ALLERGENS)
    st.markdown("""
    <div class="health-card">
        <div class="badge-orange">🛑 ALLERGEN WARNING</div>
        <div class="card-title">Active Allergen Profile</div>
        <div class="card-body">{}</div>
    </div>
    """.format(report["allergens"].replace('\n', '<br>')), unsafe_allow_html=True)

    # HEALTH APP PARAGRAPH CARD (NUTRITION BREAKDOWN)
    st.markdown("""
    <div class="health-card">
        <div class="badge-blue">📊 NUTRITION & CARBOHYDRATE BREAKDOWN</div>
        <div class="card-title">Detailed Lab Values (Per 100g)</div>
        <div class="card-body">{}</div>
    </div>
    """.format(report["nutrition"].replace('\n', '<br>')), unsafe_allow_html=True)

    # ADMIN QR GENERATOR (BOTTOM TOOL)
    st.markdown("---")
    with st.expander("🛠️ Admin Tools: Print Maggi QR Code"):
        base_url = st.text_input("Your Published Web Address:", "https://nutrilabel-app.streamlit.app")
        final_url = f"{base_url}/?product={product_id}"
        st.code(final_url)
        
        qr = qrcode.QRCode(box_size=6, border=2)
        qr.add_data(final_url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        
        img_buf = io.BytesIO()
        img.save(img_buf, format="PNG")
        st.image(img_buf.getvalue(), caption="Scan to open Maggi direct report", width=180)
