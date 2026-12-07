from flask import Flask, render_template, request, jsonify
from password_checker import analyze_password, generate_password

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")

    if not isinstance(password, str):
        return jsonify({"error": "Password must be text."}), 400
    if len(password) > 256:
        return jsonify({"error": "Please use a password of 256 characters or fewer."}), 400

    # The password is analyzed in memory only. It is not saved to a database or file.
    return jsonify(analyze_password(password))

@app.post("/api/generate")
def generate():
    data = request.get_json(silent=True) or {}
    try:
        length = int(data.get("length", 18))
    except (TypeError, ValueError):
        return jsonify({"error": "Length must be a number."}), 400

    if not 12 <= length <= 32:
        return jsonify({"error": "Choose a length between 12 and 32."}), 400

    return jsonify({"password": generate_password(length)})

if __name__ == "__main__":
    # Local development server. Do not use Flask's debug server for public deployment.
    app.run(host="127.0.0.1", port=5000, debug=False)
