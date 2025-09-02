#!/bin/bash

OUTPUT_DIR="$(pwd)/dataset/dataset"

mkdir -p "$OUTPUT_DIR/mask" "$OUTPUT_DIR/image"

download() {
	dt_folder="dataset/$2-$1"
	archive="$dt_folder/$2-$1.zip"
	if [ ! -e "$archive" ]; then
		curl -L -o "$archive" "https://www.kaggle.com/api/v1/datasets/download/$1/$2"
	fi
	unzip "$archive" -d "$dt_folder"
	(cd "$dt_folder"; OUTPUT_DIR="$OUTPUT_DIR" PYTHONPATH="$(pwd)/.." python ./format.py)
}

download mohamedfathy11 cloudsky-segmentation
download antigs skyimage-dataset
download residentmario segmented-bob-ross-images
