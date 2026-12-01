"""
Implementation of the functions required for the project.
Functions implemented:
- Mean Squared Error (MSE) Gradient Descent (GD)
- Mean Squared Error (MSE) Stochastic Gradient Descent (SGD)
- Least Squares
- Ridge Regression
- Logistic Regression
- Regularized Logistic Regression

"""

import numpy as np


def mean_squared_error_gd(y, tx, initial_w, max_iters, gamma):
    """The Gradient Descent (GD) algorithm.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        initial_w: numpy array of shape=(D, ). The initial guess (or the initialization) for the model parameters
        max_iters: a scalar denoting the total number of iterations of SGD
        gamma: a scalar denoting the stepsize

    Returns:
        w: np array of shape (D,) , last weight learned by the model
        loss: scalar, loss of last iteration

    """

    w = initial_w

    # Calculate the initial loss
    loss = compute_loss_mse(y, tx, w)
    # Sanity chek: If max_iters is 0 or negative, return the initial weights and loss
    if max_iters <= 0:
        print(
            "Max iterations is 0 or negative, returning initial weights and loss as None."
        )
        return w, loss  # Return the initial loss if no iterations are done
    # Iterate over the number of iterations
    for n_iter in range(max_iters):
        gradient = compute_gradient_mse(y, tx, w)  # Calculate gradient
        w = w - gamma * gradient  # Update weights
        loss = compute_loss_mse(y, tx, w)  # Compute new loss after updating weights

        print(
            "GD iter. {bi}/{ti}: loss={l}, w0={w0}, w1={w1}".format(
                bi=n_iter + 1, ti=max_iters, l=loss, w0=w[0], w1=w[1]
            )
        )

    return w, loss


def mean_squared_error_sgd(y, tx, initial_w, max_iters, gamma):
    """The Stochastic Gradient Descent algorithm (SGD).

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        initial_w: numpy array of shape=(D, ). The initial guess (or the initialization) for the model parameters
        batch_size: a scalar denoting the number of data points in a mini-batch used for computing the stochastic gradient
        max_iters: a scalar denoting the total number of iterations of SGD
        gamma: a scalar denoting the stepsize

    Returns:
        w: np array of shape (D,) last weight learned by the model
        loss: scalar, loss of last iteration
    """

    assert not np.isnan(tx).any(), "tx contains NaN values"
    assert not np.isnan(y).any(), "y contains NaN values"

    # Initialise values
    w = initial_w
    # Iterate over the number of iterations
    for n_iter in range(max_iters):
        for minibatch_y, minibatch_tx in batch_iter(
            y, tx, batch_size=1, num_batches=1, shuffle=True
        ):

            # Compute gradient
            g = compute_gradient_mse(minibatch_y, minibatch_tx, w)
            print(f"Gradient: {g}")

            # Compute new w
            w = w - gamma * g
            print(f"w: {w}")

            # Compute loss
            loss = compute_loss_mse(minibatch_y, minibatch_tx, w)
            print(f"Loss: {loss}")

            if np.isnan(loss):
                print(f"Stopping early at iter {n_iter} due to large loss: {loss}")
                return w, loss

        print(f"SGD iter. {n_iter}/{max_iters - 1}: loss={loss:.4f}")

    return w, loss


def least_squares(y, tx):
    """Least squares Algorithm.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)

    Returns:
        w: numpy array of shape (D,) containing optimal s according to least squares method
        loss: scalar representing error of algorithm
    """
    # Find least squares according to QR algorithm
    # QR decomposition of original input matrix
    # Q will be orthonormal
    # R will be upper triangular
    Q, R = np.linalg.qr(tx)

    try:
        # Solve the resulting system R * w = Q.T @ y
        w = np.linalg.solve(R, Q.T @ y)
    except np.linalg.LinAlgError:
        # If R is singular, use the pseudo-inverse
        w = np.linalg.pinv(R) @ (Q.T @ y)

    # Compute the loss (mean squared error)
    loss = compute_loss_mse(y, tx, w)

    return w, loss


def ridge_regression(y, tx, lambda_=1e-6):
    """Ridge regression.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        lambda_ : scalar, regularizing parameter by which eigenvalues will be lifted
    Returns:
        w: numpy array of shape (D,) optimal weight according ridge regression
        loss: scalar, loss value
    """
    # Ridge regression according to formula presented in slides, direct method
    n_samples, n_features = tx.shape
    w = np.linalg.solve(
        tx.T @ tx + ((2 * n_samples) * lambda_) * np.identity(n_features),
        tx.T @ y,
    )

    # print(f"w: {w}")
    loss = 1 / (2 * y.shape[0]) * np.sum(np.power(y - tx @ w, 2), axis=0)

    return w, loss


def logistic_regression(y, tx, initial_w, max_iters, gamma):
    """Logistic regression algorithm.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        initial_w : numpy array of shape (D,)
        max_iters: scalar
        gamma: scalar, step size

        Returns:
        w: numpy array of shape (D,) optimal weight corresponding to logistic regression
        loss: scalar, loss value
    """
    assert y.shape[0] == tx.shape[0]
    assert tx.shape[1] == initial_w.shape[0]

    w = initial_w

    if max_iters <= 0:
        print(
            "Max iterations is 0 or negative, returning initial weights and loss as None."
        )
        loss = compute_loss_log(y, tx, w)  # Compute initial loss
        return w, loss  # Return initial weights and loss

    for n_iter in range(max_iters):

        gradient = compute_gradient_log(y, tx, w)
        w -= gamma * gradient  # Update weights
        loss = compute_loss_log(y, tx, w)  # Calculate loss

        print(
            "LR iter. {bi}/{ti}: loss={l}, w0={w0}, w1={w1}".format(
                bi=n_iter + 1, ti=max_iters, l=loss, w0=w[0], w1=w[1]
            )
        )

    return w, loss


def reg_logistic_regression(y, tx, lambda_, initial_w, max_iters, gamma):
    """
    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        lambda_: scalar
        initial_w : numpy array of shape (D,)
        max_iters: scalar
        gamma: scalar, step size

        Returns:
        w: numpy array of shape (D,) optimal weight according ridge regression
        loss: scalar, loss value
    """

    w = initial_w
    loss = compute_loss_log(y, tx, w)

    if max_iters <= 0:
        print("Max iterations is 0 or negative, returning initial weights and loss.")
        return w, loss  # Return initial weights and None for loss

    for n_iter in range(max_iters):

        # Compute the gradient with regularization
        gradient = compute_gradient_log_reg(y, tx, w, lambda_)
        # Update w by gradient
        w = w - gamma * gradient

        loss = compute_loss_log(y, tx, w)

        # Debug: Check for unusual behavior in loss
        if np.isnan(loss) or np.isinf(loss):
            print(f"Iteration {n_iter}: Loss is nan or inf! Exiting.")
            break

        # Print information for each iteration
        print(
            f"LR iter. {n_iter}/{max_iters - 1}: loss={loss:.4f}, w0={w[0]:.4f}, w1={w[1]:.4f}"
        )

    return w, loss


# ----------------------------- helpers ----------------------------------------


def batch_iter(y, tx, batch_size=1, num_batches=1, shuffle=True):
    """
    Generate a minibatch iterator for a dataset.
    Takes as input two iterables (here the output desired values 'y' and the input data 'tx')
    Outputs an iterator which gives mini-batches of `batch_size` matching elements from `y` and `tx`.
    Data can be randomly shuffled to avoid ordering in the original data messing with the randomness of the minibatches.

    Example:

     Number of batches = 9

     Batch size = 7                              Remainder = 3
     v     v                                         v v
    |-------|-------|-------|-------|-------|-------|---|
        0       7       14      21      28      35   max batches = 6

    If shuffle is False, the returned batches are the ones started from the indexes:
    0, 7, 14, 21, 28, 35, 0, 7, 14

    If shuffle is True, the returned batches start in:
    7, 28, 14, 35, 14, 0, 21, 28, 7

    To prevent the remainder datapoints from ever being taken into account, each of the shuffled indexes is added a random amount
    8, 28, 16, 38, 14, 0, 22, 28, 9

    This way batches might overlap, but the returned batches are slightly more representative.

    Disclaimer: To keep this function simple, individual datapoints are not shuffled. For a more random result consider using a batch_size of 1.

    Example of use :
    for minibatch_y, minibatch_tx in batch_iter(y, tx, 32):
        <DO-SOMETHING>
    """
    data_size = len(y)  # NUmber of data points.
    batch_size = min(data_size, batch_size)  # Limit the possible size of the batch.
    max_batches = int(
        data_size / batch_size
    )  # The maximum amount of non-overlapping batches that can be extracted from the data.
    remainder = (
        data_size - max_batches * batch_size
    )  # Points that would be excluded if no overlap is allowed.

    if shuffle:
        # Generate an array of indexes indicating the start of each batch
        idxs = np.random.randint(max_batches, size=num_batches) * batch_size
        if remainder != 0:
            # Add an random offset to the start of each batch to eventually consider the remainder points
            idxs += np.random.randint(remainder + 1, size=num_batches)
    else:
        # If no shuffle is done, the array of indexes is circular.
        idxs = np.array([i % max_batches for i in range(num_batches)]) * batch_size

    for start in idxs:
        start_index = start  # The first data point of the batch
        end_index = (
            start_index + batch_size
        )  # The first data point of the following batch
        yield y[start_index:end_index], tx[start_index:end_index]


def compute_loss_mse(y, tx, w):
    """Calculate the loss for MSE.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        w: numpy array of shape=(D,). The vector of model parameters.

    Returns:
        the value of the loss (a scalar), corresponding to the input parameters w.
    """

    e = y - tx.dot(w)  # Calculate the error
    return 1 / 2 * np.mean(e**2)  # Return the mean squared error


def compute_gradient_mse(y, tx, w):
    """Computes the gradient at w for MSE.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        w: numpy array of shape=(D, ). The vector of model parameters.

    Returns:
        An numpy array of shape (D, ) (same shape as w), containing the gradient of the loss at w.
    """
    e = y - tx.dot(w)  # Calculate the error
    return -tx.T.dot(e) / len(y)  # Return the gradient


# CHECKED
def sigmoid(x):
    """Logistic function
    Args:
        x: numpy array
    Returns:
        s: logistic function of x
    """
    return 1 / (1 + np.exp(np.clip(-x, -709, 709)))  # Clipping to avoid overflow


def compute_gradient_log(y, tx, w):
    """Computes the gradient at w for logistic regression.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        w: numpy array of shape=(D, ). The vector of model parameters.

    Returns:
        An numpy array of shape (D, ) (same shape as w), containing the gradient of the loss at w.
    """
    pred = sigmoid(tx @ w)  # Predicted probabilities
    error = pred - y  # Error between predicted and true labels
    gradient = ((tx.T) @ error) / len(y)  # Average gradient
    return gradient


def compute_loss_log(y, tx, w):
    """Calculate the loss of logistic regression without the penalty term.

    Args:
        y: numpy array of shape=(N, )
        tx: numpy array of shape=(N,D)
        w: numpy array of shape=(D,). The vector of model parameters.

    Returns:
        The value of the loss (a scalar), corresponding to the input parameters w.
    """
    assert y.shape[0] == tx.shape[0]
    assert tx.shape[1] == w.shape[0]

    pred = sigmoid(tx @ w)
    # Evaluate logistic loss, without regularization term
    loss = -np.mean(y * np.log(pred) + (1 - y) * np.log(1 - pred))
    return loss


def compute_gradient_log_reg(y, tx, w, lambda_):
    """
    Compute the gradient of the logistic loss with L2 regularization.

    Args:
        y: numpy array of shape (N,) with the true labels.
        tx: numpy array of shape (N, D) with the feature vectors.
        w: numpy array of shape (D,) with the current weights.
        lambda_: scalar for regularization strength.

    Returns:
        gradient: numpy array of shape (D,) representing the gradient.
    """
    # Number of samples
    N = y.shape[0]

    # Compute predicted probabilities
    pred_probs = sigmoid(tx.dot(w))

    # Compute the errors
    error = pred_probs - y

    # Compute the gradient (without regularization)
    gradient = (1 / N) * (tx.T.dot(error))

    # Add L2 regularization term
    gradient += 2 * lambda_ * w

    return gradient
