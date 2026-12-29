from app import app, load_learning_model

from pathlib import Path

import pandas as pd
import csv


BASE_DIR = Path(__file__).resolve().parent

RESULT_FOLDER = BASE_DIR / "results"

RESULT_FOLDER.mkdir(exist_ok=True)

client = app.test_client()

test_results = []


# =========================================
# TEST FUNCTION
# =========================================

def run_test(name, expected, function):

    try:

        actual = function()

        status = "PASS" if actual == expected else "FAIL"

    except Exception as error:

        actual = str(error)

        status = "FAIL"

    test_results.append({

        "Test Case": name,

        "Expected Result": str(expected),

        "Actual Result": str(actual),

        "Status": status

    })

    print(f"[{status}] {name}")


# =========================================
# HELPER FUNCTIONS
# =========================================

def convert(number, base):

    response = client.post(

        "/convert",

        json={

            "number": number,

            "base": base

        }

    )

    return response.status_code, response.get_json()


def detect(number):

    response = client.post(

        "/detect",

        json={

            "number": number

        }

    )

    return response.status_code, response.get_json()


def predict(difficulty, accuracy, average_time):

    response = client.post(

        "/predict",

        json={

            "difficulty": difficulty,

            "accuracy": accuracy,

            "average_time": average_time

        }

    )

    return response.status_code, response.get_json()


print("=" * 60)

print("BASESMART AI - SYSTEM TESTING")

print("=" * 60)


# =========================================
# TEST 1: WEBSITE PAGES
# =========================================

print("\nWEBSITE PAGE TESTING\n")

pages = [

    ("/", "Number Base Converter"),

    ("/simulator", "Digital World Simulator"),

    ("/quiz", "Interactive Quiz"),

    ("/ai", "AI Learning Assistant"),

    ("/dashboard", "Performance Dashboard"),

    ("/learn", "Learning Notes")

]


def check_page(url, title):

    response = client.get(url)

    html = response.get_data(as_text=True)

    return (

        response.status_code == 200

        and title in html

        and "site-navigation" in html

    )


for url, title in pages:

    run_test(

        f"Access {url}",

        True,

        lambda url=url, title=title:
            check_page(url, title)

    )


# =========================================
# TEST 2: MATHEMATICAL ACCURACY
# =========================================

print("\nMATHEMATICAL ACCURACY TESTING\n")


conversion_cases = [

    ("1010", 2, "1010", "12", "10", "A"),

    ("1111", 2, "1111", "17", "15", "F"),

    ("77", 8, "111111", "77", "63", "3F"),

    ("25", 10, "11001", "31", "25", "19"),

    ("FF", 16, "11111111", "377", "255", "FF"),

    ("2AF", 16, "1010101111", "1257", "687", "2AF"),

    ("0", 10, "0", "0", "0", "0"),

    ("00001010", 2, "1010", "12", "10", "A")

]


for number, base, binary, octal, decimal, hexadecimal in conversion_cases:

    expected = {

        "binary": binary,

        "octal": octal,

        "decimal": decimal,

        "hexadecimal": hexadecimal

    }

    run_test(

        f"Convert {number} from Base {base}",

        (200, expected),

        lambda number=number, base=base: (

            convert(number, base)[0],

            convert(number, base)[1].get("result")

        )

    )


# =========================================
# TEST 3: INVALID INPUT
# =========================================

print("\nINPUT VALIDATION TESTING\n")


invalid_cases = [

    ("102", 2),

    ("89", 8),

    ("G5", 16),

    ("ABC", 10),

    ("", 10),

    ("-25", 10),

    ("12.5", 10),

    ("101", 3)

]


for number, base in invalid_cases:

    run_test(

        f"Reject invalid input '{number}' Base {base}",

        400,

        lambda number=number, base=base:
            convert(number, base)[0]

    )


# =========================================
# TEST 4: STEP-BY-STEP SOLUTION
# =========================================

print("\nMATHEMATICAL SOLUTION TESTING\n")


def check_place_value():

    status, data = convert("77", 8)

    calculations = [

        int(step["calculation"])

        for step in data["steps"]["steps"]

    ]

    return sum(calculations)


run_test(

    "Octal 77 place-value calculation",

    63,

    check_place_value

)


def check_binary_division():

    status, data = convert("25", 10)

    remainders = [

        step["remainder"]

        for step in data["steps"]["binary_steps"]

    ]

    return "".join(reversed(remainders))


run_test(

    "Decimal 25 repeated division to binary",

    "11001",

    check_binary_division

)


# =========================================
# TEST 5: NUMBER BASE DETECTOR
# =========================================

print("\nNUMBER BASE DETECTOR TESTING\n")


detector_cases = [

    ("1010", {

        "Binary": True,

        "Octal": True,

        "Decimal": True,

        "Hexadecimal": True

    }),

    ("777", {

        "Binary": False,

        "Octal": True,

        "Decimal": True,

        "Hexadecimal": True

    }),

    ("928", {

        "Binary": False,

        "Octal": False,

        "Decimal": True,

        "Hexadecimal": True

    }),

    ("A3F", {

        "Binary": False,

        "Octal": False,

        "Decimal": False,

        "Hexadecimal": True

    }),

    ("XYZ", {

        "Binary": False,

        "Octal": False,

        "Decimal": False,

        "Hexadecimal": False

    })

]


for number, expected in detector_cases:

    run_test(

        f"Detect number base for {number}",

        expected,

        lambda number=number:
            detect(number)[1].get("result")

    )


# =========================================
# TEST 6: AI MODEL INTEGRATION
# =========================================

print("\nARTIFICIAL INTELLIGENCE TESTING\n")


ai_cases = [

    ("Beginner", 30, 45),

    ("Intermediate", 70, 25),

    ("Advanced", 90, 15)

]


def verify_ai_prediction(
    difficulty,
    accuracy,
    average_time
):

    model = load_learning_model()

    student_data = pd.DataFrame([{

        "difficulty": difficulty,

        "accuracy": accuracy,

        "average_time": average_time

    }])

    model_prediction = str(

        model.predict(student_data)[0]

    )

    status, data = predict(

        difficulty,

        accuracy,

        average_time

    )

    website_prediction = data.get(
        "recommended_level"
    )

    print(

        f"Model prediction: {model_prediction} | "

        f"Website prediction: {website_prediction}"

    )

    return (

        status == 200

        and website_prediction == model_prediction

        and website_prediction in [

            "Beginner",

            "Intermediate",

            "Advanced"

        ]

    )


for difficulty, accuracy, average_time in ai_cases:

    run_test(

        f"AI prediction integration - {difficulty}",

        True,

        lambda d=difficulty, a=accuracy, t=average_time:
            verify_ai_prediction(d, a, t)

    )


run_test(

    "Reject accuracy above 100%",

    400,

    lambda: predict("Beginner", 150, 20)[0]

)


run_test(

    "Reject negative response time",

    400,

    lambda: predict("Intermediate", 70, -5)[0]

)


run_test(

    "Reject invalid difficulty",

    400,

    lambda: predict("Unknown", 80, 20)[0]

)


# =========================================
# SAVE TEST RESULTS
# =========================================

output_file = (

    RESULT_FOLDER / "test_results.csv"

)

with open(

    output_file,

    "w",

    newline="",

    encoding="utf-8"

) as file:

    writer = csv.DictWriter(

        file,

        fieldnames=[

            "Test Case",

            "Expected Result",

            "Actual Result",

            "Status"

        ]

    )

    writer.writeheader()

    writer.writerows(test_results)


# =========================================
# FINAL TEST SUMMARY
# =========================================

total = len(test_results)

passed = sum(

    1 for test in test_results

    if test["Status"] == "PASS"

)

failed = total - passed

pass_rate = passed / total * 100


print("\n" + "=" * 60)

print("FINAL TESTING SUMMARY")

print("=" * 60)

print(f"Total Test Cases : {total}")

print(f"Passed           : {passed}")

print(f"Failed           : {failed}")

print(f"Pass Rate        : {pass_rate:.2f}%")

print(f"\nResults saved at:\n{output_file}")

if failed == 0:

    print("\nAll automated system tests passed!")

else:

    print("\nSome tests failed. Please review the results.")

raise SystemExit(0 if failed == 0 else 1)