[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/MqChnODK)

# Coronary Heart Disease Risk Prediction Using Machine Learning

This project applies machine learning to predict coronary heart disease (CHD) risk, utilizing data from the Behavioral Risk Factor Surveillance System (BRFSS). With a focus on logistic regression enhanced by stochastic gradient descent and ridge regularization, this model aims to support early detection and prevention efforts for CHD.

## Table of Contents

- [Overview](#overview)
- [Usage](#usage)
- [Repo Structure](#project-structure)

## Overview

Cardiovascular diseases, particularly coronary heart disease, are a leading cause of mortality globally. This project builds and evaluates a machine learning model to predict CHD risk based on behavioral and demographic data. The logistic regression model is optimized using techniques such as:
- **Data Preprocessing**: Handling missing values, feature engineering, and encoding.
- **Dataset Balancing**: Addressing class imbalance through resampling techniques.
- **Model Tuning**: Stochastic gradient descent and ridge regularization to improve prediction accuracy. Choice of best threshold.

## Usage:

Run the following to predict
> python3 run.py

To select the preprocessing steps to be made, create a list and inser in it the steps, chosen among "all_steps" in run.py. Then pass this list as an argument to "process_dataset()" from preprocessing or in run.py
Resampling can be applied to the whole dataset in run.py, using the function "resample()", or performed only on the training set of crossvalidation in validate.py


## Project Directory Structure

The main files and directories in this project are as follows:

```plaintext
project-folder/
├── data/
│   ├── dataset/                # Raw BRFSS dataset
│   │   ├── x_train.csv         # Training features
│   │   ├── y_train.csv         # Training labels
│   │   └── x_test.csv          # Testing features
│   ├── clean_x_train.csv       # Cleaned training features
│   ├── clean_y_train.csv       # Cleaned training labels
│   └── clean_x_test.csv        # Cleaned testing features
├── pred-1730365118.csv         # Best prediction submitted to aicrowd
├── implementations.py          # Implementation fo the requested functions
├── helpers.py                  # Some helper functions
├── preprocessing.py            # Preprocessing of the dataset
├── prep/
|   ├── replace_values.py           # Child of preprocessing
|   ├── imputation.py               # Child of preprocessing
|   ├── adjust_units.py             # Child of preprocessing
|   └── impute_related_values.py    # Child of preprocessing
├── augmentation.py             # Resampling (various methods)
├── utils.py                    # Utils used among other scripts
└── validate.py                 # Cross validation of the model
├── metrics.py                  # Generate metrics for cross validation
├── predict.py                  # Generate predictions
├── project1_description.pdf    # Description of the project
├── run.py                      # Main file of the run, process dataset and predict
├── models/
│   ├──knn.py                   # Knn
│   ├──logistic.py              # logistic regression
│   ├──log_knn_hybrid.py        # logistic regression, with knn for low confidence data
│   ├──log_log.py               # logistic regression, repeated for low confidence data
│   ├──loss.py                  # loss functions
│   ├──model.py                 # template class
│   ├──regularizer.py           # Regularizer class
│   └──ridge.py                 # Ridge regression
├── report/
|   ├──Report_project1.pdf      # Report pdf
├── viz/                        # Visualization
|   ├──validation.py            # Comparisons of models
|   ├──beta_search.ipynb        # Search for the best resampling
|   ├──dataset_plot.ipynb       # Exploration
|   ├──find_best_thresh.ipynb   # Best threshold selection
|   ├──best_parameters.ipynb    # X validation to search best parameters
|   ├──lambda_search.ipynb      # Look for best regularization
|   └──x_validation.py          # Visualization of xvalidation
└── README.md                   # Project documentation

