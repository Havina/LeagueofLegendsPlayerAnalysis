import csv
from test_riot_api import get_puuid_and_matches
from get_match_details import get_match_details

GAME_NAME = "Doublelift"
TAG_LINE = "NA01"
COUNT = 50 # number of matches to fetch

puuid, matches = get_puuid_and_matches(GAME_NAME, TAG_LINE, COUNT)

rows = []

for m in matches:
    details = get_match_details(puuid, m)
    rows.append(details)

# write to csv
with open("dataset.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved dataset.csv with", len(rows), "rows")

