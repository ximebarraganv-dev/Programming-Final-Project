# Programming-Final-Project
Student Performance Analysis
### By:
- Ximena Barragan Villarreal

## Dataset
Students Performance in Exams --> From Kaggle

https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

## Project Description
This project analyzes student performance in mathematics, reading and writing using a real dataset from Kaggle

The objective is to explore academic performance, identify correlations between exam scores and analyze the relationship between test preparation and academic results.

## Features
- Initial dataset exploration.
- Data cleaning and preprocessing.
- Missing value and outlier replacement.
- Descriptive statistics.
- Histograms and boxplots.
- Correlation analysis.
- Conditional filtering.
- Creation of new columns.
- Calculations using loops.
- Custom exception handling.
- Interactive user menu.

## Technologies
- Python
- NumPy
- Pandas
- Matplotlib

## Installation
Install the required libraries:

`python -m pip install -r requirements.txt`

## Execution
Run the main Python file:

`python main.py`

Select an option from the interactive menu. Clean the dataset using option 2 before performing statistical analysis.

## Methodology
Missing numeric values are replaced with the median, while missing categorical values are replaced with the mode. If there are no missing values, numerical exam scores outside two standard deviations from the mean are replaced with the median, following the project requirements.

The program creates additional variables to classify student performance and uses descriptive statistics and correlation analysis to explore relationships between exam scores.
