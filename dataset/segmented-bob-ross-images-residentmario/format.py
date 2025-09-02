import os

import pandas as pd
from PIL import Image

from common import save_data

images_dir_path = "./train/images"
mask_dir_path = "./train/labels"

df = pd.read_csv("./labels.csv")
rows = df[df["class"].str.contains("sky")]
assert isinstance(rows, pd.DataFrame)

# pyrefly: ignore no-matching-overload
sky_idx = int(rows["Id"][0])

for img_path in os.listdir(images_dir_path):
    print(f"Reading {img_path}")
    img = Image.open(images_dir_path + "/" + img_path)
    mask = Image.open(mask_dir_path + "/" + img_path)
    mask = mask.remap_palette(
        [(255 if i == sky_idx else 0) for i in range(256)]
    )
    save_data(img, mask)
