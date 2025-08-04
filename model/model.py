from ultralytics import YOLO
import cv2

# Load your trained model (make sure best.pt is in the same folder or provide the correct path)
model = YOLO("D:/houseware/model/best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Predict using YOLO
    results = model.predict(source=frame, conf=0.5, save=False, show=False)
    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]
            print("Detected:", cls_name)

    # Draw boxes
    annotated_frame = results[0].plot()

    # Show the frame
    cv2.imshow("YOLO Detection", annotated_frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
