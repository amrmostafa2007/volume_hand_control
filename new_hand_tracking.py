import cv2
import mediapipe as mp
import time
import tracking_hand_module as htm
pTime = 0
cTime = 0
cam = cv2.VideoCapture(0)
detector = htm.handDetector()


#hands = mp_hands.Hands()
while True:

    amr, img = cam.read()
    if not amr:
        break
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw = False)
    if len(lmList) != 0 :
        print(lmList[4])
    cTime = time.time()
    fbs = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int (fbs)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 2)
    cv2.imshow("Amr", img)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()

