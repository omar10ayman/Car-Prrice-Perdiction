from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

# ==========================
# Load Dataset
# ==========================
car = pd.read_csv("quikr_car.csv")


car = car.dropna()

# ==========================
# Load Trained Model
# ==========================
model = joblib.load("model.pkl")


# ==========================
# Home Page
# ==========================
@app.route("/")
def home():

    companies = sorted(car["company"].unique())

    car_models = sorted(car["name"].unique())

    years = sorted(car["year"].unique(), reverse=True)

    fuel_types = sorted(car["fuel_type"].unique())

    return render_template(
        "index.html",
        companies=companies,
        car_models=car_models,
        years=years,
        fuel_types=fuel_types
    )


# ==========================
# Prediction
# ==========================
@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    company = data["company"]
    name = data["name"]
    year = int(data["year"])
    fuel = data["fuel_type"]
    kms = int(data["kms_driven"])

    sample = pd.DataFrame({
        "name": [name],
        "company": [company],
        "year": [year],
        "kms_driven": [kms],
        "fuel_type": [fuel]
    })

    prediction = model.predict(sample)[0]

    return jsonify({
        "price": round(float(prediction), 2)
    })


# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=True)