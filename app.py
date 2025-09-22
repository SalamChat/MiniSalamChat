from flask import Flask, render_template, session, request
from flask_socketio import SocketIO, emit
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "secret"
socketio = SocketIO(app, cors_allowed_origins="*")

# Простейший список пользователей (без БД пока)
users = {}

@app.route("/")
def index():
    return render_template("chat.html")

@socketio.on("connect")
def on_connect():
    print("Кто-то подключился")

@socketio.on("disconnect")
def on_disconnect():
    print("Кто-то отключился")

@socketio.on("join")
def on_join(data):
    username = data.get("username", "Аноним")
    users[request.sid] = username
    emit("new_message", {
        "sender": "Система",
        "content": f"{username} вошёл в чат",
        "time": datetime.now().strftime("%H:%M:%S")
    }, broadcast=True)

@socketio.on("send_message")
def on_message(data):
    username = users.get(request.sid, "Аноним")
    msg = data.get("content", "")
    payload = {
        "sender": username,
        "content": msg,
        "time": datetime.now().strftime("%H:%M:%S")
    }
    emit("new_message", payload, broadcast=True, include_self=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host="0.0.0.0", port=port)