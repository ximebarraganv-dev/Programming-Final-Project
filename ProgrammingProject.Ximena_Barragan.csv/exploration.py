import numpy as np
import pandas as pd
from exceptions import DatasetError


def load_dataset(filename):
    try:
        df = pd.read_csv(filename)

        if df.shape[0] < 100 or df.shape[1] < 8:
            raise DatasetError(
                "The dataset must have at least "
                "100 rows and 8 columns."
            )

        return df

    except FileNotFoundError:
        raise DatasetError("CSV file not found.")


def explore_dataset(df):
    print("\nFirst five rows:")
    print(df.head())

    print("\nLast five rows:")
    print(df.tail())

    print("\nNumber of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nData types:")
    print(df.dtypes)

    print("\nGeneral information:")
    df.info()

    print("\nMissing values:")
    print(df.isna().sum())