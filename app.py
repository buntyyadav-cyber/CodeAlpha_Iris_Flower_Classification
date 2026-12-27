from flask import Flask, render_template, request
import os
import joblib

# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Create Flask application
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

# Load trained Iris model
MODEL_PATH = os.path.join(BASE_DIR, "models", "iris_model.joblib")
model = joblib.load(MODEL_PATH)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Predict Iris Flower
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get input values from HTML form
        sepal_length = float(request.form["sepal_length"])
        sepal_width = float(request.form["sepal_width"])
        petal_length = float(request.form["petal_length"])
        petal_width = float(request.form["petal_width"])

        # Prepare input for machine learning model
        features = [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]]

        # Make prediction
        prediction = model.predict(features)[0]

        # Convert predicted class into flower name
        flower_names = {
            0: "Iris Setosa",
            1: "Iris Versicolor",
            2: "Iris Virginica"
        }

        result = flower_names.get(int(prediction), str(prediction))

        return render_template(
            "index.html",
            prediction=result
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction="Error: " + str(e)
        )


# Run Application
if __name__ == "__main__":
    app.run(debug=True)