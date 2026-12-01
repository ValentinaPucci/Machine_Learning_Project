#!/usr/bin/env python

import sys
import numpy as np
from .logistic import Logistic
from .knn import KNN


class Logistic_KNN(Logistic):
    def __init__(
        self,
        n_iter,
        batch_size,
        n_batches,
        gamma,
        lambda_,
        k,
        weighting_function,
    ):
        self.logistic = Logistic(
            n_iter=n_iter,
            batch_size=batch_size,
            n_batches=n_batches,
            gamma=gamma,
            lambda_=lambda_,
        )
        self.knn_class = KNN(k=k, weighting_function=weighting_function)

    def __str__(self):
        return (
            f"LogisticKNNH_{self.knn_class.params_str()}-{self.logistic.params_str()}"
        )

    def fit(self, X_train, y_train, X_test=None, y_test=None, eval_interval=25):
        # fix using Logistic super
        self.logistic.fit(X_train, y_train)
        # We then check where the predictions are wrong in the trainig set
        predictions = self.logistic.predict(X_train)
        # y is in {-1, 1}
        # We want to know where the predictions are wrong
        wrong = np.argwhere(np.sign(predictions) != y_train)
        # We take a threshold in predictions between which 95% of the wrongr predictions are
        self.thresholds = np.percentile(predictions[wrong], [5, 95])
        mask = (predictions >= self.thresholds[0]) & (predictions < self.thresholds[1])
        self.X_knn = X_train[mask]
        self.y_knn = y_train[mask]

        if len(self.y_knn) > 0:
            self.knn_class.fit(self.X_knn, self.y_knn)

        return [np.nan], [np.nan]

    def predict(self, X):
        predictions = self.logistic.predict(X)
        predictions[predictions < self.thresholds[0]] = -1
        predictions[predictions >= self.thresholds[1]] = 1

        if len(self.y_knn) >= 0:
            uncertain_mask = (predictions >= self.thresholds[0]) & (
                predictions < self.thresholds[1]
            )
            uncertain_indices = np.where(uncertain_mask)[0]

            if len(uncertain_indices) > 0:
                knn_predictions = self.knn_class.predict(X[uncertain_mask])
                print("Logistic")
                print(predictions[uncertain_indices])
                print("KNN")
                print(knn_predictions)
                print()
                predictions[uncertain_indices] = knn_predictions

        return predictions


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print(
            "Usage: ./log_knn_mix.py X_train, y_train X_test y_pred\n\
              where each argument is a path to a csv file"
        )
        exit(1)

    X_path, y_path, X_test_path = sys.argv[1], sys.argv[2], sys.argv[3]

    print("loading data")
    X_train = np.genfromtxt(X_path, delimiter=",", skip_header=0)
    y_train = np.genfromtxt(y_path, delimiter=",", skip_header=0).astype(int)
    assert X_train.shape[0] == y_train.shape[0]

    print("loading test data")
    X_test = np.genfromtxt(X_test_path, delimiter=",", skip_header=0)
    print(X_test.shape)

    print("running classification")
    predictor = Logistic(
        max_iters=400,
        batch_size=300,
        num_batches=1000,
        gamma=0.05,
        reg=True,
        lambda_=0.0001,
    )
    predictor.fit(X_train, y_train)
    y_pred = predictor.predict(X_test)
    print("done classification")

    np.savetxt(
        sys.argv[4],
        y_pred,
        delimiter=",",
        header="Prediction",
        fmt="%d",
        comments="",
    )
