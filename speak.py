import pyttsx3
from requests import get
_engine = None
def get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty('rate', 180)
        _engine.setProperty('volume', 1.0)
        voices = _engine.getProperty('voices')
        _engine.setProperty('voice', voices[0].id)   
    return _engine
def speak(text):
    print(f"Jarvis: {text}")
    engine = get_engine()
    engine.say(text)
    engine.runAndWait()