import cv2
import time
import math
import serial

# --- Setup Serial Communication with Arduino ---
arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)  # Wait for Arduino to initialize

# Load face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)

prev_cx = None
prev_time = time.time()
direction = ""
threshold = 10  # Minimum movement threshold
speed = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        cx = x + w // 2

        # Draw bounding box
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(frame, (cx, y + h // 2), 4, (0, 255, 0), -1)

        if prev_cx is not None:
            dx = cx - prev_cx

            if abs(dx) > threshold:
                if dx > 0:
                    direction = "Right"
                    arduino.write(b'R')  # Send command to Arduino
                else:
                    direction = "Left"
                    arduino.write(b'L')

                # Compute speed
                current_time = time.time()
                dt = current_time - prev_time
                if dt > 0:
                    speed = abs(dx) / dt
                prev_time = current_time

        prev_cx = cx

    # Display direction and speed
    cv2.putText(frame, f"Direction: {direction}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv2.putText(frame, f"Speed: {speed:.2f}px/s", (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Face Tracker with Stepper Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
