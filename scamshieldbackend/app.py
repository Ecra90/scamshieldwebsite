from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
CORS(app)

# -------------------------
# Helper Functions
# -------------------------

def detect_urls(text):
    url_pattern = r'(https?://\S+)'
    return re.findall(url_pattern, text)

def detect_phone_numbers(text):
    phone_pattern = r'(\+?\d[\d\s]{8,}\d)'
    return re.findall(phone_pattern, text)

def analyze_text(text):
    text = text.lower()

    score = 5
    reasons = []
    flags = []

    high_risk_keywords = [
        "send money",
        "urgent",
        "immediately",
        "your account will be closed",
        "verify your account",
        "you have won",
        "lottery",
        "guaranteed profit",
        "investment opportunity",
        "bitcoin doubling",
        "mpesa",
        "withdraw now"
    ]

    medium_risk_keywords = [
        "click here",
        "limited time",
        "act fast",
        "offer ends",
        "earn money fast",
        "job opportunity"
    ]

    for kw in high_risk_keywords:
        if kw in text:
            score += 18
            reasons.append(f"High-risk phrase detected: '{kw}'")

    for kw in medium_risk_keywords:
        if kw in text:
            score += 10
            reasons.append(f"Suspicious phrase: '{kw}'")

    urls = detect_urls(text)
    if urls:
        score += 20
        reasons.append("Contains external link(s)")
        flags.append(urls)

    phones = detect_phone_numbers(text)
    if phones:
        score += 15
        reasons.append("Contains phone number / contact request")
        flags.append(phones)

    if "!" in text and text.count("!") > 3:
        score += 5
        reasons.append("Excessive urgency punctuation")

    if len(text.split()) < 5:
        score += 5
        reasons.append("Very short message (common scam pattern)")

    score = min(score, 100)

    if score >= 75:
        risk = "HIGH RISK 🚨"
    elif score >= 40:
        risk = "MEDIUM RISK ⚠️"
    else:
        risk = "LOW RISK ✅"

    return {
        "scam_score": score,
        "risk_level": risk,
        "reasons": reasons,
        "flags": flags,
        "confidence": f"{min(score + 10, 100)}%"
    }

# -------------------------
# Routes
# -------------------------

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "name": "Scam Shield API v2"
    })

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    result = analyze_text(data["text"])

    return jsonify(result)

# -------------------------
# RUN SERVER (FIXED PART)
# -------------------------

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)