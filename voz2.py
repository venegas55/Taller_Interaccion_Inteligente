import pyttsx3

motor = pyttsx3.init()

# Configurar velocidad y volumen
motor.setProperty("rate", 170)      # velocidad (default ≈ 200)
motor.setProperty("volume", 0.9)    # volumen (0.0 a 1.0)

# Cambiar la voz (masculina o femenina, depende del sistema)
voces = motor.getProperty("voices")
motor.setProperty("voice", voces[1].id)   # prueba con 0 o 1

motor.say("Hola, soy tu asistente de voz en Python.")
motor.runAndWait()
