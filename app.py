from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

replies = {
    "hi": "Hi! How can I assist you?",
    "hello": "Hello! How can I help you?",
    "kase ho?": "Ma thek, tum batao?",
    "namm kia hai ap ka?": "Mera naam Python Chatbot hai.",
    "how much your pay?": "My pay is $10000.",
    "who made you?": "I was built by Najaf Ali using Python and Flask.",
}

websites = {
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "youtube": "https://www.youtube.com",
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip().lower()

    if message == "bye":
        return jsonify({"reply": "Goodbye! Have a nice day.", "link": None})

    if message in replies:
        return jsonify({"reply": replies[message], "link": None})

    if message in websites:
        return jsonify({"reply": "Here is the link:", "link": websites[message]})

    return jsonify({"reply": "Sorry, I don't understand.", "link": None})


if __name__ == "__main__":
    app.run(debug=True)