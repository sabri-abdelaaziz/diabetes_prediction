import joblib
import os

# Try to load the model
model_path = os.path.join('static', 'models', 'diabetes_model.joblib')
print(f"Trying to load model from: {model_path}")

try:
    model = joblib.load(model_path)
    print("Model loaded successfully!")
    print(f"Model type: {type(model)}")
except Exception as e:
    print(f"Error loading model: {str(e)}") 