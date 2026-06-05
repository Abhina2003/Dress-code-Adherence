import cv2

# Load pre-trained face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Load pre-trained upper body detector
upper_body_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_upperbody.xml')

# Load image
image = cv2.imread('img/stf3.jpg')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect faces
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

j=1
# Draw faces bounding boxes
for (x, y, w, h) in faces:
    mm=cv2.rectangle(image, (x-30, y+30), (x+w+50, y+h+250), (255, 0, 0), 2)

    cv2.imwrite("static/test/m1.jpg", mm)
    image = cv2.imread("static/test/m1.jpg")
                
    gg="d"+str(j)+".jpg"

    y1=y+50
    
    cropped = image[y+30:y+h+250, x-30:x+w+50]
    cv2.imwrite("static/test/"+gg, cropped)
    j+=1

# Detect upper bodies
upper_bodies = upper_body_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3, minSize=(30, 30))

# Draw upper bodies bounding boxes
#for (x, y, w, h) in upper_bodies:
#    cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Show the output image
cv2.imshow("Output", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
