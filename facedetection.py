import cv2
import sys, numpy as np, os

datasets = "Shriyans"
path = "C:/Users/shryv/Documents/Shriyans JetLearn/opencv"
subdata = "faces"
path = os.path.join(datasets, subdata)
if not os.path.isdir(path):
    os.mkdir(path)
w, h = 200, 200

facecascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")  
cam = cv2.VideoCapture(0)
count = 0
while cam.isOpened():
    ret, frame = cam.read()
    if ret == True:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = facecascade.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            count += 1
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            face = gray[y:y+h, x:x+w]
            face_resize = cv2.resize(face, (w, h))
            cv2.imwrite("%s/%s.png" % (path, count), face_resize)
        cv2.imshow("Face", frame)
        key = cv2.waitKey(0)
        if key == 27 or count >= 100:
            break
    