# + **Personal Assistant using Gemini**

import os

import pyttsx3
import openai
import streamlit as st
import speech_recognition as sr

r = sr.Recognizer()

# Gemini through its OpenAI-compatible endpoint, so the code keeps the same SDK and
# the same chat-completions call. The key comes from GEMINI_API_KEY, never from the file.
MODEL = "gemini-flash-latest"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

_client = None
_engine = None


def get_client():
    '''
    - Builds the Gemini client on first use, so importing this module needs no key.
    - Stops with a clear message when the key is missing, instead of failing at import.
    '''
    global _client
    if _client is None:
        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not key:
            raise RuntimeError(
                "GEMINI_API_KEY is not set. Set it before asking a question: "
                "export GEMINI_API_KEY=your_key (a free key from aistudio.google.com), "
                "then run the app again."
            )
        _client = openai.OpenAI(api_key=key, base_url=BASE_URL)
    return _client


def get_engine():
    '''Builds the speech engine on first use, so importing this module needs no audio device.'''
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
    return _engine


def text_to_speech(text):
    '''
    - set speed audio value 125 
    - Takes a text input from function recognize_speech_from_microphone,
    - Converts text to speech using the 'pyttsx3'
    '''
    engine = get_engine()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()


def process_speech_input():
    '''
    - Records audio from the microphone, "listen"
    - Converts audio to text using Google's speech recognition service, "recognize_google"
    -  Returns the recognized text.
    '''
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        print("Recognizing...")
        text = r.recognize_google(audio)
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand audio.")
        return ""
    except sr.RequestError as e:    
        print("Could not request results from Google Speech Recognition service.")
    return ""

def process_text_input():
    text = st.text_input("Enter text:")
    return text


def process_input_with_gemini(input_text):
    client = get_client()
    response = client.chat.completions.create(
        model=MODEL,                   # free-tier Gemini model behind the compatible endpoint
        messages=[{'role': 'user', 'content': input_text}],
        max_tokens=100,                # maximum number of tokens in the response.
        n=1,
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

def main():
    st.title("Speech and Text Assistant with Gemini")
    
    input_method = st.selectbox("Select input method:", ("Speech (Microphone)", "Text"))
    if input_method == "Speech (Microphone)":
        input_text = process_speech_input()
    else:
        input_text = process_text_input()

    if input_text:
        output_text = process_input_with_gemini(input_text)

        st.subheader("Output:")
        st.write(output_text)
        st.audio(text_to_speech(output_text))

if __name__ == "__main__":
    main()
