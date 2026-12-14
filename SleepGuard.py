
import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import time
import random
import threading
import logging
from datetime import datetime

# ==========================================
# SLEEPGUARD AI - CONFIGURATION
# ==========================================

APP_NAME = "SLEEPGUARD AI"

EAR_THRESHOLD = 0.21
SLEEP_SECONDS = 2.0
ALERT_COOLDOWN = 12.0

CAMERA_INDEX = 0
WINDOW_NAME = "SleepGuard AI | Wake Up!"

FUNNY_ALERTS = [
    "BRO! WAKE UP! You are not getting paid to sleep!",
    "Should I call your manager?",
    "Your salary is working harder than you!",
    "Wake up! Your promotion is sleeping too!",
    "Warning! Your manager might be watching!",
    "Hello! This is an office, not a bedroom!",
    "Stop sleeping! Your career is waiting!",
    "Bro! Even your computer is working harder!",
    "Wake up before your salary gets cut!",
    "Your attendance is awake. Why aren't you?"
]

# ==========================================
# LOGGING
# ==========================================

logging.basicConfig(
    filename="alerts.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# ==========================================
# MEDIAPIPE FACE MESH
# ==========================================

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Eye landmark coordinates
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]


# ==========================================
# EYE ASPECT RATIO
# ==========================================

def calculate_ear(landmarks, eye_indices, width, height):

    points = []

    for index in eye_indices:
        landmark = landmarks[index]

        points.append([
            landmark.x * width,
            landmark.y * height
        ])

    points = np.array(points)

    vertical_1 = np.linalg.norm(points[1] - points[5])
    vertical_2 = np.linalg.norm(points[2] - points[4])

    horizontal = np.linalg.norm(points[0] - points[3])

    if horizontal == 0:
        return 0.0

    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)

    return ear


# ==========================================
# VOICE ALERT
# ==========================================

def speak(message):

    try:
        engine = pyttsx3.init()

        engine.setProperty("rate", 175)
        engine.setProperty("volume", 1.0)

        engine.say(message)
        engine.runAndWait()
        engine.stop()

    except Exception as error:
        print("Voice error:", error)


# ==========================================
# APPLICATION
# ==========================================

def main():

    print("=" * 45)
    print("       SLEEPGUARD AI STARTED")
    print("=" * 45)

    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        print("ERROR: Camera not found!")
        return

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    closed_start = None
    last_alert = 0

    total_alerts = 0
    total_sleep_time = 0
    session_start = time.time()

    status = "MONITORING"
    ear_value = 0.0

    print("Camera connected.")
    print("Press Q to quit.")
    print("Press SPACE to pause/resume.")

    paused = False

    try:

        while True:

            if not paused:

                success, frame = camera.read()

                if not success:
                    print("Camera frame unavailable.")
                    break

                frame = cv2.flip(frame, 1)

                height, width, _ = frame.shape

                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                results = face_mesh.process(rgb)

                face_detected = False

                if results.multi_face_landmarks:

                    face_detected = True

                    landmarks = results.multi_face_landmarks[0].landmark

                    left_ear = calculate_ear(
                        landmarks,
                        LEFT_EYE,
                        width,
                        height
                    )

                    right_ear = calculate_ear(
                        landmarks,
                        RIGHT_EYE,
                        width,
                        height
                    )

                    ear_value = (left_ear + right_ear) / 2.0

                    # Draw eye points
                    for index in LEFT_EYE + RIGHT_EYE:

                        point = landmarks[index]

                        x = int(point.x * width)
                        y = int(point.y * height)

                        cv2.circle(
                            frame,
                            (x, y),
                            2,
                            (0, 255, 255),
                            -1
                        )

                    # Check closed eyes
                    if ear_value < EAR_THRESHOLD:

                        if closed_start is None:
                            closed_start = time.time()

                        closed_duration = time.time() - closed_start

                        if closed_duration >= SLEEP_SECONDS:

                            status = "WAKE UP!"

                            total_sleep_time += 1 / 30

                            current_time = time.time()

                            if current_time - last_alert >= ALERT_COOLDOWN:

                                message = random.choice(FUNNY_ALERTS)

                                print("\n[ALERT]", message)

                                logging.info(message)

                                last_alert = current_time
                                total_alerts += 1

                                # Speak without blocking camera processing
                                threading.Thread(
                                    target=speak,
                                    args=(message,),
                                    daemon=True
                                ).start()

                    else:

                        closed_start = None
                        status = "ACTIVE"

                else:

                    closed_start = None
                    status = "NO FACE DETECTED"

                # ==================================
                # DASHBOARD OVERLAY
                # ==================================

                cv2.rectangle(
                    frame,
                    (0, 0),
                    (width, 125),
                    (25, 25, 25),
                    -1
                )

                color = (
                    (0, 0, 255)
                    if status == "WAKE UP!"
                    else (0, 255, 0)
                )

                cv2.putText(
                    frame,
                    APP_NAME,
                    (25, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (255, 255, 255),
                    2
                )

                cv2.putText(
                    frame,
                    "STATUS: " + status,
                    (25, 85),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    color,
                    2
                )

                cv2.putText(
                    frame,
                    f"EAR: {ear_value:.3f}",
                    (width - 220, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2
                )

                cv2.putText(
                    frame,
                    f"Alerts: {total_alerts}",
                    (width - 220, 85),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

                # Sleep duration warning
                if closed_start is not None:

                    duration = time.time() - closed_start

                    if duration > 0.5:

                        cv2.putText(
                            frame,
                            f"Eyes closed: {duration:.1f}s",
                            (25, height - 35),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            (0, 165, 255),
                            2
                        )

                cv2.putText(
                    frame,
                    "Q: Quit | SPACE: Pause/Resume",
                    (width - 420, height - 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (255, 255, 255),
                    1
                )

                cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            elif key == ord(" "):
                paused = not paused

                if paused:
                    closed_start = None
                    print("Monitoring paused.")
                else:
                    print("Monitoring resumed.")

    except KeyboardInterrupt:

        print("Application interrupted.")

    finally:

        camera.release()
        face_mesh.close()
        cv2.destroyAllWindows()

        session_duration = time.time() - session_start

        print("\n" + "=" * 40)
        print("       SLEEPGUARD SESSION REPORT")
        print("=" * 40)

        print(f"Session duration: {session_duration / 60:.1f} minutes")
        print(f"Total alerts: {total_alerts}")
        print(f"Estimated sleep detection: {total_sleep_time:.1f} seconds")

        print("Session ended.")

if __name__ == "__main__":
    main()
