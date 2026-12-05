from speak import speak
from listen import listen
from commands import handle_command

def main():
    speak("Jarvis online. How can I help you, Karmanya?")
    
    while True:
        print("\n👂 Say 'Jarvis' to activate...")
        trigger = listen()

        if not trigger:
            continue

        if "jarvis" in trigger:
            speak("Yes?")
            command = listen()

            if command:
                print(f"Command: {command}")
                handle_command(command)
            else:
                speak("I didn't catch that.")

if __name__ == "__main__":
    main()