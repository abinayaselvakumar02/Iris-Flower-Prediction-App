# Iris Flower Prediction Web App

## Project Overview

This project is a machine learning web application that predicts the species of an Iris flower from four measurements: sepal length, sepal width, petal length, and petal width.

The application uses a trained K-Nearest Neighbors (KNN) classification model and provides an interactive interface built with Gradio.

## Features

- Predicts the Iris flower species from four input measurements.
- Uses a trained KNN model with feature scaling.
- Provides an interactive web interface using Gradio.
- Checks for missing and unrealistic input values.
- Includes a model card describing the model's purpose and limitations.

## Dataset

The project uses the Iris dataset available through Scikit-learn.

- Total samples: 150
- Features: 4
- Classes: Setosa, Versicolor, and Virginica

## Model Details

- Algorithm: K-Nearest Neighbors (KNN)
- Number of neighbors: 5
- Preprocessing: StandardScaler
- Train-test split: 80% training and 20% testing
- Test accuracy: **93.33%**

The model was evaluated on a test set of 30 samples. After evaluation, it was trained on the full dataset and saved as `model.joblib` for use by the web application.

## Technologies Used

- Python
- Scikit-learn
- Gradio
- Joblib
- NumPy
- Google Colab

## Project Files

- `app.py` – Gradio web application.
- `train_model.py` – Model training script.
- `model.joblib` – Saved machine learning model and class names.
- `requirements.txt` – Python dependencies.
- `valid_input_png.png` – Screenshot showing a valid prediction.
- `invalid_input_png.png` – Screenshot showing input validation.

## How to Run the Project

1. Clone this repository:

   ```bash
   git clone https://github.com/abinayaselvakumar02/Iris-Flower-Prediction-App.git
   ```

2. Open the project folder:

   ```bash
   cd Iris-Flower-Prediction-App
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open the Gradio link displayed in the terminal and enter the four flower measurements.

## Model Card

### Model Purpose

The model predicts one of the three Iris flower species using four flower measurements.

### Intended Use

This project is created for educational purposes to demonstrate machine learning model training, saving, and deployment through a simple web application.

### Limitations

- The model is trained on the Iris dataset and may not perform reliably on flowers outside that dataset.
- Predictions depend on the accuracy of the measurements entered.
- The model should not be used as a substitute for expert botanical identification.

### Input Validation

The application checks that all four measurements are entered and fall within the accepted ranges defined in the app.

## Screenshots

### Valid Input
![Valid Input](valid_input_png.png)<img width="1920" height="1080" alt="valid_input_png" src="https://github.com/user-attachments/assets/c91eff50-f50a-465f-8119-d1cdcd2b558e" />


### Invalid Input
![Invalid Input](invalid_input_png.png) <img width="1920" height="1080" alt="invalid_input_png" src="https://github.com/user-attachments/assets/9b9f7d3c-eef2-4a09-a0de-23b8443f2044" />




## Conclusion

This project demonstrates the process of taking a machine learning model from training to deployment. It provided practical experience with Scikit-learn, model saving using Joblib, and building an interactive web application with Gradio.
