import cv2
import mediapipe as mp
import numpy as np
import pandas as pd
import os

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(static_image_mode=False, max_num_faces=1, refine_landmarks=True,
                             min_detection_confidence=0.5, min_tracking_confidence=0.5)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [263, 387, 385, 362, 380, 373]

def eye_aspect_ratio(landmarks, idxs, w, h):
    pts = [(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in idxs]
    A = np.linalg.norm(np.array(pts[1]) - np.array(pts[5]))
    B = np.linalg.norm(np.array(pts[2]) - np.array(pts[4]))
    C = np.linalg.norm(np.array(pts[0]) - np.array(pts[3]))
    return (A + B) / (2.0 * C + 1e-6)

def analyze_blinks(video_path, threshold=0.2, min_frames=2):
    
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    blink_counter, frame_counter = 0, 0
    ear_values = []
    blink_timestamps = []
    blink_events = []
    #frame_index = 0
    
    last_timestamp_sec = 0.0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        #frame_index += 1

        current_time = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
        last_timestamp_sec = current_time

        h, w = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:
            #print("Prepoznato lice u kadru")
            lm = results.multi_face_landmarks[0].landmark
            ear_l = eye_aspect_ratio(lm, LEFT_EYE, w, h)
            ear_r = eye_aspect_ratio(lm, RIGHT_EYE, w, h)
            ear = (ear_l + ear_r) / 2.0
            ear_values.append(ear)

            if ear < threshold:
                frame_counter += 1
            else:
                if frame_counter >= min_frames:
                    blink_counter += 1
                    timestamp_sec = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
                    confidence = min(1.0, frame_counter / (min_frames * 2))
                    blink_events.append({
                        "timestamp_s": round(timestamp_sec, 3),
                        "confidence": round(confidence, 2)
                    })
                frame_counter = 0

    cap.release()
    #trajanje = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)    
    #blink_rate = blink_counter / (trajanje / 60)

    if blink_events:
        df = pd.DataFrame(blink_events)
        os.makedirs("results", exist_ok=True)

        csv_path = os.path.join(
        "results",
        os.path.basename(video_path).replace(".avi", "_blinks.csv")
        )

        df.to_csv(csv_path, index=False)

        print(f"Detektirano {len(df)} treptaja")
        print(f"Trajanje videa: {round(last_timestamp_sec, 2)} sekundi")
        print(f"CSV spremljen: {csv_path}")
    else:
        print("Nije detektiran nijedan treptaj")

    return {
    "video": os.path.basename(video_path),
    "blinkovi": blink_counter,
    "trajanje_s": round(last_timestamp_sec, 2)
}