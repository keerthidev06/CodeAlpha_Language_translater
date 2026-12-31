import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="LinguaConnect", page_icon="🌍", layout="centered")

st.title("🌍 LinguaConnect")
st.caption("Break language barriers. Communicate without limits.")

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN",
    "Portuguese": "pt",
    "Russian": "ru",
    "Italian": "it",
}

left, right = st.columns(2)
with left:
    source_name = st.selectbox("📝 Source language", list(LANGUAGES.keys()))
with right:
    target_names = [name for name in LANGUAGES if name != "Auto Detect"]
    target_name = st.selectbox("🌐 Target language", target_names, index=1)

text = st.text_area("✍️ Enter your text", height=160,
                    max_chars=4500, placeholder="Type or paste the text you want to translate...")

if st.button("Translate", type="primary", use_container_width=True):
    cleaned = text.strip()
    if not cleaned:
        st.warning("Please enter some text before translating.")
    elif source_name == target_name:
        st.info("Source and target languages are the same. Choose a different target language.")
    else:
        try:
            with st.spinner("Translating..."):
                translator = GoogleTranslator(
                    source=LANGUAGES[source_name],
                    target=LANGUAGES[target_name]
                )
                result = translator.translate(cleaned)

            if result and result.strip():
                st.subheader("✅ Translation")
                st.text_area("Translated text", value=result, height=160)
                st.download_button(
                    "Download translation",
                    data=result,
                    file_name="translation.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            else:
                st.error("The translation service returned an empty result. Please try again.")
        except Exception as error:
            st.error("Translation could not be completed. Check your internet connection and try again.")
            st.caption(f"Technical detail: {type(error).__name__}: {error}")

st.divider()
st.caption("Built as an AI internship project: Language Translation Tool.")
