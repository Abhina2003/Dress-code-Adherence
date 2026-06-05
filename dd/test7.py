import cv2
import numpy as np

# Load pre-trained Haar cascade for person detection
person_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_fullbody.xml')

# Load group image
group_image = cv2.imread('img/stf1.jpg')

# Convert image to grayscale
gray = cv2.cvtColor(group_image, cv2.COLOR_BGR2GRAY)

# Detect people in the image
people = person_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

# Function to determine if a person is wearing a uniform (basic color analysis)
def is_wearing_uniform(person_roi):
    # Perform uniform detection based on specific criteria (e.g., color, pattern)
    # Replace this with your own uniform detection logic
    # For example, check if a significant portion of clothing matches the uniform color
    blue_threshold = 60
    blue_pixels = person_roi[..., 0] > blue_threshold
    uniform_percentage = np.mean(blue_pixels)
    return uniform_percentage > 0.1  # Adjust threshold as needed

# Draw rectangles around detected people and classify if they are wearing a uniform
for (x, y, w, h) in people:
    person_roi = group_image[y:y+h, x:x+w]
    if is_wearing_uniform(person_roi):
        cv2.rectangle(group_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(group_image, 'Uniform', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    else:
        cv2.rectangle(group_image, (x, y), (x+w, y+h), (0, 0, 255), 2)
        cv2.putText(group_image, 'No Uniform', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

# Display the result
cv2.imshow('Uniform Detection', group_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
