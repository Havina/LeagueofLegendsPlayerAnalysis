from get_match_details import get_match_details

def aggregate_champion_stats(match_details_list):
    stats = {}

    for m in match_details_list:
        champ = m["champion"]
        role = m["role"]
        key = (champ, role)

        if key not in stats:
            stats[key] = {
                "champion": champ,
                "role": role,
                "games": 0,
                "wins": 0,
                "kills": 0,
                "deaths": 0,
                "assists": 0,
                "cs": 0,
                "gold": 0,
                "damage": 0,
                "time": 0
            }

        s = stats[key]
        s["games"] += 1
        if m["win"]:
            s["wins"] += 1
        
        s["kills"] += m["kills"]
        s["deaths"] += m["deaths"]
        s["assists"] += m["assists"]
        s["cs"] += m["kills"]
        s["gold"] += m["gold"]
        s["damage"] += m["damage"]
        s["time"] += m["time"]
        

    # Compute Avgs
    for key, s in stats.items():
        g = s["games"]
        s["winrate"] = s["wins"] / g
        s["avg_kda"] = (
            round(s["kills"] / g, 2),
            round(s["deaths"] / g, 2), 
            round(s["assists"] / g, 2),
        )

        s["avg_cs"] = round(s["cs"] / g, 2)
        s["avg_gold"] = round(s["gold"] / g, 2)
        s["avg_damage"] = round(s["damage"] / g, 2)
        s["avg_time"] = round(s["time"] / g, 2)

    return stats

if __name__ == "__main__":
    from test_riot_api import get_puuid_and_matches
    from get_match_details import get_match_details

    GAME_NAME = "Doublelift"
    TAG_LINE = "NA01"

    puuid, matches = get_puuid_and_matches(GAME_NAME, TAG_LINE, count=5)

    all_details = [get_match_details(puuid, m) for m in matches]
    aggregated = aggregate_champion_stats(all_details)

    print("\n=== Aggregated Stats ===")
    for key, value in aggregated.items():
        print(value)
