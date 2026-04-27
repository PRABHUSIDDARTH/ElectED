import os
from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("problem", "")
    mode = data.get("mode", "explain")

    prompts = {
        "explain": f"Explain this election/voting topic clearly in simple terms for a first-time voter in India:\n\n{question}",
        "steps":   f"Give step-by-step process for this election-related query in India:\n\n{question}",
        "faq":     f"Answer this frequently asked question about Indian elections and democracy:\n\n{question}"
    }

    prompt = prompts.get(mode, prompts["explain"])
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return jsonify({"result": response.text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))