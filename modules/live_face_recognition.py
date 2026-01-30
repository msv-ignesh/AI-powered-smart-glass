import cv2
import face_recognition
import pickle
import numpy as np

class FaceRecognition:
    def __init__(self, encodings_path):
        with open(encodings_path, "rb") as f:
            data = pickle.load(f)

        self.known_encodings = data["encodings"]
        self.known_names = data["names"]

    def recognize(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        locations = face_recognition.face_locations(rgb, model="hog")
        encodings = face_recognition.face_encodings(rgb, locations)

        results = []

        for encoding, (top, right, bottom, left) in zip(encodings, locations):
            distances = face_recognition.face_distance(
                self.known_encodings, encoding
            )

            best_match = np.argmin(distances)

            if distances[best_match] < 0.5:
                name = self.known_names[best_match]
            else:
                name = "Unknown"

            results.append({
                "name": name,
                "box": (left, top, right, bottom)
            })

        return results
