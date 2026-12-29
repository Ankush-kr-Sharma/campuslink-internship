from pathlib import Path
import pandas as pd
# identofy the project folder
folder = Path(__file__).resolve().parent
students = pd.read_csv(folder / "Student.csv")
print(students.head())
print(students.info())
print(students.describe())
print(len(students))
print(students["student_id"].nunique())
print(students.isnull().sum())
print(students["branch"].value_counts())
print(students["cohort"].value_counts())
print(students.isna().sum()) # checks missing values
print(students.duplicated().sum()) # checks duplicate values