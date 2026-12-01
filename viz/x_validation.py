"""
Visualizes the results of a cross-validation experiment
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import json


def process_model_results(model_results):
    """
    Processes the results of a model to extract the metrics for each parameter
    """
    params = set()
    for result in model_results:
        params.update(result.keys())
    params = params - {"metrics", "reg", "resampling_info"}

    metrics = [
        "test_loss",
        "train_loss",
        "accuracy",
        "specificity",
        "precision",
        "recall",
        "f1_score",
        "misclass_rate",
        "MCC",
    ]
    results = {
        param: {metric: defaultdict(list) for metric in metrics} for param in params
    }

    for result in model_results:
        for param in params:
            for metric in metrics:
                results[param][metric][result[param]].append(result["metrics"][metric])

    filtered_results = {}
    for param in params:
        if len(set(results[param][metrics[0]].keys())) < 2:
            continue
        filtered_results[param] = {}
        for metric in metrics:
            filtered_results[param][metric] = {
                k: np.mean(v) for k, v in results[param][metric].items()
            }

    return filtered_results


def find_best_params(results):
    best_params = {}

    for param, param_results in results.items():
        best_params[param] = {}
        for metric, metric_results in param_results.items():
            if metric in ["misclass_rate", "train_loss", "test_loss"]:
                best_value = min(metric_results.values())
            else:
                best_value = max(metric_results.values())
            if np.isnan(best_value):
                print(f"{metric} is NAN, something went wrong")
                continue

            best_param = [
                k for k, v in metric_results.items() if np.isclose(v, best_value)
            ][0]
            best_params[param][metric] = (best_param, best_value)
    return best_params


def plot_results(model_name, results):
    colors = plt.cm.rainbow(np.linspace(0, 1, 9))
    metrics = [
        "test_loss",
        "train_loss",
        "accuracy",
        "specificity",
        "precision",
        "recall",
        "f1_score",
        "misclass_rate",
        "MCC",
    ]

    for param in results:
        plt.figure(figsize=(10, 6))
        plt.title(f"{model_name} - Varying {param}")

        for i, metric in enumerate(metrics):
            param_values = list(results[param][metric].keys())
            metric_values = list(results[param][metric].values())

            if isinstance(param_values[0], str):
                x = range(len(param_values))
                plt.xticks(x, param_values, rotation=45)
            else:
                x = [float(val) for val in param_values]
                param_values = x

            sorted_indices = np.argsort(param_values)
            x = [param_values[i] for i in sorted_indices]
            y = [metric_values[i] for i in sorted_indices]

            plt.plot(x, y, "o-", color=colors[i], label=metric)

        plt.xlabel(param)
        plt.ylabel("Value")
        plt.legend()
        plt.tight_layout()
        plt.show()

    best_params = find_best_params(results)
    print(f"\nBest parameter values for {model_name}:")
    for param, metric_results in best_params.items():
        print(f"\nVarying {param}:")
        for metric, (best_param, best_value) in metric_results.items():
            print(f"  Best {metric}: {best_value:.4f} (at {param} = {best_param})")


def plot_data(data):
    for model_name, model_results in data["k-fold"].items():
        results = process_model_results(model_results)
        if results:
            plot_results(model_name, results)


if __name__ == "__main__":
    plot_data(json.load(open(sys.argv[1], "r"))["none"])
