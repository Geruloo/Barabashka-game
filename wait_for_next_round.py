import cv2, pygame, time
from ultralytics import YOLO

model = YOLO('yolo26n-pose.pt')
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

def detect_hands():
    hands_up=False
    ok,frame = cap.read()
    r = model(frame, verbose=False)[0]
    for p, box in zip(r.keypoints.xy, r.boxes.xyxy):
        if 0 < p[9][1] < p[5][1] and 0 < p[10][1] < p[6][1]:
            hands_up=True
        else:
            hands_up=False
    return hands_up


def wait_hands_up():
    start=time.time()
    while time.time()-start<3:
        if not detect_hands():
            if time.time()-start>0.5:
                print("Keep hands up!")
            start = time.time()
        else:
            sec=3-int(time.time()-start)
            print(sec)

print("program started")
wait_hands_up()
print("Next round")
