
import os
import pandas as pd

# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

AUTO_FILE = os.path.join(
    BASE_DIR,
    "label_conversion_report.csv"
)

MANUAL_FILE = os.path.join(
    BASE_DIR,
    "review_contact_sheets",
    "manual_review_labels.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "master_label_dataset.csv"
)

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def normalize_column_name(name):
    return str(name).strip().lower().replace(" ", "_")


def normalize_path(path):
    path = str(path).strip().replace("\\", "/")
    return path.lower()


def normalize_label(label):
    label = str(label).strip().upper()

    if label in ["HEALTHY"]:
        return "HEALTHY"

    if label in ["ABNORMAL"]:
        return "ABNORMAL"

    if label in ["EXCLUDED", "EXCLUDE"]:
        return "EXCLUDE"

    if label in ["", "NAN", "NONE"]:
        return ""

    return label


def find_column(df, possible_names):
    normalized_columns = {
        normalize_column_name(col): col
        for col in df.columns
    }

    for name in possible_names:
        key = normalize_column_name(name)
        if key in normalized_columns:
            return normalized_columns[key]

    return None


# ============================================================
# CHECK FILES
# ============================================================

print("=" * 65)
print("MEMBUAT MASTER LABEL DATASET")
print("=" * 65)

for file_path in [AUTO_FILE, MANUAL_FILE]:

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"File tidak ditemukan:\n{file_path}"
        )

    print(f"[OK] File ditemukan: {file_path}")


# ============================================================
# LOAD CSV FILES
# ============================================================

print("\nMemuat dataset otomatis...")
auto_df = pd.read_csv(AUTO_FILE)

print("Memuat hasil manual review...")
manual_df = pd.read_csv(MANUAL_FILE)

# Normalize column names
auto_df.columns = [
    normalize_column_name(col)
    for col in auto_df.columns
]

manual_df.columns = [
    normalize_column_name(col)
    for col in manual_df.columns
]

print("\nKolom dataset otomatis:")
print(auto_df.columns.tolist())

print("\nKolom manual review:")
print(manual_df.columns.tolist())


# ============================================================
# FIND REQUIRED COLUMNS
# ============================================================

auto_path_col = find_column(
    auto_df,
    ["image_path", "path", "filepath", "file_path"]
)

auto_label_col = find_column(
    auto_df,
    [
        "final_label",
        "converted_label",
        "master_label",
        "label",
        "binary_label"
    ]
)

manual_path_col = find_column(
    manual_df,
    ["image_path", "path", "filepath", "file_path"]
)

manual_label_col = find_column(
    manual_df,
    ["final_label", "manual_label", "review_label"]
)

if auto_path_col is None:
    raise ValueError(
        "Kolom path gambar tidak ditemukan di label_conversion_report.csv"
    )

if auto_label_col is None:
    raise ValueError(
        "Kolom label otomatis tidak ditemukan di label_conversion_report.csv"
    )

if manual_path_col is None:
    raise ValueError(
        "Kolom image_path tidak ditemukan di manual_review_labels.csv"
    )

if manual_label_col is None:
    raise ValueError(
        "Kolom final_label tidak ditemukan di manual_review_labels.csv"
    )


# ============================================================
# PREPARE AUTOMATIC LABELS
# ============================================================

auto_df["_normalized_path"] = (
    auto_df[auto_path_col].apply(normalize_path)
)

auto_df["_normalized_label"] = (
    auto_df[auto_label_col].apply(normalize_label)
)

# Keep only valid automatic labels
valid_auto_labels = ["HEALTHY", "ABNORMAL", "REVIEW"]

auto_df = auto_df[
    auto_df["_normalized_label"].isin(valid_auto_labels)
].copy()

# Remove duplicate paths if any
auto_df = auto_df.drop_duplicates(
    subset="_normalized_path",
    keep="first"
)


# ============================================================
# PREPARE MANUAL LABELS
# ============================================================

manual_df["_normalized_path"] = (
    manual_df[manual_path_col].apply(normalize_path)
)

manual_df["_normalized_label"] = (
    manual_df[manual_label_col].apply(normalize_label)
)

valid_manual_labels = [
    "HEALTHY",
    "ABNORMAL",
    "EXCLUDE"
]

invalid_manual = manual_df[
    ~manual_df["_normalized_label"].isin(valid_manual_labels)
]

if len(invalid_manual) > 0:
    print("\nLabel manual yang tidak valid:")
    print(
        invalid_manual[
            [manual_path_col, manual_label_col]
        ].to_string(index=False)
    )

    raise ValueError(
        "Ada label manual yang kosong atau tidak valid. "
        "Periksa manual_review_labels.csv."
    )

# Check duplicate manual paths
duplicate_manual = manual_df[
    manual_df.duplicated(
        subset="_normalized_path",
        keep=False
    )
]

if len(duplicate_manual) > 0:
    raise ValueError(
        "Ada image_path duplikat di manual_review_labels.csv. "
        "Periksa file manual review."
    )


# ============================================================
# APPLY MANUAL LABEL OVERRIDES
# ============================================================

manual_lookup = dict(
    zip(
        manual_df["_normalized_path"],
        manual_df["_normalized_label"]
    )
)

auto_df["final_label"] = auto_df["_normalized_label"]

matched_manual = 0
unmatched_manual = []

for index, row in auto_df.iterrows():

    image_path = row["_normalized_path"]

    if image_path in manual_lookup:
        auto_df.at[index, "final_label"] = manual_lookup[image_path]
        matched_manual += 1

# Check manual paths that were not found in automatic report
auto_paths = set(auto_df["_normalized_path"])

for path in manual_lookup:

    if path not in auto_paths:
        unmatched_manual.append(path)

if unmatched_manual:
    print("\nPath manual yang tidak ditemukan:")
    for path in unmatched_manual[:20]:
        print(path)

    raise ValueError(
        f"{len(unmatched_manual)} gambar manual tidak cocok "
        "dengan path di label_conversion_report.csv. "
        "Proses dihentikan agar data tidak hilang."
    )


# ============================================================
# CREATE MASTER DATASET
# ============================================================

# Keep only useful original columns and final label
master_df = auto_df.copy()

master_df["label_source"] = master_df[
    "_normalized_path"
].apply(
    lambda path: (
        "MANUAL_REVIEW"
        if path in manual_lookup
        else "AUTOMATIC"
    )
)

master_df["image_path"] = master_df[auto_path_col]

master_df = master_df[
    [
        "image_path",
        "final_label",
        "label_source"
    ]
]

# Exclude images marked EXCLUDE
excluded_count = (
    master_df["final_label"] == "EXCLUDE"
).sum()

master_df = master_df[
    master_df["final_label"] != "EXCLUDE"
].copy()


# ============================================================
# VALIDATION AND SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("MASTER DATASET SUMMARY")
print("=" * 65)

print(f"Total automatic records : {len(auto_df)}")
print(f"Manual labels matched   : {matched_manual}")
print(f"Excluded images        : {excluded_count}")

print("\nFinal label distribution:")

distribution = (
    master_df["final_label"]
    .value_counts()
)

for label in ["HEALTHY", "ABNORMAL"]:
    print(
        f"{label:15s}: "
        f"{distribution.get(label, 0)}"
    )

print(f"\nTotal final images     : {len(master_df)}")

# Check final labels
if not set(master_df["final_label"].unique()).issubset(
    {"HEALTHY", "ABNORMAL"}
):
    raise ValueError("Ditemukan label yang tidak valid!")

# Save output
master_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 65)
print("BERHASIL!")
print("=" * 65)
print(f"Master dataset tersimpan di:\n{OUTPUT_FILE}")
