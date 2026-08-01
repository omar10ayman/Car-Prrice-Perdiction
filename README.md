# 🚗 Car Price Prediction using Machine Learning

A web application that predicts the selling price of a used car using Machine Learning. The project includes data preprocessing, model training, hyperparameter tuning with GridSearchCV, and deployment using Flask.

---

## 📌 Features

- Predict used car prices.
- Simple and responsive web interface.
- Machine Learning model trained using Scikit-Learn.
- Hyperparameter tuning with GridSearchCV.
- Flask backend for prediction API.
- HTML, CSS, and JavaScript frontend.

---

## 📂 Project Structure

```
Car_price/
│
├── app.py                  # Flask Application
├── model.pkl               # Trained Machine Learning Model
├── quikr_car.csv           # Dataset
├── car-price-prediction.ipynb
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

## 📊 Dataset

The dataset contains information about used cars including:

- Company
- Car Model
- Year
- Fuel Type
- Kilometers Driven
- Selling Price

---

## ⚙️ Data Preprocessing

The preprocessing pipeline includes:

- One-Hot Encoding for:
  - Company
  - Car Model
  - Fuel Type
- ColumnTransformer
- Scikit-Learn Pipeline

---
---

## 📈 Data Analysis

Exploratory Data Analysis (EDA) was performed before training the model.

The analysis included:

- Company distribution
- Fuel type distribution
- Manufacturing year analysis
- Price distribution
- Kilometers driven distribution
- Correlation Matrix
- Scatter plots between numerical features
- Outlier detection and removal

---

## 🧹 Data Cleaning

The dataset was cleaned before training by performing:

- Removing invalid price values
- Converting Price to Integer
- Converting Year to Integer
- Converting Kilometers Driven to Integer
- Removing missing values
- Removing duplicated records
- Cleaning car names
- Removing brand names from the Name column
- Removing unrealistic outliers

---

## 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Ridge Regression
- Lasso Regression
- ElasticNet
- Bayesian Ridge
- Huber Regressor
- KNeighbors Regressor
- Decision Tree Regressor
- Random Forest Regressor
- Extra Trees Regressor
- AdaBoost Regressor
- Gradient Boosting Regressor
- XGBoost Regressor
- LightGBM Regressor
- CatBoost Regressor

---

## 🔍 Hyperparameter Tuning

Hyperparameters were optimized using:

- GridSearchCV
- 5-Fold Cross Validation
- R² Score as the evaluation metric

The best model was saved as:

```
model.pkl
```

using

```python
joblib.dump(best_model, "model.pkl")
```

---

## 📈 Evaluation Metrics

Models were compared using:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

---

## 🌐 Web Application

The web application allows users to enter:

- Company
- Car Model
- Year
- Fuel Type
- Kilometers Driven

and instantly predicts the estimated selling price.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- LightGBM
- CatBoost
- Flask
- HTML5
- CSS3
- JavaScript
- Joblib

---

## 📷 Application Preview

The application provides an interactive interface where users select:

- Car Company
- Car Model
- Manufacturing Year
- Fuel Type
- Kilometers Driven

and receive an estimated selling price.

---

## 📌 Future Improvements

- Deploy using Render or Railway.
- Add image upload.
- Add more vehicle features.
- Improve prediction accuracy with feature engineering.
- Add model exploitability using SHAP.

---

## 👨‍💻 Author

**Omar Mohamed ِAyman**

AI Engineer | Machine Learning | Deep Learning

Kaggle:
https://www.kaggle.com/omarmohamedayman

LinkedIn:
www.linkedin.com/in/omar-mohamed-ayman

---

## ⭐ If you found this project useful, don't forget to give it a star!
