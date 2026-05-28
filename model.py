import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# Create dataset

data = {
'glucose': [85, 90, 140, 180, 200, 110, 95, 170, 130, 210],
'haemoglobin': [14, 13, 12, 10, 9, 15, 14, 11, 13, 8],
'cholesterol': [170, 180, 220, 250, 270, 190, 175, 240, 210, 280],
'result': [
'Healthy',
'Healthy',
'Pre-Diabetes',
'Diabetes Risk',
'High Diabetes Risk',
'Healthy',
'Healthy',
'Heart Risk',
'Pre-Diabetes',
'High Diabetes Risk'
]
}

# Convert dictionary into DataFrame

df = pd.DataFrame(data)

# Features (Input)

X = df[['glucose', 'haemoglobin', 'cholesterol']]

# Target (Output)

y = df['result']

# Create model

model = DecisionTreeClassifier()

# Train model

model.fit(X, y)

# Save model

joblib.dump(model, 'model/health_model.pkl')

print("Model trained and saved successfully!")
