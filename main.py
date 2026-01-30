import cv2
from ultralytics import YOLO
from modules.voice_control import listen_command
from modules.ocr import read_text
from modules.audio_output import speak

model = YOLO("yolov8n.onnx", task="detect")
cap = cv2.VideoCapture(0)

mode = "detect"   # detect | ocr

speak("System started")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Object Detection
    if mode == "detect":
        results = model(frame, conf=0.5, verbose=False)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                name = model.names[cls]
                speak(name)

    # OCR Mode
    if mode == "ocr":
        read_text(frame)
        mode = "detect"

    cv2.imshow("Smart Glass AI", frame)

    # Voice Command
    command = listen_command()

    if "read" in command:
        speak("Switching to OCR")
        mode = "ocr"

    elif "stop" in command:
        speak("Stopping system")
        break

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
