import os
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print("Файл існує:", os.path.exists(r"C:\Program Files\Tesseract-OCR\tesseract.exe"))

try:
    print("Версія:", pytesseract.get_tesseract_version())
except Exception as e:
    print("Помилка:", e)