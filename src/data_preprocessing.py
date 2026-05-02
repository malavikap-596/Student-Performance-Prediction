import pandas as pd
import os

def load_data(path):
    return pd.read_csv(path)

def clean_columns(df):
    df.columns = df.columns.str.replace(" ", "_")
    df.columns = df.columns.str.replace("/", "_")
    return df

def preprocess(df):
    df = clean_columns(df)

    # Create target
    df["average_score"] = (
        df["math_score"] +
        df["reading_score"] +
        df["writing_score"]
    ) / 3

    return df

def save_processed(df):
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/cleaned_data.csv", index=False)

if __name__ == "__main__":
    df = load_data("data/raw/StudentsPerformance.csv")
    df = preprocess(df)
    save_processed(df)
    print("✅ Data preprocessing complete")