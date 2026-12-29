from pathlib import Path
import pandas as pd
# identofy the project folder
folder = Path(__file__).resolve().parent
drives = pd.read_csv(folder / "Drive.csv", parse_dates=["drive_date"])
print(drives.head())
print(drives.info())
print(drives.describe())
print(len(drives))
print(drives["recruiter"].nunique())
print(drives.isnull().sum())
print(drives["recruiter"].value_counts())
print(drives["role_title"].value_counts())
print(drives.isna().sum()) # checks missing values
print(drives.duplicated().sum()) # checks duplicate values
print(drives["drive_date"].min())
print(drives["drive_date"].max())