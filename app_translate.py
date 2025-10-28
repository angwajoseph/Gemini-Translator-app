import streamlit as st
import pandas as pd
import tempfile
import google.generativeai as genai
from gtts import gTTS
import PyPDF2

genai.configure(api_key="AIzaSyBbvcahSdvake3XXTs53__TXkK3FWqU7Vw")
model = genai.GenerativeModel("gemini-2.5-flash")

def translate_text_gemini(text, target_language):
    try:
        prompt = f"Translate the following text into {target_language}. provide only the translated text, no explanations.\n\n{text}"
        response = model.generate_content(prompt)
        return response.text.strip()
    
    except Exception as err:
        return f"error occurred:{err}"

def translate_to_speech(text, language_code):
    try:
        tts = gTTS(text=text, lang=language_code)
        temp_file=tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(temp_file.name)
        return temp_file.name  

    except Exception as err:
        return f"error occurred:{err}"
    
st.title("Multi-Language Gemini translation App(By Angwa Joseph)")
user_input = st.text_area("Enter the text here:")

languages = {
    "English" : "en",
    "French": "fr",
    "Japanese": "jp",
    "Italian": "it",
    "Spanish": "es",
    "Korean": "ko",
    "Russian": "ru",
    "Hindi": "hi"
}
selected_language = st.selectbox("select the language:",list(languages.keys()))
if st.button("Translate and convert"):
    if user_input.strip()=="":
        st.error("Enter a text to translate")
    else:
        translated_text=translate_text_gemini(user_input, selected_language)
        st.subheader("Translated text:")
        st.write(translated_text)

        audio_file = translate_to_speech(translated_text,languages[selected_language])
        if audio_file:
            st.audio(audio_file, format="audio/mp3")
            with open(audio_file,"rb") as file:
                st.download_button("Downloaded audio:", data=file, file_name="Translated_audio.mp3")
        else:
            st.error("Failed to translate audio")        

    



    
    
    

