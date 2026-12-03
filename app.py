import joblib
from flask import Flask, request, jsonify

app = Flask(__name__)

model = joblib.load("heart_disease_model.joblib")
scaler = joblib.load("scaler.joblib")


@app.route("/login", methods=["POST"])
def login():
    d = request.json
    if d["username"] == "admin" and d["password"] == "1234":
        return jsonify(ok=True)
    return jsonify(ok=False, message="Wrong username or password")


@app.route("/predict", methods=["POST"])
def predict():
    d = request.json
    sex = 1 if d["sex"] == "Male" else 0
    pain = {"None": 0, "Light pain": 1, "Moderate": 2, "Typical": 3}[d["chest_pain"]]
    exercise = 1 if d["exercise"] == "Yes" else 0

    row = [[d["age"], sex, pain, d["blood_pressure"], d["cholesterol"], d["max_heart_rate"], exercise]]
    chance = model.predict_proba(scaler.transform(row))[0][1] * 100

    if chance >= 50:
        result = "Yes"
    else:
        result = "No"
    return jsonify(result=result, chance=round(chance, 1))


app.run()
