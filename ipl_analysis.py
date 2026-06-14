"""
╔══════════════════════════════════════════════════════════╗
║         IPL DATA ANALYSIS  |  Astha Bhardwaj            ║
║         Tools: Python, Pandas, Matplotlib, Seaborn      ║
╚══════════════════════════════════════════════════════════╝

PROJECT STRUCTURE:
  1. Load & Explore Data
  2. Top Run-Scorers Analysis
  3. Team Win Analysis (All Seasons)
  4. Toss Impact on Match Result
  5. Season-wise Score Trends
  6. Strike Rate vs Runs (Scatter)
  7. Most Sixes & Fours
  8. Save all charts as PNG files
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ── Global Style ──────────────────────────────────────────────────────────────
sns.set_theme(style="darkgrid", palette="bright")
plt.rcParams.update({
    "figure.facecolor": "#1a1a2e",
    "axes.facecolor":   "#16213e",
    "axes.labelcolor":  "white",
    "xtick.color":      "white",
    "ytick.color":      "white",
    "text.color":       "white",
    "grid.color":       "#2a2a4a",
    "font.family":      "DejaVu Sans",
})
IPL_COLORS = ["#f9c74f","#90be6d","#43aa8b","#4d908e",
               "#577590","#f8961e","#f3722c","#f94144"]

# ── Load Data ─────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("  IPL DATA ANALYSIS  |  Astha Bhardwaj")
print("="*55)

matches = pd.read_csv("matches.csv")
batting = pd.read_csv("batting.csv")

print(f"\n📂 Data Loaded:")
print(f"   ├─ Matches : {matches.shape[0]} rows × {matches.shape[1]} columns")
print(f"   └─ Batting : {batting.shape[0]} rows × {batting.shape[1]} columns")

print(f"\n📋 Matches columns : {list(matches.columns)}")
print(f"📋 Batting columns : {list(batting.columns)}")

print(f"\n🔍 Missing Values:")
print(f"   Matches → {matches.isnull().sum().sum()} | Batting → {batting.isnull().sum().sum()}")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 1 — Top 10 Run Scorers
# ─────────────────────────────────────────────────────────────────────────────
top_batsmen = (batting.groupby("batsman")["runs"]
                       .sum()
                       .sort_values(ascending=False)
                       .head(10)
                       .reset_index())
top_batsmen.columns = ["Batsman", "Total Runs"]

print("\n\n📊 ANALYSIS 1 — Top 10 Run Scorers (All Seasons)")
print(top_batsmen.to_string(index=False))

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(top_batsmen["Batsman"][::-1],
               top_batsmen["Total Runs"][::-1],
               color=IPL_COLORS[:10][::-1], edgecolor="white", linewidth=0.5)
for bar, val in zip(bars, top_batsmen["Total Runs"][::-1]):
    ax.text(bar.get_width() + 8, bar.get_y() + bar.get_height()/2,
            str(val), va="center", fontsize=10, color="white", fontweight="bold")
ax.set_title("🏏 Top 10 Run Scorers — IPL 2020–2023", fontsize=15,
             fontweight="bold", color="#f9c74f", pad=15)
ax.set_xlabel("Total Runs", fontsize=12)
ax.set_xlim(0, top_batsmen["Total Runs"].max() * 1.15)
plt.tight_layout()
plt.savefig("chart1_top_run_scorers.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart1_top_run_scorers.png")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 2 — Team Win Count
# ─────────────────────────────────────────────────────────────────────────────
team_wins = (matches.groupby("winner")
                    .size()
                    .sort_values(ascending=False)
                    .reset_index())
team_wins.columns = ["Team", "Wins"]

print("\n\n📊 ANALYSIS 2 — Team Wins (All Seasons)")
print(team_wins.to_string(index=False))

fig, ax = plt.subplots(figsize=(11, 6))
bars = ax.bar(team_wins["Team"], team_wins["Wins"],
              color=IPL_COLORS, edgecolor="white", linewidth=0.5)
for bar, val in zip(bars, team_wins["Wins"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            str(val), ha="center", fontsize=11, color="white", fontweight="bold")
ax.set_title("🏆 Total Wins by Team — IPL 2020–2023", fontsize=15,
             fontweight="bold", color="#f9c74f", pad=15)
ax.set_ylabel("Number of Wins", fontsize=12)
plt.xticks(rotation=30, ha="right", fontsize=9)
ax.set_ylim(0, team_wins["Wins"].max() * 1.15)
plt.tight_layout()
plt.savefig("chart2_team_wins.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart2_team_wins.png")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 3 — Toss Decision Impact
# ─────────────────────────────────────────────────────────────────────────────
matches["toss_win_match_win"] = matches["toss_winner"] == matches["winner"]
toss_impact = matches.groupby("toss_decision")["toss_win_match_win"].mean() * 100
toss_impact = toss_impact.reset_index()
toss_impact.columns = ["Toss Decision", "Win %"]
toss_impact["Win %"] = toss_impact["Win %"].round(1)

print("\n\n📊 ANALYSIS 3 — Toss Impact on Match Result")
print(toss_impact.to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 6))
bars = ax.bar(toss_impact["Toss Decision"], toss_impact["Win %"],
              color=["#f9c74f", "#f3722c"], width=0.45,
              edgecolor="white", linewidth=0.8)
for bar, val in zip(bars, toss_impact["Win %"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f"{val}%", ha="center", fontsize=13, color="white", fontweight="bold")
ax.set_title("🪙 Does Winning the Toss Help?\nWin % by Toss Decision",
             fontsize=14, fontweight="bold", color="#f9c74f", pad=12)
ax.set_ylabel("Match Win %", fontsize=12)
ax.set_ylim(0, 80)
plt.tight_layout()
plt.savefig("chart3_toss_impact.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart3_toss_impact.png")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 4 — Average Score Per Season
# ─────────────────────────────────────────────────────────────────────────────
season_scores = matches.melt(
    id_vars="season", value_vars=["team1_score", "team2_score"],
    value_name="score"
).groupby("season")["score"].mean().round(1).reset_index()
season_scores.columns = ["Season", "Avg Score"]

print("\n\n📊 ANALYSIS 4 — Average Score Per Season")
print(season_scores.to_string(index=False))

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(season_scores["Season"], season_scores["Avg Score"],
        marker="o", linewidth=2.5, markersize=9,
        color="#f9c74f", markerfacecolor="#f3722c", markeredgecolor="white", markeredgewidth=1.5)
for _, row in season_scores.iterrows():
    ax.text(row["Season"], row["Avg Score"] + 1, str(row["Avg Score"]),
            ha="center", fontsize=11, color="white", fontweight="bold")
ax.fill_between(season_scores["Season"], season_scores["Avg Score"],
                alpha=0.15, color="#f9c74f")
ax.set_title("📈 Average Team Score Per Season", fontsize=14,
             fontweight="bold", color="#f9c74f", pad=12)
ax.set_ylabel("Avg Runs", fontsize=12)
ax.set_xlabel("Season", fontsize=12)
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.tight_layout()
plt.savefig("chart4_season_avg_score.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart4_season_avg_score.png")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 5 — Strike Rate vs Runs (Scatter)
# ─────────────────────────────────────────────────────────────────────────────
top_players = (batting.groupby("batsman")["runs"]
                      .sum()
                      .sort_values(ascending=False)
                      .head(15)
                      .index.tolist())
scatter_df = (batting[batting["batsman"].isin(top_players)]
              .groupby("batsman")
              .agg(total_runs=("runs","sum"), avg_sr=("strike_rate","mean"))
              .reset_index())
scatter_df["avg_sr"] = scatter_df["avg_sr"].round(1)

print("\n\n📊 ANALYSIS 5 — Strike Rate vs Total Runs (Top 15 Batsmen)")
print(scatter_df.sort_values("total_runs", ascending=False).to_string(index=False))

fig, ax = plt.subplots(figsize=(11, 7))
scatter = ax.scatter(scatter_df["total_runs"], scatter_df["avg_sr"],
                     s=150, c=range(len(scatter_df)),
                     cmap="plasma", edgecolors="white", linewidths=0.8, zorder=3)
for _, row in scatter_df.iterrows():
    ax.annotate(row["batsman"].split()[-1],
                (row["total_runs"], row["avg_sr"]),
                textcoords="offset points", xytext=(6, 4),
                fontsize=8, color="white")
ax.set_title("⚡ Strike Rate vs Total Runs — Top 15 Batsmen",
             fontsize=14, fontweight="bold", color="#f9c74f", pad=12)
ax.set_xlabel("Total Runs", fontsize=12)
ax.set_ylabel("Avg Strike Rate", fontsize=12)
plt.tight_layout()
plt.savefig("chart5_sr_vs_runs.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart5_sr_vs_runs.png")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYSIS 6 — Most Sixes
# ─────────────────────────────────────────────────────────────────────────────
top_sixers = (batting.groupby("batsman")["sixes"]
                     .sum()
                     .sort_values(ascending=False)
                     .head(10)
                     .reset_index())
top_sixers.columns = ["Batsman", "Total Sixes"]

print("\n\n📊 ANALYSIS 6 — Top 6-Hitters")
print(top_sixers.to_string(index=False))

fig, ax = plt.subplots(figsize=(11, 6))
bars = ax.bar(top_sixers["Batsman"], top_sixers["Total Sixes"],
              color=sns.color_palette("magma", 10),
              edgecolor="white", linewidth=0.5)
for bar, val in zip(bars, top_sixers["Total Sixes"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            str(val), ha="center", fontsize=11, color="white", fontweight="bold")
ax.set_title("💥 Top 10 Six-Hitters — IPL 2020–2023", fontsize=14,
             fontweight="bold", color="#f9c74f", pad=12)
ax.set_ylabel("Total Sixes", fontsize=12)
plt.xticks(rotation=30, ha="right", fontsize=9)
ax.set_ylim(0, top_sixers["Total Sixes"].max() * 1.18)
plt.tight_layout()
plt.savefig("chart6_top_sixers.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("   ✅ Saved → chart6_top_sixers.png")

# ─────────────────────────────────────────────────────────────────────────────
# KEY INSIGHTS (printed to console — great for your README)
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("  📝 KEY INSIGHTS")
print("="*55)
print(f"  🏏 Top Scorer       : {top_batsmen.iloc[0]['Batsman']} ({top_batsmen.iloc[0]['Total Runs']} runs)")
print(f"  🏆 Most Wins        : {team_wins.iloc[0]['Team']} ({team_wins.iloc[0]['Wins']} wins)")
best_toss = toss_impact.loc[toss_impact['Win %'].idxmax()]
print(f"  🪙 Best Toss Choice : Choose to '{best_toss['Toss Decision']}' ({best_toss['Win %']}% win rate)")
print(f"  📈 Highest Avg Score: Season {season_scores.loc[season_scores['Avg Score'].idxmax(), 'Season']} ({season_scores['Avg Score'].max()} runs)")
print(f"  💥 Top Six-Hitter   : {top_sixers.iloc[0]['Batsman']} ({top_sixers.iloc[0]['Total Sixes']} sixes)")
print("="*55)
print("\n  ✅ All 6 charts saved as PNG files!")
print("  📁 Upload them to GitHub with this script\n")