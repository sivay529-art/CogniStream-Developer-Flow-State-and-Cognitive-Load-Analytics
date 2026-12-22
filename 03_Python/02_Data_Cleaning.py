import pandas as pd
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Raw and cleaned folders
raw_folder = project_folder / "01_Raw_Data"
output_folder = project_folder / "02_Cleaned_Data"

# Create cleaned folder if it doesn't exist
output_folder.mkdir(exist_ok=True)

# Dataset names
files = [
    "developers.csv",
    "work_sessions.csv",
    "tasks.csv",
    "interruptions.csv",
    "coding_activity.csv",
    "productivity.csv"
]

# Clean all datasets
for file in files:

    print("\n================================")
    print("Cleaning:", file)
    print("================================")

    # Find CSV file
    csv_files = list(raw_folder.rglob(file))

    if not csv_files:
        print("File not found:", file)
        continue

    # Read dataset
    df = pd.read_csv(csv_files[0])

    # Original information
    original_rows = len(df)

    print("Original Shape:", df.shape)
    print("Missing Values:", df.isnull().sum().sum())
    print("Duplicate Rows:", df.duplicated().sum())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert date and time columns
if file == "work_sessions.csv":

    df["session_date"] = pd.to_datetime(
        df["session_date"], errors="coerce"
    )

    df["start_time"] = pd.to_datetime(
        df["start_time"], format="%H:%M", errors="coerce"
    ).dt.time

    df["end_time"] = pd.to_datetime(
        df["end_time"], format="%H:%M", errors="coerce"
    ).dt.time

    print("Date and time conversion completed!")

    # Save cleaned dataset
    output_file = output_folder / file.replace(".csv", "_clean.csv")

    df.to_csv(output_file, index=False)

    print("Cleaned Shape:", df.shape)
    print("Rows Removed:", original_rows - len(df))
    print("Saved:", output_file.name)

print("\n================================")
print("ALL DATASETS PROCESSED SUCCESSFULLY!")
print("================================")

# Remove duplicate rows
df = df.drop_duplicates()

# Convert date and time columns
if file == "work_sessions.csv":

    df["session_date"] = pd.to_datetime(
        df["session_date"], errors="coerce"
    )

    df["start_time"] = pd.to_datetime(
        df["start_time"], format="%H:%M", errors="coerce"
    ).dt.time

    df["end_time"] = pd.to_datetime(
        df["end_time"], format="%H:%M", errors="coerce"
    ).dt.time

    print("Date and time conversion completed!")