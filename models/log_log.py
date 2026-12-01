#!/usr/bin/env python

import sys
import numpy as np
from .logistic import Logistic
from .optmizers.optimizers import Optimizer, LearningRate
from .regularizer import Regularization, NopRegularization, L2Regularization
from .loss import LossFunction, CrossEntropyLoss


class Logistic_log(Logistic):
    def __init__(
        self,
        n_iter=100,
        n_batches=None,
        batch_size=32,
        loss: LossFunction = CrossEntropyLoss(),
        optimizer: Optimizer = LearningRate(0.5),
        regularizer: Regularization = NopRegularization(),
        gamma=None,
        lambda_=None,
    ):
        regularizer = L2Regularization(lambda_=lambda_) if lambda_ else regularizer
        optimizer = LearningRate(learning_rate=gamma) if gamma else optimizer
        super().__init__(
            n_iter=n_iter,
            n_batches=n_batches,
            batch_size=batch_size,
            loss=loss,
            optimizer=optimizer,
        )

        self.regularizer = regularizer
        self.logistic = Logistic(
            n_iter, n_batches, batch_size, gamma=gamma, lambda_=lambda_
        )
        self.logistic2 = Logistic(
            n_iter, n_batches, batch_size, gamma=gamma, lambda_=lambda_
        )

    def __str__(self):
        return f"Logistic_log_{self.logistic.params_str()}"

    def fit(self, X, y):
        # fix using Logistic super
        self.logistic.fit(X, y)
        # We then check where the predictions are wrong in the trainig set
        predictions = self.logistic.predict(X)
        # y is in {-1, 1}
        # We want to know where the predictions are wrong
        wrong = np.argwhere(np.sign(predictions) != y)
        # We take a threshold in predictions between which 95% of the wrongr predictions are
        self.thresholds = [min(predictions[wrong]), max(predictions[wrong])]
        mask = (predictions >= self.thresholds[0]) & (predictions < self.thresholds[1])
        self.X_log = X[mask]
        self.y_log = y[mask]

        if len(self.y_log) > 0:
            self.logistic2.fit(self.X_log, self.y_log)

    def predict(self, X):
        predictions = self.logistic.predict(X)
        if len(self.y_log) >= 0:
            uncertain_mask = (predictions >= self.thresholds[0]) & (
                predictions < self.thresholds[1]
            )
            uncertain_indices = np.where(uncertain_mask)[0]

            if len(uncertain_indices) > 0:
                log2_predictions = self.logistic2.predict(X[uncertain_mask])
                # print("Logistic")
                # print(predictions[uncertain_indices])
                # print("KNN")
                # print(log2_predictions)
                # print()
                predictions[uncertain_indices] = log2_predictions
            predictions[predictions < 0] = -1
            predictions[predictions >= 0] = 1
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
        n_iter=400,
        batch_size=300,
        n_batches=1000,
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
