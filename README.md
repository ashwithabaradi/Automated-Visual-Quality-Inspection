# Automated Visual Quality Inspection System

## Project Overview

This project focuses on developing an Automated Visual Quality
Inspection System using Python and Computer Vision techniques.

The main objective is to preprocess industrial product images
and prepare them for defect detection using deep learning models.

## Dataset

Dataset: MVTec Anomaly Detection (MVTec AD)

The project uses four product categories:

1. Bottle
2. Toothbrush
3. Hazelnut
4. Leather

Each category contains:
- Training images: Good (defect-free) images
- Testing images: Good and defective images
- Ground Truth: Masks identifying defect locations

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Visual Studio Code

## Data Preprocessing

The preprocessing pipeline includes:

1. Dataset Inspection
   - Check image counts
   - Identify product categories
   - Examine image dimensions

2. Image Resizing
   - Resize images to 256 × 256 pixels

3. Image Normalization
   - Scale pixel values from 0–255 to 0–1

4. Dataset Splitting
   - Training: 80%
   - Validation: 20%
   - Preserve the original test dataset

5. Data Augmentation
   - Horizontal flipping
   - Random rotation
   - Brightness adjustment

6. Ground Truth Mask Processing
   - Resize masks using nearest-neighbor interpolation
   - Preserve defect regions

## Project Objective

To create a clean, standardized, and structured image
dataset suitable for training a defect detection model.

## Future Scope

- CNN-based anomaly detection
- Automated defect identification
- Defect localization
- Model performance evaluation
- Web-based quality inspection interface

## Project Status

Data preprocessing stage.