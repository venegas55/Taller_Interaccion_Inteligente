"""
Ejercicio 2. Control del cursor y clics mediante gestos.
Tecnologías: OpenCV + MediaPipe + PyAutoGUI.

Gestos:
  Dedo índice extendido       -> mueve el cursor
  Pulgar + índice juntos      -> clic izquierdo
  Pulgar + medio juntos       -> doble clic

Salir: tecla ESC en la ventana de cámara.
SEGURIDAD: PyAutoGUI tiene failsafe; mueve el cursor a una esquina superior
izquierda de la pantalla para activar una excepción de emergencia.
"""
import math
import time

import cv2
import mediapipe as mp
import pyautogui

# Ajustes iniciales: se pueden adaptar a la cámara y al tamaño de pantalla.
UMBRAL_CLIC = 38
UMBRAL_DOBLE_CLIC = 42
INTERVALO_ACCION = 0.8
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.02

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

def distancia(a, b, ancho, alto):
    """Distancia euclidiana entre dos landmarks, en píxeles de la imagen."""
    ax, ay = int(a.x * ancho), int(a.y * alto)
    bx, by = int(b.x * ancho), int(b.y * alto)
    return math.hypot(ax - bx, ay - by)

def main():
    pantalla_w, pantalla_h = pyautogui.size()
    camara = cv2.VideoCapture(0)

    if not camara.isOpened():
        print("No se pudo abrir la cámara. Revisa conexión y permisos.")
        return

    ultimo_evento = 0
    estado = "Muestra una mano"
    print("Control gestual iniciado. Presiona ESC para terminar.")
    print("Permite el control de accesibilidad/automatización si tu sistema lo solicita.")

    try:
        with mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            model_complexity=0,
            min_detection_confidence=0.65,
            min_tracking_confidence=0.60
        ) as manos:
            while True:
                ok, frame = camara.read()
                if not ok:
                    print("No se pudo leer el video de la cámara.")
                    break

                frame = cv2.flip(frame, 1)
                alto, ancho = frame.shape[:2]
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                resultado = manos.process(rgb)
                estado = "Muestra una mano"

                if resultado.multi_hand_landmarks:
                    landmarks = resultado.multi_hand_landmarks[0]
                    mp_drawing.draw_landmarks(
                        frame, landmarks, mp_hands.HAND_CONNECTIONS
                    )

                    indice = landmarks.landmark[8]
                    pulgar = landmarks.landmark[4]
                    medio = landmarks.landmark[12]

                    # Mover el cursor con la punta del índice.
                    x = max(0, min(pantalla_w - 1, int(indice.x * pantalla_w)))
                    y = max(0, min(pantalla_h - 1, int(indice.y * pantalla_h)))
                    pyautogui.moveTo(x, y, duration=0.03)

                    # Distancias entre pulgar e índice / pulgar y medio.
                    d_indice = distancia(pulgar, indice, ancho, alto)
                    d_medio = distancia(pulgar, medio, ancho, alto)
                    ahora = time.time()

                    if d_indice < UMBRAL_CLIC and ahora - ultimo_evento > INTERVALO_ACCION:
                        pyautogui.click()
                        estado = "CLIC"
                        ultimo_evento = ahora
                    elif d_medio < UMBRAL_DOBLE_CLIC and ahora - ultimo_evento > INTERVALO_ACCION:
                        pyautogui.doubleClick()
                        estado = "DOBLE CLIC"
                        ultimo_evento = ahora
                    else:
                        estado = "Mueve indice | pellizco = clic"

                    cv2.circle(
                        frame,
                        (int(indice.x * ancho), int(indice.y * alto)),
                        9, (0, 255, 0), -1
                    )

                cv2.putText(frame, estado, (18, 35),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 240, 40), 2)
                cv2.putText(frame, "ESC: salir", (18, alto - 18),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
                cv2.imshow("Interaccion gestual - control del cursor", frame)

                if cv2.waitKey(1) & 0xFF == 27:
                    break

    except pyautogui.FailSafeException:
        print("Failsafe activado: se detuvo el control del cursor.")
    finally:
        camara.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
