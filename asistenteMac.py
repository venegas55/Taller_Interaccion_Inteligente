import speech_recognition as sr
from gtts import gTTS
import pygame
from datetime import datetime
import webbrowser
import os
import time

r = sr.Recognizer()

def hablar(texto):
    """Convierte texto a voz y lo reproduce usando pygame."""
    tts = gTTS(text=texto, lang='es')
    archivo = "respuesta.mp3"
    tts.save(archivo)

    pygame.mixer.init()
    pygame.mixer.music.load(archivo)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():  # espera a que termine
        time.sleep(0.1)
    pygame.mixer.quit()
    os.remove(archivo)
    time.sleep(0.3)  # pausa corta para liberar micrófono

def escuchar_comando():
    """Escucha un comando desde el micrófono."""
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("🎤 Di tu comando ahora:")
        try:
            audio = r.listen(source, timeout=5)
            comando = r.recognize_google(audio, language="es-ES").lower()
            print("Tú dijiste:", comando)
            return comando
        except sr.WaitTimeoutError:
            print("No se detectó sonido.")
            return ""
        except sr.UnknownValueError:
            print("No entendí lo que dijiste")
            return ""
        except sr.RequestError:
            print("Error al conectarse con Google Speech")
            return ""

def procesar_comando(comando):
    """Procesa los comandos reconocidos y ejecuta acciones."""
    if "hola" in comando:
        hablar("¡Hola! ¿Cómo estás?")
    elif "hora" in comando:
        ahora = datetime.now().strftime("%H:%M")
        hablar(f"La hora actual es {ahora}")
    elif "abrir google" in comando:
        hablar("Abriendo Google en el navegador")
        time.sleep(0.2)
        webbrowser.open("https://www.google.com")
    elif "reproduce música" in comando:
        hablar("Reproduciendo música")
        musica_path = "/Users/tu_usuario/Music"  # Cambia esta ruta a tu carpeta de música
        if os.path.exists(musica_path):
            time.sleep(0.2)
            os.system(f"open {musica_path}")
        else:
            hablar("No encontré la carpeta de música.")
    elif "adiós" in comando or "hasta luego" in comando:
        hablar("Adiós, que tengas un buen día.")
        return False
    elif comando != "":
        hablar("No entendí tu comando, intenta de nuevo.")
    return True

if __name__ == "__main__":
    hablar("Hola, soy tu asistente. Dime un comando")
    activo = True
    while activo:
        comando = escuchar_comando()
        activo = procesar_comando(comando)
