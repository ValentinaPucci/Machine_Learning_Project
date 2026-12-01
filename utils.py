"""
utlis, functions implemented in this file:
# ensure_path : makes sure that the directory exists, if not it creates it.
# clean_data_loading : load clean data from csv files
# batch_iter : iterate over the data in batches
# logistic_sgd : logistic regression using stochastic gradient descent
# compute_gradient_log : compute the gradient for logistic regression (regularized)
# compute_loss_log : compute the logistic loss y in[0, 1]
# sigmoid : sigmoid function
# compute_mse : compute the mean squared error
# build_poly : build polynomial features
# """

import os
import numpy as np

np.random.seed(42)


def ensure_path(dir):
    os.makedirs(dir, exist_ok=True)


def clean_data_loading():
    """Load clean data from csv files
    Returns:
    x_train: numpy array, training data
    x_test: numpy array, test data
    y_train: numpy array, training labels
    train_ids: numpy array, training ids"""
    print("Loading clean data")

    x_train = np.genfromtxt("data/clean_x_train.csv", delimiter=",", skip_header=0)
    x_test = np.genfromtxt("data/clean_x_test.csv", delimiter=",", skip_header=0)
    y_train = np.genfromtxt(
        "data/clean_y_train.csv", delimiter=",", skip_header=0
    ).astype(int)
    train_ids = np.genfromtxt(
        "data/dataset/x_test.csv", delimiter=",", skip_header=1, usecols=0
    )
    return x_train, x_test, y_train.astype(int), train_ids.astype(int)


def batch_iter(
    y_1, tx_1, y_0, tx_0, batch_size=1, num_batches=1, shuffle=True, proportion=1
):
    """
    Yield batches of data points and labels, balanced for the two classes.
    Args:
        y_1: labels of class 1
        tx_1: data points of class 1
        y_0: labels of class 0
        tx_0: data points of class 0
        batch_size: size of the batch
        num_batches: number of batches to yield
        shuffle: whether to shuffle the data before creating the batches
        proportion: proportion of class 1 in the batch, default is 1 meaning
                    equal number of class 0 and 1. Proportion < 1 will result in
                    more class 0 data points in the batch.

    Example usage:
        for minibatch_y, minibatch_tx in batch_iter(y_1, tx_1, y_0, tx_0, batch_size=300, num_batches=1000):
            do_something(minibatch_y, minibatch_tx)
    """
    data_size_1 = len(y_1)  # NUmber of data points.
    batch_size = batch_size // 2
    batch_size_1 = min(
        data_size_1, batch_size * proportion
    )  # Limit the possible size of the batch.
    max_batches_1 = int(
        data_size_1 / batch_size_1
    )  # The maximum amount of non-overlapping batches that can be extracted from the data.
    remainder_1 = (
        data_size_1 - max_batches_1 * batch_size_1
    )  # Points that would be excluded if no overlap is allowed.

    data_size_0 = len(y_0)  # NUmber of data points.
    batch_size_0 = min(data_size_0, batch_size)  # Limit the possible size of the batch.
    max_batches_0 = int(
        data_size_0 / batch_size_0
    )  # The maximum amount of non-overlapping batches that can be extracted from the data.
    remainder_0 = (
        data_size_0 - max_batches_0 * batch_size_0
    )  # Points that would be excluded if no overlap is allowed.

    if shuffle:
        # Generate an array of indexes indicating the start of each batch
        idxs_0 = np.random.randint(max_batches_0, size=num_batches) * batch_size_0
        idxs_1 = np.random.randint(max_batches_1, size=num_batches) * batch_size_1
        if remainder_1 != 0:
            # Add an random offset to the start of each batch to eventually consider the remainder points
            idxs_1 += np.random.randint(remainder_1 + 1, size=num_batches)
        if remainder_0 != 0:
            # Add an random offset to the start of each batch to eventually consider the remainder points
            idxs_0 += np.random.randint(remainder_0 + 1, size=num_batches)

    else:
        # If no shuffle is done, the array of indexes is circular.
        idxs_0 = (
            np.array([i % max_batches_0 for i in range(num_batches)]) * batch_size_0
        )
        idxs_1 = (
            np.array([i % max_batches_1 for i in range(num_batches)]) * batch_size_1
        )
    i = 0
    for start in idxs_0:
        start_index_0 = start  # The first data point of the batch
        end_index_0 = (
            start_index_0 + batch_size_0
        )  # The first data point of the following batch
        start_index_1 = idxs_1[i]  # The first data point of the batch
        end_index_1 = (
            start_index_1 + batch_size_1
        )  # The first data point of the following batch
        # Increment counter
        i += 1
        # Merge final batches
        hstack_y = np.hstack(
            (y_0[start_index_0:end_index_0], y_1[start_index_1:end_index_1])
        )
        hstack_tx = np.vstack(
            (tx_0[start_index_0:end_index_0], tx_1[start_index_1:end_index_1])
        )

        yield hstack_y, hstack_tx


def logistic_sgd(
    y, tx, initial_w, max_iters, gamma, batch_size, num_batches, reg=True, lambda_=1e-6
):
    """
    Logistic regression using stochastic gradient descent.
    Args:
        y: labels
        tx: data points
        initial_w: initial weights
        max_iters: maximum number of iterations
        gamma: learning rate
    Returns:
        w: weights
        loss: loss
    """
    assert y.shape[0] == tx.shape[0], "y and tx should have the same number of rows"
    assert (
        tx.shape[1] == initial_w.shape[0]
    ), "tx and initial_w should have the same number of columns"

    # Logistic regression expects binary y, no need for normalization if y is binary (-1 and 1)
    # Ensure y is already binary (-1 or 1)
    if (not np.array_equal(np.unique(y), np.array([-1, 1]))) and (
        not np.array_equal(np.unique(y), np.array([0, 1]))
    ):
        raise ValueError("y should only contain binary values -1 and 1 or 0 and 1.")

    # transform y to 0 and 1
    y[np.where(y == -1)] = 0

    if not np.array_equal(np.unique(y), np.array([0, 1])):
        raise ValueError("Translation of y doesn't work.")

    assert not np.isnan(tx).any(), "tx contains NaN values"
    assert not np.isnan(y).any(), "y contains NaN values"

    # Initialise values, weights and datapoints for each class
    w = initial_w
    tx_1 = tx[y == 1]
    tx_0 = tx[y == 0]
    y_1 = y[y == 1]
    y_0 = y[y == 0]

    # print("max_iters: ", max_iters)
    for n_iter in range(max_iters):
        if n_iter % 100 == 0:
            print(n_iter, "th iteration")
        for minibatch_y, minibatch_tx in batch_iter(
            y_1,
            tx_1,
            y_0,
            tx_0,
            batch_size=batch_size,
            num_batches=num_batches,
            shuffle=True,
        ):

            # Compute gradient
            g = compute_gradient_log(
                minibatch_y, minibatch_tx, w, reg=True, lambda_=lambda_
            )

            # Compute new w
            w = w - gamma * g

        # Compute loss
        # loss = compute_loss_log(minibatch_y, minibatch_tx, w)
        # print("Iter:{}, loss:{} ".format(n_iter, loss))
        # if np.any(np.isnan(loss)):
        #    print(f"Stopping early at iter {n_iter} due to large loss: {loss}")
    loss = compute_loss_log(y, tx, w)
    return w, loss


def compute_gradient_log(y, tx, w, reg=False, lambda_=1e-6):
    return tx.T @ (sigmoid(tx @ w) - y) / np.size(y) + 2 * lambda_ * w * reg


def compute_loss_log(y, tx, w):
    pred = sigmoid(tx @ w)
    # Ensure numerical stability by adding a small epsilon to avoid log(0)
    epsilon = 1e-10
    loss = -(y.T @ np.log(pred + epsilon) + (1 - y).T @ np.log(1 - pred + epsilon))

    # Return the mean loss
    return loss / y.shape[0]


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def compute_mse(y, tx, w):
    """Compute the mean squared error."""
    e = y - tx @ w
    return 1 / (2 * len(y)) * np.sum(e**2)


def build_poly(x, degree, include_bias=False):
    """Build polynomial, without constant term (degree 0)"""
    poly = np.copy(x)
    if include_bias:
        poly = np.c_[np.ones(x.shape), poly]
    for deg in range(1, degree):
        poly = np.c_[poly, np.power(x, deg + 1)]
    return poly
