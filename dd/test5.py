import cv2
import numpy as np

# Load input image and pattern image
input_image = cv2.imread('group_image.jpg')
pattern_image = cv2.imread('uniform_pattern.jpg')

# Convert both images to grayscale
input_gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
pattern_gray = cv2.cvtColor(pattern_image, cv2.COLOR_BGR2GRAY)

# Perform template matching
result = cv2.matchTemplate(input_gray, pattern_gray, cv2.TM_CCOEFF_NORMED)

# Set a threshold for matching
threshold = 0.8
locations = np.where(result >= threshold)

# Draw rectangles around matches
for pt in zip(*locations[::-1]):
    cv2.rectangle(input_image, pt, (pt[0] + pattern_image.shape[1], pt[1] + pattern_image.shape[0]), (0, 255, 0), 2)

# Display the result
cv2.imshow('Uniform Pattern Detection', input_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
