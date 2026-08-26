#  Gender Classification using Machine Learning

A Machine Learning classification project that predicts gender based on selected physical characteristics using a trained **Random Forest Classifier** and a **Streamlit** web application.

##  Project Overview

The **Gender Classification** project uses Machine Learning classification algorithms to predict whether an input record belongs to the **Male** or **Female** class based on selected physical characteristics.

The project includes data preprocessing, exploratory data analysis, model training, comparison of multiple classification algorithms, model evaluation, feature importance analysis, and deployment through a Streamlit application.

##  Objective

The main objective of this project is to build a classification model that can learn patterns from physical-characteristic data and classify new observations into the available target classes.

## Dataset

The dataset initially contains:

* **5,001 rows**
* **8 columns**
* **7 input features**
* **1 target variable — gender**

After removing **1,768 duplicate records**, the dataset contains **3,233 records** for model development.

##  Features Used

The model uses the following seven features:

| Feature                     | Description                         |
| --------------------------- | ----------------------------------- |
| `long_hair`                 | Long hair indicator                 |
| `forehead_width_cm`         | Forehead width                      |
| `forehead_height_cm`        | Forehead height                     |
| `nose_wide`                 | Nose width indicator                |
| `nose_long`                 | Nose length indicator               |
| `lips_thin`                 | Thin lips indicator                 |
| `distance_nose_to_lip_long` | Distance from nose to lip indicator |

### Target Variable

`gender`

The target contains two classes:

* Male
* Female

##  Machine Learning Workflow

```text
Dataset
   ↓
Data Exploration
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
Feature Importance
   ↓
Best Model Selection
   ↓
Model Serialization
   ↓
Streamlit Application
```

##  Data Preprocessing

The dataset was explored and duplicate records were identified and removed.

The features were separated from the target variable:

```text
X → Input Features
y → Gender Target
```

The data was divided into training and testing sets using a **60:40 train-test split** with `random_state=1`.

The resulting split contains:

* Training samples: **1,939**
* Testing samples: **1,294**

##  Algorithms Tested

Multiple classification algorithms were evaluated during the project:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Model Comparison

| Model               | Test Accuracy |
| ------------------- | ------------: |
| Logistic Regression |        95.55% |
| Decision Tree       |        94.90% |
| Random Forest       |    **95.75%** |

Based on the executed test evaluation, **Random Forest Classifier** was selected as the final model.

##  Final Model

**Random Forest Classifier**

The trained model achieved approximately:

### **95.75% Test Accuracy**

The final trained model is saved as:

```text
gender_model.pkl
```

The model is loaded by the Streamlit application to make predictions on new input data.

##  Model Evaluation

The Random Forest model was evaluated using:

* Accuracy
* Precision
* Recall
* F1-score
* Classification Report

The classification report showed approximately:

| Class  | Precision | Recall | F1-Score |
| ------ | --------: | -----: | -------: |
| Female |      0.95 |   0.95 |     0.95 |
| Male   |      0.96 |   0.96 |     0.96 |

Overall test accuracy was approximately **96%**.

##  Feature Importance

Random Forest feature importance was also analyzed to understand which features contributed more to the predictions.

The most important features in the trained model were:

| Feature                     | Importance |
| --------------------------- | ---------: |
| `lips_thin`                 |     0.2062 |
| `nose_wide`                 |     0.2011 |
| `nose_long`                 |     0.1867 |
| `distance_nose_to_lip_long` |     0.1864 |
| `forehead_width_cm`         |     0.1199 |
| `forehead_height_cm`        |     0.0959 |
| `long_hair`                 |     0.0040 |

##  Streamlit Application

The project includes a simple Streamlit web application.

The application loads the trained `gender_model.pkl` model and accepts the seven input features from the user.

After clicking the **Predict** button, the application passes the input values to the trained model and displays the predicted class.

##  Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Plotly
* Streamlit
* Pickle
* Jupyter Notebook

##  Project Structure

```text
Gender_classification-ML/
│
├── app.py
├── gender_model.pkl
├── genderclassifcation.ipynb
├── requirements.txt
└── Readme.md
```

### File Description

| File                        | Description                                                          |
| --------------------------- | -------------------------------------------------------------------- |
| `app.py`                    | Streamlit application for making predictions                         |
| `gender_model.pkl`          | Trained Random Forest classification model                           |
| `genderclassifcation.ipynb` | Complete data analysis, preprocessing, model training and evaluation |
| `requirements.txt`          | Required Python libraries                                            |
| `Readme.md`                 | Project documentation                                                |

##  How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/khushi200529/Gender_classification-ML.git
```

### 2. Open the project folder

```bash
cd Gender_classification-ML
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

##  Key Learnings

Through this project, I worked with:

* Data cleaning
* Duplicate detection and removal
* Exploratory Data Analysis
* Feature-target separation
* Train-test splitting
* Classification algorithms
* Model comparison
* Model evaluation
* Feature importance
* Model serialization using Pickle
* Streamlit application development

## Future Improvements

* Perform hyperparameter tuning for the Random Forest model.
* Use cross-validation for more robust model evaluation.
* Improve the Streamlit user interface.
* Add interactive visualizations.
* Add confusion matrix visualization to the application.
* Create a more robust preprocessing pipeline.
* Deploy the application online.
* Add additional evaluation metrics and model monitoring.

##  Disclaimer

This project is intended for **educational and demonstration purposes**. Predictions are based on patterns learned from the dataset and should not be treated as a definitive determination of an individual's gender.

## Author

**Khushi Shekhawat**

GitHub: [khushi200529](https://github.com/khushi200529)
