import os
import json
import csv
import hashlib
from collections import defaultdict

# Jalankan script ini dari folder utama Melon_Dataset_Collection.
DATASET_FOLDERS = [
    "01_Kaggle",
    "02_Roboflow_Melon2",
    "03_Roboflow_Wan",
    "04_Roboflow_Ai2024",
    "05_Roboflow_Plant",
]
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
SPLITS = {"train", "valid", "test"}


def sha256_file(path):
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def relative_parts(path):
    return os.path.normpath(path).split(os.sep)


def get_basic_info(path):
    parts = relative_parts(path)
    dataset = parts[0]
    split = parts[1] if len(parts) > 1 and parts[1].lower() in SPLITS else "not_split"
    # Untuk dataset berbasis folder kelas (Kaggle, Wan, Plant).
    if split == "not_split":
        class_name = parts[1] if len(parts) > 1 else "UNKNOWN"
    elif len(parts) > 3:
        class_name = parts[2]
    else:
        class_name = "COCO_LABEL_PENDING"
    return dataset, split, class_name


def load_coco_labels(dataset_folder):
    """Membaca label image-level dari file COCO per split."""
    labels = {}
    errors = []
    for split in ("train", "valid", "test"):
        split_dir = os.path.join(dataset_folder, split)
        if not os.path.isdir(split_dir):
            continue
        json_files = [
            f for f in os.listdir(split_dir)
            if f.lower().endswith(".json") and "coco" in f.lower()
        ]
        if not json_files:
            # Coba file JSON apa pun jika nama tidak mengandung 'coco'.
            json_files = [f for f in os.listdir(split_dir) if f.lower().endswith(".json")]
        for json_name in json_files:
            json_path = os.path.join(split_dir, json_name)
            try:
                with open(json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                categories = {c["id"]: c.get("name", str(c["id"])) for c in data.get("categories", [])}
                image_id_to_name = {img["id"]: os.path.basename(img.get("file_name", "")) for img in data.get("images", [])}
                image_labels = defaultdict(set)
                for ann in data.get("annotations", []):
                    image_labels[ann.get("image_id")].add(categories.get(ann.get("category_id"), f"CATEGORY_{ann.get('category_id')}"))
                for image_id, basename in image_id_to_name.items():
                    found = image_labels.get(image_id, set())
                    label = " | ".join(sorted(found)) if found else "NO_ANNOTATION"
                    key = (split, basename.lower())
                    if key in labels and labels[key] != label:
                        labels[key] = "COCO_LABEL_MAPPING_CONFLICT"
                    else:
                        labels[key] = label
            except Exception as e:
                errors.append(f"{json_path}: {e}")
    return labels, errors


print("Memuat label COCO...")
coco_labels = {}
json_errors = []
for folder in DATASET_FOLDERS:
    if "Roboflow_Melon2" in folder or "Roboflow_Ai2024" in folder:
        mapping, errors = load_coco_labels(folder)
        coco_labels[folder] = mapping
        json_errors.extend(errors)

print("Memindai gambar dan menghitung SHA256...")
hash_groups = defaultdict(list)
image_count = 0
missing_folders = []

for dataset_folder in DATASET_FOLDERS:
    if not os.path.isdir(dataset_folder):
        missing_folders.append(dataset_folder)
        continue
    for root, _, files in os.walk(dataset_folder):
        for filename in files:
            if not filename.lower().endswith(IMAGE_EXTENSIONS):
                continue
            path = os.path.join(root, filename)
            dataset, split, folder_label = get_basic_info(path)
            label = folder_label
            if dataset in coco_labels and split in SPLITS:
                label = coco_labels[dataset].get((split, filename.lower()), "COCO_LABEL_NOT_FOUND")
            rel_path = os.path.relpath(path, ".")
            try:
                file_hash = sha256_file(path)
            except Exception as e:
                print("Gagal membaca:", path, "-", e)
                continue
            hash_groups[file_hash].append({
                "dataset": dataset,
                "split": split,
                "label": label,
                "filename": filename,
                "path": rel_path,
            })
            image_count += 1

# Susunan prioritas hanya untuk kandidat penyimpanan, bukan penilaian kualitas dataset.
priority = {name: i for i, name in enumerate(DATASET_FOLDERS)}
rows = []
duplicate_group_count = 0
extra_copies = 0
label_review_groups = 0
cross_split_groups = 0
no_annotation_groups = 0

for group_no, (file_hash, items) in enumerate(
    ((h, v) for h, v in hash_groups.items() if len(v) > 1), start=1
):
    duplicate_group_count += 1
    extra_copies += len(items) - 1
    labels = sorted(set(item["label"] for item in items))
    splits = sorted(set(item["split"] for item in items))
    datasets = sorted(set(item["dataset"] for item in items))
    has_unknown = any(
        label in {"COCO_LABEL_NOT_FOUND", "COCO_LABEL_MAPPING_CONFLICT", "NO_ANNOTATION", "COCO_LABEL_PENDING"}
        for label in labels
    )
    label_conflict = len(labels) > 1
    if label_conflict or has_unknown:
        label_review_groups += 1
    if len(splits) > 1:
        cross_split_groups += 1
    if "NO_ANNOTATION" in labels:
        no_annotation_groups += 1

    # Pilih kandidat berdasarkan prioritas sumber hanya bila label tunggal dan jelas.
    ordered = sorted(items, key=lambda x: (priority.get(x["dataset"], 999), x["path"].lower()))
    safe_candidate = (len(labels) == 1 and not has_unknown)
    candidate_path = ordered[0]["path"] if safe_candidate else ""
    action = "KEEP_CANDIDATE_CHECK_THEN_RESPLIT" if safe_candidate else "MANUAL_LABEL_REVIEW_BEFORE_KEEPING"

    for item in ordered:
        rows.append({
            "duplicate_group": group_no,
            "sha256": file_hash,
            "dataset": item["dataset"],
            "split_original": item["split"],
            "label_from_source": item["label"],
            "all_labels_in_group": " || ".join(labels),
            "label_review_needed": "YES" if (label_conflict or has_unknown) else "NO",
            "cross_split": "YES" if len(splits) > 1 else "NO",
            "datasets_in_group": " || ".join(datasets),
            "candidate_to_keep": "YES" if item["path"] == candidate_path else "NO",
            "recommended_action": action,
            "filename": item["filename"],
            "path": item["path"],
        })

output_csv = "duplicate_report_v2.csv"
fields = [
    "duplicate_group", "sha256", "dataset", "split_original", "label_from_source",
    "all_labels_in_group", "label_review_needed", "cross_split", "datasets_in_group",
    "candidate_to_keep", "recommended_action", "filename", "path"
]
with open(output_csv, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

unique_exact = len(hash_groups)
print("\n" + "=" * 68)
print("RINGKASAN DUPLIKASI VERSI 2")
print("=" * 68)
print("Total gambar terbaca                 :", image_count)
print("Jumlah gambar unik exact-hash        :", unique_exact)
print("Kelompok duplikat                    :", duplicate_group_count)
print("Salinan tambahan                     :", extra_copies)
print("Kelompok perlu review label          :", label_review_groups)
print("Kelompok lintas split                :", cross_split_groups)
print("Kelompok dengan NO_ANNOTATION        :", no_annotation_groups)
print("\nLaporan dibuat:", output_csv)
print("Tidak ada gambar yang dihapus, dipindah, atau diubah.")
if missing_folders:
    print("\nFolder tidak ditemukan:", ", ".join(missing_folders))
if json_errors:
    print("\nPeringatan saat membaca COCO JSON:")
    for err in json_errors:
        print("-", err)
