import os

from flask import Flask,render_template,request
import joblib
import pandas as pd

app=Flask(__name__)
MODEL_PATH = "ml_model/incident_model.pkl"
FIELDS = [
    ("failed", "Failed attempts"),
    ("port", "Port"),
    ("traffic", "Traffic"),
]
FEATURE_COLUMNS = ["failed_attempts", "port", "traffic"]


def read_prediction_inputs():
    values = []
    for field, label in FIELDS:
        raw_value = request.form.get(field, "").strip()
        if not raw_value:
            return None, f"{label} is required."
        try:
            values.append(int(raw_value))
        except ValueError:
            return None, f"{label} must be a whole number."
    return values, None


@app.route("/")
def home(): return render_template("login.html")
@app.route("/dashboard")
def dashboard(): return render_template("dashboard.html")
@app.route("/predict",methods=["GET","POST"])
def predict():
    result=""
    if request.method=="POST":
        values, error = read_prediction_inputs()
        if error:
            result = error
        elif not os.path.exists(MODEL_PATH):
            result = "Model file not found. Please run train_model.py first."
        else:
            model=joblib.load(MODEL_PATH)
            prediction_input = pd.DataFrame([values], columns=FEATURE_COLUMNS)
            result=model.predict(prediction_input)[0]
    return render_template("prediction.html",result=result)


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
