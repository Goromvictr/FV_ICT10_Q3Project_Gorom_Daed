from pyscript import document, display, window

def on_submit(event):
    event.preventDefault()

    username = document.getElementById("username").value
    password = document.getElementById("password").value
    output = document.getElementById("output")

    messages = []

    if len(username) <= 7:
        missing_user = 7 - len(username)
        messages.append(f"Username needs {missing_user} more character(s).")

    if len(password) < 10:
        missing_pass = 10 - len(password)
        messages.append(f"Password needs {missing_pass} more character(s).")

    if not any(char.isalpha() for char in password):
        messages.append("Password needs at least 1 letter.")

    if not any(char.isdigit() for char in password):
        messages.append("Password needs at least 1 number.")

    output.style.display = "block"

    if messages:
        output.innerHTML = "<br>".join(messages)
        output.style.color = "#7D1414"

    else:
        output.innerHTML = "Account created successfully! Redirecting..."
        output.style.color = "#000000"

        window.location.href = "Team Checker.html"