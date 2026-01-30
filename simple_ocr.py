import cv2
import pytesseract

# Set tesseract path (change if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Error: Image not found"

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    return text.strip()

# Example usage
if __name__ == "__main__":
    result = extract_text("assets/img3.webp")
    print("Extracted Text:\n", result)
