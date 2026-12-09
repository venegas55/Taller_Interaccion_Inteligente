# Taller: Interacción inteligente: control mediante voz y gestos

## Material incluido
- `Presentacion_Taller_Interaccion_Inteligente.pptx`: diapositivas editables.
- `voz.py`: reconocimiento de comandos hablados y respuesta por voz.
- `gestos.py`: seguimiento de la mano y control del cursor/clics.
- `requirements.txt`: bibliotecas y versiones propuestas.
- Este archivo: guía de instalación, ejecución y solución de problemas.

## Requerimientos
- Computadora Windows 10/11, macOS o Linux de 64 bits.
- **Python 3.10 de 64 bits** para mantener compatibilidad con MediaPipe 0.10.15. Python 3.10 terminó su soporte de seguridad el 1 de octubre de 2026; úsalo para este taller por compatibilidad, no para proyectos que requieran una versión con soporte vigente.
- Micrófono y cámara web.
- Conexión a Internet para el reconocimiento de voz con `recognize_google`.
- Permisos del sistema operativo para micrófono, cámara y control de accesibilidad/automatización.
- Editor de código (VS Code, PyCharm o IDLE) y terminal.

## Instalación
Abre una terminal en la carpeta del taller.

### Windows

1. Descarga e instala [Python 3.10.11 para Windows](https://www.python.org/downloads/release/python-31011/).
2. Durante la instalación, selecciona **Add Python to PATH**.
3. Abre PowerShell en la carpeta del repositorio y comprueba qué Python se ejecutará:

```powershell
where.exe python
```

La primera ruta debe corresponder a Python 3.10 (`Python310\python.exe`).

4. Crea y activa el entorno virtual; instala los requerimientos:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

### macOS

Si no tienes instalado Hombrew instalalo:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
Es un manejador de paquetes para poder instalar diversas versiones de python y manejar sus requerimientos.
Aquí está la URL si quieres saver más: https://brew.sh/es/

```bash

brew install python@3.10
python3.10 -m venv .venv
source .venv/bin/activate
brew install portaudio
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```
En macOS concede permisos de Micrófono y Cámara a la terminal o IDE. Para PyAutoGUI, puede ser necesario autorizar Accesibilidad/Screen Recording según la versión de macOS.

### Ubuntu / Debian
```bash
sudo apt update
sudo apt install python3.10-venv portaudio19-dev python3-tk scrot
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```
La disponibilidad de paquetes del sistema puede variar según la versión de la distribución.

## Verificar instalación
```bash
python -c "import speech_recognition, pyaudio, pyttsx3, cv2, mediapipe, pyautogui; print('Bibliotecas listas')"
```

## Ejecutar
Activa el entorno virtual antes de cada ejecución.

```bash
python voz.py
```
Di `ayuda` para escuchar los comandos disponibles.

```bash
python gestos.py
```
Mueve el índice para desplazar el cursor. Junta pulgar e índice para clic; junta pulgar y medio para doble clic. Presiona ESC para cerrar la ventana.

## Cómo funciona cada práctica
### Voz
`SpeechRecognition` captura audio del micrófono y solicita la transcripción al servicio de Google (`recognize_google`, idioma `es-MX`). `pyttsx3` convierte las respuestas del asistente a voz localmente. Los comandos se interpretan mediante condiciones `if/elif`.

### Gestos
OpenCV captura los fotogramas de la webcam. MediaPipe estima 21 puntos de referencia de la mano. PyAutoGUI transforma la posición normalizada del índice en coordenadas de pantalla y ejecuta clics cuando se aproximan los dedos.

## Retos para el taller
1. Añadir dos comandos de voz: por ejemplo, `fecha` y `abrir universidad`.
2. Crear una nueva intención y su respuesta hablada.
3. Ajustar `UMBRAL_CLIC` y `UMBRAL_DOBLE_CLIC` según la cámara.
4. Añadir una acción gestual, como mostrar una etiqueta cuando la mano está abierta.
5. Proponer una alternativa de control por teclado para usuarios que no puedan usar voz o gestos.

## Solución de problemas
- **No se detecta el micrófono:** revisa permisos, selecciona el dispositivo correcto y confirma que PyAudio se instaló.
- **PyAudio falla al instalarse:** en macOS instala PortAudio con `brew install portaudio`; en Linux instala `portaudio19-dev`; en Windows usa una versión de Python compatible y actualiza pip.
- **No hay voz reconocida:** revisa Internet, idioma, ruido ambiental y permisos.
- **No se abre la cámara:** cierra aplicaciones que estén usando la webcam y prueba cambiar `cv2.VideoCapture(0)` por `1`.
- **PyAutoGUI no mueve el cursor:** habilita permisos de Accesibilidad/Automatización en macOS o revisa las restricciones de sesión en Linux.
- **MediaPipe no instala:** confirma que estás usando Python 3.10 de 64 bits y el entorno virtual correcto.

## Privacidad y seguridad
- El reconocimiento de voz de esta práctica envía el audio al servicio externo usado por SpeechRecognition/Google. No utilices conversaciones privadas ni información sensible.
- El procesamiento de la cámara se realiza localmente en este ejemplo; el programa no guarda video.
- El script gestual controla el cursor y genera clics. Prueba primero en un escritorio sin documentos abiertos, mantén ESC disponible y recuerda el failsafe de PyAutoGUI (esquina superior izquierda).
- Estas prácticas son prototipos didácticos, no sistemas de asistencia certificados.

## Distribución sugerida de 90 minutos
- 0–10: contexto de interfaces naturales y multimodales.
- 10–20: conceptos, ejemplos y criterios de diseño.
- 20–40: ejercicio de voz.
- 40–65: ejercicio gestual.
- 65–80: reto de modificación.
- 80–90: demostración y reflexión.
