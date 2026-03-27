import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCE_DIR = os.path.join(BASE_DIR, "Datasets", "heart_datasets", "ecg_images_raw")
DEST_DIR = os.path.join(BASE_DIR, "Datasets", "heart_datasets", "heart_dataset_raw")

normal_dir = os.path.join(DEST_DIR, "normal")
abnormal_dir = os.path.join(DEST_DIR, "abnormal")

os.makedirs(normal_dir, exist_ok=True)
os.makedirs(abnormal_dir, exist_ok=True)

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg")


def copy_images_recursive(src_root, dest_root):
    for root, _, files in os.walk(src_root):
        for file in files:
            if file.lower().endswith(IMAGE_EXTENSIONS):
                shutil.copy(os.path.join(root, file), dest_root)


for folder in os.listdir(SOURCE_DIR):
    folder_path = os.path.join(SOURCE_DIR, folder)

    if not os.path.isdir(folder_path):
        continue

    if folder == "N":
        # Normal ECG (with subfolders e, j, l, n, r)
        copy_images_recursive(folder_path, normal_dir)
    else:
        # Abnormal ECG (F, Q, S, V — with or without subfolders)
        copy_images_recursive(folder_path, abnormal_dir)

print("✅ ECG dataset prepared successfully (nested folders handled)")
