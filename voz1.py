import pyttsx3

# Inicializar el motor de voz
motor = pyttsx3.init()

# Texto que quieres decir
texto = "Hola Viviana, este es tu primer programa con voz en Python."

# Hacer que hable
motor.say(texto)

# Esperar a que termine de hablar
motor.runAndWait()
