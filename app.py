
from flask import Flask, render_template, request, jsonify

from bots.campus_bot import campus_response
from bots.courses_bot import courses_response
from bots.faculty_bot import faculty_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    question = data.get("message", "").strip()
    bot_type = data.get("bot", "campus")

    if not question:
        return jsonify({"reply": "Please enter a question."}), 400

    if bot_type == "campus":
        reply = campus_response(question)

    elif bot_type == "courses":
        reply = courses_response(question)

    elif bot_type == "faculty":
        reply = faculty_response(question)

    else:
        reply = "Please select a valid assistant."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
