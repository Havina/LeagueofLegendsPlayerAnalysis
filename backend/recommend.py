def scale(value, min_val, max_val):
    """scale a value between 0 and 1."""
    if max_val == min_val:
        return 0
    return (value - min_val) / (max_val - min_val)

def compute_scores(aggregated_stats, role_filter):
    """
    aggregated_stats: dict returned from aggregate_champion_stats()
    role_filter: "TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"
    """

    #step 1 = gather all champions for the requested role
    role_champs = [
        stats for (champ, role), stats in aggregated_stats.items()
        if role.upper() == role_filter.upper()
    ]

    if not role_champs:
        return [] #no champions played in the role
    
    #step 2 - find min/max games for scaling
    games_list = [c["games"] for c in role_champs]
    min_games = min(games_list)
    max_games = max(games_list)

    #step 3 - compute final score
    for c in role_champs:
        winrate = c["winrate"] #already 0-1
        games_scaled = scale(c["games"], min_games, max_games)

        #weighted formula
        score = (winrate * 0.7) + (games_scaled * 0.3)
        c["score"] = round(score, 4)

    #Step 4= return champions sorted by score
    role_champs.sort(key=lambda x: x["score"], reverse=True)

    return role_champs