from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib

app = Flask(__name__)

# Load the trained house rent prediction model
model = joblib.load("house_rent_prediction_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get data from the website
        d = request.get_json()

        # Create input DataFrame
        row = pd.DataFrame({
            "BHK": [int(d["bhk"])],
            "Size": [int(d["size"])],
            "Area Type": [d["area_type"]],
            "Area Locality": [d["locality"]],
            "City": [d["city"]],
            "Furnishing Status": [d["furnishing_status"]],
            "Tenant Preferred": [d["tenant_preferred"]],
            "Bathroom": [int(d["bathroom"])],
            "Point of Contact": [d["point_of_contact"]],
            "Post_Year": [int(d["post_year"])],
            "Post_Month": [int(d["post_month"])],
            "Current_Floor": [int(d["current_floor"])],
            "Total_Floors": [int(d["total_floors"])]
        })

        # Predict rent in log scale
        pred_log = model.predict(row)

        # Convert log prediction back to actual rent
        rent = max(0, float(np.expm1(pred_log[0])))

        # Send result back to website
        return jsonify({
            "success": True,
            "rent": round(rent),
            "formatted_rent": f"₹{round(rent):,}"
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)