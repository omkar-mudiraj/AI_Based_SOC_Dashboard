# AI SOC Log Analysis System

AI SOC Log Analysis System is a Flask-based web application that predicts incident priority from SOC log indicators. The system accepts failed login attempts, port number, and traffic value, then classifies the event into one of five INC priority levels.

## Features

- Clean web UI for login, dashboard, and priority prediction.
- Machine learning model trained using Random Forest Classifier.
- Five incident priority outputs:
  - P1 Critical
  - P2 High
  - P3 Medium
  - P4 Low
  - P5 Very Low
- Server-side validation for empty and invalid input.
- Sample dataset and training script included.

## Technology Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS

## Project Structure

```text
AI_SOC_Log_Analysis_System/
  app.py
  Procfile
  render.yaml
  train_model.py
  requirements.txt
  README.md
  PROJECT_REPORT.md
  SUBMISSION_CHECKLIST.md
  run_windows.bat
  database/
    soc_database.sql
  dataset/
    soc_logs.csv
  ml_model/
    incident_model.pkl
  static/
    styles.css
  templates/
    base.html
    login.html
    dashboard.html
    prediction.html
```

## How to Run on Windows

Open Command Prompt or PowerShell inside this project folder.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe train_model.py
.\.venv\Scripts\python.exe app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

You can also run:

```powershell
.\run_windows.bat
```

## How to Run on Mac or Linux

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python train_model.py
./.venv/bin/python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## How to Deploy Online

The project is ready for online deployment using a Python web hosting platform.

### Option 1: Render

1. Upload this project to GitHub.
2. Go to Render and create a new Web Service.
3. Connect the GitHub repository.
4. Use these settings:

```text
Build Command: pip install -r requirements.txt && python train_model.py
Start Command: gunicorn app:app
```

The included `render.yaml` already contains these settings.

### Option 2: Railway

1. Upload this project to GitHub.
2. Create a new Railway project from the GitHub repository.
3. Set the start command to:

```text
gunicorn app:app
```

The included `Procfile` also contains this command.

### Option 3: PythonAnywhere

1. Upload the project files to PythonAnywhere.
2. Create a virtual environment.
3. Install dependencies using:

```bash
pip install -r requirements.txt
```

4. Run the model training script once:

```bash
python train_model.py
```

5. Configure the WSGI file to import the Flask app:

```python
from app import app as application
```

## Sample Inputs

| Failed Attempts | Port | Traffic | Expected Output |
| --- | ---: | ---: | --- |
| 100 | 22 | 99 | P1 Critical |
| 55 | 3389 | 80 | P2 High |
| 25 | 3389 | 50 | P3 Medium |
| 12 | 8080 | 35 | P4 Low |
| 0 | 80 | 5 | P5 Very Low |

## Algorithm

The system uses a Random Forest Classifier. The model is trained using three features:

- `failed_attempts`
- `port`
- `traffic`

The target label is `incident`, which stores the INC priority value.

## Important Note

The dataset is small and created for academic demonstration. In a real SOC environment, the model should be trained using a larger and more diverse log dataset.
