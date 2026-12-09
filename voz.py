"""
Taller: Interacción inteligente: control mediante voz y gestos
Ejercicio 1. Reconocimiento de voz + respuesta hablada.

Comandos:
  hola       -> saluda
  hora       -> indica la hora del equipo
  abrir web  -> abre una página de demostración
  ayuda      -> repite los comandos disponibles
  salir      -> cierra el asistente

Ejecutar: python voz.py
Nota: el reconocimiento recognize_google requiere Internet.
La síntesis con pyttsx3 se realiza localmente (la voz depende del sistema operativo).
"""
import datetime
import webbrowser

import speech_recognition as sr
import pyttsx3

COMANDOS = ["hola", "hora", "abrir web", "ayuda", "salir"]

def hablar(motor, mensaje):
    print("Asistente:", mensaje)
    motor.say(mensaje)
    motor.runAndWait()

def interpretar(texto, motor):
    """Convierte el texto reconocido en una acción de la aplicación."""
    texto = texto.lower().strip()

    if "hola" in texto:
        hablar(motor, "Hola. El asistente de voz está funcionando.")
    elif "hora" in texto:
        ahora = datetime.datetime.now().strftime("%H:%M")
        hablar(motor, f"La hora actual es {ahora}.")
    elif "abrir web" in texto or "abre web" in texto:
        webbrowser.open("https://www.uv.mx/")
        hablar(motor, "He abierto el sitio de la Universidad Veracruzana.")
    elif "ayuda" in texto:
        hablar(motor, "Puedes decir: hola, hora, abrir web, ayuda o salir.")
    elif "salir" in texto or "adiós" in texto or "adios" in texto:
        hablar(motor, "Hasta luego. Cerrando el asistente.")
        return False
    else:
        hablar(motor, "No reconocí un comando válido. Di ayuda para escuchar las opciones.")
    return True

def main():
    reconocedor = sr.Recognizer()
    reconocedor.pause_threshold = 0.7
    motor = pyttsx3.init()
    motor.setProperty("rate", 165)
    motor.setProperty("volume", 0.9)

    try:
        microfono = sr.Microphone()
    except (OSError, AttributeError) as error:
        print("No se pudo iniciar el micrófono:", error)
        print("Comprueba PyAudio, el dispositivo de entrada y los permisos.")
        return

    print("=== ASISTENTE DE VOZ ===")
    print("Comandos:", ", ".join(COMANDOS))
    hablar(motor, "Asistente listo. Di ayuda para conocer los comandos.")

    with microfono as fuente:
        print("Calibrando ruido ambiental...")
        reconocedor.adjust_for_ambient_noise(fuente, duration=1)

    continuar = True
    while continuar:
        try:
            with microfono as fuente:
                print("\nEscuchando...")
                audio = reconocedor.listen(fuente, timeout=6, phrase_time_limit=4)

            texto = reconocedor.recognize_google(audio, language="es-MX")
            print("Tú dijiste:", texto)
            continuar = interpretar(texto, motor)

        except sr.WaitTimeoutError:
            print("No se detectó voz. Intenta de nuevo.")
        except sr.UnknownValueError:
            print("No se entendió el audio. Habla con claridad y prueba otra vez.")
            hablar(motor, "No entendí. Intenta de nuevo.")
        except sr.RequestError as error:
            print("Error del servicio de reconocimiento:", error)
            hablar(motor, "No puedo acceder al servicio de reconocimiento. Revisa Internet.")
            break
        except KeyboardInterrupt:
            print("\nInterrumpido por el usuario.")
            break

if __name__ == "__main__":
    main()
