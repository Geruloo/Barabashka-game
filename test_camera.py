import cv2
from ultralytics import YOLO

model = YOLO('yolo26n-pose.pt')
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    r = model(frame, verbose=False)[0]
    img = r.plot()

    if r.keypoints is not None:
        for p in r.keypoints.xy:
            nose = p[0]
            left_hand = p[9]
            right_hand = p[10]
            left_shoulder = p[5]
            right_shoulder = p[6]

            left_up = left_hand[1] > 0 and left_hand[1] < left_shoulder[1]
            right_up = right_hand[1] > 0 and right_hand[1] < right_shoulder[1]

            if left_up and right_up:
                text = 'HANDS UP'
                color = (0, 255, 0)
            else:
                text = 'HANDS DOWN'
                color = (0, 0, 255)

            x = int(nose[0]) - 60
            y = int(nose[1]) - 80
            cv2.putText(img, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow('camera', img)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
