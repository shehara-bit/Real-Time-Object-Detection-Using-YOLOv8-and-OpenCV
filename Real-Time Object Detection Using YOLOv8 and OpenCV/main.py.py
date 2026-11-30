#  Real-Time Webcam Detection

import cv2
from ultralytics import YOLO

model = YOLO("yolo26n.pt")
cap = cv2.VideoCapture("video1.mp4")  #my video

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Run detection on the current frame
    results = model(frame)

    # Draw bounding boxes and labels onto the frame
    annotated_frame = results[0].plot()

    # Show the live video window
    cv2.imshow("YOLO Object Detection", annotated_frame)

    # Press 'q' to exit the loop
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
