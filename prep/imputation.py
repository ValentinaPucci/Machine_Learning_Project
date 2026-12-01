"""
Imputation strategies for missing values
"""

import numpy as np


def impute(data, imputation_strategy):
    """
    data:
        the training set contains NaN
            we can decide to set NaN to
            - constant value
            - 'mean'
            - 'mode'
            - 'distribution'
    Args:
    data: numpy array, dataset to impute
    imputation strategy: string, one of the above
    Return:
    data: numpy array
    """

    if isinstance(imputation_strategy, (int, float)):
        data = constant_imputation(data, imputation_strategy)
    elif isinstance(imputation_strategy, str):
        if imputation_strategy == "mean":
            data = mean_imputation(data)
        elif imputation_strategy == "mode":
            data = mode_imputation(data)
        elif imputation_strategy == "median":
            data = median_imputation(data)
        elif imputation_strategy == "distribution":
            data = np.apply_along_axis(impute_from_dist, axis=0, arr=data)
        else:
            print(f"cannot recognize {imputation_strategy}")
    else:
        print(f"cannot recognize {imputation_strategy}")

    return data


def constant_imputation(data, fill_value):
    """
    Args:
    data: numpy array, dataset to impute
    fill_value: int, float, value to replace NaN

    Return:
    data: numpy array
    """
    return np.nan_to_num(data, nan=fill_value)


def mean_imputation(data):
    """
    Args:
    data: numpy array, dataset to impute
    fill_value: int, float, value to replace NaN

    Return:
    data: numpy array
    """
    return np.where(np.isnan(data), np.nanmean(data, axis=0), data)


def mode(x):
    """retunrs the mode of the array x
    Args:

    x: numpy array, array to find mode

    Return:
    mode: int, float, mode of the array"""
    unique, counts = np.unique(x[~np.isnan(x)], return_counts=True)
    return unique[np.argmax(counts)]


def mode_imputation(data):
    """
    Args:
    data: numpy array, dataset to impute

    Return:
    data: numpy array
    """
    imputed_data = np.copy(data)
    if data.ndim == 1:
        return constant_imputation(data, mode(data))
    for col in range(data.shape[1]):
        col_data = data[:, col]
        col_mode = mode(col_data)
        imputed_data[:, col] = constant_imputation(col_data, col_mode)
    return imputed_data


def median_imputation(data):
    """
    Args:
    data: numpy array, dataset to impute
    Return:
    data: numpy array
    """
    return np.where(np.isnan(data), np.nanmedian(data, axis=0), data)


def impute_from_dist(array):
    """
    Returns a copy of the array, with nan filled with values from original array, sampled with
    their respective relative frequency
    Args:
    array: numpy array, array to impute

    Return:
    out: numpy array
    """
    out = np.copy(array)
    # Extract nan indexes
    nan_idx = np.isnan(array)
    # Keep only good values
    array_no_nan = array[~nan_idx]
    # Unique
    array_unique, freq = np.unique(array_no_nan, return_counts=True)
    # Extract frequency, add value at the end to fix bug
    # Extract probability
    prob = freq / array_no_nan.shape[0]
    # Define samples
    samples = np.random.choice(array_unique, p=prob, size=sum(nan_idx))
    # Substitute samples
    out[nan_idx] = samples
    return out
