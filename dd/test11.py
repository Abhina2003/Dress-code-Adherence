import cv2
import numpy as np

# Load pre-trained Haar Cascade classifier for person detection
#person_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_fullbody.xml')
person_cascade = cv2.CascadeClassifier('haarcascade_fullbody.xml')

# Load pre-trained YOLO model for person detection
net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
classes = []
with open("coco.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]
layer_names = net.getLayerNames()
output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]

# Function to detect persons using Haar Cascade classifier
def detect_persons_haar(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    persons = person_cascade.detectMultiScale(gray, 1.1, 4)
    for (x, y, w, h) in persons:
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    return img

# Function to detect persons using YOLO
def detect_persons_yolo(img):
    height, width, channels = img.shape
    blob = cv2.dnn.blobFromImage(img, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(output_layers)

    class_ids = []
    confidences = []
    boxes = []

    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > 0.5 and class_id == 0:  # Class ID 0 corresponds to person in COCO dataset
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)

    for i in range(len(boxes)):
        if i in indexes:
            x, y, w, h = boxes[i]
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

    return img

# Read image
image_path = 'img/dc1.jpg'
img = cv2.imread(image_path)

# Perform person detection using Haar Cascade classifier
detected_img_haar = detect_persons_haar(img.copy())

# Perform person detection using YOLO
detected_img_yolo = detect_persons_yolo(img.copy())

# Display results
cv2.imshow('Person Detection Haar Cascade', detected_img_haar)
cv2.imshow('Person Detection YOLO', detected_img_yolo)
cv2.waitKey(0)
cv2.destroyAllWindows()
