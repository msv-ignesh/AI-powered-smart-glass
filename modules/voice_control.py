import speech_recognition as sr
from modules.audio_output import speak

recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen_command():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print("Command:", command)
        return command
    except:
        return ""
