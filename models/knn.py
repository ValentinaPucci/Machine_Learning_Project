#!/usr/bin/env python

import sys
import numpy as np
from .model import Model


class KNN(Model):
    def __init__(self, k=5, chunk=100, weighting_function=None):
        self.k = k
        self.chunk_size = 100
        self.select_weighting_function(weighting_function)

    def __str__(self):
        return f"KNN_{self.params_str()}"

    def select_weighting_function(self, wf):
        if wf == "inverse_distance":
            self.weighting_function = KNN.inverse_distance_weight
        elif wf == "gaussian":
            self.weighting_function = KNN.gaussian_weight
        else:
            self.weighting_function = KNN.uniform_weight

    def params_str(self):
        wf_name = ""
        if self.weighting_function == KNN.inverse_distance_weight:
            wf_name = "inverse_distance"
        elif self.weighting_function == KNN.gaussian_weight:
            wf_name = "gaussian"
        elif self.weighting_function == KNN.uniform_weight:
            wf_name = "uniform"
        if wf_name != "":
            wf_name = "-weighting_function=" + wf_name
        return f"k={self.k}{wf_name}"

    @staticmethod
    def inverse_distance_weight(distances):
        return 1 / (distances + 1e-8)

    @staticmethod
    def gaussian_weight(distances, sigma=1.0):
        return np.exp(-(distances**2) / (2 * sigma**2))

    @staticmethod
    def uniform_weight(distances):
        return np.ones_like(distances)

    def fit(self, X_train, y_train, X_test=None, y_test=None, eval_interval=25):
        self.X_train = X_train
        self.y_train = y_train
        self.classes_ = np.unique(y_train)

        return [np.nan], [np.nan]

    def predict_proba(self, X):
        probs = np.zeros((X.shape[0], len(self.classes_)))
        for cnk_start in range(0, len(X), self.chunk_size):
            X_chunk = X[cnk_start : cnk_start + self.chunk_size]
            indices, distances = KNN.KNN(self.X_train, X_chunk, self.k)
            weights = self.weighting_function(distances)

            for i in range(len(X_chunk)):
                idx = cnk_start + i
                neighbors = indices[:, i]
                neighbor_weights = weights[:, i]
                neighbor_classes = self.y_train[neighbors]

                for class_idx, class_label in enumerate(self.classes_):
                    class_mask = neighbor_classes == class_label
                    probs[idx, class_idx] = np.sum(neighbor_weights[class_mask])

        return probs / np.sum(probs, axis=1)[:, np.newaxis]

    def predict(self, X, proba=False):
        probabilites = self.predict_proba(X)
        if proba:
            return probabilites
        else:
            return self.classes_[np.argmax(probabilites, axis=1)]

    @staticmethod
    def KNN(X, Xqs, k, exclude_self=True):
        assert (
            X.shape[1] == Xqs.shape[1]
        ), f"number of feature is different {X.shape} != {Xqs.shape}"
        s, e = (1, k + 1) if exclude_self else (0, k)
        # (a-b)^2 == (a-b)(a-b) = a^2 -2ab * b^2
        X_sqrd = np.sum(X**2, axis=1)[:, np.newaxis]
        Xqs_sqrd = np.sum(Xqs**2, axis=1)
        distances = X_sqrd - 2 * X @ Xqs.T + Xqs_sqrd
        indices = np.argsort(distances, axis=0)

        return indices[s:e], distances[s:e]


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: ./knn.py X_train, y_train X_test y_pred")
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
    predictor = KNN(k=5)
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
