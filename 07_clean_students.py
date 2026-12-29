from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder / "cleaned_"
clean.mkdir(exist_ok=True)
students = pd.read_csv(folder / "student.csv")
before = students["branch"].copy()
# Remove space and convert to upper case 
students["branch"] = students["branch"].str.strip().str.upper()
# standardise student id to upper case
students["student_id"] = students["student_id"].str.strip().str.upper()
# branch wise student count
print(students["branch"].value_counts())
students.to_csv(clean / "student.csv",index=False)