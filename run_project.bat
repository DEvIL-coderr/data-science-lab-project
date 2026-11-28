@echo off
cd /d "%~dp0"
py -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python download_mobile_dataset.py
python run_all.py
echo.
echo Analysis completed. See reports\analysis_summary.md and results\ folders.
pause
