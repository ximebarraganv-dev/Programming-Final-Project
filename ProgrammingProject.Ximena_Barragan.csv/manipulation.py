from exceptions import InvalidScoreError


def filter_students(df):

    minimum = float(input("Enter minimum math score: "))

    if minimum < 0 or minimum > 100:
        raise InvalidScoreError(
            "Score must be between 0 and 100."
        )

    filtered = df[df["math_score"] >= minimum]

    print(filtered)
    print("Number of students:", len(filtered))


def classify_student(score):

    if score >= 90:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 50:
        return "Pass"

    else:
        return "Fail"


def create_columns(df):

    df["average_score"] = (
        df["math_score"] +
        df["reading_score"] +
        df["writing_score"]
    ) / 3

    df["performance"] = df["average_score"].apply(
        classify_student
    )

    print(df.head())

    return df


def loop_calculations(df):

    total = 0

    for score in df["math_score"]:
        total += score

    average = total / len(df)

    print("Average math score:", average)

    for course in df["test_preparation_course"].unique():

        group = df[
            df["test_preparation_course"] == course
        ]

        print("\nPreparation course:", course)

        for column in [
            "math_score",
            "reading_score",
            "writing_score"
        ]:
            print(column, "average:", group[column].mean())