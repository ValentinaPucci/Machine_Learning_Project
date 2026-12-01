import sys
import numpy as np
from .model import Model
from .loss import LossFunction, MSELoss
from .regularizer import L2Regularization


class Ridge(Model):
    def __init__(self, loss: LossFunction = MSELoss(), lambda_=0.01):
        super().__init__(
            n_iter=1,
            n_batches=1,
            batch_size=1,
            loss=loss,
            optimizer=None,
        )
        self.eval_interval = 1
        self.regularizer = L2Regularization(lambda_=lambda_)
        self.lambda_ = lambda_

    def __str__(self):
        return f"Ridge_l2_lambda={self.lambda_}"

    def fit(self, X_train, y_train, X_test=None, y_test=None, eval_interval=25):
        n_samples, n_features = X_train.shape

        y_train = y_train.copy()
        y_train[y_train < 0] = 0
        if y_test is not None:
            y_test = y_test.copy()
            y_test[y_test < 0] = 0

        identity = np.identity(n_features)
        self.weights = np.linalg.solve(
            X_train.T @ X_train + 2 * n_samples * self.lambda_ * identity,
            X_train.T @ y_train,
        )
        self.bias = np.mean(y_train - X_train @ self.weights)

        self.track_training(0, X_train, y_train, X_test, y_test)

        return self.train_losses, self.test_losses

    def compute_error(self, X, y):
        return np.mean(self.predict(X) != y)

    def compute_loss(self, X, y):
        y_pred = self.forward(X)
        return self.loss.compute_loss(y, y_pred) + self.regularizer.compute_penalty(
            self.weights
        )

    def forward(self, X):
        return self.sigmoid(X @ self.weights + self.bias)

    def predict(self, X):
        y_prob = self.forward(X)
        print(
            np.min(y_prob),
            np.max(y_prob),
            np.mean(y_prob),
            np.std(y_prob),
        )
        y_pred = np.where(y_prob > 0.5, 1, -1)
        return y_pred


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print(
            "Usage: ./ridge.py X_train, y_train X_test y_pred\n\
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
    predictor = Ridge(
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
