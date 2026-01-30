import cv2
import os

DATASET_DIR = "dataset"
MAX_WIDTH = 800

for person in os.listdir(DATASET_DIR):
    person_path = os.path.join(DATASET_DIR, person)

    if not os.path.isdir(person_path):
        continue

    for img_name in os.listdir(person_path):
        img_path = os.path.join(person_path, img_name)

        img = cv2.imread(img_path)
        if img is None:
            continue

        h, w = img.shape[:2]
        if w > MAX_WIDTH:
            scale = MAX_WIDTH / w
            new_w = int(w * scale)
            new_h = int(h * scale)
            img = cv2.resize(img, (new_w, new_h))

        cv2.imwrite(img_path, img, [cv2.IMWRITE_JPEG_QUALITY, 75])

print("✅ Dataset resized & compressed")
