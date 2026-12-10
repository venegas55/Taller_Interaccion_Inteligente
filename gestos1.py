import cv2
import mediapipe as mp
import pyautogui
import math
import time

# Inicialización de MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

# Tamaño de pantalla
screen_w, screen_h = pyautogui.size()

# Variables para suavizado
prev_x, prev_y = 0, 0
smooth_factor = 5  # entre más alto, más suave
last_click_time = 0

# Configuración de zona de descanso (porcentaje del alto de la cámara)
DESCANSO_Y = 0.75  # debajo del 75% del alto del frame → cursor se congela

# Captura de video
cap = cv2.VideoCapture(0)

print("🖐️ Control de cursor con gestos (ESC para salir)")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Coordenadas de los dedos relevantes
            index_tip = hand_landmarks.landmark[8]
            thumb_tip = hand_landmarks.landmark[4]
            middle_tip = hand_landmarks.landmark[12]

            # Escalado a la resolución de pantalla
            x = int(index_tip.x * screen_w)
            y = int(index_tip.y * screen_h)

            # --- Zona de descanso ---
            if index_tip.y > DESCANSO_Y:
                cv2.putText(frame, "🟡 Zona de descanso activa", (30, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
                continue  # No mueve el cursor ni ejecuta gestos

            # --- Movimiento suavizado ---
            curr_x = prev_x + (x - prev_x) / smooth_factor
            curr_y = prev_y + (y - prev_y) / smooth_factor
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Coordenadas para dibujo en la ventana
            cx, cy = int(index_tip.x * w), int(index_tip.y * h)
            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), -1)

            # Distancias entre dedos
            thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
            middle_x, middle_y = int(middle_tip.x * w), int(middle_tip.y * h)

            dist_thumb_index = math.hypot(cx - thumb_x, cy - thumb_y)
            dist_thumb_middle = math.hypot(middle_x - thumb_x, middle_y - thumb_y)

            # --- Gesto 1: Click (índice + pulgar) ---
            if dist_thumb_index < 40:
                current_time = time.time()
                if current_time - last_click_time > 0.5:
                    pyautogui.click()
                    last_click_time = current_time
                    cv2.putText(frame, "CLICK", (cx, cy - 40),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            # --- Gesto 2: Doble click (medio + pulgar) ---
            if dist_thumb_middle < 40:
                current_time = time.time()
                if current_time - last_click_time > 0.8:
                    pyautogui.doubleClick()
                    last_click_time = current_time
                    cv2.putText(frame, "DOBLE CLICK", (middle_x, middle_y - 40),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    # Dibujar línea de referencia de zona de descanso
    descanso_line_y = int(h * DESCANSO_Y)
    cv2.line(frame, (0, descanso_line_y), (w, descanso_line_y), (0, 255, 255), 2)
    cv2.putText(frame, "Zona de descanso", (10, descanso_line_y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    cv2.imshow("Control de cursor con zona de descanso", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
