from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
offers = pd.read_csv(folder / "offer.csv")
#print(offers.head())
#print(offers.info())
#print(offers.describe())
print(len(offers))
print(offers["decision"].nunique())
print(offers["decision"].value_counts())
print(offers.isna().sum())#check for missing values
print(offers.duplicated().sum())#check for duplicates
accepted = offers[offers["decision"] == "Accepted"]
print(len(accepted))