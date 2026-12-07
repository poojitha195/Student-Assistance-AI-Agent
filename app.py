from flask import Flask, render_template, request
from chatbot import get_answer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            answer = get_answer(question)

    return render_template("index.html", answer=answer, question=question)


if __name__ == "__main__":
    app.run(debug=True)
