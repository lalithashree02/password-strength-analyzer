import math
import secrets
import string

COMMON_PASSWORDS = {
    "123456", "123456789", "12345678", "password", "password1",
    "qwerty", "qwerty123", "abc123", "111111", "123123",
    "admin", "letmein", "welcome", "iloveyou", "monkey",
    "dragon", "football", "master", "sunshine", "princess"
}

def has_simple_sequence(password):
    """Detect common ascending/descending runs such as abc or 123."""
    lowered = password.lower()
    sequences = (
        "abcdefghijklmnopqrstuvwxyz",
        "0123456789",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm"
    )
    for sequence in sequences:
        for i in range(len(sequence) - 2):
            part = sequence[i:i + 3]
            if part in lowered or part[::-1] in lowered:
                return True
    return False

def analyze_password(password):
    length = len(password)
    checks = [
        {"label": "At least 12 characters", "passed": length >= 12},
        {"label": "Contains uppercase letters", "passed": any(c.isupper() for c in password)},
        {"label": "Contains lowercase letters", "passed": any(c.islower() for c in password)},
        {"label": "Contains numbers", "passed": any(c.isdigit() for c in password)},
        {"label": "Contains special characters", "passed": any(not c.isalnum() and not c.isspace() for c in password)},
        {"label": "Not a common password", "passed": password.lower() not in COMMON_PASSWORDS},
        {"label": "Avoids simple sequences", "passed": not has_simple_sequence(password)},
        {"label": "Avoids repeated characters", "passed": not (length >= 3 and len(set(password)) == 1)}
    ]

    score = sum(1 for item in checks if item["passed"]) / len(checks) * 100
    common = password.lower() in COMMON_PASSWORDS
    if length == 0:
        strength = "Not rated"
    elif common or score < 35:
        strength = "Weak"
    elif score < 65:
        strength = "Fair"
    elif score < 88:
        strength = "Strong"
    else:
        strength = "Very Strong"

    suggestions = []
    if length < 12:
        suggestions.append("Use at least 12 characters; a longer passphrase is even better.")
    if not any(c.isupper() for c in password):
        suggestions.append("Consider including an uppercase letter.")
    if not any(c.islower() for c in password):
        suggestions.append("Consider including a lowercase letter.")
    if not any(c.isdigit() for c in password):
        suggestions.append("Consider including a number.")
    if not any(not c.isalnum() and not c.isspace() for c in password):
        suggestions.append("Consider including a special character.")
    if common:
        suggestions.append("This is a commonly used password. Choose something unique.")
    if has_simple_sequence(password):
        suggestions.append("Avoid predictable sequences such as abc or 123.")
    if length >= 3 and len(set(password)) == 1:
        suggestions.append("Avoid repeating the same character.")
    if not suggestions and password:
        suggestions.append("Good work. Keep this password unique to one account.")

    # This is only a rough theoretical estimate based on character categories.
    # It is not a true measure of how quickly a password can be cracked.
    pool = 0
    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(not c.isalnum() and not c.isspace() for c in password): pool += 32
    entropy = round(length * math.log2(pool), 1) if length and pool > 0 else 0

    return {
        "score": round(score),
        "strength": strength,
        "checks": checks,
        "suggestions": suggestions,
        "length": length,
        "entropy": entropy,
        "entropy_note": "Rough theoretical estimate only; real password guessability depends on patterns and attacker methods."
    }

def generate_password(length=18):
    """Generate a password using Python's cryptographically secure secrets module."""
    if not 12 <= length <= 32:
        raise ValueError("Length must be between 12 and 32.")

    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+?"
    ]
    password_chars = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)
    password_chars.extend(secrets.choice(alphabet) for _ in range(length - len(password_chars)))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)
