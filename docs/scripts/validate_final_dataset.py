
import pandas as pd
import hashlib
from pathlib import Path
from PIL import Image
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "deduplicated_master_dataset.csv"

df = pd.read_csv(CSV_FILE)

print("=" * 65)
print("VALIDASI DATASET FINAL")
print("=" * 65)

print("Total baris:", len(df))

broken_images = []
missing_images = []
hashes = {}

for index, row in df.iterrows():

    image_path = BASE_DIR / Path(row["image_path"])

    if not image_path.exists():
        missing_images.append(row["image_path"])
        continue

    try:
        with Image.open(image_path) as img:
            img.verify()

        # Hitung SHA256 untuk pemeriksaan duplikasi
        sha256 = hashlib.sha256()

        with open(image_path, "rb") as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b""):
                sha256.update(chunk)

        image_hash = sha256.hexdigest()

        if image_hash in hashes:
            hashes[image_hash].append(row["image_path"])
        else:
            hashes[image_hash] = [row["image_path"]]

    except Exception as error:
        broken_images.append({
            "path": row["image_path"],
            "error": str(error)
        })

# ============================================================
# HASIL VALIDASI
# ============================================================

duplicate_hashes = {
    key: value
    for key, value in hashes.items()
    if len(value) > 1
}

print("\n" + "=" * 65)
print("HASIL PEMERIKSAAN")
print("=" * 65)

print("Total gambar dalam CSV :", len(df))
print("Gambar berhasil dibuka :", len(hashes) - len(duplicate_hashes))
print("Path tidak ditemukan   :", len(missing_images))
print("Gambar rusak           :", len(broken_images))
print("Hash unik              :", len(hashes))
print("Kelompok hash duplikat :", len(duplicate_hashes))

print("\nDistribusi label:")
print(df["final_label"].value_counts())

print("\nDistribusi split:")
print(df["split"].value_counts())

print("\nDistribusi label per split:")
print(pd.crosstab(df["split"], df["final_label"]))

if missing_images:
    print("\nCONTOH PATH TIDAK DITEMUKAN:")
    for path in missing_images[:10]:
        print(path)

if broken_images:
    print("\nCONTOH GAMBAR RUSAK:")
    for item in broken_images[:10]:
        print(item)

if duplicate_hashes:
    print("\nCONTOH DUPLIKASI YANG MASIH TERSISA:")
    for paths in list(duplicate_hashes.values())[:5]:
        print(paths)

# Simpan laporan
report = {
    "total_images": len(df),
    "missing_images": len(missing_images),
    "broken_images": len(broken_images),
    "unique_hashes": len(hashes),
    "duplicate_hash_groups": len(duplicate_hashes)
}

pd.DataFrame([report]).to_csv(
    BASE_DIR / "final_validation_summary.csv",
    index=False
)

print("\nLaporan disimpan: final_validation_summary.csv")

if not missing_images and not broken_images and not duplicate_hashes:
    print("\nVALIDASI BERHASIL: Tidak ditemukan masalah.")
else:
    print("\nVALIDASI BELUM BERSIH: Perlu pemeriksaan lebih lanjut.")
