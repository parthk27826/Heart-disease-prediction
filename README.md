# Heart Disease Prediction System

## Project Overview
This project uses Machine Learning to predict the possibility of heart disease based on patient health information.

It uses Logistic Regression for binary classification and provides a simple user interface using Streamlit with a Flask backend.

## Features
- User Login and Logout
- Heart Disease Prediction
- Patient information input
- Prediction result with estimated probability
- Simple and user-friendly interface
- Machine Learning model training and testing

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Logistic Regression
- StandardScaler
- Flask
- Streamlit
- Joblib

## Machine Learning Workflow
1. Load and preprocess the dataset.
2. Convert categorical values into numerical values.
3. Separate input features and target variable.
4. Split the dataset into 80% training and 20% testing.
5. Apply StandardScaler.
6. Train the Logistic Regression model.
7. Evaluate model accuracy.
8. Save the trained model using Joblib.

## Input Features
- Age
- Sex
- Chest Pain
- Blood Pressure
- Cholesterol
- Maximum Heart Rate
- Exercise

## Project Structure
```text
heart-disease-prediction/
│
├── app.py
├── heart_model.py
├── interface.py
├── heart_simple.csv
├── heart_disease_model.joblib
├── scaler.joblib
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone Repository
```bash
git clone https://github.com/parthk27826/heart-disease-prediction.git
cd heart-disease-prediction
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the Model
```bash
python heart_model.py
```

### 4. Start Flask Backend
```bash
python app.py
```

### 5. Start Streamlit Interface
Open another terminal:
```bash
streamlit run interface.py
```

## Machine Learning Algorithm
Logistic Regression

## Model Evaluation
The model uses an 80:20 train-test split and evaluates performance using the model's accuracy score.

## Disclaimer
This project is developed for educational purposes only. Its predictions are not a substitute for professional medical diagnosis.
