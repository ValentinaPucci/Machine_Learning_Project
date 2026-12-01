import numpy as np


class Regularization:
    def compute_penalty(self, weights):
        raise NotImplementedError

    def compute_gradient(self, weights):
        raise NotImplementedError


class NopRegularization(Regularization):
    def compute_penalty(self, weights):
        return 0

    def compute_gradient(self, weights):
        return 0


class L2Regularization(Regularization):
    def __init__(self, lambda_):
        self.lambda_ = lambda_

    def compute_penalty(self, weights):
        return (self.lambda_ / 2) * np.sum(weights**2)

    def compute_gradient(self, weights):
        return self.lambda_ * weights

    def __str__(self):
        return f"l2_lambda={self.lambda_}"
