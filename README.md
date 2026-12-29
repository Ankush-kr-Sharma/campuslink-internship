# CampusLink Internship Data Pipeline

Python scripts for exploring, cleaning, validating, and loading CampusLink student placement data.

## Project files

- `Student.csv`, `Drive.csv`, `Application.csv`, and `Offer.csv` are the source datasets.
- `cleaned_/` contains normalized and filtered CSV outputs created by the cleaning scripts.
- `CampusLink_Project_Plan.xlsx` and `CampusLink_Project_Specifications.pdf` contain project planning and requirements.

The CSVs contain student-level application and offer records. Share or reuse this data only when authorized.

## Requirements

- Python 3
- `pandas` for the analysis and cleaning scripts
- `pyodbc` and Microsoft ODBC Driver 18 for SQL Server, only if using the database loader

Install the Python packages with:

```powershell
python -m pip install pandas pyodbc
```

## Run the pipeline

Run commands from this project directory. The scripts use files relative to their location, except `11_verify_results.py`, which expects to be run from this directory.

1. Inspect the input files:

   ```powershell
   python 01_extract.py
   ```

2. Run the optional source-data summaries:

   ```powershell
   python 02_students.py
   python 03_drives.py
   python 04_applications.py
   python 05_offers.py
   ```

3. Generate cleaned datasets. Student and drive cleaning prepare the reference data needed by application and offer cleaning:

   ```powershell
   python 07_clean_students.py
   python 08_clean_drives.py
   python 09_clean_applications.py
   python 10_clean_offers.py
   ```

   The cleaned CSVs are written to `cleaned_/`.

4. Optionally trace the student ID configured in `06_trace_student.py`, then verify aggregate results:

   ```powershell
   python 06_trace_student.py
   python 11_verify_results.py
   ```

## SQL Server loader

`14_db_connection.py` loads the cleaned CSVs into the local SQL Server database `campuslinklab` using Windows trusted authentication. It expects SQL Server tables and the ODBC Driver 18 to be configured already.

**Warning:** The loader deletes the existing rows in `Offer`, `Application`, `Drive`, and `Student` before inserting the cleaned data. Verify the database and back up any data you need before running it:

```powershell
python 14_db_connection.py
```
