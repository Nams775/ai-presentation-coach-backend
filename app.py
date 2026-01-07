from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def health_check():
    return "Backend running"


@app.route("/generate-questions", methods=["POST"])
def generate_questions():
    try:
        data = request.get_json()
        topic = data.get("topic", "the given topic")

        questions = [
            f"Can you explain what {topic} is?",
            f"What are the core concepts of {topic}?",
            f"Where is {topic} used in real-world scenarios?",
            f"What challenges are commonly faced in {topic}?",
            f"How would you improve or extend {topic}?"
        ]

        return jsonify({"questions": questions})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/generate-feedback", methods=["POST"])
def generate_feedback():
    try:
        data = request.get_json()

        question = data.get("question", "")
        answer = data.get("answer", "")

        # ---- Grammar check ----
        grammar_issues = []

        if answer and not answer[0].isupper():
            grammar_issues.append("Start your sentence with a capital letter.")

        if answer and not answer.strip().endswith("."):
            grammar_issues.append("End your sentence with a full stop.")

        grammar_feedback = (
            "No major grammatical mistakes found."
            if not grammar_issues
            else " ".join(grammar_issues)
        )

        # ---- Content feedback ----
        if len(answer.split()) < 8:
            content_feedback = (
                "Your answer is a bit short. Try explaining your idea with more detail."
            )
        else:
            content_feedback = (
                "Your explanation is clear. Adding a real-world example would make it stronger."
            )

        # ---- Adaptive next question ----
        if "example" not in answer.lower():
            next_question = (
                f"Can you give a real-world example related to this?"
            )
        else:
            next_question = (
                "What challenges do you think exist in this area?"
            )

        return jsonify({
            "grammar_issues": grammar_feedback,
            "feedback": content_feedback,
            "next_question": next_question
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
