#!/usr/bin/env python3
"""Preprocessing of the dataset"""
import numpy as np
import os.path as op
from os.path import join as pj
import json
from hashlib import md5
from utils import build_poly

from helpers import load_csv_data
from prep.imputation import impute
from augmentation import random_oversample, random_undersample
from prep.replace_values import replace_values
from prep.impute_related_values import impute_related_values
from prep.adjust_units import adjust_units

X_TRAIN_PATH = "x_train.csv"
Y_TRAIN_PATH = "y_train.csv"
X_TEST_PATH = "x_test.csv"

np.random.seed(42)
# threshold for removing features with too many missing values
thresh = 10

# feature description
feature_desc = json.load(open("./feature_descriptions.json", "r"))


def feature_description(feature):
    """Returns feature description"""
    if feature not in feature_desc:
        raise KeyError(f"{feature} not found in feature description dictionary")
    return feature_desc[feature]


def get_prefix(steps):
    return md5("".join(steps).encode()).hexdigest()[:16]


all_steps = [
    "remove_features_threshold",  # Remove features with a high percentage of missing values
    "remove_rows_threshold",  # Remove rows with missing values after feature selection
    "replace_values",  # Replace specific values in the dataset (e.g., outliers)
    "keep_columns_list",  # Retain only specified columns based on a list of important features
    "impute_related_values",  # Impute values for new columns, typically derived or transformed
    "height_weight_alcday5_adjust",  # Adjust height, weight, and alcday5 units
    "remove_collinear_features",  # Remove highly correlated (collinear) features to reduce redundancy
    "impute_missing_values_distribution",  # Impute missing values using a distribution-based approach
    "impute_missing_values_median",  # Impute missing values by filling with the median
    "impute_missing_values_placeholder",  # Impute missing values with a placeholder (e.g., specific numeric/text value)
    "reorder_categorical_features",  # Reorder categorical features to ensure consistent encoding
    "normalize_values",  # Normalize feature values to the range [0,1]
    "random_undersampling",  # Perform undersampling to balance class distribution
    "random_oversampling",  # Perform oversampling to balance class distribution
    "over+undersampling",  # Apply both oversampling and undersampling for balance
    "one_hot_encoding",  # Apply one-hot encoding to categorical features
]


def one_hot_array(array, array2=None):
    """
    One hot encoding, for two arrays
    Args:
    array: np.array
    array2: np.array, to be encoded with the same levels as array

    Returns:
    output1: array of dimensions array, levels(array)
    output2: same but with dimensions array2, levels(array)
    """
    unique = np.unique(array)
    output = np.zeros([len(array), len(unique)])

    for i, level in enumerate(unique):
        output[:, i] = array == level

    if array2 is None:
        return output

    output2 = np.zeros([len(array2), len(unique)])
    for i, level in enumerate(unique):
        output2[:, i] = array2 == level

    return np.array(output), np.array(output2)


def select_diverse_column(data, pair):
    """
    Select the column with the least unique values
    Args:
    data: np.array of shape (n_samples, n_features)
    pair: tuple of two columns to compare

    Returns:
    int: the column with the least unique values
    """
    a, b = pair
    unique_a = len(np.unique(data[:, a]))
    unique_b = len(np.unique(data[:, b]))

    return a if unique_a < unique_b else b


def select_collinear_features(data, thr=0.9):
    """
    Select collinear features
    Args:
    data: np.array of shape (n_samples, n_features)
    thr: float, threshold for correlation

    Returns:
    np.array: array of indices of collinear feall_atures
    """
    corr = np.corrcoef(data, rowvar=False)
    uniq_corr = np.triu(corr, k=1)
    cols_pair = np.argwhere(uniq_corr > thr)
    print(f"Found {len(cols_pair)} collinear features")
    return np.sort(
        np.unique(
            np.apply_along_axis(lambda p: select_diverse_column(data, p), 1, cols_pair)
        )
    )


ov_under_steps = [  # Undersample to apply ony to validate, not for training
    "keep_columns_list",  # Retain selected features
    "impute_related_values",  # Impute values for new columns
    "replace_values",  # Replace or adjust specific values
    "height_weight_alcday5_adjust",  # Adjust height, weight, and alcday5 units
    "impute_missing_values_median",  # Fill missing values with the median
    "normalize_values",  # Normalize feature values to [0,1]
    "one_hot_encoding",  # Apply one-hot encoding to categorical variables
    "over+undersampling",  # Perform undersampling to balance class distribution
]


def check_preprocessed_data_exists(X_tr_p, y_tr_p, X_te_p):
    test_ids = np.genfromtxt(
        "./data/dataset/x_test.csv", delimiter=",", skip_header=1, usecols=0
    ).astype(int)

    if not np.all(
        [
            op.exists(X_tr_p),
            op.exists(y_tr_p),
            op.exists(X_te_p),
        ]
    ):
        return False, None, None, None, test_ids

    x_train = np.genfromtxt(X_tr_p, delimiter=",", skip_header=0)
    y_train = np.genfromtxt(y_tr_p, delimiter=",", skip_header=0).astype(int)
    x_test = np.genfromtxt(X_te_p, delimiter=",", skip_header=0)

    return True, x_train, y_train, x_test, test_ids


def build_poly_for_high_cardinality(
    X_train, X_test=None, degree=3, cardinality_threshold=5
):
    high_card_mask = (
        np.apply_along_axis(lambda x: len(np.unique(x)), 0, X_train)
        > cardinality_threshold
    )
    print("poly building X_train", X_train.shape, high_card_mask.shape)
    train_cols = X_train[:, high_card_mask]
    train_poly = build_poly(train_cols, degree)
    X_train_poly = np.c_[X_train[:, ~high_card_mask], train_poly]

    if X_test is None:
        return X_train_poly

    print("poly building X_test", X_test.shape, high_card_mask.shape)
    test_cols = X_test[:, high_card_mask]
    test_poly = build_poly(test_cols, degree)

    X_test_poly = np.c_[X_test[:, ~high_card_mask], test_poly]

    return X_train_poly, X_test_poly


def single_one_hot_encode(X, cat_cardinality_tresh=55):
    """
    Decompose categorical features in one hot encoding

    We consider a feature as categorical if it has less than 55 unique values (STATE has 51)
    """
    print("One hot encoding")

    categorical_feat_mask = (
        np.apply_along_axis(lambda x: len(np.unique(x)), 0, X) < cat_cardinality_tresh
    )

    train_to_1hot = X[:, categorical_feat_mask]
    train_non_cat = X[:, ~categorical_feat_mask]

    for i in range(train_to_1hot.shape[1]):
        one_hot_train = one_hot_array(train_to_1hot[:, 0])
        train_to_1hot = np.hstack([np.delete(train_to_1hot, 0, axis=1), one_hot_train])
    X = np.hstack([train_non_cat, train_to_1hot])

    return X


def one_hot_encode(X_train, X_test, cat_cardinality_tresh=55):
    """
    Decompose categorical features in one hot encoding

    We consider a feature as categorical if it has less than 55 unique values (STATE has 51)
    """
    print("One hot encoding")

    categorical_feat_mask = (
        np.apply_along_axis(lambda x: len(np.unique(x)), 0, X_train)
        < cat_cardinality_tresh
    )

    train_to_1hot = X_train[:, categorical_feat_mask]
    test_to_1hot = X_test[:, categorical_feat_mask]

    train_non_cat = X_train[:, ~categorical_feat_mask]
    test_non_cat = X_test[:, ~categorical_feat_mask]

    for i in range(train_to_1hot.shape[1]):
        one_hot_train, one_hot_test = one_hot_array(
            train_to_1hot[:, 0], test_to_1hot[:, 0]
        )
        train_to_1hot = np.hstack([np.delete(train_to_1hot, 0, axis=1), one_hot_train])
        test_to_1hot = np.hstack([np.delete(test_to_1hot, 0, axis=1), one_hot_test])
    X_train = np.hstack([train_non_cat, train_to_1hot])
    X_test = np.hstack([test_non_cat, test_to_1hot])

    return X_train, X_test


def process_dataset(
    data_path="data/dataset/",
    steps=ov_under_steps,
    out_path="data",
    out_prefix="clean",
    store_data=True,
    return_data=True,
):
    """
    Process the dataset with the selected improvement steps
    Args:
    data_path: str, path to the dataset
    steps: np.array of str, improvement steps
    out_path: str, path to save the cleaned dataset
    out_prefix: str, prefix for the cleaned dataset

    Output:
    Saves the cleaned dataset in out_path
    """
    print(steps)

    # check if proprocessed data already exists
    step_prefix = get_prefix(steps)
    print(f"preprocessing id={step_prefix}")

    X_train_path = pj(out_path, f"{out_prefix}_{step_prefix}_{X_TRAIN_PATH}")
    y_train_path = pj(out_path, f"{out_prefix}_{step_prefix}_{Y_TRAIN_PATH}")
    X_test_path = pj(out_path, f"{out_prefix}_{step_prefix}_{X_TEST_PATH}")

    exists, X_train, y_train, X_test, test_ids = check_preprocessed_data_exists(
        X_train_path, y_train_path, X_test_path
    )
    if exists:
        print("data already generated, return early")
        return X_train, y_train, X_test, test_ids

    x_train, x_test, y_train, train_ids, test_ids, colnames = load_csv_data(data_path)
    n_obs, n_features = x_train.shape

    # Threshold: 10% of complete cases to keep feature column
    if "remove_features_threshold" in steps:
        """
        Remove columns with too many missing values (> Threshold)
        """
        print(
            "Baseline: Removing columns from test and train, threshold for missing values:{}%".format(
                thresh
            )
        )
        # missing_values = total number of missing values for each feature (column)
        missing_values = np.sum(np.isnan(x_train), axis=0)

        x_train = np.delete(
            x_train, (np.where(missing_values > thresh * n_obs / 100))[0], axis=1
        )
        x_test = np.delete(
            x_test, (np.where(missing_values > thresh * n_obs / 100))[0], axis=1
        )
        colnames = np.delete(colnames, np.where(missing_values > thresh * n_obs / 100))

    if "remove_rows_threshold" in steps:
        """
        Remove rows with missing values after selection of features to have complete cases
        """
        print("Baseline: Removing remaining rows missing data")
        # Remove the observations with missing values after selection of features
        missing_observations = np.sum(np.isnan(x_train), axis=1)
        x_train = np.delete(x_train, (np.where(missing_observations > 0))[0], axis=0)
        # Remove data also from output values
        y_train = np.delete(y_train, (np.where(missing_observations > 0))[0], axis=0)

    if "keep_columns_list" in steps:
        """
        Keep only selected columns
        """
        print("Keep only selected columns")
        cols_to_keep = np.array(
            [
                "_STATE",
                "GENHLTH",
                "PHYSHLTH",
                "MENTHLTH",
                "HLTHPLN1",
                "PERSDOC2",
                "MEDCOST",
                "CHECKUP1",
                "BPHIGH4",
                "BLOODCHO",
                "CVDSTRK3",
                "ASTHMA3",
                "CHCSCNCR",
                "CHCOCNCR",
                "CHCCOPD1",
                "HAVARTH3",
                "ADDEPEV2",
                "CHCKIDNY",
                "DIABETE3",
                "SEX",
                "MARITAL",
                "EDUCA",
                "RENTHOM1",
                "VETERAN3",
                "EMPLOY1",
                "CHILDREN",
                "INCOME2",
                "INTERNET",
                "WEIGHT2",
                "HEIGHT3",
                "QLACTLM2",
                "USEEQUIP",
                "BLIND",
                "DECIDE",
                "DIFFWALK",
                "DIFFDRES",
                "DIFFALON",
                "SMOKE100",
                "USENOW3",
                "ALCDAY5",
                "EXERANY2",
                "SEATBELT",
                "FLUSHOT6",
                "PNEUVAC3",
                "HIVTST6",
                "QSTVER",
                "_STRWT",
                "_RAWRAKE",
                "_WT2RAKE",
                "_DUALUSE",
                "_LLCPWT",
                "_RFHLTH",
                "_HCVU651",
                "_RFHYPE5",
                "_CHOLCHK",
                "_LTASTH1",
                "_CASTHM1",
                "_ASTHMS1",
                "_DRDXAR1",
                "_PRACE1",
                "_MRACE1",
                "_HISPANC",
                "_RACE",
                "_RACEG21",
                "_RACEGR3",
                "_AGEG5YR",
                "_AGE65YR",
                "_AGE80",
                "_AGE_G",
                "_BMI5",
                "_RFBMI5",
                "_CHLDCNT",
                "_SMOKER3",
                "_RFSMOK3",
                "DRNKANY5",
                "_RFBING5",
                "_RFDRHV5",
                "FTJUDA1_",
                "FRUTDA1_",
                "BEANDAY_",
                "GRENDAY_",
                "ORNGDAY_",
                "VEGEDA1_",
                "_FRTLT1",
                "_VEGLT1",
                "_FRUTSUM",
                "MAXVO2_",
                "FC60_",
                "STRFREQ_",
                "_PACAT1",
                "_PAINDX1",
                "_PA150R2",
                "_PA300R2",
                "_PA30021",
                "_PASTRNG",
                "_PAREC1",
                "_PASTAE1",
                "_LMTACT1",
                "_LMTWRK1",
                "_LMTSCL1",
                "_RFSEAT2",
                "_RFSEAT3",
                "_AIDTST3",
                # new columns manually added
                "CHOLCHK",  # cholesterol check (9 refused, 7 don't know, BLANK not asked)
                "HADHYST2",  # high blood pressure (9 refused, 7 don't know, BLANK not asked)
                "HAREHAB1",  # heart attack rehab (9 refused, 7 don't know, BLANK not asked)
                "PAMIN11_",  # physical activity minutes x week (BLANK not asked)
                "PAMIN21_",  # physical activity minutes x week (BLANK not asked)
                "PAVIG11_",  # physical activity vigorous minutes x week (BLANK not asked)
                "PAVIG21_",  # physical activity vigorous minutes x week (BLANK not asked)
                "SMOKDAY2",  # smoking days
                "PREGNANT",  # pregnant (9 refused, 7 don't know, BLANK not asked) NB: not asked if "SEX" = 1 or "AGE" > 44
                "RDUCHART",  # high cholesterol (9 refused, 7 don't know, BLANK not asked)
                "RDUCSTRK",  # stroke (9 refused, 7 don't know, BLANK not asked)
                "STREHAB1",  # stroke rehab (9 refused, 7 don't know, BLANK not asked)
                "TETANUS",  # tetanus shot (9 refused, 7 don't know, BLANK not asked)
                "TOLDHI2",  # told high colesterol (9 refused, 7 don't know, BLANK not asked)
                "TRNSGNDR",  # transgender (9 refused, 7 don't know, BLANK not asked)
                "_FLSHOT6",  # flu shot (9 refused / don't know, BLANK "AGE" < 65)
                "_MINAC11",  # moderate activity minutes (BLANK not asked)
                "_RFCHOL",  # high cholesterol (9 refused / don't know, BLANK "BLOODCHO" = 2,7,9)
                "_VEGESUM",  # vegetable sum (BLANK not asked)
                "POORHLTH",  # poor health (99 refused, 77 don't know, BLANK not asked PHYSHLTH = 88 and MENTHLTH = 88, 88 None->0)
                "MAXDRNKS",  # max drinks (99 refused, 77 don't know, BLANK not asked ALCDAY5 = 888, 777, or 999)
                "CIMEMLOS",  # memory loss (9 refused, 7 don't know, BLANK not asked AGE < 45)
            ]
        )
        # Indexes of the columns we need to keep
        idx_to_keep = list()
        for col in cols_to_keep:
            idx_to_keep.append(np.where(colnames == col)[0][0])
        # Keep only selected columns
        x_train = x_train[:, idx_to_keep]
        colnames = colnames[idx_to_keep]
        x_test = x_test[:, idx_to_keep]

    if "impute_related_values" in steps:
        """
        Impute values for new columns manually added

        "SMOKEDAY2", # BLANK if "SMOKE100" = 2, value to impute = 0
        "PREGNANT", #BLANK if "SEX" = 1 or "AGE" > 44, value to impute = 0
        "_FLSHOT6", # BLANK if "AGE" < 65, value to impute = 0
        "_RFCHOL", # BLANK if "BLOODCHO" = 2,7,9, value to impute = 0
        "POORHLTH", # BLANK not asked PHYSHLTH = 88 and MENTHLTH = 88, value to impute = 0
        "MAXDRNKS", # BLANK not asked ALCDAY5 = 888, 777, or 999, value to impute = 0
        "CIMEMLOS", # BLANK not asked AGE < 45, value to impute = 0
        """
        print("Impute values for new columns manually added")
        x_train, x_test, colnames = impute_related_values(x_train, x_test, colnames)

    if "replace_values" in steps:
        """
        Replace or adjust specific values to a value for later imputing

        """
        print("Replace or adjust specific values")
        x_train, x_test, colnames = replace_values(x_train, x_test, colnames)

    if "height_weight_alcday5_adjust" in steps:
        """
        Height, weight, alcday unit adjust
        """
        # Recast into array
        x_train = np.array(x_train, dtype=float)
        x_test = np.array(x_test, dtype=float)

        x_train, x_test, colnames = adjust_units(x_train, x_test, colnames)

    if "normalize_values" in steps:
        """
        Normalize values in 0-1 range
        """
        print("Normalize values in 0-1 range")
        x_train = (x_train - np.nanmin(x_train, axis=0)) / np.nanmax(x_train, axis=0)
        # fix division by 0
        x_train = np.nan_to_num(x_train, nan=0)
        x_test = (x_test - np.nanmin(x_test, axis=0)) / np.nanmax(x_test, axis=0)
        # fix division by 0
        x_test = np.nan_to_num(x_test, nan=0)

    # not used because we found that we don't have highly correlated features
    if "remove_collinear_features" in steps:
        """
        Remove redundant/highly correlated features
        """
        print("Remove redundant/highly correlated features")
        collinear_features = select_collinear_features(x_train)
        x_train = np.delete(x_train, collinear_features, axis=1)
        x_test = np.delete(x_test, collinear_features, axis=1)
        colnames = np.delete(colnames, collinear_features)

    # used only to calculate y_pred
    if "random_undersampling" in steps:
        """
        Random undersampling to balance class distribution
        """
        print("Random undersampling to balance class distribution")
        x_train, y_train = random_undersample(x_train, y_train, beta=0.33)

    # not used in the final method because we found out that random_undersampling is better
    if "random_oversampling" in steps:
        """
        Random oversampling to balance class distribution
        """
        print("Random oversampling to balance class distribution")
        x_train, y_train = random_oversample(x_train, y_train, beta=0.33)

    # not used in the final method because we found out that random_undersampling is better
    if "over+undersampling" in steps:
        """
        Random oversampling + undersampling to balance class distribution
        """
        print("Random oversampling + undersampling to balance class distribution")
        x_train, y_train = random_oversample(x_train, y_train, beta=0.33)
        x_train, y_train = random_undersample(x_train, y_train, beta=0.66)

    if "impute_missing_values_median" in steps:
        """
        Impute missing values with median
        """
        print("Impute missing values with median")
        x_train = impute(x_train, "median")
        x_test = impute(x_test, "median")

    if "impute_missing_values_distribution" in steps:
        """
        Impute missing values with distribution
        """
        print("Impute missing values with distribution")
        x_train = impute(x_train, "distribution")
        x_test = impute(x_test, "distribution")

    if "impute_missing_values_placeholder" in steps:
        """
        Impute missing values with a placeholder
        """
        print("Impute missing values with a placeholder")
        x_train[np.isnan(x_train)] = 1.1
        x_test[np.isnan(x_test)] = 1.1

    if "reorder_categorical_features" in steps:
        """
        Reorder categorical features based on their relative risk
        """
        print("Reorder categorical features based on their relative risk")
        x_train_1 = x_train[y_train == 1]
        categorical_cols = np.array(
            [
                "_STATE",
                "MARITAL",
                "EDUCA",
                "EMPLOY1",
                "INCOME2",
                "_PRACE1",
                "_MRACE1",
                "_RACE",
                "_RACEG21",
            ]
        )
        idx_to_sort = list()
        for col in categorical_cols:
            col_indices = np.argwhere(colnames == col).flatten()
            if len(col_indices) > 0:
                idx_to_sort.append(col_indices[0])
        for col in idx_to_sort:
            values_g, counts_g = np.unique(x_train[:, col], return_counts=True)
            values_1, counts_1 = np.unique(x_train_1[:, col], return_counts=True)
            values_to_keep_idx = np.isin(values_g, values_1)
            values_g = values_g[values_to_keep_idx]
            counts_g = counts_g[values_to_keep_idx]
            assert np.all(values_g == values_1)  # We suppose dataset are big enough'
            counts_1 = counts_1 / counts_g
            uniq_ = values_g[np.argsort(counts_1)]
            # Create a copy of column to avoid logic circles
            tmp = np.copy(x_train[:, col])
            tmp2 = np.copy(x_test[:, col])
            for el in values_g:
                tmp[x_train[:, col] == el] = values_g[uniq_ == el]
                tmp2[x_test[:, col] == el] = values_g[uniq_ == el]
            x_train[:, col] = tmp
            x_test[:, col] = tmp2

    if "one_hot_encoding" in steps:
        x_train, x_test = one_hot_encode(x_train, x_test)

    print(x_test.shape, test_ids.shape)

    if store_data:
        print("Saving preprocessed datasets")
        # Saves new_x_train and new_x_test
        np.savetxt(X_train_path, x_train, delimiter=",")
        np.savetxt(X_test_path, x_test, delimiter=",")
        np.savetxt(
            y_train_path,
            y_train.astype(int),
            delimiter=",",
        )
        np.savetxt("data/colnames_kept.csv", colnames, delimiter=",", fmt="%s")

    return x_train, y_train, x_test, test_ids


improvement5_steps = [
    "keep_columns_list",
    "impute_related_values",
    "replace_values",
    "height_weight_alcday5_adjust",
    "impute_missing_values_median",
    "normalize_values",
    # "one_hot_encoding",
]


if __name__ == "__main__":
    process_dataset(steps=improvement5_steps)
