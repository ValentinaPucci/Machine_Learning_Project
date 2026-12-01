"""
Generate metrics for classification
"""

import numpy as np
from pprint import pprint

EPS = 1e-15


def create_dict(**kwargs):
    """Create a dictionary from keyword arguments"""
    return kwargs


def pretty_print(data, indent=4):
    """Pretty print, helper function"""
    pprint(data, indent=indent, depth=3, width=80)


# htps://medium.com/@TheDataScience-ProF/understanding-the-matthews-correlation-coefficient-mcc-in-machine-learning-26e8049f8572
def calculate_mcc(tp, fp, tn, fn):
    """Caluculate Matthews Correlation Coefficient
    Args:
    tp: int, true positive
    fp: int, false positive
    tn: int, true negative
    fn: int, false negative

    Return:
    mcc: float
    """
    num = (tp * tn) - (fp * fn)
    den = np.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return num / den if den != 0 else 0


def classification_metric(y_pred, y_true):
    """
    Calculate classification metrics
    Args:
    y_pred: numpy array, predicted values
    y_true: numpy array, true values
    Return:
    dictionary: containing
        TP: int, true positive
        TN: int, true negative
        FP: int, false positive
        FN: int, false negative
        accuracy: float
        specificity: float
        precision: float
        recall: float
        f1_score: float
        mcc: float
        misc_rate: float
    """
    assert y_pred.shape == y_true.shape, "shape should match"
    y_pred = y_pred.astype(int)
    y_true = y_true.astype(int)
    y_pred = np.where(y_pred > 0, 1, 0)
    y_true = np.where(y_true > 0, 1, 0)
    # assert set(np.unique(y_pred)).issubset({0, 1}), "y_pred should only contain binary values 0 and 1"
    # assert set(np.unique(y_true)).issubset({0, 1}), "y_true should only contain binary values 0 and 1"
    TP = np.sum((y_pred == 1) & (y_true == 1))
    TN = np.sum((y_pred == 0) & (y_true == 0))
    FP = np.sum((y_pred == 1) & (y_true == 0))
    FN = np.sum((y_pred == 0) & (y_true == 1))
    accuracy = (TP + TN) / (TP + TN + FP + FN) + EPS
    specificity = TN / (TN + FP) + EPS
    precision = TP / (TP + FP) + EPS
    recall = TP / (TP + FN) + EPS
    f1_score = 2 * precision * recall / (precision + recall)
    mcc = calculate_mcc(TP, FP, TN, FN)
    misc_rate = (FP + FN) / (TP + TN + FP + FN)

    return create_dict(
        TP=int(TP),
        TN=int(TN),
        FP=int(FP),
        FN=int(FN),
        accuracy=accuracy,
        specificity=specificity,
        precision=precision,
        recall=recall,
        f1_score=f1_score,
        mcc=mcc,
        misc_rate=misc_rate,
    )
