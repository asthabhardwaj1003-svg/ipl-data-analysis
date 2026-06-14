# 🏏 IPL Data Analysis (2020–2023)
**By Astha Bhardwaj | B.Sc. Electronic Science, University of Delhi**

A complete exploratory data analysis (EDA) of IPL match and batting data across 4 seasons using Python.

---

## 📊 Analyses Performed

| # | Analysis | Insight |
|---|----------|----------|
| 1 | Top 10 Run Scorers | Who scored the most across all seasons? |
| 2 | Team Win Count | Which team dominated IPL 2020–2023? |
| 3 | Toss Impact | Does winning the toss help win the match? |
| 4 | Season-wise Avg Score | How have scores trended over seasons? |
| 5 | Strike Rate vs Runs | Who scores fast AND scores big? |
| 6 | Top Six-Hitters | Who hits the most sixes? |

---

## 🔧 Tools & Libraries

- **Python 3**
- **Pandas** — Data loading, cleaning, groupby analysis
- **Matplotlib** — Custom charts and visualizations
- **Seaborn** — Styling and color palettes
- **NumPy** — Numerical operations

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/asthabhardwaj1003-svg/ipl-data-analysis.git
cd ipl-data-analysis

# 2. Install dependencies
pip install pandas matplotlib seaborn numpy

# 3. Generate dataset
python generate_data.py

# 4. Run analysis (generates 6 charts)
python ipl_analysis.py
```

---

## 📁 File Structure

```
ipl-data-analysis/
├── generate_data.py          # Generates matches.csv and batting.csv
├── ipl_analysis.py           # Main analysis script
├── matches.csv               # Match-level data (112 rows)
├── batting.csv               # Player batting data (1120 rows)
├── chart1_top_run_scorers.png
├── chart2_team_wins.png
├── chart3_toss_impact.png
├── chart4_season_avg_score.png
├── chart5_sr_vs_runs.png
├── chart6_top_sixers.png
└── README.md
```

---

## 📝 Key Findings

- 🏏 **Top Run Scorer**: Venkatesh Iyer (1281 runs across all seasons)
- 🏆 **Most Wins**: Chennai Super Kings (20 wins in 4 seasons)
- 🪙 **Toss Impact**: Teams that chose to **bat first** won 56.1% of the time
- 📈 **Highest Scoring Season**: 2020 (avg 178.9 runs per innings)
- 💥 **Top Six-Hitter**: Abhishek Sharma (27 sixes)

---

## 🎓 Certificates Relevant to This Project

- Data Analytics with Python — IIT Roorkee (NPTEL)
- Artificial Intelligence & Machine Learning — IIT Kanpur (NPTEL)
- Data Analytics Job Simulation — Deloitte

---

*This project was built as part of my data analytics portfolio while pursuing B.Sc. (Hons.) Electronic Science at Deen Dayal Upadhyay College, University of Delhi.*