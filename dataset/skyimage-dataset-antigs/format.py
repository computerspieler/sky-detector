import os
import shutil

from common import get_save_path

def copy_files(img_path: str):
    mask_path = img_path + "_labels"
    for img in os.listdir(img_path):
        img_output_path, mask_output_path = get_save_path()
        shutil.copy(img_path + "/" + img, img_output_path)
        shutil.copy(mask_path + "/" + img, mask_output_path)

copy_files("./swimseg-2/train")
copy_files("./swimseg-2/val")
copy_files("./swimseg-2/test")