# AI Healthcare Prediction System

## Project Overview
This project is an AI-powered healthcare prediction web application developed using Flask, SQLite, and Machine Learning.

The system allows users to:
- Add patient records
- Predict health risks using AI/ML
- View patient data
- Edit records
- Delete records

## Technologies Used
- Python
- Flask
- SQLite
- SQL Queries
- Scikit-learn
- Bootstrap 5
- HTML/CSS

## Machine Learning
A Decision Tree Classifier model is used to predict patient health conditions based on:
- Glucose
- Haemoglobin
- Cholesterol

## Features
- Full CRUD Operations
- AI-Based Prediction
- Responsive UI
- Database Integration
- Dynamic Flask Routing

## Project Structure
health-prediction-app/
│
├── app.py
├── model.py
├── patients.db
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── edit.html
│
├── model/
│   └── health_model.pkl

## How to Run
1. Create virtual environment
2. Install dependencies:
   pip install -r requirements.txt

3. Run application:
   python app.py

4. Open browser:
   http://127.0.0.1:5000

## Author
Varsha Vengala