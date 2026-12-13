# Melon Leaf Dataset Preprocessing

**Project:** Rule Based System of Health Monitoring Melon Plants

## Overview

This repository documents the collection, preprocessing, validation, and preparation of melon leaf image datasets for the project *Rule Based System of Health Monitoring Melon Plants*.

The dataset preparation process focuses on organizing melon leaf images into two main categories: **HEALTHY** and **ABNORMAL**.

The prepared image dataset is intended to support the image classification component of the overall plant health monitoring system.

## Project Scope

The work documented in this repository includes:

- Dataset collection from multiple sources.
- Dataset inspection and validation.
- Label standardization.
- Manual label review.
- Duplicate image detection and resolution.
- Dataset deduplication.
- Training, validation, and testing split preparation.
- Image quality auditing.
- Final dataset packaging and documentation.

CNN model training and evaluation are handled separately by the modeling team.

## Final Dataset Summary

| Category | Number of Images |
|---|---:|
| HEALTHY | 712 |
| ABNORMAL | 801 |
| **Total** | **1,513** |

### Dataset Split

| Split | HEALTHY | ABNORMAL | Total |
|---|---:|---:|---:|
| Training | 569 | 641 | 1,210 |
| Validation | 71 | 80 | 151 |
| Testing | 72 | 80 | 152 |
| **Total** | **712** | **801** | **1,513** |

## Repository Structure

```text
melon-leaf-dataset-preprocessing/
│
├── README.md
│
└── docs/
    ├── preprocessing_report.md
    ├── dataset_sources.md
    └── scripts/
        └── README.md
```

## Documentation

- [Preprocessing Report](docs/preprocessing_report.md)
- [Dataset Sources and Licensing](docs/dataset_sources.md)
- [Scripts Documentation](docs/scripts/README.md)

## Notes

The final dataset was prepared through label standardization, manual review, exact duplicate removal, dataset splitting, and file integrity validation.

The dataset contains images collected from multiple sources. Source attribution and licensing requirements should be respected when using or redistributing the data.
