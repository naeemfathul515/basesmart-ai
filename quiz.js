let questions = [];
let answers = [];
let currentQuestion = 0;
let correctAnswers = 0;
let questionStartTime = 0;
let selectedLevel = "Beginner";
let answered = false;

const TOTAL_QUESTIONS = 10;


function generateQuestions(level) {

    const generated = [];
    const used = new Set();

    const basePairs = {
        Beginner: [
            [2, 10],
            [10, 2]
        ],

        Intermediate: [
            [8, 10],
            [10, 8],
            [16, 10],
            [10, 16]
        ],

        Advanced: [
            [2, 16],
            [16, 2],
            [8, 16],
            [16, 8],
            [2, 8],
            [8, 2]
        ]
    };

    const ranges = {
        Beginner: 31,
        Intermediate: 255,
        Advanced: 1023
    };

    const pairs = basePairs[level];

    while (generated.length < TOTAL_QUESTIONS) {

        const decimal =
            Math.floor(Math.random() * ranges[level]) + 1;

        const pair =
            pairs[Math.floor(Math.random() * pairs.length)];

        const [sourceBase, targetBase] = pair;

        const key =
            decimal + "-" + sourceBase + "-" + targetBase;

        if (used.has(key)) {
            continue;
        }

        used.add(key);

        generated.push({

            number: decimal
                .toString(sourceBase)
                .toUpperCase(),

            sourceBase: sourceBase,

            targetBase: targetBase,

            answer: decimal
                .toString(targetBase)
                .toUpperCase(),

            topic: `Base ${sourceBase} to Base ${targetBase}`

        });

    }

    return generated;

}


function startQuiz() {

    selectedLevel =
        document.getElementById("difficulty").value;

    questions = generateQuestions(selectedLevel);

    answers = [];

    currentQuestion = 0;

    correctAnswers = 0;

    document.getElementById("start-screen").hidden = true;

    document.getElementById("result-screen").hidden = true;

    document.getElementById("quiz-screen").hidden = false;

    showQuestion();

}


function showQuestion() {

    answered = false;

    const question = questions[currentQuestion];

    document.getElementById("level-display")
        .textContent = selectedLevel + " Level";

    document.getElementById("question-counter")
        .textContent =
            "Question " + (currentQuestion + 1) +
            " of " + TOTAL_QUESTIONS;

    document.getElementById("progress-bar")
        .style.width =
            (currentQuestion / TOTAL_QUESTIONS * 100) + "%";

    document.getElementById("question-text")
        .textContent =
            "Convert " + question.number +
            " (Base " + question.sourceBase + ")" +
            " to Base " + question.targetBase + ".";

    const input = document.getElementById("answer");

    input.value = "";

    input.disabled = false;

    document.getElementById("feedback").hidden = true;

    document.getElementById("next-button").hidden = true;

    document.getElementById("submit-button").disabled = false;

    questionStartTime = performance.now();

    input.focus();

}


function submitAnswer(event) {

    event.preventDefault();

    if (answered) {
        return;
    }

    const input = document.getElementById("answer");

    const userAnswer = input.value.trim().toUpperCase();

    const question = questions[currentQuestion];

    const feedback = document.getElementById("feedback");

    const validDigits = "0123456789ABCDEF"
        .slice(0, question.targetBase);

    feedback.hidden = false;

    if (
        !userAnswer ||
        !Array.from(userAnswer).every(
            digit => validDigits.includes(digit)
        )
    ) {

        feedback.className = "feedback incorrect";

        feedback.textContent =
            "Please enter valid digits for Base " +
            question.targetBase + ".";

        return;

    }

    const responseTime =
        (performance.now() - questionStartTime) / 1000;

    const normalizedAnswer =
        userAnswer.replace(/^0+(?=.)/, "");

    const isCorrect =
        normalizedAnswer === question.answer;

    answered = true;

    if (isCorrect) {

        correctAnswers++;

        feedback.className = "feedback correct";

        feedback.textContent =
            "Correct! Well done.";

    } else {

        feedback.className = "feedback incorrect";

        feedback.textContent =
            "Incorrect. The correct answer is " +
            question.answer +
            " (Base " + question.targetBase + ").";

    }

    answers.push({

        question: question.number,

        source_base: question.sourceBase,

        target_base: question.targetBase,

        topic: question.topic,

        user_answer: userAnswer,

        correct_answer: question.answer,

        correct: isCorrect,

        response_time: Number(responseTime.toFixed(2))

    });

    document.getElementById("progress-bar")
        .style.width =
            ((currentQuestion + 1) /
                TOTAL_QUESTIONS * 100) + "%";

    input.disabled = true;

    document.getElementById("submit-button").disabled = true;

    const nextButton =
        document.getElementById("next-button");

    nextButton.hidden = false;

    nextButton.textContent =
        currentQuestion === TOTAL_QUESTIONS - 1
            ? "View Results"
            : "Next Question";

}


function nextQuestion() {

    if (!answered) {
        return;
    }

    currentQuestion++;

    if (currentQuestion >= TOTAL_QUESTIONS) {

        finishQuiz();

    } else {

        showQuestion();

    }

}


function finishQuiz() {

    document.getElementById("quiz-screen").hidden = true;

    document.getElementById("result-screen").hidden = false;

    const incorrectAnswers =
        TOTAL_QUESTIONS - correctAnswers;

    const accuracy =
        (correctAnswers / TOTAL_QUESTIONS) * 100;

    const averageTime =
        answers.reduce(
            (total, answer) =>
                total + answer.response_time,
            0
        ) / TOTAL_QUESTIONS;

    document.getElementById("correct-result")
        .textContent =
            correctAnswers + "/" + TOTAL_QUESTIONS;

    document.getElementById("incorrect-result")
        .textContent = incorrectAnswers;

    document.getElementById("accuracy-result")
        .textContent = accuracy.toFixed(0) + "%";

    document.getElementById("time-result")
        .textContent = averageTime.toFixed(1) + "s";

    let message;

    if (accuracy >= 80) {

        message = "Excellent work! Keep practising.";

    } else if (accuracy >= 50) {

        message = "Good effort! Review your mistakes.";

    } else {

        message = "Keep practising the basic concepts.";

    }

    document.getElementById("performance-message")
        .textContent = message;

    const session = {

        date: new Date().toISOString(),

        difficulty: selectedLevel,

        questions_answered: TOTAL_QUESTIONS,

        correct_answers: correctAnswers,

        incorrect_answers: incorrectAnswers,

        accuracy: accuracy,

        average_time: Number(averageTime.toFixed(2)),

        answers: answers

    };

    try {

        const history = JSON.parse(

            localStorage.getItem("basesmart_quiz_history")
            || "[]"

        );

        history.push(session);

        localStorage.setItem(

            "basesmart_quiz_history",

            JSON.stringify(history)

        );

        document.getElementById("save-message")
            .textContent = "Your performance has been saved.";

    } catch (error) {

        document.getElementById("save-message")
            .textContent =
                "Your results could not be saved on this browser.";

    }

}


function restartQuiz() {

    document.getElementById("result-screen").hidden = true;

    document.getElementById("quiz-screen").hidden = true;

    document.getElementById("start-screen").hidden = false;

}


document.getElementById("answer-form")
    .addEventListener("submit", submitAnswer);