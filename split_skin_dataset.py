import os
import shutil
import random

# RAW skin dataset
SOURCE_DIR = SOURCE_DIR = "Datasets/skin_datasets/skin_dataset_raw"

# Output dataset
DEST_DIR = DEST_DIR = "Datasets/skin_datasets/skin_dataset"

train_dir = os.path.join(DEST_DIR, "train")
test_dir = os.path.join(DEST_DIR, "test")

os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

for skin_class in os.listdir(SOURCE_DIR):
    src_path = os.path.join(SOURCE_DIR, skin_class)

    if not os.path.isdir(src_path):
        continue

    images = os.listdir(src_path)
    random.shuffle(images)

    split = int(0.8 * len(images))
    train_imgs = images[:split]
    test_imgs = images[split:]

    os.makedirs(os.path.join(train_dir, skin_class), exist_ok=True)
    os.makedirs(os.path.join(test_dir, skin_class), exist_ok=True)

    for img in train_imgs:
        shutil.copy(
            os.path.join(src_path, img), os.path.join(train_dir, skin_class, img)
        )

    for img in test_imgs:
        shutil.copy(
            os.path.join(src_path, img), os.path.join(test_dir, skin_class, img)
        )

    print(f"✅ {skin_class}: {len(train_imgs)} train, {len(test_imgs)} test")

print("🎉 Skin dataset split completed successfully")
