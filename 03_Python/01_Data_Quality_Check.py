import pandas as pd
import os

# Dataset folder
data_path = "1.Raw data"
files = [
    "developers.csv",
    "work_sessions.csv",
    "tasks.csv",
    "interruptions.csv",
    "coding_activity.csv",
    "productivity.csv"
]

for file in files:

    print("\n================================")
    print("Dataset:", file)
    print("================================")

    df = pd.read_csv(os.path.join(data_path, file))

    # Dataset shape
    print("\nDataset Shape:")
    print(df.shape)

    # Column information
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    # Data types
    print("\nData Types:")
    print(df.dtypes)