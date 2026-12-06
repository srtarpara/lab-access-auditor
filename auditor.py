import csv
from datetime import date, datetime


def get_departed_employees(roster_path, audit_date):
    departed_employees = {}

    with open(roster_path, mode = "r", newline = "", encoding = "utf-8") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            end_date_str = row["end_date"].strip()

            if not end_date_str:
                continue

            end_date = datetime.strptime(end_date_str, "%m/%d/%Y").date()

            if(end_date < audit_date):
                departed_employees[row["employee_id"]] = row["end_date"]

    return departed_employees


def audit_accounts(accounts_path, departed_employees):
    flagged_accounts = []
    
    with open(accounts_path, mode = "r", newline = "", encoding = "utf-8") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            if(row["employee_id"] in departed_employees and row["active"] == "Y"):
                finding = {
                     "finding_type": "Departed employee with active account",
                     "employee_id": row["employee_id"],
                     "user_name": row["user_name"],
                     "end_date": departed_employees[row["employee_id"]],
                     "account_status": row["active"]
                }
                
                flagged_accounts.append(finding)

    return flagged_accounts

def report_findings(findings):
    print("========== ACCESS AUDIT REPORT ==========")
    print("")
    print(f"Total findings: {len(findings)}")
    print("")

    for row in findings:
        print(f"Finding: " + row["finding_type"])
        print(f"Employee ID: {row['employee_id']}")
        print(f"Username: {row['user_name']}")
        print(f"Employment end date: {row['end_date']}")
        print(f"Account status: {row['account_status']}")
        print("Action: Requires manual review")
        print("")
    
    print("=========================================")


if __name__ == "__main__":
    departed_employees = get_departed_employees("staff_roster.csv", date.today())

    flagged_accounts = audit_accounts("accounts.csv", departed_employees)

    report_findings(flagged_accounts)