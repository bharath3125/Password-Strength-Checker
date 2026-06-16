# Password Strength Checker and Generator

A Python-based cybersecurity project that evaluates password strength, generates secure passwords, and prevents password reuse.

## Features

- Password strength analysis
- Checks:
  - Minimum length
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Strong password generation
- Password hashing using SHA-256
- Password reuse detection
- User-friendly command-line interface

## Technologies Used

- Python
- Regular Expressions (re)
- hashlib
- random
- string

## How It Works

1. User enters a password.
2. The system evaluates its strength.
3. Suggestions are provided for weak passwords.
4. A secure password is generated when needed.
5. Passwords are hashed before storage.
6. Reused passwords are detected and flagged.

## Run the Project

```bash
python password_checker.py
