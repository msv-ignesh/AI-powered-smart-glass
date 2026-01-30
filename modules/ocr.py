import pytesseract
import cv2
from modules.audio_output import speak

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def read_text(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    if text.strip():
        speak("Reading text")
        speak(text)
    else:
        speak("No text detected")
