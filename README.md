```markdown
# OralGuard-Cancer-Screening

**OralGuard-Cancer-Screening** is a Python-based machine learning project designed for automated oral cancer screening and detection. It includes both a standalone Python script and a Google Colab notebook for training, evaluation, and experimentation.

---

## Repository Structure

```text
OralGuard-Cancer-Screening/
├── OralCancer/                  # Dataset / project assets directory (version1)
├── oral cancer screening.py     # Main Python source script for screening/modeling
└── oral_screening_colab (7).ipynb # Google Colab notebook for running experiments

```

---

## Getting Started

### Option 1: Run on Google Colab (Recommended)

1. Open `oral_screening_colab (7).ipynb` in Google Colab.
2. Connect to a runtime (enable **GPU** under *Runtime → Change runtime type* if training deep learning models).
3. Run all cells sequentially to reproduce the workflow and view results.

### Option 2: Run Locally

1. **Clone the repository:**
```bash
git clone [https://github.com/hanicode2025/OralGuard-Cancer-Screening.git](https://github.com/hanicode2025/OralGuard-Cancer-Screening.git)
cd OralGuard-Cancer-Screening

```


2. **Install dependencies:**
```bash
pip install [list your required packages, e.g., tensorflow numpy pandas scikit-learn matplotlib opencv-python]

```


3. **Run the script:**
```bash
python "oral cancer screening.py"

```



---

## Overview & Methodology

* **Dataset:** `[Add dataset name, source, number of images/samples, and class labels — e.g., Cancerous vs. Non-Cancerous]`
* **Preprocessing:** `[Describe preprocessing steps — e.g., resizing, normalization, data augmentation]`
* **Model Architecture:** `[Specify model/algorithm used — e.g., CNN, MobileNetV2, ResNet50, etc.]`
* **Training Configuration:** `[Epochs, batch size, optimizer, learning rate]`

---

## Results

Evaluated using **5-fold cross-validation** (92 total samples: 44 non-cancer, 48 cancer). The trained model was exported to `model.pkl`.

- **ROC-AUC:** `0.77`
- **Accuracy:** `0.70` (70%)

| Class / Metric | Precision | Recall | F1-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **Non-Cancer** | `0.72` | `0.59` | `0.65` | `44` |
| **Cancer** | `0.68` | `0.79` | `0.73` | `48` |
| **Macro Avg** | `0.70` | `0.69` | `0.69` | `92` |
| **Weighted Avg** | `0.70` | `0.70` | `0.69` | `92` |

---

## Disclaimer

This project is intended **for educational and research purposes only**. It is not a certified medical device and should not be used as a substitute for professional medical diagnosis or clinical advice.

---

## Author

* **Tadepalli Haneesh** ([@hanicode2025](https://github.com/hanicode2025))
