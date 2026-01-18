import os
import sys
import joblib
from flask import Flask, render_template, request

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

from agent.discharge_planner import discharge_planner

app = Flask(__name__)

MODEL_PATH = os.path.join(ROOT_DIR, "api", "models", "los_model.pkl")
model = joblib.load(MODEL_PATH)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    features = [
        float(request.form["age"]),
        float(request.form["glucose"]),
        float(request.form["creatinine"]),
        float(request.form["respiration"]),
        float(request.form["bmi"])
    ]

    predicted_los = int(round(model.predict([features])[0]))

    agent_result = discharge_planner(predicted_los)

    return render_template(
        "result.html",
        los=predicted_los,
        decision=agent_result["decision"],
        risk=agent_result["risk"],
        message=agent_result["note"]
    )


if __name__ == "__main__":
    app.run(debug=True)
