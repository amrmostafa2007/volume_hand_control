import cv2
import time
import numpy as np
import tracking_hand_module as htm
import math
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


wCam, hCam = 640, 480  # wCam = Weidth, hCam = height


cam = cv2.VideoCapture(0)
cam.set(3, wCam)
cam.set(4, hCam)
pTime = 0
detector = htm.handDetector(detectionCon = 0.7)


devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
for device in AudioUtilities.GetAllDevices():
    print(device.FriendlyName)


print(f"Audio output: {device.FriendlyName}")
print(f"- Muted: {bool(volume.GetMute())}")
print(f"- Volume level: {volume.GetMasterVolumeLevel()} dB")
print(f"- Volume range: {volume.GetVolumeRange()[0]} dB - {volume.GetVolumeRange()[1]} dB")
volume.SetMasterVolumeLevel(-20.0, None)
while True:
    amr, img = cam.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw = False)
    if len(lmList) != 0:
        #print(lmList[4], lmList[8])
        x1, y1 = lmList[4][1], lmList[4][2]
        x2, y2 = lmList[8][1], lmList[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2    # c = center
        cv2.circle(img, (x1, y1), 7, (255, 0, 0), cv2.FILLED)
        cv2.circle(img, (x2, y2), 7, (255, 0, 0), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)
        cv2.circle(img, (cx, cy), 7, (255, 0, 0), cv2.FILLED)


        length = math.hypot(x2 - x1, y2 - y1)
        
        minVol, maxVol, _ = volume.GetVolumeRange()
        vol = np.interp(length, [30, 220], [minVol, maxVol])
        volume.SetMasterVolumeLevel(vol, None)
                            
        volBar = np.interp(length, [30, 220], [350, 100])   
        volPer = np.interp(length, [30, 220], [0, 100])  
       
        cv2.rectangle(img, (50, 100), (85, 350), (0, 255, 0), 3)  
        cv2.rectangle(img, (50, int(volBar)), (85, 350), (0, 255, 0), cv2.FILLED)  

   
        cv2.putText(img, f'{int(volPer)} %', (40, 390), cv2.FONT_HERSHEY_COMPLEX,
                    1, (0, 0, 255), 2)
        print(length)
        if length < 30 :
            cv2.circle(img, (cx, cy), 7, (0, 255, 0), cv2.FILLED)


    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, f'FPS : {int(fps)}', (40, 70), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)
    cv2.imshow("amr", img)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break
cam.release()
cv2.destroyAllWindows()

