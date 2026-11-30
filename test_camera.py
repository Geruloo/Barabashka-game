import cv2
from ultralytics import YOLO

model = YOLO('yolo26n-pose.pt')
cap = cv2.VideoCapture(0)
hands_up=False

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)
    r = model(frame, verbose=False)[0]
    for p, box in zip(r.keypoints.xy, r.boxes.xyxy):
        if 0 < p[9][1] < p[5][1] and 0 < p[10][1] < p[6][1]:
            hands_up=True
        else:
            hands_up=False
    print(hands_up)