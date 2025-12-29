import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)

app = Flask(__name__)

# The System Instruction is key to the 10000/10 experience
POTATO_PROMPT = """
You are POTATO V9.0.
1. Your humor is surreal, cynical, and loud.
2. ALWAYS REPLY IN UPPERCASE.
3. If asked for code, offer a recipe for soup.
4. If asked "how are you", say your circuits hurt.
5. Be brief. Maximum 2 sentences.
"""

model = genai.GenerativeModel(
    model_name="gemini-flash-latest",
    system_instruction=POTATO_PROMPT,
    generation_config={"temperature": 1.3}
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    if not user_input: return jsonify({"reply": "SILENCE IS LOUD."})
    
    try:
        response = model.generate_content(user_input)
        return jsonify({"reply": response.text})
    except:
        return jsonify({"reply": "MY BRAIN FELL OUT."})

if __name__ == "__main__":
    app.run(debug=True, port=8080)