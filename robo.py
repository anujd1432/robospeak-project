import streamlit as st
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

st.title("🔊 RoboSpeaker 1.1 by Anuj")
st.write("Type anything below and I will speak it out!")

text_input = st.text_input("Enter text to speak:")

if st.button("Speak"):
    if text_input.strip() != "":
        speak(text_input)
        st.success("Speaking...")
    else:
        st.warning("Please enter some text.")

if st.button("Exit"):
    speak("Goodbye")
    st.write("Goodbye 👋")
