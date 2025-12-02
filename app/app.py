# app/app.py
from flask import Flask, render_template, request, jsonify
import pickle
import os
from datetime import datetime
from utils_db import init_db, insert_history, get_history, clear_history

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "model.pkl")
DB_PATH = os.path.join(BASE_DIR, "predictions.db")

app = Flask(__name__, static_folder='static', template_folder='templates')
model = None

# Load the ML model
def load_model():
    global model
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    message = data.get("message", "")
    if not message:
        return jsonify({"error": "No message provided"}), 400

    pred = model.predict([message])[0]
    label = "SPAM" if pred == 1 else "HAM"
    prob = None
    if hasattr(model, "predict_proba"):
        prob = float(model.predict_proba([message])[0].max())

    # Save to DB
    insert_history(DB_PATH, message, label, prob)

    return jsonify({"label": label, "probability": prob})

@app.route("/history", methods=["GET"])
def history():
    rows = get_history(DB_PATH)
    return jsonify(rows)

# New route to clear history
@app.route("/clear-history", methods=["DELETE"])
def clear_history_route():
    try:
        clear_history(DB_PATH)
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == "__main__":
    init_db(DB_PATH)   # Ensure DB and table exist
    load_model()       # Load the trained model
    app.run(debug=True, host="0.0.0.0", port=5000)
