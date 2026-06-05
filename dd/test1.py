import cv2
import numpy as np

# Load image
image = cv2.imread('img/dc1.jpg')

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Gaussian blur
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Define lower and upper bounds for the color of the uniform
#lower_color = np.array([0, 0, 0])  # Define the lower bound for the color (in BGR format)
#upper_color = np.array([50, 50, 50])  # Define the upper bound for the color (in BGR format)

lower_color = np.array([90, 50, 50])  # Example lower bound for blue color
upper_color = np.array([130, 255, 255])  # Example upper bound for blue color


# Threshold the image to get a binary mask
mask = cv2.inRange(image, lower_color, upper_color)

# Find contours in the mask
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Draw bounding boxes around the detected contours
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

# Display the result
cv2.imshow('Uniform Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
