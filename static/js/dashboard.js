// =========================================
// LOAD QUIZ HISTORY
// =========================================

function getQuizHistory() {

    try {

        const history = JSON.parse(

            localStorage.getItem(
                "basesmart_quiz_history"
            ) || "[]"

        );

        if (!Array.isArray(history)) {

            return [];

        }

        return history.filter(session =>

            Number.isFinite(session.questions_answered) &&

            session.questions_answered > 0 &&

            Number.isFinite(session.correct_answers) &&

            Number.isFinite(session.average_time)

        );

    } catch (error) {

        return [];

    }

}


// =========================================
// CALCULATE OVERALL STATISTICS
// =========================================

function displayStatistics(history) {

    let totalQuestions = 0;

    let totalCorrect = 0;

    let totalTime = 0;

    history.forEach(session => {

        totalQuestions += session.questions_answered;

        totalCorrect += session.correct_answers;

        totalTime +=

            session.average_time *
            session.questions_answered;

    });

    const totalIncorrect =
        totalQuestions - totalCorrect;

    const accuracy =
        (totalCorrect / totalQuestions) * 100;

    const averageTime =
        totalTime / totalQuestions;


    document.getElementById("total-quizzes")
        .textContent = history.length;

    document.getElementById("total-questions")
        .textContent = totalQuestions;

    document.getElementById("total-correct")
        .textContent = totalCorrect;

    document.getElementById("total-incorrect")
        .textContent = totalIncorrect;

    document.getElementById("overall-accuracy")
        .textContent = accuracy.toFixed(1) + "%";

    document.getElementById("average-time")
        .textContent = averageTime.toFixed(1) + "s";

}


// =========================================
// LEARNING PROGRESS CHART
// =========================================

function displayProgressChart(history) {

    const chart =
        document.getElementById("progress-chart");

    chart.innerHTML = "";

    const recentSessions = history.slice(-10);

    recentSessions.forEach((session, index) => {

        const sessionNumber =

            history.length -
            recentSessions.length +
            index + 1;

        const accuracy =

            (session.correct_answers /
                session.questions_answered) * 100;

        const row = document.createElement("div");

        row.className = "chart-row";

        const label = document.createElement("div");

        label.className = "chart-label";

        const title = document.createElement("span");

        title.textContent =

            "Quiz " + sessionNumber +
            " — " + session.difficulty;

        const score = document.createElement("span");

        score.textContent =
            accuracy.toFixed(0) + "%";

        label.appendChild(title);

        label.appendChild(score);

        const track = document.createElement("div");

        track.className = "chart-track";

        const bar = document.createElement("div");

        bar.className = "chart-bar";

        bar.style.width =

            Math.max(
                0,
                Math.min(100, accuracy)
            ) + "%";

        track.appendChild(bar);

        row.appendChild(label);

        row.appendChild(track);

        chart.appendChild(row);

    });

}


// =========================================
// IDENTIFY WEAKEST TOPIC
// =========================================

function analyseWeakTopics(history) {

    const topics = new Map();

    history.forEach(session => {

        if (!Array.isArray(session.answers)) {

            return;

        }

        session.answers.forEach(answer => {

            if (!answer.topic) {

                return;

            }

            if (!topics.has(answer.topic)) {

                topics.set(answer.topic, {

                    total: 0,

                    incorrect: 0

                });

            }

            const topic = topics.get(answer.topic);

            topic.total++;

            if (answer.correct === false) {

                topic.incorrect++;

            }

        });

    });


    let weakestTopic = null;

    let highestErrorRate = 0;

    let weakestStats = null;

    topics.forEach((stats, topic) => {

        const errorRate =
            stats.incorrect / stats.total;

        if (errorRate > highestErrorRate) {

            highestErrorRate = errorRate;

            weakestTopic = topic;

            weakestStats = stats;

        }

    });


    if (weakestTopic) {

        document.getElementById("weak-topic")
            .textContent = weakestTopic;

        document.getElementById("weak-description")
            .textContent =

                weakestStats.incorrect +
                " incorrect answers out of " +
                weakestStats.total +

                " questions. Error rate: " +

                (highestErrorRate * 100).toFixed(1) +

                "%. Review this conversion type.";

    } else {

        document.getElementById("weak-topic")
            .textContent = "No weak topic identified";

        document.getElementById("weak-description")
            .textContent =
                "Complete more exercises to develop " +
                "your learning profile.";

    }

}


// =========================================
// GET AI RECOMMENDATION
// =========================================

async function displayAIRecommendation(history) {

    const latestQuiz =
        history[history.length - 1];

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                difficulty: latestQuiz.difficulty,

                accuracy: latestQuiz.accuracy,

                average_time: latestQuiz.average_time

            })

        });

        const data = await response.json();

        if (data.success) {

            document.getElementById("ai-level")
                .textContent = data.recommended_level;

            document.getElementById("ai-recommendation")
                .textContent = data.recommendation;

            document.getElementById("ai-notice")
                .textContent = data.notice || "";

        } else {

            document.getElementById("ai-level")
                .textContent = "Unavailable";

            document.getElementById("ai-recommendation")
                .textContent = data.error;

        }

    } catch (error) {

        document.getElementById("ai-level")
            .textContent = "Connection Error";

        document.getElementById("ai-recommendation")
            .textContent = "Unable to connect to AI server.";

    }

}


// =========================================
// DISPLAY QUIZ HISTORY TABLE
// =========================================

function displayHistory(history) {

    const table =
        document.getElementById("history-table");

    table.innerHTML = "";

    history.slice().reverse().forEach(session => {

        const row = document.createElement("tr");

        const date = new Date(session.date);

        const accuracy =

            (session.correct_answers /
                session.questions_answered) * 100;

        const values = [

            date.toLocaleString("en-GB"),

            session.difficulty,

            session.correct_answers +
                "/" + session.questions_answered,

            accuracy.toFixed(0) + "%",

            session.average_time.toFixed(1) + "s"

        ];

        values.forEach(value => {

            const cell =
                document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);

        });

        table.appendChild(row);

    });

}


// =========================================
// INITIALISE DASHBOARD
// =========================================

function initialiseDashboard() {

    const history = getQuizHistory();

    if (history.length === 0) {

        document.getElementById("empty-state")
            .hidden = false;

        return;

    }

    document.getElementById("dashboard-content")
        .hidden = false;

    displayStatistics(history);

    displayProgressChart(history);

    analyseWeakTopics(history);

    displayHistory(history);

    displayAIRecommendation(history);

}


initialiseDashboard();