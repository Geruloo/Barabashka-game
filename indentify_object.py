import cv2
from ultralytics import YOLO

model = YOLO('barabashka.pt')
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ok, frame = cap.read()
r = model(frame, conf=0.5, verbose=False)[0]

for cls in r.boxes.cls:
    print(r.names[int(cls)])