import os
import requests
from dotenv import load_dotenv

load_dotenv()


API_KEY = os.environ["RIOT_API_KEY"]
HEADERS = {"X-Riot-Token": API_KEY}
MATCH_ROUTE = "americas"

def normalize_role(role_raw, lane_raw):

    role_raw = role_raw.upper() if role_raw else ""
    lane_raw = lane_raw.upper() if lane_raw else ""

    if role_raw in ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]:
        return role_raw
    
    if role_raw == "SUPPORT":
        return "UTILITY"
    if role_raw == "CARRY":
        return "BOTTOM"

    if lane_raw == "JUNGLE":
        return "JUNGLE"
    if lane_raw == "TOP":
        return "TOP"
    if lane_raw == "MID":
        return "MIDDLE"
    if lane_raw in ["BOTTOM", "BOT"]:
        return "BOTTOM"
    
    return "NONE"


def get_match_details(puuid: str, match_id: str):
    url = f"https://{MATCH_ROUTE}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    match = res.json()

    info = match["info"]
    participants = info["participants"]

    #Find this player's match data
    me = next(p for p in participants if p["puuid"] == puuid)

    champ = me["championName"]
    role_raw = me.get("teamPosition", "")
    lane_raw = me.get("lane", "")
    role = normalize_role(role_raw, lane_raw)
    
    win = me["win"]
    kda = (me["kills"], me["deaths"], me["assists"])

    return {
        "match_id": match_id,
        "champion": champ,
        "role": role,
        "win": win,
        "kills": me["kills"],
        "deaths": me["deaths"],
        "assists": me["assists"],
        "cs": me["totalMinionsKilled"] + me.get("neutralMinionsKilled", 0),
        "gold": me["goldEarned"],
        "damage": me["totalDamageDealtToChampions"],
        "time": info["gameDuration"]
    }

if __name__ == "__main__":
    # TEMP TEST CODE
    from test_riot_api import get_puuid_and_matches
    GAME_NAME = "Doublelift"
    TAG_LINE = "NA01"

    puuid, matches = get_puuid_and_matches(GAME_NAME, TAG_LINE, count=5)

    for m in matches:
        details = get_match_details(puuid, m)
        print(details)
