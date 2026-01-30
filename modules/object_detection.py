import cv2
from ultralytics import YOLO

class YoloDetector:
    def __init__(self):
        self.model = YOLO("yolov8n.onnx", task = "detect")

    def detect(self, frame):
        detections = []
        results = self.model(frame, conf=0.5, verbose=False)

        for box in results[0].boxes:
            label = self.model.names[int(box.cls[0])]
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detections.append({
                "label": label,
                "box": (x1, y1, x2, y2)
            })

        return detections
