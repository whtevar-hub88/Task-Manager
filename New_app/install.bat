@echo off
echo ========================================
echo Task Manager API - Installation Script
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Error: Failed to create virtual environment
    echo Please make sure Python is installed and in your PATH
    pause
    exit /b 1
)

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo To run the API:
echo 1. Activate the virtual environment: venv\Scripts\activate.bat
echo 2. Run the server: python main.py
echo 3. Open your browser and go to: http://127.0.0.1:8000/docs
echo.
pause
