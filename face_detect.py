# pip install opencv-python
# haarcascade_frontalface_default.xml


import cv2

# Load the face detection classifier
cascade_face = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

#to access webcam
cap = cv2.VideoCapture(0)

while True:
    ret, img = cap.read()
    print(ret)
    
    if not ret:
        print("Failed to capture frame from camera.")
        break

# Convert to grayscale for detection
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect faces
    f = cascade_face.detectMultiScale(g, 1.3, 7)

# Draw rectangles around detected faces
    for (x, y, w, h) in f:
        cv2.rectangle(img, (x,y), (x + w, y + h), (0,255,0), 3)

# Display the result
        cv2.imshow('img', img)

        k = cv2.waitKey(30) & 0xff
        if k == 27:
            break

            cap.release()
            cv2.destroyAllWindows()