# Sentinel — Password Strength Analyzer

A beginner-friendly cybersecurity learning project built with Python, Flask, HTML, CSS and JavaScript.

## Features
- Checks password length and character categories.
- Flags a small built-in list of common passwords.
- Detects simple sequences and all-one-character repetition.
- Displays a strength category, checklist and improvement suggestions.
- Shows a rough theoretical entropy estimate for learning purposes.
- Generates passwords using Python's `secrets` module.
- Does not save passwords to a database or file.

## Run on Windows
1. Install Python 3.
2. Open this folder in VS Code.
3. Open the VS Code terminal.
4. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

6. Start the app:

   ```powershell
   python app.py
   ```

7. Open http://127.0.0.1:5000 in your browser.

## Project structure
- `app.py` — Flask routes and web server.
- `password_checker.py` — password analysis and secure generation.
- `templates/index.html` — page structure.
- `static/style.css` — dark cybersecurity design.
- `static/script.js` — interactive frontend behavior.

## Learning and security notes
- `secrets` is designed for security-sensitive random values. Do not use Python's ordinary `random` module for password generation.
- The entropy figure is a rough theoretical estimate based on character categories. It is not a reliable prediction of cracking time and can overestimate passwords with predictable patterns.
- The common-password list is intentionally small for this educational project; it is not a complete breached-password database.
- The application analyzes passwords in memory and does not intentionally persist them. Do not enter a real password that you use for an important account into a classroom demo.
- The Flask development server is for local demonstration only. Do not expose it publicly as a production service.
- A production login system should use a dedicated password-hashing algorithm such as Argon2id, scrypt or bcrypt, with unique salts and appropriate parameters. Fast hashes such as plain SHA-256 are not suitable for storing login passwords.
