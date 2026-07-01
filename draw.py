import cv2
import mediapipe as mp
import math
import time

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

hello = cv2.VideoCapture(0)

base_options = python.BaseOptions(
    model_asset_path="hand_landmarker.task"
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=2
)
detector = vision.HandLandmarker.create_from_options(options)

if not hello.isOpened():
    print("Camera is not working")
    exit()

canvas = None


prex = None
prey = None

drawing = False

smoothing = 5

brushcolor = (255, 0, 0)

while True:
    ret, frame = hello.read()

    if not ret:
        break
    
    frame = cv2.flip(frame,1)
    height, width, _ = frame.shape

    cv2.rectangle(
        frame,
        (0,0),
        (width,80),
        (220,220,220),
        -1
    )

    cv2.circle(
        frame,
        (50,40),
        20,
        (255, 0, 0),
        -1
    )
   
    cv2.circle(
        frame,
        (120,40),
        20,
        (0, 255, 0),
        -1
    )

    cv2.circle(
        frame,
        (190,40),
        20,
        (0, 0, 255),
        -1
    )

    cv2.circle(
        frame,
        (260,40),
        20,
        (0, 0, 0),
        -1
    )
    

    if canvas is None:
       canvas = frame*0



    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format = mp.ImageFormat.SRGB,
        data = rgb_frame
    )
    result = detector.detect(mp_image)
    if result.hand_landmarks:
        hand = result.hand_landmarks[0]
    
        indextip = hand[8]
        x = int(indextip.x * width)
        y = int(indextip.y * height)

        x = int(x)
        y = int(y)

        if y < 80:

            if 30 < x < 70:
                brushcolor = (255, 0, 0)

            elif 100 < x < 140:
                brushcolor = (0 , 255 , 0)

            elif 170 < x < 210:
                brushcolor = (0 , 0, 255)

            elif 240 < x < 280:
                brushcolor = (0, 0 , 0)

        if brushcolor == (255,0,0):
           cv2.circle(frame, (50,40), 24, (255,255,255), 3)

        elif brushcolor == (0,255,0):
           cv2.circle(frame, (120,40), 24, (255,255,255), 3)

        elif brushcolor == (0,0,255):
           cv2.circle(frame, (190,40), 24, (255,255,255), 3)

        elif brushcolor == (0,0,0):
           cv2.circle(frame, (260,40), 24, (255,255,255), 3)

        cv2.circle(
        frame,
        (x, y),
        10,
        (0, 255, 0),
        -1
         )
        
        thumbtip = hand[4]
        distance = math.sqrt(
        (thumbtip.x - indextip.x) ** 2 +
        (thumbtip.y - indextip.y) ** 2
        )
    
        if distance < 0.04 and y > 80:
          if not drawing:
            drawing = True
            print("DRAW")
            prex = x
            prey = y

          cv2.line(
            canvas,
            (prex, prey),
            (x, y),
            brushcolor,
            5
          )

          prex = x
          prey = y


        else:
             drawing = False

    cv2.rectangle(
    frame,
    (330, 20),
    (380, 70),
    brushcolor,
    -1
    )
   
    cv2.putText(
        frame,
        "CURRENT",
        (300, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 255),
        1
    )

    cv2.putText(
        frame,
        "COLOR",
        (300, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 255),
        1
    )
    

    output = cv2.add(frame, canvas)
    cv2.imshow("Saumya's Virtual Drawing App", output)

    if cv2.waitKey(1) == 27:
        break

hello.release()
cv2.destroyAllWindows()
