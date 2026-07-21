from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def read_text(image_path):
    try:
        image = Image.open(image_path)

        text = pytesseract.image_to_string(
            image,
            lang="ukr+rus+eng"
        )

        return text.lower()

    except Exception:
        return ""