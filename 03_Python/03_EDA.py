'''import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

data_folder = project_folder / "02_Cleaned_Data"

files = list(data_folder.glob("*.csv"))

for file in files:

    print("\n================================")
    print("Dataset:", file.name)
    print("================================")

    df = pd.read_csv(file)

    print("\nDataset Shape:")
    print(df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nData Types:")
    print(df.dtypes)

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nDate and Time Samples:")'''

import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "02_Cleaned_Data"

df = pd.read_csv(data_folder / "work_sessions_clean.csv")

# Convert date column
df["session_date"] = pd.to_datetime(
    df["session_date"], errors="coerce"
)

# Convert time columns
df["start_time"] = pd.to_datetime(
    df["start_time"], format="%H:%M", errors="coerce"
).dt.time

df["end_time"] = pd.to_datetime(
    df["end_time"], format="%H:%M", errors="coerce"
).dt.time

print("Updated Data Types:")
print(df.dtypes)

print("\nConverted Date and Time:")
print(df[["session_date", "start_time", "end_time"]].head())