from voice.wakeword import detect
from voice.listen import listen
from voice.speak import speak


while True:

    detect()

    command = listen()

    if command:

        speak(f"You said {command}")