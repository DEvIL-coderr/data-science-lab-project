@echo off
cd /d "%~dp0"
:MENU
cls
echo ================================================================
echo              DATA SCIENCE LAB - SECTION RUNNER
echo ================================================================
echo 1. Run Section 1 - Match Results
echo 2. Run Section 2 - Mobile Sales
echo 3. Run Section 3 - Fast Food Nutrition
echo 4. Run all three sections and create the combined report
echo 5. Exit
echo.
set /p choice=Select an option (1-5):
if "%choice%"=="1" goto MATCH
if "%choice%"=="2" goto MOBILE
if "%choice%"=="3" goto FASTFOOD
if "%choice%"=="4" goto ALL
if "%choice%"=="5" goto END
echo Invalid choice. Please select 1, 2, 3, 4 or 5.
pause
goto MENU
:MATCH
if exist ".venv\Scripts\python.exe" (".venv\Scripts\python.exe" run_match.py) else (python run_match.py)
goto DONE
:MOBILE
if exist ".venv\Scripts\python.exe" (".venv\Scripts\python.exe" run_mobile.py) else (python run_mobile.py)
goto DONE
:FASTFOOD
if exist ".venv\Scripts\python.exe" (".venv\Scripts\python.exe" run_fastfood.py) else (python run_fastfood.py)
goto DONE
:ALL
if exist ".venv\Scripts\python.exe" (".venv\Scripts\python.exe" run_all.py) else (python run_all.py)
goto DONE
:DONE
echo.
pause
goto MENU
:END
exit /b 0
