import cv2
import numpy as np

# Load image
image = cv2.imread('static/test/c2.jpg')

# Convert image to HSV color space
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Define lower and upper bounds for the uniform color in HSV
#lower_color = np.array([0, 100, 100])  # Example lower bound for blue color
#upper_color = np.array([20, 255, 255])  # Example upper bound for blue color

lower_color = np.array([90, 50, 50])  # Example lower bound for blue color
upper_color = np.array([130, 255, 255])  # Example upper bound for blue color


# Threshold the HSV image to get only uniform color
mask = cv2.inRange(hsv, lower_color, upper_color)

# Count non-zero pixels in the mask
pixel_count = cv2.countNonZero(mask)

# Determine if a significant portion of the image contains the uniform color
threshold_percentage = 0.11  #0.05 Adjust as needed
total_pixels = image.shape[0] * image.shape[1]  # Total number of pixels in the image
uniform_percentage = pixel_count / total_pixels

print(uniform_percentage)
print(threshold_percentage)

# Check if the uniform percentage exceeds the threshold
if uniform_percentage > threshold_percentage:
    print("Staff are wearing a uniform.")
else:
    print("Staff are not wearing a uniform.")

#cv2.imwrite("static/test/og.jpg", image)
#cv2.imwrite("static/test/mg.jpg", mask)
# Display the original image and mask (for visualization)
cv2.imshow('Original Image', image)
cv2.imshow('Uniform Mask', mask)



cv2.waitKey(0)
cv2.destroyAllWindows()
