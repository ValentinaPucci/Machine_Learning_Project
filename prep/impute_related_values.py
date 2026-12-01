"""
    This script imputes values for new columns manually added
"""

import numpy as np


def impute_related_values(x_train, x_test, colnames):
    """
    Impute values for new columns manually added
    Args:
        x_train: numpy array, training dataset
        x_test: numpy array, test dataset
        colnames: colnames
    Returns:
        x_train: numpy array
        x_test : numpy array
        colnames: numpy array
    "SMOKEDAY2", # BLANK if "SMOKE100" = 2, value to impute = 0
    "PREGNANT", #BLANK if "SEX" = 1 or "AGE" > 44, value to impute = 0
    "_FLSHOT6", # BLANK if "AGE" < 65, value to impute = 0
    "_RFCHOL", # BLANK if "BLOODCHO" = 2,7,9, value to impute = 0
    "POORHLTH", # BLANK not asked PHYSHLTH = 88 and MENTHLTH = 88, value to impute = 0
    "MAXDRNKS", # BLANK not asked ALCDAY5 = 888, 777, or 999, value to impute = 0
    "CIMEMLOS", # BLANK not asked AGE < 45, value to impute = 0
    """

    # BLANK if "SMOKE100" = 2, value to impute = 0
    smoke_index = np.where(colnames == "SMOKDAY2")[0][0]
    x_train[:, smoke_index] = np.where(
        np.isnan(x_train[:, smoke_index]), 0, x_train[:, smoke_index]
    )
    x_test[:, smoke_index] = np.where(
        np.isnan(x_test[:, smoke_index]), 0, x_test[:, smoke_index]
    )

    # BLANK if "SEX" = 1 or "AGE" > 44, value to impute = 0
    pregnant_index = np.where(colnames == "PREGNANT")[0][0]
    sex_index = np.where(colnames == "SEX")[0][0]
    age_index = np.where(colnames == "_AGE80")[0][0]
    x_train[:, pregnant_index] = np.where(
        (x_train[:, sex_index] == 1) | ((x_train[:, age_index] > 44)),
        0,
        x_train[:, pregnant_index],
    )
    x_test[:, pregnant_index] = np.where(
        (x_test[:, sex_index] == 1) | ((x_test[:, age_index] > 44)),
        0,
        x_test[:, pregnant_index],
    )

    # BLANK if "AGE" < 65, value to impute = 0
    flshot_index = np.where(colnames == "_FLSHOT6")[0][0]
    x_train[:, flshot_index] = np.where(
        ((x_train[:, age_index] < 65)), 0, x_train[:, flshot_index]
    )
    x_test[:, flshot_index] = np.where(
        ((x_test[:, age_index] < 65)), 0, x_test[:, flshot_index]
    )

    # BLANK if "BLOODCHO" = 2,7,9, value to impute = 0
    rfchol_index = np.where(colnames == "_RFCHOL")[0][0]
    blood_chol_index = np.where(colnames == "BLOODCHO")[0][0]
    x_train[:, rfchol_index] = np.where(
        (
            (x_train[:, blood_chol_index] == 2)
            | (x_train[:, blood_chol_index] == 7)
            | (x_train[:, blood_chol_index] == 9)
        ),
        0,
        x_train[:, rfchol_index],
    )
    x_test[:, rfchol_index] = np.where(
        (
            (x_test[:, blood_chol_index] == 2)
            | (x_test[:, blood_chol_index] == 7)
            | (x_test[:, blood_chol_index] == 9)
        ),
        0,
        x_test[:, rfchol_index],
    )

    # BLANK not asked PHYSHLTH = 88 and MENTHLTH = 88, value to impute = 0
    poor_health_index = np.where(colnames == "POORHLTH")[0][0]
    phys_health_index = np.where(colnames == "PHYSHLTH")[0][0]
    ment_health_index = np.where(colnames == "MENTHLTH")[0][0]
    x_train[:, poor_health_index] = np.where(
        ((x_train[:, phys_health_index] == 88) & (x_train[:, ment_health_index] == 88)),
        0,
        x_train[:, poor_health_index],
    )
    x_test[:, poor_health_index] = np.where(
        ((x_test[:, phys_health_index] == 88) & (x_test[:, ment_health_index] == 88)),
        0,
        x_test[:, poor_health_index],
    )

    # BLANK not asked ALCDAY5 = 888, 777, or 999, value to impute = 0
    max_drinks_index = np.where(colnames == "MAXDRNKS")[0][0]
    alcday_index = np.where(colnames == "ALCDAY5")[0][0]
    x_train[:, max_drinks_index] = np.where(
        (
            (x_train[:, alcday_index] == 888)
            | (x_train[:, alcday_index] == 777)
            | (x_train[:, alcday_index] == 999)
        ),
        0,
        x_train[:, max_drinks_index],
    )
    x_test[:, max_drinks_index] = np.where(
        (
            (x_test[:, alcday_index] == 888)
            | (x_test[:, alcday_index] == 777)
            | (x_test[:, alcday_index] == 999)
        ),
        0,
        x_test[:, max_drinks_index],
    )

    # BLANK not asked AGE < 45, value to impute = 0
    cimem_los_index = np.where(colnames == "CIMEMLOS")[0][0]
    x_train[:, cimem_los_index] = np.where(
        ((x_train[:, age_index] < 45)), 0, x_train[:, cimem_los_index]
    )
    x_test[:, cimem_los_index] = np.where(
        ((x_test[:, age_index] < 45)), 0, x_test[:, cimem_los_index]
    )

    return x_train, x_test, colnames
