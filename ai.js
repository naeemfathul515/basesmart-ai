function loadLatestQuiz() {

    const source =
        document.getElementById("data-source");

    try {

        const history = JSON.parse(

            localStorage.getItem(
                "basesmart_quiz_history"
            ) || "[]"

        );

        if (history.length === 0) {

            source.textContent =
                "No completed quiz found. " +
                "You may enter sample data manually.";

            return;

        }

        const latestQuiz =
            history[history.length - 1];

        document.getElementById("difficulty")
            .value = latestQuiz.difficulty;

        document.getElementById("accuracy")
            .value = latestQuiz.accuracy;

        document.getElementById("average-time")
            .value = latestQuiz.average_time;

        source.textContent =
            "Latest quiz results successfully loaded.";

        document.getElementById("prediction-box")
            .hidden = true;

        document.getElementById("error-message")
            .textContent = "";

    } catch (error) {

        source.textContent =
            "Unable to load previous quiz results.";

    }

}


async function predictLearningLevel(event) {

    event.preventDefault();

    const difficulty =
        document.getElementById("difficulty").value;

    const accuracy =
        Number(
            document.getElementById("accuracy").value
        );

    const averageTime =
        Number(
            document.getElementById("average-time").value
        );

    const errorMessage =
        document.getElementById("error-message");

    const predictionBox =
        document.getElementById("prediction-box");

    const button =
        document.getElementById("predict-button");

    errorMessage.textContent = "";

    predictionBox.hidden = true;

    button.disabled = true;

    button.textContent = "AI is analysing...";

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                difficulty: difficulty,

                accuracy: accuracy,

                average_time: averageTime

            })

        });

        const data = await response.json();

        if (data.success) {

            document.getElementById("prediction-level")
                .textContent =
                    data.recommended_level;

            document.getElementById("recommendation")
                .textContent =
                    data.recommendation;

            document.getElementById("prediction-notice")
                .textContent =
                    data.notice || "";

            predictionBox.hidden = false;

            predictionBox.scrollIntoView({

                behavior: "smooth",

                block: "nearest"

            });

        } else {

            errorMessage.textContent = data.error;

        }

    } catch (error) {

        errorMessage.textContent =
            "Unable to connect to the AI server.";

    } finally {

        button.disabled = false;

        button.textContent =
            "Analyse Performance with AI";

    }

}


document.getElementById("ai-form")

    .addEventListener(

        "submit",

        predictLearningLevel

    );


document.getElementById("ai-form")

    .addEventListener("input", function () {

        document.getElementById("data-source")
            .textContent = "Using manually entered performance data.";

        document.getElementById("prediction-box")
            .hidden = true;

    });


loadLatestQuiz();