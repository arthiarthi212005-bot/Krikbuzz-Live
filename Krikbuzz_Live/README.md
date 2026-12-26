# Krikbuzz Live

A responsive cricket match-centre web application with an AI cricket insight assistant.

## Features
- Responsive cricket dashboard
- Match cards and match details API
- AI insight endpoint with optional Groq integration
- Local fallback insight engine so the project works without an API key
- Demo cricket data included
- Health-check endpoint

## Technology
Python, Flask, HTML, CSS, JavaScript, optional Groq API (Llama model).

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Optional: copy `.env.example` to `.env` and add your Groq API key to enable LLM-generated answers. Do not upload `.env` to GitHub.
6. Start the app:
   ```bash
   python app.py
   ```
7. Open http://127.0.0.1:5000

## Important data note
The included scores are illustrative demo data, not live verified scores. For production live scores, integrate a licensed cricket data provider in `services/cricket_service.py`, follow its terms, and keep the API key in environment variables.

## AI walkthrough talking points
- Problem: cricket fans want score context and explanations in one place.
- Solution: a match dashboard plus a natural-language cricket insight assistant.
- AI: the `/api/insight` endpoint sends match context and the user's question to an LLM when a Groq key is configured; otherwise it uses a transparent local fallback.
- Safety: the prompt instructs the model not to invent facts; the UI labels demo data clearly.
- Next steps: verified live-score API, ball-by-ball analysis, player statistics, user accounts, tests and deployment.

## Project structure
```
Krikbuzz_Live/
├── app.py
├── services/
│   ├── __init__.py
│   ├── cricket_service.py
│   └── insight_engine.py
├── templates/index.html
├── static/css/style.css
├── static/js/app.js
├── requirements.txt
├── .env.example
└── README.md
```
