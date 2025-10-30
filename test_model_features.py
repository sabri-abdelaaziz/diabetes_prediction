import joblib
import os
import numpy as np

# Load the model
model_path = os.path.join('static', 'models', 'diabetes_model.joblib')
model = joblib.load(model_path)

# Print model information
print("Model feature count:", model.n_features_in_)
print("\nFeature names:")
if hasattr(model, 'feature_names_in_'):
    for i, name in enumerate(model.feature_names_in_):
        print(f"{i+1}. {name}")
else:
    print("Feature names not available in the model") 