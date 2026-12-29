def convert_number(number, source_base):

    number = number.strip().upper()

    valid_digits = {
        2: "01",
        8: "01234567",
        10: "0123456789",
        16: "0123456789ABCDEF"
    }

    if source_base not in valid_digits:
        raise ValueError("Invalid number base.")

    if not number:
        raise ValueError("Please enter a number.")

    if len(number) > 64:
        raise ValueError("Maximum input is 64 digits.")

    if any(digit not in valid_digits[source_base]
           for digit in number):
        raise ValueError(
            f"Invalid number for Base {source_base}."
        )

    decimal = int(number, source_base)

    return {
        "binary": bin(decimal)[2:],
        "octal": oct(decimal)[2:],
        "decimal": str(decimal),
        "hexadecimal": hex(decimal)[2:].upper()
    }


def generate_steps(number, source_base):

    number = number.strip().upper()

    result = convert_number(number, source_base)

    decimal = int(result["decimal"])

    digits = "0123456789ABCDEF"

    steps = []

    for index, digit in enumerate(number):

        power = len(number) - index - 1

        digit_value = digits.index(digit)

        calculation = digit_value * (source_base ** power)

        steps.append({
            "digit": digit,
            "digit_value": digit_value,
            "power": power,
            "calculation": str(calculation)
        })

    return {
        "number": number,
        "source_base": source_base,
        "decimal": str(decimal),
        "steps": steps,
        "binary_steps": division_steps(decimal, 2),
        "octal_steps": division_steps(decimal, 8),
        "hexadecimal_steps": division_steps(decimal, 16)
    }


def division_steps(decimal, target_base):

    digits = "0123456789ABCDEF"

    steps = []

    current = decimal

    if current == 0:

        return [{
            "number": "0",
            "base": target_base,
            "quotient": "0",
            "remainder": "0"
        }]

    while current > 0:

        quotient = current // target_base

        remainder = current % target_base

        steps.append({
            "number": str(current),
            "base": target_base,
            "quotient": str(quotient),
            "remainder": digits[remainder]
        })

        current = quotient

    return steps


def detect_number_base(number):

    number = number.strip().upper()

    if not number:
        raise ValueError("Please enter a number.")

    if len(number) > 64:
        raise ValueError("Maximum input is 64 digits.")

    number_bases = {
        "Binary": "01",
        "Octal": "01234567",
        "Decimal": "0123456789",
        "Hexadecimal": "0123456789ABCDEF"
    }

    results = {}

    for base_name, valid_digits in number_bases.items():

        results[base_name] = all(
            digit in valid_digits
            for digit in number
        )

    return results