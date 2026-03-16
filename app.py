from flask import Flask, request, render_template
from config import TEMP_IMAGE_PATH
from services.image_processing import get_damage_score
from services.scoring import calculate_physical_score
from services.prediction import predict_refurbish_value
from database import save_device
import sqlite3
from web3 import Web3
# Blockchain import
from blockchain.store_data import store_device_data

import datetime

app = Flask(__name__)
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/predictor")
def predictor():
    return render_template("predictor.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:

        # Save uploaded image
        uploaded_file = request.files["image"]
        uploaded_file.save(TEMP_IMAGE_PATH)

        # Device details
        brand = request.form["brand"]
        model = request.form["model"]
        year = int(request.form["year"])

        # Calculate device age
        current_year = datetime.datetime.now().year
        age = current_year - year

        # Battery mapping
        battery_status = request.form["battery_status"]

        battery_map = {
            "excellent": 90,
            "good": 75,
            "average": 55,
            "poor": 35
        }

        battery = battery_map.get(battery_status, 50)

        # Working condition checks
        screen = request.form["screen"]
        touch = request.form["touch"]
        speaker = request.form["speaker"]
        camera = request.form["camera"]

        working = 0

        if screen == "yes":
            working += 2.5
        if touch == "yes":
            working += 2.5
        if speaker == "yes":
            working += 2.5
        if camera == "yes":
            working += 2.5

        # Convert working score to label
        if working >= 7.5:
            working_condition = "Good"
        elif working >= 5:
            working_condition = "Average"
        else:
            working_condition = "Poor"

        # Physical condition score
        physical_score = calculate_physical_score(
            age,
            battery,
            working,
            brand
        )

        # CNN Damage Score
        damage_score = get_damage_score(TEMP_IMAGE_PATH)

        # Random Forest Prediction
        refurbish_value, confidence = predict_refurbish_value(
            physical_score,
            damage_score
        )

        # Recommendation
        if refurbish_value >= 6:
            recommendation = "REFURBISH"
        else:
            recommendation = "RECYCLE"

        # Risk level
        if refurbish_value >= 7:
            risk = "Low"
        elif refurbish_value >= 5:
            risk = "Medium"
        else:
            risk = "High"

        save_device((
    brand,
    model,
    working_condition,
    physical_score,
    damage_score,
    refurbish_value,
    recommendation
))
        tx = {
        'from': w3.eth.accounts[0],
        'to': w3.eth.accounts[1],
        'value': w3.to_wei(0, 'ether')
    }

        tx_hash = w3.eth.send_transaction(tx)
        
        # Render result page
        return render_template(
            "result.html",
            brand=brand,
            model=model,
            year=year,
            working_condition=working_condition,
            physical_score=round(physical_score, 2),
            damage_score=round(damage_score, 2),
            refurbish_value=round(refurbish_value, 2),
            confidence=confidence,
            recommendation=recommendation,
            risk=risk,
        )

    except Exception as e:
        return f"Error occurred: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)