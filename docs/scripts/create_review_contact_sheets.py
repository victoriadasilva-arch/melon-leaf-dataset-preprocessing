import os
import csv
import math
from PIL import Image, ImageOps, ImageDraw, ImageFont

# Jalankan script ini dari folder utama Melon_Dataset_Collection.
REPORT_FILE = "label_conversion_report.csv"
OUTPUT_DIR = "review_contact_sheets"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}

THUMB_W = 240
THUMB_H = 190
CELL_W = 270
CELL_H = 250
COLUMNS = 3
IMAGES_PER_PAGE = 15


def load_report():
    if not os.path.exists(REPORT_FILE):
        raise FileNotFoundError(
            f"Tidak menemukan {REPORT_FILE}. "
            "Pastikan script berada di folder utama Melon_Dataset_Collection."
        )

    with open(REPORT_FILE, "r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def resolve_image_path(relative_path):
    # CSV menggunakan backslash Windows; normpath menyesuaikan OS yang dipakai.
    return os.path.normpath(relative_path)


def get_font(size=14):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except Exception:
        return ImageFont.load_default()


def make_contact_sheet(records, title, output_prefix, index_rows):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    total_pages = max(1, math.ceil(len(records) / IMAGES_PER_PAGE))

    for page in range(total_pages):
        page_records = records[
            page * IMAGES_PER_PAGE:(page + 1) * IMAGES_PER_PAGE
        ]

        rows = math.ceil(len(page_records) / COLUMNS)
        header_h = 70
        sheet = Image.new(
            "RGB",
            (COLUMNS * CELL_W, header_h + rows * CELL_H),
            "white"
        )
        draw = ImageDraw.Draw(sheet)
        draw.text((15, 12), title, fill="black", font=get_font(22))
        draw.text(
            (15, 42),
            f"Halaman {page + 1}/{total_pages} | "
            f"{len(page_records)} gambar pada halaman ini",
            fill="black",
            font=get_font(13)
        )

        for position, record in enumerate(page_records):
            global_number = page * IMAGES_PER_PAGE + position + 1
            col = position % COLUMNS
            row = position // COLUMNS
            x = col * CELL_W
            y = header_h + row * CELL_H

            image_path = resolve_image_path(record["image_path"])
            label = record.get("original_label", "")
            status = record.get("status", "")

            try:
                with Image.open(image_path) as source:
                    image = ImageOps.exif_transpose(source).convert("RGB")
                    image.thumbnail((THUMB_W, THUMB_H))
                    canvas = Image.new("RGB", (THUMB_W, THUMB_H), "#eeeeee")
                    paste_x = (THUMB_W - image.width) // 2
                    paste_y = (THUMB_H - image.height) // 2
                    canvas.paste(image, (paste_x, paste_y))
                    sheet.paste(canvas, (x + 15, y + 5))
            except Exception as exc:
                draw.rectangle(
                    (x + 15, y + 5, x + 15 + THUMB_W, y + 5 + THUMB_H),
                    fill="#ffdddd"
                )
                draw.text(
                    (x + 25, y + 80),
                    "GAGAL MEMBUKA GAMBAR",
                    fill="red",
                    font=get_font(12)
                )
                print("Gagal membuka:", image_path, "-", exc)

            filename = record["filename"]
            draw.text(
                (x + 15, y + 202),
                f"ID {global_number} | {filename[:32]}",
                fill="black",
                font=get_font(12)
            )
            draw.text(
                (x + 15, y + 222),
                f"Label COCO: {label or 'NONE'}",
                fill="#333333",
                font=get_font(11)
            )

            index_rows.append({
                "review_group": output_prefix,
                "review_id": global_number,
                "filename": filename,
                "original_label": label,
                "status": status,
                "image_path": record["image_path"],
            })

        output_path = os.path.join(
            OUTPUT_DIR, f"{output_prefix}_page_{page + 1}.jpg"
        )
        sheet.save(output_path, quality=92)
        print("Dibuat:", output_path)


def main():
    records = load_report()

    no_annotation = [
        row for row in records if row["status"] == "NO_ANNOTATION"
    ]
    mixed = [
        row for row in records
        if row["status"] == "MIXED_HEALTHY_ABNORMAL"
    ]

    print("NO_ANNOTATION:", len(no_annotation))
    print("MIXED:", len(mixed))

    index_rows = []

    make_contact_sheet(
        no_annotation,
        "REVIEW 45 GAMBAR - TANPA ANOTASI",
        "no_annotation",
        index_rows
    )

    make_contact_sheet(
        mixed,
        "REVIEW 3 GAMBAR - DOWNY MILDEW + HEALTHY",
        "mixed",
        index_rows
    )

    index_path = os.path.join(OUTPUT_DIR, "review_image_index.csv")
    with open(index_path, "w", newline="", encoding="utf-8-sig") as f:
        fields = [
            "review_group", "review_id", "filename",
            "original_label", "status", "image_path"
        ]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(index_rows)

    print("\nSelesai.")
    print("Buka folder:", OUTPUT_DIR)
    print("File index:", index_path)
    print("Tidak ada gambar yang diubah atau dipindahkan.")


if __name__ == "__main__":
    main()
