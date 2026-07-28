import streamlit as st
from deep_translator import GoogleTranslator

# Page settings
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Language Translator")
st.write("Translate text into different languages using Google Translate.")

# Supported languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", ["Auto Detect"] + list(languages.keys()))

with col2:
    target = st.selectbox("To", list(languages.keys()), index=1)

text = st.text_area(
    "Enter Text",
    height=180,
    placeholder="Type something here..."
)

if st.button("Translate", use_container_width=True):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:
        try:

            if source == "Auto Detect":
                src = "auto"
            else:
                src = languages[source]

            translated = GoogleTranslator(
                source=src,
                target=languages[target]
            ).translate(text)

            st.success("Translation Completed")

            st.subheader("Translated Text")

            st.text_area(
                "",
                translated,
                height=180
            )

        except Exception as e:
            st.error(f"Error: {e}")