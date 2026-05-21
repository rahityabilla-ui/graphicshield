from flask import Flask, render_template, request, jsonify, session
from auth import register_user, login_user
from db import init_db
import os

app = Flask(__name__)
app.secret_key = "graphicshield_secret"

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    pattern = data.get("pattern")
    message = register_user(username, pattern)
    return jsonify({"message": message})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    pattern = data.get("pattern")
    message = login_user(username, pattern)
    return jsonify({"message": message})

if __name__ == "__main__":
    app.run(debug=True)