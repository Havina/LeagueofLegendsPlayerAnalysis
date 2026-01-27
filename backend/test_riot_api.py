from dotenv import load_dotenv
load_dotenv()
import os
import requests



API_KEY = os.environ.get("RIOT_API_KEY")
if not API_KEY:
    raise ValueError("Missing RIOT_API_KEY environment variable")

HEADERS = {"X-Riot-Token": API_KEY}

ACCOUNT_ROUTE = "americas"
MATCH_ROUTE = "americas"


def get_puuid_and_matches(gameName, tagLine, count=5):
    # 1. Fetch account info
    account_url = (
        f"https://{ACCOUNT_ROUTE}.api.riotgames.com/riot/account/v1/accounts/"
        f"by-riot-id/{gameName}/{tagLine}"
    )

    account_res = requests.get(account_url, headers=HEADERS)
    account_res.raise_for_status()
    account_data = account_res.json()
    puuid = account_data["puuid"]

    # 2. Fetch recent match IDs
    matches_url = (
        f"https://{MATCH_ROUTE}.api.riotgames.com/lol/match/v5/matches/"
        f"by-puuid/{puuid}/ids?start=0&count={count}"
    )
    matches_res = requests.get(matches_url, headers=HEADERS)
    matches_res.raise_for_status()
    matches = matches_res.json()

    return puuid, matches



if __name__ == "__main__":
    GAME_NAME = "Doublelift"
    TAG_LINE = "NA01"

    puuid, matches = get_puuid_and_matches(GAME_NAME, TAG_LINE, count=5)
    print("PUUID:", puuid)
    print("Recent match IDs:", matches)
