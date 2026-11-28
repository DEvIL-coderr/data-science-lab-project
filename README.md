# Data Science Lab Project: Match Results, Mobile Sales & Fast Food Analysis

A Python-based exploratory data analysis (EDA) project that answers the 30 questions supplied for the three datasets. It uses reusable scripts, data cleaning, grouped summaries, custom scoring methods, CSV answer tables and visualizations.

## Project sections

| Section | Dataset | Questions |
|---|---|---:|
| 1 | Match Results (batting + team batting + bowling) | 10 |
| 2 | Mobile Sales (Flipkart listings) | 10 |
| 3 | Fast Food Nutrition | 10 |

## Folder structure

```text
.
├── data/
│   └── raw/                  # Original uploaded datasets + downloaded mobile CSV
├── reports/
│   ├── analysis_summary.md   # Generated question-wise summary tables
│   └── methodology.md       # Scoring definitions and assumptions
├── results/
│   ├── match/                # Q1-Q10 answer tables
│   ├── mobile/               # Q1-Q10 answer tables
│   ├── fastfood/             # Q1-Q10 answer tables
│   └── figures/              # PNG charts
├── src/
│   ├── common.py
│   ├── match_analysis.py
│   ├── mobile_analysis.py
│   └── fastfood_analysis.py
├── download_mobile_dataset.py
├── run_all.py
└── requirements.txt
```

## Run on Windows

Open PowerShell in this project folder.

```powershell
# 1. Create and activate an isolated environment
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install packages
python -m pip install -r requirements.txt

# 3. Download the mobile dataset (needed for Section 2)
python download_mobile_dataset.py

# 4. Run all 30 analyses
python run_all.py
```

On macOS/Linux, activate the environment with `source .venv/bin/activate`.

The uploaded Match Results workbook and the Fast Food CSV are already included in `data/raw/`. The mobile CSV is downloaded into `data/raw/mobile_sales_dataset.csv` by the downloader script.

## Outputs

- `reports/analysis_summary.md`: question-wise result previews and interpretation notes.
- `results/match/`, `results/mobile/`, `results/fastfood/`: full answer tables in CSV format.
- `results/figures/`: charts used to present important comparisons.

CSV files can be opened in Excel. The Markdown summary can be opened in VS Code or GitHub.

## Important assumptions

1. Match-level grouping uses the source date and the unordered pair of teams. The source has no unique match ID; same-day repeated fixtures between the same teams cannot be reliably distinguished.
2. Batting strike rate is recalculated from total runs / total balls × 100. Q2 filters out players with fewer than 50 balls faced.
3. A team's win is counted once per match/team, not once per batter. Bowling economy is recalculated from runs and legal balls using cricket overs notation.
4. The Mobile Sales source contains colour variants. For model rankings, colour duplicates are combined by brand, model, RAM and storage. The source has no `Good Product` target; Q10 uses a clearly labelled exploratory proxy based on median rating and median price.
5. Fast Food `Health Risk Score` and overall menu health ranking are custom educational indices, not medical or regulatory ratings. Missing nutrient fields are median-imputed only for scoring.
6. The supplied fast-food dataset may not contain both Salad and Other categories. The script reports the actual categories rather than inventing a comparison.

## Publish to GitHub

The GitHub publishing instructions for the connected account `DEvIL-coderr` are in [`REMOTE_SETUP.md`](REMOTE_SETUP.md).

## Data provenance

- Match Results: workbook supplied for this lab by the student.
- Fast Food: CSV supplied for this lab by the student.
- Mobile Sales: public Flipkart mobile listings CSV from [kaushalgarsaniya/Flipkart-Mobile-Sales-EDA](https://github.com/kaushalgarsaniya/Flipkart-Mobile-Sales-EDA), file `Flipkart_mobile_brands_data.csv`. The source repository did not show an explicit dataset license in the material inspected; check the source terms if distributing the raw data beyond coursework.

## Academic note

The project intentionally explains custom scoring rules so the results are reproducible and can be defended in a lab viva. Scores are relative to these datasets and should not be presented as universal standards.
