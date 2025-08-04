from ultralytics import YOLO
import cv2
from pathplanner import a_star
from robot_simulator import GridSim

# Load YOLO model
model = YOLO("D:/houseware/model/best.pt")

# Define grid (0=free, 1=obstacle, 2=object)
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
]

start = (3, 0)  # Robot start position

# Map object classes to grid positions
class_to_grid = {
    "bottle": (2, 2),
    "pen": (2, 1),
    "fork": (1, 4),
    "clock": (0, 0),
    "cup": (2, 3),
    "spoon": (0, 4),
    "teapot": (3, 2),
    "oven": (0, 3),
    "microwave": (1, 0),
    "phone": (3, 4),
    "remote-control": (2, 0),
    "key": (1, 2),
    "knife": (0, 2),
    "kettle": (3, 3),
    "hairdryer": (1, 1),
    "fridge": (0, 1),
    "rice-cooker": (3, 1),
    "scissor": (1, 3),
    "bowl": (2, 4),
    "air-conditioner": (0, 2)
}

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Predict using YOLO
    results = model.predict(source=frame, conf=0.5, save=False, show=False)

    # Draw annotated frame
    annotated_frame = results[0].plot()

    # Check detection
    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]
            print("Detected:", cls_name)

            if cls_name in class_to_grid:
                goal = class_to_grid[cls_name]
                grid[goal[0]][goal[1]] = 2  # mark object

                # Run path planning and simulation
                path = a_star(grid, start, goal)
                if path:
                    print(f"Path to {cls_name}:", path)
                    cap.release()
                    cv2.destroyAllWindows()
                    GridSim(grid, path)
                    exit()
                else:
                    print("No path found to object.")

    # Show webcam with boxes
    cv2.imshow("YOLO Detection", annotated_frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
