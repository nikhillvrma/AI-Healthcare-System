import os
import shutil
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCE_DIR = os.path.join(BASE_DIR, "Datasets", "heart_datasets", "heart_dataset_raw")
DEST_DIR = os.path.join(BASE_DIR, "Datasets", "heart_datasets", "heart_dataset")

train_dir = os.path.join(DEST_DIR, "train")
test_dir = os.path.join(DEST_DIR, "test")

os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

for cls in os.listdir(SOURCE_DIR):
    src_path = os.path.join(SOURCE_DIR, cls)

    if not os.path.isdir(src_path):
        continue

    images = os.listdir(src_path)
    random.shuffle(images)

    split = int(0.8 * len(images))
    train_imgs = images[:split]
    test_imgs = images[split:]

    os.makedirs(os.path.join(train_dir, cls), exist_ok=True)
    os.makedirs(os.path.join(test_dir, cls), exist_ok=True)

    for img in train_imgs:
        shutil.copy(os.path.join(src_path, img), os.path.join(train_dir, cls, img))

    for img in test_imgs:
        shutil.copy(os.path.join(src_path, img), os.path.join(test_dir, cls, img))

    print(f"✅ {cls}: {len(train_imgs)} train, {len(test_imgs)} test")

print("🎉 Heart dataset split completed")
