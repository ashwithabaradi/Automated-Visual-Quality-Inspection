<div align="center">

# 🔍 Automated Visual Quality Inspection System

**A preprocessing pipeline that turns raw industrial product images into a clean, standardized dataset for deep learning–based defect detection.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Arrays-013243?logo=numpy&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![Dataset](https://img.shields.io/badge/Dataset-MVTec%20AD-success)
![Status](https://img.shields.io/badge/Status-Preprocessing%20Complete-brightgreen)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Dataset](#-dataset)
- [Tech Stack](#-tech-stack)
- [Preprocessing Pipeline](#-preprocessing-pipeline)
- [Results](#-results)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Verifying the Preprocessing](#-verifying-the-preprocessing)
- [Roadmap](#-roadmap)
- [Project Status](#-project-status)

---

## 🎯 Overview

Manufacturers need to catch defective products quickly and consistently. This project builds the **data foundation** for an automated inspection system using Python, Computer Vision, and Deep Learning.

The goal is a reliable, reproducible preprocessing pipeline that prepares industrial images for **detecting** and **localizing** manufacturing defects.

---

## 🗂 Dataset

This project uses the **[MVTec Anomaly Detection (MVTec AD)](https://www.mvtec.com/company/research/datasets/mvtec-ad)** dataset, which contains defect-free and defective images across multiple industrial product categories.

**Total categories: 15**

| | | | | |
|---|---|---|---|---|
| 🍾 Bottle | 🪥 Toothbrush | 🌰 Hazelnut | 🟫 Leather | 💊 Pill |
| 🤐 Zipper | 🔲 Tile | 🔌 Transistor | 🪵 Wood | 🔗 Cable |
| 💠 Capsule | 🧶 Carpet | #️⃣ Grid | 🔩 Metal Nut | 🪛 Screw |

### Structure of each category

| Folder | Contents |
|---|---|
| `train/good` | Defect-free training images |
| `test/good` | Defect-free testing images |
| `test/<defect_type>` | Images containing different defect types |
| `ground_truth/<defect_type>` | Pixel-level masks showing defect locations |

---

## 🛠 Tech Stack

| Purpose | Tools |
|---|---|
| Language | Python |
| Image processing | OpenCV |
| Numerical computing | NumPy, Pandas |
| Visualization | Matplotlib |
| Machine learning utilities | Scikit-learn |
| Development | Jupyter Notebook, Visual Studio Code |
| Version control | Git & GitHub |

---

## ⚙️ Preprocessing Pipeline

The full pipeline lives in [`preprocess.ipynb`](preprocess.ipynb).

```mermaid
flowchart LR
    A[Raw MVTec AD<br/>15 categories] --> B[1. Inspect]
    B --> C[2. Resize<br/>256×256]
    C --> D[3. Split<br/>80 / 20]
    D --> E[4. Normalize<br/>0–1]
    E --> F[5. Augment<br/>train only]
    F --> G[6. Process masks]
    G --> H[7. Save .npy arrays]
```

### 1️⃣ Dataset Inspection
- Identify and verify all 15 product categories
- Count training and testing images
- Check image dimensions and formats
- Detect corrupted or unreadable files
- Generate a dataset summary report

### 2️⃣ Image Resizing
- Resize every image to a fixed **256 × 256** resolution
- Use OpenCV's `INTER_AREA` interpolation
- Keep a consistent size across all categories

### 3️⃣ Dataset Splitting
The original defect-free training images are divided into:

| Set | Share |
|---|---|
| Training | 80% |
| Validation | 20% |

The original **test set is preserved** and kept completely separate from training and validation.

### 4️⃣ Image Preprocessing & Normalization
- Read images with OpenCV
- Convert from **BGR → RGB**
- Scale pixel values from **0–255 → 0–1**
- Store the arrays in NumPy `.npy` format

### 5️⃣ Data Augmentation
Applied to **training images only**, to improve generalization:

| Technique | Range |
|---|---|
| Random horizontal flip | – |
| Random rotation | ≈ ±10° |
| Random brightness adjustment | ≈ ±10% |

Original training images are kept alongside the augmented ones.

### 6️⃣ Ground-Truth Mask Processing
Masks preserve the defect localization information:
- Read in grayscale
- Resize to 256 × 256 using **nearest-neighbor interpolation** (keeps mask edges crisp)
- Convert to binary format (`0` and `255`)
- Store separately per defect category

### 7️⃣ NumPy Array Preparation
- Load the preprocessed training and validation images
- Save arrays separately for each product category
- Process **one category at a time** to keep memory usage low

---

## 📊 Results

All **15 categories** were processed successfully.

| Dataset | Images |
|---|---:|
| Training | 2,900 |
| Validation | 730 |
| **Total** | **3,630** |

> These counts represent defect-free training and validation images **before** any augmented images are added.

---

## 📁 Project Structure

```text
Quality_Inspection/
│
├── data/                    # Raw MVTec AD dataset (git-ignored)
│   └── mvtec_ad/
│       ├── bottle/
│       ├── toothbrush/
│       ├── hazelnut/
│       └── ... (15 categories)
│
├── processed/               # Preprocessed output (git-ignored)
│   ├── <category>/
│   └── arrays/              # .npy arrays
│
├── reports/                 # Tracked in Git
│   ├── dataset_summary.csv
│   ├── before_after.png
│   └── category_distribution.png
│
├── preprocess.ipynb         # Full preprocessing pipeline
├── README.md
└── .gitignore
```

> `data/`, `processed/`, and `venv/` are excluded from GitHub because of their size. The `reports/` folder **is** tracked.

---

## 🚀 Getting Started

**1. Clone the repository**
```bash
git clone <your-repo-url>
cd Quality_Inspection
```

**2. Create a virtual environment and install dependencies**
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install opencv-python numpy pandas matplotlib scikit-learn jupyter
```

**3. Download the dataset**
Download MVTec AD from the [official site](https://www.mvtec.com/company/research/datasets/mvtec-ad) and extract it to `data/mvtec_ad/`.

**4. Run the pipeline**
```bash
jupyter notebook preprocess.ipynb
```

---

## ✅ Verifying the Preprocessing

Not sure the data was really preprocessed? Check it three ways.

**1. Look at the reports**
Open `reports/before_after.png` to compare original and processed images, and `reports/dataset_summary.csv` for the counts.

**2. Check the folders**
```bash
ls processed/
ls processed/arrays/
```

**3. Check the arrays in Python**
```python
import numpy as np
from pathlib import Path

for f in sorted(Path("processed/arrays").glob("*.npy")):
    a = np.load(f)
    print(f"{f.name:35} shape={a.shape}  dtype={a.dtype}  "
          f"min={a.min():.2f}  max={a.max():.2f}")
```

What you should see:

| Check | Expected |
|---|---|
| Image shape | `(N, 256, 256, 3)` |
| Pixel range | min ≥ 0.0 and max ≤ 1.0 |
| dtype | `float32` / `float64` |
| Masks | only the values `0` and `255` |

If the shapes are 256 × 256 and values fall within 0–1, preprocessing worked.

---

## 🗺 Roadmap

- [x] Dataset inspection
- [x] Processing of all 15 categories
- [x] Image resizing
- [x] Training / validation splitting
- [x] Data augmentation
- [x] Ground-truth mask processing
- [x] Image normalization
- [x] NumPy array preparation
- [ ] CNN-based anomaly detection
- [ ] Training and validation of deep learning models
- [ ] Reconstruction-based anomaly detection
- [ ] Pixel-level defect localization
- [ ] Model performance evaluation
- [ ] Web-based quality inspection interface

---

## 📌 Project Status

| Stage | State |
|---|---|
| **Data Preprocessing** | ✅ Completed |
| **Model Development** | 🔜 Next: CNN-based anomaly detection |

---

<div align="center">

⭐ If you find this project useful, consider giving it a star!

</div>
```