@echo off
setlocal

echo Starting AI SOC Log Analysis System...

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv .venv
)

echo Installing requirements...
".venv\Scripts\python.exe" -m pip install -r requirements.txt

echo Training model...
".venv\Scripts\python.exe" train_model.py

echo.
echo App will run at http://127.0.0.1:5000/
echo Press Ctrl+C to stop the server.
echo.

".venv\Scripts\python.exe" app.py

endlocal
