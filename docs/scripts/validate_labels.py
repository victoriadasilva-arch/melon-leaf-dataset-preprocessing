
import os
from collections import defaultdict

DATASET_FOLDER = "01_Kaggle"

IMAGE_EXTENSIONS = (
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
)

print("=" * 65)
print("VALIDASI DATASET KAGGLE MELON")
print("=" * 65)

total_images = 0
total_empty = 0
class_counts = defaultdict(int)

for class_name in sorted(os.listdir(DATASET_FOLDER)):

    class_path = os.path.join(DATASET_FOLDER, class_name)

    if not os.path.isdir(class_path):
        continue

    image_files = []

    for root, dirs, files in os.walk(class_path):
        for filename in files:
            if filename.lower().endswith(IMAGE_EXTENSIONS):
                image_files.append(os.path.join(root, filename))

    empty_files = [
        path for path in image_files
        if os.path.getsize(path) == 0
    ]

    class_counts[class_name] = len(image_files)

    total_images += len(image_files)
    total_empty += len(empty_files)

    print(f"\nKELAS: {class_name}")
    print("-" * 65)
    print(f"Jumlah gambar : {len(image_files)}")
    print(f"File kosong   : {len(empty_files)}")

    if empty_files:
        print("Daftar file kosong:")
        for path in empty_files:
            print(path)

print("\n" + "=" * 65)
print("RINGKASAN DATASET KAGGLE")
print("=" * 65)

for class_name, count in sorted(class_counts.items()):
    print(f"{class_name}: {count} gambar")

print(f"\nTotal seluruh gambar : {total_images}")
print(f"Total file kosong    : {total_empty}")

print("\nVALIDASI KAGGLE SELESAI")
