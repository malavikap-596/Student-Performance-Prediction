import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from src.feature_engineering import encode_features
def train():
    df = pd.read_csv("data/processed/cleaned_data.csv")

    df = encode_features(df)

    X = df.drop("average_score", axis=1)
    y = df["average_score"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/model.pkl")

    print("✅ Model trained and saved")

    return X_test, y_test, model

if __name__ == "__main__":
    train()