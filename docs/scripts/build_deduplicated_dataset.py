
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

# ============================================================
# KONFIGURASI
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

MASTER_FILE = BASE_DIR / "master_label_dataset.csv"
DUPLICATE_FILE = BASE_DIR / "duplicate_report_v2.csv"
RESOLUTION_FILE = BASE_DIR / "duplicate_conflict_resolution.csv"

OUTPUT_FILE = BASE_DIR / "deduplicated_master_dataset.csv"

RANDOM_STATE = 42

# ============================================================
# FUNGSI NORMALISASI PATH
# ============================================================

def normalize_path(path):
    return str(path).strip().replace("/", "\\").lower()


# ============================================================
# 1. MEMUAT DATA
# ============================================================

print("=" * 65)
print("MEMUAT DATASET")
print("=" * 65)

master = pd.read_csv(MASTER_FILE)
duplicates = pd.read_csv(DUPLICATE_FILE)
resolution = pd.read_csv(RESOLUTION_FILE)

master["path_key"] = master["image_path"].apply(normalize_path)
duplicates["path_key"] = duplicates["path"].apply(normalize_path)
resolution["keep_path_key"] = resolution["keep_path"].apply(normalize_path)

print(f"Master label       : {len(master)}")
print(f"Baris duplicate    : {len(duplicates)}")
print(f"Resolusi konflik   : {len(resolution)}")

# Pastikan tidak ada path master yang ganda
if master["path_key"].duplicated().any():
    raise ValueError("Ada image_path duplikat di master_label_dataset.csv.")

master_lookup = master.set_index("path_key").to_dict("index")

# ============================================================
# 2. MEMERIKSA KELOMPOK DUPLIKAT
# ============================================================

duplicate_groups = duplicates.groupby("duplicate_group")

print("\nJumlah kelompok duplikat:", len(duplicate_groups))

if len(duplicate_groups) != 231:
    raise ValueError(
        f"Seharusnya ada 231 kelompok duplikat, "
        f"tetapi ditemukan {len(duplicate_groups)}."
    )

resolution_lookup = {
    int(row["duplicate_group"]): row
    for _, row in resolution.iterrows()
}

if len(resolution_lookup) != 23:
    raise ValueError("File resolusi seharusnya berisi 23 kelompok.")

# ============================================================
# 3. MEMILIH SATU GAMBAR UNTUK SETIAP KELOMPOK
# ============================================================

print("\nMemilih gambar yang akan dipertahankan...")

selected_paths = set()
duplicate_path_keys = set()
group_labels = {}

for group_id, group in duplicate_groups:

    group_id = int(group_id)

    for path_key in group["path_key"]:
        duplicate_path_keys.add(path_key)

    # --------------------------------------------------------
    # A. Kelompok konflik yang sudah memiliki resolusi manual
    # --------------------------------------------------------

    if group_id in resolution_lookup:

        decision = resolution_lookup[group_id]
        keep_path = decision["keep_path_key"]
        final_label = str(decision["final_label"]).strip().upper()

        if keep_path not in master_lookup:
            raise ValueError(
                f"Path pilihan resolusi tidak ditemukan di master: "
                f"{decision['keep_path']}"
            )

        if final_label != "HEALTHY":
            raise ValueError(
                f"Label resolusi grup {group_id} bukan HEALTHY."
            )

        selected_paths.add(keep_path)
        group_labels[keep_path] = final_label

    # --------------------------------------------------------
    # B. Kelompok lain: gunakan candidate_to_keep = YES
    # --------------------------------------------------------

    else:

        candidates = group[
            group["candidate_to_keep"]
            .astype(str)
            .str.strip()
            .str.upper()
            .isin(["YES", "TRUE", "1"])
        ]

        if len(candidates) != 1:
            raise ValueError(
                f"Grup {group_id} tidak memiliki tepat satu kandidat. "
                f"Jumlah kandidat: {len(candidates)}"
            )

        keep_path = candidates.iloc[0]["path_key"]

        if keep_path not in master_lookup:
            raise ValueError(
                f"Kandidat grup {group_id} tidak ditemukan "
                f"di master_label_dataset.csv: {keep_path}"
            )

        selected_paths.add(keep_path)

# Pastikan satu gambar dipilih untuk setiap kelompok
if len(selected_paths) != 231:
    raise ValueError(
        f"Seharusnya 231 gambar dipilih dari kelompok duplikat, "
        f"tetapi hanya {len(selected_paths)}."
    )

print("Kelompok duplikat berhasil diproses:", 231)
print("Gambar terpilih dari kelompok duplikat:", len(selected_paths))

# ============================================================
# 4. MEMPERTAHANKAN GAMBAR YANG TIDAK DUPLIKAT
# ============================================================

print("\nMempertahankan gambar non-duplikat...")

non_duplicate_paths = set(master["path_key"]) - duplicate_path_keys

print("Gambar non-duplikat:", len(non_duplicate_paths))

# Gabungkan gambar terpilih dan gambar non-duplikat
final_paths = selected_paths.union(non_duplicate_paths)

if len(final_paths) != len(selected_paths) + len(non_duplicate_paths):
    raise ValueError("Ada path yang tumpang tindih dalam proses deduplikasi.")

# ============================================================
# 5. MEMBANGUN DATASET FINAL
# ============================================================

records = []

for path_key in sorted(final_paths):

    if path_key not in master_lookup:
        raise ValueError(f"Path tidak ditemukan di master: {path_key}")

    original = master_lookup[path_key]

    final_label = original["final_label"]

    # Override label khusus untuk 23 kelompok konflik
    if path_key in group_labels:
        final_label = group_labels[path_key]

    if final_label not in ["HEALTHY", "ABNORMAL"]:
        raise ValueError(
            f"Label tidak valid untuk {path_key}: {final_label}"
        )

    records.append({
        "image_path": original["image_path"],
        "final_label": final_label,
        "label_source": original["label_source"],
        "is_duplicate_group": path_key in duplicate_path_keys
    })

final_df = pd.DataFrame(records)

# ============================================================
# 6. MEMBAGI TRAIN, VALIDATION, DAN TEST
# ============================================================

print("\nMelakukan split dataset 80:10:10...")

train_df, temp_df = train_test_split(
    final_df,
    test_size=0.20,
    random_state=RANDOM_STATE,
    stratify=final_df["final_label"]
)

valid_df, test_df = train_test_split(
    temp_df,
    test_size=0.50,
    random_state=RANDOM_STATE,
    stratify=temp_df["final_label"]
)

train_df = train_df.copy()
valid_df = valid_df.copy()
test_df = test_df.copy()

train_df["split"] = "train"
valid_df["split"] = "valid"
test_df["split"] = "test"

final_df = pd.concat(
    [train_df, valid_df, test_df],
    ignore_index=True
)

# Acak urutan baris
final_df = final_df.sample(
    frac=1,
    random_state=RANDOM_STATE
).reset_index(drop=True)

# ============================================================
# 7. VALIDASI HASIL
# ============================================================

print("\n" + "=" * 65)
print("RINGKASAN DATASET SETELAH DEDUPLIKASI")
print("=" * 65)

print("Total gambar final:", len(final_df))

print("\nDistribusi label:")
print(final_df["final_label"].value_counts())

print("\nDistribusi split:")
print(final_df["split"].value_counts())

print("\nDistribusi label per split:")
print(
    pd.crosstab(
        final_df["split"],
        final_df["final_label"]
    )
)

print("\nJumlah gambar berdasarkan status duplikasi:")
print(final_df["is_duplicate_group"].value_counts())

# Pastikan tidak ada path yang berulang
if final_df["image_path"].apply(normalize_path).duplicated().any():
    raise ValueError("Masih ditemukan path gambar yang berulang.")

# Pastikan semua gambar sudah memiliki split
if final_df["split"].isna().any():
    raise ValueError("Ada gambar yang belum memiliki split.")

# ============================================================
# 8. SIMPAN HASIL
# ============================================================

final_df.to_csv(OUTPUT_FILE, index=False)

print("\nFile berhasil disimpan:")
print(OUTPUT_FILE)

print("\nSELESAI.")
print("Gambar asli tidak dihapus atau dipindahkan.")
