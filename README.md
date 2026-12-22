# Automated Visual Quality Inspection System

**Technology: Python | CNN (Convolutional Neural Network) | Deep Learning | OpenCV | TensorFlow/Keras**

## 1. About the Project

The Automated Visual Quality Inspection System is a deep learning-based project that automatically identifies whether a manufactured product is acceptable or defective by analyzing its image.

In manufacturing industries, manual quality inspection can be time-consuming, expensive, and inconsistent.

This project uses a **Convolutional Neural Network (CNN)** to learn visual patterns from product images and classify them into two categories:

- **Acceptable (OK):** Products without visible defects.
- **Defective:** Products containing visible defects or abnormalities.

The objective is to automate the inspection process and support faster and more consistent quality control.

## 2. Problem Statement

Manufacturing industries need to inspect products to identify defects and maintain product quality.

Traditional manual inspection has several limitations:

- Time-consuming inspection process.
- Possibility of human error.
- Inconsistent quality assessment.
- Difficulty handling large volumes of products.

This project addresses these challenges by developing an AI-powered image classification system using CNN.

## 3. Dataset

**Dataset:** [Casting Product Image Data for Quality Inspection – Kaggle](https://www.kaggle.com/datasets/ravirajsinh45/real-life-industrial-dataset-of-casting-product)

The dataset contains images of submersible pump impellers used for industrial quality inspection.

This project uses the `casting_512x512` dataset.

### Dataset Classes

| Class | Folder | Label | Original Images |
|---|---|---:|---:|
| Acceptable | `Acceptable` | 0 | 519 |
| Defective | `Defective` | 1 | 781 |
| **Total** | | | **1,300** |

## 4. Data Preprocessing

Before training the CNN model, the images were preprocessed to ensure consistent input quality.

The preprocessing was implemented using Python, OpenCV, NumPy, and Scikit-learn.

### Preprocessing Steps

| Step | Description | Purpose |
|---|---|---|
| Image Loading | Loaded acceptable and defective images | Prepare image data |
| Image Validation | Checked corrupt images | Remove invalid files |
| Duplicate Detection | Checked duplicate images | Avoid repeated samples |
| Label Encoding | Acceptable = 0, Defective = 1 | Convert classes into numerical labels |
| Image Resizing | Resized images to 256 × 256 | Maintain consistent dimensions |
| Color Conversion | Converted images into RGB | Standardize image format |
| Data Splitting | Divided data into training, validation, and testing sets | Evaluate model performance |
| Data Augmentation | Applied flipping, rotation, and brightness changes to training images | Improve model generalization |
| Normalization | Scaled pixel values from 0–255 to 0–1 | Improve model training |

No corrupt or exact duplicate images were identified.

### Dataset Splitting

The dataset was divided into three subsets:

- **Training (70%):** Used to train the CNN model.
- **Validation (15%):** Used to monitor training and tune the model.
- **Testing (15%):** Used for final model evaluation.

### Final Dataset Distribution

| Dataset | Total Images | Acceptable | Defective |
|---|---:|---:|---:|
| Training | 1,820 | 726 | 1,094 |
| Validation | 195 | 78 | 117 |
| Testing | 195 | 78 | 117 |
| **Total** | **2,210** | **882** | **1,328** |

*The training count includes augmented images.*

The processed image data and labels were saved as NumPy (`.npy`) files for efficient loading during model development.

## 5. CNN Model Development

After completing preprocessing, a Convolutional Neural Network was developed using TensorFlow and Keras.

CNN is a deep learning architecture commonly used for image classification. It automatically learns important visual features such as edges, textures, shapes, and patterns from images.

### CNN Workflow

1. **Input Layer:** Receives the preprocessed product images.
2. **Convolutional Layers:** Extract visual features from images.
3. **Pooling Layers:** Reduce spatial dimensions and computational complexity.
4. **Flatten Layer:** Converts extracted feature maps into a one-dimensional representation.
5. **Dense Layers:** Learn patterns required for classification.
6. **Output Layer:** Produces a probability indicating whether the product is defective.

### Model Training

The CNN model is trained using the training dataset and monitored using the validation dataset.

The model learns to distinguish acceptable products from defective products by identifying visual differences in their images.

**Binary Classification:**

- Output 0: Acceptable
- Output 1: Defective

## 6. Model Evaluation

After training, the model is evaluated using the test dataset, which contains images not used during model training.

The following evaluation techniques are used:

### Accuracy

Measures the percentage of correctly classified images.

### Precision

Measures how many images predicted as defective are actually defective.

### Recall

Measures how many actual defective images are correctly identified.

### F1-Score

Provides a balance between precision and recall.

### Confusion Matrix

A confusion matrix is used to understand the classification performance of the model.

It contains four outcomes:

- True Positive (TP): Defective products correctly identified.
- True Negative (TN): Acceptable products correctly identified.
- False Positive (FP): Acceptable products incorrectly classified as defective.
- False Negative (FN): Defective products incorrectly classified as acceptable.

The confusion matrix helps identify the types of classification errors made by the model.

## 7. Prediction on New Images

After training, the saved CNN model can be used to classify new product images.

The prediction process involves:

1. Loading a new product image.
2. Resizing it to the required input dimensions.
3. Converting the image into RGB format.
4. Normalizing pixel values.
5. Passing the image to the trained CNN model.
6. Displaying the predicted class and probability.

**Prediction Output:**

- Acceptable
- Defective

The system also displays the input image along with its predicted classification.

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| TensorFlow | Deep learning framework |
| Keras | CNN model development |
| OpenCV | Image preprocessing |
| NumPy | Numerical operations and data handling |
| Matplotlib | Image visualization and performance plots |
| Scikit-learn | Dataset splitting and model evaluation |
| Jupyter Notebook | Development and experimentation |
| VS Code | Project development environment |
| Git & GitHub | Version control and project management |

## 9. Project Structure

```text
Automated-Visual-Quality-Inspection/
│
├── data/
│   └── casting_512x512/
│       ├── Acceptable/
│       └── Defective/
│
├── processed/
│   └── casting/
│       ├── X_train.npy
│       ├── X_val.npy
│       ├── X_test.npy
│       ├── y_train.npy
│       ├── y_val.npy
│       └── y_test.npy
│
├── models/
│   ├── best_casting_cnn.keras
│   └── casting_quality_model.keras
│
├── outputs/
│   ├── confusion_matrix.png
│   ├── accuracy.png
│   └── loss.png
│
├── preprocess.ipynb
├── cnn_model.ipynb
├── requirements.txt
└── README.md
```

*The structure above illustrates the main project components. Generated files and model locations should match the actual repository.*

## 10. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/ashwithabaradi/Automated-Visual-Quality-Inspection.git
```

### Step 2: Navigate to the Project

```bash
cd Automated-Visual-Quality-Inspection
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install tensorflow opencv-python numpy matplotlib scikit-learn ipykernel
```

### Step 5: Run Data Preprocessing

Open `preprocess.ipynb` and execute all cells.

### Step 6: Train the CNN Model

Open `cnn_model.ipynb` and execute the cells to load the processed data, build the CNN architecture, train the model, and evaluate its performance.

### Step 7: Perform Predictions

Load the trained model and provide a product image to obtain its predicted classification.

## 11. Project Outcome

The project demonstrates how deep learning and computer vision can be applied to industrial quality inspection.

It establishes an automated image classification pipeline that:

- Processes industrial product images.
- Learns visual features using CNN.
- Classifies products as acceptable or defective.
- Evaluates classification performance using standard metrics.
- Supports predictions on new product images.

## 12. Future Enhancements

- Develop a Streamlit web application for image uploads and real-time predictions.
- Deploy the trained model for practical industrial use.
- Extend the system to identify different types of manufacturing defects.
- Explore transfer learning architectures to improve classification performance.

---

**Project:** Automated Visual Quality Inspection System  
**Domain:** Artificial Intelligence / Deep Learning / Computer Vision  
**Model:** Convolutional Neural Network (CNN)