import os
from ocr_engine import read_text

IMAGE_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff"
)


def search_images(folder, search_text):

    found = []

    search_text = search_text.lower()

    for root, dirs, files in os.walk(folder):

        for file in files:

            if file.lower().endswith(IMAGE_EXTENSIONS):

                image_path = os.path.join(root, file)

                text = read_text(image_path)

                if search_text in text:

                    found.append(image_path)

    return found