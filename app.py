from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Set your OpenAI API key from an environment variable
# It's recommended to use environment variables for security
openai.api_key = os.environ.get("OPENAI_API_KEY")

@app.route("/", methods=["GET"])
def home():
    return "Hello, RealVibe AI Marketing Backend!"

@app.route("/qualify_lead", methods=["POST"])
def qualify_lead():
    data = request.json
    lead_info = data.get("lead_info")

    if not lead_info:
        return jsonify({"error": "Lead information is required"}), 400

    try:
        response = openai.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that qualifies real estate leads. Determine if the lead is hot, warm, or cold based on the provided information."},
                {"role": "user", "content": f"Qualify this real estate lead: {lead_info}. Is it hot, warm, or cold? Provide a brief reason."}
            ]
        )
        qualification = response.choices[0].message.content
        return jsonify({"qualification": qualification})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host='0.0.0.0', port=port)


