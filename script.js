async function convertNumber() {

    const number = document.getElementById("number").value;

    const base = document.getElementById("base").value;

    const errorMessage = document.getElementById("error-message");

    errorMessage.textContent = "";

    try {

        const response = await fetch("/convert", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                number: number,
                base: base
            })

        });

        const data = await response.json();

        if (data.success) {

            document.getElementById("binary").textContent =
                data.result.binary;

            document.getElementById("octal").textContent =
                data.result.octal;

            document.getElementById("decimal").textContent =
                data.result.decimal;

            document.getElementById("hexadecimal").textContent =
                data.result.hexadecimal;

            displaySteps(data.steps, data.result);

        } else {

            clearResults();

            errorMessage.textContent = data.error;

        }

    } catch (error) {

        clearResults();

        errorMessage.textContent =
            "Unable to connect to the server.";

    }

}


function displaySteps(data, result) {

    const solutionBox =
        document.getElementById("solution-box");

    const content =
        document.getElementById("solution-content");

    solutionBox.hidden = false;

    let formula = data.steps.map(step =>
        `(${step.digit_value} × ${data.source_base}<sup>${step.power}</sup>)`
    ).join(" + ");

    let calculations = data.steps.map(step =>
        step.calculation
    ).join(" + ");

    content.innerHTML = `

        <h3>Step 1: Convert to Decimal</h3>

        <div class="formula">

            ${data.number}<sub>${data.source_base}</sub>

            = ${formula}

            <br><br>

            = ${calculations}

            <br><br>

            = <strong>${data.decimal}<sub>10</sub></strong>

        </div>

        ${createDivisionTable(
            "Step 2: Convert Decimal to Binary",
            data.binary_steps,
            result.binary,
            2
        )}

        ${createDivisionTable(
            "Step 3: Convert Decimal to Octal",
            data.octal_steps,
            result.octal,
            8
        )}

        ${createDivisionTable(
            "Step 4: Convert Decimal to Hexadecimal",
            data.hexadecimal_steps,
            result.hexadecimal,
            16
        )}

    `;

}


function createDivisionTable(title, steps, answer, base) {

    let rows = steps.map(step => `

        <tr>

            <td>${step.number} ÷ ${step.base}</td>

            <td>${step.quotient}</td>

            <td>${step.remainder}</td>

        </tr>

    `).join("");

    return `

        <h3>${title}</h3>

        <div class="table-wrapper">

            <table>

                <thead>

                    <tr>

                        <th>Division</th>

                        <th>Quotient</th>

                        <th>Remainder</th>

                    </tr>

                </thead>

                <tbody>

                    ${rows}

                </tbody>

            </table>

        </div>

        <p>Read the remainders from bottom to top.</p>

        <div class="final-answer">

            Final Answer: ${answer}<sub>${base}</sub>

        </div>

    `;

}


function clearResults() {

    document.getElementById("binary").textContent = "-";

    document.getElementById("octal").textContent = "-";

    document.getElementById("decimal").textContent = "-";

    document.getElementById("hexadecimal").textContent = "-";

    document.getElementById("solution-box").hidden = true;

    document.getElementById("solution-content").innerHTML = "";

}


function resetConverter() {

    document.getElementById("number").value = "";

    document.getElementById("base").value = "2";

    document.getElementById("error-message").textContent = "";

    clearResults();

}


async function detectBase() {

    const number =
        document.getElementById("detect-number").value;

    const results =
        document.getElementById("detector-results");

    const message =
        document.getElementById("detector-message");

    results.innerHTML = "";

    message.textContent = "";

    try {

        const response = await fetch("/detect", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                number: number
            })

        });

        const data = await response.json();

        if (data.success) {

            let validCount = 0;

            for (const [base, valid] of
                 Object.entries(data.result)) {

                if (valid) {
                    validCount++;
                }

                results.innerHTML += `

                    <div class="detector-card
                        ${valid ? "valid" : "invalid"}">

                        <h3>${base}</h3>

                        <p>
                            ${valid ? "✓ Valid" : "✕ Invalid"}
                        </p>

                    </div>

                `;

            }

            if (validCount === 0) {

                message.textContent =
                    "No valid number base found.";

            } else if (validCount === 1) {

                message.textContent =
                    "One possible number base detected.";

            } else {

                message.textContent =
                    "Multiple number bases are possible. " +
                    "The original base depends on the context.";

            }

        } else {

            message.textContent = data.error;

        }

    } catch (error) {

        message.textContent =
            "Unable to connect to the server.";

    }

}