import re
import random
import string
import hashlib

# Store password hashes during program execution
password_history = []


# Check Password Strength
def check_password(password):
    suggestions = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters")

    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters")

    if not re.search(r"[a-z]", password):
        suggestions.append("Add lowercase letters")

    if not re.search(r"\d", password):
        suggestions.append("Add numbers")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Add special characters")

    if len(password) < 8:
        strength = "Weak"
    elif (len(password) >= 12 and
          re.search(r"[A-Z]", password) and
          re.search(r"[a-z]", password) and
          re.search(r"\d", password) and
          re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)):
        strength = "Strong"
    else:
        strength = "Medium"

    return strength, suggestions


# Generate Strong Password
def generate_password(length=14):
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*")
    ]

    chars = string.ascii_letters + string.digits + "!@#$%^&*"

    password += [random.choice(chars) for _ in range(length - 4)]

    random.shuffle(password)

    return ''.join(password)


# Hash Password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Check Password Reuse
def check_reuse(password):
    return hash_password(password) in password_history


# Save Password
def save_password(password):
    password_history.append(hash_password(password))


# Main Program
while True:

    password = input("\nEnter Password (type 'exit' to quit): ")

    if password.lower() == "exit":
        print("Program Exited.")
        break

    if check_reuse(password):
        print("⚠ Password has been used before!")
        continue

    strength, suggestions = check_password(password)

    print("\nPassword Strength:", strength)

    if suggestions:
        print("\nSuggestions:")
        for s in suggestions:
            print("-", s)

    if strength != "Strong":
        print("\nSuggested Strong Password:")
        print(generate_password())

    save_password(password)
