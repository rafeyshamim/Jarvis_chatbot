# Author: Mohd Rafey Shamim Khan
# Date: 29 April 2025

# Import necessary modules
import pyttsx3                 # Text-to-speech conversion library
from google.genai import errors

from client import INTRO, MODEL, get_client

try:
    ttsxEngine = pyttsx3.init()
    # Prefer the second voice (typically female on Windows), if there is one
    voices = ttsxEngine.getProperty('voices') or []
    if len(voices) > 1:
        ttsxEngine.setProperty('voice', voices[1].id)
except Exception as e:         # e.g. no speech engine on this computer
    print("Speech is off:", e)
    ttsxEngine = None

# Speak a given string out loud
def speak(text):
    if ttsxEngine is None:
        return
    ttsxEngine.say(text)
    ttsxEngine.runAndWait()

# Process input through Gemini API and speak the result
def aiprocessEngine(client, message):
    response = client.models.generate_content(model=MODEL, contents=message)
    text = response.text or "(no answer)"
    print(text)
    speak(text)

# Entry point of the script
if __name__ == "__main__":
    client = get_client()
    speak("Initializing Jarvis ChatBot....")
    word = INTRO               # Jarvis introduces itself first

    # Run an infinite loop to accept user prompts
    while True:
        try:
            if word.strip() == '':
                print('Nothing given')
            else:
                aiprocessEngine(client, word)
        except errors.APIError as e:
            print("Gemini error:", e.code, e.message)
        except KeyboardInterrupt:
            print()
            break
        except Exception as e:  # e.g. no internet
            print("Error:", type(e).__name__, e)

        try:
            word = input("Give a prompt: ")
        except (KeyboardInterrupt, EOFError):
            print()
            break
