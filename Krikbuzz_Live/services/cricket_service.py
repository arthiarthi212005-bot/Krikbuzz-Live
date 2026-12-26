"""Cricket data provider.

The app ships with realistic demo data so it runs immediately.
To connect a real cricket data provider, add its API integration here and
store the key in .env. Never commit API keys to GitHub.
"""
import os

DEMO_MATCHES = [
    {"id":"m1","series":"India Tour • 1st ODI","team1":"India","team2":"Australia",
     "short1":"IND","short2":"AUS","score1":"286/6","overs1":"48.2",
     "score2":"Yet to bat","status":"India batting • Live demo",
     "venue":"M. A. Chidambaram Stadium, Chennai","target":"—","result":""},
    {"id":"m2","series":"T20 League • Match 18","team1":"Chennai","team2":"Mumbai",
     "short1":"CHE","short2":"MUM","score1":"174/5","overs1":"20.0",
     "score2":"151/7","status":"Chennai won by 23 runs",
     "venue":"Chennai","target":"175","result":"Chennai won by 23 runs"},
    {"id":"m3","series":"Women’s T20 • Match 4","team1":"India Women","team2":"England Women",
     "short1":"IND-W","short2":"ENG-W","score1":"132/3","overs1":"16.1",
     "score2":"Yet to bat","status":"India Women batting • Live demo",
     "venue":"Mumbai","target":"—","result":""}
]

def get_matches():
    # Demo-first mode guarantees a working experience without API credentials.
    # Replace this section with your licensed provider's API call when available.
    return DEMO_MATCHES

def get_match_details(match_id):
    match = next((m for m in DEMO_MATCHES if m["id"] == match_id), None)
    if not match:
        return {"error":"Match not found"}
    return {
        **match,
        "recent_form":["1","4","0","6","2","1"],
        "key_note":"Demo match data. Connect a cricket data API for verified live scores.",
        "players":[
            {"name":"Opening batter","runs":"78","balls":"64"},
            {"name":"Middle-order batter","runs":"42","balls":"31"}
        ]
    }
