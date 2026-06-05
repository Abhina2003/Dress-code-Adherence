import cv2
import numpy as np

# Load the pre-trained HOG person detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Load image
image = cv2.imread('img/stf2.jpg')

# Detect people in the image
(rects, _) = hog.detectMultiScale(image, winStride=(4, 4), padding=(8, 8), scale=1.05)

# Define lower and upper bounds for the color of the dress
lower_color = np.array([0, 0, 0])  # Define the lower bound for the color (in BGR format)
upper_color = np.array([50, 50, 50])  # Define the upper bound for the color (in BGR format)

# Convert image to HSV color space
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Threshold the image to get a binary mask for the dress color
mask = cv2.inRange(hsv, lower_color, upper_color)

# Find contours in the mask
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Draw bounding rectangles around the detected dress regions
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

# Draw bounding rectangles around detected people
for (x, y, w, h) in rects:
    cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

# Display the result
cv2.imshow('Dress Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
