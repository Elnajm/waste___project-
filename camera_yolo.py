import cv2
from ultralytics import YOLO

model = YOLO("runs/detect/train9/weights/best.pt")

cap = cv2.VideoCapture(0)

min_area = 8000   
print("Press Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, stream=True)

    biggest_box = None
    biggest_area = 0

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            area = (x2 - x1) * (y1 - y2)

           
            area = abs((x2 - x1) * (y2 - y1))

             
            if area < min_area:
                continue

               
            if area > biggest_area:
                biggest_area = area
                biggest_box = box

    if biggest_box is not None:
        x1, y1, x2, y2 = biggest_box.xyxy[0]
        cls = int(biggest_box.cls[0])
        conf = float(biggest_box.conf[0])
        label = f"{model.names[cls]} {conf:.2f}"

        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
        cv2.putText(frame, label, (int(x1), int(y1) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("YOLO Object Tracker", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
