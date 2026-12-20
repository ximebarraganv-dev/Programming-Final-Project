import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SCORES = [
    "math_score",
    "reading_score",
    "writing_score"
]


def descriptive_statistics(df):

    for column in SCORES:

        print("\nSubject:", column)

        print("Mean:", np.mean(df[column]))
        print("Median:", np.median(df[column]))
        print("Standard deviation:", df[column].std())


def histograms(df):

    df[SCORES].hist(
        bins=15,
        figsize=(10, 6),
        color="skyblue",
        edgecolor="black"
    )

    plt.suptitle("Distribution of exam scores")
    plt.tight_layout()
    plt.show()


def boxplots(df):

    df[SCORES].boxplot()

    plt.title("Comparison of exam scores")
    plt.ylabel("Score")
    plt.show()


def correlation_analysis(df):

    correlation = df[SCORES].corr()

    print("\nCorrelation matrix:")
    print(correlation)

    for i in range(len(SCORES)):

        for j in range(i + 1, len(SCORES)):

            value = correlation.iloc[i, j]

            if abs(value) >= 0.7:
                strength = "Strong"
            elif abs(value) >= 0.4:
                strength = "Moderate"
            else:
                strength = "Weak"

            direction = (
                "positive" if value >= 0 else "negative"
            )

            print(
                SCORES[i], "and", SCORES[j],
                ":", strength, direction,
                "correlation:", round(value, 3)
            )

    plt.imshow(
        correlation,
        cmap="coolwarm",
        vmin=-1,
        vmax=1
    )

    plt.colorbar(label="Correlation")

    plt.xticks(range(3), SCORES, rotation=30)
    plt.yticks(range(3), SCORES)

    for i in range(3):
        for j in range(3):
            plt.text(
                j, i,
                round(correlation.iloc[i, j], 2),
                ha="center",
                va="center"
            )

    plt.title("Correlation matrix")
    plt.tight_layout()
    plt.show()