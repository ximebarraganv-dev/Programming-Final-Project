from pathlib import Path

from exploration import load_dataset, explore_dataset
from cleaning import clean_dataset

from analysis import (
    descriptive_statistics,
    histograms,
    boxplots,
    correlation_analysis
)

from manipulation import (
    filter_students,
    create_columns,
    loop_calculations
)

from exceptions import (
    DatasetError,
    InvalidScoreError,
    InvalidOptionError
)


def main():

    try:
        filename = (
            Path(__file__).parent /
            "StudentsPerformance.csv"
        )

        original_df = load_dataset(filename)

        df = None

    except (DatasetError, ValueError, OSError) as error:
        print("Error:", error)
        return

    while True:

        print("Student performance analysis")
        print("1. Initial exploration")
        print("2. Clean dataset")
        print("3. Descriptive statistics")
        print("4. Histograms")
        print("5. Boxplots")
        print("6. Correlation analysis")
        print("7. Filter students")
        print("8. Create new columns")
        print("9. Loop calculations")
        print("0. Exit")

        option = input("Select an option: ")

        try:

            if option == "0":
                print("Program finished.")
                break

            elif option == "1":
                explore_dataset(original_df)

            elif option == "2":
                df = clean_dataset(original_df)
                print(df.head())

            elif option in [
                "3", "4", "5", "6", "7", "8", "9"
            ]:

                if df is None:
                    raise DatasetError(
                        "Clean the dataset first "
                        "using option 2."
                    )

                if option == "3":
                    descriptive_statistics(df)

                elif option == "4":
                    histograms(df)

                elif option == "5":
                    boxplots(df)

                elif option == "6":
                    correlation_analysis(df)

                elif option == "7":
                    filter_students(df)

                elif option == "8":
                    df = create_columns(df)

                elif option == "9":
                    loop_calculations(df)

            else:
                raise InvalidOptionError(
                    "Invalid menu option."
                )

        except (
            DatasetError,
            InvalidScoreError,
            InvalidOptionError,
            ValueError,
            KeyError,
            TypeError
        ) as error:

            print("Error:", error)


if __name__ == "__main__":
    main()