from glob import glob
import numpy as np
import tensorflow as tf

def load_image_and_mask(image_path):
	mask_path = tf.strings.regex_replace(image_path, "/image/", "/mask/")

	# --- Load image ---
	image = tf.io.read_file(image_path)
	image = tf.image.decode_jpeg(image, channels=3)
	image = tf.cast(image, tf.float32) / 255.0

	# --- Load mask ---
	mask = tf.io.read_file(mask_path)
	mask = tf.image.decode_png(mask, channels=1)   # binary mask: 1 channel
	mask = tf.cast(mask, tf.float32) / 255.0        # normalize to [0, 1]

	return image, mask

def augment(image: tf.Tensor, mask: tf.Tensor, batch_size: int):
	# Build the batches
	image = tf.repeat(
		tf.expand_dims(image, 0),
		batch_size,
		axis=0
	)
	mask = tf.repeat(
		tf.expand_dims(mask, 0),
		batch_size,
		axis=0
	)

	# Random horizontal flip — same seed for both
	seed = tf.random.uniform(shape=[], maxval=2**31 - 1, dtype=tf.int32)
	image = tf.image.stateless_random_flip_left_right(image, seed=(seed, seed))
	mask  = tf.image.stateless_random_flip_left_right(mask,  seed=(seed, seed))

	# Image-only augmentations
	image = tf.image.random_brightness(image, max_delta=0.2)
	image = tf.image.random_contrast(image, lower=0.8, upper=1.2)
	image = tf.image.stateless_random_hue(image, .2, (seed, seed))
	image = tf.clip_by_value(image, 0.0, 1.0)

	return image, mask

def create_dataset(path: str, batch_size: int):
	image_paths = glob(f"{path}/image/*.png")
	return (
		tf.data.Dataset.from_tensor_slices(image_paths)
			.shuffle(
				buffer_size=len(image_paths),
				reshuffle_each_iteration=True
			)
			.map(
				load_image_and_mask,
				num_parallel_calls=tf.data.AUTOTUNE
			)
			.map(
				lambda image, mask: augment(image, mask, batch_size),
				num_parallel_calls=tf.data.AUTOTUNE
			)
			.prefetch(tf.data.AUTOTUNE)  # overlap I/O and training
	)

dt = create_dataset("dataset/dataset", 8)
for elt in dt:
	print(elt)
	break