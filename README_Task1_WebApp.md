# Iris Flower Prediction Web App 🌸

## Project Overview

This project is a Machine Learning web application that predicts the species of an Iris flower based on four flower measurements.

The application uses a trained K-Nearest Neighbors (KNN) model and Gradio to provide an interactive user interface.

## Features

- Predicts Iris flower species.
- Accepts four flower measurements.
- Displays the predicted species.
- Validates empty and invalid inputs.
- Provides a simple and user-friendly interface.

## Dataset

The Iris dataset from Scikit-learn is used.

- Total samples: 150
- Number of features: 4
- Number of species: 3

### Input Features

1. Sepal Length (cm)
2. Sepal Width (cm)
3. Petal Length (cm)
4. Petal Width (cm)

### Target Classes

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## Model Details

- Algorithm: K-Nearest Neighbors (KNN)
- Number of Neighbors: 5
- Preprocessing: StandardScaler
- Library: Scikit-learn
- Model File: `model.joblib`

## Model Evaluation

The model was evaluated using an 80:20 train-test split.

| Metric | Result |
|---|---:|
| Training samples | 120 |
| Testing samples | 30 |
| Test Accuracy | 93.33% |

### Classification Report

| Species | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Setosa | 1.00 | 1.00 | 1.00 |
| Versicolor | 0.83 | 1.00 | 0.91 |
| Virginica | 1.00 | 0.80 | 0.89 |

## Technologies Used

- Python
- NumPy
- Scikit-learn
- Joblib
- Gradio
- Google Colab

## Project Files

- `app.py` – Gradio web application.
- `train_model.py` – Model training script.
- `model.joblib` – Saved trained model.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation and model card.
- `screenshots/` – Application screenshots.

## How to Run the Application

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Iris-Flower-Prediction-App
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Train and save the model

```bash
python train_model.py
```

### Step 5: Run the application

```bash
python app.py
```

Open the Gradio link displayed in the terminal.

## Model Card

### Purpose

The model predicts the species of an Iris flower using its four numerical measurements.

### Intended Use

- Educational demonstrations.
- Learning machine learning classification.
- Demonstrating machine learning model deployment.
- Understanding how predictions can be displayed through a web application.

### Known Limitations

1. The dataset contains only 150 samples and may not represent every possible Iris flower.
2. The model can predict only the three species included in its training dataset.

### Where the Model Should Not Be Used

- It should not be used as a professional botanical identification tool.
- It should not be used to identify species outside the three trained classes.
- Its predictions should not be treated as guaranteed scientific identification.

## Application Screenshots

### 1. Valid Input and Prediction

![Valid Input](screenshots/valid_input.png)

### 2. Invalid Input and Error Message

![Invalid Input](screenshots/invalid_input.png)

## Conclusion

This project demonstrates how a trained machine learning model can be saved and integrated into a Gradio web application.

It also demonstrates model evaluation, input validation, prediction and responsible model documentation.
