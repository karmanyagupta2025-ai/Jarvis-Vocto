import webbrowser
import datetime
import os
import wikipedia
from speak import speak
from ai_brain import ask_ai

def handle_command(command):

    # Time
    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    # Date
    elif "date" in command:
        date = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {date}")

    # Open websites
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")

    elif "open spotify" in command:
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")

    # Open desktop apps
    elif "open notepad" in command:
        speak("Opening Notepad")
        os.startfile("notepad.exe")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.startfile("calc.exe")

    elif "open vs code" in command:
        speak("Opening VS Code")
        os.system("code .")

    # Wikipedia
    elif "who is" in command or "what is" in command:
        topic = command.replace("who is", "").replace("what is", "").strip()
        try:
            result = wikipedia.summary(topic, sentences=2)
            speak(result)
        except:
            speak("I couldn't find anything on that.")

    # Exit
    elif "stop" in command or "exit" in command or "goodbye" in command:
        speak("Shutting down. Goodbye Karmanya!")
        exit()

    else:
        # Everything else → AI brain
        print("Asking AI...")
        response = ask_ai(command)
        speak(response)

    return True