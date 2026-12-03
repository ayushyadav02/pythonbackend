import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from google import genai

load_dotenv()
app = Flask(__name__)

@app.route('/')
def home():
    return '''<h2>Gemini Learning Assistant</h2><form method="post" action="/learn"><input name="topic" placeholder="Enter a topic" required><button>Explain</button></form>'''

@app.route('/learn', methods=['POST'])
def learn():
    topic = request.form.get('topic', '').strip()
    if not topic:
        return jsonify(error='Enter a topic'), 400
    key = os.getenv('GEMINI_API_KEY')
    if not key:
        return jsonify(error='Set GEMINI_API_KEY in .env'), 500
    try:
        client = genai.Client(api_key=key)
        response = client.models.generate_content(model=os.getenv('GEMINI_MODEL', 'gemini-2.5-flash'), contents='Explain this topic with reasoning and examples: ' + topic)
        return jsonify(message=response.text)
    except Exception as exc:
        return jsonify(error=str(exc)), 502

if __name__ == '__main__':
    if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8080))
    )
