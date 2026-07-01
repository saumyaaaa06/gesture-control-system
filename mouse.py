import cv2
import mediapipe as mp
import pyautogui
import math
import time

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

hello = cv2.VideoCapture(0)

base_options = python.BaseOptions(
    model_asset_path="hand_landmarker.task"
)

print(base_options)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=2
)
detector = vision.HandLandmarker.create_from_options(options)
print(detector)

clicked = False

if not hello.isOpened():
    print("Camera is not working")
    exit()


prex = 0
prey = 0

smoothing = 5

screenwidth , screenheight = pyautogui.size()
print(screenwidth, screenheight)

while True:
    ret, frame = hello.read()
    height, width, _ = frame.shape
    if not ret:
        break
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format = mp.ImageFormat.SRGB,
        data = rgb_frame
    )
    result = detector.detect(mp_image)
    if result.hand_landmarks:
        hand = result.hand_landmarks[0]
    
        indextip = hand[8]
        screenx = int((1 - indextip.x) * screenwidth)
        screeny = int((1 - indextip.y) * screenheight)

        x = prex + (screenx - prex) / smoothing
        y = prey + (screeny - prey) / smoothing

        x = int(x)
        y = int(y)

        cv2.circle(
        frame,
        (x, y),
        10,
        (0, 255, 0),
        -1
         )
        

        prex = x
        prey = y 
        print(indextip.x, indextip.y)
        print(result)

        pyautogui.moveTo(x, y)

        thumbtip = hand[4]
        distance = math.sqrt(
        (thumbtip.x - indextip.x) ** 2 +
        (thumbtip.y - indextip.y) ** 2
        )
    
        if distance < 0.04:
          if not clicked:
            print("CLICK")
            pyautogui.click()
            clicked = True

        else:
             clicked = False

        print(distance)
       

    cv2.putText(
        frame,
        "GESTURE CONTROL",
        (300, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 255),
        2
    )

    cv2.imshow("Saumya's Camera", frame)

    if cv2.waitKey(1) == 27:
        break

hello.release()
cv2.destroyAllWindows()
