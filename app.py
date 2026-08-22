from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)


def detect_fake_news(text):
    text_lower = text.lower()

    fake_words = [
        "shocking", "breaking", "100% true", "miracle",
        "secret", "you won't believe", "urgent",
        "guaranteed", "viral", "must share"
    ]

    score = 20

    for word in fake_words:
        if word in text_lower:
            score += 10

    if len(text.split()) < 10:
        score += 15

    if text.isupper():
        score += 10

    score = min(score, 95)

    if score >= 50:
        result = "Likely Fake News"
        status = "fake"
        explanation = "The content contains patterns commonly associated with unreliable or sensational news."
    else:
        result = "Likely Real News"
        status = "real"
        explanation = "The content does not contain many common patterns associated with misleading news."

    return {
        "result": result,
        "confidence": score,
        "status": status,
        "explanation": explanation
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "Please enter some news text."}), 400

    result = detect_fake_news(text)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)