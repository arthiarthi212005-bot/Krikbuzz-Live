"""AI insight layer with optional Groq API and a transparent local fallback."""
import os

def generate_insight(match, question=""):
    question = (question or "").strip()
    api_key = os.getenv("GROQ_API_KEY")
    if api_key:
        try:
            from groq import Groq
            client = Groq(api_key=api_key)
            prompt = (
                "You are a cricket analyst. Use only the match information below. "
                "Be concise, explain uncertainty, and never invent facts.\n"
                f"Match data: {match}\nUser question: {question or 'Give a short match insight.'}"
            )
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role":"user","content":prompt}],
                temperature=0.3,
                max_tokens=220
            )
            return response.choices[0].message.content
        except Exception:
            pass

    team1 = match.get("team1", "Team 1")
    team2 = match.get("team2", "Team 2")
    score = match.get("score1", "score unavailable")
    overs = match.get("overs1", "")
    status = match.get("status", "")
    return (
        f"{team1} are currently listed at {score} after {overs} overs. "
        f"{status}. This is a demo-based summary, not a verified prediction. "
        "For a stronger finish, the batting side should preserve wickets while "
        "maintaining scoring momentum. Add a licensed live-score API and an AI "
        "provider key to generate insights from verified ball-by-ball data."
    )
