# AI SOC Log Analysis System - Project Report

## 1. Title

AI SOC Log Analysis System

## 2. Abstract

The AI SOC Log Analysis System is a web-based machine learning project designed to classify security log activity into incident priority levels. Security Operations Center teams handle large numbers of log events, and prioritizing incidents helps analysts focus on the most critical alerts first. This project uses failed login attempts, network port, and traffic value as input features and predicts an INC priority from P1 Critical to P5 Very Low.

## 3. Objective

The main objective of this project is to build a simple and presentable SOC log analysis application that:

- Accepts basic log-related input from the user.
- Uses a trained machine learning model for classification.
- Displays the predicted incident priority clearly.
- Provides a dashboard and user-friendly web interface.

## 4. Problem Statement

Security teams receive many logs from servers, networks, and applications. Manually checking every log can be time-consuming. A priority classification system can help identify whether an event requires immediate action or only low-level monitoring.

## 5. Proposed System

The proposed system is a Flask web application that uses a Random Forest Classifier. The user enters:

- Failed attempts
- Port number
- Traffic value

The trained model predicts one of these INC priority levels:

- P1 Critical
- P2 High
- P3 Medium
- P4 Low
- P5 Very Low

## 6. Hardware and Software Requirements

### Hardware

- Processor: Intel i3 or above
- RAM: 4 GB or above
- Storage: 500 MB free space

### Software

- Python 3
- Flask
- Pandas
- Scikit-learn
- Joblib
- Web browser

## 7. Modules

### User Interface Module

This module contains the HTML and CSS pages. It includes a login screen, dashboard, and prediction form.

### Dataset Module

The dataset is stored in `dataset/soc_logs.csv`. It contains sample SOC log values and their priority labels.

### Model Training Module

The `train_model.py` file reads the dataset and trains a Random Forest Classifier. The trained model is saved as `ml_model/incident_model.pkl`.

### Prediction Module

The `app.py` file loads the trained model, validates user input, predicts the INC priority, and displays the result on the web page.

## 8. Dataset Description

The dataset has four columns:

| Column | Description |
| --- | --- |
| failed_attempts | Number of failed login attempts |
| port | Network port number |
| traffic | Traffic value or activity score |
| incident | Expected priority label |

## 9. Algorithm Used

The project uses Random Forest Classifier. Random Forest is an ensemble machine learning algorithm that builds multiple decision trees and combines their outputs to improve classification accuracy and stability.

## 10. Working Flow

1. The dataset is loaded using Pandas.
2. The model is trained using `failed_attempts`, `port`, and `traffic`.
3. The trained model is saved using Joblib.
4. The Flask application loads the model.
5. The user enters log values in the prediction page.
6. The model predicts the INC priority.
7. The result is displayed on the web interface.

## 11. Sample Test Cases

| Failed Attempts | Port | Traffic | Output |
| --- | ---: | ---: | --- |
| 100 | 22 | 99 | P1 Critical |
| 55 | 3389 | 80 | P2 High |
| 25 | 3389 | 50 | P3 Medium |
| 12 | 8080 | 35 | P4 Low |
| 0 | 80 | 5 | P5 Very Low |

## 12. Advantages

- Simple and easy to use.
- Helps classify security events by priority.
- Uses a machine learning model instead of only fixed rules.
- Clean dashboard and prediction interface.
- Can be extended with larger real-world datasets.

## 13. Limitations

- The current dataset is small and created for demonstration.
- The model is not suitable for real production SOC use without more training data.
- It uses only three input features.

## 14. Future Scope

- Add real-time log upload and parsing.
- Use a larger cybersecurity dataset.
- Add authentication with username and password.
- Store prediction history in a database.
- Add charts for daily and weekly incident trends.
- Improve the model using more advanced features from logs.

## 15. Conclusion

The AI SOC Log Analysis System demonstrates how machine learning can assist in classifying security log events by incident priority. The project provides a working Flask application, trained Random Forest model, dashboard, and prediction interface. It is suitable as an academic demonstration of applying machine learning concepts to cybersecurity log analysis.
