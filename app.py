from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    message = data.get("message", "")
    reply = f"You said: {message}"
    return jsonify({"reply": reply})

@app.route("/")
def index():
    return {
        "name": "Simple Chatbot API",
        "usage": "POST JSON to /chat with {'message': 'Hello'}"
    }

if __name__ == "__main__":
    app.run(debug=True)
