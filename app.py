from flask import Flask, render_template, request, jsonify
from faq_chatbot import get_response

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("chat.html")

@app.route("/get", methods=["POST"])
def chat():
    user_msg = request.json["message"]
    bot_reply = get_response(user_msg)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    print("✅ FAQ Chatbot web server is running at: http://127.0.0.1:5000")
    print("💬 Open it in your browser to start chatting!")
    app.run(debug=True)
