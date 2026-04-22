"""Main Flask app — routine."""
from flask import Flask, jsonify, request
from . import auth

app = Flask(__name__)


@app.route("/healthz")
def healthz():
    return jsonify(status="ok")


@app.route("/me")
def me():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    return jsonify(admin=auth.admin_only(token))


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    token = auth.login(data.get("email", ""), data.get("password", ""))
    if not token:
        return jsonify(error="invalid credentials"), 401
    return jsonify(token=token)
