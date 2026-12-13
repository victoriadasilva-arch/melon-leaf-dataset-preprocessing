
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE = os.path.join(
    BASE_DIR,
    "duplicate_report_v2.csv"
)

if not os.path.exists(FILE):
    raise FileNotFoundError(
        f"File tidak ditemukan: {FILE}"
    )

df = pd.read_csv(FILE)

print("=" * 70)
print("DUPLICATE REPORT INSPECTION")
print("=" * 70)

print("\nTOTAL ROWS:")
print(len(df))

print("\nKOLOM YANG TERSEDIA:")
for i, col in enumerate(df.columns, start=1):
    print(f"{i}. {col}")

print("\n5 BARIS PERTAMA:")
print(df.head(5).to_string(index=False))

print("\nINFORMASI DATA:")
print(df.info())

print("\nJUMLAH NILAI UNIK PER KOLOM:")
for col in df.columns:
    print(f"\n{col}:")
    print("Jumlah nilai unik:", df[col].nunique(dropna=True))
    print("Jumlah kosong:", df[col].isna().sum())

print("\n" + "=" * 70)
print("INSPEKSI SELESAI")
print("=" * 70)
