# Submission Checklist

Use this checklist before submitting the project to college.

## Include These Files and Folders

- `app.py`
- `Procfile`
- `render.yaml`
- `train_model.py`
- `requirements.txt`
- `README.md`
- `PROJECT_REPORT.md`
- `SUBMISSION_CHECKLIST.md`
- `run_windows.bat`
- `database/`
- `dataset/`
- `ml_model/`
- `static/`
- `templates/`

## Do Not Include These Generated Files

- `.venv/`
- `__pycache__/`
- `*.pyc`
- `*.log`

## Final Run Steps

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe train_model.py
.\.venv\Scripts\python.exe app.py
```

Open:

```text
http://127.0.0.1:5000/
```

## Demo Values

| Failed Attempts | Port | Traffic | Output |
| --- | ---: | ---: | --- |
| 100 | 22 | 99 | P1 Critical |
| 55 | 3389 | 80 | P2 High |
| 25 | 3389 | 50 | P3 Medium |
| 12 | 8080 | 35 | P4 Low |
| 0 | 80 | 5 | P5 Very Low |

## Suggested Explanation During Viva

This project predicts incident priority from SOC log indicators. It uses a Random Forest Classifier trained on failed attempts, port number, and traffic value. The output is an INC priority from P1 Critical to P5 Very Low. The current dataset is small and used for academic demonstration, but the system can be improved by using larger real-world logs and storing prediction history in a database.

## Online Deployment Option

For online hosting, upload the project to GitHub and deploy it on Render or Railway.

Use:

```text
Build Command: pip install -r requirements.txt && python train_model.py
Start Command: gunicorn app:app
```
