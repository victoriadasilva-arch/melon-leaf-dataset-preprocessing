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

- **Platform:** Kaggle
- **Source:** https://www.kaggle.com/datasets/binnassor89/melon-macronutrient-deficiency-dataset
- **Displayed license:** Apache 2.0
- **Initial images:** 200

Original categories:

- Health
- Calcium deficiency
- Nitrogen deficiency
- Potassium deficiency

The dataset provides images representing healthy melon leaves and leaves affected by different nutrient deficiencies.

For the standardized dataset, the Health category was mapped to HEALTHY, while nutrient deficiency categories were mapped to ABNORMAL.

### 3.2 Melon 2

- **Platform:** Roboflow Universe
- **Source:** https://universe.roboflow.com/justmee/melon-2-urg6b
- **License:** CC BY 4.0
- **Initial images:** 408

The dataset was exported in COCO annotation format.

Original categories included:

- Healthy
- Downy Mildew
- Gemini Virus

The annotations were inspected and converted into image-level labels for the binary classification dataset.

Images without annotations and images containing multiple labels were reviewed separately before label assignment.

### 3.3 Melon X

- **Platform:** Roboflow Universe
- **Source:** https://universe.roboflow.com/wan-jsno0/melon-x6toa
- **License:** CC BY 4.0
- **Initial images:** 431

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
- **Source:** https://universe.roboflow.com/ai2024-ssrrh/classification-cvb3q
- **License:** CC BY 4.0
- **Initial images:** 409

The dataset was provided with COCO annotation files.

Original categories included:

- Healthy
- Alternaria Leaf Blight
- Downy Mildew
-
