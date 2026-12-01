import numpy as np

EPS = 1e-10


class LossFunction:
    def compute_loss(self, y, y_pred):
        raise NotImplementedError

    def compute_gradient(self, X, y, y_pred):
        raise NotImplementedError


def min_max(x):
    return [float(np.min(x)), float(np.max(x))]


class MSELoss(LossFunction):
    def compute_loss(self, y, y_pred):
        return np.mean((y - y_pred) ** 2)

    def compute_gradient(self, X, y, y_pred):
        return -2 * X.T @ (y - y_pred) / len(y)


class CrossEntropyLoss(LossFunction):
    def compute_loss(self, y, y_pred):
        y_pred = np.clip(y_pred, EPS, 1 - EPS)
        return -np.mean(y * np.log(y_pred) + (1 - y) * np.log(1 - y_pred))

    def compute_gradient(self, X, y, y_pred):
        return X.T @ (y_pred - y) / len(y)
