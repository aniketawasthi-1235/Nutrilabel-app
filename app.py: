import io
import qrcode
import streamlit as st
from gtts import gTTS

# Configure Page Metadata
st.set_page_config(
    page_title="NutriLabel QR — Food Safety",
    page_icon="🏷️",
    layout="centered"
)

# ============================================================
# 1. SUPPORTED LANGUAGES & PRODUCT DATABASE
# ============================================================

LANGUAGES = {
    "English": "en",
    "Hindi (हिन्दी)": "hi",
    "Bengali (বাংলা)": "bn",
    "Marathi (मराठी)": "mr",
    "Tamil (தமிழ்)": "ta",
    "Telugu (తెలుగు)": "te",
    "Gujarati (ગુજરાતી)": "gu",
    "Kannada (ಕನ್ನಡ)": "kn",
    "Malayalam (മലയാളം)": "ml",
    "Urdu (اردو)": "ur",
    "Punjabi (ਪੰਜਾਬੀ)": "pa",
    "Nepali (नेपाली)": "ne"
}

# Detailed Maggi 2-Minute Noodles Label Data
PRODUCT_DATA = {
    "maggi": {
        "name": "Maggi 2-Minute Instant Masala Noodles",
        "reports": {
            "en": {
                "basics": "Refined Wheat Flour (Maida), Palm Oil, Iodised Salt, Wheat Gluten, Thickeners (INS 508, 412), Acidity Regulators (INS 501i, 500i), Humectant (INS 451i).\n• Tastemaker: Mixed Spices (26.2%) (Onion, Coriander, Chilli, Turmeric, Garlic, Cumin, Aniseed, Ginger, Black Pepper, Clove, Cardamom, Nutmeg), Hydrolysed Groundnut Protein, Sugar, Starch, Salt.",
                "allergens": "🛑 CRITICAL ALLERGENS: Contains Wheat (Gluten) and Groundnut (Peanut). May contain traces of Milk, Oats, and Soy.",
                "conditions": "⚠️ DISEASE & HEALTH RESTRICTIONS:\n• High Sodium (1000 mg / 100 g): Unsafe for individuals with Hypertension (High Blood Pressure) or Kidney Disease.\n• High Saturated Fat & Refined Carbs: Not recommended for Diabetes, High Cholesterol (Hyperlipidemia), or Heart Disease.",
                "audio": "Warning report for Maggi Masala Noodles. This product contains wheat gluten and peanut protein. It is high in sodium and saturated fats. It is not recommended for people with high blood pressure, kidney disease, diabetes, or high cholesterol."
            },
            "hi": {
                "basics": "मैदा (Refined Wheat Flour), पाम तेल, आयोडीन युक्त नमक, गेहूं का ग्लूटेन, थिकनर (INS 508, 412), अम्लता नियामक (INS 501i, 500i)।\n• मसाला टेस्टमेकर: मिश्रित मसाले (26.2%) (प्याज, धनिया, मिर्च, हल्दी, लहसुन, जीरा, सौंफ, अदरक, काली मिर्च, लौंग, इलायची, जायफल), हाइड्रोलाइज्ड मूंगफली प्रोटीन, चीनी, स्टार्च।",
                "allergens": "🛑 गंभीर एलर्जी चेतावनी: इसमें गेहूं (ग्लूटेन) और मूंगफली (Peanut) शामिल हैं। इसमें दूध, ओट्स और सोया के अंश हो सकते हैं।",
                "conditions": "⚠️ स्वास्थ्य और बीमारी संबंधी चेतावनी:\n• उच्च सोडियम (1000 mg / 100 g): उच्च रक्तचाप (Hypertension) और किडनी रोगियों के लिए हानिकारक।\n• रिफाइंड मैदा और पाम तेल: मधुमेह (Diabetes), उच्च कोलेस्ट्रॉल और हृदय रोगियों के लिए अनुशंसित नहीं है।",
                "audio": "मैगी मसाला नूडल्स की स्वास्थ्य चेतावनी रिपोर्ट। इस उत्पाद में गेहूं का ग्लूटेन और मूंगफली प्रोटीन शामिल है। इसमें सोडियम और फैट की मात्रा अधिक है। यह उच्च रक्तचाप, किडनी की बीमारी, शुगर और दिल के मरीजों के लिए सही नहीं है।"
            }
        }
    }
}

# ============================================================
# 2. SESSION STATE & NAVIGATION CONTROL
# ============================================================

query_params = st.query_params
current_product_id = query_params.get("product", "maggi").lower()

if "page" not in st.session_state:
    st.session_state.page = "lang_select"

if "selected_lang_code" not in st.session_state:
    st.session_state.selected_lang_code = "en"

if "selected_lang_name" not in st.session_state:
    st.session_state.selected_lang_name = "English"

# Validate Product
if current_product_id not in PRODUCT_DATA:
    st.error(f"Product code '{current_product_id}' not found in registry.")
    st.stop()

product = PRODUCT_DATA[current_product_id]

# ============================================================
# PAGE 1: LANGUAGE SELECTION SCREEN
# ============================================================

if st.session_state.page == "lang_select":
    st.title("🏷️ NutriLabel QR")
    st.subheader(f"Product Detected: {product['name']}")
    st.markdown("---")

    st.markdown("### Step 1: Select Your Preferred Language")
    st.write("Choose one of the 12 available languages below to view the detailed safety report and hear the voice reading.")

    chosen_lang_name = st.radio(
        "Available Indian Languages:",
        options=list(LANGUAGES.keys()),
        index=0
    )

    st.markdown("---")
    if st.button("Proceed to Detailed Report ➔", type="primary", use_container_width=True):
        st.session_state.selected_lang_name = chosen_lang_name
        st.session_state.selected_lang_code = LANGUAGES[chosen_lang_name]
        st.session_state.page = "report"
        st.rerun()

# ============================================================
# PAGE 2: INFORMATION & AUDIO REPORT SCREEN
# ============================================================

elif st.session_state.page == "report":
    st.title("📄 Detailed Label Report")
    st.caption(f"Product: {product['name']} | Language: {st.session_state.selected_lang_name}")

    if st.button("⬅️ Change Language"):
        st.session_state.page = "lang_select"
        st.rerun()

    st.markdown("---")

    # Retrieve localized content or fallback to English
    lang_code = st.session_state.selected_lang_code
    report_content = product["reports"].get(
        lang_code,
        product["reports"]["en"]
    )

    # --------------------------------------------------------
    # AUDIO GENERATION & PLAYER
    # --------------------------------------------------------
    st.markdown("### 🔊 Audio Safety Warning")
    
    @st.cache_data(show_spinner="Generating localized text-to-speech...")
    def generate_tts_audio(text: str, iso_lang: str):
        tts = gTTS(text=text, lang=iso_lang, slow=False)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return audio_buffer

    try:
        audio_fp = generate_tts_audio(report_content["audio"], lang_code)
        st.audio(audio_fp, format="audio/mp3")
    except Exception as err:
        st.error(f"Text-to-speech audio could not be rendered: {err}")

    st.markdown("---")

    # --------------------------------------------------------
    # ALLERGEN & DISEASE WARNINGS
    # --------------------------------------------------------
    st.markdown("### 🚨 Critical Allergen Warnings")
    st.error(report_content["allergens"])

    st.markdown("### 🩺 Unsafe Health Conditions & Diseases")
    st.warning(report_content["conditions"])

    st.markdown("### 🔍 Ingredient Breakdown")
    st.info(report_content["basics"])

    # --------------------------------------------------------
    # QR GENERATOR UTILITY (ADMIN TOOLS)
    # --------------------------------------------------------
    st.markdown("---")
    with st.expander("🛠️ Admin Tools: Print QR Code for Maggi"):
        app_domain = st.text_input(
            "Enter Deployed Website URL:",
            "https://your-app-name.streamlit.app"
        )
        target_link = f"{app_domain}/?product={current_product_id}"

        st.code(target_link, language="text")

        qr = qrcode.QRCode(box_size=8, border=3)
        qr.add_data(target_link)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        img_buf = io.BytesIO()
        img.save(img_buf, format="PNG")
        st.image(
            img_buf.getvalue(),
            caption=f"Scan to open {product['name']} Report",
            width=220
        )
