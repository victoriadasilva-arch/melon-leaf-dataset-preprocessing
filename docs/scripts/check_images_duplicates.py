
import os
import hashlib
from collections import defaultdict
from PIL import Image

# ==========================================
# PENGATURAN FOLDER DATASET
# ==========================================

DATASET_ROOT = "."

DATASET_FOLDERS = [
    "01_Kaggle",
    "02_Roboflow_Melon2",
    "03_Roboflow_Wan",
    "04_Roboflow_Ai2024",
    "05_Roboflow_Plant"
]

IMAGE_EXTENSIONS = (
    ".jpg", ".jpeg", ".png",
    ".bmp", ".webp"
)

# ==========================================
# FUNGSI HASH FILE
# ==========================================

def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


# ==========================================
# FUNGSI CEK GAMBAR
# ==========================================

def check_image(file_path):

    try:
        with Image.open(file_path) as img:
            img.verify()

        return True

    except Exception:
        return False


# ==========================================
# PROSES PEMERIKSAAN
# ==========================================

all_images = []
broken_images = []

hash_groups = defaultdict(list)

total_images = 0

print("=" * 70)
print("IMAGE QUALITY AND DUPLICATE CHECK")
print("=" * 70)

for dataset_folder in DATASET_FOLDERS:

    dataset_path = os.path.join(DATASET_ROOT, dataset_folder)

    print(f"\nMemeriksa dataset: {dataset_folder}")

    if not os.path.isdir(dataset_path):
        print("Folder tidak ditemukan!")
        continue

    dataset_count = 0

    for root, dirs, files in os.walk(dataset_path):

        for filename in files:

            if not filename.lower().endswith(IMAGE_EXTENSIONS):
                continue

            file_path = os.path.join(root, filename)

            dataset_count += 1
            total_images += 1

            # Cek apakah gambar dapat dibuka
            if not check_image(file_path):

                broken_images.append(file_path)
                continue

            # Hitung hash untuk mencari duplikasi identik
            file_hash = calculate_hash(file_path)

            hash_groups[file_hash].append(file_path)

            all_images.append(file_path)

    print(f"Jumlah gambar ditemukan: {dataset_count}")


# ==========================================
# HASIL CEK GAMBAR RUSAK
# ==========================================

print("\n" + "=" * 70)
print("HASIL PEMERIKSAAN GAMBAR")
print("=" * 70)

print(f"Total gambar ditemukan : {total_images}")
print(f"Gambar berhasil dibuka : {len(all_images)}")
print(f"Gambar rusak           : {len(broken_images)}")

if broken_images:

    print("\nDAFTAR GAMBAR RUSAK:")

    for path in broken_images:
        print(path)

else:
    print("\nTidak ditemukan gambar rusak.")


# ==========================================
# HASIL CEK DUPLIKASI IDENTIK
# ==========================================

duplicate_groups = {
    file_hash: paths
    for file_hash, paths in hash_groups.items()
    if len(paths) > 1
}

duplicate_file_count = sum(
    len(paths) - 1
    for paths in duplicate_groups.values()
)

print("\n" + "=" * 70)
print("HASIL PEMERIKSAAN DUPLIKASI IDENTIK")
print("=" * 70)

print(f"Jumlah kelompok duplikat : {len(duplicate_groups)}")
print(f"Jumlah salinan tambahan  : {duplicate_file_count}")

if duplicate_groups:

    group_number = 1

    for file_hash, paths in duplicate_groups.items():

        print(f"\nKELOMPOK DUPLIKAT {group_number}")
        print("-" * 70)

        for path in paths:
            print(path)

        group_number += 1

else:

    print("\nTidak ditemukan duplikasi identik.")


# ==========================================
# RINGKASAN AKHIR
# ==========================================

print("\n" + "=" * 70)
print("PEMERIKSAAN SELESAI")
print("=" * 70)

print(f"Total gambar              : {total_images}")
print(f"Gambar valid              : {len(all_images)}")
print(f"Gambar rusak              : {len(broken_images)}")
print(f"Kelompok duplikat         : {len(duplicate_groups)}")
print(f"Salinan tambahan          : {duplicate_file_count}")

print("\nCATATAN:")
print("Pemeriksaan duplikasi ini mendeteksi file yang identik")
print("secara byte, bukan gambar mirip dengan ukuran atau")
print("kompresi berbeda.")

print("=" * 70)
