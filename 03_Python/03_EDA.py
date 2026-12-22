import pandas as pd
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Cleaned data folder
data_folder = project_folder / "02_Cleaned_Data"

# Get all CSV files
files = list(data_folder.glob("*.csv"))

# Explore all datasets
for file in files:

    print("\n================================")
    print("Dataset:", file.name)
    print("================================")

    # Read dataset
    df = pd.read_csv(file)

    # Dataset Shape
    print("\nDataset Shape:")
    print(df.shape)

    # First 5 Rows
    print("\nFirst 5 Rows:")
    print(df.head())

    # Missing Values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Data Types
    print("\nData Types:")
    print(df.dtypes)

    # Duplicate Rows
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    # Statistical Summary
    print("\nStatistical Summary:")
    print(df.describe())

    # Numerical Analysis
    print("\nNumerical Column Analysis:")

    numerical_columns = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    for column in numerical_columns:

        print("\nColumn:", column)
        print("Average:", df[column].mean())
        print("Minimum:", df[column].min())
        print("Maximum:", df[column].max())
        print("Median:", df[column].median())

    # Categorical Analysis
    print("\nCategorical Column Analysis:")

    categorical_columns = df.select_dtypes(
        include=["object", "str"]
    ).columns

    for column in categorical_columns:

        if not any(x in column.lower() for x in ["id", "date", "time"]):

            print("\nColumn:", column)
            print(df[column].value_counts())

    # Correlation Analysis
    print("\nCorrelation Analysis:")

    correlation = df.corr(numeric_only=True)

    if correlation.shape[1] >= 2:
        print(correlation)
    else:
        print("Not enough numerical columns for correlation analysis.")

print("\n================================")
print("DETAILED EDA COMPLETED SUCCESSFULLY!")
print("================================")