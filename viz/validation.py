#!/usr/bin/env python3
"""
Visualizes the comparison of the models based on the evaluation results
"""
import sys
import numpy as np
import matplotlib.pyplot as plt
from models.knn import KNN
from models.logistic_regression import Logistic
from models.log_knn_hybrid import Logistic_KNN
from models.knn_log_hybrid import KNNLogisticHybrid
from validate import validate_models


def plot_model_comparison(eval_result, train_data):
    """
    Plots a comparison of the models based on the evaluation results
    Args:
        eval_result: A dictionary containing the evaluation results of the models
        train_data: The training data used to train the models
    """
    models = [model["model_name"] for model in eval_result["k-fold"]]
    metrics = [
        "accuracy",
        "specificity",
        "precision",
        "recall",
        "f1_score",
        "misclass_rate",
    ]

    fig, ax = plt.subplots(figsize=(15, 10))
    bar_width = 0.1
    r = np.arange(len(models))

    for i, metric in enumerate(metrics):
        values = [model[metric] for model in eval_result["k-fold"]]
        bars = ax.bar(r + i * bar_width, values, width=bar_width, label=metric)
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f" {height:.5f}",
                ha="center",
                va="bottom",
                rotation=90,
                fontsize=8,
            )

    ax.set_title(f"Model Comparison with data {train_data.shape}", fontsize=16)
    ax.set_xticks(r + bar_width * (len(metrics) - 1) / 2)
    ax.set_xticklabels(models, rotation=45, ha="right")
    ax.legend(title="Metrics", bbox_to_anchor=(1.05, 1), loc="upper left")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: ./validate.py path/to/X.csv path/to/y.csv")
        exit(1)

    X_path, y_path = sys.argv[1], sys.argv[2]
    print("loading data")
    X = np.genfromtxt(X_path, delimiter=",", skip_header=0)
    y = np.genfromtxt(y_path, delimiter=",", skip_header=0).astype(int)
    assert X.shape[0] == y.shape[0]

    models = [
        KNNLogisticHybrid(k=10, thresh=0.6, gamma=0.0001, n_iters=300),
        KNNLogisticHybrid(k=20, thresh=0.6, gamma=0.0001, n_iters=300),
        KNN(k=5),
        KNN(k=15),
        Logistic(100, 300, 100, 0.05, True, 0.0001),
        Logistic(300, 300, 100, 0.001, True, 0.0001),
        Logistic_KNN(300, 300, 100, 0.05, True, 0.0001),
    ]
    models_data = validate_models(models, X, y)

    plot_model_comparison(models_data, X)
