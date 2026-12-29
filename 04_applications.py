from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
apps = pd.read_csv(folder / "Application.csv")
print(apps.head())
print(apps.info())
print(apps.describe())
print(len(apps))
print(apps["application_id"].nunique())
print(apps.isnull().sum())
print(apps["shortlisted_on"].count())
print(apps["interviewed_on"].count())
print(apps.isna().sum()) # checks missing values
print(apps.duplicated().sum()) # checks duplicate values