import win32com.client
import speech_recognition as sr
import webbrowser
import os
import datetime
from gemini_api import api_key_gemini


speaker = win32com.client.Dispatch("SAPI.SpVoice")
# from google import genai
# from gemini_api import api_key_gemini
#
# client = genai.Client(api_key=api_key_gemini)
#
# for model in client.models.list():
#     print(model.name)
def say(text):
    speaker.speak(text)
# import speech_recognition as sr
from google import genai
def give_to_jarvis(query):
    try:
        client = genai.Client(api_key=api_key_gemini)

        response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=query
        )
        print(f"jarvis:{response.text}")
        say(response.text)
    except Exception as e:
        print("gemini error:", e)

def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Stay silent...")

        r.adjust_for_ambient_noise(source, duration=1)

        print("Speak NOW")

        audio = r.listen(
            source,
            timeout=10,
            phrase_time_limit=8

        )

    print("Audio length:", len(audio.frame_data))

    try:
        query = r.recognize_google(
            audio,
            language="en-IN"
        )

        print("User said:", query)

        return query

    except Exception as e:
        print("Some error occurred sorry from jarvis")
        return ""



print("Starting Jarvis...")
speaker.speak("Hello I am jarvis")
queries=[["youtube","youtube.com"],["wikipedia","wikipedia.org"],["google","google.com"]]


while True:
    query = takecommand()
    for query2 in queries:
        if f"open {query2[0]}" in query.lower():
            say(f"opening {query2[0]} sir")
            webbrowser.open(query2[1])

        # speaker.Speak(text)
    # say(query)
    if "play music" in query.lower() or "open music"in query.lower():
        path="C:\\Users\\Aaryuman\\Downloads\\music.mp3"
        os.startfile(path)
    elif "time" in query.lower():
        hour=datetime.datetime.now().strftime("%H")
        min=datetime.datetime.now().strftime("%M")
        say(f"Sir time is {hour}: {min}")
    elif "quit" in query.lower():
        exit()
    else:
        give_to_jarvis(query)

