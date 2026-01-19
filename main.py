from pyscript import document

def check(e):
    document["sample"].element.innerHTML = "bruh!"

    # Get radio buttons
    blip = document.querySelector("input[name='blip']:checked")
    blop = document.querySelector("input[name='blop']:checked")

    # Get values
    grade = document["grade"].element.value
    section = document["section"].element.value

    # Validation
    if blip is None or blop is None:
        document["sample"].element.innerHTML = "Please answer all questions."
        return

    # Registration
    if blip.value == "Yes" and blop.value == "Yes":
        document["sample"].element.innerHTML = (
            "Congratulations! You are now registered!<br>"
            + f"Grade {grade} - {section}"
        )
    else:
        document["sample"].element.innerHTML = (
            "Registration failed.<br>"
        )