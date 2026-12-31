from flask import Flask, render_template_string, request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import Pipeline

# ===========================
# 1. LOAD DATASET
# ===========================
df = pd.read_csv("fitness_data.csv")

# Features and target
X = df[["Age", "BMI", "ExerciseFreq", "HeartRate"]]
y = df["FitnessStatus"]  # "Fit" or "Unfit"

# Encode target labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# ===========================
# 2. TRAIN MODEL (KNN + SCALER)
# ===========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=40
)

# Pipeline = StandardScaler + KNN
model = Pipeline([
    ("scaler", StandardScaler()),
    ("knn", KNeighborsClassifier(n_neighbors=5))
])

model.fit(X_train, y_train)

# Accuracy for display
accuracy = model.score(X_test, y_test)
print(f"Model accuracy on test set: {accuracy * 100:.2f}%")

# ===========================
# 3. RECOMMENDATION LOGIC
# ===========================
def generate_recommendations(age, bmi, exercise, heart_rate, label):
    """
    Returns a list of bullet-point recommendations instead of one long paragraph.
    More detailed and personalised suggestions.
    """
    recs = []

    if label == "Fit":
        recs.append("You are generally in the Fit range based on your inputs. Keep maintaining a healthy routine.")

        # Exercise related
        if exercise < 3:
            recs.append("Increase activity to at least 3–5 days per week (brisk walking, jogging, cycling, or sports).")
        elif exercise >= 5:
            recs.append("Great consistency in exercise! Consider adding strength training 2–3 times per week.")

        # BMI related
        if 18.5 <= bmi <= 24.9:
            recs.append("Your BMI is in the healthy range. Continue with a balanced diet and regular exercise.")
        elif bmi > 24.9:
            recs.append("Your BMI is slightly above the healthy range. Focus on portion control and cutting sugary snacks.")
        elif bmi < 18.5:
            recs.append("Your BMI is below the healthy range. Include calorie-dense but nutritious foods like nuts, milk, and pulses.")

        # Heart rate related
        if heart_rate > 80:
            recs.append("Your resting heart rate is on the higher side. Add light cardio, deep breathing, and good sleep to keep it in check.")
        elif heart_rate < 60:
            recs.append("A low resting heart rate is common in active individuals, but if you feel dizzy or weak, consult a doctor.")

        recs.append("Keep tracking your health parameters regularly to maintain your fitness level.")

    else:  # Unfit
        recs.append("Your parameters fall in the Unfit range. Start with small, sustainable lifestyle changes.")

        # Exercise related
        if exercise == 0:
            recs.append("Begin with 15–20 minutes of easy walking 4–5 days a week, then slowly increase duration.")
        elif exercise <= 2:
            recs.append("Try to increase exercise to at least 3–5 days per week with a mix of walking and light strength exercises.")

        # BMI related
        if bmi >= 30:
            recs.append("Your BMI is in the obese range. Consult a doctor/dietician for a personalised diet and activity plan.")
        elif 25 <= bmi < 30:
            recs.append("Your BMI is in the overweight range. Focus on reducing junk food, sugary drinks, and eating more fruits/vegetables.")
        elif bmi < 18.5:
            recs.append("Your BMI is low. Add nutritious calorie-rich foods and strength training to gain healthy weight.")

        # Heart rate related
        if heart_rate >= 90:
            recs.append("Your resting heart rate is high. Regular light cardio, stress management, and proper sleep can help. Visit a doctor if it stays high.")
        elif 80 <= heart_rate < 90:
            recs.append("Resting heart rate is slightly elevated. Stay hydrated, move more during the day, and improve sleep quality.")

        recs.append("Aim for 7–8 hours of sleep, drink enough water, and avoid sitting for very long hours.")
        recs.append("If you have medical conditions or feel discomfort, consult a healthcare professional before starting intense workouts.")

    return recs

# ===========================
# 4. FLASK WEB APP
# ===========================
app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>FitCheck: Fitness Level Prediction</title>
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #6dd5ed, #2193b0);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        .layout {
            display: flex;
            gap: 20px;
            max-width: 900px;
            width: 100%;
            align-items: flex-start;   /* ✅ prevents same height stretching */
            flex-wrap: wrap;
        }

        /* Main FitCheck Card */
        .main-card {
            background: #fff;
            padding: 25px;
            border-radius: 18px;
            box-shadow: 0 15px 25px rgba(0,0,0,0.2);
            flex: 1 1 55%;
        }

        /* Small Fixed BMI Card */
        .bmi-card {
            background: #fff;
            padding: 20px;
            border-radius: 18px;
            box-shadow: 0 15px 25px rgba(0,0,0,0.2);
            width: 300px;              /* ✅ FIXED WIDTH */
            height: 360px;             /* ✅ FIXED HEIGHT */
            flex-shrink: 0;            /* ✅ prevents stretching */
        }

        h2, h3 {
            text-align: center;
            margin-bottom: 8px;
            color: #333;
        }
        p.subtitle {
            text-align: center;
            margin-top: 0;
            margin-bottom: 18px;
            font-size: 14px;
            color: #555;
        }
        label {
            font-size: 14px;
            color: #333;
            margin-top: 10px;
            display: block;
        }
        input {
            width: 100%;
            padding: 9px;
            margin-top: 5px;
            border: 1px solid #ccc;
            border-radius: 8px;
            font-size: 14px;
        }
        input:focus {
            outline: none;
            border-color: #2193b0;
            box-shadow: 0 0 6px rgba(33, 147, 176, 0.4);
        }
        button {
            width: 100%;
            padding: 11px;
            background-color: #2193b0;
            border: none;
            color: white;
            font-size: 16px;
            border-radius: 8px;
            margin-top: 18px;
            cursor: pointer;
        }
        button:hover {
            background-color: #176b8c;
        }
        .result {
            text-align: center;
            margin-top: 18px;
            font-size: 18px;
            color: #333;
            background: #e0f7fa;
            padding: 10px;
            border-radius: 10px;
        }
        .recommendation {
            margin-top: 10px;
            font-size: 14px;
            color: #333;
            background: #f1f8e9;
            padding: 10px 14px;
            border-radius: 10px;
        }
        .recommendation ul {
            padding-left: 20px;
            margin: 8px 0 0 0;
        }
        .recommendation li {
            margin-bottom: 4px;
        }
        .accuracy {
            text-align: center;
            margin-top: 10px;
            font-size: 13px;
            color: #444;
        }
        .bmi-subtitle {
            text-align: center;
            font-size: 13px;
            color: #555;
            margin-top: 0;
            margin-bottom: 12px;
        }
        .bmi-result {
            margin-top: 10px;
            font-size: 14px;
            text-align: center;
        }
        @media (max-width: 768px) {
            .layout {
                flex-direction: column;
            }
        }
    </style>
</head>
<body>
    <div class="layout">
        <!-- Main FitCheck Card -->
        <div class="main-card">
            <h2>FitCheck 🏋️</h2>
            <p class="subtitle">Intelligent Fitness Level Prediction using KNN</p>
            <form method="POST">
                <label>Age (years)</label>
                <input type="number" name="age" required>

                <label>Body Mass Index (BMI)</label>
                <input type="number" step="0.1" name="bmi" required>

                <label>Exercise Frequency (days per week)</label>
                <input type="number" name="exercise" required>

                <label>Resting Heart Rate (beats per minute)</label>
                <input type="number" name="heart_rate" required>

                <button type="submit">Check Fitness</button>
            </form>
            {% if result %}
            <div class="result">
                💡 Prediction: You are <strong>{{ result }}</strong>.
            </div>
            <div class="recommendation">
                <strong>📌 Recommendations:</strong>
                <ul>
                    {% for rec in recommendations %}
                        <li>{{ rec }}</li>
                    {% endfor %}
                </ul>
            </div>
            {% endif %}
            <div class="accuracy">
                Model accuracy on test data: {{ accuracy }}%
            </div>
        </div>

        <!-- BMI Calculator Card -->
        <div class="bmi-card">
            <h3>BMI Calculator</h3>
            <p class="bmi-subtitle">Calculate your BMI and automatically fill it into the FitCheck form.</p>

            <label>Weight (kg)</label>
            <input type="number" id="bmi_weight" step="0.1">

            <label>Height (cm)</label>
            <input type="number" id="bmi_height" step="0.1">

            <button type="button" onclick="calculateBMI()">Calculate BMI</button>

            <div class="bmi-result" id="bmi_result"></div>
        </div>
    </div>

    <script>
        function calculateBMI() {
            const weight = parseFloat(document.getElementById('bmi_weight').value);
            const heightCm = parseFloat(document.getElementById('bmi_height').value);
            const resultDiv = document.getElementById('bmi_result');

            if (!weight || !heightCm || heightCm <= 0) {
                resultDiv.textContent = "Please enter valid weight and height.";
                return;
            }

            const heightM = heightCm / 100.0;
            const bmi = weight / (heightM * heightM);

            const bmiValue = bmi.toFixed(1);
            resultDiv.textContent = "Your BMI is " + bmiValue;

            // Auto-fill the BMI field in the FitCheck form
            const bmiInput = document.querySelector('input[name="bmi"]');
            if (bmiInput) {
                bmiInput.value = bmiValue;
            }
        }
    </script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    recommendations = []

    if request.method == "POST":
        try:
            age = float(request.form["age"])
            bmi = float(request.form["bmi"])
            exercise = float(request.form["exercise"])
            heart_rate = float(request.form["heart_rate"])

            input_data = [[age, bmi, exercise, heart_rate]]
            prediction = model.predict(input_data)[0]
            label = label_encoder.inverse_transform([prediction])[0]  # "Fit" or "Unfit"

            result = label
            recommendations = generate_recommendations(age, bmi, exercise, heart_rate, label)
        except Exception:
            result = "Error"
            recommendations = ["There was an error processing your input. Please check the values and try again."]

    return render_template_string(
        HTML_TEMPLATE,
        result=result,
        recommendations=recommendations,
        accuracy=f"{accuracy * 100:.2f}"
    )

if __name__ == "__main__":
    app.run(debug=True)
