from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
offers = pd.read_csv(folder / "offer.csv")
students = pd.read_csv(folder / "student.csv")
drivers = pd.read_csv(folder / "drive.csv",parse_dates=["drive_date"])
apps = pd.read_csv(folder / "Application.csv")
student_id = "S00002" 
student = students[students["student_id"] == student_id]
print(student)
applications = apps[apps["student_id"] == student_id]
print(len(applications))
result = pd.merge(applications,drivers,on="drive_id",how="left")
print(result)
result = pd.merge(result,offers,on="application_id",how="left")
print(result[["student_id","drive_id","application_id","recruiter","role_title","decision","joined_on"]])
result.to_csv(folder / f"{student_id}_trace.csv",index=False)