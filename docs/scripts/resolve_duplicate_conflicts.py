
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR,
    "duplicate_report_v2.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "duplicate_conflict_resolution.csv"
)

df = pd.read_csv(INPUT_FILE)

print("=" * 70)
print("RESOLUSI KONFLIK DUPLIKASI")
print("=" * 70)

records = []

for group_id, group in df.groupby("duplicate_group"):

    labels = set(
        group["label_from_source"].astype(str).str.strip()
    )

    datasets = set(
        group["dataset"].astype(str).str.strip()
    )

    # Resolve only exact Wan OK + Plant Healthy pairs
    if labels == {"OK", "Melon_Healthy"} and datasets == {
        "03_Roboflow_Wan",
        "05_Roboflow_Plant"
    }:

        plant_rows = group[
            group["dataset"] == "05_Roboflow_Plant"
        ]

        wan_rows = group[
            group["dataset"] == "03_Roboflow_Wan"
        ]

        # Require exactly one image from each dataset
        if len(plant_rows) != 1 or len(wan_rows) != 1:
            raise ValueError(
                f"Group {group_id}: pola pasangan tidak sesuai."
            )

        # Verify that the SHA256 hashes are identical
        if group["sha256"].nunique() != 1:
            raise ValueError(
                f"Group {group_id}: hash tidak identik."
            )

        plant = plant_rows.iloc[0]
        wan = wan_rows.iloc[0]

        records.append({
            "duplicate_group": group_id,
            "sha256": plant["sha256"],
            "final_label": "HEALTHY",
            "keep_path": plant["path"],
            "keep_dataset": plant["dataset"],
            "keep_original_split": plant["split_original"],
            "remove_duplicate_path": wan["path"],
            "remove_duplicate_dataset": wan["dataset"],
            "remove_original_split": wan["split_original"],
            "resolution_reason": (
                "Exact duplicate; Plant source explicitly labels "
                "the image as Melon_Healthy."
            )
        })

result = pd.DataFrame(records)

if len(result) != 23:
    raise ValueError(
        f"Expected 23 resolved groups, found {len(result)}. "
        "Tidak ada file keputusan yang disimpan."
    )

result = result.sort_values("duplicate_group")

result.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nJumlah kelompok yang berhasil diidentifikasi:", len(result))
print("Label final seluruh kelompok: HEALTHY")

print("\nRincian split gambar yang dipertahankan:")
print(
    result["keep_original_split"]
    .value_counts()
    .to_string()
)

print("\n10 KEPUTUSAN PERTAMA:")
print(
    result[
        [
            "duplicate_group",
            "final_label",
            "keep_dataset",
            "keep_original_split"
        ]
    ].head(10).to_string(index=False)
)

print("\nFile resolusi disimpan:")
print(OUTPUT_FILE)

print("\nSELESAI. Tidak ada gambar asli yang dihapus.")
