
import os
import csv
import hashlib
from collections import defaultdict

DATASET_FOLDERS = [
    "01_Kaggle",
    "02_Roboflow_Melon2",
    "03_Roboflow_Wan",
    "04_Roboflow_Ai2024",
    "05_Roboflow_Plant"
]

IMAGE_EXTENSIONS = (
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
)

def calculate_hash(path):
    sha = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha.update(chunk)

    return sha.hexdigest()


def get_image_info(path):

    parts = os.path.normpath(path).split(os.sep)

    dataset = parts[0]
    filename = parts[-1]

    if len(parts) >= 3 and parts[1] in ["train", "valid", "test"]:
        split = parts[1]
        class_name = parts[2]
    else:
        split = "not_split"
        class_name = parts[1] if len(parts) >= 2 else "unknown"

    return dataset, split, class_name, filename


# ==========================================
# MENGUMPULKAN GAMBAR
# ==========================================

hash_groups = defaultdict(list)

print("Memindai seluruh dataset...")

for folder in DATASET_FOLDERS:

    if not os.path.isdir(folder):
        print("Folder tidak ditemukan:", folder)
        continue

    for root, dirs, files in os.walk(folder):

        for filename in files:

            if not filename.lower().endswith(IMAGE_EXTENSIONS):
                continue

            path = os.path.join(root, filename)

            file_hash = calculate_hash(path)

            dataset, split, class_name, filename = get_image_info(path)

            hash_groups[file_hash].append({
                "dataset": dataset,
                "split": split,
                "class": class_name,
                "filename": filename,
                "path": path
            })


# ==========================================
# MEMBUAT LAPORAN DUPLIKASI
# ==========================================

report_rows = []
duplicate_groups = 0
extra_copies = 0
conflicting_groups = 0
cross_split_groups = 0

group_number = 1

for file_hash, images in hash_groups.items():

    if len(images) <= 1:
        continue

    duplicate_groups += 1
    extra_copies += len(images) - 1

    classes = set(item["class"] for item in images)
    splits = set(item["split"] for item in images)

    label_status = (
        "LABEL BERBEDA"
        if len(classes) > 1
        else "LABEL SAMA"
    )

    split_status = (
        "ADA DI BEBERAPA SPLIT"
        if len(splits) > 1
        else "SPLIT SAMA"
    )

    if len(classes) > 1:
        conflicting_groups += 1

    if len(splits) > 1:
        cross_split_groups += 1

    for item in images:

        report_rows.append({
            "duplicate_group": group_number,
            "hash": file_hash,
            "dataset": item["dataset"],
            "split": item["split"],
            "class": item["class"],
            "label_status": label_status,
            "split_status": split_status,
            "filename": item["filename"],
            "path": item["path"]
        })

    group_number += 1


# ==========================================
# MENYIMPAN CSV
# ==========================================

output_file = "duplicate_report.csv"

fieldnames = [
    "duplicate_group",
    "hash",
    "dataset",
    "split",
    "class",
    "label_status",
    "split_status",
    "filename",
    "path"
]

with open(output_file, "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(report_rows)


# ==========================================
# RINGKASAN
# ==========================================

print("\n" + "=" * 65)
print("RINGKASAN DUPLIKASI")
print("=" * 65)

print("Jumlah kelompok duplikat :", duplicate_groups)
print("Jumlah salinan tambahan  :", extra_copies)
print("Kelompok dengan label berbeda:", conflicting_groups)
print("Kelompok lintas split    :", cross_split_groups)

print("\nFile laporan berhasil dibuat:")
print(output_file)

print("\nTidak ada gambar yang dihapus atau diubah.")
