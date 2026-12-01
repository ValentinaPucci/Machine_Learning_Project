"""
    This script adjusts the units of the features in the dataset.
"""

import numpy as np


def adjust_units(x_train, x_test, colnames):
    """Adjust the units of the features in the dataset.
    Args:
    X_train: numpy array, training data
    X_test: numpy array, test data
    colnames: numpy array, column names of the dataset
    Returns:
    X_train: numpy array, training data with adjusted units
    X_test: numpy array, test data with adjusted units
    colnames: numpy array, column names of the dataset"""
    print("Height unit adjust")
    index_height = np.where(colnames == "HEIGHT3")[0][0]

    # Condition to check height > 9000 and not NaN
    valid_height_condition = x_train[:, index_height] > 9000

    # Update new_x_train based on the condition
    x_train[:, index_height] = np.where(
        valid_height_condition,
        (x_train[:, index_height] - 9000) / 30.48,
        x_train[:, index_height],
    )

    # Same for test
    # Condition to check height > 9000 and not NaN
    valid_height_condition = x_test[:, index_height] > 9000

    # Update new_x_train based on the condition
    x_test[:, index_height] = np.where(
        valid_height_condition,
        (x_test[:, index_height] - 9000) / 30.48,
        x_test[:, index_height],
    )

    print("Weight unit adjust")
    index_weight = np.where(colnames == "WEIGHT2")[0][0]
    # Condition to check weight > 9000 and not NaN
    valid_weight_condition = x_train[:, index_weight] > 9000

    x_train[:, index_weight] = np.where(
        valid_weight_condition,
        (x_train[:, index_weight] - 9000) * 2.20462,
        x_train[:, index_weight],
    )

    # Same for test
    # Condition to check weight > 9000
    valid_weight_condition = x_test[:, index_weight] > 9000

    x_test[:, index_weight] = np.where(
        valid_weight_condition,
        (x_test[:, index_weight] - 9000) * 2.20462,
        x_test[:, index_weight],
    )

    print("alcday5 unit adjust")
    index_alcday5 = np.where(colnames == "ALCDAY5")[0][0]

    # normalization for days in the past month
    alcday_months = (x_train[:, index_alcday5] > 200) & (
        x_train[:, index_alcday5] < 300
    )
    x_train[:, index_alcday5] = np.where(
        alcday_months,
        (x_train[:, index_alcday5] - 200) / 30,
        x_train[:, index_alcday5],
    )

    # normalization for days per week
    alcday_day = x_train[:, index_alcday5] > 100
    x_train[:, index_alcday5] = np.where(
        alcday_day,
        (x_train[:, index_alcday5] - 100) / 7,
        x_train[:, index_alcday5],
    )

    # Same for test
    alcday_months = (x_test[:, index_alcday5] > 200) & (x_test[:, index_alcday5] < 300)
    x_test[:, index_alcday5] = np.where(
        alcday_months,
        (x_test[:, index_alcday5] - 200) / 30,
        x_test[:, index_alcday5],
    )

    # Same for test
    alcday_day = x_test[:, index_alcday5] > 100
    x_test[:, index_alcday5] = np.where(
        alcday_day,
        (x_test[:, index_alcday5] - 100) / 7,
        x_test[:, index_alcday5],
    )
    return x_train, x_test, colnames
