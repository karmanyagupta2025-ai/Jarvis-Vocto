from speak import speak
from listen import listen
from commands import handle_command

speak("Ready. Give me a command.")
command = listen()
if command:
    handle_command(command)
