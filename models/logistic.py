#!/usr/bin/env python
"""
Logistic regression model, class
"""
import os
import time
import sys
import numpy as np
from .model import Model
from .optmizers.optimizers import Optimizer, LearningRate
from .regularizer import Regularization, NopRegularization, L2Regularization
from .loss import LossFunction, CrossEntropyLoss
from augmentation import resample, calc_freqs
from metrics import classification_metric, pretty_print
from matplotlib import pyplot as plt

np.random.seed(42)


class Logistic(Model):
    """
    Logistic regression model
    """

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
        threshold=0.5,
    ):
        """
        Args:
        n_iter: int, number of iterations
        n_batches: int, number of batches
        batch_size: int, batch size
        loss: LossFunction, loss function
        optimizer: Optimizer, optimizer
        regularizer: Regularization, regularizer
        gamma: float, learning rate
        lambda_: float, regularization parameter

        """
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
        self.threshold = threshold

    def __str__(self):
        return f"Logistic_{self.params_str()}_reg=({self.regularizer})"

    def fit(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        X_test: np.ndarray = None,
        y_test: np.ndarray = None,
        eval_interval=25,
    ):
        """
        Fit the model
        Args:
            X_train: numpy array, training dataset
            y_train: numpy array, training labels
            X_test: numpy array, test dataset
            y_test: numpy array, test
            eval_interval: int, evaluation interval
        Return:
            train_losses: list, training losses
            test_losses: list, test losses
        """
        print("\nfitting", X_train.shape, y_train.shape)
        y_train = y_train.copy()
        y_train[y_train < 0] = 0
        print("y_train", calc_freqs(y_train))
        if y_test is not None:
            y_test = y_test.copy()
            y_test[y_test < 0] = 0
            print("y_test", calc_freqs(y_test))
        print()

        self.n_samples, self.n_features = X_train.shape
        self.eval_interval = eval_interval

        self.weights = np.zeros(self.n_features)
        self.bias = 0

        for iter in range(self.n_iter):
            indices = np.random.permutation(self.n_samples)

            # pick a subset of samples
            if self.n_batches is not None:
                iter_n_samples = self.n_batches * self.batch_size
                if iter_n_samples > self.n_samples:
                    # print("warning: using all samples (n_batches * batch_size > n_samples)")
                    iter_n_samples = self.n_samples
                indices = indices[:iter_n_samples]

            for i in range(0, len(indices), self.batch_size):
                batch_indices = indices[i : i + self.batch_size]
                X_batch = X_train[batch_indices]
                y_batch = y_train[batch_indices]
                self._gradient_step(X_batch, y_batch)

            self.track_training(iter, X_train, y_train, X_test, y_test)

        return self.train_losses, self.test_losses

    def compute_error(self, X, y):
        """Compute the error"""
        return self.compute_loss(X, y)

    def compute_loss(self, X, y):
        """Compute the loss"""
        y_pred = self.forward(X)
        return self.loss.compute_loss(y, y_pred) + self.regularizer.compute_penalty(
            self.weights
        )

    def _gradient_step(self, X, y):
        """Gradient step
        Args:
            X: numpy array, features
            y: numpy array, labels
        Return:
            None"""
        y_pred = self.forward(X)

        dw = self.loss.compute_gradient(
            X, y, y_pred
        ) + self.regularizer.compute_gradient(self.weights)
        db = np.mean(y_pred - y)

        self.weights, self.bias = self.optimizer.update(
            [self.weights, self.bias], [dw, db]
        )

    def sigmoid(self, z):
        z = np.clip(z, -500, 500)
        return 1 / (1 + np.exp(-z))

    def forward(self, X):
        z = X @ self.weights + self.bias
        return self.sigmoid(z)

    def predict_proba(self, X):
        return self.forward(X)

    def predict(self, X):
        y_pred = self.forward(X)
        return np.where(y_pred > self.threshold, 1, -1)


def read_data_from_fs():
    if len(sys.argv) < 5:
        print(
            "Usage: ./logistic.py X_train, y_train X_test y_test\n\
              where each argument is a path to a csv file"
        )
        exit(1)

    X_path, y_path, X_test_path, y_test_path = (
        sys.argv[1],
        sys.argv[2],
        sys.argv[3],
        sys.argv[4],
    )

    print("loading data")
    X_train = np.genfromtxt(X_path, delimiter=",", skip_header=0)
    y_train = np.genfromtxt(y_path, delimiter=",", skip_header=0).astype(int)
    assert X_train.shape[0] == y_train.shape[0]
    print(X_train.shape, np.unique(y_train))

    print("loading test data")
    X_test = np.genfromtxt(X_test_path, delimiter=",", skip_header=0)
    y_test = np.genfromtxt(y_test_path, delimiter=",", skip_header=0).astype(int)
    print(X_test.shape, np.unique(y_test))

    assert (
        X_train.shape[1] == X_test.shape[1]
    ), "features for train and test data should match"

    return X_train, y_train, X_test, y_test


def logistic_undersample(X, y, keep_top=0.8):
    predictor = Logistic(
        n_iter=1000,
        n_batches=100,
        batch_size=300,
        optimizer=LearningRate(learning_rate=0.05),
        regularizer=L2Regularization(lambda_=0.0001),
    )

    y[y == 0] = -1
    print("Initial shapes:", X.shape, y.shape)
    print("Class distribution:", np.bincount(y == 1))
    print(X.shape, y.shape, np.unique(y))
    predictor.fit(X, y)
    probs = predictor.forward(X)

    print(np.min(probs), np.max(probs))

    maj_indxs = np.where(y == -1)[0]
    min_indxs = np.where(y == 1)[0]

    print("\nMajority samples:", len(maj_indxs))
    print("Minority samples:", len(min_indxs))

    maj_probs = probs[maj_indxs]
    thresh = np.percentile(maj_probs, (1 - keep_top) * 100)
    print("\nThreshold at {}th percentile:".format(keep_top * 100), thresh)

    keep_maj_mask = maj_probs >= thresh
    print("Keeping this many majority samples:", np.sum(keep_maj_mask))

    confident_maj_idxs = maj_indxs[keep_maj_mask]
    print("Shape of kept majority indices:", confident_maj_idxs.shape)

    keep = np.concat([min_indxs, confident_maj_idxs])
    print("\nFinal number of samples:", len(keep))

    return X[keep], y[keep]


if __name__ == "__main__":
    print("running classification")
    predictor = Logistic(
        n_iter=5_000,
        n_batches=100,
        batch_size=300,
        optimizer=LearningRate(learning_rate=0.05),
        regularizer=L2Regularization(lambda_=0.0001),
    )

    X_train, y_train, X_test, y_test = read_data_from_fs()

    print("original", X_train.shape, y_train.shape)
    plot_name = "random oversample"
    if os.getenv("LOGISTIC_RESAMPLE") is None:
        X_rs, y_rs, _ = resample(X_train, y_train, beta=1, strategy="random-oversample")
    else:
        plot_name = "logistic undersample"
        X_rs, y_rs = logistic_undersample(X_train, y_train, keep_top=0.9)
    print("resampled", X_rs.shape, y_rs.shape)
    predictor.fit(X_rs, y_rs, X_test, y_test.copy(), eval_interval=100)
    y_pred = predictor.predict(X_test)
    print("done classification")

    metrics = classification_metric(y_pred, y_test)
    pretty_print(metrics)

    tr_metrics = predictor.training_metrics()

    plt.title(plot_name)
    plt.plot(tr_metrics["test_losses"], color="blue", label="test loss")
    plt.plot(tr_metrics["train_losses"], color="red", label="train loss")
    plt.xlabel("iterations")
    plt.ylabel("loss")
    plt.legend()
    plt.show()

    if os.getenv("SKIP_SAVE") is None:
        np.savetxt(
            f"y_pred{int(time.time())}.csv",
            y_pred,
            delimiter=",",
            header="Prediction",
            fmt="%d",
            comments="",
        )
