import cv2,time
from ultralytics import YOLO

model=YOLO('yolo26n-pose.pt')
cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)
points=[0,0]

def draw_points(frame):
    h,w=frame.shape[:2]
    cv2.line(frame,(w//2,0),(w//2,h),(255,255,255),2)
    cv2.putText(frame,'Player 1: '+str(points[0]),(20,50),cv2.FONT_HERSHEY_SIMPLEX,1.5,(0,255,255),4)
    cv2.putText(frame,'Player 2: '+str(points[1]),(w//2+20,50),cv2.FONT_HERSHEY_SIMPLEX,1.5,(0,255,255),4)

def detect_hands(frame):
    r=model(frame,verbose=False)[0]
    for p in r.keypoints.xy:
        if not(0<p[9][1]<p[5][1] and 0<p[10][1]<p[6][1]):
            return False
    return len(r.boxes)>0

def wait_hands_up():
    start=time.time()
    while time.time()-start<3:
        frame=cv2.flip(cap.read()[1],1)
        if detect_hands(frame):
            text=str(3-int(time.time()-start))
        else:
            text='Keep hands up!'
            start=time.time()
        cv2.putText(frame,text,(40,120),cv2.FONT_HERSHEY_SIMPLEX,2,(0,0,255),6)
        draw_points(frame)
        cv2.imshow('camera',frame)
        if cv2.waitKey(1)==27:
            exit()
