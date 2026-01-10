from flask import Flask, request, jsonify, render_template
import pandas as pd
import joblib
import os

# 1. Initialize Flask app
app = Flask(__name__)

# 2. Load the trained XGBoost model
# Make sure the file path matches your project structure
MODEL_PATH = os.path.join("model", "student_risk_model.pkl")

try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")

# 3. Define the Root route (Frontend)
@app.route('/')
def home():
    # This renders the index.html from your 'templates' folder
    return render_template('index.html')

# 4. Define the Prediction route (API)
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from the frontend fetch request
        data = request.get_json()
        
        # Create a DataFrame with the EXACT 5 columns used during retraining
        # Column order: G1, G2, studytime, failures, absences
        df_input = pd.DataFrame([[
            data['G1'], 
            data['G2'], 
            data['studytime'], 
            data['failures'], 
            data['absences']
        ]], columns=['G1', 'G2', 'studytime', 'failures', 'absences'])

        # Generate prediction (0 or 1)
        prediction = model.predict(df_input)[0]
        
        # Generate probability for the "At-Risk" class (index 1)
        probability = model.predict_proba(df_input)[0][1]

        # Return the result as JSON
        return jsonify({
            "prediction": int(prediction),      # 1 = At-Risk, 0 = Not At-Risk
            "probability": float(probability)   # Percentage confidence
        })

    except Exception as e:
        # If something goes wrong (e.g., missing data), return the error
        return jsonify({"error": str(e)})

# 5. Run the application
if __name__ == "__main__":
    app.run(debug=True)