# Running and Demonstrating Each Data Science Lab Section

This project can be demonstrated in three independent parts. The original reusable analysis logic remains in `src/`; the root-level `run_*.py` files are simple entry points for the student and evaluator.

## Run from Windows Command Prompt or PowerShell

Open the terminal in the project root (the folder containing `run_all.py`). Install dependencies once:

```powershell
python -m pip install -r requirements.txt
```

The Match Results and Fast Food datasets are already in `data/raw/`. The Mobile Sales dataset is downloaded once with:

```powershell
python download_mobile_dataset.py
```

Then run only the section you want:

```powershell
python run_match.py
python run_mobile.py
python run_fastfood.py
```

These commands work in both Windows Command Prompt and PowerShell. Do not wrap the command text in single quotes after `python -c`; Windows Command Prompt does not use single quotes as command-string delimiters.

You can also double-click `run_match.bat`, `run_mobile.bat`, or `run_fastfood.bat`. Or launch `run_sections.bat` and select 1, 2, 3 or 4 from its menu.

To run all sections together and regenerate `reports/analysis_summary.md`, use:

```powershell
python run_all.py
```

## What each section needs

| Entry point | Input dataset(s) | Analysis module | Output folder | Expected tables |
|---|---|---|---|---:|
| `run_match.py` | `data/raw/batting_dataset.csv` and `data/raw/match_results_dataset.xlsx` | `src/match_analysis.py` | `results/match/` | 10 |
| `run_mobile.py` | `data/raw/mobile_sales_dataset.csv` | `src/mobile_analysis.py` | `results/mobile/` | 11 |
| `run_fastfood.py` | `data/raw/fastfood_dataset.csv` | `src/fastfood_analysis.py` | `results/fastfood/` | 10 |

The Mobile section creates 11 CSV output tables for 10 questions because Q10 is split into a label-definition table and a correlation table.

## What the new files do

- `run_match.py`: runs only the Match Results analysis.
- `run_mobile.py`: runs only the Mobile Sales analysis.
- `run_fastfood.py`: runs only the Fast Food analysis.
- `src/section_runner.py`: common display/launcher function used by those three scripts. It prints the question titles, previews up to 10 rows, displays methodology notes and points to the saved CSVs/charts. It does not overwrite the combined report.
- `run_match.bat`, `run_mobile.bat`, `run_fastfood.bat`: Windows launchers for individual sections.
- `run_sections.bat`: interactive menu to run one section or all three.

## Explanation of the original project files

- `run_all.py`: calls the three analysis functions in sequence and creates the combined Markdown report.
- `download_mobile_dataset.py`: downloads the public Flipkart mobile listings CSV and checks that required columns are present.
- `requirements.txt`: lists Pandas, NumPy, Matplotlib and OpenPyXL dependencies.
- `src/common.py`: shared paths and reusable functions for numeric conversion, normalization, percentile ranking, capacity parsing, CSV export, chart creation, cricket match keys and overs-to-balls conversion.
- `src/match_analysis.py`: performs cricket batting, team-win, chase, bowling, batting performance and all-rounder analyses.
- `src/mobile_analysis.py`: cleans phone listings, combines colour duplicates, converts RAM/storage, calculates discounts and custom value scores.
- `src/fastfood_analysis.py`: analyses menu size and nutrients, and calculates custom relative risk/health scores.
- `src/__init__.py`: marks `src` as a Python package.
- `notebooks/data_science_lab_walkthrough.ipynb`: notebook that runs the project and displays CSV outputs.
- `reports/analysis_summary.md`: generated combined report with result previews and analysis notes.
- `reports/methodology.md`: documents formulas, score weights and limitations.
- `results/match/`, `results/mobile/`, `results/fastfood/`: generated answer tables in CSV format.
- `results/figures/`: generated PNG charts.
- `tests/test_helpers.py`: unit tests for shared helper functions.
- `DATASET_SOURCES.md`: dataset provenance.
- `.gitignore`: excludes Python cache/virtual environments and the downloaded Mobile CSV.
- `run_project.bat`: original one-command full-project setup and run script.
- `README.md`: project overview and setup instructions.
- `REMOTE_SETUP.md`: GitHub publishing notes.
- `RUN_ME_FIRST.txt`: short project quick-start note.

## Data interpretation points to disclose

1. Q10 in Mobile Sales uses a rule-based `Good_Product` proxy created from median rating and median selling price; it is not a trained machine-learning model. Correlations with this constructed label are partly circular.
2. The Fast Food dataset has only the `Other` category in its `salad` field, so Q7 cannot establish a real Salad-versus-Other difference.
3. Health Risk and restaurant health scores are custom dataset-relative educational indices, not medical ratings.
4. Cricket match grouping uses date and the unordered pair of teams because the source has no dedicated match ID.
5. The Mobile Sales CSV is ignored by Git and downloaded when needed. The professor should run `python download_mobile_dataset.py` once before running `python run_mobile.py` on a fresh clone.
