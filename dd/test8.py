import cv2
import numpy as np

# Load original image and mask
original_image = cv2.imread("static/test/og.jpg")
mask = cv2.imread("static/test/mg.jpg", cv2.IMREAD_GRAYSCALE)

# Apply mask to original image
masked_image = cv2.bitwise_and(original_image, original_image, mask=mask)

# Convert to grayscale for rectangle detection
gray_original = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
gray_masked = cv2.cvtColor(masked_image, cv2.COLOR_BGR2GRAY)

# Detect contours in both images
contours_original, _ = cv2.findContours(gray_original, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
contours_masked, _ = cv2.findContours(gray_masked, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Find bounding rectangles
original_rectangles = [cv2.boundingRect(cnt) for cnt in contours_original]
masked_rectangles = [cv2.boundingRect(cnt) for cnt in contours_masked]

# Compare rectangles to find unmasked rectangle
unmasked_rectangle = None
for masked_rect in masked_rectangles:
    if masked_rect not in original_rectangles:
        unmasked_rectangle = masked_rect
        break

# Draw rectangles on original and masked images
for rect in original_rectangles:
    x, y, w, h = rect
    cv2.rectangle(original_image, (x, y), (x+w, y+h), (0, 255, 0), 2)

for rect in masked_rectangles:
    x, y, w, h = rect
    cv2.rectangle(masked_image, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Draw unmasked rectangle on original image
if unmasked_rectangle is not None:
    x, y, w, h = unmasked_rectangle
    cv2.rectangle(original_image, (x, y), (x+w, y+h), (0, 0, 255), 2)

# Display images
cv2.imshow("Original Image", original_image)
cv2.imshow("Masked Image", masked_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
