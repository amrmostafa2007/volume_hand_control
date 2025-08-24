import cv2
import mediapipe as mp
import time

cam = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
pTime = 0
cTime = 0
hands = mp_hands.Hands()
while True:
    amr, img = cam.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(imgRGB)
    print(result.multi_hand_landmarks)
    if result.multi_hand_landmarks:
        for handlms in result.multi_hand_landmarks:
            for id, landmark in enumerate(handlms.landmark):
                #print(id, landmark)
                height,width, channels = img.shape
                channels_x , channels_y = int(landmark.x*width), int(landmark.y*height) 
                print(channels_x, channels_y)
                #if id == 4:
                cv2.circle(img, (channels_x, channels_y), 7, (255, 0, 255), cv2.FILLED)
            mp_draw.draw_landmarks(img, handlms, mp_hands.HAND_CONNECTIONS)
    cTime = time.time()
    fbs = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int (fbs)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 2)
    cv2.imshow("Amr", img)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break
cam.release()
cv2.destroyAllWindows()