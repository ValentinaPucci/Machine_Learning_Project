from .optmizers.optimizers import LearningRate
from .loss import LossFunction
import numpy as np


class Model:
    def __init__(
        self, n_iter=5, n_batches=None, batch_size=32, loss=LossFunction, optimizer=None
    ):

        self.n_iter = n_iter
        self.n_batches = n_batches
        self.batch_size = batch_size

        self.loss = loss

        self.optimizer = optimizer if optimizer else LearningRate()

        self.weights = None
        self.bias = None

        self.train_errors = []
        self.train_losses = []
        self.test_errors = []
        self.test_losses = []

    def dump(self):
        np.save(f"{self}-weights.npy", self.weights)

    def params_str(self):
        return f"ne={self.n_iter}_nb={self.n_batches}_bs={self.batch_size}"

    def fit(self, X, y, X_test=None, y_test=None, eval_interval=25):
        raise NotImplementedError

    def predict(self, X):
        raise NotImplementedError

    def compute_error(self, X, y):
        raise NotImplementedError

    def compute_loss(self, X, y):
        raise NotImplementedError

    def track_training(self, iter, X_train, y_train, X_test, y_test):
        if self.eval_interval is None or iter % self.eval_interval != 0:
            return

        train_err = self.compute_error(X_train, y_train)
        train_loss = self.compute_loss(X_train, y_train)
        self.train_errors.append(train_err)
        self.train_losses.append(train_loss)

        print(f"Iter {iter}:")
        if X_test is not None and y_test is not None:
            test_err = self.compute_error(X_test, y_test)
            test_loss = self.compute_loss(X_test, y_test)
            self.test_errors.append(test_err)
            self.test_losses.append(test_loss)

            print(f"  Train Loss: {train_loss:.4f}, Test Loss: {test_loss:.4f}")
            print(
                f"  Train Loss: {train_loss:.4f} X_test={X_test.shape}, Test Loss: {test_loss:.4f} X_train={X_train.shape}"
            )
        else:
            print(f"  Train Loss: {train_loss:.4f}")

    def training_metrics(self):
        return {
            "train_losses": self.train_losses,
            "train_errors": self.train_errors,
            "test_losses": self.test_losses,
            "test_errors": self.test_errors,
        }

    def sigmoid(self, z):
        z = np.clip(z, -500, 500)
        return 1 / (1 + np.exp(-z))
