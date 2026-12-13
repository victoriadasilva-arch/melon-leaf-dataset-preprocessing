# Melon Image Dataset Sources

## 1. Overview

The melon leaf image dataset used in the project **Rule Based System of Health Monitoring Melon Plants** was collected from five publicly available dataset sources.

The sources were selected to provide images representing healthy melon leaves and various abnormal plant conditions, including diseases and nutrient deficiencies.

The collected datasets initially contained 1,875 images before label standardization, manual review, and duplicate removal.

The images from these sources were combined and processed into a binary classification dataset consisting of two categories: HEALTHY and ABNORMAL.

## 2. Dataset Source Summary

| No. | Dataset Name | Platform | Initial Images | License |
|---|---|---|---:|---|
| 1 | Melon Macronutrient Deficiency Dataset | Kaggle | 200 | Apache 2.0 (displayed) |
| 2 | Melon 2 | Roboflow Universe | 408 | CC BY 4.0 |
| 3 | Melon X | Roboflow Universe | 431 | CC BY 4.0 |
| 4 | Classification CVB3Q | Roboflow Universe | 409 | CC BY 4.0 |
| 5 | Plant | Roboflow Universe | 427 | CC BY 4.0 |
| | **Total** | | **1,875** | |

## 3. Individual Dataset Information

### 3.1 Melon Macronutrient Deficiency Dataset

- **Platform:** Kaggle
- **Publisher/Account:** binnassor89
- **Source:** https://www.kaggle.com/datasets/binnassor89/melon-macronutrient-deficiency-dataset
- **Displayed License:** Apache 2.0
- **Initial Images:** 200

Original categories:

- Health
- Calcium deficiency
- Nitrogen deficiency
- Potassium deficiency

The dataset provides images representing healthy melon leaves and leaves affected by different nutrient deficiencies.

For the standardized dataset, the Health category was mapped to HEALTHY, while nutrient deficiency categories were mapped to ABNORMAL.

### 3.2 Melon 2

- **Platform:** Roboflow Universe
- **Publisher/Account:** justmee
- **Source:** https://universe.roboflow.com/justmee/melon-2-urg6b
- **License:** CC BY 4.0
- **Initial Images:** 408

The dataset was exported in COCO annotation format.

Original categories included:

- Healthy
- Downy Mildew
- Gemini Virus

The annotations were inspected and converted into image-level labels for the binary classification dataset.

Images without annotations and images containing multiple labels were reviewed separately before label assignment.

### 3.3 Melon X

- **Platform:** Roboflow Universe
- **Publisher/Account:** wan-jsno0
- **Source:** https://universe.roboflow.com/wan-jsno0/melon-x6toa
- **License:** CC BY 4.0
- **Initial Images:** 431

The dataset contains six original categories:

- Healthy
- OK
- Alternaria Leaf Blight
- Downy Mildew
- Powdery Mildew
- Virus

The original categories were standardized into HEALTHY and ABNORMAL where their meanings were sufficiently established.

The OK category was not globally mapped to HEALTHY because its meaning was unclear. Images with this label were handled through duplicate inspection and manual review where applicable.

### 3.4 Classification CVB3Q

- **Platform:** Roboflow Universe
- **Publisher/Account:** ai2024-ssrrh
- **Source:** https://universe.roboflow.com/ai2024-ssrrh/classification-cvb3q
- **License:** CC BY 4.0
- **Initial Images:** 409

The dataset was provided with COCO annotation files.

Original categories included:

- Healthy
- Alternaria Leaf Blight
- Downy Mildew
- Powdery Mildew
- Virus

The annotations were inspected and converted into image-level labels. Healthy images were mapped to HEALTHY, while images representing disease conditions were mapped to ABNORMAL.

### 3.5 Plant

- **Platform:** Roboflow Universe
- **Publisher/Account:** 651413014-5uq33
- **Source:** https://universe.roboflow.com/651413014-5uq33/plant-yfnjv
- **License:** CC BY 4.0
- **Initial Images:** 427

The dataset contains five original categories:

- Melon_Alternatia leaf blight
- Melon_Downy mildew
- Melon_Healthy
- Melon_Powdery mildew
- Melon_Virus

The original categories were standardized into HEALTHY and ABNORMAL for the binary classification dataset.

## 4. Label Standardization

The original labels from the five datasets were standardized into two main categories:

| Standardized Label | Description |
|---|---|
| HEALTHY | Images labeled as healthy melon leaves |
| ABNORMAL | Images representing diseases or nutrient deficiencies |

The standardization process considered the original class names and annotation information.

Ambiguous labels, missing annotations, and images with multiple labels were not automatically assigned without inspection.

## 5. Dataset Review and Deduplication

After label standardization, the collected images underwent additional inspection and preprocessing.

The process included:

1. Reviewing images without annotations.
2. Reviewing images with multiple labels.
3. Creating a master label dataset.
4. Detecting exact duplicate images using SHA256 hashing.
5. Inspecting duplicate groups with conflicting labels.
6. Resolving identified label conflicts.
7. Removing additional duplicate copies while retaining representative images.

During duplicate conflict resolution, 23 groups containing the labels OK and Melon_Healthy from the Wan and Plant datasets were reviewed. The Plant dataset images were retained and assigned the HEALTHY label for these groups.

The deduplication process retained one representative image from each exact duplicate group.

## 6. Final Dataset Summary

After label standardization, manual review, duplicate resolution, and deduplication, the final dataset contained 1,513 unique images.

| Category | Number of Images |
|---|---:|
| HEALTHY | 712 |
| ABNORMAL | 801 |
| **Total** | **1,513** |

### Dataset Split

The final dataset was divided into training, validation, and testing sets using stratified sampling with an 80:10:10 ratio.

| Split | HEALTHY | ABNORMAL | Total |
|---|---:|---:|---:|
| Training | 569 | 641 | 1,210 |
| Validation | 71 | 80 | 151 |
| Testing | 72 | 80 | 152 |
| **Total** | **712** | **801** | **1,513** |

## 7. Licensing and Attribution

The original images were collected from five publicly available datasets with their respective licenses as displayed on the source platforms.

The licensing information recorded for each source is:

- Melon Macronutrient Deficiency Dataset: Apache License 2.0 (displayed on Kaggle).
- Melon 2: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Melon X: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Classification CVB3Q: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Plant: Creative Commons Attribution 4.0 International (CC BY 4.0).

For the CC BY 4.0 datasets, attribution should identify the original source and publisher, include the source link and license link, and indicate that modifications were made.

The dataset was modified through image collection, label standardization, manual review, duplicate removal, and dataset splitting.

CC BY 4.0 license information:
https://creativecommons.org/licenses/by/4.0/

Apache License 2.0 information:
https://www.apache.org/licenses/LICENSE-2.0

The original source licenses remain applicable to their respective images. This combined dataset should not be interpreted as having a single new license that replaces the original licenses.

Before publicly redistributing the complete image collection, the applicable license terms and any additional source-specific conditions should be checked.

## 8. Notes and Limitations

- The dataset combines images from multiple publicly available sources.
- The original datasets may differ in image quality, annotation format, and collection conditions.
- The HEALTHY and ABNORMAL labels represent broad image-level categories and do not identify every specific plant condition.
- The ABNORMAL category includes both disease symptoms and nutrient deficiencies.
- Exact duplicate detection was performed using SHA256 hashing. Visually similar images with different file contents may still exist.
- The final dataset is intended to support the image classification component of the melon plant health monitoring project.

## 9. Conclusion

The five source datasets were combined and processed into a standardized melon leaf image dataset containing 1,513 unique images.

The final dataset consists of HEALTHY and ABNORMAL categories and is organized into training, validation, and testing sets.

This documentation records the original dataset sources, label standardization process, deduplication procedures, final dataset distribution, and licensing information for reference and attribution.
