#!/bin/bash

mkdir -p archives dataset

download() {
	dt_folder="dataset/$2-$1"
	if [ ! -e "$dt_folder" ]; then 
		archive="archives/$2-$1.zip"
		if [ ! -e "$archive" ]; then
			curl -L -o "$archive" "https://www.kaggle.com/api/v1/datasets/download/$1/$2"
		fi
		unzip "$archive" -d "$dt_folder"
	fi
}

download sadhliroomyprime cloudsky-segmentation
download mohamedfathy11 cloudsky-segmentation
download antigs skyimage-dataset
download residentmario segmented-bob-ross-images

