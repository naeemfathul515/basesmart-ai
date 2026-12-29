from flask import Flask, render_template, request, jsonify

from pathlib import Path

from functools import lru_cache

import math
import pandas as pd
import joblib

from converter import (
    convert_number,
    generate_steps,
    detect_number_base
)


app = Flask(__name__)


MODEL_PATH = (
    Path(__file__).resolve().parent
    / "models"
    / "learning_model.pkl"
)


@lru_cache(maxsize=1)
def load_learning_model():

    return joblib.load(MODEL_PATH)


# =========================================
# WEBSITE PAGES
# =========================================

@app.route("/")
def home():

    return render_template("index.html")


@app.route("/simulator")
def simulator():

    return render_template("simulator.html")


@app.route("/quiz")
def quiz():

    return render_template("quiz.html")


@app.route("/ai")
def ai_assistant():

    return render_template("ai.html")


@app.route("/dashboard")
def dashboard():

    return render_template("dashboard.html")


# =========================================
# NUMBER BASE CONVERTER
# =========================================

@app.route("/convert", methods=["POST"])
def convert():

    try:

        data = request.get_json(silent=True) or {}

        number = data["number"]

        if not isinstance(number, str):

            raise ValueError(
                "Please enter a valid number."
            )

        source_base = int(data["base"])

        result = convert_number(
            number,
            source_base
        )

        steps = generate_steps(
            number,
            source_base
        )

        return jsonify({

            "success": True,

            "result": result,

            "steps": steps

        })

    except (ValueError, TypeError, KeyError) as error:

        return jsonify({

            "success": False,

            "error": str(error)

        }), 400


# =========================================
# NUMBER BASE DETECTOR
# =========================================

@app.route("/detect", methods=["POST"])
def detect():

    try:

        data = request.get_json(silent=True) or {}

        number = data["number"]

        if not isinstance(number, str):

            raise ValueError(
                "Please enter a valid number."
            )

        result = detect_number_base(number)

        return jsonify({

            "success": True,

            "result": result

        })

    except (ValueError, TypeError, KeyError) as error:

        return jsonify({

            "success": False,

            "error": str(error)

        }), 400


# =========================================
# AI PREDICTION
# =========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json(silent=True) or {}

        difficulty = data["difficulty"]

        accuracy = float(data["accuracy"])

        average_time = float(data["average_time"])


        if difficulty not in [

            "Beginner",

            "Intermediate",

            "Advanced"

        ]:

            raise ValueError(
                "Invalid difficulty level."
            )


        if (
            not math.isfinite(accuracy)
            or accuracy < 0
            or accuracy > 100
        ):

            raise ValueError(
                "Accuracy must be between 0 and 100."
            )


        if (
            not math.isfinite(average_time)
            or average_time < 0
        ):

            raise ValueError(
                "Response time must be valid."
            )


        student_data = pd.DataFrame([{

            "difficulty": difficulty,

            "accuracy": accuracy,

            "average_time": average_time

        }])


        model = load_learning_model()

        prediction = str(
            model.predict(student_data)[0]
        )


        recommendations = {

            "Beginner": (
                "Practise basic binary and decimal "
                "conversions using place values."
            ),

            "Intermediate": (
                "Practise conversions involving "
                "octal, decimal and hexadecimal."
            ),

            "Advanced": (
                "Try challenging conversions between "
                "binary, octal and hexadecimal."
            )

        }


        notice = ""

        if average_time < 2 or average_time > 90:

            notice = (
                "Response time is outside the simulated "
                "training range. Interpret the result "
                "with extra caution."
            )


        return jsonify({

            "success": True,

            "recommended_level": prediction,

            "recommendation": recommendations[prediction],

            "notice": notice,

            "model": "Decision Tree Classifier"

        })


    except FileNotFoundError:

        return jsonify({

            "success": False,

            "error": "AI model not found. Train the model first."

        }), 503


    except (ValueError, TypeError, KeyError) as error:

        return jsonify({

            "success": False,

            "error": str(error)

        }), 400




@app.route("/learn")
def learn():

    return render_template("learn.html")


if __name__ == "__main__":

    app.run(debug=True)