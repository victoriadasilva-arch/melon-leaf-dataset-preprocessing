
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR,
    "duplicate_report_v2.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "label_conflict_details.csv"
)

print("=" * 70)
print("INSPEKSI KONFLIK LABEL")
print("=" * 70)

df = pd.read_csv(INPUT_FILE)

# Ambil hanya kelompok yang membutuhkan review label
df["label_review_needed"] = (
    df["label_review_needed"]
    .astype(str)
    .str.strip()
    .str.upper()
)

conflicts = df[
    df["label_review_needed"] == "YES"
].copy()

# Urutkan berdasarkan kelompok dan dataset
conflicts = conflicts.sort_values(
    ["duplicate_group", "dataset", "split_original"]
)

# Pilih kolom penting
columns = [
    "duplicate_group",
    "sha256",
    "dataset",
    "split_original",
    "filename",
    "label_from_source",
    "all_labels_in_group",
    "path",
    "candidate_to_keep",
    "recommended_action"
]

result = conflicts[columns].copy()

# Simpan laporan detail
result.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

# Tampilkan ringkasan
print("\nJUMLAH KELOMPOK KONFLIK:")
print(conflicts["duplicate_group"].nunique())

print("\nJUMLAH GAMBAR DALAM KELOMPOK KONFLIK:")
print(len(conflicts))

print("\nDETAIL SETIAP KELOMPOK:")
print("=" * 70)

for group_id, group in conflicts.groupby("duplicate_group"):

    print(f"\nDUPLICATE GROUP: {group_id}")

    print(
        "Semua label:",
        group["all_labels_in_group"].iloc[0]
    )

    for _, row in group.iterrows():

        print("\nDataset      :", row["dataset"])
        print("Split        :", row["split_original"])
        print("Filename     :", row["filename"])
        print("Source label :", row["label_from_source"])
        print("Candidate    :", row["candidate_to_keep"])
        print("Path         :", row["path"])

    print("-" * 70)

print("\nFile laporan disimpan:")
print(OUTPUT_FILE)

print("\nINSPEKSI SELESAI")
