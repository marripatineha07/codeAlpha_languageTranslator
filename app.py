
import streamlit as st
import requests
from datetime import date
from streamlit_mic_recorder import speech_to_text

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Lingua AI Translator",
    page_icon="🌍",
    layout="wide"
)

# ---------------- DAILY LIMIT ----------------
DAILY_LIMIT = 10
MAX_CHARACTERS = 5000

today = str(date.today())

if "usage_date" not in st.session_state:
    st.session_state.usage_date = today
    st.session_state.usage_count = 0

if st.session_state.usage_date != today:
    st.session_state.usage_date = today
    st.session_state.usage_count = 0

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- LANGUAGES ----------------
languages = [
    "Afrikaans", "Albanian", "Amharic", "Arabic",
    "Armenian", "Assamese", "Azerbaijani", "Basque",
    "Belarusian", "Bengali", "Bosnian", "Bulgarian",
    "Burmese", "Catalan", "Cebuano", "Chinese Simplified",
    "Chinese Traditional", "Corsican", "Croatian", "Czech",
    "Danish", "Dutch", "English", "Esperanto",
    "Estonian", "Filipino", "Finnish", "French",
    "Frisian", "Galician", "Georgian", "German",
    "Greek", "Gujarati", "Haitian Creole", "Hausa",
    "Hawaiian", "Hebrew", "Hindi", "Hmong",
    "Hungarian", "Icelandic", "Igbo", "Indonesian",
    "Irish", "Italian", "Japanese", "Javanese",
    "Kannada", "Kazakh", "Khmer", "Kinyarwanda",
    "Korean", "Kurdish", "Kyrgyz", "Lao",
    "Latin", "Latvian", "Lithuanian", "Luxembourgish",
    "Macedonian", "Malagasy", "Malay", "Malayalam",
    "Maltese", "Maori", "Marathi", "Mongolian",
    "Nepali", "Norwegian", "Odia", "Pashto",
    "Persian", "Polish", "Portuguese", "Punjabi",
    "Romanian", "Russian", "Samoan", "Sanskrit",
    "Scots Gaelic", "Serbian", "Shona", "Sindhi",
    "Sinhala", "Slovak", "Slovenian", "Somali",
    "Spanish", "Sundanese", "Swahili", "Swedish",
    "Tajik", "Tamil", "Tatar", "Telugu",
    "Thai", "Turkish", "Turkmen", "Ukrainian",
    "Urdu", "Uyghur", "Uzbek", "Vietnamese",
    "Welsh", "Xhosa", "Yiddish", "Yoruba",
    "Zulu"
]

# ---------------- SPEECH LANGUAGES ----------------
speech_language_codes = {
    "Afrikaans": "af-ZA",
    "Arabic": "ar-SA",
    "Bengali": "bn-IN",
    "Chinese Simplified": "zh-CN",
    "Chinese Traditional": "zh-TW",
    "Dutch": "nl-NL",
    "English": "en-US",
    "French": "fr-FR",
    "German": "de-DE",
    "Gujarati": "gu-IN",
    "Hindi": "hi-IN",
    "Indonesian": "id-ID",
    "Italian": "it-IT",
    "Japanese": "ja-JP",
    "Kannada": "kn-IN",
    "Korean": "ko-KR",
    "Malayalam": "ml-IN",
    "Marathi": "mr-IN",
    "Nepali": "ne-NP",
    "Odia": "or-IN",
    "Persian": "fa-IR",
    "Portuguese": "pt-PT",
    "Punjabi": "pa-IN",
    "Russian": "ru-RU",
    "Spanish": "es-ES",
    "Tamil": "ta-IN",
    "Telugu": "te-IN",
    "Thai": "th-TH",
    "Turkish": "tr-TR",
    "Ukrainian": "uk-UA",
    "Urdu": "ur-PK",
    "Vietnamese": "vi-VN"
}

# ---------------- AI TRANSLATION ----------------
def translate_text(text, source, target):

    url = "https://index-translate.bilibili.com/v1/chat/completions"

    prompt = f"""
    Translate the following text from {source} to {target}.
    Preserve the original meaning, grammar and context.
    Return only the translated text.

    Text:
    {text}
    """

    payload = {
        "model": "Index-Translate-35B-A3B",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.0,
        "max_tokens": 2048
    }

    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=90
    )

    response.raise_for_status()

    data = response.json()
    result = data["choices"][0]["message"]["content"]

    if "</think>" in result:
        result = result.split("</think>")[-1]

    return result.strip()


# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eef2ff, #ffffff);
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #4f46e5, #9333ea);
    padding: 38px 25px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(79,70,229,0.18);
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #eeeaff;
    font-size: 15px;
}

.section-card {
    background: white;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    margin-bottom: 15px;
}

.usage-card {
    background: white;
    padding: 18px 22px;
    border-radius: 16px;
    border: 1px solid #e5e7eb;
    margin-bottom: 22px;
}

.small-label {
    color: #6b7280;
    font-size: 13px;
}

.result-heading {
    color: #4f46e5;
    font-weight: 700;
    font-size: 19px;
}

.footer {
    text-align: center;
    color: #777;
    font-size: 12px;
    padding: 25px;
}

.stButton > button {
    background: linear-gradient(90deg, #4f46e5, #9333ea);
    color: white;
    border: none;
    border-radius: 12px;
    height: 48px;
    font-weight: 600;
    font-size: 16px;
}

.stButton > button:hover {
    color: white;
    border: 1px solid #9333ea;
}

textarea {
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
    <h1>🌍 Lingua AI Translator</h1>
    <p>Break language barriers with the power of Artificial Intelligence.</p>
    <p>Translate • Connect • Communicate</p>
</div>
""", unsafe_allow_html=True)


# ---------------- USAGE DISPLAY ----------------
used = st.session_state.usage_count
remaining = DAILY_LIMIT - used

st.markdown('<div class="usage-card">', unsafe_allow_html=True)

u1, u2 = st.columns([2, 1])

with u1:
    st.markdown("**Daily Translation Usage**")
    st.progress(used / DAILY_LIMIT)

with u2:
    st.metric("Translations remaining", remaining)

st.markdown(
    f"<p class='small-label'>{used} of {DAILY_LIMIT} translations used today</p>",
    unsafe_allow_html=True
)

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- LANGUAGE SELECTION ----------------
st.markdown("### 🌐 Choose Languages")

c1, c2, c3 = st.columns([5, 1, 5])

with c1:
    source = st.selectbox(
        "Translate from",
        ["Auto Detect"] + languages,
        key="source_language"
    )

with c2:
    st.write("")
    st.write("")

    if st.button("⇄", help="Swap languages"):
        if source != "Auto Detect":
            current_source = st.session_state.source_language
            current_target = st.session_state.target_language

            st.session_state.source_language = current_target
            st.session_state.target_language = current_source
            st.rerun()

with c3:
    target = st.selectbox(
        "Translate to",
        languages,
        index=1,
        key="target_language"
    )


# ---------------- TRANSLATION PANELS ----------------
st.markdown("### ✍️ Enter Your Text")

left, right = st.columns(2)

with left:
    st.markdown("**Original Text**")

    speech_language = (
        "en-US" if source == "Auto Detect"
        else speech_language_codes.get(source, "en-US")
    )

    st.caption(
        "🎤 Voice input: allow microphone access when your browser asks."
    )

    spoken_text = speech_to_text(
        language=speech_language,
        start_prompt="🎤 Start speaking",
        stop_prompt="⏹️ Stop speaking",
        just_once=True,
        use_container_width=True,
        key="lingua_voice_input"
    )

    if spoken_text:
        st.session_state["input_text"] = spoken_text

    user_text = st.text_area(
        "Enter text here",
        height=220,
        max_chars=MAX_CHARACTERS,
        placeholder="Type, paste, or use the microphone...",
        label_visibility="collapsed",
        key="input_text"
    )

    st.caption(f"Maximum {MAX_CHARACTERS} characters")

with right:
    st.markdown("**Translated Text**")

    if st.session_state.translated_text:
        st.text_area(
            "Translation result",
            value=st.session_state.translated_text,
            height=220,
            label_visibility="collapsed"
        )
    else:
        st.text_area(
            "Translation result",
            value="Your translation will appear here...",
            height=220,
            disabled=True,
            label_visibility="collapsed"
        )


# ---------------- TRANSLATE BUTTON ----------------
st.write("")

if st.button("✨ Translate Now", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Choose two different languages.")

    elif used >= DAILY_LIMIT:
        st.error("Daily limit reached! Please try again tomorrow.")

    else:
        try:
            with st.spinner("AI is translating your text..."):

                result = translate_text(
                    user_text,
                    source,
                    target
                )

            if not result:
                st.error("No translation was returned. Please try again.")

            else:
                st.session_state.translated_text = result
                st.session_state.usage_count += 1

                st.session_state.history.insert(
                    0,
                    {
                        "source": source,
                        "target": target,
                        "original": user_text,
                        "result": result
                    }
                )

                st.success("Translation completed successfully!")
                st.rerun()

        except requests.exceptions.RequestException as error:
            st.error(f"Translation API Error: {error}")

        except Exception as error:
            st.error(f"Translation failed: {error}")


# ---------------- DOWNLOAD ----------------
if st.session_state.translated_text:

    st.download_button(
        "⬇️ Download Translation",
        data=st.session_state.translated_text,
        file_name="translated_text.txt",
        mime="text/plain",
        use_container_width=True
    )

    if st.button("🗑️ Clear Translation", use_container_width=True):
        st.session_state.translated_text = ""
        st.rerun()


# ---------------- HISTORY ----------------
if st.session_state.history:

    with st.expander("🕘 Recent Translation History"):

        for item in st.session_state.history[:5]:

            st.markdown(
                f"**{item['source']} → {item['target']}**"
            )

            st.write(item["original"])
            st.write("**Translation:**", item["result"])
            st.divider()


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    <p>Powered by Artificial Intelligence</p>
    <p>AI Language Translation Project | CodeAlpha Internship</p>
</div>
""", unsafe_allow_html=True)
