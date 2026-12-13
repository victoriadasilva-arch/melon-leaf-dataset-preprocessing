
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR,
    "duplicate_report_v2.csv"
)

OUTPUT_ALL = os.path.join(
    BASE_DIR,
    "duplicate_group_audit.csv"
)

OUTPUT_REVIEW = os.path.join(
    BASE_DIR,
    "duplicate_groups_need_review.csv"
)

print("=" * 70)
print("AUDIT DUPLICATE GROUPS")
print("=" * 70)

if not os.path.exists(INPUT_FILE):
    raise FileNotFoundError(INPUT_FILE)

df = pd.read_csv(INPUT_FILE)

# Normalize text values
for col in [
    "label_review_needed",
    "cross_split",
    "candidate_to_keep"
]:
    df[col] = df[col].astype(str).str.strip().str.upper()

# Create summary for each duplicate group
records = []

for group_id, group in df.groupby("duplicate_group"):

    records.append({
        "duplicate_group": group_id,
        "total_images": len(group),

        "sha256": group["sha256"].iloc[0],

        "datasets": " | ".join(
            sorted(group["dataset"].unique())
        ),

        "splits": " | ".join(
            sorted(group["split_original"].unique())
        ),

        "source_labels": " | ".join(
            sorted(group["label_from_source"].unique())
        ),

        "all_labels": " | ".join(
            sorted(group["all_labels_in_group"].unique())
        ),

        "label_review_needed": (
            "YES"
            if (group["label_review_needed"] == "YES").any()
            else "NO"
        ),

        "cross_split": (
            "YES"
            if (group["cross_split"] == "YES").any()
            else "NO"
        ),

        "candidate_count": (
            group["candidate_to_keep"] == "YES"
        ).sum(),

        "candidate_path": " | ".join(
            group.loc[
                group["candidate_to_keep"] == "YES",
                "path"
            ].astype(str)
        ),

        "all_paths": " | ".join(
            group["path"].astype(str)
        )
    })

audit = pd.DataFrame(records)

# Save complete group audit
audit.to_csv(
    OUTPUT_ALL,
    index=False,
    encoding="utf-8-sig"
)

# Select groups requiring review
review = audit[
    (audit["label_review_needed"] == "YES") |
    (audit["cross_split"] == "YES") |
    (audit["candidate_count"] != 1)
].copy()

review.to_csv(
    OUTPUT_REVIEW,
    index=False,
    encoding="utf-8-sig"
)

# Summary
print("\nRINGKASAN KELOMPOK")
print("-" * 70)

print("Total duplicate groups:", len(audit))

print(
    "Groups needing label review:",
    (audit["label_review_needed"] == "YES").sum()
)

print(
    "Groups across different splits:",
    (audit["cross_split"] == "YES").sum()
)

print(
    "Groups without exactly one candidate:",
    (audit["candidate_count"] != 1).sum()
)

print(
    "Groups with exactly one candidate:",
    (audit["candidate_count"] == 1).sum()
)

print("\nDISTRIBUSI JUMLAH GAMBAR PER KELOMPOK:")
print(audit["total_images"].value_counts().sort_index())

print("\n" + "=" * 70)
print("FILE BERHASIL DIBUAT")
print("=" * 70)

print("1.", OUTPUT_ALL)
print("2.", OUTPUT_REVIEW)

print("\n10 KELOMPOK PERTAMA YANG PERLU REVIEW:")

if len(review) > 0:
    print(
        review[
            [
                "duplicate_group",
                "total_images",
                "source_labels",
                "label_review_needed",
                "cross_split",
                "candidate_count"
            ]
        ].head(10).to_string(index=False)
    )
else:
    print("Tidak ada kelompok yang memerlukan review.")

print("\nAUDIT SELESAI")
