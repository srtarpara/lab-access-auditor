import csv
from datetime import date, datetime

potential_flagged = {}
today = date.today()

with open("staff_roster.csv", mode = "r", newline = "", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        end_date_str = row["end_date"].strip()

        if not end_date_str:
            continue

        end_date = datetime.strptime(end_date_str, "%m/%d/%Y").date()

        if(end_date < today):
            potential_flagged[row["employee_id"]] = row["end_date"]

with open("accounts.csv", mode = "r", newline = "", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if(row["employee_id"] in set(potential_flagged.keys()) and row["active"] == "Y"):
            print("Finding: Departed employee with active account")
            print(f"Employee ID: {row['employee_id']}")
            print(f"Username: {row['user_name']}")
            print(f"Employment end date: {potential_flagged[row["employee_id"]]}")
            print("Account status: Active")
            print("Action: Requires manual review")
            print("")