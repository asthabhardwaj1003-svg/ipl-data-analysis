"""
generate_data.py
Generates a realistic IPL-style dataset for analysis.
Run this first before ipl_analysis.py
"""

import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

teams = [
    "Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bangalore",
    "Kolkata Knight Riders", "Delhi Capitals", "Punjab Kings",
    "Rajasthan Royals", "Sunrisers Hyderabad"
]

batsmen = {
    "Mumbai Indians":              ["Rohit Sharma", "Ishan Kishan", "Suryakumar Yadav", "Hardik Pandya", "Kieron Pollard"],
    "Chennai Super Kings":         ["MS Dhoni", "Ruturaj Gaikwad", "Devon Conway", "Ambati Rayudu", "Ravindra Jadeja"],
    "Royal Challengers Bangalore": ["Virat Kohli", "Faf du Plessis", "Glenn Maxwell", "Dinesh Karthik", "Shahbaz Ahmed"],
    "Kolkata Knight Riders":       ["Shreyas Iyer", "Venkatesh Iyer", "Andre Russell", "Nitish Rana", "Sunil Narine"],
    "Delhi Capitals":              ["David Warner", "Prithvi Shaw", "Rishabh Pant", "Mitchell Marsh", "Axar Patel"],
    "Punjab Kings":                ["Shikhar Dhawan", "Mayank Agarwal", "Liam Livingstone", "Jonny Bairstow", "Sam Curran"],
    "Rajasthan Royals":            ["Sanju Samson", "Jos Buttler", "Yashasvi Jaiswal", "Devdutt Padikkal", "Shimron Hetmyer"],
    "Sunrisers Hyderabad":         ["Kane Williamson", "Abhishek Sharma", "Aiden Markram", "Heinrich Klaasen", "Nicholas Pooran"],
}

venues = [
    "Wankhede Stadium, Mumbai", "MA Chidambaram Stadium, Chennai",
    "M Chinnaswamy Stadium, Bangalore", "Eden Gardens, Kolkata",
    "Arun Jaitley Stadium, Delhi", "IS Bindra Stadium, Mohali",
    "Sawai Mansingh Stadium, Jaipur", "Rajiv Gandhi Stadium, Hyderabad"
]

# ── matches ──────────────────────────────────────────────────────────────────
matches = []
match_id = 1
seasons = [2020, 2021, 2022, 2023]

for season in seasons:
    season_matches = []
    for i, t1 in enumerate(teams):
        for t2 in teams[i+1:]:
            toss_winner = random.choice([t1, t2])
            toss_decision = random.choice(["bat", "field"])
            team1_score = random.randint(140, 220)
            team2_score = random.randint(130, 215)
            winner = t1 if team1_score > team2_score else t2
            margin = abs(team1_score - team2_score)
            margin_type = "runs" if random.random() > 0.5 else "wickets"
            season_matches.append({
                "match_id": match_id,
                "season": season,
                "date": f"{season}-0{random.randint(4,5)}-{random.randint(10,30):02d}",
                "venue": random.choice(venues),
                "team1": t1,
                "team2": t2,
                "toss_winner": toss_winner,
                "toss_decision": toss_decision,
                "team1_score": team1_score,
                "team2_score": team2_score,
                "winner": winner,
                "win_margin": margin,
                "win_margin_type": margin_type,
                "player_of_match": random.choice(batsmen[winner])
            })
            match_id += 1
    matches.extend(season_matches)

matches_df = pd.DataFrame(matches)
matches_df.to_csv("matches.csv", index=False)

# ── batting scorecard ─────────────────────────────────────────────────────────
batting_rows = []
for _, match in matches_df.iterrows():
    for team in [match["team1"], match["team2"]]:
        players = batsmen[team]
        total = match["team1_score"] if team == match["team1"] else match["team2_score"]
        runs_left = total
        for idx, player in enumerate(players):
            if idx < len(players) - 1:
                runs = random.randint(0, max(0, min(runs_left - (len(players) - idx - 1) * 2, 80)))
            else:
                runs = max(0, runs_left)
            runs_left -= runs
            balls = max(runs, random.randint(int(runs * 0.6), int(runs * 1.5) + 5))
            fours = random.randint(0, runs // 12)
            sixes = random.randint(0, runs // 20)
            batting_rows.append({
                "match_id": match["match_id"],
                "season": match["season"],
                "batting_team": team,
                "batsman": player,
                "runs": runs,
                "balls_faced": balls,
                "fours": fours,
                "sixes": sixes,
                "strike_rate": round((runs / balls) * 100, 2) if balls > 0 else 0,
                "dismissal": random.choice(["caught", "bowled", "lbw", "run out", "not out"])
            })

batting_df = pd.DataFrame(batting_rows)
batting_df.to_csv("batting.csv", index=False)

print("✅ Dataset created successfully!")
print(f"   matches.csv  → {len(matches_df)} rows")
print(f"   batting.csv  → {len(batting_df)} rows")