"""
Replace or adjust specific values to a value for later imputing
"""

import numpy as np


def replace_values(x_train, x_test, colnames):
    """
    Replace or adjust specific values to a value for later imputing
    Args:
        x_train: numpy array, training dataset
        x_test: numpy array, test dataset
        colnames: numpy array, column names of the dataset

    Return:
        x_train: numpy array, training dataset with adjusted units
        x_test: numpy array, test dataset with adjusted units
        colnames: numpy array, column names of the dataset
    """

    value_to_impute = np.nan

    # We choose that value to be none
    v9_to_none = list(
        [
            [
                "_FRTLT1",
                "_VEGLT1",
                "_TOTINDA",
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
                "_AIDTST3",
                "_RFHLTH",
                "_HCVU651",
                "_RFHYPE5",
                "_CHOLCHK",
                "_LTASTH1",
                "_CASTHM1",
                "_ASTHMS1",
                "_HISPANC",
                "_RACE",
                "_RACEG21",
                "_RACEGR3",
                "_CHLDCNT",
                "_SMOKER3",
                "_RFSMOK3",
                "DRNKANY5",
                "_RFBING5",
                "_RFDRHV5",
                "EDUCA",
                "EMPLOY1",
                "RENTHOM1",
                "VETERAN3",
                "INTERNET",
                "QLACTLM2",
                "USEEQUIP",
                "BLIND",
                "DECIDE",
                "DIFFWALK",
                "DIFFDRES",
                "DIFFALON",
                "SMOKE100",
                "USENOW3",
                "EXERANY2",
                "SEATBELT",
                "FLUSHOT6",
                "PNEUVAC3",
                "HIVTST6",
                "MARITAL",
                "DIABETE3",
                "CHCKIDNY",
                "ADDEPEV2",
                "CHCCOPD1",
                "CHCOCNCR",
                "CHCSCNCR",
                "ASTHMA3",
                "HLTHPLN1",
                "PERSDOC2",
                "MEDCOST",
                "CHECKUP1",
                "BPHIGH4",
                "BLOODCHO",
                "CVDSTRK3",
                "GENHLTH",
                "SMOKDAY2",
                # new columns added
                "CHOLCHK",
                "HADHYST2",
                "HAREHAB1",
                "PREGNANT",
                "RDUCHART",
                "RDUCSTRK",
                "STREHAB1",
                "TETANUS",
                "TOLDHI2",
                "TRNSGNDR",
                "_FLSHOT6",
                "_RFCHOL",
                "CIMEMLOS",
            ],
            [9, value_to_impute],
        ]
    )
    v7_to_none = list(
        [
            [
                "RENTHOM1",
                "VETERAN3",
                "INTERNET",
                "QLACTLM2",
                "USEEQUIP",
                "BLIND",
                "DECIDE",
                "DIFFWALK",
                "DIFFDRES",
                "DIFFALON",
                "SMOKE100",
                "USENOW3",
                "EXERANY2",
                "SEATBELT",
                "FLUSHOT6",
                "PNEUVAC3",
                "HIVTST6",
                "CHCCOPD1",
                "CHCOCNCR",
                "CHCSCNCR",
                "ASTHMA3",
                "HLTHPLN1",
                "PERSDOC2",
                "MEDCOST",
                "CHECKUP1",
                "BPHIGH4",
                "BLOODCHO",
                "CVDSTRK3",
                "GENHLTH",
                "SMOKDAY2",
                # new columns added
                "CHOLCHK",
                "HADHYST2",
                "HAREHAB1",
                "PREGNANT",
                "RDUCHART",
                "RDUCSTRK",
                "STREHAB1",
                "TETANUS",
                "TOLDHI2",
                "TRNSGNDR",
                "CIMEMLOS",
            ],
            [7, value_to_impute],
        ]
    )
    v99900_to_none = list(
        [["MAXVO2_", "FC60_", "STRFREQ_", "_DRNKWEK"], [99900, value_to_impute]]
    )
    v14_to_none = list([["_AGEG5YR"], [14, value_to_impute]])
    v3_to_none = list([["_AGE65YR"], [3, None]])
    v3_to_zero = list([["SMOKDAY2"], [3, 0]])
    v99999_to_none = list([["WTKG3"], [99999, value_to_impute]])
    v9999_to_none = list([["_RFBMI5"], [9999, value_to_impute]])
    v900_to_none = list([["DROCDY3_"], [900, value_to_impute]])
    v77_to_none = list(
        [
            [
                "_PRACE1",
                "_MRACE1",
                "INCOME2",
                "MENTHLTH",
                "PHYSHLTH",
                "POORHLTH",
                "MAXDRNKS",
            ],
            [77, value_to_impute],
        ]
    )
    v99_to_none = list(
        [
            [
                "_PRACE1",
                "_MRACE1",
                "INCOME2",
                "CHILDREN",
                "MENTHLTH",
                "PHYSHLTH",
                "POORHLTH",
                "MAXDRNKS",
            ],
            [99, value_to_impute],
        ]
    )
    v777_to_none = list(
        [
            [
                "ALCDAY5",
                "FRUITJU1",
                "FRUIT1",
                "FVBEANS",
                "FVGREEN",
                "FVORANG",
                "VEGETAB1",
            ],
            [777, value_to_impute],
        ]
    )
    v999_to_none = list(
        [
            [
                "ALCDAY5",
                "FRUITJU1",
                "FRUIT1",
                "FVBEANS",
                "FVGREEN",
                "FVORANG",
                "VEGETAB1",
            ],
            [999, value_to_impute],
        ]
    )
    v88_to_0 = list(
        [["CHILDREN", "MENTHLTH", "PHYSHLTH", "POORHLTH"], [88, 0]]
    )  # (zero is important)

    v555_to_0 = list(
        [["FRUITJU1", "FRUIT1", "FVBEANS", "FVGREEN", "FVORANG", "VEGETAB1"], [555, 0]]
    )
    v888_to_0 = list([["ALCDAY5"], [888, 0]])

    replacing_names = list(
        [
            v9_to_none,
            v99_to_none,
            v900_to_none,
            v999_to_none,
            v99999_to_none,
            v99999_to_none,
            v9999_to_none,
            v99900_to_none,
            v3_to_none,
            v777_to_none,
            v77_to_none,
            v7_to_none,
            v14_to_none,
            v88_to_0,
            v555_to_0,
            v888_to_0,
            v3_to_zero,
        ]
    )

    for repl_name in replacing_names:
        value_to_be_replaced = repl_name[1][0]
        value_to_replace_with = repl_name[1][1]
        for elem in repl_name[0]:
            try:
                cols = np.where(colnames == elem)[0][0]
                rows = np.where(x_train[:, cols] == value_to_be_replaced)[0]
                x_train[rows, cols] = value_to_replace_with
                # Same for test dataset
                rows = np.where(x_test[:, cols] == value_to_be_replaced)
                x_test[rows, cols] = value_to_replace_with
            except IndexError:
                pass

    return x_train, x_test, colnames
