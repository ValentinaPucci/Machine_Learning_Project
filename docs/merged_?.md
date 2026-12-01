## Documentation for: adjust_units.html

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **adjust_units**                    [/home/leonardo/lavoro/ml-project-1-caffeinecrew/adjust_units.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/adjust_units.py)

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------

[This script adjusts the units of the features in the dataset.]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**adjust_units**]{   |
|                       |                       | #-adjust_units}(x_tra |
|                       |                       | in, x_test, colnames) |
|                       |                       | :   [Adjust           |
|                       |                       | the units of the feat |
|                       |                       | ures in the dataset.\ |
|                       |                       |     Args:\            |
|                       |                       |     X_train: numpy    |
|                       |                       | array, training data\ |
|                       |                       |     X_test: nu        |
|                       |                       | mpy array, test data\ |
|                       |                       |     colnames:         |
|                       |                       |  numpy array, column  |
|                       |                       | names of the dataset\ |
|                       |                       |     Returns:\         |
|                       |                       |     X_train: numpy    |
|                       |                       |  array, training data |
|                       |                       |  with adjusted units\ |
|                       |                       |     X_test: n         |
|                       |                       | umpy array, test data |
|                       |                       |  with adjusted units\ |
|                       |                       |     colnames: numpy   |
|                       |                       | array, column names o |
|                       |                       | f the dataset]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: vale.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **vale**                            [/home/leonardo/lavoro/ml-project-1-caffeinecrew/vale.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/vale.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   --                  |
|                       |                       | --------------------  |
|                       |                       | ---------------- ---- |
|                       |                       | ---------------- ---- |
|                       |                       |   [numpy](numpy.html) |
|                       |                       | \   [os](os.html)\    |
|                       |                       | [time](time.html)\    |
|                       |                       |                       |
|                       |                       |   --                  |
|                       |                       | --------------------  |
|                       |                       | ---------------- ---- |
|                       |                       | ---------------- ---- |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- ------------------------------------------
   \                                              
  **Functions**                                   

  [      ]{.code}                                 [**log_test**]{#-log_test}(x_train_poly,
                                                  y_train, tx_train, test_ids)
                                                  
                                                  [**run_test**]{#-run_test}()
  ----------------------- ----------------------- ------------------------------------------

  ----------------------- ----------------------- -----------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **MODEL_RECORD_DIRS** =
                                                  \'./data/runs/\'\
                                                  **n_poly** = 2
  ----------------------- ----------------------- -----------------------

------------------------------------------------------------------------

## Documentation for: helpers.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **helpers**                         [/home/leonardo/lavoro/ml-project-1-caffeinecrew/helpers.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/helpers.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------

[Some helper functions for project 1.]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |                       |
|                       |                       | ------------------ -- |
|                       |                       | --------------------  |
|                       |                       | ---------------- ---- |
|                       |                       |   [csv](csv.html)\    |
|                       |                       |   [numpy](numpy.html) |
|                       |                       | \   [os](os.html)\    |
|                       |                       |                       |
|                       |                       |                       |
|                       |                       | ------------------ -- |
|                       |                       | --------------------  |
|                       |                       | ---------------- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**creat              |
|                       |                       | e_csv_submission**]{# |
|                       |                       | -create_csv_submissio |
|                       |                       | n}(ids, y_pred, name) |
|                       |                       | :   [This             |
|                       |                       | function creates a cs |
|                       |                       | v file named \'name\' |
|                       |                       |  in the format requir |
|                       |                       | ed for a submission i |
|                       |                       | n Kaggle or AIcrowd.\ |
|                       |                       |     The f             |
|                       |                       | ile will contain two  |
|                       |                       | columns the first wit |
|                       |                       | h \'ids\' and the sec |
|                       |                       | ond with \'y_pred\'.\ |
|                       |                       |     y_pred mus        |
|                       |                       | t be a list or np.arr |
|                       |                       | ay of 1 and -1 otherw |
|                       |                       | ise the function will |
|                       |                       |  raise a ValueError.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         ids (lis      |
|                       |                       | t,np.array): indices\ |
|                       |                       |         y_pred        |
|                       |                       |  (list,np.array): pre |
|                       |                       | dictions on data corr |
|                       |                       | espondent to indices\ |
|                       |                       |         name (st      |
|                       |                       | r): name of the file  |
|                       |                       | to be created]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [*                    |
|                       |                       | *load_csv_data**]{#-l |
|                       |                       | oad_csv_data}(data_pa |
|                       |                       | th, sub_sample=False) |
|                       |                       | :   [This fun         |
|                       |                       | ction loads the data  |
|                       |                       | and returns the respe |
|                       |                       | ctinve numpy arrays.\ |
|                       |                       |     Remem             |
|                       |                       | ber to put the 3 file |
|                       |                       | s in the same folder  |
|                       |                       | and to not change the |
|                       |                       |  names of the files.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         data_path (s  |
|                       |                       | tr): datafolder path\ |
|                       |                       |                       |
|                       |                       | sub_sample (bool, opt |
|                       |                       | ional): If True the d |
|                       |                       | ata will be subsemple |
|                       |                       | d. Default to False.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |         x_train (np.a |
|                       |                       | rray): training data\ |
|                       |                       |         x_test (      |
|                       |                       | np.array): test data\ |
|                       |                       |                       |
|                       |                       |  y_train (np.array):  |
|                       |                       | labels for training d |
|                       |                       | ata in format (-1,1)\ |
|                       |                       |         t             |
|                       |                       | rain_ids (np.array):  |
|                       |                       | ids of training data\ |
|                       |                       |         tes           |
|                       |                       | t_ids (np.array): ids |
|                       |                       |  of test data]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: run.html

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **run**                             [/home/leonardo/lavoro/ml-project-1-caffeinecrew/run.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/run.py)

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------

[MAIN FILE OF THE PROCESS; We can manage most of preprocessing steps from here, as well\
as call cross validation and do the predictions]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- ---------------------------------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **all_steps** =
                                                  array(\[\'remove_features_threshold\',
                                                  \'remove_rows\...ndersampling\',
                                                  \'one_hot_encoding\'\], dtype=\'\<U34\')\
                                                  **baseline_steps** =
                                                  \[\'remove_features_threshold\',
                                                  \'remove_rows_threshold\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'normalize_values\'\]\
                                                  **improvement1_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_distribution\',
                                                  \'normalize_values\'\]\
                                                  **improvement2_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_median\',
                                                  \'normalize_values\'\]\
                                                  **improvement3_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'normalize_values\',
                                                  \'impute_missing_values_placeholder\'\]\
                                                  **improvement4_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_median\',
                                                  \'normalize_values\',
                                                  \'reorder_categorical_features\'\]\
                                                  **improvement5_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_median\',
                                                  \'normalize_values\', \'one_hot_encoding\'\]\
                                                  **ridge_regression_model** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_median\',
                                                  \'normalize_values\',
                                                  \'one_hot_encodingrandom_undersampling\'\]\
                                                  **undersample_steps** =
                                                  \[\'keep_columns_list\',
                                                  \'impute_related_values\',
                                                  \'replace_values\',
                                                  \'height_weight_alcday5_adjust\',
                                                  \'impute_missing_values_median\',
                                                  \'normalize_values\',
                                                  \'one_hot_encodingrandom_undersampling\'\]\
                                                  **x_path** = \'data/dataset/x_train.csv\'\
                                                  **y_path** = \'data/dataset/y_train.csv\'
  ----------------------- ----------------------- ---------------------------------------------

------------------------------------------------------------------------

## Documentation for: imputation.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **imputation**                      [/home/leonardo/lavoro/ml-project-1-caffeinecrew/imputation.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/imputation.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------

[Imputation strategies for missing values]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**                   |
|                       |                       | constant_imputation** |
|                       |                       | ]{#-constant_imputati |
|                       |                       | on}(data, fill_value) |
|                       |                       | :   [Args:\           |
|                       |                       |     data: numpy arra  |
|                       |                       | y, dataset to impute\ |
|                       |                       |     fil               |
|                       |                       | l_value: int, float,  |
|                       |                       | value to replace NaN\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     data              |
|                       |                       | : numpy array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**impu               |
|                       |                       | te**]{#-impute}(data, |
|                       |                       |  imputation_strategy) |
|                       |                       | :   [data:\           |
|                       |                       |         the train     |
|                       |                       | ing set contains NaN\ |
|                       |                       |             we can    |
|                       |                       | decide to set NaN to\ |
|                       |                       |                       |
|                       |                       |     - constant value\ |
|                       |                       |                       |
|                       |                       |           - \'mean\'\ |
|                       |                       |                       |
|                       |                       |           - \'mode\'\ |
|                       |                       |                       |
|                       |                       |   - \'distribution\'\ |
|                       |                       |     Args:\            |
|                       |                       |     data: numpy arra  |
|                       |                       | y, dataset to impute\ |
|                       |                       |     impu              |
|                       |                       | tation strategy: stri |
|                       |                       | ng, one of the above\ |
|                       |                       |     Return:\          |
|                       |                       |     data              |
|                       |                       | : numpy array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**impu               |
|                       |                       | te_from_dist**]{#-imp |
|                       |                       | ute_from_dist}(array) |
|                       |                       | :   [Returns          |
|                       |                       |  a copy of the array, |
|                       |                       |  with nan filled with |
|                       |                       |  values from original |
|                       |                       |  array, sampled with\ |
|                       |                       |     their respectiv   |
|                       |                       | e relative frequency\ |
|                       |                       |     Args:\            |
|                       |                       |     array: numpy ar   |
|                       |                       | ray, array to impute\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     out               |
|                       |                       | : numpy array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**m                  |
|                       |                       | ean_imputation**]{#-m |
|                       |                       | ean_imputation}(data) |
|                       |                       | :   [Args:\           |
|                       |                       |     data: numpy arra  |
|                       |                       | y, dataset to impute\ |
|                       |                       |     fil               |
|                       |                       | l_value: int, float,  |
|                       |                       | value to replace NaN\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     data              |
|                       |                       | : numpy array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**media              |
|                       |                       | n_imputation**]{#-med |
|                       |                       | ian_imputation}(data) |
|                       |                       | :   [Args:\           |
|                       |                       |     data: numpy arra  |
|                       |                       | y, dataset to impute\ |
|                       |                       |     Return:\          |
|                       |                       |     data              |
|                       |                       | : numpy array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**mode**]{#-mode}(x) |
|                       |                       | :   [retunrs the      |
|                       |                       |  mode of the array x\ |
|                       |                       |     Args:\            |
|                       |                       |      \                |
|                       |                       |     x: numpy array    |
|                       |                       | , array to find mode\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     m                 |
|                       |                       | ode: int, float, mode |
|                       |                       |  of the array]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**m                  |
|                       |                       | ode_imputation**]{#-m |
|                       |                       | ode_imputation}(data) |
|                       |                       | :   [Args:\           |
|                       |                       |     data: numpy arra  |
|                       |                       | y, dataset to impute\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     data              |
|                       |                       | : numpy array]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: preprocessing.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **preprocessing**                   [/home/leonardo/lavoro/ml-project-1-caffeinecrew/preprocessing.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/preprocessing.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------

[Preprocessing of the dataset]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ---- ---------------- |
|                       |                       | ------ -------------- |
|                       |                       | ---------------- ---- |
|                       |                       |   [json](json.        |
|                       |                       | html)\   [numpy](nump |
|                       |                       | y.html)\   [posixpath |
|                       |                       | ](posixpath.html)\    |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ---- ---------------- |
|                       |                       | ------ -------------- |
|                       |                       | ---------------- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**feature_desc       |
|                       |                       | ription**]{#-feature_ |
|                       |                       | description}(feature) |
|                       |                       | :   [Returns featur   |
|                       |                       | e description]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**one_ho             |
|                       |                       | t_array**]{#-one_hot_ |
|                       |                       | array}(array, array2) |
|                       |                       | :   [One hot enco     |
|                       |                       | ding, for two arrays\ |
|                       |                       |     Args:\            |
|                       |                       |     array: np.array\  |
|                       |                       |                       |
|                       |                       |  array2: np.array, to |
|                       |                       |  be encoded with the  |
|                       |                       | same levels as array\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     output1:          |
|                       |                       |  array of dimensions  |
|                       |                       | array, levels(array)\ |
|                       |                       |                       |
|                       |                       | output2: same but wit |
|                       |                       | h dimensions array2,  |
|                       |                       | levels(array)]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**process_data       |
|                       |                       | set**]{#-process_data |
|                       |                       | set}(data_path=\'data |
|                       |                       | /dataset/\', steps=ar |
|                       |                       | ray(\[\'remove_featur |
|                       |                       | es_threshold\', \'rem |
|                       |                       | ove_rows_threshold\', |
|                       |                       |  \'replace_values\',  |
|                       |                       | \'keep_columns_list\' |
|                       |                       | , \'impute_related_va |
|                       |                       | lues\', \'height_weig |
|                       |                       | ht_alcday5_adjust\',  |
|                       |                       | \'remove_collinear_fe |
|                       |                       | atures\', \'impute_mi |
|                       |                       | ssing_values_distribu |
|                       |                       | tion\', \'impute_miss |
|                       |                       | ing_values_median\',  |
|                       |                       | \'impute_missing_valu |
|                       |                       | es_placeholder\', \'r |
|                       |                       | eorder_categorical_fe |
|                       |                       | atures\', \'normalize |
|                       |                       | _values\', \'random_u |
|                       |                       | ndersampling\', \'ran |
|                       |                       | dom_oversampling\', \ |
|                       |                       | 'over+undersampling\' |
|                       |                       | , \'one_hot_encoding\ |
|                       |                       | '\], dtype=\'\<U34\') |
|                       |                       | , out_path=\'data\',  |
|                       |                       | out_prefix=\'clean\') |
|                       |                       | :   [Process the da   |
|                       |                       | taset with the select |
|                       |                       | ed improvement steps\ |
|                       |                       |     Args:\            |
|                       |                       |     data_path: str,   |
|                       |                       |  path to the dataset\ |
|                       |                       |                       |
|                       |                       | steps: np.array of st |
|                       |                       | r, improvement steps\ |
|                       |                       |     out_pa            |
|                       |                       | th: str, path to save |
|                       |                       |  the cleaned dataset\ |
|                       |                       |     out_pr            |
|                       |                       | efix: str, prefix for |
|                       |                       |  the cleaned dataset\ |
|                       |                       |      \                |
|                       |                       |     Output:\          |
|                       |                       |     Sav               |
|                       |                       | es the cleaned datase |
|                       |                       | t in out_path]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**select_co          |
|                       |                       | llinear_features**]{# |
|                       |                       | -select_collinear_fea |
|                       |                       | tures}(data, thr=0.9) |
|                       |                       | :   [Selec            |
|                       |                       | t collinear features\ |
|                       |                       |     Args:\            |
|                       |                       |     data:             |
|                       |                       | np.array of shape (n_ |
|                       |                       | samples, n_features)\ |
|                       |                       |     thr: float, thres |
|                       |                       | hold for correlation\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     np.array: arra    |
|                       |                       | y of indices of colli |
|                       |                       | near features]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [                     |
|                       |                       | **select_diverse_colu |
|                       |                       | mn**]{#-select_divers |
|                       |                       | e_column}(data, pair) |
|                       |                       | :   [Selec            |
|                       |                       | t the column with the |
|                       |                       |  least unique values\ |
|                       |                       |     Args:\            |
|                       |                       |     data:             |
|                       |                       | np.array of shape (n_ |
|                       |                       | samples, n_features)\ |
|                       |                       |     pair: tuple of tw |
|                       |                       | o columns to compare\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     int: the c        |
|                       |                       | olumn with the least  |
|                       |                       | unique values]{.code} |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- ----------------------------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **\_\_warningregistry\_\_** =
                                                  {\'version\': 4}\
                                                  **all_steps** =
                                                  array(\[\'remove_features_threshold\',
                                                  \'remove_rows\...ndersampling\',
                                                  \'one_hot_encoding\'\],
                                                  dtype=\'\<U34\')\
                                                  **feature_desc** = {\'ACTIN11\_\':
                                                  \'Estimated Activity Intensity for First
                                                  Activity\', \'ACTIN21\_\': \'Estimated
                                                  Activity Intensity for Second
                                                  Activity\', \'ADANXEV\': \'Ever told had
                                                  anxiety disorder\', \'ADDEPEV2\': \'Ever
                                                  told had depressive disorder\',
                                                  \'ADDOWN\': \'Days felt down, depressed
                                                  or hopeless\', \'ADEAT1\': \'Days ate
                                                  too little or too much\', \'ADENERGY\':
                                                  \'Days were tired or had little
                                                  energy\', \'ADFAIL\': \'Days felt like
                                                  failure or let family down\',
                                                  \'ADMOVE\': \'Days moved or spoke
                                                  slowly/too fast\', \'ADPLEASR\': \'Days
                                                  had little pleasure doing things\',
                                                  \...}\
                                                  **thresh** = 10
  ----------------------- ----------------------- ----------------------------------------

------------------------------------------------------------------------

## Documentation for: utils.html

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **utils**                           [/home/leonardo/lavoro/ml-project-1-caffeinecrew/utils.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/utils.py)

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------

[utlis, functions implemented in this file:\
# ensure_path : makes sure that the directory exists, if not it creates it.\
# clean_data_loading : load clean data from csv files\
# batch_iter : iterate over the data in batches\
# logistic_sgd : logistic regression using stochastic gradient descent\
# compute_gradient_log : compute the gradient for logistic regression (regularized)\
# compute_loss_log : compute the logistic loss y in\[0, 1\]\
# sigmoid : sigmoid function\
# compute_mse : compute the mean squared error\
# build_poly : build polynomial features\
\#]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   -------             |
|                       |                       | --------------- ----- |
|                       |                       | ----------- ---- ---- |
|                       |                       |   [nu                 |
|                       |                       | mpy](numpy.html)\   [ |
|                       |                       | os](os.html)\         |
|                       |                       |                       |
|                       |                       |   -------             |
|                       |                       | --------------- ----- |
|                       |                       | ----------- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**b                  |
|                       |                       | atch_iter**]{#-batch_ |
|                       |                       | iter}(y_1, tx_1, y_0, |
|                       |                       |  tx_0, batch_size=1,  |
|                       |                       | num_batches=1, shuffl |
|                       |                       | e=True, proportion=1) |
|                       |                       | :   [Yield ba         |
|                       |                       | tches of data points  |
|                       |                       | and labels, balanced  |
|                       |                       | for the two classes.\ |
|                       |                       |     Args:\            |
|                       |                       |         y_            |
|                       |                       | 1: labels of class 1\ |
|                       |                       |         tx_1: da      |
|                       |                       | ta points of class 1\ |
|                       |                       |         y_            |
|                       |                       | 0: labels of class 0\ |
|                       |                       |         tx_0: da      |
|                       |                       | ta points of class 0\ |
|                       |                       |         batch_siz     |
|                       |                       | e: size of the batch\ |
|                       |                       |                       |
|                       |                       |   num_batches: number |
|                       |                       |  of batches to yield\ |
|                       |                       |         sh            |
|                       |                       | uffle: whether to shu |
|                       |                       | ffle the data before  |
|                       |                       | creating the batches\ |
|                       |                       |         propor        |
|                       |                       | tion: proportion of c |
|                       |                       | lass 1 in the batch,  |
|                       |                       | default is 1 meaning\ |
|                       |                       |                       |
|                       |                       |  equal number of clas |
|                       |                       | s 0 and 1. Proportion |
|                       |                       |  \< 1 will result in\ |
|                       |                       |                       |
|                       |                       |    more class 0 data  |
|                       |                       | points in the batch.\ |
|                       |                       |      \                |
|                       |                       |     Example usage:\   |
|                       |                       |         for minibatc  |
|                       |                       | h_y, minibatch_tx in  |
|                       |                       | [batch_iter](#-batch_ |
|                       |                       | iter)(y_1, tx_1, y_0, |
|                       |                       |  tx_0, batch_size=300 |
|                       |                       | , num_batches=1000):\ |
|                       |                       |             do_so     |
|                       |                       | mething(minibatch_y,  |
|                       |                       | minibatch_tx)]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**build_poly**]{#-   |
|                       |                       | build_poly}(x, degree |
|                       |                       | , include_bias=False) |
|                       |                       | :   [Build polynomial |
|                       |                       | , without constant te |
|                       |                       | rm (degree 0)]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**cle                |
|                       |                       | an_data_loading**]{#- |
|                       |                       | clean_data_loading}() |
|                       |                       | :   [Load clean       |
|                       |                       |  data from csv files\ |
|                       |                       |     Returns:\         |
|                       |                       |     x_train: numpy    |
|                       |                       | array, training data\ |
|                       |                       |     x_test: nu        |
|                       |                       | mpy array, test data\ |
|                       |                       |     y_train: numpy ar |
|                       |                       | ray, training labels\ |
|                       |                       |     tr                |
|                       |                       | ain_ids: numpy array, |
|                       |                       |  training ids]{.code} |
|                       |                       |                       |
|                       |                       | [**compute_           |
|                       |                       | gradient_log**]{#-com |
|                       |                       | pute_gradient_log}(y, |
|                       |                       | tx, w, reg=False,     |
|                       |                       | lambda\_=1e-06)       |
|                       |                       |                       |
|                       |                       | [**                   |
|                       |                       | compute_loss_log**]{# |
|                       |                       | -compute_loss_log}(y, |
|                       |                       | tx, w)                |
|                       |                       |                       |
|                       |                       | [**compute_mse**]{#-c |
|                       |                       | ompute_mse}(y, tx, w) |
|                       |                       | :                     |
|                       |                       |   [Compute the mean s |
|                       |                       | quared error.]{.code} |
|                       |                       |                       |
|                       |                       | [**ensure_path**      |
|                       |                       | ]{#-ensure_path}(dir) |
|                       |                       |                       |
|                       |                       | [**logistic_sgd*      |
|                       |                       | *]{#-logistic_sgd}(y, |
|                       |                       |  tx, initial_w, max_i |
|                       |                       | ters, gamma, batch_si |
|                       |                       | ze, num_batches, reg= |
|                       |                       | True, lambda\_=1e-06) |
|                       |                       | :   [Logistic regr    |
|                       |                       | ession using stochast |
|                       |                       | ic gradient descent.\ |
|                       |                       |     Args:\            |
|                       |                       |         y: labels\    |
|                       |                       |                       |
|                       |                       |      tx: data points\ |
|                       |                       |         initia        |
|                       |                       | l_w: initial weights\ |
|                       |                       |                       |
|                       |                       |   max_iters: maximum  |
|                       |                       | number of iterations\ |
|                       |                       |                       |
|                       |                       | gamma: learning rate\ |
|                       |                       |     Returns:\         |
|                       |                       |         w: weights\   |
|                       |                       |                       |
|                       |                       |    loss: loss]{.code} |
|                       |                       |                       |
|                       |                       | [**sig                |
|                       |                       | moid**]{#-sigmoid}(x) |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: impute_related_values.html

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **impute_related_values**           [/home/leonardo/lavoro/ml-project-1-caffeinecrew/impute_related_values.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/impute_related_values.py)

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------

[This script imputes values for new columns manually added]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**impute_relate      |
|                       |                       | d_values**]{#-impute_ |
|                       |                       | related_values}(x_tra |
|                       |                       | in, x_test, colnames) |
|                       |                       | :   [Imp              |
|                       |                       | ute values for new co |
|                       |                       | lumns manually added\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |    x_train: numpy arr |
|                       |                       | ay, training dataset\ |
|                       |                       |     x_test: numpy     |
|                       |                       |  array, test dataset\ |
|                       |                       |                       |
|                       |                       |   colnames: colnames\ |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       | x_train: numpy array\ |
|                       |                       |                       |
|                       |                       | x_test : numpy array\ |
|                       |                       |     c                 |
|                       |                       | olnames: numpy array\ |
|                       |                       |     \                 |
|                       |                       | "SMOKEDAY2\", # BLANK |
|                       |                       |  if \"SMOKE100\" = 2, |
|                       |                       |  value to impute = 0\ |
|                       |                       |     \"PREGNANT\       |
|                       |                       | ", #BLANK if \"SEX\"  |
|                       |                       | = 1 or \"AGE\" \> 44, |
|                       |                       |  value to impute = 0\ |
|                       |                       |                       |
|                       |                       |   \"\_FLSHOT6\", # BL |
|                       |                       | ANK if \"AGE\" \< 65, |
|                       |                       |  value to impute = 0\ |
|                       |                       |     \"\_              |
|                       |                       | RFCHOL\", # BLANK if  |
|                       |                       | \"BLOODCHO\" = 2,7,9, |
|                       |                       |  value to impute = 0\ |
|                       |                       |     \                 |
|                       |                       | "POORHLTH\", # BLANK  |
|                       |                       | not asked PHYSHLTH =  |
|                       |                       | 88 and MENTHLTH = 88, |
|                       |                       |  value to impute = 0\ |
|                       |                       |     \"MAXDRNKS\", # B |
|                       |                       | LANK not asked ALCDAY |
|                       |                       | 5 = 888, 777, or 999, |
|                       |                       |  value to impute = 0\ |
|                       |                       |     \"CIMEM           |
|                       |                       | LOS\", # BLANK not as |
|                       |                       | ked AGE \< 45, value  |
|                       |                       | to impute = 0]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: augmentation.html

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **augmentation**                    [/home/leonardo/lavoro/ml-project-1-caffeinecrew/augmentation.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/augmentation.py)

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------

[Augmentation methods implemented]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |                       |
|                       |                       | --------------------- |
|                       |                       | - ---------------- -- |
|                       |                       | ---------------- ---- |
|                       |                       |   [numpy](numpy.htm   |
|                       |                       | l)\   [os](os.html)\  |
|                       |                       |   [sys](sys.html)\    |
|                       |                       |                       |
|                       |                       |                       |
|                       |                       | --------------------- |
|                       |                       | - ---------------- -- |
|                       |                       | ---------------- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Classes**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [builtins.object](    |
|                       |                       | builtins.html#object) |
|                       |                       |                       |
|                       |                       | [Resample](augmen     |
|                       |                       | tation.html#Resample) |
|                       |                       |                       |
|                       |                       | [                     |
|                       |                       | RandomOverUnderSample |
|                       |                       | ](augmentation.html#R |
|                       |                       | andomOverUnderSample) |
|                       |                       |                       |
|                       |                       | [RandomOvers          |
|                       |                       | ample](augmentation.h |
|                       |                       | tml#RandomOversample) |
|                       |                       |                       |
|                       |                       | [RandomUndersa        |
|                       |                       | mple](augmentation.ht |
|                       |                       | ml#RandomUndersample) |
|                       |                       |                       |
|                       |                       | [Res                  |
|                       |                       | ampleNone](augmentati |
|                       |                       | on.html#ResampleNone) |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="RandomO           |
|                       |                       | verUnderSample">class |
|                       |                       | <stron                |
|                       |                       | g>RandomOverUnderSamp |
|                       |                       | le</strong></span>(<a |
|                       |                       | href="augm            |
|                       |                       | entation.html#Resampl |
|                       |                       | e">Resample</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="#RandomOverUnde |
|                       |                       | rSample">RandomOverUn |
|                       |                       | derSample</a>(beta_ov |
|                       |                       | er, beta_under)<br /> |
|                       |                       |  <br />               |
|                       |                       | Undersample ma        |
|                       |                       | jority and oversample |
|                       |                       |  minority class<br /> |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | cla                   |
|                       |                       | ss="singlecolumn"><dl |
|                       |                       | class="incremental">  |
|                       |                       | <dt>Method            |
|                       |                       | resolution            |
|                       |                       | order:</dt>           |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href="aug             |
|                       |                       | mentation.html#Random |
|                       |                       | OverUnderSample">Rand |
|                       |                       | omOverUnderSample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href                  |
|                       |                       | ="augmentation.html#R |
|                       |                       | esample">Resample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href=                 |
|                       |                       | "builtins.html#object |
|                       |                       | ">builtins.object</a> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <hr />                |
|                       |                       | Methods defined       |
|                       |                       | here:<br />           |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="RandomO           |
|                       |                       | verUnderSample-__init |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | beta_over,            |
|                       |                       | beta_under)</dt>      |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="Ran               |
|                       |                       | domOverUnderSample-pa |
|                       |                       | rams"><strong>params< |
|                       |                       | /strong></span>(self) |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="RandomO           |
|                       |                       | verUnderSample-resamp |
|                       |                       | le"><strong>resample< |
|                       |                       | /strong></span>(self, |
|                       |                       | X, y)</dt>            |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class=                |
|                       |                       | "code">Undersample ma |
|                       |                       | jority and oversample |
|                       |                       |  minority class<br /> |
|                       |                       | Args:<br />           |
|                       |                       | X: numpy array<br />  |
|                       |                       | y: numpy array w      |
|                       |                       | ith two classes<br /> |
|                       |                       | Returns:<br />        |
|                       |                       | Resampled X, y<br />  |
|                       |                       | resampl               |
|                       |                       | ing_info: dict</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <hr />                |
|                       |                       | Methods inherited     |
|                       |                       | from <a               |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="RandomOver        |
|                       |                       | UnderSample-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id=                   |
|                       |                       | "RandomOverUnderSampl |
|                       |                       | e-name"><strong>name< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | inherited from <a     |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="Ra                |
|                       |                       | ndomOversample">class |
|                       |                       | <                     |
|                       |                       | strong>RandomOversamp |
|                       |                       | le</strong></span>(<a |
|                       |                       | href="augm            |
|                       |                       | entation.html#Resampl |
|                       |                       | e">Resample</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="#RandomOv       |
|                       |                       | ersample">RandomOvers |
|                       |                       | ample</a>(beta)<br /> |
|                       |                       |  <br />               |
|                       |                       | Random oversample the |
|                       |                       |  minority class<br /> |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | cla                   |
|                       |                       | ss="singlecolumn"><dl |
|                       |                       | class="incremental">  |
|                       |                       | <dt>Method            |
|                       |                       | resolution            |
|                       |                       | order:</dt>           |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href="augmentation.h  |
|                       |                       | tml#RandomOversample" |
|                       |                       | >RandomOversample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href                  |
|                       |                       | ="augmentation.html#R |
|                       |                       | esample">Resample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href=                 |
|                       |                       | "builtins.html#object |
|                       |                       | ">builtins.object</a> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <hr />                |
|                       |                       | Methods defined       |
|                       |                       | here:<br />           |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Ra                |
|                       |                       | ndomOversample-__init |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | beta)</dt>            |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id                    |
|                       |                       | ="RandomOversample-pa |
|                       |                       | rams"><strong>params< |
|                       |                       | /strong></span>(self) |
|                       |                       | <span                 |
|                       |                       | id="Ra                |
|                       |                       | ndomOversample-resamp |
|                       |                       | le"><strong>resample< |
|                       |                       | /strong></span>(self, |
|                       |                       | X, y)                 |
|                       |                       | <hr />                |
|                       |                       | Methods inherited     |
|                       |                       | from <a               |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Rando             |
|                       |                       | mOversample-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="RandomOversampl   |
|                       |                       | e-name"><strong>name< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | inherited from <a     |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="Ran               |
|                       |                       | domUndersample">class |
|                       |                       | <s                    |
|                       |                       | trong>RandomUndersamp |
|                       |                       | le</strong></span>(<a |
|                       |                       | href="augm            |
|                       |                       | entation.html#Resampl |
|                       |                       | e">Resample</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="#RandomUnde     |
|                       |                       | rsample">RandomUnders |
|                       |                       | ample</a>(beta)<br /> |
|                       |                       |  <br />               |
|                       |                       | R                     |
|                       |                       | andom undersample the |
|                       |                       |  majority class<br /> |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | cla                   |
|                       |                       | ss="singlecolumn"><dl |
|                       |                       | class="incremental">  |
|                       |                       | <dt>Method            |
|                       |                       | resolution            |
|                       |                       | order:</dt>           |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | h                     |
|                       |                       | ref="augmentation.htm |
|                       |                       | l#RandomUndersample"> |
|                       |                       | RandomUndersample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href                  |
|                       |                       | ="augmentation.html#R |
|                       |                       | esample">Resample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href=                 |
|                       |                       | "builtins.html#object |
|                       |                       | ">builtins.object</a> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <hr />                |
|                       |                       | Methods defined       |
|                       |                       | here:<br />           |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Ran               |
|                       |                       | domUndersample-__init |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | beta)</dt>            |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id=                   |
|                       |                       | "RandomUndersample-pa |
|                       |                       | rams"><strong>params< |
|                       |                       | /strong></span>(self) |
|                       |                       | <span                 |
|                       |                       | id="Ran               |
|                       |                       | domUndersample-resamp |
|                       |                       | le"><strong>resample< |
|                       |                       | /strong></span>(self, |
|                       |                       | X, y)                 |
|                       |                       | <hr />                |
|                       |                       | Methods inherited     |
|                       |                       | from <a               |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Random            |
|                       |                       | Undersample-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="RandomUndersampl  |
|                       |                       | e-name"><strong>name< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | inherited from <a     |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="Resample">class   |
|                       |                       | <strong>Resamp        |
|                       |                       | le</strong></span>(<a |
|                       |                       | href="built           |
|                       |                       | ins.html#object">buil |
|                       |                       | tins.object</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="#Resam          |
|                       |                       | ple">Resample</a>(nam |
|                       |                       | e=None, beta=1)<br /> |
|                       |                       |  <br />               |
|                       |                       | <br />                |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | class="               |
|                       |                       | singlecolumn">Methods |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Resample-__init   |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | name=None,            |
|                       |                       | beta=1)</dt>          |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | i                     |
|                       |                       | d="Resample-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="Resampl           |
|                       |                       | e-name"><strong>name< |
|                       |                       | /strong></span>(self) |
|                       |                       | <span                 |
|                       |                       | id="Resample-pa       |
|                       |                       | rams"><strong>params< |
|                       |                       | /strong></span>(self) |
|                       |                       | <span                 |
|                       |                       | id="Resample-resamp   |
|                       |                       | le"><strong>resample< |
|                       |                       | /strong></span>(self, |
|                       |                       | X, y)                 |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id                    |
|                       |                       | ="ResampleNone">class |
|                       |                       | <strong>ResampleNo    |
|                       |                       | ne</strong></span>(<a |
|                       |                       | href="augm            |
|                       |                       | entation.html#Resampl |
|                       |                       | e">Resample</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code">         |
|                       |                       | Do not resample<br /> |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | cla                   |
|                       |                       | ss="singlecolumn"><dl |
|                       |                       | class="incremental">  |
|                       |                       | <dt>Method            |
|                       |                       | resolution            |
|                       |                       | order:</dt>           |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href="augmen          |
|                       |                       | tation.html#ResampleN |
|                       |                       | one">ResampleNone</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href                  |
|                       |                       | ="augmentation.html#R |
|                       |                       | esample">Resample</a> |
|                       |                       | </dd>                 |
|                       |                       | <dd>                  |
|                       |                       | <a                    |
|                       |                       | href=                 |
|                       |                       | "builtins.html#object |
|                       |                       | ">builtins.object</a> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <hr />                |
|                       |                       | Methods defined       |
|                       |                       | here:<br />           |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Res               |
|                       |                       | ampleNone-__init__">< |
|                       |                       | strong>__init__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id                    |
|                       |                       | ="ResampleNone-resamp |
|                       |                       | le"><strong>resample< |
|                       |                       | /strong></span>(self, |
|                       |                       | X, y)                 |
|                       |                       | <hr />                |
|                       |                       | Methods inherited     |
|                       |                       | from <a               |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="R                 |
|                       |                       | esampleNone-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="ResampleNon       |
|                       |                       | e-name"><strong>name< |
|                       |                       | /strong></span>(self) |
|                       |                       | <span                 |
|                       |                       | id="ResampleNone-pa   |
|                       |                       | rams"><strong>params< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | inherited from <a     |
|                       |                       | href="augme           |
|                       |                       | ntation.html#Resample |
|                       |                       | ">Resample</a>:<br /> |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**adasyn**]{#-adasy  |
|                       |                       | n}(X, y, beta=1, k=5) |
|                       |                       | :   [Adasy, Adaptiv   |
|                       |                       | e Synthetic Sampling\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       X: numpy array\ |
|                       |                       |         y: numpy ar   |
|                       |                       | ray with two classes\ |
|                       |                       |                       |
|                       |                       |     beta: percentage  |
|                       |                       | of samples to add: 1: |
|                       |                       |  add num of samples t |
|                       |                       | o make classes equal\ |
|                       |                       |         k             |
|                       |                       | : number of nearest n |
|                       |                       | eighbors to consider\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |         R             |
|                       |                       | esampled X, y]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**calc_freq          |
|                       |                       | s**]{#-calc_freqs}(y) |
|                       |                       | :   [C                |
|                       |                       | alculate the frequenc |
|                       |                       | y of each class in y\ |
|                       |                       |     Args:\            |
|                       |                       |     y: nump           |
|                       |                       | y array with classes\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     frequency         |
|                       |                       | of each class]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**chunked_knn**      |
|                       |                       | ]{#-chunked_knn}(X, X |
|                       |                       | qs, k, chunk_size=100 |
|                       |                       | 0, exclude_self=True) |
|                       |                       | :   [Chunked KNN\     |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       X: numpy array\ |
|                       |                       |                       |
|                       |                       |     Xqs: numpy array\ |
|                       |                       |         k             |
|                       |                       | : number of nearest n |
|                       |                       | eighbors to consider\ |
|                       |                       |         ch            |
|                       |                       | unk_size: chunk size\ |
|                       |                       |         exclude_self  |
|                       |                       | : exclude self from t |
|                       |                       | he nearest neighbors\ |
|                       |                       |     Returns:\         |
|                       |                       |         indic         |
|                       |                       | es, distances]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**k                  |
|                       |                       | nn**]{#-knn}(X, Xqs,  |
|                       |                       | k, exclude_self=True) |
|                       |                       | :   [KNN\             |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       X: numpy array\ |
|                       |                       |                       |
|                       |                       |     Xqs: numpy array\ |
|                       |                       |         k             |
|                       |                       | : number of nearest n |
|                       |                       | eighbors to consider\ |
|                       |                       |         exclude_self  |
|                       |                       | : exclude self from t |
|                       |                       | he nearest neighbors\ |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |       indices]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**random_over        |
|                       |                       | sample**]{#-random_ov |
|                       |                       | ersample}(X, y, beta) |
|                       |                       | :   [Random oversampl |
|                       |                       | e the minority class\ |
|                       |                       |     Args:\            |
|                       |                       |     X: numpy array\   |
|                       |                       |     y: numpy ar       |
|                       |                       | ray with two classes\ |
|                       |                       |     beta: percentage  |
|                       |                       | of samples to add: 1: |
|                       |                       |  add num of samples t |
|                       |                       | o make classes equal\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     R                 |
|                       |                       | esampled X, y]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**random_unders      |
|                       |                       | ample**]{#-random_und |
|                       |                       | ersample}(X, y, beta) |
|                       |                       | :   [R                |
|                       |                       | andom undersampling o |
|                       |                       | f the majority class\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |   X: (N, D) features\ |
|                       |                       |                       |
|                       |                       |       y: (N,) labels\ |
|                       |                       |                       |
|                       |                       |    beta: percentage o |
|                       |                       | f samples to remove:\ |
|                       |                       |         1: re         |
|                       |                       | move num of samples t |
|                       |                       | o make classes equal\ |
|                       |                       |         0.5: rem      |
|                       |                       | ove half of the sampl |
|                       |                       | es to make classes le |
|                       |                       | ss unbalanced]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**res                |
|                       |                       | ample**]{#-resample}( |
|                       |                       | X, y, beta=1, strateg |
|                       |                       | y=\'random-oversample |
|                       |                       | \', print_stats=True) |
|                       |                       | :   [[Resamp          |
|                       |                       | le](#Resample) inputs |
|                       |                       |  based on a strategy\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       X: numpy array\ |
|                       |                       |         y: numpy ar   |
|                       |                       | ray with two classes\ |
|                       |                       |                       |
|                       |                       |     beta: percentage  |
|                       |                       | of samples to add: 1: |
|                       |                       |  add num of samples t |
|                       |                       | o make classes equal\ |
|                       |                       |         strategy:     |
|                       |                       |  resampling strategy\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     R                 |
|                       |                       | esampled X, y]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**smote**]{#-smot    |
|                       |                       | e}(X, y, beta=1, k=5) |
|                       |                       | :   [Smote, S         |
|                       |                       | ynthetic Minority Ove |
|                       |                       | r-sampling Technique\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       X: numpy array\ |
|                       |                       |         y: numpy ar   |
|                       |                       | ray with two classes\ |
|                       |                       |                       |
|                       |                       |     beta: percentage  |
|                       |                       | of samples to add: 1: |
|                       |                       |  add num of samples t |
|                       |                       | o make classes equal\ |
|                       |                       |         k             |
|                       |                       | : number of nearest n |
|                       |                       | eighbors to consider\ |
|                       |                       |     Returns:\         |
|                       |                       |         R             |
|                       |                       | esampled X, y]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**tomek_links**]     |
|                       |                       | {#-tomek_links}(X, y) |
|                       |                       | :   [                 |
|                       |                       | Tomek links, remove m |
|                       |                       | ajority class samples |
|                       |                       |  that are close to mi |
|                       |                       | nority class samples\ |
|                       |                       |     Args:\            |
|                       |                       |         X: np array\  |
|                       |                       |         y: np ar      |
|                       |                       | ray with two classes\ |
|                       |                       |     Returns:\         |
|                       |                       |         R             |
|                       |                       | esampled X, y]{.code} |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- -----------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **RESAMPLED_DIR** =
                                                  \'./data/resampled\'
  ----------------------- ----------------------- -----------------------

------------------------------------------------------------------------

## Documentation for: generate_docs.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **generate_docs**                   [/home/leonardo/lavoro/ml-project-1-caffeinecrew/generate_docs.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/generate_docs.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------

[Generate documentation]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   -------             |
|                       |                       | --------- ----------- |
|                       |                       | ----------- ---- ---- |
|                       |                       |   [os                 |
|                       |                       | ](os.html)\   [pydoc] |
|                       |                       | (pydoc.html)\         |
|                       |                       |                       |
|                       |                       |   -------             |
|                       |                       | --------- ----------- |
|                       |                       | ----------- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**gener              |
|                       |                       | ate_docs_for_folder** |
|                       |                       | ]{#-generate_docs_for |
|                       |                       | _folder}(folder_path) |
|                       |                       | :                     |
|                       |                       | [Generate doc]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: metrics.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **metrics**                         [/home/leonardo/lavoro/ml-project-1-caffeinecrew/metrics.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/metrics.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------

[Generate metrics for classification]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**calcula            |
|                       |                       | te_mcc**]{#-calculate |
|                       |                       | _mcc}(tp, fp, tn, fn) |
|                       |                       | :   [Ca               |
|                       |                       | luculate Matthews Cor |
|                       |                       | relation Coefficient\ |
|                       |                       |     Args:\            |
|                       |                       |     tp                |
|                       |                       | : int, true positive\ |
|                       |                       |     fp:               |
|                       |                       |  int, false positive\ |
|                       |                       |     tn                |
|                       |                       | : int, true negative\ |
|                       |                       |     fn:               |
|                       |                       |  int, false negative\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |                       |
|                       |                       |    mcc: float]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**cl                 |
|                       |                       | assification_metric** |
|                       |                       | ]{#-classification_me |
|                       |                       | tric}(y_pred, y_true) |
|                       |                       | :   [Calculate cl     |
|                       |                       | assification metrics\ |
|                       |                       |     Args:\            |
|                       |                       |     y_pred: numpy arr |
|                       |                       | ay, predicted values\ |
|                       |                       |     y_true: nump      |
|                       |                       | y array, true values\ |
|                       |                       |     Return:\          |
|                       |                       |     di                |
|                       |                       | ctionary: containing\ |
|                       |                       |         TP            |
|                       |                       | : int, true positive\ |
|                       |                       |         TN            |
|                       |                       | : int, true negative\ |
|                       |                       |         FP:           |
|                       |                       |  int, false positive\ |
|                       |                       |         FN:           |
|                       |                       |  int, false negative\ |
|                       |                       |                       |
|                       |                       |      accuracy: float\ |
|                       |                       |                       |
|                       |                       |   specificity: float\ |
|                       |                       |                       |
|                       |                       |     precision: float\ |
|                       |                       |                       |
|                       |                       |        recall: float\ |
|                       |                       |                       |
|                       |                       |      f1_score: float\ |
|                       |                       |         mcc: float\   |
|                       |                       |         mis           |
|                       |                       | c_rate: float]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [*                    |
|                       |                       | *create_dict**]{#-cre |
|                       |                       | ate_dict}(\*\*kwargs) |
|                       |                       | :   [Create a         |
|                       |                       |  dictionary from keyw |
|                       |                       | ord arguments]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**prett              |
|                       |                       | y_print**]{#-pretty_p |
|                       |                       | rint}(data, indent=4) |
|                       |                       | :   [Pretty print, he |
|                       |                       | lper function]{.code} |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- -----------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **EPS** = 1e-15
  ----------------------- ----------------------- -----------------------

------------------------------------------------------------------------

## Documentation for: validate.html

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **validate**                        [/home/leonardo/lavoro/ml-project-1-caffeinecrew/validate.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/validate.py)

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------------

[Validate models]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   --------------      |
|                       |                       | -------- ------------ |
|                       |                       | ------ -------------- |
|                       |                       | ---------------- ---- |
|                       |                       |   [json](jso          |
|                       |                       | n.html)\     [os](os. |
|                       |                       | html)\     [time](tim |
|                       |                       | e.html)\              |
|                       |                       |   [numpy](nu          |
|                       |                       | mpy.html)\   [sys](sy |
|                       |                       | s.html)\   [traceback |
|                       |                       | ](traceback.html)\    |
|                       |                       |                       |
|                       |                       |   --------------      |
|                       |                       | -------- ------------ |
|                       |                       | ------ -------------- |
|                       |                       | ---------------- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Classes**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [builtins.object](    |
|                       |                       | builtins.html#object) |
|                       |                       |                       |
|                       |                       | [ModelEval](val       |
|                       |                       | idate.html#ModelEval) |
|                       |                       |                       |
|                       |                       | [Result](             |
|                       |                       | validate.html#Result) |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="ModelEval">class  |
|                       |                       | <strong>ModelEv       |
|                       |                       | al</strong></span>(<a |
|                       |                       | href="built           |
|                       |                       | ins.html#object">buil |
|                       |                       | tins.object</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="                |
|                       |                       | #ModelEval">ModelEval |
|                       |                       | </a>(m: models.model. |
|                       |                       | Model, results=[&amp; |
|                       |                       | lt;class 'validate.<a |
|                       |                       | href="#Result">Result |
|                       |                       | </a>'&amp;gt;])<br /> |
|                       |                       |  <br />               |
|                       |                       | <br />                |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | class="               |
|                       |                       | singlecolumn">Methods |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="ModelEval-__init  |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | m:                    |
|                       |                       | models.model.Model,   |
|                       |                       | results=[&lt;class    |
|                       |                       | 'valida               |
|                       |                       | te.Result'&gt;])</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id                    |
|                       |                       | ="ModelEval-__str__"> |
|                       |                       | <strong>__str__</stro |
|                       |                       | ng></span>(self)</dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Ret      |
|                       |                       | urn str(self).</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="ModelEva          |
|                       |                       | l-json"><strong>json< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
|                       |                       |                       |
|                       |                       | <table                |
|                       |                       | class="section">      |
|                       |                       | <colgroup>            |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | <col                  |
|                       |                       | style="width: 33%" /> |
|                       |                       | </colgroup>           |
|                       |                       | <tbody>               |
|                       |                       | <tr                   |
|                       |                       | c                     |
|                       |                       | lass="odd decor title |
|                       |                       | -decor heading-text"> |
|                       |                       | <td colspan="3"       |
|                       |                       | class="s              |
|                       |                       | ection-title"> <br /> |
|                       |                       | <span                 |
|                       |                       | id="Result">class     |
|                       |                       | <strong>Resu          |
|                       |                       | lt</strong></span>(<a |
|                       |                       | href="built           |
|                       |                       | ins.html#object">buil |
|                       |                       | tins.object</a>)</td> |
|                       |                       | </tr>                 |
|                       |                       | <tr class="even">     |
|                       |                       | <td rowspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="               |
|                       |                       | code">   </span></td> |
|                       |                       | <td colspan="2"       |
|                       |                       | class="dec            |
|                       |                       | or title-decor"><span |
|                       |                       | class="code"><a       |
|                       |                       | href="#Result">Res    |
|                       |                       | ult</a>(model, train_ |
|                       |                       | losses, test_losses,  |
|                       |                       | y_pred, y_true)<br /> |
|                       |                       |  <br />               |
|                       |                       | <br />                |
|                       |                       |  </span></td>         |
|                       |                       | </tr>                 |
|                       |                       | <tr class="odd">      |
|                       |                       | <td> </td>            |
|                       |                       | <td                   |
|                       |                       | class="               |
|                       |                       | singlecolumn">Methods |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><span             |
|                       |                       | id="Result-__init     |
|                       |                       | __"><strong>__init__< |
|                       |                       | /strong></span>(self, |
|                       |                       | model,                |
|                       |                       | train_losses,         |
|                       |                       | test_losses,          |
|                       |                       | y_pred,               |
|                       |                       | y_true)</dt>          |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">Initia   |
|                       |                       | lize self.  See help( |
|                       |                       | type(self)) for accur |
|                       |                       | ate signature.</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <span                 |
|                       |                       | id="Result-metr       |
|                       |                       | ics"><strong>metrics< |
|                       |                       | /strong></span>(self) |
|                       |                       | <hr />                |
|                       |                       | Data descriptors      |
|                       |                       | defined here:<br />   |
|                       |                       | &#10;<dl              |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>_         |
|                       |                       | _dict__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code           |
|                       |                       | ">dictionary for inst |
|                       |                       | ance variables</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl>                 |
|                       |                       | <dl                   |
|                       |                       | class="incremental">  |
|                       |                       | <dt><strong>__we      |
|                       |                       | akref__</strong></dt> |
|                       |                       | <dd>                  |
|                       |                       | <span                 |
|                       |                       | class="code">li       |
|                       |                       | st of weak references |
|                       |                       |  to the object</span> |
|                       |                       | </dd>                 |
|                       |                       | </dl></td>            |
|                       |                       | </tr>                 |
|                       |                       | </tbody>              |
|                       |                       | </table>              |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**avg_resampling_in  |
|                       |                       | fo**]{#-avg_resamplin |
|                       |                       | g_info}(resamp_infos) |
|                       |                       | :   [Args:  \         |
|                       |                       |                       |
|                       |                       |   resamp_infos: list\ |
|                       |                       |     Return: \         |
|                       |                       |     dict]{.code}      |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**cross_validation*  |
|                       |                       | *]{#-cross_validation |
|                       |                       | }(models: \[\<class \ |
|                       |                       | 'models.model.Model\' |
|                       |                       | \>\], X, y, strategy) |
|                       |                       | :   [# <https:/       |
|                       |                       | /scikit-learn.org/sta |
|                       |                       | ble/modules/cross_val |
|                       |                       | idation.html>]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**eval_              |
|                       |                       | model**]{#-eval_model |
|                       |                       | }(m: models.model.Mod |
|                       |                       | el, X, y, split_idxs, |
|                       |                       |  resampling_method: a |
|                       |                       | ugmentation.Resample) |
|                       |                       | :   [Args:\           |
|                       |                       |     m: Model\         |
|                       |                       |     X: np.array\      |
|                       |                       |     y: np.array\      |
|                       |                       |     split_idxs: list\ |
|                       |                       |     resampl           |
|                       |                       | ing_method: Resample\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     [Model            |
|                       |                       | Eval](#ModelEval): tu |
|                       |                       | ple([ModelEval](#Mode |
|                       |                       | lEval), dict)]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**fun_validate**]{#  |
|                       |                       | -fun_validate}(X_path |
|                       |                       | , y_path, n_iter=300) |
|                       |                       | :   [Main functio     |
|                       |                       | n to validate models\ |
|                       |                       |     Args:\            |
|                       |                       |     X_path: str\      |
|                       |                       |     y_path: str\      |
|                       |                       |     n_iter: int\      |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     None]{.code}      |
|                       |                       |                       |
|                       |                       | [**get_att            |
|                       |                       | r**]{#-get_attr}(obj, |
|                       |                       | attr)                 |
|                       |                       |                       |
|                       |                       | [**loss**]{#-         |
|                       |                       | loss}(y_pred, y_test) |
|                       |                       | :   [Args:\           |
|                       |                       |     y_pred: np.array\ |
|                       |                       |     y_test: np.array\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |     loss]{.code}      |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**partition_         |
|                       |                       | dataset**]{#-partitio |
|                       |                       | n_dataset}(X, y, stra |
|                       |                       | tegy=(\'k-fold\', 3)) |
|                       |                       | :   [Split data       |
|                       |                       |  set in partition for |
|                       |                       |  x-validation]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**prepare_LOO**]{#   |
|                       |                       | -prepare_LOO}(sample) |
|                       |                       | :   [# <http          |
|                       |                       | s://www.baeldung.com/ |
|                       |                       | cs/cross-validation-k |
|                       |                       | -fold-loo#leave-one-o |
|                       |                       | ut-cross-validation>\ |
|                       |                       |     # unrealistic on  |
|                       |                       |  big datasets]{.code} |
|                       |                       |                       |
|                       |                       | [**pr                 |
|                       |                       | epare_kfold**]{#-prep |
|                       |                       | are_kfold}(n_samples, |
|                       |                       | k=5)                  |
|                       |                       |                       |
|                       |                       | [**pr                 |
|                       |                       | epare_ratio**]{#-prep |
|                       |                       | are_ratio}(n_samples, |
|                       |                       | ratio=0.8)            |
|                       |                       |                       |
|                       |                       | [**proc               |
|                       |                       | ess_fold**]{#-process |
|                       |                       | _fold}(m: models.mode |
|                       |                       | l.Model, X_train, y_t |
|                       |                       | rain, X_test, y_test) |
|                       |                       | :   [Args:\           |
|                       |                       |     m: Model\         |
|                       |                       |                       |
|                       |                       |    X_train: np.array\ |
|                       |                       |                       |
|                       |                       |    y_train: np.array\ |
|                       |                       |     X_test: np.array\ |
|                       |                       |     y_test: np.array\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |     [Result](#        |
|                       |                       | Result) class]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**valid              |
|                       |                       | ate_model**]{#-valida |
|                       |                       | te_model}(model_const |
|                       |                       | ructor, X, y, params, |
|                       |                       |  strategy, resampling |
|                       |                       | _method=\<augmentatio |
|                       |                       | n.ResampleNone object |
|                       |                       |  at 0x74bc3ffff710\>) |
|                       |                       | :   [Args:\           |
|                       |                       |     mode              |
|                       |                       | l_constructor: Model\ |
|                       |                       |     X: np.array\      |
|                       |                       |     y: np.array\      |
|                       |                       |     params: dict\     |
|                       |                       |     strategy: tuple\  |
|                       |                       |     resampl           |
|                       |                       | ing_method: Resample\ |
|                       |                       |      \                |
|                       |                       |     returns:\         |
|                       |                       |     [Model            |
|                       |                       | Eval](#ModelEval): tu |
|                       |                       | ple([ModelEval](#Mode |
|                       |                       | lEval), dict)]{.code} |
|                       |                       |                       |
|                       |                       | [**val                |
|                       |                       | idate_models**]{#-val |
|                       |                       | idate_models}(models, |
|                       |                       | X, y,                 |
|                       |                       | stra                  |
|                       |                       | tegies=\[(\'k-fold\', |
|                       |                       | 3)\])                 |
|                       |                       |                       |
|                       |                       | [**validate_models_gr |
|                       |                       | id**]{#-validate_mode |
|                       |                       | ls_grid}(models, para |
|                       |                       | m_grids, X, y, strate |
|                       |                       | gies=\[(\'k-fold\', 5 |
|                       |                       | )\], resampling_metho |
|                       |                       | ds: \[\<class \'augme |
|                       |                       | ntation.Resample\'\>\ |
|                       |                       | ] = \[\<augmentation. |
|                       |                       | ResampleNone object a |
|                       |                       | t 0x74bc3e772270\>\]) |
|                       |                       | :   [Args:\           |
|                       |                       |     models: dict\     |
|                       |                       |                       |
|                       |                       |    param_grids: dict\ |
|                       |                       |     X: np.array\      |
|                       |                       |     y: np.array\      |
|                       |                       |     strategies: list\ |
|                       |                       |     resa              |
|                       |                       | mpling_methods: list\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       | results: dict]{.code} |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- -----------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **n_poly** = 3\
                                                  **vget_attr** =
                                                  \<numpy.vectorize
                                                  object\>
  ----------------------- ----------------------- -----------------------

------------------------------------------------------------------------

## Documentation for: merged_documentation.html

------------------------------------------------------------------------

## Documentation for: predict.html

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **predict**                         [/home/leonardo/lavoro/ml-project-1-caffeinecrew/predict.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/predict.py)

  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------------

[Predicts the labels of the test dataset using the best model found in cross validation.]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   -----------         |
|                       |                       | ----------- --------- |
|                       |                       | ----------- ---- ---- |
|                       |                       |   [numpy]             |
|                       |                       | (numpy.html)\   [time |
|                       |                       | ](time.html)\         |
|                       |                       |                       |
|                       |                       |   -----------         |
|                       |                       | ----------- --------- |
|                       |                       | ----------- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**lo                 |
|                       |                       | g_log**]{#-log_log}() |
|                       |                       | :                     |
|                       |                       |   [Logistic regressio |
|                       |                       | n model, repeated on  |
|                       |                       | the training data tha |
|                       |                       | t the model is not co |
|                       |                       | nfident about]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**logi               |
|                       |                       | stic**]{#-logistic}() |
|                       |                       | :   [Logistic reg     |
|                       |                       | ression model]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**                   |
|                       |                       | predict**]{#-predict} |
|                       |                       | (X_train, y_train, X_ |
|                       |                       | test, test_ids, model |
|                       |                       | : models.model.Model) |
|                       |                       | :   [Predict t        |
|                       |                       | he labels of test dat |
|                       |                       | aset using the model\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |    X_train: numpy arr |
|                       |                       | ay, training dataset\ |
|                       |                       |                       |
|                       |                       |     y_train: numpy ar |
|                       |                       | ray, training labels\ |
|                       |                       |         X_test: numpy |
|                       |                       |  array, test dataset\ |
|                       |                       |                       |
|                       |                       |   test_ids: numpy arr |
|                       |                       | ay, test dataset ids\ |
|                       |                       |                       |
|                       |                       | model: Model, model t |
|                       |                       | o predict the labels\ |
|                       |                       |     Return:\          |
|                       |                       |         y_pr          |
|                       |                       | ed_name: str, name of |
|                       |                       |  the file containing  |
|                       |                       | the predicted labels\ |
|                       |                       |     Saves:\           |
|                       |                       |         Predictions w |
|                       |                       | ith paired ID]{.code} |
+-----------------------+-----------------------+-----------------------+

  ----------------------- ----------------------- -----------------------
   \                                              
  **Data**                                        

  [      ]{.code}                                 **X_TEST_PATH** =
                                                  \'x_test.csv\'\
                                                  **X_TRAIN_PATH** =
                                                  \'x_train.csv\'\
                                                  **Y_TRAIN_PATH** =
                                                  \'y_train.csv\'
  ----------------------- ----------------------- -----------------------

------------------------------------------------------------------------

## Documentation for: implementations.html

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **implementations**                 [/home/leonardo/lavoro/ml-project-1-caffeinecrew/implementations.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/implementations.py)

  ----------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------

[Implementation of the functions required for the project.\
Functions implemented:\
- Mean Squared Error (MSE) Gradient Descent (GD)\
- Mean Squared Error (MSE) Stochastic Gradient Descent (SGD)\
- Least Squares\
- Ridge Regression\
- Logistic Regression\
- Regularized Logistic Regression]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [**batch_iter**]{     |
|                       |                       | #-batch_iter}(y, tx,  |
|                       |                       | batch_size=1, num_bat |
|                       |                       | ches=1, shuffle=True) |
|                       |                       | :   [Gen              |
|                       |                       | erate a minibatch ite |
|                       |                       | rator for a dataset.\ |
|                       |                       |     Takes as i        |
|                       |                       | nput two iterables (h |
|                       |                       | ere the output desire |
|                       |                       | d values \'y\' and th |
|                       |                       | e input data \'tx\')\ |
|                       |                       |                       |
|                       |                       |  Outputs an iterator  |
|                       |                       | which gives mini-batc |
|                       |                       | hes of \`batch_size\` |
|                       |                       |  matching elements fr |
|                       |                       | om \`y\` and \`tx\`.\ |
|                       |                       |     Data can be       |
|                       |                       | randomly shuffled to  |
|                       |                       | avoid ordering in the |
|                       |                       |  original data messin |
|                       |                       | g with the randomness |
|                       |                       |  of the minibatches.\ |
|                       |                       |      \                |
|                       |                       |     Example:\         |
|                       |                       |      \                |
|                       |                       |      N                |
|                       |                       | umber of batches = 9\ |
|                       |                       |      \                |
|                       |                       |      Batch size = 7   |
|                       |                       |                       |
|                       |                       |        Remainder = 3\ |
|                       |                       |      v     v          |
|                       |                       |                       |
|                       |                       |                  v v\ |
|                       |                       |     \|\-\-\-\-\-\--\  |
|                       |                       | |\-\-\-\-\-\--\|\-\-\ |
|                       |                       | -\-\-\--\|\-\-\-\-\-\ |
|                       |                       | --\|\-\-\-\-\-\--\|\- |
|                       |                       | \-\-\-\-\--\|\-\--\|\ |
|                       |                       |                       |
|                       |                       |   0       7       14  |
|                       |                       |      21      28       |
|                       |                       | 35   max batches = 6\ |
|                       |                       |      \                |
|                       |                       |                       |
|                       |                       |    If shuffle is Fals |
|                       |                       | e, the returned batch |
|                       |                       | es are the ones start |
|                       |                       | ed from the indexes:\ |
|                       |                       |     0, 7, 14,         |
|                       |                       | 21, 28, 35, 0, 7, 14\ |
|                       |                       |      \                |
|                       |                       |     If shuffl         |
|                       |                       | e is True, the return |
|                       |                       | ed batches start in:\ |
|                       |                       |     7, 28, 14,        |
|                       |                       | 35, 14, 0, 21, 28, 7\ |
|                       |                       |      \                |
|                       |                       |                       |
|                       |                       | To prevent the remain |
|                       |                       | der datapoints from e |
|                       |                       | ver being taken into  |
|                       |                       | account, each of the  |
|                       |                       | shuffled indexes is a |
|                       |                       | dded a random amount\ |
|                       |                       |     8, 28, 16,        |
|                       |                       | 38, 14, 0, 22, 28, 9\ |
|                       |                       |      \                |
|                       |                       |     This wa           |
|                       |                       | y batches might overl |
|                       |                       | ap, but the returned  |
|                       |                       | batches are slightly  |
|                       |                       | more representative.\ |
|                       |                       |      \                |
|                       |                       |     Disclaimer: To    |
|                       |                       | keep this function si |
|                       |                       | mple, individual data |
|                       |                       | points are not shuffl |
|                       |                       | ed. For a more random |
|                       |                       |  result consider usin |
|                       |                       | g a batch_size of 1.\ |
|                       |                       |      \                |
|                       |                       |     Example of use :\ |
|                       |                       |     for minib         |
|                       |                       | atch_y, minibatch_tx  |
|                       |                       | in [batch_iter](#-bat |
|                       |                       | ch_iter)(y, tx, 32):\ |
|                       |                       |         \<D           |
|                       |                       | O-SOMETHING\>]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**compute_gradien    |
|                       |                       | t_log**]{#-compute_gr |
|                       |                       | adient_log}(y, tx, w) |
|                       |                       | :   [Computes t       |
|                       |                       | he gradient at w for  |
|                       |                       | logistic regression.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       | w: numpy array of sha |
|                       |                       | pe=(D, ). The vector  |
|                       |                       | of model parameters.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |        An numpy array |
|                       |                       |  of shape (D, ) (same |
|                       |                       |  shape as w), contain |
|                       |                       | ing the gradient of t |
|                       |                       | he loss at w.]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**compute_grad       |
|                       |                       | ient_log_reg**]{#-com |
|                       |                       | pute_gradient_log_reg |
|                       |                       | }(y, tx, w, lambda\_) |
|                       |                       | :   [Com              |
|                       |                       | pute the gradient of  |
|                       |                       | the logistic loss wit |
|                       |                       | h L2 regularization.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape (N,) w |
|                       |                       | ith the true labels.\ |
|                       |                       |                       |
|                       |                       |      tx: numpy array  |
|                       |                       | of shape (N, D) with  |
|                       |                       | the feature vectors.\ |
|                       |                       |         w: numpy arra |
|                       |                       | y of shape (D,) with  |
|                       |                       | the current weights.\ |
|                       |                       |         lamb          |
|                       |                       | da\_: scalar for regu |
|                       |                       | larization strength.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |         gradien       |
|                       |                       | t: numpy array of sha |
|                       |                       | pe (D,) representing  |
|                       |                       | the gradient.]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**compute_gradien    |
|                       |                       | t_mse**]{#-compute_gr |
|                       |                       | adient_mse}(y, tx, w) |
|                       |                       | :   [Computes the gr  |
|                       |                       | adient at w for MSE.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       | w: numpy array of sha |
|                       |                       | pe=(D, ). The vector  |
|                       |                       | of model parameters.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |        An numpy array |
|                       |                       |  of shape (D, ) (same |
|                       |                       |  shape as w), contain |
|                       |                       | ing the gradient of t |
|                       |                       | he loss at w.]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**compute            |
|                       |                       | _loss_log**]{#-comput |
|                       |                       | e_loss_log}(y, tx, w) |
|                       |                       | :   [Calcu            |
|                       |                       | late the loss of logi |
|                       |                       | stic regression witho |
|                       |                       | ut the penalty term.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       |  w: numpy array of sh |
|                       |                       | ape=(D,). The vector  |
|                       |                       | of model parameters.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |   The value of the lo |
|                       |                       | ss (a scalar), corres |
|                       |                       | ponding to the input  |
|                       |                       | parameters w.]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**compute            |
|                       |                       | _loss_mse**]{#-comput |
|                       |                       | e_loss_mse}(y, tx, w) |
|                       |                       | :   [Calcula          |
|                       |                       | te the loss for MSE.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       |  w: numpy array of sh |
|                       |                       | ape=(D,). The vector  |
|                       |                       | of model parameters.\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |   the value of the lo |
|                       |                       | ss (a scalar), corres |
|                       |                       | ponding to the input  |
|                       |                       | parameters w.]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [                     |
|                       |                       | **least_squares**]{#- |
|                       |                       | least_squares}(y, tx) |
|                       |                       | :   [Leas             |
|                       |                       | t squares Algorithm.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       | w: numpy array of sha |
|                       |                       | pe (D,) containing op |
|                       |                       | timal s according to  |
|                       |                       | least squares method\ |
|                       |                       |         loss: scal    |
|                       |                       | ar representing error |
|                       |                       |  of algorithm]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**logistic_regressio |
|                       |                       | n**]{#-logistic_regre |
|                       |                       | ssion}(y, tx, initial |
|                       |                       | _w, max_iters, gamma) |
|                       |                       | :   [Logistic r       |
|                       |                       | egression algorithm.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       |     initial_w : numpy |
|                       |                       |  array of shape (D,)\ |
|                       |                       |                       |
|                       |                       |    max_iters: scalar\ |
|                       |                       |         gamm          |
|                       |                       | a: scalar, step size\ |
|                       |                       |      \                |
|                       |                       |         Returns:\     |
|                       |                       |                       |
|                       |                       |    w: numpy array of  |
|                       |                       | shape (D,) optimal we |
|                       |                       | ight corresponding to |
|                       |                       |  logistic regression\ |
|                       |                       |         loss: scala   |
|                       |                       | r, loss value]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**m                  |
|                       |                       | ean_squared_error_gd* |
|                       |                       | *]{#-mean_squared_err |
|                       |                       | or_gd}(y, tx, initial |
|                       |                       | _w, max_iters, gamma) |
|                       |                       | :   [The Gradient Des |
|                       |                       | cent (GD) algorithm.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |         i             |
|                       |                       | nitial_w: numpy array |
|                       |                       |  of shape=(D, ). The  |
|                       |                       | initial guess (or the |
|                       |                       |  initialization) for  |
|                       |                       | the model parameters\ |
|                       |                       |         max_          |
|                       |                       | iters: a scalar denot |
|                       |                       | ing the total number  |
|                       |                       | of iterations of SGD\ |
|                       |                       |                       |
|                       |                       |     gamma: a scalar d |
|                       |                       | enoting the stepsize\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |   w: np array of shap |
|                       |                       | e (D,) , last weight  |
|                       |                       | learned by the model\ |
|                       |                       |         lo            |
|                       |                       | ss: scalar, loss of l |
|                       |                       | ast iteration]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**mea                |
|                       |                       | n_squared_error_sgd** |
|                       |                       | ]{#-mean_squared_erro |
|                       |                       | r_sgd}(y, tx, initial |
|                       |                       | _w, max_iters, gamma) |
|                       |                       | :   [The Sto          |
|                       |                       | chastic Gradient Desc |
|                       |                       | ent algorithm (SGD).\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |         i             |
|                       |                       | nitial_w: numpy array |
|                       |                       |  of shape=(D, ). The  |
|                       |                       | initial guess (or the |
|                       |                       |  initialization) for  |
|                       |                       | the model parameters\ |
|                       |                       |         batch_size    |
|                       |                       | : a scalar denoting t |
|                       |                       | he number of data poi |
|                       |                       | nts in a mini-batch u |
|                       |                       | sed for computing the |
|                       |                       |  stochastic gradient\ |
|                       |                       |         max_          |
|                       |                       | iters: a scalar denot |
|                       |                       | ing the total number  |
|                       |                       | of iterations of SGD\ |
|                       |                       |                       |
|                       |                       |     gamma: a scalar d |
|                       |                       | enoting the stepsize\ |
|                       |                       |      \                |
|                       |                       |     Returns:\         |
|                       |                       |                       |
|                       |                       |     w: np array of sh |
|                       |                       | ape (D,) last weight  |
|                       |                       | learned by the model\ |
|                       |                       |         lo            |
|                       |                       | ss: scalar, loss of l |
|                       |                       | ast iteration]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**reg_logistic_re    |
|                       |                       | gression**]{#-reg_log |
|                       |                       | istic_regression}(y,  |
|                       |                       | tx, lambda\_, initial |
|                       |                       | _w, max_iters, gamma) |
|                       |                       | :   [Args:\           |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       |     lambda\_: scalar\ |
|                       |                       |                       |
|                       |                       |     initial_w : numpy |
|                       |                       |  array of shape (D,)\ |
|                       |                       |                       |
|                       |                       |    max_iters: scalar\ |
|                       |                       |         gamm          |
|                       |                       | a: scalar, step size\ |
|                       |                       |      \                |
|                       |                       |         Returns:\     |
|                       |                       |         w: numpy      |
|                       |                       |  array of shape (D,)  |
|                       |                       | optimal weight accord |
|                       |                       | ing ridge regression\ |
|                       |                       |         loss: scala   |
|                       |                       | r, loss value]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [*                    |
|                       |                       | *ridge_regression**]{ |
|                       |                       | #-ridge_regression}(y |
|                       |                       | , tx, lambda\_=1e-06) |
|                       |                       | :                     |
|                       |                       |   [Ridge regression.\ |
|                       |                       |      \                |
|                       |                       |     Args:\            |
|                       |                       |         y: numpy      |
|                       |                       | array of shape=(N, )\ |
|                       |                       |         tx: numpy     |
|                       |                       | array of shape=(N,D)\ |
|                       |                       |                       |
|                       |                       |       lambda\_ : scal |
|                       |                       | ar, regularizing para |
|                       |                       | meter by which eigenv |
|                       |                       | alues will be lifted\ |
|                       |                       |     Returns:\         |
|                       |                       |         w: numpy      |
|                       |                       |  array of shape (D,)  |
|                       |                       | optimal weight accord |
|                       |                       | ing ridge regression\ |
|                       |                       |         loss: scala   |
|                       |                       | r, loss value]{.code} |
|                       |                       |                       |
|                       |                       | ```{=html}            |
|                       |                       | <!-- -->              |
|                       |                       | ```                   |
|                       |                       |                       |
|                       |                       | [**sig                |
|                       |                       | moid**]{#-sigmoid}(x) |
|                       |                       | :                     |
|                       |                       |   [Logistic function\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |       x: numpy array\ |
|                       |                       |     Returns:\         |
|                       |                       |         s: logistic   |
|                       |                       | function of x]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------

## Documentation for: replace_values.html

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------
   \                                  [index](.)\
  **replace_values**                  [/home/leonardo/lavoro/ml-project-1-caffeinecrew/replace_values.py](file:/home/leonardo/lavoro/ml-project-1-caffeinecrew/replace_values.py)

  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------------------------------

[Replace or adjust specific values to a value for later imputing]{.code}

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Modules**           |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
|                       |                       |   [numpy](nump        |
|                       |                       | y.html)\              |
|                       |                       |                       |
|                       |                       |   ----------------    |
|                       |                       | ------ ---- ---- ---- |
+-----------------------+-----------------------+-----------------------+

+-----------------------+-----------------------+-----------------------+
|  \                    |                       |                       |
| **Functions**         |                       |                       |
+-----------------------+-----------------------+-----------------------+
| [      ]{.code}       |                       | [*                    |
|                       |                       | *replace_values**]{#- |
|                       |                       | replace_values}(x_tra |
|                       |                       | in, x_test, colnames) |
|                       |                       | :   [R                |
|                       |                       | eplace or adjust spec |
|                       |                       | ific values to a valu |
|                       |                       | e for later imputing\ |
|                       |                       |     Args:\            |
|                       |                       |                       |
|                       |                       |    x_train: numpy arr |
|                       |                       | ay, training dataset\ |
|                       |                       |         x_test: numpy |
|                       |                       |  array, test dataset\ |
|                       |                       |         colnames:     |
|                       |                       |  numpy array, column  |
|                       |                       | names of the dataset\ |
|                       |                       |      \                |
|                       |                       |     Return:\          |
|                       |                       |                       |
|                       |                       |     x_train: numpy ar |
|                       |                       | ray, training dataset |
|                       |                       |  with adjusted units\ |
|                       |                       |         x_test: nump  |
|                       |                       | y array, test dataset |
|                       |                       |  with adjusted units\ |
|                       |                       |                       |
|                       |                       |      colnames: numpy  |
|                       |                       | array, column names o |
|                       |                       | f the dataset]{.code} |
+-----------------------+-----------------------+-----------------------+

------------------------------------------------------------------------
