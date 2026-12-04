import csv
from datetime import date, datetime

potential_flagged = set()
today = date.today()

with open("staff_roster.csv", mode = "r", newline = "", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        end_date_str = row["end_date"].strip()

        if not end_date_str:
            continue

        end_date = datetime.strptime(end_date_str, "%m/%d/%Y").date()

        if(end_date < today):
            potential_flagged.add(row["employee_id"])

with open("accounts.csv", mode = "r", newline = "", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if(row["employee_id"] in potential_flagged and row["active"] == "Y"):
            print(f"Flagged account found: {row['user_name']}")