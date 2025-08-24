import cv2
import mediapipe as mp
import time
cam = cv2.VideoCapture(0)
class handDetector():
    def __init__(self, mode = False, maxHands = 2, detectionCon = 0.5, trackCon = 0.5):
        self.mode = mode
        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon
        # static_image_mode = False,
        # max_num_hands = 2,
        # min_detection_confidence = 0.5,
        # min_tracking_confidence = 0.5
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
    static_image_mode=self.mode,
    max_num_hands=self.maxHands,
    min_detection_confidence=self.detectionCon,
    min_tracking_confidence=self.trackCon
)

        self.mp_draw = mp.solutions.drawing_utils
    def findHands(self, img, draw = True):



# pTime = 0
# cTime = 0

# while True:
#     amr, img = cam.read()
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.result = self.hands.process(imgRGB)
        #print(result.multi_hand_landmarks)
        if self.result.multi_hand_landmarks:
            for handlms in self.result.multi_hand_landmarks:
               if draw:

                 self.mp_draw.draw_landmarks(img, handlms, self.mp_hands.HAND_CONNECTIONS)
        return img
    def findPosition(self, img, handNo = 0, draw = True):
        lmList = []
        if self.result and self.result.multi_hand_landmarks:
            myHand = self.result.multi_hand_landmarks[handNo]
            
        



            for id, landmark in enumerate(myHand.landmark):
                #print(id, landmark)
                height,width, channels = img.shape
                channels_x , channels_y = int(landmark.x*width), int(landmark.y*height) 
                #print(id, channels_x, channels_y)
                lmList.append([id, channels_x, channels_y])
                if draw:
                    #if id == 4:
                    cv2.circle(img, (channels_x, channels_y), 7, (255, 0, 255), cv2.FILLED)

        return lmList


            





    # cTime = time.time()
    # fbs = 1 / (cTime - pTime)
    # pTime = cTime
    # cv2.putText(img, str(int (fbs)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 2)
    # cv2.imshow("Amr", img)
    # if cv2.waitKey(1) & 0xff == ord("q"):
    #     break

def main():
    detector = handDetector()
    pTime = 0
    cTime = 0
    
    #hands = mp_hands.Hands()
    while True:

        amr, img = cam.read()
        if not amr:
            break
        img = detector.findHands(img)
        lmList = detector.findPosition(img)
        if len(lmList) != 0 :
            print(lmList[4])
        cTime = time.time()
        fbs = 1 / (cTime - pTime)
        pTime = cTime
        cv2.putText(img, str(int (fbs)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 2)
        cv2.imshow("Amr", img)
        if cv2.waitKey(1) & 0xff == ord("q"):
            break





if __name__ == "__main__":
    main()
cam.release()
cv2.destroyAllWindows()