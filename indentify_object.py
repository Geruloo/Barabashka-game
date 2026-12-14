import cv2
import time
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
from ultralytics import YOLO
from wait_for_next_round import cap,draw_points

items=YOLO('barabashka.pt')
hands=vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_buffer=open('hand_landmarker.task','rb').read()),
    num_hands=2,min_hand_detection_confidence=0.1))

def in_hand(frame, x1, y1, x2, y2):
    x, y = (x1 + x2) // 2, (y1 + y2) // 2
    for k in 3, 2, 1.5:
        size = int(k * max(x2 - x1, y2 - y1))
        left, top = max(x - size, 0), max(y - size, 0)
        part = cv2.cvtColor(frame[top:y + size, left:x + size], cv2.COLOR_BGR2RGB)
        h, w = part.shape[:2]
        for hand in hands.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=part)).hand_landmarks:
            for p in hand:
                if x1 < left + p.x * w < x2 and y1 < top + p.y * h < y2:
                    return True
    return False

def item_in_hand():
    frame = cv2.flip(cap.read()[1], 1)
    r = items(frame, imgsz=1280, conf=0.5, verbose=False)[0]
    w = frame.shape[1]
    item = None
    player = None
    for i in range(len(r)):
        x1, y1, x2, y2 = r.boxes.xyxy[i].int().tolist()
        if in_hand(frame, x1, y1, x2, y2):
            frame = r[i].plot()
            item = r.names[int(r.boxes.cls[i])]
            if (x1 + x2) / 2 < w / 2:
                player = 1
            else:
                player = 2
            break
    draw_points(frame)
    cv2.imshow('camera', frame)
    if cv2.waitKey(1) == 27:
        exit()
    return item, player

def wait_item():
    item=None
    player=None
    start=seen=time.time()
    while item is None or time.time()-start<2.3:
        now,side=item_in_hand()
        if now is not None:
            if now!=item or side!=player:
                item=now
                player=side
                start=time.time()
            seen=time.time()
        elif time.time()-seen>0.6:
            item=None
    return item,player
