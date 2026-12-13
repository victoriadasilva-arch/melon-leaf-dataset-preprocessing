# Melon Image Dataset Sources

## 1. Overview

The melon leaf image dataset used in the project **Rule Based System of Health Monitoring Melon Plants** was collected from five publicly available dataset sources.

The sources were selected to provide images representing healthy melon leaves and various abnormal plant conditions.

The collected datasets initially contained 1,875 images before label standardization, manual review, and duplicate removal.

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

- Platform: Kaggle
- Source: https://www.kaggle.com/datasets/binnassor89/melon-macronutrient-deficiency-dataset
- Displayed license: Apache 2.0
- Initial images: 200

Original categories:
- Health
- Calcium deficiency
- Nitrogen deficiency
- Potassium deficiency

The dataset provides images representing healthy melon leaves and leaves affected by different nutrient deficiencies.

For the standardized dataset, the health category was mapped to HEALTHY, while nutrient deficiency categories were mapped to ABNORMAL.

### 3.2 Melon 2

- Platform: Roboflow Universe
- Source: https://universe.roboflow.com/justmee/melon-2-urg6b
- License: CC BY 4.0
- Initial images: 408

The dataset was exported in COCO annotation format.

Original categories included:
- Healthy
- Downy Mildew
- Gemini Virus

The annotations were inspected and converted into image-level labels for the binary classification dataset.

Images without annotations and images containing multiple labels were reviewed separately.

### 3.3 Melon X

- Platform: Roboflow Universe
- Source: https://universe.roboflow.com/wan-jsno0/melon-x6toa
- License: CC BY 4.0
- Initial images: 431

The dataset contains six original categories:

- Healthy
- OK
- Alternaria Leaf Blight
- Downy Mildew
- Powdery Mildew
- Virus

The original categories were standardized into HEALTHY and ABNORMAL where their meanings were sufficiently established.

The OK category was not globally mapped to HEALTHY because its meaning was unclear.

### 3.4 Classification CVB3Q

- Platform: Roboflow Universe
- Source: https://universe.roboflow.com/ai2024-ssrrh/classification-cvb3q
- License: CC BY 4.0
- Initial images: 409

The dataset was provided with COCO annotation files.

Original categories included:
- Healthy
- Alternaria Leaf Blight
- Downy Mildew
- Powdery Mildew
- Virus

The image-level labels were extracted from the annotations and standardized into the two final classes.

### 3.5 Plant

- Platform: Roboflow Universe
- Source: https://universe.roboflow.com/651413014-5uq33/plant-yfnjv
- License: CC BY 4.0
- Initial images: 427

Original categories included:
- Healthy
- Alternaria Leaf Blight
- Downy Mildew
- Powdery Mildew
- Virus

The original labels were standardized into HEALTHY and ABNORMAL.

This source was also used as the retained representative source for 23 exact duplicate groups with conflicting labels against the Melon X dataset.

## 4. Dataset Integration

The five datasets were consolidated through a common preprocessing workflow.

The integration process included:

1. Inspecting the original directory structures and annotation formats.
2. Standardizing the original categories.
3. Reviewing ambiguous and missing annotations.
4. Detecting exact duplicate images.
5. Resolving identified label conflicts.
6. Selecting representative images from duplicate groups.
7. Combining the retained images into a final dataset.

The original datasets were preserved separately from the final processed dataset.

## 5. Licensing and Attribution Considerations

The license information above reflects the licenses displayed during dataset collection.

Before redistributing the combined dataset, the original source terms should be checked again.

In particular:

- Retain the original source names and URLs.
- Provide appropriate attribution for CC BY 4.0 datasets.
- Check the applicable Apache 2.0 conditions for the Kaggle source.
- Do not assume that combining datasets removes their individual licensing obligations.
- Confirm whether redistribution of the downloaded image files is permitted.

## 6. Final Dataset Reference

After preprocessing, the five sources contributed to a final dataset of 1,513 image records.

| Final Class | Images |
|---|---:|
| HEALTHY | 712 |
| ABNORMAL | 801 |
| **Total** | **1,513** |

For detailed preprocessing methodology and validation results, refer to:

- [Preprocessing Report](preprocessing_report.md)
