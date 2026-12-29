from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder / "cleaned_"
clean.mkdir(exist_ok=True)
drives = pd.read_csv(folder / "drive.csv")
drives["recruiter"] = drives["recruiter"].str.strip().str.upper()
drives["role_title"] = drives["role_title"].str.strip().str.upper()
drives["drive_date"] = pd.to_datetime(drives["drive_date"] ,format="%Y-%m-%d")
before = drives["drive_id"].copy()
drives.to_csv(clean / "drive.csv",index=False,date_format="%Y-%m-%d")
print("Before cleaning:", len(before), "After cleaning:", len(drives), "Duplicates removed:", len(before) - len(drives))
print("unique recruiters:", drives["recruiter"].nunique())
