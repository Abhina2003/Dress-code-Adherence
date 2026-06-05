import cv2

# Load the pre-trained HOG person detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Load image
image = cv2.imread('img/d2.jpg')

# Detect people in the image
(rects, _) = hog.detectMultiScale(image, winStride=(4, 4), padding=(8, 8), scale=1.05)

# Draw bounding rectangles around detected people, excluding the upper region
for (x, y, w, h) in rects:
    # Exclude the upper 1/3 of the bounding box
    headless_h = int(h * 2 / 3)
    cv2.rectangle(image, (x, y + headless_h), (x + w, y + h), (255, 0, 0), 2)

# Display the result
cv2.imshow('Person Detection without Head', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
