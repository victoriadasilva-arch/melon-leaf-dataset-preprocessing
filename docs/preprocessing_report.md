# Melon Leaf Image Dataset Preprocessing Report

## 1. Introduction

This document describes the dataset collection, preprocessing, validation, and preparation procedures conducted for the project **Rule Based System of Health Monitoring Melon Plants**.

The image dataset preparation aims to organize melon leaf images into two main categories: HEALTHY and ABNORMAL. The prepared dataset will support the image classification component of the overall melon plant health monitoring system.

The preprocessing workflow focuses on improving dataset consistency, reducing exact duplicate images, standardizing labels, and preparing structured training, validation, and testing directories.

CNN model training and evaluation are outside the scope of this preprocessing work and will be handled by the modeling team.

---

## 2. Dataset Collection

Five publicly available datasets were collected from Kaggle and Roboflow Universe.

| No. | Dataset Source | Initial Images |
|---|---|---:|
| 1 | Melon Macronutrient Deficiency Dataset (Kaggle) | 200 |
| 2 | Melon 2 (Roboflow) | 408 |
| 3 | Melon X (Roboflow) | 431 |
| 4 | Classification CVB3Q (Roboflow) | 409 |
| 5 | Plant (Roboflow) | 427 |
| | **Total** | **1,875** |

### 2.1 Dataset Sources

1. **Kaggle – Melon Macronutrient Deficiency Dataset**  
   https://www.kaggle.com/datasets/binnassor89/melon-macronutrient-deficiency-dataset

2. **Roboflow – Melon 2**  
   https://universe.roboflow.com/justmee/melon-2-urg6b

3. **Roboflow – Melon X**  
   https://universe.roboflow.com/wan-jsno0/melon-x6toa

4. **Roboflow – Classification CVB3Q**  
   https://universe.roboflow.com/ai2024-ssrrh/classification-cvb3q

5. **Roboflow – Plant**  
   https://universe.roboflow.com/651413014-5uq33/plant-yfnjv

The Kaggle dataset displayed an Apache 2.0 license, while the four Roboflow datasets were identified as CC BY 4.0 during collection. Original source attribution and applicable redistribution conditions must be retained.

---

## 3. Initial Dataset Inspection

The collected datasets used different directory structures, label conventions, and annotation formats.

Initial inspection was conducted to:

- Count images in each dataset and split.
- Identify image formats and directory structures.
- Check whether image files could be opened.
- Inspect annotation files, particularly COCO JSON files.
- Identify images without annotations and images with multiple labels.

All 1,875 collected images were successfully opened during the initial integrity check. No broken or empty image files were identified.

For object detection datasets, COCO annotations were inspected to determine image-level labels. Annotation counts were distinguished from image counts because one image could contain multiple bounding-box annotations.

---

## 4. Label Standardization

The original datasets used different class names, including:

- Healthy
- Downy Mildew
- Powdery Mildew
- Virus
- Alternaria Leaf Blight
- Calcium Deficiency
- Nitrogen Deficiency
- Potassium Deficiency
- Other source-specific categories

To create a consistent image classification dataset, the original labels were standardized into two categories:

- **HEALTHY**
- **ABNORMAL**

Healthy source labels were mapped to HEALTHY, while disease and applicable nutrient-deficiency labels were mapped to ABNORMAL.

The ABNORMAL category represents a broader unhealthy-condition category. Nutrient deficiencies are not necessarily infectious plant diseases, so this distinction should be considered when interpreting the classification results.

Images with ambiguous, missing, or conflicting annotations were assigned for further review rather than being automatically classified.

---

## 5. Manual Label Review

A manual review process was conducted for images that could not be confidently assigned a standardized label through automatic conversion.

The review covered:

- Images without annotations.
- Images with multiple or conflicting labels.
- Images requiring visual confirmation.

A total of 48 images required manual review.

| Review Result | Images |
|---|---:|
| HEALTHY | 31 |
| ABNORMAL | 11 |
| EXCLUDE | 6 |
| **Total** | **48** |

The six excluded images were removed from the final labeled dataset.

After manual review and label standardization, the dataset contained:

| Label | Images |
|---|---:|
| HEALTHY | 842 |
| ABNORMAL | 1,027 |
| **Total** | **1,869** |

---

## 6. Duplicate Image Detection

Duplicate detection was performed using the SHA256 hashing algorithm.

SHA256 generates a hash value for each image file. Files with identical SHA256 hash values were identified as exact duplicates.

The initial integrity check confirmed that all 1,875 collected images could be opened. The subsequent duplicate analysis processed the collected images and produced the following results:

| Metric | Result |
|---|---:|
| Images processed in duplicate analysis | 1,875 |
| Unique images by exact hash | 1,519 |
| Exact duplicate groups | 231 |
| Additional duplicate copies | 356 |
| Groups with label conflicts | 23 |
| Groups appearing across multiple splits | 79 |

This process focused on exact file-level duplicates. Visually similar images with different file contents were not comprehensively detected.

---

## 7. Duplicate Label Conflict Resolution

During duplicate inspection, 23 duplicate groups were identified with inconsistent labels.

These conflicts involved identical images from two Roboflow sources:

- Roboflow Melon X: OK
- Roboflow Plant: Melon_Healthy

After inspecting the source labels, HEALTHY was selected as the final label for these 23 groups.

The corresponding Roboflow Plant copies were retained as the representative images.

This decision was applied only to the identified duplicate groups. The OK label from Roboflow Melon X was not globally converted into HEALTHY because its meaning was not sufficiently established.

The original source images were preserved. Conflict resolution was recorded in a separate report without deleting or modifying the original files.

---

## 8. Dataset Deduplication

After label conflict resolution, one representative image was selected from each exact duplicate group.

The deduplication process retained:

- 1,282 images that were not part of duplicate groups.
- 231 representative images selected from duplicate groups.

The resulting dataset contained:

**1,513 unique image records.**

| Label | Final Images |
|---|---:|
| HEALTHY | 712 |
| ABNORMAL | 801 |
| **Total** | **1,513** |

Original source images were not deleted or moved. The final dataset was created as a separate collection.

---

## 9. Dataset Splitting

The deduplicated dataset was divided into three subsets using stratified splitting.

The target distribution was approximately:

- 80% Training
- 10% Validation
- 10% Testing

Stratification was used to maintain the class distribution across the three subsets.

| Split | HEALTHY | ABNORMAL | Total |
|---|---:|---:|---:|
| Training | 569 | 641 | 1,210 |
| Validation | 71 | 80 | 151 |
| Testing | 72 | 80 | 152 |
| **Total** | **712** | **801** | **1,513** |

Before splitting, exact duplicate images were consolidated so that only one representative image from each duplicate group was retained. The dataset was then randomly divided into training, validation, and testing subsets using stratified sampling. This helps prevent identical image files from appearing across different subsets.

The resulting dataset is organized into separate directories for each split and class.

The testing subset is kept separate from training and validation data for subsequent model evaluation by the modeling team.

---

## 10. Final Dataset Validation

After dataset splitting and copying, a final integrity validation was performed.

The validation checked:

- Whether all image paths existed.
- Whether image files could be opened.
- Whether any broken images remained.
- Whether exact duplicate SHA256 hashes remained.
- Whether the final image and label counts were consistent.

### Validation Results

| Validation Metric | Result |
|---|---:|
| Total dataset records | 1,513 |
| Successfully opened images | 1,513 |
| Missing image paths | 0 |
| Broken images | 0 |
| Unique SHA256 hashes | 1,513 |
| Remaining exact duplicate groups | 0 |

The final validation was successful. All 1,513 records matched valid image files, and no exact duplicate hashes remained.

---

## 11. Automated Image Quality Audit

An automated image quality audit was conducted to identify images that might require additional visual inspection.

The audit considered image resolution, brightness, and blur-related indicators.

The results were:

| Audit Status | Images |
|---|---:|
| OK | 1,453 |
| REVIEW | 60 |
| **Total** | **1,513** |

The 60 flagged images were categorized by the following indicators:

| Flag Reason | Images |
|---|---:|
| Possibly blurry | 40 |
| Very bright | 18 |
| Very dark | 2 |
| **Total** | **60** |

These indicators are heuristic signals and do not automatically establish that an image is unusable.

No images were automatically removed based on the audit results. Individual visual inspection of the flagged images remains a possible follow-up task for the modeling team.

---

## 12. Final Dataset Packaging

The final image dataset was copied into a structured directory named `Melon_CNN_Dataset`.

The directory structure is:

```text
Melon_CNN_Dataset/
│
├── train/
│   ├── HEALTHY/
│   └── ABNORMAL/
│
├── valid/
│   ├── HEALTHY/
│   └── ABNORMAL/
│
├── test/
│   ├── HEALTHY/
│   └── ABNORMAL/
│
├── cnn_dataset_manifest.csv
└── DATASET_README.txt
```

A dataset manifest was also generated to record the following information for each image:

- Dataset split.
- Standardized label.
- Image filename.
- Relative path within the final dataset.
- Original source image path.
- Label source.

The manifest contains 1,513 image records and can be used for dataset traceability.

---

## 13. Limitations and Considerations

Several limitations should be considered when using the prepared dataset:

1. **Multiple data sources:** Images were collected from different datasets and may vary in lighting, background, image quality, framing, and acquisition conditions.

2. **Broad abnormal category:** ABNORMAL combines multiple types of diseases and nutrient deficiencies. It does not represent a single disease category.

3. **Annotation differences:** Original datasets used different labeling conventions and annotation formats. Standardization and manual review were applied to improve consistency.

4. **Exact duplicate detection:** SHA256 detects identical files but does not identify all visually similar images.

5. **Image quality review:** Sixty images were flagged by automated heuristics and have not all undergone individual visual inspection.

6. **Dataset size and diversity:** The dataset contains 1,513 images from five sources. Its suitability and generalization capability must be assessed during subsequent model development.

---

## 14. Conclusion

The dataset preparation workflow successfully consolidated five publicly available melon image datasets into a structured binary image classification dataset.

Starting from 1,875 collected images, the process included label standardization, manual review, exact duplicate detection, conflict resolution, deduplication, stratified splitting, integrity validation, quality auditing, and dataset packaging.

The final dataset contains 1,513 images:

- 712 HEALTHY images.
- 801 ABNORMAL images.

The dataset has been organized into training, validation, and testing subsets and is ready to be handed over to the modeling team for subsequent image classification experiments.

This report documents the dataset preparation process and provides a basis for reproducibility and further development within the melon plant health monitoring project.
