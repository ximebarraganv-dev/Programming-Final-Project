import numpy as np
import pandas as pd


def clean_dataset(df):
    df = df.copy()

    # Rename columns
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("/", "_")
    )

    score_columns = [
        "math_score",
        "reading_score",
        "writing_score"
    ]

    # Convert scores into numeric values
    for column in score_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    missing = df.isna().sum().sum()

    print("Missing values:", missing)

    if missing > 0:

        for column in df.columns:

            if pd.api.types.is_numeric_dtype(df[column]):
                replacement = df[column].median()

            else:
                replacement = df[column].mode()[0]

            df[column] = df[column].fillna(replacement)

        print("Missing values replaced.")

    else:

        for column in score_columns:

            mean = df[column].mean()
            std = df[column].std()

            lower = mean - 2 * std
            upper = mean + 2 * std

            outliers = (
                (df[column] < lower) |
                (df[column] > upper)
            )

            print(column, "outliers:", outliers.sum())

            median = df[column].median()

            df.loc[outliers, column] = median

        print("Outliers replaced with the median.")

    return df