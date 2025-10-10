import pickle as pkl
import os
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
import threading
import time
import requests

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# -----------------------------
# Load Models and Scaler
# -----------------------------
script_dir = os.path.dirname(os.path.abspath(__file__))
scaler_path = os.path.join(script_dir, 'scaler.pkl')
model_path = os.path.join(script_dir, 'nb.pkl')

with open(scaler_path, 'rb') as f:
    scaler = pkl.load(f)

with open(model_path, 'rb') as f:
    model = pkl.load(f)


# -----------------------------
# Prediction Function
# -----------------------------
def predict(Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, Bmi, Dpf, Age):
    input_data = pd.DataFrame([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, Bmi, Dpf, Age]])
    input_data = scaler.transform(input_data)
    prediction = model.predict(input_data)

    if prediction == 1:
        result = {
            'prediction': "You have high chances of Diabetes! Please consult a Doctor",
            'gif_url': "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOTZlY2pwcDNtcnNhc2JwdDk4YnVqenRpcXl0OXFxdWRya3U0dmZ4aCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o6wrebnKWmvx4ZBio/giphy.gif"
        }
    else:
        result = {
            'prediction': "You have low chances of Diabetes. Please maintain a healthy lifestyle.",
            'gif_url': "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExd2txb242N3pkMmp0ODRiangydm9raDY5OHBhYmw1Y2NobjM0cGZtNSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/W1GG6RYUcWxoHl3jV9/giphy.gif"
        }

    return result


# -----------------------------
# Routes
# -----------------------------
@app.route('/')
def home():
    return jsonify({
        "message": "✅ Diabetes Prediction API is live!",
        "usage": "Send a POST request to /predict with JSON input fields."
    })


@app.route('/predict', methods=['POST'])
def predictions():
    try:
        data = request.get_json()
        Age = data.get('Age')
        Pregnancies = data.get('Pregnancies')
        Glucose = data.get('Glucose')
        BloodPressure = data.get('BloodPressure')
        Insulin = data.get('Insulin')
        Bmi = data.get('BMI')
        SkinThickness = data.get('SkinThickness')
        Dpf = data.get('DPF')

        result = predict(Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, Bmi, Dpf, Age)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# -----------------------------
# Keep-Alive Thread
# -----------------------------
def keep_alive():
    """Pings the Render service every 13 minutes to keep it awake."""
    url = "https://diabetes-prediction-1-6a5i.onrender.com/"
    while True:
        try:
            res = requests.get(url)
            print(f"[Keep-Alive] Pinged server: {res.status_code}")
        except Exception as e:
            print(f"[Keep-Alive] Error pinging server: {e}")
        time.sleep(780)  # 13 minutes = 780 seconds


# -----------------------------
# Entry Point
# -----------------------------
if __name__ == '__main__':
    # Start keep-alive thread
    threading.Thread(target=keep_alive, daemon=True).start()

    # Run the Flask app
    app.run(host='0.0.0.0', port=8000, debug=True)
