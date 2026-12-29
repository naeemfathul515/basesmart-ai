import pandas as pd
import numpy as np

from pathlib import Path


# Random seed for reproducible results

rng = np.random.default_rng(42)


# Dataset settings

TOTAL_RECORDS = 500

QUESTIONS_PER_QUIZ = 10

levels = [
    "Beginner",
    "Intermediate",
    "Advanced"
]

records = []


# Simulated probability of answering correctly.
# Rows = student learning profile.
# Columns = quiz difficulty.

success_probabilities = [
    [0.70, 0.40, 0.20],
    [0.88, 0.70, 0.45],
    [0.96, 0.90, 0.78]
]


# Generate 500 simulated student records

for i in range(TOTAL_RECORDS):

    # Simulated learning profile

    ability = i % 3

    # Random quiz difficulty

    difficulty_index = int(rng.integers(0, 3))

    difficulty = levels[difficulty_index]

    probability = success_probabilities[
        ability
    ][difficulty_index]


    # Generate number of correct answers

    correct_answers = int(
        rng.binomial(
            QUESTIONS_PER_QUIZ,
            probability
        )
    )

    incorrect_answers = (
        QUESTIONS_PER_QUIZ - correct_answers
    )


    # Calculate mathematical accuracy

    accuracy = (
        correct_answers / QUESTIONS_PER_QUIZ
    ) * 100


    # Simulate average response time

    expected_time = (
        28 + (difficulty_index * 7)
        - (ability * 6)
    )

    response_times = rng.normal(
        expected_time,
        8,
        QUESTIONS_PER_QUIZ
    )

    response_times = np.clip(
        response_times,
        2,
        90
    )

    average_time = round(
        float(np.mean(response_times)),
        2
    )


    # Target learning level

    learning_level = levels[ability]


    # Store record

    records.append({

        "difficulty": difficulty,

        "accuracy": accuracy,

        "average_time": average_time,

        "correct_answers": correct_answers,

        "incorrect_answers": incorrect_answers,

        "questions_answered": QUESTIONS_PER_QUIZ,

        "learning_level": learning_level

    })


# Convert records into a DataFrame

df = pd.DataFrame(records)


# Shuffle the dataset

df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


# Create dataset folder

dataset_folder = (
    Path(__file__).resolve().parent / "dataset"
)

dataset_folder.mkdir(
    parents=True,
    exist_ok=True
)


# Save CSV file

file_path = (
    dataset_folder / "student_performance.csv"
)

df.to_csv(
    file_path,
    index=False
)


# Display dataset information

print("=" * 50)

print("BASESMART AI - DATASET GENERATOR")

print("=" * 50)

print("\nDataset successfully generated!")

print(f"\nTotal Records: {len(df)}")

print(f"Total Columns: {len(df.columns)}")

print("\nLearning Level Distribution:")

print(df["learning_level"].value_counts())

print("\nFirst 10 Records:")

print(df.head(10).to_string(index=False))

print("\nMissing Values:")

print(df.isnull().sum())

print(f"\nDataset saved at:\n{file_path}")

print("\nDataset generation completed.")