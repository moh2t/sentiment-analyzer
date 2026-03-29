from flask import Flask, render_template, request, jsonify
from analyzer import analyze_text

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Please provide 'text' in the request body"}), 400

    text = data["text"].strip()
    if not text:
        return jsonify({"error": "Text cannot be empty"}), 400

    result = analyze_text(text)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
