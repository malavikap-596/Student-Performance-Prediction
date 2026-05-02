# main.py

from src.data_preprocessing import load_data, preprocess, save_processed
from src.visualize import create_plots
from src.train_model import train
from src.evaluate_model import evaluate


def run_pipeline():
    print("🚀 Starting Student Performance Pipeline...\n")

    # -----------------------------
    # 1. Load + Preprocess Data
    # -----------------------------
    print("📂 Loading data...")
    df = load_data("data/raw/StudentsPerformance.csv")

    print("🧹 Preprocessing data...")
    df = preprocess(df)
    save_processed(df)
    print("✅ Data saved to data/processed/\n")

    # -----------------------------
    # 2. Visualization
    # -----------------------------
    print("📊 Generating plots...")
    create_plots()
    print("✅ Plots saved in outputs/plots/\n")

    # -----------------------------
    # 3. Train Model
    # -----------------------------
    print("🤖 Training model...")
    X_test, y_test, model = train()

    # -----------------------------
    # 4. Evaluate Model
    # -----------------------------
    print("\n📈 Evaluating model...")
    evaluate(model, X_test, y_test)

    print("\n🎉 Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()