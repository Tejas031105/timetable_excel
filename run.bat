@echo off
REM Timetable Generator Batch Script
REM This script validates and generates timetables with a simple menu

setlocal enabledelayedexpansion
cd /d "%~dp0"

:menu
cls
echo.
echo ========================================
echo   TIMETABLE GENERATOR - MAIN MENU
echo ========================================
echo.
echo 1. Validate Input File
echo 2. Generate Timetables
echo 3. Validate Then Generate
echo 4. Open Input File (in Excel)
echo 5. Open Output Folder
echo 6. Exit
echo.
set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto validate
if "%choice%"=="2" goto generate
if "%choice%"=="3" goto validate_generate
if "%choice%"=="4" goto open_input
if "%choice%"=="5" goto open_output
if "%choice%"=="6" exit /b 0

echo Invalid choice. Please try again.
timeout /t 2 > nul
goto menu

:validate
cls
echo.
echo ========================================
echo   VALIDATING INPUT FILE
echo ========================================
echo.
python validate_input.py
echo.
pause
goto menu

:generate
cls
echo.
echo ========================================
echo   GENERATING TIMETABLES
echo ========================================
echo.
python timetable_generator.py
echo.
echo Timetables have been generated!
echo Check the 'output' folder for results.
echo.
pause
goto menu

:validate_generate
cls
echo.
echo ========================================
echo   VALIDATING AND GENERATING
echo ========================================
echo.
echo Step 1: Validating input...
echo.
python validate_input.py
if errorlevel 1 (
    echo.
    echo Validation failed. Please fix errors before generating.
    echo.
    pause
    goto menu
)
echo.
echo Step 2: Generating timetables...
echo.
python timetable_generator.py
echo.
echo Timetables have been generated!
echo Check the 'output' folder for results.
echo.
pause
goto menu

:open_input
if exist input_template.xlsx (
    start excel.exe input_template.xlsx
) else (
    echo input_template.xlsx not found!
    pause
)
goto menu

:open_output
if exist output (
    start explorer.exe output
) else (
    echo output folder not found. Generate timetables first.
    pause
)
goto menu

endlocal
