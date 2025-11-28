import streamlit as st
from gtts import gTTS
import PyPDF2
import tempfile
import os

st.set_page_config(page_title="PDF Text to Speech", layout="centered")

st.title("📘 Text-to-Speech PDF Reader")
st.write("Upload a PDF and convert its text into speech (Telugu, Hindi, English).")

# --- PDF Upload ---
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    extracted_text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            extracted_text += page_text + "\n"

    st.subheader("📄 Extracted Text Preview")
    st.text_area("Text from PDF", extracted_text, height=200)

    # Language Selection
    st.subheader("🎤 Select Language for Speech")
    lang = st.selectbox(
        "Choose language:",
        options=["English", "Hindi", "Telugu"],
        index=0
    )

    lang_dict = {
        "English": "en",
        "Hindi": "hi",
        "Telugu": "te"
    }
    selected_lang = lang_dict[lang]

    # Convert to Speech
    if st.button("🔊 Convert to Speech"):
        if extracted_text.strip() == "":
            st.error("No text found in the PDF!")
        else:
            tts = gTTS(text=extracted_text, lang=selected_lang)
            
            # Create temp file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
                tts.save(temp_file.name)
                temp_file_path = temp_file.name

            st.audio(temp_file_path)

            with open(temp_file_path, "rb") as f:
                st.download_button(
                    label="⬇ Download Audio File",
                    data=f,
                    file_name="speech_output.mp3",
                    mime="audio/mpeg"
                )

            st.success("✔ Audio generated successfully!")
            # Clean up temp file when Streamlit reruns
            # (not done here to allow user to download)
