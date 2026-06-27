"""
URL Shortener
A small Flask web app that shortens long URLs and tracks click counts.
Uses an in-memory store for simplicity (swap for a database in production).
"""

import string
import random
from flask import Flask, request, redirect, jsonify, abort

app = Flask(__name__)

# code -> {"url": original_url, "clicks": count}
store = {}
BASE62 = string.ascii_letters + string.digits


def generate_code(length: int = 6) -> str:
    """Generate a unique short code."""
    while True:
        code = "".join(random.choices(BASE62, k=length))
        if code not in store:
            return code


@app.route("/")
def home():
    return jsonify({"message": "URL Shortener API. POST a url to /shorten"})


@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json(silent=True) or {}
    url = data.get("url")
    if not url:
        return jsonify({"error": "A 'url' field is required"}), 400

    code = generate_code()
    store[code] = {"url": url, "clicks": 0}
    return jsonify({"code": code, "short_url": request.host_url + code}), 201


@app.route("/<code>")
def follow(code):
    entry = store.get(code)
    if not entry:
        abort(404)
    entry["clicks"] += 1
    return redirect(entry["url"])


@app.route("/stats/<code>")
def stats(code):
    entry = store.get(code)
    if not entry:
        abort(404)
    return jsonify({"code": code, "url": entry["url"], "clicks": entry["clicks"]})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
