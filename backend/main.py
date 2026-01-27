from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from test_riot_api import get_puuid_and_matches
from get_match_details import get_match_details
from aggregate_stats import aggregate_champion_stats
from recommend import compute_scores
from dotenv import load_dotenv
load_dotenv()

import joblib
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("model.pkl")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/recommendations")
def recommendations(gameName: str, tagLine: str, role: str):

    role = role.upper()
    allowed_roles = ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]

    if role not in allowed_roles:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid role. Choose from: {allowed_roles}"
        )
    
    #get puuid and matches
    try:
        puuid, matches = get_puuid_and_matches(gameName, tagLine, count=30)
    except Exception:
        raise HTTPException(status_code=404, detail = "Summoner not found")
    
    #get match details
    details = [get_match_details(puuid, m) for m in matches]

    # aggregate stats
    aggregated = aggregate_champion_stats(details)

    ranked = []

    for key, stats in aggregated.items():
        if stats["role"].upper() != role:
            continue

        sample = pd.DataFrame([{
            "champion": stats["champion"],
            "role": stats["role"],
            "kills": stats["avg_kda"][0],
            "deaths": stats["avg_kda"][1],
            "assists": stats["avg_kda"][2],
            "cs": stats["avg_cs"], 
            "gold": stats["avg_gold"],
            "damage": stats["avg_damage"],
            "time": stats["avg_time"]
        }])

        prob = model.predict_proba(sample)[0][1]
        
        stats["predicted_winrate"] = float(prob)
        ranked.append(stats)

    ranked.sort(key=lambda x: x["predicted_winrate"], reverse=True)

    return{
        "summoner": f"{gameName}#{tagLine}",
        "role": role,
        "matches_analyzed": len(matches),
        "recommendations": ranked
    }

@app.get("/recommendations/all")
def recommendations_all(gameName: str, tagLine: str):

    allowed_roles = ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]

    #1 get puuid + matches
    try:
        puuid, matches = get_puuid_and_matches(gameName, tagLine, count=30)
    except Exception:
        raise HTTPException(status_code=404,detail="Summoner not found")
    
    #2 fetch match details
    details = [get_match_details(puuid, m) for m in matches]

    #3 Aggregate stats once
    aggregated = aggregate_champion_stats(details)

    #4 Score each role
    output = {}
    
    for role in allowed_roles:
        ranked = []

        for key, stats in aggregated.items():
            if stats["role"].upper() != role:
                continue

            sample = pd.DataFrame([{
                "champion": stats["champion"],
                "role": stats["role"],
                "kills": stats["avg_kda"][0],
                "deaths": stats["avg_kda"][1],
                "assists": stats["avg_kda"][2],
                "cs": stats["avg_cs"], 
                "gold": stats["avg_gold"],
                "damage": stats["avg_damage"],
                "time": stats["avg_time"]
            }])

            prob = model.predict_proba(sample)[0][1]
            stats["predicted_winrate"] = float(prob)
            ranked.append(stats)

        ranked.sort(key=lambda x: x["predicted_winrate"], reverse=True)
        output[role] = ranked
    
    return {
        "summoner": f"{gameName}#{tagLine}",
        "matches_analyzed": len(matches),
        "recommendations": output,
    }

