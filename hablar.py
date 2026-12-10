import speech_recognition as sr
import pyttsx3

r = sr.Recognizer()
voz = pyttsx3.init()

with sr.Microphone() as source:
    print("🎤 Te escucho...")
    audio = r.listen(source)

try:
    texto = r.recognize_google(audio, language="es-ES")
    print("Tú dijiste:", texto)
    voz.say(f"Has dicho: {texto}")
    voz.runAndWait()
except:
    voz.say("No entendí lo que dijiste.")
    voz.runAndWait()
