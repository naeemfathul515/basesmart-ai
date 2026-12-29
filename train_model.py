import pandas as pd
import joblib
import json

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import OrdinalEncoder

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)


# =========================================
# 1. PROJECT FOLDERS
# =========================================

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = (
    BASE_DIR / "dataset" / "student_performance.csv"
)

MODEL_FOLDER = BASE_DIR / "models"

RESULT_FOLDER = BASE_DIR / "results"

MODEL_FOLDER.mkdir(exist_ok=True)

RESULT_FOLDER.mkdir(exist_ok=True)


# =========================================
# 2. LOAD DATASET
# =========================================

data = pd.read_csv(DATASET_PATH)

levels = [
    "Beginner",
    "Intermediate",
    "Advanced"
]

print("=" * 50)

print("BASESMART AI - MACHINE LEARNING")

print("=" * 50)

print(f"\nTotal Dataset Records: {len(data)}")


# =========================================
# 3. SELECT INPUT AND OUTPUT
# =========================================

X = data[[
    "difficulty",
    "accuracy",
    "average_time"
]]

y = data["learning_level"]


# =========================================
# 4. SPLIT TRAINING AND TESTING DATA
# =========================================

X_train, X_test, y_train, y_test = (
    train_test_split(

        X,
        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )
)

print(f"Training Records: {len(X_train)}")

print(f"Testing Records: {len(X_test)}")


# =========================================
# 5. PREPROCESS DATA
# =========================================

preprocessor = ColumnTransformer(

    transformers=[

        (
            "difficulty_encoder",

            OrdinalEncoder(
                categories=[levels]
            ),

            ["difficulty"]
        )

    ],

    remainder="passthrough"

)


# =========================================
# 6. BUILD DECISION TREE MODEL
# =========================================

model = Pipeline([

    ("preprocessor", preprocessor),

    (
        "classifier",

        DecisionTreeClassifier(

            max_depth=4,

            min_samples_leaf=8,

            random_state=42

        )

    )

])


# =========================================
# 7. TRAIN AI MODEL
# =========================================

print("\nTraining AI model...")

model.fit(X_train, y_train)

print("Model training completed!")


# =========================================
# 8. MAKE PREDICTIONS
# =========================================

train_predictions = model.predict(X_train)

test_predictions = model.predict(X_test)


# =========================================
# 9. EVALUATE AI MODEL
# =========================================

training_accuracy = accuracy_score(
    y_train,
    train_predictions
)

testing_accuracy = accuracy_score(
    y_test,
    test_predictions
)

precision = precision_score(

    y_test,

    test_predictions,

    average="macro",

    zero_division=0

)

recall = recall_score(

    y_test,

    test_predictions,

    average="macro",

    zero_division=0

)

f1 = f1_score(

    y_test,

    test_predictions,

    average="macro",

    zero_division=0

)

print("\nMODEL EVALUATION")

print("-" * 50)

print(
    f"Training Accuracy: "
    f"{training_accuracy * 100:.2f}%"
)

print(
    f"Testing Accuracy: "
    f"{testing_accuracy * 100:.2f}%"
)

print(f"Precision: {precision:.4f}")

print(f"Recall: {recall:.4f}")

print(f"F1-Score: {f1:.4f}")


print("\nCLASSIFICATION REPORT")

print(

    classification_report(

        y_test,

        test_predictions,

        labels=levels,

        zero_division=0

    )

)


# =========================================
# 10. SAVE TRAINED MODEL
# =========================================

model_path = (
    MODEL_FOLDER / "learning_model.pkl"
)

joblib.dump(model, model_path)

print("\nAI model successfully saved!")

print(model_path)


# =========================================
# 11. SAVE EVALUATION RESULTS
# =========================================

metrics = {

    "total_records": len(data),

    "training_records": len(X_train),

    "testing_records": len(X_test),

    "training_accuracy": float(training_accuracy),

    "testing_accuracy": float(testing_accuracy),

    "precision": float(precision),

    "recall": float(recall),

    "f1_score": float(f1),

    "dataset_type": "Synthetic"

}

with open(

    RESULT_FOLDER / "model_metrics.json",

    "w"

) as file:

    json.dump(
        metrics,
        file,
        indent=4
    )


# =========================================
# GRAPH 1: DATASET DISTRIBUTION
# =========================================

distribution = data["learning_level"].value_counts()

distribution = distribution.reindex(levels)

plt.figure(figsize=(8, 5))

bars = plt.bar(

    distribution.index,

    distribution.values,

    color=["#38BDF8", "#8B5CF6", "#22C55E"]

)

plt.title("Distribution of Learning Levels")

plt.xlabel("Learning Level")

plt.ylabel("Number of Records")

plt.bar_label(bars)

plt.tight_layout()

plt.savefig(

    RESULT_FOLDER / "dataset_distribution.png",

    dpi=300

)

plt.close()


# =========================================
# GRAPH 2: MODEL ACCURACY
# =========================================

plt.figure(figsize=(8, 5))

bars = plt.bar(

    ["Training Accuracy", "Testing Accuracy"],

    [
        training_accuracy * 100,
        testing_accuracy * 100
    ],

    color=["#38BDF8", "#8B5CF6"]

)

plt.title("Decision Tree Model Accuracy")

plt.ylabel("Accuracy (%)")

plt.ylim(0, 110)

plt.bar_label(
    bars,
    fmt="%.2f%%"
)

plt.tight_layout()

plt.savefig(

    RESULT_FOLDER / "model_accuracy.png",

    dpi=300

)

plt.close()


# =========================================
# GRAPH 3: CONFUSION MATRIX
# =========================================

matrix = confusion_matrix(

    y_test,

    test_predictions,

    labels=levels

)

fig, ax = plt.subplots(figsize=(8, 6))

display = ConfusionMatrixDisplay(

    confusion_matrix=matrix,

    display_labels=levels

)

display.plot(

    cmap="Blues",

    ax=ax,

    colorbar=False

)

ax.set_title("Decision Tree Confusion Matrix")

plt.tight_layout()

plt.savefig(

    RESULT_FOLDER / "confusion_matrix.png",

    dpi=300

)

plt.close()


# =========================================
# GRAPH 4: FEATURE IMPORTANCE
# =========================================

feature_names = [

    "Quiz Difficulty",

    "Accuracy",

    "Average Response Time"

]

importance = model.named_steps[
    "classifier"
].feature_importances_

plt.figure(figsize=(9, 5))

bars = plt.barh(

    feature_names,

    importance,

    color="#38BDF8"

)

plt.title("Decision Tree Feature Importance")

plt.xlabel("Importance Score")

plt.xlim(0, 1.1)

plt.bar_label(
    bars,
    fmt="%.3f"
)

plt.tight_layout()

plt.savefig(

    RESULT_FOLDER / "feature_importance.png",

    dpi=300

)

plt.close()


# =========================================
# 12. TEST SAMPLE AI PREDICTION
# =========================================

sample_student = pd.DataFrame([{

    "difficulty": "Intermediate",

    "accuracy": 80,

    "average_time": 18

}])

prediction = model.predict(sample_student)[0]

print("\nSAMPLE AI PREDICTION")

print("-" * 50)

print("Quiz Difficulty: Intermediate")

print("Accuracy: 80%")

print("Average Response Time: 18 seconds")

print(f"AI Recommended Level: {prediction}")


print("\nAll evaluation graphs saved in:")

print(RESULT_FOLDER)

print("\nMODEL DEVELOPMENT COMPLETED.")