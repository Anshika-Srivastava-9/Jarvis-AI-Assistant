import speech_recognition as sr
import webbrowser
import pyttsx3
import music_Library
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
from google import genai
import os

# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# ----------------------------
# API Keys
# ----------------------------
OPENAI_API_KEY = "use your API"

NEWS_API = "USE_YOUR_API"

# ----------------------------
# Text-to-Speech (Offline)
# ----------------------------
def speak_old(text):
    engine.say(text)
    engine.runAndWait()

# ----------------------------
# Text-to-Speech (Google TTS)
# ----------------------------
def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

# ----------------------------
# OpenAI
# ----------------------------
def aiProcess(command):
    # Create Gemini client
    client = genai.Client(
        api_key="USE YOUR API"
    )

    # Generate response
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=f"""
You are Jarvis, a virtual assistant like Iron Man's Jarvis.
Give short, helpful, and natural responses.

User: {command}
"""
    )

    # Return the generated text
    return response.text

# ----------------------------
# Command Processing
# ----------------------------
def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")

    elif c.startswith("play"):
        try:
            song = c.split(" ", 1)[1]
            link = music_Library.music[song]
            webbrowser.open(link)
        except:
            speak("Sorry, I couldn't find that song.")

    # ----------------------------
    # NEWS
    # ----------------------------
    elif "news" in c:
        try:
            r = requests.get(NEWS_API)

            if r.status_code == 200:
                data = r.json()

                articles = data.get("results", [])

                if not articles:
                    speak("Sorry, I couldn't find any news.")
                    return

                speak("Here are today's top headlines.")

                for article in articles[:5]:
                    title = article.get("title")

                    if title:
                        print(title)
                        speak(title)

            else:
                speak("Sorry, I couldn't fetch the news.")

        except Exception as e:
            print(e)
            speak("An error occurred while fetching the news.")

    # ----------------------------
    # AI
    # ----------------------------
    else:
        # let open ai handle the request
        
        output = aiProcess(c)
        speak(output)

# ----------------------------
# MAIN PROGRAM
# ----------------------------
if __name__ == "__main__":

    speak("Initializing Jarvis.")

    while True:
        r = sr.Recognizer()

        print("Recognizing...")

        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=2, phrase_time_limit=2)

            word = r.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("Yes?")

                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)

                command = r.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

        except Exception as e:
            print("Error:", e)