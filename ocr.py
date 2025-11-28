from PIL import Image
import pytesseract

def image_to_text(path):
    """
    Simple wrapper for pytesseract OCR.
    Make sure tesseract is installed on the system.
    """
    try:
        img = Image.open(path)
        return pytesseract.image_to_string(img)
    except Exception as e:
        return f"OCR error: {e}"
