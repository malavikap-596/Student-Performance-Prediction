import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def create_plots():
    df = pd.read_csv("data/processed/cleaned_data.csv")

    os.makedirs("outputs/plots", exist_ok=True)

    # Correlation heatmap
    plt.figure()
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    plt.title("Correlation Heatmap")
    plt.savefig("outputs/plots/correlation_heatmap.png")
    plt.close()

    # Score distribution
    plt.figure()
    sns.histplot(df["average_score"], kde=True)
    plt.title("Average Score Distribution")
    plt.savefig("outputs/plots/score_distribution.png")
    plt.close()

    print("📊 Plots saved")

if __name__ == "__main__":
    create_plots()