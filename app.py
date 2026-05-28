from flask import Flask, render_template, request, redirect
import sqlite3
import joblib

# Create Flask app

app = Flask(__name__)

# Load trained ML model

model = joblib.load('model/health_model.pkl')

# Database Connection

def get_db_connection():
    conn = sqlite3.connect('patients.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create Table

def create_table():
    conn = get_db_connection()

    conn.execute('''
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        dob TEXT NOT NULL,
        email TEXT NOT NULL,
        glucose REAL NOT NULL,
        haemoglobin REAL NOT NULL,
        cholesterol REAL NOT NULL,
        remarks TEXT
    )
''')

    conn.commit()
    conn.close()

# Home Page Route

@app.route('/')
def index():

    conn = get_db_connection()

    patients = conn.execute(
    'SELECT * FROM patients'
).fetchall()

    conn.close()

    return render_template(
    'index.html',
    patients=patients
)


# Add Patient Route

@app.route('/add', methods=['POST'])
def add_patient():
# Get form data
    full_name = request.form['full_name']
    dob = request.form['dob']
    email = request.form['email']

    glucose = float(request.form['glucose'])
    haemoglobin = float(request.form['haemoglobin'])
    cholesterol = float(request.form['cholesterol'])

# AI Prediction
    prediction = model.predict([
    [glucose, haemoglobin, cholesterol]
])

    remarks = prediction[0]

# Save into database
    conn = get_db_connection()

    conn.execute('''
    INSERT INTO patients
    (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
''',
(
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
))

    conn.commit()
    conn.close()

    return redirect('/#records')

# Delete Patient Route

# Delete Patient Route

@app.route('/delete/<int:id>')
def delete_patient(id):

  conn = get_db_connection()

  conn.execute(
    'DELETE FROM patients WHERE id = ?',
    (id,)
  )

  conn.commit()
  conn.close()

  return redirect('/')

# Edit Patient Route

@app.route('/edit/<int:id>')
def edit_patient(id):

  conn = get_db_connection()
  patient = conn.execute(
    'SELECT * FROM patients WHERE id = ?',
    (id,)
   ).fetchone()

  conn.close()

  return render_template(
    'edit.html',
    patient=patient
)
# Update Patient Route

@app.route('/update/<int:id>', methods=['POST'])
def update_patient(id):

  full_name = request.form['full_name']
  dob = request.form['dob']
  email = request.form['email']

  glucose = float(request.form['glucose'])
  haemoglobin = float(request.form['haemoglobin'])
  cholesterol = float(request.form['cholesterol'])

# AI Prediction Again
  prediction = model.predict([
    [glucose, haemoglobin, cholesterol]
])

  remarks = prediction[0]

  conn = get_db_connection()

  conn.execute('''
    UPDATE patients
    SET
        full_name = ?,
        dob = ?,
        email = ?,
        glucose = ?,
        haemoglobin = ?,
        cholesterol = ?,
        remarks = ?
    WHERE id = ?
''',
(
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks,
    id
))

  conn.commit()
  conn.close()

  return redirect('/')

# Run Flask App

if __name__ == '__main__':
 create_table()
 app.run(debug=True)
