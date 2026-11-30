# Real-Time Object Detection Using YOLOv8 and OpenCV

## Overview

This project is a real-time object detection system developed using YOLOv8 and OpenCV in Python. The application processes video footage and detects multiple objects, displaying bounding boxes and confidence scores for each detection.

## Features

- Real-time object detection
- Bounding box visualization
- Confidence score display
- Video processing using OpenCV
- Detection of multiple object classes
- YOLOv8 deep learning model integration

## Technologies Used

- Python
- OpenCV
- YOLOv8
- Ultralytics

## Project Structure

```
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── video1.mp4
├── video2.mp4
└── yolo26n.pt
```

## Installation

1. Clone the repository:

```
git clone https://github.com/shehara-bit/Real-Time-Object-Detection-Using-YOLOv8-and-OpenCV.git
```

2. Navigate to the project directory:

```
cd Real-Time-Object-Detection-Using-YOLOv8-and-OpenCV
```

3. Install required packages:

```
pip install -r requirements.txt
```

## Usage

Run the application:

```
python main.py
```

Press Q to exit the application window.

## Sample Videos

The repository includes two sample videos:

- video1.mp4
- video2.mp4

These videos can be used to test the object detection model.

## Sample Detections

The model is capable of detecting objects such as:

- Person
- Car
- Truck
- Bus
- Bicycle
- Motorcycle
- Handbag
- And many more classes supported by YOLOv8

## Code Example

```python
results = model(frame)
annotated_frame = results[0].plot()
cv2.imshow("YOLO Object Detection", annotated_frame)
```

## Future Improvements

- People counting
- Vehicle counting
- Object tracking
- Real-time webcam detection
- Traffic monitoring
- Smart surveillance systems

**©Shehara Thisera**

Computer Vision project developed using YOLOv8 and OpenCV.
