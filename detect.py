import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')

# Only detect these specific objects
target_classes = ['person', 'bottle', 'cell phone', 'handbag']

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open camera")
    exit()

print("Running detection. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, verbose=False)

    # Filter detections to only the target classes
    for r in results:
        boxes_to_keep = []
        for i, box in enumerate(r.boxes):
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            if class_name in target_classes:
                boxes_to_keep.append(i)

        # Keep only the filtered boxes
        r.boxes = r.boxes[boxes_to_keep]

    annotated_frame = results[0].plot()

    cv2.imshow('e-con Style Object Detection', annotated_frame)

    key = cv2.waitKey(1)
    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()