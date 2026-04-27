import cv2
import dlib
import numpy as np
from flask import session
from scipy.ndimage import zoom
from tensorflow.keras.models import load_model
from scipy.spatial import distance
from imutils import face_utils
import imutils
from base.services.ai_db import save_emotion, save_drowsiness
import time

import sys

emp_id = int(sys.argv[1])
dept_id = int(sys.argv[2])
camera_id = int(sys.argv[3])

print("EMP:", emp_id, "DEPT:", dept_id, "CAM:", camera_id)
#
# prev_emotion = "None"
# prev_drowsy = "None"

prev_emotion = None
prev_drowsy = None

emotion_last_saved_time = 0
drowsy_last_saved_time = 0

COOLDOWN = 10  # seconds
# ---------------- CONFIG ----------------
shape_x, shape_y = 48, 48

# Load emotion model
#model = load_model("D:/CompanyProject/AI_26/services/models/video.h5")
model = load_model("D:/ProjectWorkspace_Final/employeeproductivitymonitoringsystem/base/services/models/video.h5")
# D:\ProjectWorkspace_Final\employeeproductivitymonitoringsystem\base\services\models\video.h5

# Load detectors
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("D:/ProjectWorkspace_Final/employeeproductivitymonitoringsystem/base/services/models/face_landmarks.dat")
predict = dlib.shape_predictor("D:/ProjectWorkspace_Final/employeeproductivitymonitoringsystem/base/services/models/shape_predictor_68_face_landmarks.dat")

# Emotion labels
emotion_labels = ["Angry", "Disgust", "Fear", "Happy", "Sad", "Surprise", "Neutral"]

# Drowsiness config
thresh = 0.25
frame_check = 20
flag = 0

# Eye landmark indexes
(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_68_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_68_IDXS["right_eye"]

# EAR function
def eye_aspect_ratio(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

#last_emotion_time = time.time()
#last_drowsy_time = time.time()

# Start webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Cannot open webcam")
    exit()

print("Press 'q' to exit...")

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = imutils.resize(frame, width=450)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = detector(gray)

    for face in faces:
        x, y, w, h = face.left(), face.top(), face.width(), face.height()

        # ---------------- EMOTION DETECTION ----------------
        face_img = gray[y:y + h, x:x + w]

        try:
            face_img = zoom(face_img, (shape_x / face_img.shape[0],
                                      shape_y / face_img.shape[1]))
        except:
            continue

        face_img = face_img.astype("float32")
        face_img /= face_img.max()
        face_img = np.reshape(face_img, (1, 48, 48, 1))

        preds = model.predict(face_img, verbose=0)
        emotion_index = np.argmax(preds)
        emotion = emotion_labels[emotion_index]

        # if current_time - last_emotion_time > 5:  # save every 5 sec
        #     save_emotion(emp_id,camera_id, dept_id, emotion)
        #     last_emotion_time = current_time
        current_time = time.time()

        if emotion != prev_emotion and (current_time - emotion_last_saved_time > COOLDOWN):
            save_emotion(emp_id, camera_id, dept_id, emotion)
            prev_emotion = emotion
            emotion_last_saved_time = current_time

        # ---------------- DROWSINESS DETECTION ----------------
        shape = predict(gray, face)
        shape = face_utils.shape_to_np(shape)

        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]

        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)
        ear = (leftEAR + rightEAR) / 2.0

        # Draw eye contours
        leftEyeHull = cv2.convexHull(leftEye)
        rightEyeHull = cv2.convexHull(rightEye)
        cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)

        # Drowsiness logic
        if ear < thresh:
            flag += 1
            print(flag)
            if flag >= frame_check:
                status = "Drowsy"
                current_time = time.time()

                if status != prev_drowsy:
                    save_drowsiness(emp_id, camera_id, dept_id, status, ear)
                    prev_drowsy = status

                # if current_time - last_drowsy_time > 5:
                #     save_drowsiness(emp_id, camera_id, dept_id, status)
                #     last_drowsy_time = current_time
                cv2.putText(frame, "******** DROWSY ALERT! ********", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                cv2.putText(frame, "******** DROWSY ALERT! ********", (10, 325),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                status = "Normal"

                if prev_drowsy != "Normal":
                    save_drowsiness(emp_id, camera_id, dept_id, status, ear)
                    prev_drowsy = "Normal"
                    drowsy_last_saved_time = time.time()
            # if current_time - last_drowsy_time > 5:
            #     save_drowsiness(emp_id,camera_id, dept_id, status)
            #     last_drowsy_time = current_time

        # ---------------- DRAW OUTPUT ----------------
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.putText(frame, f"{emotion}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"EAR: {ear:.2f}", (x, y + h + 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)

    cv2.imshow("Emotion + Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ---------------- CLEANUP ----------------
cap.release()
cv2.destroyAllWindows()