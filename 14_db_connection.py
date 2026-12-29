import pyodbc
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
cleaned = folder / "cleaned_"

# Read CSV files
students = pd.read_csv(cleaned / "student.csv")
drives = pd.read_csv(cleaned / "drive.csv")
applications = pd.read_csv(cleaned / "Application.csv")
offers = pd.read_csv(cleaned / "Offer.csv")

def convert_dates(df, columns):
    for col in columns:
        dates = pd.to_datetime(df[col], errors="coerce").dt.date
        df[col] = dates.astype(object).where(dates.notna(), None)
    return df

applications = convert_dates(
    applications,
    ["applied_on", "shortlisted_on", "interviewed_on"]
)

drives = convert_dates(drives, ["drive_date"])

offers = convert_dates(
    offers,
    ["issued_on", "joined_on"]
)

def clean_data(df):
    return df.astype(object).where(pd.notna(df), None)

students = clean_data(students)
drives = clean_data(drives)
applications = clean_data(applications)
offers = clean_data(offers)

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=.\\SQLEXPRESS;"
    "DATABASE=campuslinklab;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
    "Connection Timeout=5;",
    timeout=5
)

cursor = conn.cursor()

print("Connection established successfully!")
cursor.fast_executemany = True

try:
    cursor.execute("DELETE FROM Offer")
    cursor.execute("DELETE FROM Application")
    cursor.execute("DELETE FROM Drive")
    cursor.execute("DELETE FROM Student")

    cursor.executemany(
        """
        INSERT INTO Student
        (student_id, branch, cohort)
        VALUES (?, ?, ?)
        """,
        students.values.tolist()
    )
    print("Student records inserted!")

    cursor.executemany(
        """
        INSERT INTO Drive
        (drive_id, recruiter, role_title, drive_data)
        VALUES (?, ?, ?, ?)
        """,
        drives.values.tolist()
    )
    print("Drive records inserted!")

    cursor.executemany(
        """
        INSERT INTO Application
        (application_id, student_id, drive_id,
         applied_on, shortlisted_on, interviewed_on)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        applications.values.tolist()
    )
    print("Application records inserted!")

    cursor.executemany(
        """
        INSERT INTO Offer
        (offer_id, application_id, issued_on, decision, joined_on)
        VALUES (?, ?, ?, ?, ?)
        """,
        offers.values.tolist()
    )
    print("Offer records inserted!")

    conn.commit()
    print("All records inserted successfully!")

except Exception:
    conn.rollback()
    raise

finally:
    cursor.close()
    conn.close()