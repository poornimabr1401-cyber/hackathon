import streamlit as st
from googletrans import Translator
import PyPDF2
import docx
from PIL import Image
import pytesseract
import speech_recognition as sr
from gtts import gTTS
import tempfile
import os

translator = Translator()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Multi-Modal Translator Studio",
    layout="wide"
)

st.title("🌐 Multi-Modal Translator Studio")

# ---------------- SIDEBAR ----------------
menu = st.sidebar.selectbox(
    "Select Mode",
    [
        "Text Translator",
        "Image Translator",
        "Document Translator"
    ]
)

# ---------------- LANGUAGES ----------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te"
}

# =====================================================
# TEXT TRANSLATOR
# =====================================================
if menu == "Text Translator":

    st.header("📝 Text Translator")

    text = st.text_area("Enter Text")

    lang_name = st.selectbox(
        "Select Language",
        list(languages.keys())
    )

    if st.button("Translate Text"):

        lang_code = languages[lang_name]

        translated = translator.translate(
            text,
            dest=lang_code
        )

        st.success("Translation Completed")

        st.text_area(
            "Translated Text",
            translated.text,
            height=200
        )

        st.download_button(
            "Download Translation",
            translated.text,
            file_name="translated_text.txt"
        )

# =====================================================
# IMAGE TRANSLATOR
# =====================================================
elif menu == "Image Translator":

    st.header("🖼️ Image Translator")

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    lang_name = st.selectbox(
        "Select Language ",
        list(languages.keys())
    )

    if uploaded_image:

        image = Image.open(uploaded_image)

        st.image(image, caption="Uploaded Image")

        extracted_text = pytesseract.image_to_string(image)

        st.subheader("Extracted Text")

        st.text_area(
            "",
            extracted_text,
            height=200
        )

        lang_code = languages[lang_name]

        translated = translator.translate(
            extracted_text,
            dest=lang_code
        )

        st.subheader("Translated Text")

        st.text_area(
            "",
            translated.text,
            height=200
        )

        st.download_button(
            "Download Translation",
            translated.text,
            file_name="translated_image_text.txt"
        )

# =====================================================
# DOCUMENT TRANSLATOR
# =====================================================
elif menu == "Document Translator":

    st.header("📄 Document Translator")

    uploaded_file = st.file_uploader(
        "Upload Document",
        type=["pdf", "docx", "txt"]
    )

    lang_name = st.selectbox(
        "Select Language  ",
        list(languages.keys())
    )

    if uploaded_file:

        file_name = uploaded_file.name.lower()

        extracted_text = ""

        # ---------- PDF ----------
        if file_name.endswith(".pdf"):

            pdf_reader = PyPDF2.PdfReader(uploaded_file)

            for page in pdf_reader.pages:
                extracted_text += page.extract_text()

        # ---------- DOCX ----------
        elif file_name.endswith(".docx"):

            document = docx.Document(uploaded_file)

            for para in document.paragraphs:
                extracted_text += para.text + "\n"

        # ---------- TXT ----------
        elif file_name.endswith(".txt"):

            extracted_text = uploaded_file.read().decode("utf-8")

        st.subheader("Extracted Text")

        st.text_area(
            "",
            extracted_text,
            height=250
        )

        lang_code = languages[lang_name]

        translated = translator.translate(
            extracted_text,
            dest=lang_code
        )

        st.subheader("Translated Text")

        st.text_area(
            "",
            translated.text,
            height=250
        )

        st.download_button(
            "Download Translation",
            translated.text,
            file_name="translated_document.txt"
        )
