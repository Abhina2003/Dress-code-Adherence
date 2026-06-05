import cv2

# Load pre-trained person detection model
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Load group image
image = cv2.imread("img/stf1.jpg")

# Detect persons in the image
(rects, _) = hog.detectMultiScale(image, winStride=(4, 4), padding=(8, 8), scale=1.05)

# Iterate over detected persons
for (x, y, w, h) in rects:
    person_roi = image[y:y+h, x:x+w]  # Region of Interest (ROI) for the person

    # Your code for uniform detection here
    # You can use another pre-trained model or train your own model for uniform detection

    # Example: checking if the person has a uniform based on color (just a placeholder)
    # Here, we assume uniform if the average color in the ROI is blue
    avg_color = cv2.mean(person_roi)
    if avg_color[0] > 100:  # Blue color threshold
        print("Person wearing uniform detected!")
    else:
        print("Person not wearing uniform detected.")

    # Draw rectangle around the person
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

# Display result
cv2.imshow("Persons Detected", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
