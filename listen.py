import speech_recognition as sr
from speak import speak
recognizer = sr.Recognizer()
def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration =0.5)
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
        try:
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"You: {query}")
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Please try again.")
            return ""
        except sr.RequestError:
            speak("Sorry, I'm having trouble connecting to the service.")
            return ""