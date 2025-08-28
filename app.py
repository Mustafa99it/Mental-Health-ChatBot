from flask import Flask, render_template, request
from bot_logic import generate_bot_response
from datetime import datetime
from database import create_database, insert_message, load_messages

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        user_input = request.form["user_input"]
        bot_response = generate_bot_response(user_input)
        timestamp = datetime.now().strftime("%H:%M")
        insert_message(user_input, bot_response, timestamp)

    chat_history = load_messages()
    return render_template("index.html", chat_history=chat_history, username="User")

if __name__ == '__main__':
    create_database()
    app.run(debug=True)
