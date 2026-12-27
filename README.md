# 🌸 Iris Flower Classification

## CodeAlpha Data Science Internship – Task 1

## 1. Project Overview

Iris Flower Classification is a Machine Learning project developed as part of the CodeAlpha Data Science Internship.

The main objective of this project is to predict the species of an Iris flower based on its physical measurements using a Machine Learning classification model.

The project uses Python and Scikit-learn for Machine Learning and Flask to develop a web application.

## 2. Project Objectives

- Understand the Iris flower dataset.
- Perform data preprocessing and analysis.
- Train a Machine Learning classification model.
- Predict Iris flower species using flower measurements.
- Develop a user-friendly web application using Flask.

## 3. Dataset Description

The Iris dataset contains measurements of three Iris flower species:

1. Iris Setosa
2. Iris Versicolor
3. Iris Virginica

### Input Features

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal |
| Sepal Width | Width of the sepal |
| Petal Length | Length of the petal |
| Petal Width | Width of the petal |

### Output

The model predicts one of the following flower species:

- Setosa
- Versicolor
- Virginica

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model |
| Joblib | Saving and loading the trained model |
| Flask | Backend web framework |
| HTML | Webpage structure |
| CSS | Website styling |
| VS Code | Development environment |

## 5. Project Features

- Iris flower species classification.
- Machine Learning-based prediction.
- Four flower measurement inputs.
- Flask-based web application.
- User-friendly interface.
- Prediction results displayed on the website.

## 6. Project Structure

```text
CodeAlpha_Iris_Classification/
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
│
├── models/
│   └── iris_model.joblib
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

Note: The structure above represents the intended project organization. Include only files that actually exist in your project.

## 7. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd CodeAlpha_Iris_Classification
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install flask pandas numpy scikit-learn joblib
```

If a requirements.txt file is available, use:

```bash
pip install -r requirements.txt
```

## 8. Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Enter the flower measurements and click the prediction button to see the predicted Iris species.

## 9. How the Project Works

1. Load the Iris dataset.
2. Prepare the input features.
3. Train a Machine Learning classification model.
4. Save the trained model using Joblib.
5. Load the model into the Flask application.
6. Accept flower measurements from the user.
7. Predict the flower species.
8. Display the prediction result.

## 10. Applications

- Learning Machine Learning classification.
- Understanding supervised learning.
- Practicing Python-based data science.
- Developing Machine Learning web applications.
- Demonstrating model deployment using Flask.

## 11. Learning Outcomes

Through this project, I gained practical knowledge of:

- Data preprocessing.
- Machine Learning classification.
- Model training and prediction.
- Model serialization using Joblib.
- Flask web application development.
- Frontend and backend integration.

## 12. Conclusion

The Iris Flower Classification project demonstrates how Machine Learning can be used to classify flower species based on their physical measurements.

This project helped me develop practical skills in Python, Machine Learning, Flask and web application development.

## 13. Internship Information

**Organization:** CodeAlpha

**Domain:** Data Science

**Task:** Task 1 – Iris Flower Classification

**Project Type:** Machine Learning Classification

---

⭐ Thank you for visiting my project repository!
