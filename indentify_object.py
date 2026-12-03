import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from ultralytics import YOLO

items = YOLO('barabashka.pt')
hands = vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=open('hand_landmarker.task', 'rb').read()),
    num_hands=2, min_hand_detection_confidence=0.1))

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

def in_hand(frame, x1, y1, x2, y2):
    size = 3 * max(x2 - x1, y2 - y1)
    left = max((x1 + x2) // 2 - size, 0)
    top = max((y1 + y2) // 2 - size, 0)
    part = frame[top:(y1 + y2) // 2 + size, left:(x1 + x2) // 2 + size]
    part = cv2.cvtColor(part, cv2.COLOR_BGR2RGB)
    h, w = part.shape[:2]
    for hand in hands.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=part)).hand_landmarks:
        for p in hand:
            if x1 < left + p.x * w < x2 and y1 < top + p.y * h < y2:
                return True
    return False

def item_in_hand():
    ok, frame = cap.read()
    frame = cv2.flip(frame, 1)

    r = items(frame, imgsz=1280, conf=0.5, verbose=False)[0]
    for i in range(len(r)):
        if in_hand(frame, *r.boxes.xyxy[i].int().tolist()):
            cv2.imshow('camera', r[i].plot())
            return r.names[int(r.boxes.cls[i])]
    cv2.imshow('camera', frame)
    return None

while True:
    object = item_in_hand()
    if object is not None:
        print(object)
    if cv2.waitKey(1) == 27:
        break