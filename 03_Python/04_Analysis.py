import pandas as pd
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Cleaned data folder
data_folder = project_folder / "02_Cleaned_Data"

# Load datasets
developers = pd.read_csv(data_folder / "developers_clean.csv")
work_sessions = pd.read_csv(data_folder / "work_sessions_clean.csv")
tasks = pd.read_csv(data_folder / "tasks_clean.csv")
interruptions = pd.read_csv(data_folder / "interruptions_clean.csv")
coding_activity = pd.read_csv(data_folder / "coding_activity_clean.csv")
productivity = pd.read_csv(data_folder / "productivity_clean.csv")

print("All datasets loaded successfully!")

print("\nDataset Shapes:")
print("Developers:", developers.shape)
print("Work Sessions:", work_sessions.shape)
print("Tasks:", tasks.shape)
print("Interruptions:", interruptions.shape)
print("Coding Activity:", coding_activity.shape)
print("Productivity:", productivity.shape)

# Developer Productivity Analysis

print("\n================================")
print("DEVELOPER PRODUCTIVITY ANALYSIS")
print("================================")

print("\nTotal Developers:")
print(developers["developer_id"].nunique())

print("\nTotal Tasks Completed:")
print(productivity["tasks_completed"].sum())

print("\nAverage Tasks Completed:")
print(productivity["tasks_completed"].mean())

print("\nAverage Working Hours:")
print(productivity["working_hours"].mean())

print("\nAverage Focus Hours:")
print(productivity["focus_hours"].mean())

# Focus Time Analysis

print("\n================================")
print("FOCUS TIME ANALYSIS")
print("================================")

print("\nTotal Focus Hours:")
print(productivity["focus_hours"].sum())

print("\nAverage Focus Hours:")
print(productivity["focus_hours"].mean())

print("\nMaximum Focus Hours:")
print(productivity["focus_hours"].max())

print("\nMinimum Focus Hours:")
print(productivity["focus_hours"].min())

# Cognitive Load Analysis

print("\n================================")
print("COGNITIVE LOAD ANALYSIS")
print("================================")

print("\nAverage Interruptions:")
print(productivity["interruptions_count"].mean())

print("\nAverage Coding Errors:")
print(productivity["coding_errors"].mean())

print("\nMaximum Coding Errors:")
print(productivity["coding_errors"].max())

print("\nMinimum Coding Errors:")
print(productivity["coding_errors"].min())

# Interruption Analysis

print("\n================================")
print("INTERRUPTION ANALYSIS")
print("================================")

print("\nTotal Interruptions:")
print(len(interruptions))

print("\nAverage Interruption Duration:")
print(interruptions["duration_minutes"].mean())

print("\nMaximum Interruption Duration:")
print(interruptions["duration_minutes"].max())

print("\nMinimum Interruption Duration:")
print(interruptions["duration_minutes"].min())

print("\nInterruption Types:")
print(interruptions["interruption_type"].value_counts())

# Coding Performance Analysis

print("\n================================")
print("CODING PERFORMANCE ANALYSIS")
print("================================")

print("\nTotal Lines of Code:")
print(coding_activity["lines_of_code"].sum())

print("\nAverage Lines of Code:")
print(coding_activity["lines_of_code"].mean())

print("\nTotal Commits:")
print(coding_activity["commit_count"].sum())

print("\nAverage Commits:")
print(coding_activity["commit_count"].mean())

print("\nTotal Coding Errors:")
print(coding_activity["coding_errors"].sum())

print("\nAverage Coding Errors:")
print(coding_activity["coding_errors"].mean())

# Task Completion Analysis

print("\n================================")
print("TASK COMPLETION ANALYSIS")
print("================================")

print("\nTotal Tasks:")
print(len(tasks))

print("\nAverage Estimated Minutes:")
print(tasks["estimated_minutes"].mean())

print("\nAverage Actual Minutes:")
print(tasks["actual_minutes"].mean())

print("\nMaximum Actual Minutes:")
print(tasks["actual_minutes"].max())

print("\nMinimum Actual Minutes:")
print(tasks["actual_minutes"].min())

print("\nTask Completion Status:")
print(tasks["completion_status"].value_counts())