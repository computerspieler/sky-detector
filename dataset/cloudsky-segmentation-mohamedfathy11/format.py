import os
from PIL import Image

from common import save_data

dir_path = "./Cloud-Sky Segmentation"

nb_images = len(os.listdir(dir_path))
assert nb_images % 3 == 0
nb_frames = nb_images // 3

for i in range(1, nb_frames+1):
    print(f"Saving frame {i} / {nb_frames}")
    img = Image.open(dir_path + f"/Frame{i}_image.jpg")
    mask = Image.open(dir_path + f"/Frame{i}_mask_encoded.jpg").getchannel(1)
    save_data(img, mask)
