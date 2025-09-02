import os

from PIL.Image import Image

OUTPUT_PATH = os.getenv("OUTPUT_DIR", "../dataset")
IMAGE_PATH = OUTPUT_PATH + "/image"
MASK_PATH = OUTPUT_PATH + "/mask"

def get_save_path():
    idx = len(os.listdir(IMAGE_PATH))
    return (
        IMAGE_PATH + f"/{idx}.png",
        MASK_PATH + f"/{idx}.png"
    )

def save_data(img: Image, mask: Image):
    img_path, mask_path = get_save_path()
    img.save(img_path)
    mask.save(mask_path)
