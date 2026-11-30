**\*\*\*Real-Time Object Detection Using YOLOv8 and OpenCV\*\*\***

---

###### ***Overview***



This project performs real-time object detection on video footage using the YOLOv8 model and OpenCV.



The system processes each frame of a video, detects objects, and draws bounding boxes with confidence scores around detected objects such as people, cars, trucks, and handbags.



###### ***Features***



‣ Real-time object detection

‣ Bounding box visualization

‣ Confidence score display

‣ Video file processing

‣ YOLOv8 deep learning model

‣ OpenCV integration



###### ***Technologies Used***



‣ Python

‣ OpenCV

‣ YOLOv8 (Ultralytics)



###### ***Project Structure***



Real-Time-Object-Detection-Using-YOLOv8/

│

├── main.py

├── video1.mp4

├── video2.mp4

├── yolo26n.pt

├── requirements.txt

├── README.md

└── screenshots/


***Installation***
---


**Clone the repository:**



https://github.com/shehara-bit/Real-Time-Object-Detection-Using-YOLOv8-and-OpenCV.git



**Navigate to the project folder:**



*cd Real-Time-Object-Detection-Using-YOLOv8*



**Install dependencies:**



*pip install -r requirements.txt*



###### **Usage**



**Run the program:**



*python main.py*


**Press Q to exit the application window.**



###### **Sample Videos**



The project includes:



‣ video1.mp4

‣ video2.mp4



These videos are used for testing object detection performance.



###### **Example Detections**



The model can detect:



‣ Person

‣ Car

‣ Truck

‣ Handbag

‣ Bicycle

‣ Bus

‣ Motorcycle

‣ Other objects supported by YOLOv8



###### **Code Snippet**



*results = model(frame)*

*annotated\_frame = results\[0].plot()*

*cv2.imshow("YOLO Object Detection", annotated\_frame)*



###### **Future Improvements**



‣ People counting

‣ Vehicle counting

‣ Object tracking

‣ Real-time webcam detection

‣ Traffic monitoring system

‣ Smart surveillance applications





©shehara\_thisera

