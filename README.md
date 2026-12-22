# Automated Visual Quality Inspection System

## About the Project
The goal is to look at a photo of a manufactured part and decide whether it
is **OK** or **defective**, using a CNN (Convolutional Neural Network), a
type of model that learns from images.

**Current status:** data preprocessing is complete. The CNN model is not
built yet.

## Dataset
[Casting product image data for quality inspection](https://www.kaggle.com/datasets/ravirajsinh45/real-life-industrial-dataset-of-casting-product)
contains top views of submersible pump impellers. This project uses the
`casting_512x512` folder.

| Class     | Folder      | Label | Images |
|-----------|-------------|-------|--------|
| OK        | `ok_front`  | 0     | 519    |
| Defective | `def_front` | 1     | 781    |

## What the Preprocessing Does

| Step      | What happens                             | Why                                  |
|-----------|------------------------------------------|--------------------------------------|
| Load      | Reads the OK and defective images        | The model needs both kinds           |
| Check     | Looks for corrupt and duplicate files    | Bad or repeated images mislead       |
| Label     | OK = 0, defective = 1                    | Models work with numbers             |
| Split     | 70% train, 15% validation, 15% test      | To test on images not used to train  |
| Resize    | Makes every image 256 x 256 (RGB)        | The model needs one fixed size       |
| Augment   | Adds a changed copy of each train image  | Gives the model more variety         |
| Normalise | Scales pixel values from 0-255 to 0-1    | Helps the model learn smoothly       |
| Save      | Stores the data as `.npy` files          | Ready to load for the CNN            |

No corrupt or exact duplicate images were found. Augmentation (flip,
rotation, brightness) is applied to training images only.

## Final Data

| Split      | Used for                | Images | OK  | Defective |
|------------|-------------------------|--------|-----|-----------|
| Train      | Teaching the model      | 1820   | 726 | 1094      |
| Validation | Tuning the model        | 195    | 78  | 117       |
| Test       | Final check of accuracy | 195    | 78  | 117       |

## Project Structure
```
Quality_Inspection/
├── data/casting_512x512/   # raw images (not in Git)
├── processed/casting/      # X and y .npy files (not in Git)
├── preprocess.ipynb
└── README.md
```

## How to Run
1. Download the dataset and copy `casting_512x512` into `data/`.
2. Create and activate a virtual environment.
3. Install the libraries:
   `pip install opencv-python numpy matplotlib scikit-learn ipykernel`
4. Open `preprocess.ipynb` and click **Run All**.

## Next Step
Build and train the CNN on the training data, tune it with the validation
data, and check the final result on the test data.