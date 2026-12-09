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

### Descargar el repositorio

1. Abre una terminal.
2. Si no tienes Git instalado, instálalo desde [git-scm.com](https://git-scm.com/downloads).
3. Clona el repositorio:

```bash
git clone https://github.com/venegas55/Taller_Interaccion_Inteligente.git
```

4. Entra al directorio clonado:

```bash
cd Taller_Interaccion_Inteligente
```

Ejecuta los siguientes pasos desde ese directorio. En Windows, usa PowerShell.

### Windows

1. Si al intentar usar Python Windows abre Microsoft Store para instalar **Python Install Manager**, instálalo y sigue las indicaciones. Después, cierra y vuelve a abrir PowerShell. Si ya tienes el administrador, continúa con el paso siguiente.

2. Instala Python 3.10 con el administrador:

```powershell
py install 3.10
```

3. Comprueba que Python 3.10 está instalado:

```powershell
py -3.10 --version
```

4. Crea y activa el entorno virtual; instala los requerimientos:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip setuptools wheel
py -m pip install -r requirements.txt
```

### macOS

1. Si no tienes Homebrew, instálalo desde una terminal:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

2. Instala Python 3.10 y PortAudio:

```bash
brew install python@3.10 portaudio
```

3. Comprueba la ruta de Python 3.10:

```bash
which python3.10
```

4. Crea y activa el entorno virtual; instala los requerimientos:

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

Concede permisos de Micrófono y Cámara a la terminal o IDE. Para PyAutoGUI, puede ser necesario autorizar Accesibilidad/Screen Recording según la versión de macOS.

### Ubuntu / Debian

1. Abre una terminal e instala Python 3.10 y las dependencias del sistema:

```bash
sudo apt update
sudo apt install python3.10 python3.10-venv portaudio19-dev python3-tk scrot
```

2. Comprueba la ruta de Python 3.10:

```bash
which python3.10
```

3. Crea y activa el entorno virtual; instala los requerimientos:

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```
La disponibilidad de Python 3.10 en los repositorios del sistema puede variar según la versión de Ubuntu o Debian.

## Ejecutar
Con el entorno virtual activado, ejecuta cada práctica desde la carpeta del repositorio.

En Windows:

```powershell
py voz.py
py gestos.py
```

En macOS o Linux:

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
