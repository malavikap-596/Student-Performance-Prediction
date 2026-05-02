from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import os

def evaluate(model, X_test, y_test):
    preds = model.predict(X_test)

    rmse = np.sqrt(mean_squared_error(y_test, preds))
    r2 = r2_score(y_test, preds)

    os.makedirs("outputs/reports", exist_ok=True)

    with open("outputs/reports/model_metrics.txt", "w") as f:
        f.write(f"RMSE: {rmse}\n")
        f.write(f"R2 Score: {r2}\n")

    print("📊 Evaluation Done")
    print("RMSE:", rmse)
    print("R2 Score:", r2)