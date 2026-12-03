import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h2>Gemini Learning Assistant</h2>

    <form method="post" action="/learn">
        <input name="topic"
               placeholder="Enter a topic" required>
        <button>Explain</button>
    </form>
    """


@app.route("/learn", methods=["GET", "POST"])
def learn():

    if request.method == "GET":
        topic = request.args.get("topic", "").strip()
    else:
        topic = request.form.get("topic", "").strip()

    if not topic:
        return jsonify(error="Enter a topic"), 400

    key = os.getenv("GEMINI_API_KEY")

    if not key:
        return jsonify(error="API key not configured"), 500

    try:
        client = genai.Client(api_key=key)

        response = client.models.generate_content(
            model=os.getenv(
                "GEMINI_MODEL",
                "gemini-2.5-flash"
            ),
            contents="Explain this topic with reasoning and examples: " + topic
        )

        return jsonify(message=response.text)

    except Exception as exc:
        app.logger.exception("Gemini request failed")
        return jsonify(error="Gemini request failed"), 502


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8080))
    )