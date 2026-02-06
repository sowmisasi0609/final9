import re

def check_password_strength(password):
    missing = []

    if not re.search(r"[A-Z]", password):
        missing.append("Uppercase letter")

    if not re.search(r"[a-z]", password):
        missing.append("Lowercase letter")

    if not re.search(r"[0-9]", password):
        missing.append("Number")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        missing.append("Special symbol")

    if len(password) < 8:
        missing.append("Minimum length 8 characters")

    if len(missing) == 0:
        strength = "Strong"
    elif len(missing) <= 2:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, missing


password = input("Enter your password: ")
strength, missing = check_password_strength(password)

print("\nPassword Strength:", strength)

if missing:
    print("Missing conditions:")
    for item in missing:
        print("-", item)
else:
    print("All conditions satisfied ✔")
