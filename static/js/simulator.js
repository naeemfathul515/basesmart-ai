// TEXT TO BINARY

function textToBinary() {

    const text =
        document.getElementById("text-input").value;

    const output =
        document.getElementById("binary-output");

    if (!text.length) {

        output.textContent = "Please enter some text.";

        return;

    }

    const bytes = new TextEncoder().encode(text);

    const binary = Array.from(bytes)
        .map(byte => byte.toString(2).padStart(8, "0"))
        .join(" ");

    output.textContent = binary;

}


// BINARY TO TEXT

function binaryToText() {

    const binary =
        document.getElementById("binary-input")
        .value.trim();

    const output =
        document.getElementById("text-output");

    if (!binary) {

        output.textContent = "Please enter binary data.";

        return;

    }

    const groups = binary.split(/\s+/);

    if (!groups.every(group => /^[01]{8}$/.test(group))) {

        output.textContent =
            "Invalid input. Use groups of 8 binary digits.";

        return;

    }

    const bytes = new Uint8Array(
        groups.map(group => parseInt(group, 2))
    );

    try {

        const decoder = new TextDecoder(
            "utf-8",
            { fatal: true }
        );

        output.textContent = decoder.decode(bytes);

    } catch {

        output.textContent =
            "This binary data is not valid UTF-8 text.";

    }

}


// RGB COLOUR CONVERTER

function convertColour() {

    const inputs = ["red", "green", "blue"]
        .map(id => document.getElementById(id).value);

    const [r, g, b] = inputs.map(Number);

    const output =
        document.getElementById("colour-output");

    if (
        inputs.some(value => value.trim() === "") ||
        ![r, g, b].every(value =>
            Number.isInteger(value) &&
            value >= 0 &&
            value <= 255
        )
    ) {

        output.textContent =
            "Please enter whole numbers from 0 to 255.";

        return;

    }

    const hex = "#" + [r, g, b]
        .map(value =>
            value.toString(16).padStart(2, "0")
        )
        .join("")
        .toUpperCase();

    document.getElementById("colour-preview")
        .style.backgroundColor = hex;

    output.textContent =
        "RGB: (" + r + ", " + g + ", " + b + ")" +
        "\nHEX: " + hex +
        "\nRed: " + r.toString(16).padStart(2, "0").toUpperCase() +
        "\nGreen: " + g.toString(16).padStart(2, "0").toUpperCase() +
        "\nBlue: " + b.toString(16).padStart(2, "0").toUpperCase();

}


// DIGITAL SWITCH SIMULATOR

let bits = [0, 0, 0, 0, 0, 0, 0, 0];


function renderSwitches() {

    const container =
        document.getElementById("switches");

    container.innerHTML = "";

    bits.forEach((bit, index) => {

        const button =
            document.createElement("button");

        button.className =
            bit === 1 ? "switch active" : "switch";

        button.textContent = bit;

        button.setAttribute(
            "aria-label",
            "Bit " + (7 - index)
        );

        button.setAttribute(
            "aria-pressed",
            bit === 1 ? "true" : "false"
        );

        button.onclick = () => {

            bits[index] = bits[index] === 0 ? 1 : 0;

            renderSwitches();

        };

        container.appendChild(button);

    });

    const binary = bits.join("");

    const decimal = parseInt(binary, 2);

    const octal = decimal.toString(8);

    const hexadecimal =
        decimal.toString(16).toUpperCase();

    const calculation = bits.map((bit, index) =>
        bit + " × " + Math.pow(2, 7 - index)
    ).join(" + ");

    document.getElementById("switch-output")
        .textContent =
            "Binary: " + binary +
            "\nDecimal: " + decimal +
            "\nOctal: " + octal +
            "\nHexadecimal: " + hexadecimal +
            "\n\nCalculation:\n" +
            calculation + " = " + decimal;

}


function resetSwitches() {

    bits = [0, 0, 0, 0, 0, 0, 0, 0];

    renderSwitches();

}


renderSwitches();