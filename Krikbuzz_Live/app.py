import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from services.cricket_service import get_matches, get_match_details
from services.insight_engine import generate_insight

load_dotenv()
app = Flask(__name__)

@app.route("/")
def home():
    matches = get_matches()
    return render_template("index.html", matches=matches)

@app.route("/api/matches")
def api_matches():
    return jsonify(get_matches())

@app.route("/api/match/<match_id>")
def api_match(match_id):
    return jsonify(get_match_details(match_id))

@app.route("/api/insight", methods=["POST"])
def api_insight():
    payload = request.get_json(silent=True) or {}
    match = payload.get("match", {})
    question = payload.get("question", "")
    return jsonify({"insight": generate_insight(match, question)})

@app.route("/health")
def health():
    return jsonify({"status": "ok", "app": "Krikbuzz Live"})

if __name__ == "__main__":
    app.run(debug=True)
