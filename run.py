#!/usr/bin/env python3
"""
MAIN FILE OF THE PROCESS; We can manage most of preprocessing steps from here, as well
as call cross validation and do the predictions
"""
# Import required modules for dataset processing and validation
from preprocessing import process_dataset  # Custom function for preprocessing dataset
from predict import predict, logistic
from preprocessing import one_hot_encode
from augmentation import resample

# Define all possible preprocessing steps as a list of strings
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

clean = [
    "keep_columns_list",  # Retain selected features
    "impute_related_values",  # Impute values for new columns
    "replace_values",  # Replace or adjust specific values
    "height_weight_alcday5_adjust",  # Adjust height, weight, and alcday5 units
    "impute_missing_values_median",  # Fill missing values with the median
    "normalize_values",  # Normalize feature values to [0,1]
]


if __name__ == "__main__":
    # Process the dataset with the selected improvement steps (improvement5_steps)
    out_path = "data"
    prefix = "clean"

    X_train, y_train, X_test, test_ids = process_dataset(
        steps=clean,
        out_path=out_path,
        out_prefix=prefix,
        return_data=True,
        store_data=True,
    )
    print("Before one hot encoding")
    print(X_train.shape, y_train.shape, X_test.shape)
    X_train, X_test = one_hot_encode(X_train, X_test)
    print("After one hot encoding")
    print(X_train.shape, y_train.shape, X_test.shape)
    print("Before resampling")
    print(X_train.shape, y_train.shape, X_test.shape)
    X_train, y_train, _ = resample(
        X_train, y_train, beta=0.33, strategy="random-undersample"
    )  # random-undersample, random-oversample
    print(X_train.shape, y_train.shape, X_test.shape)
    print("After resampling")
    print(X_test.shape, test_ids.shape)

    assert X_train.shape[0] == y_train.shape[0], f"{X_train.shape} != {y_train.shape}"
    assert X_train.shape[1] == X_test.shape[1], f"{X_train.shape} != {X_test.shape}"
    assert X_test.shape[0] == test_ids.shape[0], f"{X_test.shape} != {test_ids.shape}"
    # oversample
    # model = logistic(threshold=0.4447)
    # undersample
    model = logistic(threshold=0.4517)
    predict(X_train, y_train, X_test, test_ids, model)
