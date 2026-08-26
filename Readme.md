# 👤 Gender Classification using Machine Learning

A Machine Learning classification project that predicts gender based on selected physical characteristics using a Random Forest Classifier and a Streamlit web application.

## 📌 Project Overview

The Gender Classification project uses Machine Learning classification algorithms to classify an input record into Male or Female based on selected physical characteristics.

The project covers data preprocessing, exploratory data analysis, model training, comparison of multiple classification algorithms, model evaluation, feature importance analysis, and deployment through a Streamlit application.

## 🎯 Objective

The main objectives of this project are:

- Build a Machine Learning classification model.
- Compare multiple classification algorithms.
- Select the best-performing model.
- Evaluate the model using appropriate classification metrics.
- Save the trained model for future predictions.
- Develop an interactive Streamlit application.

## 📊 Dataset

The dataset initially contains:

- **5,001 rows**
- **8 columns**
- **7 input features**
- **1 target variable**

After removing **1,768 duplicate records**, the dataset contains **3,233 records**.

## 🧩 Features Used

The model uses the following seven input features:

| Feature | Description |
|---|---|
| `long_hair` | Long hair indicator (0 or 1) |
| `forehead_width_cm` | Forehead width measurement |
| `forehead_height_cm` | Forehead height measurement |
| `nose_wide` | Nose width indicator (0 or 1) |
| `nose_long` | Nose length indicator (0 or 1) |
| `lips_thin` | Thin lips indicator (0 or 1) |
| `distance_nose_to_lip_long` | Distance from nose to lip indicator (0 or 1) |

### Target Variable

`gender`

The target contains two classes:

- Male
- Female

## 🔄 Machine Learning Workflow

```text
Dataset
   ↓
Data Exploration
   ↓
Data Cleaning
   ↓
Duplicate Removal
   ↓
Feature & Target Separation
   ↓
Train-Test Split
   ↓
Model Training
   ↓
Model Comparison
   ↓
Model Evaluation
   ↓
Feature Importance Analysis
   ↓
Best Model Selection
   ↓
Model Serialization
   ↓
Streamlit Application

🧹 Data Preprocessing

The dataset was explored and duplicate records were removed.

The features were separated from the target variable:

X → Input Features
y → Target Variable

The dataset was divided into training and testing sets using a 60:40 train-test split with random_state=1.

The resulting split contains:

Training samples: 1,939
Testing samples: 1,294

🤖 Algorithms Tested

Three classification algorithms were evaluated:

Logistic Regression
Decision Tree Classifier
Random Forest Classifier

Model Comparison
| Model                    | Test Accuracy |
| ------------------------ | ------------: |
| Logistic Regression      |        95.55% |
| Decision Tree Classifier |        94.90% |
| Random Forest Classifier |    **95.75%** |


Based on the test evaluation, Random Forest Classifier was selected as the final model.

🏆 Final Model

Algorithm: Random Forest Classifier

Problem Type: Binary Classification

Test Accuracy: 95.75%

The trained model is saved as:

gender_model.pkl

The saved model is loaded by the Streamlit application to make predictions on new input data.

📈 Model Evaluation

The Random Forest model was evaluated using:

Accuracy
Precision
Recall
F1-score
Classification Report

Classification Report
| Class  | Precision | Recall | F1-Score |
| ------ | --------: | -----: | -------: |
| Female |      0.95 |   0.95 |     0.95 |
| Male   |      0.96 |   0.96 |     0.96 |


The overall test accuracy is approximately 95.75%.

🔍 Feature Importance

Feature importance was analyzed using the trained Random Forest model.

| Feature                     | Importance |
| --------------------------- | ---------: |
| `lips_thin`                 |     0.2062 |
| `nose_wide`                 |     0.2011 |
| `nose_long`                 |     0.1867 |
| `distance_nose_to_lip_long` |     0.1864 |
| `forehead_width_cm`         |     0.1199 |
| `forehead_height_cm`        |     0.0959 |
| `long_hair`                 |     0.0040 |


🌐 Streamlit Application

The trained model is integrated into an interactive Streamlit application.

The application allows the user to enter the required seven features and click the Predict button to receive the model's classification result.

📸 Application Preview

🛠️ Technologies Used
Python
Pandas
NumPy
Scikit-learn
Matplotlib
Seaborn
Plotly
Streamlit
Pickle
Jupyter Notebook

📁 Project Structure
Gender_classification-ML/
│
├── app.py
├── gender_model.pkl
├── genderclassifcation.ipynb
├── requirements.txt
├── gender-classification-app.png
└── Readme.md

File Description
| File                            | Description                                                 |
| ------------------------------- | ----------------------------------------------------------- |
| `app.py`                        | Streamlit application for making predictions                |
| `gender_model.pkl`              | Trained Random Forest classification model                  |
| `genderclassifcation.ipynb`     | Data analysis, preprocessing, model training and evaluation |
| `requirements.txt`              | Required Python libraries                                   |
| `gender-classification-app.png` | Screenshot of the working Streamlit application             |
| `Readme.md`                     | Project documentation                                       |


🚀 How to Run Locally
1. Clone the repository
git clone https://github.com/khushi200529/Gender_classification-ML.git

2. Open the project folder
cd Gender_classification-ML
3. Install dependencies
pip install -r requirements.txt
4. Run the Streamlit application
streamlit run app.py

The application will open in your browser.

📓 Jupyter Notebook

The complete Machine Learning workflow is available in:

genderclassifcation.ipynb

The notebook contains the data analysis, preprocessing, model training, model comparison, evaluation and feature importance analysis.

💡 Key Learnings

Through this project, I worked with:

Data cleaning
Duplicate detection and removal
Exploratory Data Analysis
Feature and target separation
Train-test splitting
Classification algorithms
Model comparison
Model evaluation
Feature importance
Model serialization using Pickle
Streamlit application development

🔮 Future Improvements
Perform hyperparameter tuning.
Use cross-validation for more robust evaluation.
Improve the Streamlit user interface.
Add interactive visualizations.
Add confusion matrix visualization.
Create a more robust preprocessing pipeline.
Deploy the application online.

⚠️ Disclaimer

This project is intended for educational and demonstration purposes. Predictions are based on patterns learned from the dataset and should not be treated as a definitive determination of an individual's gender.

👩‍💻 Author

Khushi Shekhawat

GitHub: https://github.com/khushi200529
