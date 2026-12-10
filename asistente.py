import speech_recognition as sr
import pyttsx3
from datetime import datetime
import time

# Inicializar motor de voz y reconocedor
voz = pyttsx3.init()
r = sr.Recognizer()

def hablar(texto):
    voz.say(texto)
    voz.runAndWait()
    # Pausa corta para que el micrófono no capte la voz
    time.sleep(0.5)

def escuchar_comando():
    with sr.Microphone() as source:
        # Ajustar ruido de fondo
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("🎤 Esperando comando...")
        try:
            audio = r.listen(source, timeout=5)  # espera máximo 5 segundos
            comando = r.recognize_google(audio, language="es-ES").lower()
            print("Tú dijiste:", comando)
            return comando
        except sr.WaitTimeoutError:
            print("No se detectó sonido.")
            return ""
        except sr.UnknownValueError:
            print("No entendí lo que dijiste.")
            return ""
        except sr.RequestError:
            print("Error al conectarse al servicio de reconocimiento.")
            return ""

def procesar_comando(comando):
    if "hola" in comando:
        hablar("¡Hola! ¿Cómo estás?")
    elif "hora" in comando:
        ahora = datetime.now().strftime("%H:%M")
        hablar(f"La hora actual es {ahora}")
    elif "adiós" in comando or "hasta luego" in comando:
        hablar("Adiós, que tengas un buen día.")
        return False
    elif comando != "":
        hablar("No entendí tu comando, intenta de nuevo.")
    return True

if __name__ == "__main__":
    hablar("Hola, soy tu asistente. Dime un comando.")
    activo = True
    while activo:
        comando = escuchar_comando()
        activo = procesar_comando(comando)
