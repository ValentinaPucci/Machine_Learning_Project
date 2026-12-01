#!/usr/bin/env python3
"""Predicts the labels of the test dataset using the best model found in cross validation."""
import numpy as np
from os.path import join as pj
import time
from models.model import Model
from models.logistic import Logistic
from models.log_log import Logistic_log
from preprocessing import (
    process_dataset,
    improvement5_steps,
    build_poly_for_high_cardinality,
)  # Custom function for preprocessing dataset

X_TRAIN_PATH = "x_train.csv"
Y_TRAIN_PATH = "y_train.csv"
X_TEST_PATH = "x_test.csv"


def logistic(threshold=0.4447):
    """Logistic regression model"""
    return Logistic(
        n_iter=1_500,
        n_batches=200,
        batch_size=50,
        lambda_=0.000001,
        gamma=0.01,
        threshold=threshold,
    )


def log_log():
    """Logistic regression model, repeated on the training data that the model is not confident about"""
    return Logistic_log(
        n_iter=1_000,
        n_batches=300,
        batch_size=200,
        reg=True,
        lambda_=0.0001,
        gamma=0.01,
    )


def predict(X_train, y_train, X_test, test_ids, model: Model):
    """Predict the labels of test dataset using the model
    Args:
        X_train: numpy array, training dataset
        y_train: numpy array, training labels
        X_test: numpy array, test dataset
        test_ids: numpy array, test dataset ids
        model: Model, model to predict the labels
    Return:
        y_pred_name: str, name of the file containing the predicted labels
    Saves:
        Predictions with paired ID"""

    X_train, X_test = build_poly_for_high_cardinality(
        X_train, X_test, degree=3, cardinality_threshold=5
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("y_pred values:", np.unique(predictions))
    prediction_filename = f"pred-{str(int(time.time()))}.csv"
    print("saving prediction to", prediction_filename)

    data = np.c_[test_ids, predictions.astype(int)]
    np.savetxt(
        prediction_filename,
        data,
        delimiter=",",
        header="Id,Prediction",
        fmt="%d,%d",
        comments="",
    )

    return prediction_filename


if __name__ == "__main__":
    out_path = "data"
    prefix = "clean_"
    process_dataset(steps=improvement5_steps, out_prefix="test-predict")

    m1 = logistic()
    m2 = log_log()

    print("loading train data")
    X_train = np.genfromtxt(
        pj(out_path, prefix + X_TRAIN_PATH), delimiter=",", skip_header=0
    )
    y_train = np.genfromtxt(
        pj(out_path, prefix + Y_TRAIN_PATH), delimiter=",", skip_header=0
    ).astype(int)
    assert X_train.shape[0] == y_train.shape[0]

    print("loading test data")
    X_test = np.genfromtxt(
        pj(out_path, prefix + X_TEST_PATH), delimiter=",", skip_header=0
    )
    assert X_train.shape[1] == X_test.shape[1]

    test_ids = np.genfromtxt(
        "./data/dataset/x_test.csv", delimiter=",", skip_header=1, usecols=0
    )
    print(X_test.shape, test_ids.shape)

    m1_y_pred = predict(X_train, y_train, X_test, test_ids, m1)
    m2_y_pred = predict(X_train, y_train, X_test, test_ids, m2)

    print(m1_y_pred)
    print(m2_y_pred)
