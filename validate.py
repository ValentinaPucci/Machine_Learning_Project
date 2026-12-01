#!/usr/bin/env python
"""
Validate models
"""
import sys
import os
import time
import traceback
import numpy as np
from itertools import product
import json

from models.knn import KNN
from models.log_knn_hybrid import Logistic_KNN

from models.log_log import Logistic_log
from models.logistic import Logistic
from models.ridge import Ridge
from models.model import Model
from augmentation import (
    calc_freqs,
    resample,
    Resample,
    ResampleNone,
    RandomOversample,
    RandomOverUnderSample,
    RandomUndersample,
)
from metrics import classification_metric
from utils import build_poly
from preprocessing import (
    one_hot_array,
    single_one_hot_encode,
    build_poly_for_high_cardinality,
)

np.random.seed(42)

n_poly = 3


def get_attr(obj, attr):
    return getattr(obj, attr)


vget_attr = np.vectorize(get_attr)


class Result:
    def __init__(self, model, train_losses, test_losses, y_pred, y_true):
        if len(train_losses) == 0 or len(test_losses) == 0:
            raise RuntimeError("empty train or test loss")

        self.model_name = str(model)
        self.train_losses = train_losses
        self.test_losses = test_losses
        self.y_pred = y_pred
        self.y_true = y_true

        self._metrics = classification_metric(y_pred, y_true)

    def metrics(self):
        return {
            "train_loss": self.train_losses[-1],
            "test_loss": self.test_losses[-1],
            "accuracy": self._metrics.get("accuracy"),
            "specificity": self._metrics.get("specificity"),
            "precision": self._metrics.get("precision"),
            "recall": self._metrics.get("recall"),
            "f1_score": self._metrics.get("f1_score"),
            "mcc": self._metrics.get("mcc"),
            "misc_rate": self._metrics.get("misc_rate"),
        }


class ModelEval:
    def __init__(self, m: Model, results=[Result]):
        # print(f"calculating metrics over {len(results)} iteration")
        self.model_name = str(m)
        self._calculate_results(results)

    def _calculate_results(self, rs):
        self.train_loss = np.mean(np.array([x.metrics()["train_loss"] for x in rs]))
        self.test_loss = np.mean(np.array([x.metrics()["test_loss"] for x in rs]))
        self.accuracy = np.mean(np.array([x.metrics()["accuracy"] for x in rs]))
        self.specificity = np.mean(np.array([x.metrics()["specificity"] for x in rs]))
        self.precision = np.mean(np.array([x.metrics()["precision"] for x in rs]))
        self.recall = np.mean(np.array([x.metrics()["recall"] for x in rs]))
        self.f1_score = np.mean(np.array([x.metrics()["f1_score"] for x in rs]))
        self.mcc = np.mean(np.array([x.metrics()["mcc"] for x in rs]))
        self.misc_rate = np.mean(np.array([x.metrics()["misc_rate"] for x in rs]))

    def json(self):
        return {
            "train_loss": self.train_loss,
            "test_loss": self.test_loss,
            "model_name": self.model_name,
            "accuracy": self.accuracy,
            "specificity": self.specificity,
            "precision": self.precision,
            "recall": self.recall,
            "f1_score": self.f1_score,
            "MCC": self.mcc,
            "misclass_rate": self.misc_rate,
        }

    def __str__(self):
        return f"""{self.model_name}
  Train Loss      {self.train_loss:.5f}
  Test Loss       {self.test_loss:.5f}
  Accuracy:       {self.accuracy:.5f}
  Specificity:    {self.specificity:.5f}
  Precision:      {self.precision:.5f}
  Recall:         {self.recall:.5f}
  F1 score:       {self.f1_score:.5f}
  MCC:            {self.mcc:.5f}
  Misclass/rate:  {self.misc_rate:.5f}
"""


def log_fold_result(m: Model, y_pred, X_test, y_test, confidence_threshold=0.85):
    """
    Log relevant metrics during fold processing for monitoring the cross validation

    Args:
    m: Model, model under evaluation
    y_pred: np.array, predicted value
    X_test: np.array, test data
    y_test: np.array, test labels
    confidence_threshold: scalar, confidence threshold for prediction
    """
    if os.getenv("VERBOSE") is None:
        return
    print()
    print("prediction done")
    print("y_pred", calc_freqs(y_pred))
    print("y_test", calc_freqs(y_test))

    proba = m.predict_proba(X_test).reshape(1, -1)
    confidence = np.max(proba, axis=1)
    high_conf_errs = y_pred[(confidence > confidence_threshold) & (y_pred != y_test)]
    print()
    print("high confidence errors", calc_freqs(high_conf_errs))
    print()
    print()


def process_fold(n_fold, n_folds, m: Model, X_train, y_train, X_test, y_test):
    """
    Process an entire fold by training and testing the mode and collecting relevating fold metrics

    Args:
    m: Model
    X_train: np.array
    y_train: np.array
    X_test: np.array
    y_test: np.array

    Returns:
    Result class
    """
    print(
        f"({n_fold}/{n_folds}) eval model on train({X_train.shape},{y_train.shape}) and test ({X_test.shape},{y_test.shape})"
    )
    # losses = m.fit(X_train, y_train.copy(), X_test, y_test.copy())
    train_loss, test_loss = m.fit(
        X_train,
        y_train.copy(),
        X_test=X_test,
        y_test=y_test.copy(),
        eval_interval=200,
    )

    # X_test, y_test, _ = resample(X_test, y_test, 1)
    y_pred = m.predict(X_test)
    log_fold_result(m, y_pred, X_test, y_test, confidence_threshold=0.85)
    # m.dump()

    return Result(
        m, train_losses=train_loss, test_losses=test_loss, y_pred=y_pred, y_true=y_test
    )


def avg_resampling_info(resamp_infos):
    """
    Compute resampling metrics across all folds

    Args:
    resamp_infos: list
    Return:
    dict
    """
    n_folds = len(resamp_infos)
    avg_original_samples = (
        sum(info["original_shape"][0] for info in resamp_infos) / n_folds
    )
    avg_resampled_samples = (
        sum(info["resampled_shape"][0] for info in resamp_infos) / n_folds
    )

    n_features = resamp_infos[0]["original_shape"][1]
    n_resampled_features = resamp_infos[0]["resampled_shape"][1]

    return {
        "avg_original_shape": (avg_original_samples, n_features),
        "avg_resampled_shape": (avg_resampled_samples, n_resampled_features),
        "avg_resampling_ratio": (
            avg_resampled_samples / avg_original_samples
            if avg_original_samples > 0
            else 1.0
        ),
    }


def eval_model(m: Model, X, y, split_idxs, resampling_method: Resample):
    """
    Evaluate a model on the entire dataset

    Args:
    m: Model, model under evaluation
    X: np.array, entire data set
    y: np.array, entire label for the data set
    split_idxs: list, index representing how fold data should be selected
    resampling_method: Resample, resample strategy to use

    Returns:
    ModelEval: tuple(ModelEval, dict)
    """
    model_res = []
    resampling_infos = []

    for i, split in enumerate(split_idxs):
        X_train, y_train = X[split[0]], y[split[0]].copy()
        X_test, y_test = X[split[1]], y[split[1]].copy()

        X_resampled, y_resampled, info = resampling_method.resample(X_train, y_train)
        o_shape = X_train.shape
        r_shape = X_resampled.shape

        res = process_fold(
            i, len(split_idxs), m, X_resampled, y_resampled, X_test, y_test
        )
        model_res.append(res)
        resampling_infos.append(
            {**info, "original_shape": o_shape, "resampled_shape": r_shape}
        )

    resampling = {
        "per_fold": resampling_infos,
        "average": avg_resampling_info(resampling_infos),
    }
    print(f"\nmodel evaluation for {m} done\n")

    return ModelEval(m, model_res), resampling


def prepare_ratio(n_samples, ratio=0.8):
    indices = np.arange(n_samples)
    np.random.shuffle(indices)

    split = int(ratio * n_samples)

    # a single partition
    return np.array(
        [
            indices[:split],
            indices[split:],
        ]
    )


def prepare_kfold(n_samples, k=5):
    indices = np.arange(n_samples)
    np.random.shuffle(indices)

    folds = np.array_split(indices, k)

    train_test_idxs = []
    for i in range(k):
        test_indices = folds[i]
        train_indices = np.where(np.isin(indices, test_indices, invert=True))[0]
        train_test_idxs.append((train_indices, test_indices))

    return train_test_idxs


def partition_dataset(X, y, strategy=("k-fold", 3)):
    """
    Split data set in partition for x-validation
    """

    n_sample = len(X)
    s, *param = strategy
    if s == "k-fold":
        return prepare_kfold(n_sample, k=param[0])
    raise ValueError(f"strategy={s} is unsuppoted")


# https://scikit-learn.org/stable/modules/cross_validation.html
def cross_validation(models: [Model], X, y, strategy):
    split_idxs = partition_dataset(X, y, strategy)

    results = []
    for m in models:
        model_res, _ = eval_model(m, X, y, split_idxs)
        results.append(model_res)

    return results


def validate_models(models, X, y, strategies=[("k-fold", 3)]):
    results = {}
    for strategy in strategies:
        strat_name = strategy[0]
        s_res = cross_validation(models, X, y, strategy)
        # for res in s_res:
        # print(res)
        results[strat_name] = list(map(lambda x: x.json(), s_res))

    return results


def validate_model(
    model_constructor, X, y, params, strategy, resampling_method=ResampleNone()
):
    """
    Args:
    model_constructor: Model
    X: np.array
    y: np.array
    params: dict
    strategy: tuple
    resampling_method: Resample

    returns:
    ModelEval: tuple(ModelEval, dict)
    """
    split_idxs = partition_dataset(X, y, strategy)

    m = model_constructor(**params)
    # print(m, params)
    return eval_model(m, X, y, split_idxs, resampling_method)


def validate_models_grid(
    models,
    param_grids,
    X,
    y,
    strategies=[("k-fold", 5)],
    resampling_methods: [Resample] = [ResampleNone()],
):
    """
    Args:
    models: dict
    param_grids: dict
    X: np.array
    y: np.array
    strategies: list
    resampling_methods: list

    Returns:
    results: dict

    """
    results = {
        "_data": {
            "X_shape": X.shape,
            "resampling_methods": [rm.name() for rm in resampling_methods],
        },
    }

    for resampling_method in resampling_methods:
        rm_str = resampling_method.name()
        results[rm_str] = {}
        print()
        print(f"evaluating with resampling method = {rm_str}")
        print()
        for strategy in strategies:
            strat_name = strategy[0]
            strat_results = {}
            for model_name, model in models.items():
                model_results = []
                param_grid = param_grids[model_name]
                param_names = list(param_grid.keys())
                param_values = list(param_grid.values())

                for params in product(*param_values):
                    param_dict = dict(zip(param_names, params))
                    try:
                        metrics, resampling_info = validate_model(
                            model, X, y, param_dict, strategy, resampling_method
                        )
                        model_results.append(
                            {
                                **param_dict,
                                "metrics": metrics.json(),
                                "resampling_info": resampling_info,
                            }
                        )
                        # print(metrics)
                    except Exception:
                        print(f"model {model} crashed")
                        print(traceback.format_exc())

                strat_results[model_name] = model_results

        results[rm_str][strat_name] = strat_results

    return results


def fun_validate(X_path, y_path, n_iter=300, onehot=True):
    """
    Main function to validate models
    Args:
    X_path: str
    y_path: str
    n_iter: int

    Returns:
    None
    """
    # models = [
    #  KNNLogisticHybrid(k=3, thresh=0.6, gamma=0.0001, n_iter=n_iter),
    #  KNN(k=3),
    #  Logistic(n_iter, 300, 100, 0.05, True, 0.0001),
    #  Logistic(n_iter, 300, 100, 0.05, True, 0.0001),
    #  Logistic(n_iter, 300, 200, 0.01, True, 0.0001),
    #  Logistic_KNN(n_iter, 300, 100, 0.05, True, 0.0001),
    # ]

    print("loading data")
    X = np.genfromtxt(X_path, delimiter=",", skip_header=0)
    y = np.genfromtxt(y_path, delimiter=",", skip_header=0).astype(int)
    if onehot:
        X = single_one_hot_encode(X, cat_cardinality_tresh=55)

    assert X.shape[0] == y.shape[0]

    X = build_poly_for_high_cardinality(X, degree=3, cardinality_threshold=5)

    model_constructors = {
        # "KNN": KNN,
        # "Ridge": Ridge,
        "Logistic": Logistic,
        # "LogLog": Logistic_log
        # "LogisticRegression": LogisticRegression,
        # "KNNLogistic": KNNLogisticHybrid,
        # "LogisticKNN": Logistic_KNN,
    }

    param_grids = {
        # "KNN": {
        #    "k": [1, 3, 5],
        #    "weighting_function": ["inverse_distance"],
        # },
        # "KNNLogistic": {
        #    "k": [1, 7],
        #    "weighting_function": ["uniform", "gaussian", "inverse_distance"],
        #    "n_iter": [n_iter],
        #    "batch_size": [batch_size],
        #    "n_batches": [n_batches],
        #    "gamma": [0.001],
        #    "lambda_": [0.001, 0.1, 10],
        #    "reg": [reg],
        # },
        # "LogisticKNN": {
        #    "k": [1, 2, 3],
        #    "weighting_function": ["inverse_distance"],
        #    "n_iter": [n_iter],
        #    "batch_size": [200],
        #    "n_batches": [2000],
        #    "gamma": [0.01],
        #    "lambda_": [0.0001],
        #    "reg": [reg],
        # },
        "Logistic": {
            "n_iter": [1500],
            "n_batches": [200],
            "batch_size": [50],
            "gamma": [0.01],
            "lambda_": [1e-6],
            "threshold": [
                0.35,
                0.4,
                0.41071429,
                0.42142857,
                0.43214286,
                0.44285714,
                0.45357143,
                0.46428571,
                0.475,
                0.48571429,
                0.49642857,
                0.50714286,
                0.51785714,
                0.534,
                0.55,
                0.6,
            ],  # [0.4447],  # np.linspace(0.43,0.48,5)
        },
        # "LogLog": {
        #     "n_iter": [1000],
        #     "n_batches": [150, 200, 250],
        #     "batch_size": [20, 50, 100],
        #     "gamma": [0.01, 0.02, 0.05],
        #     "lambda_": [0.0001, 0.005, 0.001],
        # },
        # "LogisticRegression": {
        #     "n_iter": [n_iter],
        #     "batch_size": [200],
        #     "n_batches": [2000],
        #     "gamma": [0.01],
        #     "lambda_": [0.0001],
        #     "reg": [reg],
        # },
    }

    resampling_methods = [
        # "tomek-links",
        # "none",
        # ResampleNone(),
        # RandomOversample(0.33),
        RandomUndersample(0.33),
        # RandomOversample(0.25),
        # RandomOversample(0.15),
        # RandomUndersample(0.25),
        # RandomUndersample(0.15),
    ]

    results = validate_models_grid(
        model_constructors,
        param_grids,
        X,
        y,
        resampling_methods=resampling_methods,
    )

    if os.getenv("SKIP_SAVE") is not None:
        return
    fname = f"results-{str(int(time.time()))}.json"
    json.dump(results, open(fname, "w"))

    # print()
    # print(fname)
    # print()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: ./validate.py path/to/X.csv path/to/y.csv")
        exit(1)

    n_iter = int(os.environ.get("N_ITER", 300))

    # models = [
    #  KNNLogisticHybrid(k=3, thresh=0.6, gamma=0.0001, n_iter=n_iter),
    #  KNN(k=3),
    #  Logistic(n_iter, 300, 100, 0.05, True, 0.0001),
    #  Logistic(n_iter, 300, 100, 0.05, True, 0.0001),
    #  Logistic(n_iter, 300, 200, 0.01, True, 0.0001),
    #  Logistic_KNN(n_iter, 300, 100, 0.05, True, 0.0001),
    # ]

    X_path, y_path = sys.argv[1], sys.argv[2]
    fun_validate(X_path, y_path, n_iter)
