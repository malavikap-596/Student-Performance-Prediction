import joblib
import numpy as np

def predict_sample():
    model = joblib.load("models/model.pkl")

    # Example input (must match encoded format in real case)
    sample = np.array([[1, 0, 0, 1, 0]])  # placeholder

    prediction = model.predict(sample)
    print("🎯 Predicted Score:", prediction[0])

if __name__ == "__main__":
    predict_sample()