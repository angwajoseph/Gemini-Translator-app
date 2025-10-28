# 🌍 Multi-Language Translator App using Gemini and Streamlit

## 📘 Overview
This project is a **language translation and text-to-speech (TTS)** web application built with **Streamlit**.  
It allows users to input text in any language, automatically translates it into a target language using **Google’s Gemini Generative AI model**, and then converts the translated text into **speech** using the **gTTS** (Google Text-to-Speech) library.

The goal of this project is to demonstrate how modern **Large Language Models (LLMs)** can be integrated into real-world applications with an interactive user interface.

---

## ✨ Key Features
✅ Translate text between multiple languages (English, French, Japanese, Chinese, etc.)  
✅ Generate natural-sounding speech from translated text  
✅ Simple and clean **Streamlit** web interface  
✅ Secure use of **Google Gemini API** via `.env` key management  
✅ Fully reproducible with `requirements.txt` for easy setup  
✅ Works cross-platform — macOS, Windows, Linux  

---

## 🧠 Architecture Overview
**Frontend (UI):**
- Streamlit handles user input, translation triggers, and audio playback.

**Backend (Logic):**
- `google-generativeai` Gemini API handles language translation.
- `gTTS` converts translated text into speech.
- Temporary MP3 file stored via Python’s `tempfile` library.
- `.env` file securely stores the Gemini API key.

**Flow Diagram:**

---

## 🧰 Technologies Used
| Component | Description |
|------------|-------------|
| **Python 3.11+** | Programming Language |
| **Streamlit** | Web framework for interactive apps |
| **Google Generative AI (Gemini)** | LLM used for translation |
| **gTTS (Google Text-to-Speech)** | Converts text to natural speech |
| **python-dotenv** | Loads environment variables securely |
| **PyPDF2 / pandas** | Optional — for PDF/text processing |
| **macOS Terminal / VS Code** | Development environment |

---

## ⚙️ Installation Guide (macOS/Linux)

### 1️⃣ Clone or download the project
```bash
git clone https://github.com/<your-username>/Gemini_Translator_App.git
cd Gemini_Translator_App

##Create a virtual environment and activate it
python3 -m venv .venv
source .venv/bin/activate

#Install dependencies
pip install -r requirements.txt

#Add your Google Gemini API Key
Create a .env file in the root directory:

GOOGLE_API_KEY="YOUR_GEMINI_API_KEY"

#Run the app
streamlit run app_translate.py

Your app will open automatically in your browser at
👉 http://localhost:8501


#🌐 Supported Languages


| Language             | Code  |
| -------------------- | ----- |
| English              | en    |
| French               | fr    |
| German               | de    |
| Spanish              | es    |
| Italian              | it    |
| Japanese             | ja    |
| Korean               | ko    |
| Chinese (Simplified) | zh-cn |
| Russian              | ru    |
| Arabic               | ar    |



#🗣️ How It Works

-The user enters text into the Streamlit text box.

-Selects a target language from the dropdown.

-On “Translate and Speak,” the Gemini model translates the input.

-The translated text is shown on-screen.

-The app converts it to speech using gTTS and plays the MP3 output.

-Optionally, the user can download the generated audio file.



#🧪 Project Structure

Gemini_Translator_App/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Dependencies
├── .env                    # (Not tracked) API key file
├── .gitignore              # Ignores venv and secrets
├── README.md               # Documentation


#🎓 Author

Name: Angwa Joseph Awa
Course: Artificial Intelligence and Machine Learning
Institution: [Your Institution Name Here]
Duration: 10-month AI Capstone Project
Date: October 2025

#🏁 License

This project is for educational purposes only.
All trademarks and APIs belong to their respective owners.
