import cv2

# Load pre-trained Haar cascade for person detection
person_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_fullbody.xml')

# Load image
image = cv2.imread('img/stf2.jpg')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect people in the image
people = person_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

# Function to determine if a person is wearing a uniform (basic color analysis)
def is_wearing_uniform(person_roi):
    # Example: Check if person's clothing is predominantly a certain color
    # You can replace this with more sophisticated uniform detection criteria
    # based on the specific characteristics of the uniform you're trying to detect
    # For example, matching specific patterns or logos
    # Here, we'll just check if there's a significant amount of blue color
    blue_threshold = 100
    blue_pixels = person_roi[..., 0] > blue_threshold
    uniform_percentage = np.mean(blue_pixels)
    return uniform_percentage > 0.3  # Adjust threshold as needed

# Draw rectangles around detected people and classify if they are wearing a uniform
for (x, y, w, h) in people:
    person_roi = image[y:y+h, x:x+w]
    if is_wearing_uniform(person_roi):
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(image, 'Uniform', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    else:
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 0, 255), 2)
        cv2.putText(image, 'No Uniform', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

# Display the result
cv2.imshow('Uniform Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
