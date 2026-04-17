import cv2
import requests
from ultralytics import YOLO

# Load trained model
model = YOLO("yolov8n.pt")  # your trained pothole model

# Backend URL
API_URL = "http://localhost:5000/report"

# Open camera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run detection
    results = model(frame)

    hazards = []
    for r in results:
        boxes = r.boxes
        if boxes is not None:
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])

                if conf > 0.5:
                    hazards.append({
                        "x": x1,
                        "y": y1,
                        "confidence": conf
                    })

                    # Draw box
                    cv2.rectangle(frame, (x1, y1), (x2, y2),
                                  (0, 0, 255), 2)

    # Send to backend if hazard detected
    if hazards:
        data = {
            "latitude": 12.9716,
            "longitude": 77.5946,
            "hazards": hazards
        }
        try:
            requests.post(API_URL, json=data)
        except:
            print("Server not reachable")

    cv2.imshow("Hazard Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quitting..")
        break

cap.release()
cv2.destroyAllWindows()
