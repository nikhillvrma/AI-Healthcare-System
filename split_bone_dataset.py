import os
import shutil
import random

SOURCE_DIR = "Datasets/bone_datasets/bone_dataset_raw"
DEST_DIR = "Datasets/bone_datasets/bone_dataset"

train_dir = os.path.join(DEST_DIR, "train")
test_dir = os.path.join(DEST_DIR, "test")

os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

for fracture_type in os.listdir(SOURCE_DIR):
    src_path = os.path.join(SOURCE_DIR, fracture_type)

    if not os.path.isdir(src_path):
        continue

    images = os.listdir(src_path)
    random.shuffle(images)

    split = int(0.8 * len(images))
    train_imgs = images[:split]
    test_imgs = images[split:]

    os.makedirs(os.path.join(train_dir, fracture_type), exist_ok=True)
    os.makedirs(os.path.join(test_dir, fracture_type), exist_ok=True)

    for img in train_imgs:
        shutil.copy(
            os.path.join(src_path, img), os.path.join(train_dir, fracture_type, img)
        )

    for img in test_imgs:
        shutil.copy(
            os.path.join(src_path, img), os.path.join(test_dir, fracture_type, img)
        )

    print(f"✅ {fracture_type}: {len(train_imgs)} train, {len(test_imgs)} test")

print("🎉 Bone dataset split completed successfully")
